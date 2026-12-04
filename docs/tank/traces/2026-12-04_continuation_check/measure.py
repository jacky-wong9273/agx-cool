"""Local measurements for the review of the continuation's in-run check (docs/tank/V10_CONTINUATION_CHECK.md).

Every match is played on tank.sim with tank/v10/agent.js, on dev seeds only: no validation or
test seed is read. The players are our own league exports, recovered byte for byte from the
receipt commits in ACTORS and checked by sha256. The weights are written to a cache directory
outside the repository. Nothing is trained, exported, tipped or posted.

    git fetch origin cursor/tank-v10-observe-1100-main-tip-b8a5 cursor/tank-v10-wall-2123-main-tip-4b88 \\
        cursor/tank-v10-2e9-main-tip-26f0 cursor/tank-v10-finetune-main-tip-04f6
    python3 docs/tank/traces/2026-12-04_continuation_check/measure.py --workers 4

Parts are cached in --cache (one JSON per experiment), so a run that died continues; --only
plays the named experiments. The assembled file is measure.json next to this script.

E1 plays frozen tables as tank/v10/league.py builds them (three learner seats, one frozen seat
with boost and argmax) and reads the frozen seat's pairwise utility, the statistic of the
in-run check. Within E1 every condition plays the same seeds with the same frozen-seat
position, learner loadouts and rule variants, so conditions are compared seed by seed.

E2 and E3 are paired export-form readings: tank.v10.evaluate's own estimator (play_arms and
summarize), every v10 seat boost and argmax, four seat rotations per seed.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import math
import multiprocessing as mp
import os
import platform
import random
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, REPO)

import numpy as np  # noqa: E402

from tank.v10 import splits  # noqa: E402
from tank.v10.evaluate import POOLS, field_roster, play_arms, summarize  # noqa: E402
from tank.v10.league import SKILLS, frozen_seat  # noqa: E402
from tank.v10.rollout import REC, Runner  # noqa: E402
from tank.v10.state import utility  # noqa: E402

DEV_BASE = splits.STREAMS["dev"][0]
MATCH = {"map_size": 21, "max_ticks": 1200, "lives": 3}
# tank/v10/config.continue.json "variants": drawn per match, as the continuation's tables were
VARIANTS = {"crate_tries": [64, 7], "pierce_mixed_corner": ["steel", "destructible"]}

ACTORS = {
    "it1100": {
        "commit": "6f234e099cc30723b374f0092d20d4655fa73c2e",
        "branch": "cursor/tank-v10-observe-1100-main-tip-b8a5",
        "path": "docs/tank/traces/tank-v10-observe-1100-2026-11-19-main/tank_v10_export_observe.js",
        "export_sha256": "26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a",
        "weights_sha256": "243461ee7b12de926a94a6cf02d6dcd193c77dce997df673588a0a19b330797c",
        "iteration": 1100, "trained_decisions": 297636126, "what": "Stage 2 league, iteration 1100 (observe export)",
    },
    "it2123": {
        "commit": "b6ba4e55e2e1256fd2e29f483cfe41e7e1e63532",
        "branch": "cursor/tank-v10-wall-2123-main-tip-4b88",
        "path": "docs/tank/traces/tank-v10-wall-2123-2026-11-20-main/tank_v10_export_wall.js",
        "export_sha256": "f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a",
        "weights_sha256": "786d222c945927ebb19e209f52bb9058275ed3314955d879dd98d6bac675fdbe",
        "iteration": 2123, "trained_decisions": 576038551, "what": "Stage 2 league, iteration 2123 (live MAIN v11)",
    },
    "league": {
        "commit": "f29e5668c981ed66d8b422292e9cb774dfe8725c",
        "branch": "cursor/tank-v10-2e9-main-tip-26f0",
        "path": "docs/tank/traces/tank-v10-2e9-2026-11-30-main/tank_v10_export.js",
        "export_sha256": "0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe",
        "weights_sha256": "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4",
        "iteration": 7340, "trained_decisions": 2000107094,
        "what": "Stage 2 league, iteration 7340 (live MAIN v12; the continuation's start and the tip bar's reference)",
    },
    "v13": {
        "commit": "f19aa80cfbe744ce945a79a3a7e3a3a17b572814",
        "branch": "cursor/tank-v10-finetune-main-tip-04f6",
        "path": "docs/tank/traces/2026-12-02_v10_finetune_main_tip/tank_v10_finetune_export.js",
        "export_sha256": "3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04",
        "weights_sha256": "582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a",
        "iteration": None, "trained_decisions": 2000194298,
        "what": "the advantage fine-tune of the league weights, epoch 2 (live MAIN v13)",
    },
}

# Frozen tables. Each condition: learner actor, learner mode, temperature, learner loadouts; frozen actor.
E1 = {
    "start_sample_random": ("league", "sample", 1.0, "random", "league"),
    "start_sample_random_t0.9": ("league", "sample", 0.9, "random", "league"),
    "start_sample_random_t0.8": ("league", "sample", 0.8, "random", "league"),
    "start_argmax_random": ("league", "argmax", 1.0, "random", "league"),
    "start_sample_boost": ("league", "sample", 1.0, "boost", "league"),
    "start_argmax_boost": ("league", "argmax", 1.0, "boost", "league"),
    "it2123_sample_random_vs_it2123": ("it2123", "sample", 1.0, "random", "it2123"),
    "league_sample_random_vs_it2123": ("league", "sample", 1.0, "random", "it2123"),
    "it1100_sample_random_vs_it1100": ("it1100", "sample", 1.0, "random", "it1100"),
    "it2123_sample_random_vs_it1100": ("it2123", "sample", 1.0, "random", "it1100"),
}
E1_SEEDS = {"first": 10000, "start": 2000, "history": 1000}
E1_CONTRASTS = {
    # name: (condition, reference condition, what it isolates)
    "sharpening_t0.9": ("start_sample_random_t0.9", "start_sample_random", "learners at temperature 0.9: the same argmax"),
    "sharpening_t0.8": ("start_sample_random_t0.8", "start_sample_random", "learners at temperature 0.8: the same argmax"),
    "sampling_off": ("start_argmax_random", "start_sample_random", "learners play argmax; loadouts still random"),
    "loadout_boost": ("start_sample_boost", "start_sample_random", "learners play boost; still sampling"),
    "league_2123_to_7340": ("league_sample_random_vs_it2123", "it2123_sample_random_vs_it2123",
                            "learners trained 5,217 more league iterations than the frozen seat"),
    "league_1100_to_2123": ("it2123_sample_random_vs_it1100", "it1100_sample_random_vs_it1100",
                            "learners trained 1,023 more league iterations than the frozen seat"),
}

# Paired export-form readings: candidate, reference, opponents ("field:<actor>" or a scripted pool), dev range.
E2 = {
    "identity_field": ("league", "league", "field:league", 12000, 50),
    "v13_vs_league_field": ("v13", "league", "field:league", 12000, 600),
    "v13_vs_league_calibration": ("v13", "league", "pool:calibration", 12000, 600),
    "league_vs_it2123_field": ("league", "it2123", "field:it2123", 13000, 400),
    "league_vs_it2123_calibration": ("league", "it2123", "pool:calibration", 13000, 400),
    "it2123_vs_it1100_field": ("it2123", "it1100", "field:it1100", 13000, 400),
    "it2123_vs_it1100_calibration": ("it2123", "it1100", "pool:calibration", 13000, 400),
}


def recover(cache: str) -> dict:
    """``{name: path}`` of each actor's float32 blob, cut from its export at the receipt commit."""
    os.makedirs(cache, exist_ok=True)
    out = {}
    for name, a in ACTORS.items():
        path = os.path.join(cache, f"{name}.bin")
        if not (os.path.exists(path) and hashlib.sha256(open(path, "rb").read()).hexdigest() == a["weights_sha256"]):
            src = subprocess.run(["git", "-C", REPO, "show", f"{a['commit']}:{a['path']}"], capture_output=True, check=True).stdout
            if hashlib.sha256(src).hexdigest() != a["export_sha256"]:
                raise SystemExit(f"{name}: {a['path']} at {a['commit']} is not export {a['export_sha256']}")
            blob = base64.b64decode(re.search(rb'var V10_WEIGHTS = "([^"]+)"', src).group(1))
            if hashlib.sha256(blob).hexdigest() != a["weights_sha256"]:
                raise SystemExit(f"{name}: the weights in the export are not {a['weights_sha256']}")
            with open(path, "wb") as f:
                f.write(blob)
        out[name] = path
    return out


