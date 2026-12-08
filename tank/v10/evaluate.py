"""Paired offline evaluation on tank.sim (the estimator of docs/tank/EVALUATION.md).

One seed is one table ``[X, o1, o2, o3]`` played in four rotations with the same match seed;
X is the candidate in one arm and the reference in the other. The value of a seed is the mean
place of X over the rotations (1 best, 4 worst, shared ranks on ties). Delta = candidate -
reference; negative is better. SE is clustered by seed; UB = Delta + 1.645 SE.

    python3 -m tank.v10.evaluate --candidate v10:runs/x/weights/latest.bin:boost \\
        --reference js:tank/scripted/candidates/sc45.js --split dev --seeds 200 --pool anchors --out eval.json

A player is ``v10:<weights.bin>[:loadout[:sample|argmax]]`` or ``js:<file>``.
The test split needs ``--prereg FILE`` and a block number; validation needs ``--allow-validation``.

``--field PLAYER`` (repeatable) replaces the scripted pool: the three opponents of each table
are drawn from these players by the same seeded draw, and their bytes enter the identity of the
rows file and of the report, so a resume or a merge never mixes two fields. With one player
every opponent is that player; with the reference's own weights as the field, the reference
places 2.5 when no ranks tie, and the candidate is read head-to-head against it
(docs/tank/V10_FINETUNE_PARADIGM.md, section 6.4).

With ``--out``, every finished seed is appended to ``<out>.rows.jsonl`` (``--rows`` names
another file). The same command run again skips the seeds already in that file, so a run that
died keeps what it had played. A dying Node host is restarted and its match replayed from the
seed (``rollout.Runner``); every host is also replaced after ``--recycle`` matches.
``--merge A.json B.json ...`` pools reports of disjoint seed ranges of one comparison into
the report a single run over their union gives (docs/tank/EVALUATION.md, section 11).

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
# Host lifetime for long runs. On gpu2gate1, 200-seed chunks (about 800 matches per host at
# --workers 2) finished and 1200-seed runs (2,400 to 4,800 matches per host) died with
# "host.js exited", one of them after 55 healthy minutes (docs/tank/traces/2026-12-02_finetune_warm).
RECYCLE = 400
RETRIES = 2
ROWS_KIND = "tank v10 paired rows"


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
    "strong_anchors": ["hunter", "rusher", "sc1", "sc35", "sc45", "sc51", "sniper", "v7"],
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


def field_roster(texts: list[str]) -> dict:
    """``{"f0": player, "f1": player, ...}``: the opponents of ``--field`` under the names the tables draw."""
    return {f"f{i}": player(text) for i, text in enumerate(texts)}


def tables(split: str, first: int, seeds: int, pool: list[str]):
    """(seed, [o1, o2, o3]) per table; the opponents depend on the seed only."""
    for i in range(first, first + seeds):
        seed = splits.seed(split, i)
        rng = random.Random(seed)
        yield seed, [rng.choice(pool) for _ in range(3)]


def _who(x: dict) -> dict:
    path = x["weights"] if x["kind"] == "v10" else x["file"]
    return {"kind": x["kind"], "sha256": file_sha(path), "loadout": x.get("loadout"), "mode": x.get("mode")}


def identity(arms: dict, split: str, first: int, seeds: int, pool: list[str], match: dict | None,
             variants: dict | None, field: dict | None = None) -> dict:  # fmt: skip
    """What a rows file belongs to: every arm's bytes, the seeds, the pool or field, and the engine."""
    ident = {"arms": {arm: _who(x) for arm, x in arms.items()}, "split": split, "first": first, "seeds": seeds,
             "pool": list(pool), "match": match or {}, "variants": variants or {}, "sim_sha256": sim_sha(),
             "agent_js_sha256": file_sha(AGENT_JS)}  # fmt: skip
    if field:
        ident["field"] = {name: _who(x) for name, x in field.items()}
    return ident


