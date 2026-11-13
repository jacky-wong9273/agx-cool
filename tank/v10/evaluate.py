"""Paired offline evaluation on tank.sim (the estimator of docs/tank/EVALUATION.md).

One seed is one table ``[X, o1, o2, o3]`` played in four rotations with the same match seed;
X is the candidate in one arm and the reference in the other. The value of a seed is the mean
place of X over the rotations (1 best, 4 worst, shared ranks on ties). Delta = candidate -
reference; negative is better. SE is clustered by seed; UB = Delta + 1.645 SE.

    python3 -m tank.v10.evaluate --candidate v10:runs/x/weights/latest.bin:boost \\
        --reference js:tank/scripted/candidates/sc45.js --split dev --seeds 200 --pool anchors --out eval.json

A player is ``v10:<weights.bin>[:loadout[:sample|argmax]]`` or ``js:<file>``.
The test split needs ``--prereg FILE`` and a block number; validation needs ``--allow-validation``.

``--gate stage1_learning --run <probe run>`` reads the Stage 1 learning gate: the latest
weights of a ``probe`` run, on the first 200 or more dev seeds against three controller bots,
must reach a mean place below 2.3 (2.5 is what an equal player gets). The report then carries
a ``gate`` block that ``preflight.py`` accepts for the main run.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import time

from tank.sim.arena import VARIANTS

from . import VERSION, splits
from .rollout import Pool
from .spec import REPO
from .spec import AGENT_JS
from .train import file_sha, sim_sha

LEARNING_GATE = {"name": "stage1_learning", "place": 2.3, "seeds": 200, "split": "dev", "pool": "controller"}


def learning_gate(args, cand: dict, res: dict) -> dict:
    """The Stage 1 learning gate of a probe run; ``passed`` only for the conditions the gate names."""
    g = LEARNING_GATE
    why = []
    run = {}
    try:
        with open(os.path.join(args.run or "", "run.json")) as f:
            meta = json.load(f)
        run = {"stage": meta.get("stage"), "trained_decisions": meta.get("trained_decisions"), "seed": meta.get("config", {}).get("seed"),
               "latest_weights_sha256": meta.get("latest_weights_sha256")}  # fmt: skip
        if cand.get("kind") != "v10" or meta.get("latest_weights_sha256") != file_sha(cand["weights"]):
            why.append("the candidate is not the latest weights of --run")
        if meta.get("stage") != "probe":
            why.append(f"the run is stage {meta.get('stage')}, the gate is read on a probe run")
    except (OSError, ValueError):
        why.append("--run with a run.json is needed")
    if args.split != g["split"] or args.first != 0 or res["n_seeds"] < g["seeds"] or args.pool != g["pool"]:
        why.append(f"the gate is read on the first {g['seeds']} or more {g['split']} seeds against pool {g['pool']}")
    if args.variant:
        why.append("the gate is read under the default rules")
    if res["errors"]["cand"] or res["forfeits"]["cand"]:
        why.append("the candidate threw or forfeited")
    place = res["place"]["cand"]
    return {"name": g["name"], "rule": f"mean place of the probe run's latest weights below {g['place']} on the first {g['seeds']} dev seeds "
                                       "against three controller bots", "place": place, "limit": g["place"], "seeds": res["n_seeds"], "run": run,
            "within_limit": bool(place < g["place"]), "passed": bool(place < g["place"]) and not why, "note": "; ".join(why)}  # fmt: skip

POOLS = {
    "anchors": sorted(splits.ANCHORS),
    "holdout": sorted(splits.HOLDOUT),
    "controller": ["controller"],
    "calibration": ["controller", "rusher", "sniper", "v5", "v6", "v7", "hunter", "sc1", "sc35"],
}


def player(text: str, learn: bool = False) -> dict:
    kind, _, rest = text.partition(":")
    if kind == "js":
        path = rest if os.path.isabs(rest) else os.path.join(REPO, rest)
        return {"kind": "js", "file": path, "name": os.path.basename(rest)}
    if kind == "v10":
        parts = rest.split(":")
        return {"kind": "v10", "weights": os.path.abspath(parts[0]), "loadout": parts[1] if len(parts) > 1 else "shield",
                "mode": parts[2] if len(parts) > 2 else "sample", "name": "v10:" + os.path.basename(parts[0])}  # fmt: skip
    raise ValueError(f"player {text!r}: expected v10:<weights>[:loadout[:mode]] or js:<file>")


def opponent(name: str) -> dict:
    files = {**splits.ANCHORS, **splits.HOLDOUT}
    return {"kind": "js", "file": os.path.join(REPO, files[name]), "name": name}


def tables(split: str, first: int, seeds: int, pool: list[str]):
    """(seed, [o1, o2, o3]) per table; the opponents depend on the seed only."""
    for i in range(first, first + seeds):
        seed = splits.seed(split, i)
        rng = random.Random(seed)
        yield seed, [rng.choice(pool) for _ in range(3)]


def paired(cand: dict, ref: dict, split: str, first: int, seeds: int, pool: list[str], workers: int = 0,
           match: dict | None = None, variants: dict | None = None) -> dict:  # fmt: skip
    tasks = []
    for seed, opp in tables(split, first, seeds, pool):
        for arm, x in (("cand", cand), ("ref", ref)):
            for rot in range(4):
                seats = [opponent(o) for o in opp]
                seats.insert(rot, dict(x))
                tasks.append({"seed": seed, "seats": seats, "collect": False, "variants": variants, "tag": [arm, rot, opp]})
    place = {"cand": {}, "ref": {}}
    by_opp = {"cand": {}, "ref": {}}
    counts = {arm: {"errors": 0, "faults": 0, "left": 0, "first": 0.0, "points": 0, "matches": 0} for arm in place}
    pl = Pool(workers, match)
    t0 = time.time()
    try:
        for out in pl.run(tasks):
            arm, rot, opp = out["tag"]
            p = 1 + out["placement"][rot]
            place[arm].setdefault(out["seed"], []).append(p)
            c = counts[arm]
            c["matches"] += 1
            c["errors"] += sum(1 for e in out["errors"] if e[1] == rot)
            c["faults"] += out["faults"][rot]
            c["left"] += bool(out["left"][rot])
            c["points"] += out["points"][rot]
            if out["placement"][rot] == 0:
                c["first"] += 1.0 / sum(1 for r in out["placement"] if r == 0)
            for o in set(opp):
                by_opp[arm].setdefault(o, []).append(p)
    finally:
        pl.close()
    seeds_sorted = sorted(place["cand"])
    diffs = [sum(place["cand"][s]) / 4 - sum(place["ref"][s]) / 4 for s in seeds_sorted]
    n = len(diffs)
    delta = sum(diffs) / n
    sd = math.sqrt(sum((d - delta) ** 2 for d in diffs) / (n - 1)) if n > 1 else float("nan")
    se = sd / math.sqrt(n) if n > 1 else float("nan")
    mean = lambda arm: sum(sum(v) for v in place[arm].values()) / (4 * n)  # noqa: E731
    return {
        "n_seeds": n, "matches_per_arm": 4 * n, "delta": delta, "se": se, "sd": sd,
        "ub": delta + 1.645 * se, "lb": delta - 1.645 * se,
        "place": {"cand": mean("cand"), "ref": mean("ref")},
        "win_rate": {a: counts[a]["first"] / counts[a]["matches"] for a in counts},
        "mean_points": {a: counts[a]["points"] / counts[a]["matches"] for a in counts},
        "errors": {a: counts[a]["errors"] for a in counts}, "faults": {a: counts[a]["faults"] for a in counts},
        "forfeits": {a: counts[a]["left"] for a in counts},
        "place_by_opponent_present": {a: {o: [round(sum(v) / len(v), 4), len(v)] for o, v in sorted(by_opp[a].items())} for a in by_opp},
        "seconds": round(time.time() - t0, 1),
    }  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--reference", required=True)
    ap.add_argument("--split", default="dev", choices=["dev", "validation", "test", "smoke"])
    ap.add_argument("--first", type=int, default=0, help="first index inside the split")
    ap.add_argument("--seeds", type=int, default=200)
    ap.add_argument("--pool", default="anchors", choices=sorted(POOLS))
    ap.add_argument("--workers", type=int, default=0)
    ap.add_argument("--allow-validation", action="store_true")
    ap.add_argument("--prereg", help="preregistration file; required for the test split")
    ap.add_argument("--block", type=int, help="test block number (2,000 seeds each); required for the test split")
    ap.add_argument("--variant", action="append", default=[], metavar="KEY=VALUE",
                    help="play under an alternative of a rule the official material cannot settle (tank.sim.arena.VARIANTS)")
    ap.add_argument("--gate", choices=[LEARNING_GATE["name"]], help="also read this gate (needs --run)")
    ap.add_argument("--run", help="run directory of the candidate, for --gate")
    ap.add_argument("--out")
    args = ap.parse_args()
    variants = {}
    for item in args.variant:
        key, _, value = item.partition("=")
        options = {str(v): v for v in VARIANTS.get(key, ())}
        if value not in options:
            raise SystemExit(f"--variant {item}: choose {key}= one of {sorted(options)}" if options else f"unknown variant {key}")
        variants[key] = options[value]
    if splits.check():
        raise SystemExit("SPLIT_LOCK.json does not match the working tree")
    first, seeds = args.first, args.seeds
    if args.split == "validation" and not args.allow_validation:
        raise SystemExit("validation is for checkpoint choice only: pass --allow-validation")
    if args.split == "test":
        if not args.prereg or args.block is None:
            raise SystemExit("the test split needs --prereg FILE and --block N")
        if args.block in splits.load()["test_blocks_consumed"]:
            raise SystemExit(f"test block {args.block} is already consumed")
        first, seeds = args.block * splits.TEST_BLOCK, min(seeds, splits.TEST_BLOCK)
    if args.pool == "holdout" and args.split in ("dev", "smoke"):
        raise SystemExit("held-out opponents are not played on dev or smoke seeds")
    cand, ref = player(args.candidate), player(args.reference)
    res = paired(cand, ref, args.split, first, seeds, POOLS[args.pool], args.workers, variants=variants or None)
    report = {
        "kind": "tank v10 paired evaluation", "version": VERSION, "split": args.split, "first": first, "pool": args.pool,
        "candidate": args.candidate, "reference": args.reference,
        "sha256": {k: file_sha(p["weights"] if p["kind"] == "v10" else p["file"]) for k, p in (("candidate", cand), ("reference", ref))},
        "sim_sha256": sim_sha(), "agent_js_sha256": file_sha(AGENT_JS), "prereg": args.prereg, "block": args.block, "variants": variants,
        "reading": "delta = candidate - reference mean place; negative is better; offline place against this pool only",
        **res,
    }  # fmt: skip
    if args.gate:
        report["gate"] = learning_gate(args, cand, res)
    text = json.dumps(report, indent=1)
    if args.out:
        with open(args.out, "w") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
