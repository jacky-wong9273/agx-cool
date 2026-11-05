"""Call-level checks of a module: parity with controller.js, throws, and the platform CPU budget.

    python3 -m tank.scripted.checks parity --matches 24          # sc.js defaults vs controller.js
    python3 -m tank.scripted.checks budget --module tank/scripted/candidates/sc1.js --matches 24

Calls are recorded from harness matches drawn from the tuning mixture, with
the module under test in the candidate seat, so they are the module's own
trajectories (``--record-as`` seats another bot instead).

``parity`` feeds one recorded stream to two modules (``callcheck.js``) and
requires every reply to be identical. ``budget`` times the module per call
on QuickJS (the ``quickjs`` pip build the 3.2 factor was measured against,
``tank.v8.budget``) and projects each recorded seat-match as

    (init + sum of its act calls) x PLATFORM_QUICKJS_FACTOR x LOAD_FACTOR

against the 10 s seat budget, plus the slowest call against 200 ms and init
against 2 s. The bar for a tip candidate here is the worst seat-match at or
under 3 s and 0 throws (``ok``). ``platform_ok`` drops the 3 s bar and keeps
the platform limits; it is the check for the unchanged v7 control files,
whose 600-call projection is about 4.5 s.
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

from tank.scripted.engine.constants import ACT_MS, INIT_MS, LOAD_FACTOR, PLATFORM_QUICKJS_FACTOR, SEAT_CPU_S, SOURCE_BYTES
from tank.scripted.harness import HERE, Bot, Bridge, play
from tank.scripted.pool import ROSTER, SC, draw_table, rotate

CALLCHECK = HERE / "callcheck.js"
SCALE = PLATFORM_QUICKJS_FACTOR * LOAD_FACTOR
BUDGET_BAR_S = 3.0
RECORD_SEED_BASE = 91_000_000


def record(bot: Bot, matches: int, path: Path, seed_base: int = RECORD_SEED_BASE) -> dict:
    """Play ``matches`` mixture tables with ``bot`` seated; write its calls as JSONL with reset markers."""
    bridge = Bridge()
    n = 0
    try:
        with path.open("w") as fh:
            for i in range(matches):
                rng = random.Random(seed_base + i)
                _kind, opps = draw_table(rng, holdout=True)
                r = rng.randrange(4)
                seats = rotate([bot] + [ROSTER[o] for o in opps], r)
                res = play(bridge, seats, seed_base + i, record=(r,))
                fh.write(json.dumps({"reset": (res["match_seed"] * 4 + r) & 0xFFFFFFFF}) + "\n")
                for o in res["obs"][r]:
                    fh.write(json.dumps(o, separators=(",", ":")) + "\n")
                    n += 1
    finally:
        bridge.close()
    return {"matches": matches, "calls": n, "seed_base": seed_base}


def callcheck(calls: Path, mod_a: Path, mod_b: Path | None = None, params_b: dict | None = None) -> dict:
    cmd = ["node", str(CALLCHECK), str(calls), str(mod_a)]
    with tempfile.TemporaryDirectory() as tmp:
        if mod_b is not None:
            cmd.append(str(mod_b))
            if params_b:
                pf = Path(tmp) / "params.json"
                pf.write_text(json.dumps(params_b))
                cmd.append(str(pf))
        out = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def quickjs_budget(src: str, calls: Path, params: dict | None = None) -> dict:
    """Per seat-match QuickJS CPU of ``src`` on the recorded calls, and the platform projection."""
    import quickjs

    prelude = f"var __SC_PARAMS = {json.dumps(params)};\n" if params else ""
    games, cur = [], None
    for line in calls.read_text().splitlines():
        o = json.loads(line)
        if "reset" in o:
            cur = []
            games.append(cur)
        else:
            cur.append(o)
    rows, worst_act, throws, total_calls = [], 0.0, 0, 0
    for obs in games:
        ctx = quickjs.Context()
        ctx.set_memory_limit(128 * 2**20)
        t0 = time.process_time()
        ctx.eval(prelude + src)
        init = (time.process_time() - t0) * 1000.0
        ctx.eval("var __OBS = []; function __step(s) { try { act(JSON.parse(s)); return 0; } catch (e) { return 1; } }")
        step = ctx.get("__step")
        acts = 0.0
        for o in obs:
            payload = json.dumps(o)
            t = time.process_time()
            throws += int(step(payload))
            dt = (time.process_time() - t) * 1000.0
            acts += dt
            worst_act = max(worst_act, dt)
        total_calls += len(obs)
        rows.append({"calls": len(obs), "init_ms": init, "acts_ms": acts})
    seat_s = [(r["init_ms"] + r["acts_ms"]) * SCALE / 1000.0 for r in rows]
    mean_act = sum(r["acts_ms"] for r in rows) / max(1, total_calls)
    max_init = max(r["init_ms"] for r in rows)
    out = {
        "engine": "quickjs (pip quickjs 1.19.4), includes JSON.parse of each observation",
        "scale": SCALE,
        "seat_matches": len(rows),
        "calls": total_calls,
        "throws": throws,
        "source_bytes": len(src.encode()),
        "mean_act_ms": mean_act,
        "max_act_ms": worst_act,
        "max_init_ms": max_init,
        "seat_s_mean": sum(seat_s) / len(seat_s),
        "seat_s_max": max(seat_s),
        "seat_s_at_600_calls": (max_init + mean_act * 600) * SCALE / 1000.0,
        "checks": {
            "source": len(src.encode()) <= SOURCE_BYTES,
            "init": max_init * SCALE <= INIT_MS,
            "act": worst_act * SCALE <= ACT_MS,
            "seat": max(seat_s) <= SEAT_CPU_S,
            "seat_at_600_calls": (max_init + mean_act * 600) * SCALE / 1000.0 <= SEAT_CPU_S,
            "bar_3s": max(seat_s) <= BUDGET_BAR_S and (max_init + mean_act * 600) * SCALE / 1000.0 <= BUDGET_BAR_S,
            "no_throws": throws == 0,
        },
    }
    out["ok"] = all(out["checks"].values())
    out["platform_ok"] = all(v for k, v in out["checks"].items() if k != "bar_3s")
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("mode", choices=("parity", "budget"))
    p.add_argument("--matches", type=int, default=24)
    p.add_argument("--module", type=Path, default=SC)
    p.add_argument("--params", default=None, help="JSON params for --module (sc.js only)")
    p.add_argument("--record-as", default=None, help="roster bot to seat while recording (default: the module)")
    p.add_argument("--seed-base", type=int, default=RECORD_SEED_BASE)
    p.add_argument("--out", default=None)
    args = p.parse_args(argv)
    params = json.loads(args.params) if args.params else None
    with tempfile.TemporaryDirectory() as tmp:
        calls = Path(tmp) / "calls.jsonl"
        if args.mode == "parity":
            seat_bot = ROSTER[args.record_as or "controller"]
            rec = record(seat_bot, args.matches, calls, args.seed_base)
            res = callcheck(calls, Path(ROSTER["controller"].file), SC)
            report = {"mode": "parity", "a": "tank/baselines/controller.js", "b": "tank/scripted/sc.js (defaults)", "recorded_as": seat_bot.name, **rec, **res}
            ok = res["mismatches"] == 0 and res["throws_a"] == res["throws_b"]
        else:
            seat_bot = ROSTER[args.record_as] if args.record_as else Bot("cand", str(args.module.resolve()), tuple(sorted((params or {}).items())))
            rec = record(seat_bot, args.matches, calls, args.seed_base)
            res = quickjs_budget(args.module.read_text(), calls, params)
            report = {"mode": "budget", "module": str(args.module), "params": params, "recorded_as": seat_bot.name, **rec, **res}
            ok = res["ok"]
    print(json.dumps(report, indent=1))
    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