def load_rows(path: str, ident: dict) -> dict:
    """Finished ``(seed, arm)`` records of ``path``; a torn last line is cut off the file.

    A file written for another comparison is refused, so a resume never mixes two evaluations.
    """
    recs: dict = {}
    if not os.path.exists(path):
        return recs
    with open(path, "rb") as f:
        raw = f.read()
    good = 0
    lines = raw.split(b"\n")
    for i, line in enumerate(lines):
        if not line.strip():
            if i < len(lines) - 1:
                good += len(line) + 1
            continue
        try:
            doc = json.loads(line)
        except ValueError:
            if i == len(lines) - 1 or not any(x.strip() for x in lines[i + 1 :]):
                break  # the write that was cut short
            raise SystemExit(f"{path}: line {i + 1} is not JSON")
        if i == 0:
            if doc.get("kind") != ROWS_KIND or doc.get("identity") != ident:
                raise SystemExit(f"{path} holds rows of another evaluation; move it away or pass another --rows")
        else:
            recs[(doc["seed"], doc["arm"])] = doc
        good += len(line) + 1
    if good < len(raw):
        with open(path, "r+b") as f:
            f.truncate(good)
    return recs


def _append(f, doc: dict) -> None:
    f.write(json.dumps(doc, separators=(",", ":")) + "\n")
    f.flush()
    os.fsync(f.fileno())


def play_arms(arms: dict, split: str, first: int, seeds: int, pool: list[str], workers: int = 0,
              match: dict | None = None, variants: dict | None = None, rows: str | None = None,
              retries: int = RETRIES, recycle: int = RECYCLE, field: dict | None = None) -> dict:  # fmt: skip
    """Every arm on the same tables. Returns ``{"records": {(seed, arm): record}, ...}``.

    One record is one arm on one seed: its place in each of the four rotations and the
    counts the report needs. With ``rows`` each record is appended to that file when its
    four matches are in, and records already there are not played again. With ``field``
    (``field_roster``) the names in ``pool`` are its players instead of scripted bots.
    """
    if field and not set(pool) <= set(field):
        raise ValueError(f"pool {sorted(set(pool) - set(field))} is not in the field {sorted(field)}")
    ident = identity(arms, split, first, seeds, pool, match, variants, field)
    recs = load_rows(rows, ident) if rows else {}
    resumed = len(recs)
    tasks = []
    for seed, opp in tables(split, first, seeds, pool):
        for arm, x in arms.items():
            if (seed, arm) in recs:
                continue
            for rot in range(4):
                seats = [dict(field[o]) if field else opponent(o) for o in opp]
                seats.insert(rot, dict(x))
                tasks.append({"seed": seed, "seats": seats, "collect": False, "variants": variants, "tag": [arm, rot, opp]})
    t0 = time.time()
    f = None
    if rows:
        new = not os.path.exists(rows) or os.path.getsize(rows) == 0
        f = open(rows, "a")
        if new:
            _append(f, {"kind": ROWS_KIND, "identity": ident})
    partial: dict = {}
    pl = Pool(workers, match, retries=retries, recycle=recycle) if tasks else None
    try:
        for out in pl.run(tasks) if pl else ():
            arm, rot, opp = out["tag"]
            key = (out["seed"], arm)
            rec = partial.setdefault(key, {"seed": out["seed"], "arm": arm, "opp": opp, "place": [None] * 4, "errors": 0,
                                           "faults": 0, "left": 0, "first": 0.0, "points": 0, "host_restarts": []})  # fmt: skip
            rec["place"][rot] = 1 + out["placement"][rot]
            rec["errors"] += sum(1 for e in out["errors"] if e[1] == rot)
            rec["faults"] += out["faults"][rot]
            rec["left"] += bool(out["left"][rot])
            rec["points"] += out["points"][rot]
            if out["placement"][rot] == 0:
                rec["first"] += 1.0 / sum(1 for r in out["placement"] if r == 0)
            rec["host_restarts"] += out.get("host_restarts", [])
            if None not in rec["place"]:
                recs[key] = partial.pop(key)
                if f:
                    _append(f, rec)
    finally:
        if pl:
            pl.close()
        if f:
            f.close()
    return {"records": recs, "resumed": resumed, "seconds": round(time.time() - t0, 1)}


