"""Host benchmark: what the design calls bench.json. Run it on the training host before Stage 1.

    python3 -m tank.v10.bench --out bench.json                    # full: about 10 minutes
    python3 -m tank.v10.bench --quick --out bench_quick.json      # a short CPU check

Measures (1) rollout decisions per second against the number of processes, with the real
front end, (2) where rollout time goes, (3) critic training samples per second by minibatch
size on the learner device, with peak GPU memory, and (4) one whole iteration split into
rollout and learner. It never fabricates: a part that cannot run on this host is reported
as not run, with no samples per second. A critic size that does not fit in the free GPU
memory with headroom is skipped. A size that is attempted and runs out of memory is
``ran: false``. Weights are random; speed does not depend on what the policy has learned
much, but match length does, so decisions per second is the unit, not matches.
"""

from __future__ import annotations

import os

# Before the CUDA context exists. See train.py.
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import argparse
import json
import tempfile
import time

import numpy as np
import torch

from . import VERSION, guard, mem, ppo, splits
from .model import Actor, Critic, count
from .rollout import Pool, Runner, concat
from .spec import HERE, load
from .train import gpu_busy, host_info, load_config, pick_device, release_cuda, run


def self_play(weights: str):
    return [{"kind": "v10", "weights": weights, "loadout": s, "learn": True} for s in ("shield", "boost", "cloak", "pierce")]


def rollouts(weights: str, procs: list[int], matches: int, match: dict) -> list[dict]:
    out = []
    for p in procs:
        pool = Pool(p, match)
        tasks = [{"seed": splits.seed("smoke", 50_000 + i), "seats": self_play(weights)} for i in range(matches * max(p, 1))]
        # warm every process (context creation and JIT) before timing
        list(pool.run([{"seed": splits.seed("smoke", 49_000 + i), "seats": self_play(weights), "collect": False} for i in range(2 * max(p, 1))]))
        t0 = time.time()
        rows = ticks = 0
        for r in pool.run(tasks):
            rows += r["rows"]
            ticks += r["ticks"]
        dt = time.time() - t0
        pool.close()
        out.append({"processes": p, "matches": len(tasks), "decisions": rows, "seconds": round(dt, 2),
                    "decisions_per_s": round(rows / dt, 1), "ticks_per_s": round(ticks / dt, 1)})  # fmt: skip
    return out


def shares(weights: str, matches: int, match: dict) -> dict:
    r = Runner(match)
    seg: dict[str, float] = {}
    js = wall = 0.0
    rows = 0
    r.play(splits.seed("smoke", 48_000), self_play(weights), times=True)
    for i in range(matches):
        t0 = time.perf_counter()
        out = r.play(splits.seed("smoke", 48_100 + i), self_play(weights), times=True)
        wall += time.perf_counter() - t0
        js += sum(out["js_ms"]) / 1000
        rows += out["rows"]
        for k, v in out["seconds"].items():
            seg[k] = seg.get(k, 0.0) + v
    r.close()
    seg["host_round_trips_js_only"] = js
    seg["host_round_trips_json_and_pipe"] = seg["host_round_trips"] - js
    return {"decisions": rows, "seconds": round(wall, 3), "share": {k: round(v / wall, 3) for k, v in sorted(seg.items())},
            "js_ms_per_decision": round(1000 * js / max(rows, 1), 4)}  # fmt: skip


def _oom(exc: BaseException) -> bool:
    return "out of memory" in str(exc).lower()


