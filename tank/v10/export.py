"""Build the deployable single-file strategy and check it.

    python3 -m tank.v10.export --weights runs/x/weights/latest.bin --run runs/x \\
        --loadout boost --mode argmax --out /tmp/tank_v10_export.js

Writes ``<out>`` (agent.js with the weights embedded as base64 float32) and
``<out>.check.json``. Nothing is submitted and ``tank/runscript.js`` is never written.

Checks (all recorded; ``gates_passed`` is true only if every one ran and passed):
  * source size against the 4 MiB platform limit and the 2 MiB project limit;
  * the exported file under Node gives the same packets as the training-time front end
    (agent.js with the binary weights) on every recorded observation;
  * the exported file under QuickJS (pip ``quickjs``, platform heap and stack limits) gives
    the same packets as under Node;
  * QuickJS time per call, projected to a 600-call seat at the planning factor 4.8;
  * malformed observations never throw and always return a packet the engine accepts;
  * a context that starts in the middle of a match (no map yet, rivals in view) answers in time.

The planning factor is an assumption (local QuickJS to platform x3.2, times 1.5 for load);
the platform timing has not been measured for v10.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import random
import statistics
import subprocess
import time

import numpy as np

from tank.sim.jshost import JsHost, JsPolicy
from tank.sim.match import Match
from tank.sim.packet import PacketFault, parse_packet

from . import VERSION, splits
from .spec import AGENT_JS, REPO, load

FACTOR = 4.8
CALLS = 600
LIMITS = {"source_bytes_platform": 4 * 2**20, "source_bytes_project": 2 * 2**20, "seat_cpu_s": 5.0, "call_ms": 50.0, "init_s": 1.0}
FORBIDDEN = ("tank/runscript.js", "poker/runscript.js")


def build(weights: np.ndarray, opts: dict, note: str) -> str:
    spec = load()
    if weights.size != spec["params"]:
        raise ValueError(f"{weights.size} weights, expected {spec['params']}")
    blob = np.asarray(weights, dtype="<f4").tobytes()
    with open(AGENT_JS) as f:
        agent = f.read()
    head = (f"// {VERSION} export. {note}\n"
            f"// weights sha256 {hashlib.sha256(blob).hexdigest()} ({weights.size} float32), agent.js sha256 "
            f"{hashlib.sha256(agent.encode()).hexdigest()}\n")  # fmt: skip
    return (head + 'var V10_WEIGHTS = "' + base64.b64encode(blob).decode() + '";\n'
            + "var V10_OPTS = " + json.dumps(opts, sort_keys=True) + ";\n" + agent)  # fmt: skip


def record(source: str, matches: int, first: int = 90_000) -> list[dict]:
    """Play the exported file under Node against anchors; keep its observations and packets."""
    out = []
    names = sorted(splits.ANCHORS)
    with JsHost() as host:
        for i in range(matches):
            seed = splits.seed("smoke", first + i)
            rng = random.Random(seed)
            seat = i % 4
            obs, packets = [], []

            class Tap(JsPolicy):
                def act(self, o):
                    p = super().act(o)
                    obs.append(o)
                    packets.append(p)
                    return p

            pol = []
            for s in range(4):
                if s == seat:
                    pol.append(Tap(host, f"x{s}", source=source, seed=seed))
                else:
                    pol.append(JsPolicy(host, f"x{s}", file=os.path.join(REPO, splits.ANCHORS[rng.choice(names)]), seed=seed + s))
            res = Match(seed, pol).run()
            info = host.call(f"x{seat}", "v10_info")
            out.append({"seed": seed, "seat": seat, "obs": obs, "packets": packets, "errors": res["errors"],
                        "faults": res["faults"][seat], "caught": info["stats"]["errors"]})  # fmt: skip
    return out


def check_training_front_end(weights: np.ndarray, opts: dict, runs: list[dict], tmp: str) -> dict:
    """agent.js with binary weights (the training path) against the recorded packets of the export."""
    path = os.path.join(tmp, "export_check_weights.bin")
    np.asarray(weights, dtype="<f4").tofile(path)
    same = total = 0
    with JsHost() as host:
        host.put("w", path)
        for r in runs:
            host.load("t", file=AGENT_JS, shared={"V10_WEIGHTS": "w"}, globals={"V10_OPTS": opts}, seed=r["seed"])
            for o, p in zip(r["obs"], r["packets"]):
                total += 1
                same += host.act("t", o).get("packet") == p
    os.remove(path)
    return {"observations": total, "equal": same, "passed": same == total and total > 0}


def check_quickjs(source: str, runs: list[dict]) -> dict:
    try:
        import quickjs
    except ImportError:
        return {"ran": False, "why": "pip package quickjs is not installed"}
    same = total = 0
    times, inits, throws = [], [], 0
    for r in runs:
        ctx = quickjs.Context()
        ctx.set_memory_limit(134217728)
        ctx.set_max_stack_size(1048576)
        t0 = time.perf_counter()
        ctx.eval(source)
        ctx.eval("function __call(s) { return JSON.stringify(act(JSON.parse(s))); }")
        call = ctx.get("__call")
        load_s = time.perf_counter() - t0
        for i, (o, p) in enumerate(zip(r["obs"], r["packets"])):
            text = json.dumps(o, separators=(",", ":"))
            t0 = time.perf_counter()
            try:
                got = json.loads(call(text))
            except Exception:
                throws += 1
                got = None
            dt = time.perf_counter() - t0
            if i == 0:
                inits.append(load_s + dt)  # source evaluation plus the first call (weights are decoded there)
            else:
                times.append(dt * 1000)
            total += 1
            same += got == p
    times.sort()
    mean = statistics.fmean(times)
    worst = times[-1]
    seat = (mean * CALLS / 1000 + max(inits)) * FACTOR
    return {
        "ran": True, "observations": total, "equal": same, "throws": throws,
        "local_ms_per_call": {"mean": round(mean, 4), "p50": round(times[len(times) // 2], 4),
                              "p99": round(times[int(len(times) * 0.99)], 4), "max": round(worst, 4)},
        "local_init_s_max": round(max(inits), 4),
        "includes": "JSON.parse of the observation and JSON.stringify of the packet inside QuickJS",
        "planning_factor": FACTOR, "calls_assumed": CALLS,
        "projected_seat_cpu_s": round(seat, 3), "projected_worst_call_ms": round(worst * FACTOR, 3),
        "projected_init_s": round(max(inits) * FACTOR, 3),
        "passed": {"equal": same == total and total > 0, "no_throws": throws == 0,
                   "seat_cpu": seat <= LIMITS["seat_cpu_s"], "worst_call": worst * FACTOR <= LIMITS["call_ms"],
                   "init": max(inits) * FACTOR <= LIMITS["init_s"]},
    }  # fmt: skip


def broken(obs: dict, rng: random.Random) -> list:
    """Malformed variants of one real observation."""
    out = [None, 7, "x", [], {}, {"tick": 1}]
    for key in obs:
        o = dict(obs)
        del o[key]
        out.append(o)
    for key in ("me", "rivals", "board", "shells", "pickups", "bombs", "events", "map"):
        for bad in (None, 3, "zz", [], {}, [None], [[]]):
            o = dict(obs)
            o[key] = bad
            out.append(o)
    me = obs["me"]
    for key in me:
        o = dict(obs)
        o["me"] = {k: v for k, v in me.items() if k != key}
        out.append(o)
    o = dict(obs)
    o["me"] = {**me, "cell": [10**6, -5]}
    out.append(o)
    o = dict(obs)
    o["size"] = 3
    out.append(o)
    text = json.dumps(obs)
    for _ in range(20):
        cut = rng.randrange(1, len(text))
        try:
            out.append(json.loads(text[:cut] + "}" * text[:cut].count("{")))
        except ValueError:
            pass
    return out


def check_faults(source: str, runs: list[dict]) -> dict:
    rng = random.Random(1)
    cases = throws = illegal = 0
    with JsHost() as host:
        for r in runs[:3]:
            picks = [r["obs"][0]] + [r["obs"][i] for i in sorted(rng.sample(range(1, len(r["obs"])), min(4, len(r["obs"]) - 1)))]
            for base in picks:
                for bad in broken(base, rng):
                    # a fresh context for a first observation, a warmed one otherwise
                    host.load("f", source=source, seed=1)
                    if not base["first"]:
                        host.act("f", r["obs"][0])
                    out = host.act("f", bad)
                    cases += 1
                    if "error" in out:
                        throws += 1
                        continue
                    try:
                        parse_packet(out["packet"], first=bool(base["first"]))
                    except PacketFault:
                        illegal += 1
    return {"cases": cases, "throws": throws, "illegal_packets": illegal, "passed": cases > 0 and throws == 0 and illegal == 0}


COLD_DRIVER = """
const vm = require("vm"), fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf8"), limit = Number(process.argv[3]), cases = JSON.parse(fs.readFileSync(0, "utf8"));
const out = [];
for (const text of cases) {
  const ctx = vm.createContext({ __obs: text });
  try { out.push({ packet: JSON.parse(vm.runInContext(src + "\\n;JSON.stringify(act(JSON.parse(__obs)))", ctx, { timeout: limit })) }); }
  catch (e) { out.push({ error: String(e && e.message || e) }); }
}
process.stdout.write(JSON.stringify(out));
"""


def check_cold(source: str, runs: list[dict], tmp: str, limit_ms: int = 2000) -> dict:
    """A context that starts in the middle of a match (no map, rivals in view) must answer, not loop or throw.

    The platform keeps one context per match, so this should never happen there; the check is here
    because an endless loop would cost the seat every later call. Each case has two seconds.
    """
    rng = random.Random(2)
    picks = []
    for r in runs[:3]:
        late = [o for o in r["obs"][1:] if "map" not in o]
        seen = [o for o in late if o["rivals"]]
        picks += rng.sample(seen, min(6, len(seen))) + rng.sample(late, min(4, len(late)))
    path, driver = os.path.join(tmp, "cold_source.js"), os.path.join(tmp, "cold_driver.js")
    with open(path, "w") as f:
        f.write(source)
    with open(driver, "w") as f:
        f.write(COLD_DRIVER)
    try:
        p = subprocess.run(["node", driver, path, str(limit_ms)], input=json.dumps([json.dumps(o) for o in picks]), capture_output=True,
                           text=True, timeout=30 + 3 * len(picks))  # fmt: skip
        results = json.loads(p.stdout)
    except (subprocess.TimeoutExpired, ValueError) as e:
        return {"cases": len(picks), "passed": False, "why": str(e)[:200]}
    finally:
        for x in (path, driver):
            os.remove(x)
    throws = [r["error"][:80] for r in results if "error" in r]
    illegal = 0
    for r in results:
        if "packet" in r:
            try:
                parse_packet(r["packet"], first=False)
            except PacketFault:
                illegal += 1
    return {"cases": len(picks), "with_rivals_in_view": sum(1 for o in picks if o["rivals"]),
            "timeouts_or_throws": len(throws), "illegal_packets": illegal, "errors": sorted(set(throws))[:3],
            "passed": len(picks) > 0 and not throws and illegal == 0}  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--run", help="run directory; its run.json says how much the weights were trained")
    ap.add_argument("--loadout", default="shield")
    ap.add_argument("--mode", default="argmax", choices=["argmax", "sample"])
    ap.add_argument("--temperature", type=float, default=1.0)
    ap.add_argument("--matches", type=int, default=24)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out_abs = os.path.abspath(args.out)
    if any(out_abs == os.path.join(REPO, f) for f in FORBIDDEN):
        raise SystemExit("refusing to write a live runscript")
    weights = np.fromfile(args.weights, dtype="<f4")
    trained, smoke, stage = None, False, None
    if args.run:
        with open(os.path.join(args.run, "run.json")) as f:
            meta = json.load(f)
        if meta["latest_weights_sha256"] == hashlib.sha256(weights.tobytes()).hexdigest():
            trained = meta["trained_decisions"]
            smoke = meta.get("stage", "smoke") == "smoke" or meta["config"].get("seed_stream") == "smoke"
            stage = meta.get("stage")
    note = ("UNTRAINED OR UNKNOWN TRAINING STATE: do not submit." if not trained
            else f"SMOKE RUN of {trained} decisions on smoke seeds: not a model, do not submit." if smoke
            else f"STAGE 1 PROBE RUN of {trained} decisions: a learning probe, not a candidate; do not submit." if stage == "probe"
            else f"trained on {trained} decisions (run.json).")  # fmt: skip
    opts = {"mode": args.mode, "loadout": args.loadout}
    if args.mode == "sample":
        opts["temperature"] = args.temperature
    source = build(weights, opts, note)
    with open(out_abs, "w") as f:
        f.write(source)
    # equality checks need a deterministic policy: the same file with mode argmax
    det_opts = {"mode": "argmax", "loadout": args.loadout}
    det = source if args.mode == "argmax" else build(weights, det_opts, note)
    runs = record(det, args.matches)
    size = len(source.encode())
    report = {
        "kind": "tank v10 export check", "version": VERSION, "file": os.path.basename(out_abs), "bytes": size,
        "sha256": hashlib.sha256(source.encode()).hexdigest(), "weights_sha256": hashlib.sha256(weights.tobytes()).hexdigest(),
        "trained_decisions": trained, "smoke_run": smoke, "stage": stage, "opts": opts, "limits": LIMITS,
        "equality_checked_with": "the exported file itself" if args.mode == "argmax" else "the same weights and code with mode argmax",
        "recorded": {"matches": len(runs), "observations": sum(len(r["obs"]) for r in runs),
                     "packet_faults": sum(r["faults"] for r in runs), "exceptions_caught_by_agent": sum(r["caught"] for r in runs),
                     "forfeits": sum(len(r["errors"]) for r in runs)},
        "size": {"passed": size <= LIMITS["source_bytes_project"]},
        "training_front_end": check_training_front_end(weights, det_opts, runs, os.path.dirname(out_abs)),
        "quickjs": check_quickjs(det, runs),
        "fault_injection": check_faults(source, runs),
        "cold_start": check_cold(source, runs, os.path.dirname(out_abs)),
    }  # fmt: skip
    q = report["quickjs"]
    rec = report["recorded"]
    report["gates_passed"] = bool(
        report["size"]["passed"] and report["training_front_end"]["passed"] and report["fault_injection"]["passed"]
        and report["cold_start"]["passed"]
        and q.get("ran") and all(q["passed"].values())
        and rec["packet_faults"] == 0 and rec["exceptions_caught_by_agent"] == 0 and rec["forfeits"] == 0
    )  # fmt: skip
    report["submit"] = "no: nothing is submitted by this tool" + (
        "; these weights are untrained" if not trained else "; these weights are from a smoke run" if smoke else "")
    with open(out_abs + ".check.json", "w") as f:
        json.dump(report, f, indent=1)
        f.write("\n")
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