def summarize(recs: dict, cand: str = "cand", ref: str = "ref") -> dict:
    """The paired estimator of ``cand`` against ``ref`` over the seeds both arms finished."""
    seeds = sorted({s for s, a in recs if a == cand} & {s for s, a in recs if a == ref})
    n = len(seeds)
    if n == 0:
        raise ValueError(f"no seed has both {cand} and {ref}")
    diffs = [sum(recs[(s, cand)]["place"]) / 4 - sum(recs[(s, ref)]["place"]) / 4 for s in seeds]
    delta = sum(diffs) / n
    sd = math.sqrt(sum((d - delta) ** 2 for d in diffs) / (n - 1)) if n > 1 else float("nan")
    se = sd / math.sqrt(n) if n > 1 else float("nan")
    arms = {"cand": cand, "ref": ref}
    counts, by_opp = {}, {}
    for label, arm in arms.items():
        c = {"errors": 0, "faults": 0, "left": 0, "first": 0.0, "points": 0, "matches": 0, "place": 0, "restarts": 0}
        opp: dict = {}
        for s in seeds:
            r = recs[(s, arm)]
            for k in ("errors", "faults", "left", "first", "points"):
                c[k] += r[k]
            c["matches"] += 4
            c["place"] += sum(r["place"])
            c["restarts"] += len(r.get("host_restarts") or [])
            for o in set(r["opp"]):
                opp.setdefault(o, []).extend(r["place"])
        counts[label], by_opp[label] = c, opp
    return {
        "n_seeds": n, "matches_per_arm": 4 * n, "delta": delta, "se": se, "sd": sd,
        "ub": delta + 1.645 * se, "lb": delta - 1.645 * se,
        "place": {a: counts[a]["place"] / (4 * n) for a in counts},
        "win_rate": {a: counts[a]["first"] / counts[a]["matches"] for a in counts},
        "mean_points": {a: counts[a]["points"] / counts[a]["matches"] for a in counts},
        "errors": {a: counts[a]["errors"] for a in counts}, "faults": {a: counts[a]["faults"] for a in counts},
        "forfeits": {a: counts[a]["left"] for a in counts},
        "place_by_opponent_present": {a: {o: [round(sum(v) / len(v), 4), len(v)] for o, v in sorted(by_opp[a].items())} for a in by_opp},
        "host_restarts": {a: counts[a]["restarts"] for a in counts},
    }  # fmt: skip


def paired(cand: dict, ref: dict, split: str, first: int, seeds: int, pool: list[str], workers: int = 0,
           match: dict | None = None, variants: dict | None = None, rows: str | None = None,
           retries: int = RETRIES, recycle: int = RECYCLE, field: dict | None = None) -> dict:  # fmt: skip
    played = play_arms({"cand": cand, "ref": ref}, split, first, seeds, pool, workers, match, variants, rows, retries, recycle,
                       field=field)  # fmt: skip
    res = summarize(played["records"])
    res["resumed_records"] = played["resumed"]
    res["seconds"] = played["seconds"]
    return res


MERGE_SAME = ("kind", "version", "split", "pool", "field", "sha256", "sim_sha256", "agent_js_sha256", "variants", "prereg",
              "block")  # fmt: skip


