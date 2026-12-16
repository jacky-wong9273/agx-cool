"""Preflight: is this host, this simulator, this front end and this config fit to train on?

    python3 -m tank.v10.preflight --config tank/v10/config.probe.json --run runs/v10_probe \\
        --bench bench.json --gate runs/capacity/probe.json
    python3 -m tank.v10.preflight --config tank/v10/config.json --run runs/v10_main \\
        --bench bench.json --gate runs/capacity/probe.json --gate runs/v10_probe/gate_learning.json

Writes ``<run>/preflight.json``. ``train.py`` starts a ``probe`` or ``main`` run only when that
file passed on this host with the same config, agent.js, engine and split lock.

Checks:

  config        ``guard.check_config``: stage, seed stream, official match settings, league
                shares, anchors (never a held-out opponent), clones, sampled rule switches
                (only those the official material leaves open), stage caps
  split_lock    ``SPLIT_LOCK.json`` matches the working tree. A mismatch names each file
                and both hashes, and the report is written before the simulator starts
  simulator     the engine files have the hash that ``tank.sim.validate`` stamped as passing,
                and the reference matches play out here exactly as on the validating machine
  front_end     spec.json is what agent.js reports; log-probabilities computed in JavaScript
                and in torch agree on fresh matches; the label mode returns one row per decision
  export        a single-file export of random weights gives the same packets under Node and
                under QuickJS as the training front end, and survives malformed observations
  environment   Python, Node, torch; for ``probe`` and ``main`` a CUDA device       (waivable)
  bench         a full bench.json for this front end. GPU, GPU memory and CPU count
                must match. Another hostname is accepted only when both machines are
                an RTX 4080 SUPER with that same memory and CPU count. Different GPU
                hardware is refused                                                    (waivable)
  gates         the stage gates: ``stage1_capacity`` before ``probe``; that and
                ``stage1_learning`` before ``main``                               (waivable)

``--waive CHECK=REASON`` lets a waivable check fail; the reason is recorded here and copied
into ``run.json``. The other checks cannot be waived: they say the run would be invalid.
"""

from __future__ import annotations

import os

# Before the CUDA context exists. See train.py.
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import argparse
import datetime
import json
import platform
import shutil
import tempfile

import numpy as np
import torch

from tank.sim import stamp

from . import VERSION, guard, splits
from .spec import AGENT_JS, SPEC_JSON, from_js, load
from .train import host_info, load_config, pick_device

LOGP_TOLERANCE = 2e-4
RTX_4080_SUPER = "RTX 4080 SUPER"


def check_simulator() -> dict:
    out = stamp.check(play=True)
    return {"passed": not out["problems"], **out}


def check_front_end(tmp: str) -> dict:
    from .model import Actor
    from .rollout import LAB, Runner, concat

    spec = load()
    problems = []
    with open(SPEC_JSON) as f:
        if json.load(f) != from_js():
            problems.append("spec.json is not what agent.js reports: python3 -m tank.v10.spec --write")
    weights = os.path.join(tmp, "random.bin")
    actor = Actor(spec, seed=0)
    actor.blob().tofile(weights)
    r = Runner({"map_size": 21, "max_ticks": 300, "lives": 3})
    try:
        seats = [{"kind": "v10", "weights": weights, "loadout": s, "learn": True} for s in spec["skills"]]
        parts, errors = [], 0
        for i in range(2):
            out = r.play(splits.seed("smoke", 70_000 + i), seats)
            parts += out["data"]
            errors += len(out["errors"])
        data = concat(parts)
        with torch.no_grad():
            lp = actor(torch.from_numpy(data["rec"]))["logp"].numpy()
        diff = float(np.abs(lp - data["rec"][:, -1]).max())
        shadow = [{"kind": "shadow", "file": os.path.join(splits.REPO, splits.ANCHORS["controller"]), "name": "controller"}] * 4
        lab = r.play(splits.seed("smoke", 70_002), shadow)
        rows = sum(len(p["lab"]) for p in lab.get("labels", []))
    finally:
        r.close()
    if errors:
        problems.append(f"{errors} seat errors in self-play with random weights")
    if not diff <= LOGP_TOLERANCE:
        problems.append(f"log-probabilities differ between agent.js and torch by {diff:.2e} (limit {LOGP_TOLERANCE})")
    if rows == 0 or lab.get("label_errors") or len(lab.get("labels", [])) != 4 or any(p["lab"].shape[1] != LAB for p in lab["labels"]):
        problems.append("the label mode did not return one row per decision")
    return {"passed": not problems, "problems": problems, "decisions": int(len(data["rec"])), "logp_js_torch_max_abs": diff,
            "labelled_decisions": int(rows)}  # fmt: skip