# ---- E1: frozen tables
_R: Runner | None = None


def _init() -> None:
    global _R
    _R = Runner(MATCH)


def table_draw(index: int) -> dict:
    """Frozen-seat position, learner loadouts and rule variants of a dev index; the same for every condition."""
    seed = splits.seed("dev", index)
    r = random.Random(seed)
    pos = r.randrange(4)
    loads = [r.choice(SKILLS) for _ in range(3)]
    variants = {k: r.choice(v) for k, v in sorted(VARIANTS.items())}
    return {"seed": seed, "pos": pos, "loads": loads, "variants": variants}


def _frozen(task: dict) -> dict:
    d = table_draw(task["index"])
    learners = []
    for ld in d["loads"]:
        s = {"kind": "v10", "weights": task["learner"], "loadout": ld if task["loadout"] == "random" else task["loadout"],
             "mode": task["mode"], "name": "current", "learn": task["mode"] == "sample"}  # fmt: skip
        if task["temperature"] != 1.0:
            s["temperature"] = task["temperature"]
        learners.append(s)
    seats = learners[:]
    seats.insert(d["pos"], frozen_seat(task["frozen"]))
    out = _R.play(d["seed"], seats, collect=False, variants=d["variants"])
    ent = n = 0.0
    for s, x in enumerate(seats):
        if x.get("learn"):
            rec = np.frombuffer(_R.host.call(f"v{s}", "v10_take"), dtype="<f4").reshape(-1, REC)
            ent += float(-rec[:, -1].astype(np.float64).sum())
            n += len(rec)
    pl = out["placement"]
    return {"index": task["index"], "u": utility(pl, d["pos"]), "place": 1 + pl[d["pos"]], "ent": ent, "n": n,
            "errors": len(out["errors"]), "faults": sum(out["faults"]), "ticks": out["ticks"]}  # fmt: skip