def merge(reports: list[dict]) -> dict:
    """One report from paired reports of disjoint seed ranges of the same comparison.

    The pooled mean and the pooled ``n - 1`` variance of the per-seed differences are exact,
    so ``delta``, ``sd``, ``se``, ``ub`` and ``lb`` equal those of one run over the union of the
    ranges. ``place_by_opponent_present`` is pooled from the reports' 4-decimal means.
    """
    if len(reports) < 2:
        raise ValueError("--merge needs at least two reports")
    head = reports[0]
    for r in reports[1:]:
        for k in MERGE_SAME:
            if r.get(k) != head.get(k):
                raise ValueError(f"reports differ in {k}: {head.get(k)!r} and {r.get(k)!r}")
    if head.get("split") == "test":
        raise ValueError("a test-split run is one preregistered block and is not merged")
    if head.get("gate") or any(r.get("gate") for r in reports):
        raise ValueError("a gate report is read on its own run")
    spans = sorted((r["first"], r["first"] + r["n_seeds"]) for r in reports)
    for (a0, a1), (b0, b1) in zip(spans, spans[1:]):
        if b0 < a1:
            raise ValueError(f"seed ranges [{a0}, {a1}) and [{b0}, {b1}) overlap")
    for r in reports:
        if r["n_seeds"] < 2 or r["matches_per_arm"] != 4 * r["n_seeds"]:
            raise ValueError("every report needs at least two seeds and four matches per seed and arm")
    n = sum(r["n_seeds"] for r in reports)
    delta = sum(r["n_seeds"] * r["delta"] for r in reports) / n
    ss = sum((r["n_seeds"] - 1) * r["sd"] ** 2 + r["n_seeds"] * (r["delta"] - delta) ** 2 for r in reports)
    sd = math.sqrt(ss / (n - 1))
    se = sd / math.sqrt(n)
    w = lambda key, arm: sum(r["n_seeds"] * r[key][arm] for r in reports) / n  # noqa: E731
    total = lambda key, arm: sum(r[key][arm] for r in reports)  # noqa: E731
    by_opp = {}
    for arm in ("cand", "ref"):
        pooled: dict = {}
        for r in reports:
            for o, (m, k) in r["place_by_opponent_present"][arm].items():
                s = pooled.setdefault(o, [0.0, 0])
                s[0] += m * k
                s[1] += k
        by_opp[arm] = {o: [round(s / k, 4), k] for o, (s, k) in sorted(pooled.items())}
    out = {k: head.get(k) for k in ("kind", "version", "split", "pool", "candidate", "reference", "sha256", "sim_sha256",
                                    "agent_js_sha256", "prereg", "block", "variants", "reading")}  # fmt: skip
    if head.get("field"):
        out["field"] = head["field"]
    out.update({
        "first": spans[0][0], "seed_ranges": [list(s) for s in spans],
        "contiguous": all(a1 == b0 for (_, a1), (b0, _) in zip(spans, spans[1:])),
        "n_seeds": n, "matches_per_arm": 4 * n, "delta": delta, "se": se, "sd": sd,
        "ub": delta + 1.645 * se, "lb": delta - 1.645 * se,
        "place": {a: w("place", a) for a in ("cand", "ref")},
        "win_rate": {a: w("win_rate", a) for a in ("cand", "ref")},
        "mean_points": {a: w("mean_points", a) for a in ("cand", "ref")},
        "errors": {a: total("errors", a) for a in ("cand", "ref")},
        "faults": {a: total("faults", a) for a in ("cand", "ref")},
        "forfeits": {a: total("forfeits", a) for a in ("cand", "ref")},
        "place_by_opponent_present": by_opp,
        "seconds": round(sum(r.get("seconds", 0.0) for r in reports), 1),
        "merged_from": [{"first": r["first"], "n_seeds": r["n_seeds"], "delta": r["delta"], "sd": r["sd"], "ub": r["ub"]} for r in reports],
    })  # fmt: skip
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--candidate")
    ap.add_argument("--reference")
    ap.add_argument("--split", default="dev", choices=["dev", "validation", "test", "smoke"])
    ap.add_argument("--first", type=int, default=0, help="first index inside the split")
    ap.add_argument("--seeds", type=int, default=200)
    ap.add_argument("--pool", choices=sorted(POOLS), help="scripted opponents (default anchors)")
    ap.add_argument("--field", action="append", default=[], metavar="PLAYER",
                    help="draw the opponents from these players instead of a pool (repeatable); replaces --pool")
    ap.add_argument("--workers", type=int, default=0)
    ap.add_argument("--allow-validation", action="store_true")
    ap.add_argument("--prereg", help="preregistration file; required for the test split")
    ap.add_argument("--block", type=int, help="test block number (2,000 seeds each); required for the test split")
    ap.add_argument("--variant", action="append", default=[], metavar="KEY=VALUE",
                    help="play under an alternative of a rule the official material cannot settle (tank.sim.arena.VARIANTS)")
    ap.add_argument("--gate", choices=[LEARNING_GATE["name"]], help="also read this gate (needs --run)")
    ap.add_argument("--run", help="run directory of the candidate, for --gate")
    ap.add_argument("--out")
    ap.add_argument("--rows", help="per-seed rows file to append to and resume from (default <out>.rows.jsonl)")
    ap.add_argument("--no-rows", action="store_true", help="keep no rows file")
    ap.add_argument("--recycle", type=int, default=RECYCLE, help="replace each Node host after this many matches (0: never)")
    ap.add_argument("--retries", type=int, default=RETRIES, help="replays of a match whose host died")
    ap.add_argument("--merge", nargs="+", metavar="REPORT", help="pool these reports of disjoint seed ranges")
    args = ap.parse_args()
    if args.merge:
        docs = []
        for path in args.merge:
            with open(path) as f:
                docs.append(json.load(f))
        try:
            report = merge(docs)
        except ValueError as exc:
            raise SystemExit(f"--merge: {exc}")
        report["merged_files"] = [{"file": os.path.basename(p), "sha256": file_sha(p)} for p in args.merge]
        text = json.dumps(report, indent=1)
        if args.out:
            with open(args.out, "w") as f:
                f.write(text + "\n")
        print(text)
        return
    if not args.candidate or not args.reference:
        raise SystemExit("--candidate and --reference are needed (or --merge)")
    if args.field and args.pool:
        raise SystemExit("--field replaces --pool; pass one of them")
    args.pool = "field" if args.field else args.pool or "anchors"
    variants = {}
    for item in args.variant:
        key, _, value = item.partition("=")
        options = {str(v): v for v in VARIANTS.get(key, ())}
        if value not in options:
            raise SystemExit(f"--variant {item}: choose {key}= one of {sorted(options)}" if options else f"unknown variant {key}")
        variants[key] = options[value]
    mismatch = splits.refusal()
    if mismatch:
        raise SystemExit(mismatch)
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
    field = field_roster(args.field) if args.field else None
    rows = None if args.no_rows else args.rows or (args.out + ".rows.jsonl" if args.out else None)
    res = paired(cand, ref, args.split, first, seeds, list(field) if field else POOLS[args.pool], args.workers,
                 variants=variants or None, rows=rows, retries=args.retries, recycle=args.recycle, field=field)  # fmt: skip
    res["rows_file"] = os.path.basename(rows) if rows else None
    sha = {k: _who(p)["sha256"] for k, p in (("candidate", cand), ("reference", ref))}
    if field:
        sha["field"] = [_who(p)["sha256"] for p in field.values()]
    report = {
        "kind": "tank v10 paired evaluation", "version": VERSION, "split": args.split, "first": first, "pool": args.pool,
        **({"field": args.field} if field else {}),
        "candidate": args.candidate, "reference": args.reference, "sha256": sha,
        "sim_sha256": sim_sha(), "agent_js_sha256": file_sha(AGENT_JS), "prereg": args.prereg, "block": args.block, "variants": variants,
        "reading": f"delta = candidate - reference mean place; negative is better; offline place against this {'field' if field else 'pool'} only",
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