def check_export(tmp: str, stage: str) -> dict:
    from . import export
    from .model import Actor

    weights = Actor(load(), seed=0).blob()
    opts = {"mode": "argmax", "loadout": "shield"}
    source = export.build(weights, opts, "preflight: random weights")
    runs = export.record(source, 2)
    out = {
        "bytes": len(source.encode()), "observations": sum(len(r["obs"]) for r in runs),
        "packet_faults": sum(r["faults"] for r in runs), "forfeits": sum(len(r["errors"]) for r in runs),
        "training_front_end": export.check_training_front_end(weights, opts, runs, tmp),
        "quickjs": export.check_quickjs(source, runs), "fault_injection": export.check_faults(source, runs),
        "cold_start": export.check_cold(source, runs, tmp),
    }  # fmt: skip
    problems, notes = [], []
    if out["bytes"] > export.LIMITS["source_bytes_project"]:
        problems.append("the export is larger than the project limit")
    if out["packet_faults"] or out["forfeits"]:
        problems.append("the export faulted or forfeited in recorded matches")
    if not out["training_front_end"]["passed"]:
        problems.append("the export and the training front end give different packets")
    if not out["fault_injection"]["passed"]:
        problems.append("the export throws or returns an illegal packet on a malformed observation")
    if not out["cold_start"]["passed"]:
        problems.append("the export loops, throws or returns an illegal packet when its context starts in the middle of a match")
    q = out["quickjs"]
    if not q.get("ran"):
        (notes if stage == "smoke" else problems).append("QuickJS check not run: pip install quickjs==1.19.4")
    elif not all(q["passed"].values()):
        problems.append(f"QuickJS: {[k for k, v in q['passed'].items() if not v]} failed")
    return {"passed": not problems, "problems": problems, "notes": notes, **out}


def check_environment(cfg: dict, device: torch.device) -> dict:
    problems, notes = [], []
    info = host_info(device)
    info["node"] = stamp.node_version()
    if tuple(int(x) for x in platform.python_version_tuple()[:2]) < (3, 10):
        problems.append(f"Python {info['python']}: 3.10 or later")
    try:
        if int(info["node"].lstrip("v").split(".")[0]) < 20:
            problems.append(f"Node {info['node']}: 20 or later")
    except ValueError:
        problems.append("node is not on the PATH")
    if cfg["stage"] != "smoke":
        if device.type != "cuda":
            problems.append("no CUDA device: stage %s is sized for one RTX 4080 (a CPU run would take months)" % cfg["stage"])
        elif "4080" not in info.get("gpu", ""):
            notes.append(f"GPU is {info.get('gpu')}: the sizes in the config were chosen for an RTX 4080")
        if cfg["rollout"]["workers"] > (os.cpu_count() or 1):
            problems.append(f"rollout.workers {cfg['rollout']['workers']} exceeds the {os.cpu_count()} CPUs of this host")
    return {"passed": not problems, "problems": problems, "notes": notes, "host": info}


def gpu_product(name: object) -> str | None:
    """Product in a ``torch.cuda.get_device_name`` string, without a leading NVIDIA or GeForce."""
    if not isinstance(name, str):
        return None
    parts = name.upper().split()
    while parts and parts[0] in ("NVIDIA", "GEFORCE"):
        parts = parts[1:]
    return " ".join(parts) or None


def equivalent_4080_super(bench_host: dict, here: dict) -> bool:
    """Both machines are an RTX 4080 SUPER with the same memory and the same CPU count.

    Hostname is not part of this. A missing memory or CPU count is not a match, and neither is any other GPU.
    """
    if gpu_product(bench_host.get("gpu")) != RTX_4080_SUPER or gpu_product(here.get("gpu")) != RTX_4080_SUPER:
        return False
    memory, cpus = bench_host.get("gpu_memory_gb"), bench_host.get("cpus")
    if memory is None or cpus is None:
        return False
    return memory == here.get("gpu_memory_gb") and cpus == here.get("cpus")


