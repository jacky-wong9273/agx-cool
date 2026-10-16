"""Source size and CPU of an exported v8 module against the rsi-tank-3.1 seat budget.

    python -m tank.v8.budget                         # fresh nets at hidden 128 and 256
    python -m tank.v8.budget --hidden 96 128
    python -m tank.v8.budget --module path/to/best.js

Each module is loaded the way the platform loads it, then ``act`` runs on
``--obs`` simulator observations, timed per call in CPU milliseconds. The
engines are Node with its JIT, Node ``--jitless`` (an interpreter, closer
to an engine without a JIT), and QuickJS when the ``quickjs`` package is
installed. The rules page does not name its engine, so the projection
takes the slowest engine measured:

    seat CPU = (init + mean act x MAX_ACTS) x LOAD_FACTOR

against SEAT_CPU_S (10 s), with init and the slowest single act also
scaled by LOAD_FACTOR against INIT_MS and ACT_MS. These are estimates on
this machine, not platform measurements. Exit status 1 when any module
fails a limit.
"""

from __future__ import annotations

import argparse
import json
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from tank.v8.constants import ACT_MS, HIDDEN, INIT_MS, LOAD_FACTOR, MAX_ACTS, SEAT_CPU_S, SOURCE_BYTES

ENGINES = ("node", "jitless", "quickjs")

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
const count = (v) => (Array.isArray(v) || ArrayBuffer.isView(v) ? Array.from(v).reduce((n, x) => n + count(x), 0) : 1);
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


def verdict(source_bytes: int, init_ms: float, mean_act_ms: float, max_act_ms: float, acts: int = MAX_ACTS) -> dict:
    """Projected seat CPU and pass/fail for each limit, with LOAD_FACTOR applied."""
    seat_s = (init_ms + mean_act_ms * acts) * LOAD_FACTOR / 1000.0
    checks = {
        "source": source_bytes <= SOURCE_BYTES,
        "init": init_ms * LOAD_FACTOR <= INIT_MS,
        "act": max_act_ms * LOAD_FACTOR <= ACT_MS,
        "seat": seat_s <= SEAT_CPU_S,
    }
    return {"seat_s": seat_s, "seat_share": seat_s / SEAT_CPU_S, "checks": checks, "ok": all(checks.values())}


def measure(src: str, obs: list[dict], engines=ENGINES, label: str = "", params: int | None = None) -> dict:
    """Time ``src`` on each engine and project the seat budget on the slowest."""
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
    worst = max(runs, key=lambda e: runs[e]["init_ms"] + runs[e]["mean_act_ms"] * MAX_ACTS)
    w = runs[worst]
    out = {
        "label": label,
        "params": params,
        "source_bytes": source_bytes,
        "source_mib": source_bytes / 2**20,
        "engines": runs,
        "worst": worst,
        "acts": MAX_ACTS,
        "load_factor": LOAD_FACTOR,
    }
    out.update(verdict(source_bytes, w["init_ms"], w["mean_act_ms"], w["max_act_ms"]))
    return out


def fresh_module(hidden: int, seed: int = 20261015) -> tuple[str, int]:
    import torch

    from tank.v8.export_js import render_module
    from tank.v8.features import feature_dim
    from tank.v8.model import DecisionNet

    torch.manual_seed(seed)
    net = DecisionNet(feature_dim(), hidden)
    return render_module(net, "shield", fire_guard=True), sum(p.numel() for p in net.parameters())


def format_row(r: dict) -> str:
    engines = " | ".join(
        f"{e} init {v['init_ms']:.0f} ms, act {v['mean_act_ms']:.2f} ms (max {v['max_act_ms']:.1f})"
        for e, v in r["engines"].items()
    )
    failed = [k for k, ok in r["checks"].items() if not ok]
    status = "ok" if r["ok"] else "FAIL " + ",".join(failed)
    params = f"{r['params']:,}" if r["params"] is not None else "?"
    return (
        f"{r['label']}: params {params}, source {r['source_mib']:.3f} MiB | {engines} | "
        f"seat {r['seat_s']:.2f} s of {SEAT_CPU_S:g} ({r['worst']}, {r['acts']} acts, x{r['load_factor']:g}) {status}"
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--hidden", type=int, nargs="*", default=None, help=f"fresh nets at these widths (default {HIDDEN} 256)")
    p.add_argument("--module", type=Path, nargs="*", default=(), help="exported modules to measure")
    p.add_argument("--obs", type=int, default=200, help="observations timed per engine")
    p.add_argument("--engines", default=",".join(ENGINES))
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    engines = tuple(e for e in args.engines.split(",") if e)
    widths = args.hidden if args.hidden is not None else ([] if args.module else [HIDDEN, 256])
    obs = observations(args.obs)
    rows = []
    for hidden in widths:
        src, params = fresh_module(hidden)
        rows.append(measure(src, obs, engines, label=f"hidden {hidden}", params=params))
    for path in args.module:
        rows.append(measure(path.read_text(), obs, engines, label=str(path)))
    for r in rows:
        print(json.dumps(r) if args.json else format_row(r), flush=True)
    return 0 if all(r["ok"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