def critic_speed(data: dict, device: torch.device, critic_cfg: dict, n: int, sizes: list[int], steps: int) -> list[dict]:
    """Time critic steps. Each size is freed, successfully or not, before the next one starts.

    A size the free memory cannot hold is not attempted. Nothing here invents a speed:
    ``samples_per_s`` is written only for a size that finished.
    """
    out = []
    channels, blocks = critic_cfg["channels"], critic_cfg["blocks"]
    for amp in ([False, True] if device.type == "cuda" else [False]):
        for mb in sizes:
            if mb > len(data["tick"]):
                out.append({"minibatch": mb, "amp": amp, "ran": False, "why": "fewer rows than the minibatch"})
                continue
            if device.type == "cuda":
                release_cuda(device)
                free, total = torch.cuda.mem_get_info(device)
                skipped = mem.skip_row(int(free), int(total), mb, channels, blocks, n, amp)
                if skipped is not None:
                    out.append(skipped)
                    continue
            critic = opt = scaler = v = place = points = loss = None
            row = None
            try:
                critic = Critic(n, **critic_cfg).to(device)
                opt = torch.optim.Adam(critic.parameters(), lr=3e-4)
                scaler = torch.amp.GradScaler("cuda") if amp else None
                if device.type == "cuda":
                    torch.cuda.reset_peak_memory_stats(device)
                rng = np.random.default_rng(0)
                t0 = None
                for s in range(steps + 1):
                    if s == 1:
                        if device.type == "cuda":
                            torch.cuda.synchronize(device)
                        t0 = time.time()  # the first step pays for warm-up
                    idx = np.sort(rng.choice(len(data["tick"]), mb, replace=False))
                    with torch.autocast(device.type, enabled=amp):
                        v, place, points = critic(*ppo.to_device(data, ppo.CRITIC_KEYS, idx, device))
                    loss = v.float().pow(2).mean() + place.float().pow(2).mean() + points.float().pow(2).mean()
                    opt.zero_grad(set_to_none=True)
                    if scaler:
                        scaler.scale(loss).backward()
                        scaler.step(opt)
                        scaler.update()
                    else:
                        loss.backward()
                        opt.step()
                    v = place = points = loss = None
                if device.type == "cuda":
                    torch.cuda.synchronize(device)
                dt = time.time() - t0
                row = {"minibatch": mb, "amp": amp, "ran": True, "samples_per_s": round(mb * steps / dt, 1)}
                if device.type == "cuda":
                    row["peak_gpu_memory_gb"] = round(torch.cuda.max_memory_allocated(device) / 2**30, 3)
            except RuntimeError as exc:
                if not _oom(exc):
                    raise
                row = mem.oom_row(mb, amp, str(exc))
                del exc
            finally:
                del critic, opt, scaler, v, place, points, loss
                release_cuda(device)
            out.append(row)
    release_cuda(device)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=os.path.join(HERE, "config.json"))
    ap.add_argument("--device", default=None)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    cfg = load_config(args.config)
    mismatch = splits.refusal()
    if mismatch:
        raise SystemExit(mismatch)
    device = pick_device(args.device or cfg.get("device", "auto"))
    busy = gpu_busy(device)
    if busy:
        raise SystemExit(busy)
    cores = os.cpu_count() or 1
    procs = [p for p in (1, 2, 4, 8, 12, 16, 24, 32) if p <= cores]
    quick = args.quick
    if quick:
        procs = [p for p in procs if p <= 4]
        cfg["critic"] = {"channels": 8, "blocks": 1, "hidden": 32}
    spec = load()
    tmp = tempfile.mkdtemp(prefix="v10bench_")
    weights = os.path.join(tmp, "random.bin")
    Actor(spec, seed=0).blob().tofile(weights)
    report = {
        "kind": "tank v10 host benchmark", "version": VERSION, "quick": quick, "host": host_info(device),
        "target_host": device.type == "cuda" and "4080" in torch.cuda.get_device_name(device),
        "agent_js_sha256": guard.hashes(cfg)["agent_js_sha256"], "sim_sha256": guard.hashes(cfg)["sim_sha256"],
        "weights": "random initialization", "config": os.path.basename(args.config), "critic": cfg["critic"],
        "critic_parameters": count(Critic(cfg["match"]["map_size"], **cfg["critic"])), "actor_parameters": spec["params"],
    }  # fmt: skip
    report["rollout"] = rollouts(weights, procs, 3 if quick else 12, cfg["match"])
    report["rollout_shares"] = shares(weights, 4 if quick else 16, cfg["match"])
    # rows for the learner measurements
    pool = Pool(0, cfg["match"])
    parts, i = [], 0
    need = 5_000 if quick else 70_000
    while sum(len(p["tick"]) for p in parts) < need:
        parts += pool.local.play(splits.seed("smoke", 60_000 + i), self_play(weights))["data"]
        i += 1
    pool.close()
    data = concat(parts)
    sizes = [1024, 4096] if quick else [4096, 16384, 65536]
    report["critic_training"] = critic_speed(data, device, cfg["critic"], cfg["match"]["map_size"], sizes, 3 if quick else 10)
    # one iteration, as configured but with fewer decisions when quick
    it_cfg = json.loads(json.dumps(cfg))
    it_cfg["seed_stream"] = "smoke"
    it_cfg["stage"] = "smoke"  # one iteration on smoke seeds: a measurement, not training
    it_cfg["run"] = {"iterations": 1, "checkpoint_every": 1}
    it_cfg["league"].pop("clones", None)
    it_cfg["rollout"]["workers"] = min(cores, it_cfg["rollout"]["workers"]) if not quick else min(cores, 4)
    if quick:
        it_cfg["rollout"]["decisions_per_iteration"] = 6_000
        it_cfg["ppo"]["minibatch"] = 1024
        it_cfg["match"]["max_ticks"] = 600
    release_cuda(device)
    refused = None
    try:
        res = run(it_cfg, os.path.join(tmp, "run"), device, iterations=1, quiet=True)
    except guard.Refused as exc:
        refused = str(exc)
        report["iteration"] = {"ran": False, "why": refused}
        release_cuda(device)
    else:
        last = res["last"]
        report["iteration"] = {"workers": it_cfg["rollout"]["workers"], "decisions": last["rows"], "rollout_s": last["rollout_s"],
                               "learn_s": last["learn_s"], "decisions_per_s": last["decisions_per_s"],
                               "learner_share": round(last["learn_s"] / (last["learn_s"] + last["rollout_s"]), 3),
                               "epochs": it_cfg["ppo"]["epochs"], "minibatch": it_cfg["ppo"]["minibatch"]}  # fmt: skip
    report["sizing_rule"] = ("choose the largest critic for which learner_share <= 0.5; if total rollout decisions_per_s "
                             "is below 10,000, look at rollout_shares before changing anything else")  # fmt: skip
    with open(args.out, "w") as f:
        json.dump(report, f, indent=1)
        f.write("\n")
    print(json.dumps(report, indent=1))
    if refused:
        raise SystemExit(f"refused: {refused}")


if __name__ == "__main__":
    main()