def bench_host_problems(bench_host: object, here: dict) -> tuple[list[str], list[str]]:
    """Problems, and notes, for using a bench measured on ``bench_host`` on ``here``.

    GPU name, GPU memory and CPU count have to match. The hostname may differ when
    :func:`equivalent_4080_super` holds; that difference is a note. Any other hostname
    difference is a failure. Two hosts with the same GPU that is not an RTX 4080 SUPER
    still fail the hostname check. There is no waiver that ignores the GPU.
    """
    if not isinstance(bench_host, dict):
        return [f"bench.json has no host record ({type(bench_host).__name__})"], []
    problems: list[str] = []
    notes: list[str] = []
    b_gpu, h_gpu = bench_host.get("gpu"), here.get("gpu")
    same_super = gpu_product(b_gpu) == RTX_4080_SUPER and gpu_product(h_gpu) == RTX_4080_SUPER
    if b_gpu != h_gpu and not same_super:
        problems.append(f"bench.json is from another host (gpu: {b_gpu!r}, here {h_gpu!r})")
    for key in ("gpu_memory_gb", "cpus"):
        if bench_host.get(key) != here.get(key):
            problems.append(f"bench.json is from another host ({key}: {bench_host.get(key)!r}, here {here.get(key)!r})")
    b_name, h_name = bench_host.get("hostname"), here.get("hostname")
    if b_name != h_name:
        if equivalent_4080_super(bench_host, here):
            notes.append(
                f"bench.json hostname {b_name!r} is not this host {h_name!r}; "
                "accepted because both are RTX 4080 SUPER with the same GPU memory and the same CPU count"
            )
        else:
            problems.append(
                f"bench.json is from another host (hostname: {b_name!r}, here {h_name!r}). "
                "Another hostname is accepted only for an RTX 4080 SUPER with the same GPU memory and the same CPU count"
            )
    return problems, notes


def check_bench(cfg: dict, path: str | None, device: torch.device) -> dict:
    if cfg["stage"] == "smoke":
        return {"passed": True, "problems": [], "notes": ["not needed for a smoke run"]}
    cmd = "python3 -m tank.v10.bench --out bench.json"
    if not path or not os.path.exists(path):
        return {"passed": False, "problems": [f"no bench.json from this host: {cmd}"]}
    with open(path) as f:
        b = json.load(f)
    problems, notes = [], []
    if b.get("kind") != "tank v10 host benchmark" or b.get("quick"):
        problems.append(f"{path} is not a full benchmark: {cmd}")
    here = host_info(device)
    raw_host = b.get("host")
    bench_host = raw_host if isinstance(raw_host, dict) else {}
    host_problems, host_notes = bench_host_problems(raw_host, here)
    problems += host_problems
    notes += host_notes
    if b.get("agent_js_sha256") != guard.file_sha(AGENT_JS) or b.get("sim_sha256") != stamp.engine_sha():
        problems.append(f"bench.json was measured with another agent.js or engine: {cmd}")
    if b.get("critic") != cfg["critic"]:
        notes.append(f"bench.json measured critic {b.get('critic')}, the config has {cfg['critic']}")
    out = {
        "file": os.path.basename(path), "sha256": guard.file_sha(path),
        "host_compare": {
            "bench_hostname": bench_host.get("hostname"), "here_hostname": here.get("hostname"),
            "bench_gpu": bench_host.get("gpu"), "here_gpu": here.get("gpu"),
            "bench_gpu_memory_gb": bench_host.get("gpu_memory_gb"), "here_gpu_memory_gb": here.get("gpu_memory_gb"),
            "bench_cpus": bench_host.get("cpus"), "here_cpus": here.get("cpus"),
            "equivalent_rtx_4080_super": equivalent_4080_super(bench_host, here),
        },
    }  # fmt: skip
    it = b.get("iteration") or {}
    if it.get("decisions_per_s"):
        cap = guard.decision_cap(cfg)
        total = min(cap, cfg["run"]["iterations"] * cfg["rollout"]["decisions_per_iteration"])
        out["estimate"] = {
            "label": "estimate from the supplied bench.json: one measured iteration with random weights, scaled",
            "decisions_per_s": it["decisions_per_s"], "decisions": total, "hours": round(total / it["decisions_per_s"] / 3600, 1),
            "max_hours_in_config": cfg["run"].get("max_hours"),
        }  # fmt: skip
        if it.get("learner_share", 0) > 0.5:
            notes.append(f"the learner takes {it['learner_share']:.0%} of an iteration: the critic is too large for this host (sizing rule)")
    return {"passed": not problems, "problems": problems, "notes": notes, **out}