def mean_se(v: list[float]) -> tuple[float, float, float]:
    n = len(v)
    m = sum(v) / n
    var = sum((x - m) ** 2 for x in v) / (n - 1)
    return m, var, math.sqrt(var / n)


def run_e1(name: str, actors: dict, workers: int) -> dict:
    learner, mode, temp, loadout, frozen = E1[name]
    n = E1_SEEDS["start" if name.startswith("start_") else "history"]
    first = E1_SEEDS["first"]
    tasks = [{"index": i, "learner": actors[learner], "frozen": actors[frozen], "mode": mode, "temperature": temp, "loadout": loadout}
             for i in range(first, first + n)]  # fmt: skip
    t0 = time.time()
    with mp.get_context("spawn").Pool(workers, initializer=_init) as pool:
        rows = sorted(pool.imap_unordered(_frozen, tasks, chunksize=4), key=lambda r: r["index"])
    u = [r["u"] for r in rows]
    m, var, se = mean_se(u)
    decisions = sum(r["n"] for r in rows)
    return {
        "learner": learner, "learner_mode": mode, "learner_temperature": temp, "learner_loadouts": loadout,
        "frozen": frozen, "frozen_mode": "argmax", "frozen_loadout": "boost",
        "dev_indices": [first, first + n], "tables": n, "u_frozen_mean": m, "u_frozen_var": var, "u_frozen_se": se,
        "frozen_place_mean": sum(r["place"] for r in rows) / n,
        "learner_entropy_per_decision": decisions and sum(r["ent"] for r in rows) / decisions,
        "learner_sampled_decisions": int(decisions),
        "errors": sum(r["errors"] for r in rows), "faults": sum(r["faults"] for r in rows),
        "u_by_index": [[r["index"], round(r["u"], 6)] for r in rows],
        "seconds": round(time.time() - t0, 1),
    }  # fmt: skip


