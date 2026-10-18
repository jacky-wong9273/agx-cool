"""Source size and CPU of an exported v8 module against the rsi-tank-3.1 seat budget.

    python3 -m tank.v8.budget                         # fresh 128 (default) and 256 (v8.3) trunks
    python3 -m tank.v8.budget --hidden 160,128 128
    python3 -m tank.v8.budget --module path/to/best.js
    python3 -m tank.v8.budget --calibrate tip.js      # the module that played docs/tank/traces

``act`` runs on the policy inputs our seat recorded in the TEST traces under
docs/tank/traces (``--sim-obs N`` uses N simulator observations instead),
timed per call in CPU milliseconds on QuickJS (the ``quickjs`` pip
package), Node with its JIT, and Node ``--jitless``. Job records name the
runner rsi-quickjs-2, and on those traces the platform charged up to
PLATFORM_QUICKJS_FACTOR (3.2) times what this machine's QuickJS took for the
same calls (``--calibrate`` measures it again). The projection is

    seat CPU = (init + mean act x MAX_ACTS) x PLATFORM_QUICKJS_FACTOR x LOAD_FACTOR

on QuickJS against SEAT_CPU_S (10 s), with init and the slowest act scaled
the same way against INIT_MS and ACT_MS. LOAD_FACTOR (1.5) is headroom for
a busier runner. Without QuickJS the slowest engine stands in, uncalibrated.

Each fresh trunk is also timed saturated: biases that switch on every fc1
and fc2 unit. The runtime skips zero inputs, so that is the most any
trained weights of that shape can cost on these inputs. Exit status 1 when
any row fails a limit.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from tank.v8.constants import (
    ACT_MS,
    HIDDEN,
    INIT_MS,
    LOAD_FACTOR,
    MAX_ACTS,
    PLATFORM_QUICKJS_FACTOR,
    SEAT_CPU_S,
    SOURCE_BYTES,
)
from tank.v8.model import hidden_text, parse_hidden

ENGINES = ("quickjs", "node", "jitless")
SCALE = PLATFORM_QUICKJS_FACTOR * LOAD_FACTOR
TRACES = Path(__file__).resolve().parents[2] / "docs" / "tank" / "traces"

_NODE = r"""
const fs = require("fs");
const vm = require("vm");
const src = fs.readFileSync(process.argv[1], "utf8");
const obs = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const ms = (u) => (u.user + u.system) / 1000;
const t0 = process.cpuUsage();
const ctx = vm.createContext({});
new vm.Script(src).runInContext(ctx);
const init = ms(process.cpuUsage(t0));
const acts = [];
for (const o of obs) {
  const t = process.cpuUsage();
  ctx.act(o);
  acts.push(ms(process.cpuUsage(t)));
}
const count = (v) => (Array.isArray(v) || ArrayBuffer.isView(v) ? Array.from(v).reduce((n, x) => n + count(x), 0) : (typeof v === "number" ? 1 : 0));
const params = new vm.Script(
  "typeof WEIGHTS === 'undefined' ? null : WEIGHTS"
).runInContext(ctx);
let n = null;
if (params) {
  n = 0;
  for (const k of Object.keys(params)) if (!k.endsWith("_shape")) n += count(params[k]);
}
process.stdout.write(JSON.stringify({ init_ms: init, acts_ms: acts, params: n, heap_bytes: process.memoryUsage().heapUsed }));
"""


def recorded_traces(root: Path = TRACES) -> list[dict]:
    """Our seat's calls in each ``*_training.jsonl``, up to its first fault.

    ``calls`` are the observations ``act`` answered, in order. ``forfeit`` is
    our seat's forfeit row from the matching ``*_job.json``, if any.
    """
    out = []
    for path in sorted(root.glob("*_training.jsonl")):
        rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
        meta = next(r for r in rows if r.get("type") == "metadata")
        seat = int(meta["participants"][0]["seat"])
        calls = []
        for r in rows:
            if "step" not in r or r.get("seat") != seat:
                continue
            if r["fault"]:
                break
            calls.append(r["observation"])
        job_path = path.with_name(path.name.replace("_training.jsonl", "_job.json"))
        forfeit = None
        if job_path.exists():
            result = json.loads(job_path.read_text()).get("result") or {}
            forfeit = next((f for f in result.get("forfeits") or [] if f.get("seat") == seat), None)
        out.append(
            {
                "job_id": meta["job_id"],
                "seat": seat,
                "source_hash": meta["participants"][0]["source_hash"],
                "calls": calls,
                "forfeit": forfeit,
            }
        )
    return out


def recorded_observations(root: Path = TRACES) -> list[dict]:
    return [o for trace in recorded_traces(root) for o in trace["calls"]]


def observations(n: int = 200, seed: int = 7) -> list[dict]:
    """Seat-0 observations from a rank match under random commands."""
    from tank.v8.sim import Match

    rng = random.Random(seed)
    match = Match(seed=seed, max_ticks=1200, reward_mode="rank")
    out = []
    while not match.finished and len(out) < n:
        decisions = {}
        for seat in match.begin():
            obs = match.observation(seat)
            if seat == 0:
                out.append(obs)
            decisions[seat] = [
                rng.choice(
                    (
                        {"type": "go"},
                        {"type": "turn", "side": rng.choice(("left", "right"))},
                        {"type": "aim", "dir": rng.randrange(8)},
                        {"type": "fire"},
                        {"type": "wait"},
                    )
                )
            ]
        match.finish(decisions)
    return out


def _node(path: Path, obs_path: Path, flags: list[str]) -> dict:
    proc = subprocess.run(["node", *flags, "-e", _NODE, str(path), str(obs_path)], capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"node {' '.join(flags)} failed: {proc.stderr.strip()[-400:]}")
    return json.loads(proc.stdout)


def _quickjs(src: str, obs: list[dict]) -> dict | None:
    try:
        import quickjs
    except ImportError:
        return None
    ctx = quickjs.Context()
    ctx.set_memory_limit(128 * 2**20)
    t0 = time.process_time()
    ctx.eval(src)
    init = (time.process_time() - t0) * 1000.0
    ctx.eval("var __OBS = " + json.dumps(obs) + "; var __I = 0; function __step() { act(__OBS[__I++]); return 0; }")
    step = ctx.get("__step")
    acts = []
    for _ in obs:
        t = time.process_time()
        step()
        acts.append((time.process_time() - t) * 1000.0)
    return {"init_ms": init, "acts_ms": acts}


def verdict(
    source_bytes: int,
    init_ms: float,
    mean_act_ms: float,
    max_act_ms: float,
    acts: int = MAX_ACTS,
    scale: float = SCALE,
) -> dict:
    """Projected seat CPU and pass/fail for each limit, with ``scale`` applied to every time."""
    seat_s = (init_ms + mean_act_ms * acts) * scale / 1000.0
    checks = {
        "source": source_bytes <= SOURCE_BYTES,
        "init": init_ms * scale <= INIT_MS,
        "act": max_act_ms * scale <= ACT_MS,
        "seat": seat_s <= SEAT_CPU_S,
    }
    return {
        "seat_s": seat_s,
        "seat_share": seat_s / SEAT_CPU_S,
        "scale": scale,
        "checks": checks,
        "ok": all(checks.values()),
    }


def measure(src: str, obs: list[dict], engines=ENGINES, label: str = "", params: int | None = None) -> dict:
    """Time ``src`` on each engine and project the seat budget on QuickJS (else the slowest)."""
    source_bytes = len(src.encode("utf-8"))
    runs = {}
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "module.js"
        obs_path = Path(tmp) / "obs.json"
        path.write_text(src)
        obs_path.write_text(json.dumps(obs))
        for engine in engines:
            if engine == "node":
                run = _node(path, obs_path, [])
            elif engine == "jitless":
                run = _node(path, obs_path, ["--jitless"])
            elif engine == "quickjs":
                run = _quickjs(src, obs)
            else:
                raise ValueError(f"unknown engine {engine!r}")
            if run is None:
                continue
            if params is None and run.get("params") is not None:
                params = int(run["params"])
            acts = run["acts_ms"]
            runs[engine] = {
                "init_ms": run["init_ms"],
                "mean_act_ms": sum(acts) / len(acts),
                "max_act_ms": max(acts),
                "heap_mib": run["heap_bytes"] / 2**20 if run.get("heap_bytes") else None,
            }
    if not runs:
        raise RuntimeError("no engine ran")
    calibrated = "quickjs" in runs
    engine = "quickjs" if calibrated else max(runs, key=lambda e: runs[e]["init_ms"] + runs[e]["mean_act_ms"] * MAX_ACTS)
    e = runs[engine]
    out = {
        "label": label,
        "params": params,
        "source_bytes": source_bytes,
        "source_mib": source_bytes / 2**20,
        "obs": len(obs),
        "engines": runs,
        "engine": engine,
        "calibrated": calibrated,
        "acts": MAX_ACTS,
        "platform_s": (e["init_ms"] + e["mean_act_ms"] * MAX_ACTS) * PLATFORM_QUICKJS_FACTOR / 1000.0,
    }
    out.update(verdict(source_bytes, e["init_ms"], e["mean_act_ms"], e["max_act_ms"]))
    return out


def saturate(net) -> None:
    """Every fc1 and fc2 unit positive on the recorded inputs, so no ReLU output is skipped.

    fc1 pre-activations are about N(0, 0.8) on those inputs before the +10 bias.
    fc2 then sums nonnegative weights times positive units.
    """
    import torch

    with torch.no_grad():
        net.fc1.bias.fill_(10.0)
        net.fc2.weight.abs_()
        net.fc2.bias.fill_(1.0)


def fresh_module(hidden, seed: int = 20261015, saturated: bool = False) -> tuple[str, int]:
    import torch

    from tank.v8.export_js import render_module
    from tank.v8.features import feature_dim
    from tank.v8.model import DecisionNet

    torch.manual_seed(seed)
    net = DecisionNet(feature_dim(), hidden)
    if saturated:
        saturate(net)
    return render_module(net, "shield", fire_guard=True), sum(p.numel() for p in net.parameters())


def calibrate(module: Path, root: Path = TRACES, reps: int = 3) -> list[dict]:
    """Platform CPU over this machine's QuickJS for the calls ``module`` made before its seat ran out.

    A trace counts only when its recorded ``source_hash`` is this file and our
    seat forfeited ``budget_exhausted``: then the platform spent SEAT_CPU_S
    on init plus those calls (and part of the next). The fastest of ``reps``
    runs is taken, which makes the factor the larger estimate.
    """
    src = module.read_text()
    digest = hashlib.sha256(src.encode("utf-8")).hexdigest()
    traces = [t for t in recorded_traces(root) if t["source_hash"] == digest]
    if not traces:
        raise SystemExit(f"{module} (sha256 {digest[:12]}) played none of the traces in {root}")
    rows = []
    for trace in traces:
        forfeit = trace["forfeit"] or {}
        if forfeit.get("reason") != "budget_exhausted":
            continue
        best = None
        for _ in range(reps):
            run = _quickjs(src, trace["calls"])
            if run is None:
                raise SystemExit("--calibrate needs QuickJS: pip install quickjs")
            total = run["init_ms"] + sum(run["acts_ms"])
            if best is None or total < best[0]:
                best = (total, run)
        total, run = best
        rows.append(
            {
                "job_id": trace["job_id"],
                "source": digest[:12],
                "calls": len(trace["calls"]),
                "forfeit_tick": forfeit.get("tick"),
                "init_ms": run["init_ms"],
                "mean_act_ms": sum(run["acts_ms"]) / len(run["acts_ms"]),
                "sandbox_s": total / 1000.0,
                "platform_ms_per_call": SEAT_CPU_S * 1000.0 / len(trace["calls"]),
                "factor": SEAT_CPU_S * 1000.0 / total,
            }
        )
    if not rows:
        raise SystemExit(f"no trace of {digest[:12]} ended budget_exhausted")
    return rows


def format_row(r: dict) -> str:
    engines = " | ".join(
        f"{e} init {v['init_ms']:.0f} ms, act {v['mean_act_ms']:.2f} ms (max {v['max_act_ms']:.1f})"
        for e, v in r["engines"].items()
    )
    failed = [k for k, ok in r["checks"].items() if not ok]
    status = "ok" if r["ok"] else "FAIL " + ",".join(failed)
    params = f"{r['params']:,}" if r["params"] is not None else "?"
    basis = (
        f"quickjs x{PLATFORM_QUICKJS_FACTOR:g} x{LOAD_FACTOR:g}"
        if r["calibrated"]
        else f"{r['engine']} x{r['scale']:g}, uncalibrated"
    )
    return (
        f"{r['label']}: params {params}, source {r['source_mib']:.3f} MiB | {engines} | "
        f"platform {r['platform_s']:.2f} s, seat {r['seat_s']:.2f} s of {SEAT_CPU_S:g} "
        f"({basis}, {r['acts']} acts) {status}"
    )


def format_calibration(r: dict) -> str:
    return (
        f"{r['job_id'][:8]} ({r['source']}): {r['calls']} calls to tick {r['forfeit_tick']}, "
        f"init {r['init_ms']:.0f} ms, act {r['mean_act_ms']:.2f} ms, {r['sandbox_s']:.2f} s here, "
        f"{r['platform_ms_per_call']:.1f} ms/call there: x{r['factor']:.2f}"
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument(
        "--hidden",
        type=parse_hidden,
        nargs="*",
        default=None,
        help=f"fresh trunks fc1,fc2 to measure, fresh and saturated (default {hidden_text(HIDDEN)} and 256)",
    )
    p.add_argument("--module", type=Path, nargs="*", default=(), help="exported modules to measure")
    p.add_argument("--calibrate", type=Path, default=None, metavar="MODULE", help="the module that played the traces")
    p.add_argument("--sim-obs", type=int, default=0, help="time on this many simulator observations, not the traces")
    p.add_argument("--engines", default=",".join(ENGINES))
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    if args.calibrate is not None:
        rows = calibrate(args.calibrate)
        for r in rows:
            print(json.dumps(r) if args.json else format_calibration(r), flush=True)
        if not args.json:
            print(f"PLATFORM_QUICKJS_FACTOR is {PLATFORM_QUICKJS_FACTOR:g}", flush=True)
        return 0
    engines = tuple(e for e in args.engines.split(",") if e)
    widths = args.hidden if args.hidden is not None else ([] if args.module else [HIDDEN, 256])
    obs = observations(args.sim_obs) if args.sim_obs > 0 else recorded_observations()
    rows = []
    for hidden in widths:
        for saturated in (False, True):
            src, params = fresh_module(hidden, saturated=saturated)
            label = f"{hidden_text(hidden)} {'saturated' if saturated else 'fresh'}"
            rows.append(measure(src, obs, engines, label=label, params=params))
    for path in args.module:
        rows.append(measure(path.read_text(), obs, engines, label=str(path)))
    for r in rows:
        print(json.dumps(r) if args.json else format_row(r), flush=True)
    return 0 if all(r["ok"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