def check_gates(cfg: dict, paths: list[str]) -> dict:
    need = guard.GATES[cfg["stage"]]
    found: dict[str, dict] = {}
    problems = []
    agent, sim = guard.file_sha(AGENT_JS), stamp.engine_sha()
    for p in paths:
        try:
            with open(p) as f:
                doc = json.load(f)
        except (OSError, ValueError) as e:
            problems.append(f"{p}: {e}")
            continue
        g = doc.get("gate") or {}
        name = g.get("name")
        row = {"file": p, "sha256": guard.file_sha(p), "passed": bool(g.get("passed")), "note": g.get("note", "")}
        if not row["passed"]:
            problems.append(f"gate {name} in {p} did not pass" + (f" ({g.get('note')})" if g.get("note") else ""))
        if doc.get("agent_js_sha256") != agent:
            problems.append(f"gate {name} in {p} was measured with another agent.js")
        if doc.get("sim_sha256") != sim:
            problems.append(f"gate {name} in {p} was measured on another engine")
        found[str(name)] = row
    for name in need:
        if name not in found:
            problems.append(f"gate {name} is missing" + {
                "stage1_capacity": ": python3 -m tank.v10.probe --run <dir>, then --gate <dir>/probe.json",
                "stage1_learning": ": python3 -m tank.v10.evaluate --gate stage1_learning --run <probe run> ..., then --gate <out>",
            }[name])  # fmt: skip
    return {"passed": not problems, "problems": problems, "needed": list(need), "files": found}


def run(cfg: dict, run_dir: str, device: torch.device, bench: str | None = None, gates: list[str] | None = None,
        waive: dict[str, str] | None = None) -> dict:  # fmt: skip
    waive = waive or {}
    for k in waive:
        if k not in guard.WAIVABLE:
            raise ValueError(f"{k} cannot be waived (only {list(guard.WAIVABLE)})")
    checks: dict[str, dict] = {}
    bad = guard.check_config(cfg)
    checks["config"] = {"passed": not bad, "problems": bad}
    lock = splits.check()
    checks["split_lock"] = {"passed": not lock, "problems": list(lock)}
    if lock:
        # The file hashes are the failure. Do not start the simulator, the front end or the GPU.
        return _write(cfg, run_dir, device, checks, waive)
    checks["simulator"] = check_simulator()
    tmp = tempfile.mkdtemp(prefix="v10preflight_")
    try:
        checks["front_end"] = check_front_end(tmp)
        stage = cfg.get("stage") if cfg.get("stage") in guard.STAGES else "main"
        checks["export"] = check_export(tmp, stage)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if not bad:
        checks["environment"] = check_environment(cfg, device)
        checks["bench"] = check_bench(cfg, bench, device)
        checks["gates"] = check_gates(cfg, gates or [])
    return _write(cfg, run_dir, device, checks, waive)


def _write(cfg: dict, run_dir: str, device: torch.device, checks: dict, waive: dict) -> dict:
    problems = [f"{name}: {p}" for name, c in checks.items() if not c["passed"] and name not in waive for p in c["problems"]]
    report = {
        "kind": "tank v10 preflight", "version": VERSION, "stage": cfg.get("stage"),
        "created": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "host": {**host_info(device), "device": device.type}, "hashes": guard.hashes(cfg),
        "passed": not problems, "problems": problems,
        "waived": {k: v for k, v in waive.items() if k in checks and not checks[k]["passed"]},
        "checks": checks,
    }  # fmt: skip
    os.makedirs(run_dir, exist_ok=True)
    with open(os.path.join(run_dir, guard.PREFLIGHT), "w") as f:
        json.dump(report, f, indent=1)
        f.write("\n")
    return report


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True)
    ap.add_argument("--run", required=True, help="the run directory the training will use; preflight.json is written there")
    ap.add_argument("--device", default=None)
    ap.add_argument("--bench", help="bench.json from equivalent RTX 4080 SUPER hardware (python3 -m tank.v10.bench --out bench.json)")
    ap.add_argument("--gate", action="append", default=[], metavar="FILE", help="a gate report: probe.json, or an evaluation written with --gate")
    ap.add_argument("--waive", action="append", default=[], metavar="CHECK=REASON", help=f"let one of {list(guard.WAIVABLE)} fail, with a reason")
    args = ap.parse_args()
    cfg = load_config(args.config)
    waive = {}
    for item in args.waive:
        k, _, why = item.partition("=")
        if k not in guard.WAIVABLE or not why.strip():
            raise SystemExit(f"--waive {item}: CHECK=REASON with CHECK one of {list(guard.WAIVABLE)}")
        waive[k] = why.strip()
    device = pick_device(args.device or cfg.get("device", "auto"))
    rep = run(cfg, args.run, device, args.bench, args.gate, waive)
    print(json.dumps({"preflight": os.path.join(args.run, guard.PREFLIGHT), "stage": rep["stage"], "passed": rep["passed"],
                      "checks": {k: v["passed"] for k, v in rep["checks"].items()}, "waived": rep["waived"], "problems": rep["problems"]}, indent=1))  # fmt: skip
    raise SystemExit(0 if rep["passed"] else 1)


if __name__ == "__main__":
    main()