def e1_contrasts(parts: dict) -> dict:
    out = {}
    for name, (a, b, what) in E1_CONTRASTS.items():
        if a not in parts or b not in parts:
            continue
        ua, ub = dict(map(tuple, parts[a]["u_by_index"])), dict(map(tuple, parts[b]["u_by_index"]))
        common = sorted(set(ua) & set(ub))
        d = [ua[i] - ub[i] for i in common]
        m, var, se = mean_se(d)
        va, vb = parts[a]["u_frozen_var"], parts[b]["u_frozen_var"]
        unpaired = math.sqrt(va / parts[a]["tables"] + vb / parts[b]["tables"])
        ea, eb = parts[a]["learner_entropy_per_decision"], parts[b]["learner_entropy_per_decision"]
        out[name] = {
            "condition": a, "reference": b, "isolates": what, "tables": len(common),
            "diff": m, "se_paired": se, "z_paired": m / se if se else None, "se_unpaired": unpaired,
            "corr_across_conditions": (va + vb - var) / (2 * math.sqrt(va * vb)) if va and vb else None,
            "learner_entropy": [ea, eb], "entropy_change": (ea - eb) if ea and eb else None,
            "diff_per_nat_of_entropy": (m / (ea - eb)) if ea and eb and ea != eb else None,
        }  # fmt: skip
    return out


# ---- E2, E3: paired export-form readings
def player_of(actors: dict, name: str) -> dict:
    return {"kind": "v10", "weights": actors[name], "loadout": "boost", "mode": "argmax", "name": "v10:" + name}


def run_e2(name: str, actors: dict, workers: int) -> dict:
    cand, ref, opp, first, n = E2[name]
    kind, _, what = opp.partition(":")
    field = field_roster([f"v10:{actors[what]}:boost:argmax"]) if kind == "field" else None
    pool = list(field) if field else POOLS[what]
    arms = {"cand": player_of(actors, cand), "ref": player_of(actors, ref)}
    played = play_arms(arms, "dev", first, n, pool, workers, MATCH, None, None, field=field)
    recs = played["records"]
    res = summarize(recs)
    per_seed = []
    for s in sorted({s for s, _ in recs}):
        c, r = recs[(s, "cand")]["place"], recs[(s, "ref")]["place"]
        per_seed.append([s - DEV_BASE, sum(c) / 4 - sum(r) / 4, c, r])
    keep = ("n_seeds", "matches_per_arm", "delta", "se", "sd", "ub", "lb", "place", "win_rate", "mean_points", "errors", "faults",
            "forfeits", "host_restarts")  # fmt: skip
    return {
        "candidate": cand, "reference": ref, "opponents": opp, "dev_indices": [first, first + n], "players": "boost, argmax",
        **{k: res[k] for k in keep}, "seconds": played["seconds"],
        "per_seed": per_seed,
    }  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--cache", default="/tmp/tank_check_measure")
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--out", default=os.path.join(HERE, "measure.json"))
    args = ap.parse_args()
    if splits.refusal():
        raise SystemExit(splits.refusal())
    actors = recover(os.path.join(args.cache, "weights"))
    names = list(E1) + list(E2)
    for name in args.only if args.only is not None else names:
        part = os.path.join(args.cache, f"{name}.json")
        if os.path.exists(part):
            continue
        print(f"{name} ...", flush=True)
        res = run_e1(name, actors, args.workers) if name in E1 else run_e2(name, actors, args.workers)
        with open(part, "w") as f:
            json.dump(res, f)
        print(f"{name}: {json.dumps({k: v for k, v in res.items() if k not in ('u_by_index', 'per_seed')})}", flush=True)
    parts = {}
    for name in names:
        p = os.path.join(args.cache, f"{name}.json")
        if os.path.exists(p):
            with open(p) as f:
                parts[name] = json.load(f)
    e1 = {k: v for k, v in parts.items() if k in E1}
    doc = {
        "kind": "tank v10 continuation check review: local measurements",
        "script": "docs/tank/traces/2026-12-04_continuation_check/measure.py",
        "split": "dev only; index i is match seed 121,000,000 + i",
        "actors": {k: {kk: vv for kk, vv in a.items()} for k, a in ACTORS.items()},
        "agent_js_sha256": hashlib.sha256(open(os.path.join(REPO, "tank/v10/agent.js"), "rb").read()).hexdigest(),
        "sim_sha256": __import__("tank.sim.stamp", fromlist=["engine_sha"]).engine_sha(),
        "host": {"machine": platform.machine(), "python": platform.python_version(), "cpus": os.cpu_count(), "workers": args.workers},
        "E1_frozen_tables": e1,
        "E1_contrasts": e1_contrasts(e1),
        "E2_paired": {k: v for k, v in parts.items() if k in E2},
        "missing": [n for n in names if n not in parts],
    }
    with open(args.out, "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    print(f"wrote {args.out}; missing {doc['missing']}")


if __name__ == "__main__":
    main()
