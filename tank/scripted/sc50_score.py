"""Locked scorer for the sc50 stream-85_000_000 protocol.

Place delta is cand minus ref. Lower place is better, so a negative delta
favours sc50. Four rotations of one seed are one cluster. The primary label
is ``tank.scripted.labels.decide`` on sc50 versus sc1. The early-naked flag
uses ``labels.early_noninferiority`` and does not change that label.

Stars, kills, and deaths are descriptive. A star upper bound below 0 does not
block a place pass and does not change the place label.

The counts are soft. ``lineavoid_cmd_hash`` is the sanitized command on every
call whose observation meets shield down, skillCd > 0, tick < 400, and
Chebyshev distance to floor(center) <= 4. The lever is non-null only when
that hash differs and a tail go or turn rerouted around the enlarged avoid
set. Identical hashes, and a split whose line-avoid hash still matches, are
STOPPED-as-null. A command difference whose only substitution is a dead-end
aimOrWait is STOPPED-as-hold-like. A row that never meets the predicate and
still changes ``cmd_hash`` is II. ``closes_family`` stays false. This module
does not tip MAIN or TEST.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

from tank.scripted.labels import EARLY_MARGIN, Z, decide, early_noninferiority

SEEDS = 5400
SEED_BASE = 85_000_000
COUNTS = ("predicate", "reroute", "dead_end", "leave_take", "hold_take", "fire_skip")
RANGES = tuple((i, i + 899) for i in range(0, SEEDS, 900))
OUTCOME = ("place", "stars", "kills", "deaths", "early_naked", "stars_at_first_death")
REL = 1e-12


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _index(rows: list[dict], n: int) -> dict:
    by = {}
    for row in rows:
        key = (row["side"], int(row["seed"]), int(row["rot"]))
        if key in by:
            raise ValueError(f"duplicate row {key}")
        by[key] = row
    expect = {("cand", s, r) for s in range(n) for r in range(4)} | {
        ("ref", s, r) for s in range(n) for r in range(4)
    }
    if set(by) != expect:
        raise ValueError(f"row keys {len(by)} do not equal seeds 0..{n - 1} x 4 rotations x 2 sides")
    return by


def seed_means(by: dict, n: int, value) -> list[float]:
    out = []
    for s in range(n):
        ds = []
        for r in range(4):
            ds.append(value(by[("cand", s, r)]) - value(by[("ref", s, r)]))
        out.append(sum(ds) / 4.0)
    return out


def side_means(by: dict, n: int, side: str, value) -> list[float]:
    out = []
    for s in range(n):
        ds = [value(by[(side, s, r)]) for r in range(4)]
        out.append(sum(ds) / 4.0)
    return out


def cluster(xs: list[float]) -> dict:
    """Same mean and SE the harness stores. The SD is the n-1 sample deviation."""
    from tank.scripted.evaluate import mean as eval_mean
    from tank.scripted.evaluate import se as eval_se

    n = len(xs)
    if n < 2:
        raise ValueError("need at least 2 seeds")
    mu = eval_mean(xs)
    se = eval_se(xs)
    var = sum((x - mu) ** 2 for x in xs) / (n - 1)
    return {"n": n, "mean": mu, "sd": math.sqrt(var), "se": se, "ub": mu + Z * se, "lb": mu - Z * se, "z": Z}


def _faults(by: dict, n: int) -> dict:
    out = {}
    for side in ("cand", "ref"):
        for field in ("errors", "fallbacks"):
            total = 0
            for s in range(n):
                for r in range(4):
                    v = by[(side, s, r)].get(field)
                    if v is None:
                        raise ValueError(f"missing {field} on {side} seed {s} rot {r}")
                    total += int(v)
            out[f"{side}_{field}"] = total
    return out


def _early(by: dict, n: int) -> dict:
    means = seed_means(by, n, lambda row: 1.0 if row["early_naked"] else 0.0)
    b = c = 0
    for s in range(n):
        for r in range(4):
            left = bool(by[("cand", s, r)]["early_naked"])
            right = bool(by[("ref", s, r)]["early_naked"])
            b += int(left and not right)
            c += int(right and not left)
    flag = early_noninferiority(b, c, n * 4, means)
    return {"seed": cluster(means), "paired_rows": n * 4, "only_cand": b, "only_ref": c, **flag}


def _differ(by: dict, n: int, fields) -> int:
    n_diff = 0
    for s in range(n):
        for r in range(4):
            a, b = by[("cand", s, r)], by[("ref", s, r)]
            if any(a.get(k) != b.get(k) for k in fields):
                n_diff += 1
    return n_diff


def _sum(by: dict, n: int, side: str, field: str) -> int:
    total = 0
    for s in range(n):
        for r in range(4):
            total += int(by[(side, s, r)].get(field) or 0)
    return total


def _localization(by: dict, n: int) -> int:
    """Rows whose candidate never meets the line-avoid predicate must keep sc1's cmd_hash."""
    bad = 0
    for s in range(n):
        for r in range(4):
            cand, ref = by[("cand", s, r)], by[("ref", s, r)]
            if int(cand.get("lineavoid_calls") or 0) == 0 and cand.get("cmd_hash") != ref.get("cmd_hash"):
                bad += 1
    return bad


def analyze(rows: list[dict], n: int = SEEDS) -> dict:
    by = _index(rows, n)
    full_differ = _differ(by, n, ("cmd_hash",))
    place = cluster(seed_means(by, n, lambda row: float(row["place"])))
    label = decide(place["mean"], place["se"], confirmatory=True, n_tests=1, cmd_identical=full_differ == 0)
    loc = _localization(by, n)
    if loc:
        label = dict(label)
        label["label"] = "II"
        label["promotable"] = False
        label["why"] = "a row that never meets the line-avoid predicate changed cmd_hash"
        label["localization_rows"] = loc
    stars = cluster(seed_means(by, n, lambda row: float(row["stars"])))
    kills = cluster(seed_means(by, n, lambda row: float(row["kills"])))
    deaths = cluster(seed_means(by, n, lambda row: float(row["deaths"])))

    def rows_pos(side: str, field: str) -> int:
        return sum(
            1 for s in range(n) for r in range(4) if int(by[(side, s, r)].get(field) or 0) > 0
        )

    mechanism = {}
    for side in ("cand", "ref"):
        for name in COUNTS:
            field = f"sc50_{name}"
            mechanism[f"{side}_{name}"] = _sum(by, n, side, field)
            mechanism[f"{side}_{name}_rows"] = rows_pos(side, field)
        mechanism[f"{side}_lineavoid_calls"] = _sum(by, n, side, "lineavoid_calls")
    return {
        "place": place,
        "label": label,
        "early": _early(by, n),
        "faults": _faults(by, n),
        "stars": stars,
        "kills": kills,
        "deaths": deaths,
        "stars_down": stars["ub"] < 0,
        "cand_place": cluster(side_means(by, n, "cand", lambda row: float(row["place"])))["mean"],
        "ref_place": cluster(side_means(by, n, "ref", lambda row: float(row["place"])))["mean"],
        "mechanism": mechanism,
        "cmd_rows_differ": full_differ,
        "lineavoid_cmd_rows_differ": _differ(by, n, ("lineavoid_cmd_hash",)),
        "localization_rows": loc,
        "outcome_rows_differ": _differ(by, n, OUTCOME),
        "paired_rows": n * 4,
    }


def agrees(a: float, b: float, rel: float = REL) -> bool:
    if a == b:
        return True
    denom = max(abs(a), abs(b))
    if denom == 0:
        return False
    return abs(a - b) / denom <= rel


def _load_rows(directory: Path, n: int) -> list[dict]:
    manifest = json.loads((directory / "manifest.json").read_text())
    rows = []
    for part in manifest["parts"]:
        path = directory / part["name"]
        if sha256_file(path) != part["sha256"]:
            raise ValueError(f"shard hash mismatch {path}")
        for line in path.read_text().splitlines():
            if line:
                rows.append(json.loads(line))
    if len(rows) != n * 8:
        raise ValueError(f"{directory} has {len(rows)} rows, expected {n * 8}")
    return rows


def _check_summary(summary: dict, prereg: dict, prereg_sha: str, ref_sha: str) -> None:
    if int(summary.get("seed_base", -1)) != int(prereg["seed_base"]):
        raise ValueError("summary seed_base does not match the preregistration")
    if int(summary.get("n_seeds", -1)) != int(prereg["seeds"]):
        raise ValueError("summary n_seeds does not match the preregistration")
    if summary.get("prereg_sha256") != prereg_sha:
        raise ValueError("summary prereg_sha256 does not match the preregistration file")
    cand = Path(summary["cand_spec"])
    ref = Path(summary["ref_spec"])
    if sha256_file(cand) != prereg["candidate_sha256"]:
        raise ValueError("candidate bytes do not match the preregistration")
    if sha256_file(ref) != ref_sha:
        raise ValueError("reference bytes do not match the locked comparison")
    for block in ("cand", "ref_same_seat"):
        for field in ("errors", "fallbacks"):
            if summary.get(block, {}).get(field) is None:
                raise ValueError(f"summary {block} {field} is missing")


def release_ready(measured: dict, budget_ok: bool) -> dict:
    """A place pass is not a tip. The lever is a reroute under the line-avoid hash.

    Stars and deaths stay descriptive. Dead-end aimOrWait counts are reported
    and do not replace that lever. ``stars_down`` does not select the status.
    """
    label = measured["label"]["label"]
    faults = measured["faults"]
    fault_hit = any(v != 0 for v in faults.values())
    early_flag = bool(measured["early"]["flag"])
    stars_down = bool(measured["stars_down"])
    mech = measured["mechanism"]
    full_differ = int(measured["cmd_rows_differ"])
    line_differ = int(measured["lineavoid_cmd_rows_differ"])
    loc = int(measured["localization_rows"])
    reroute = int(mech["cand_reroute"])
    dead_end = int(mech["cand_dead_end"])
    leave_take = int(mech["cand_leave_take"])
    hold_take = int(mech["cand_hold_take"])
    fire_skip = int(mech["cand_fire_skip"])
    lever = full_differ > 0 and line_differ > 0 and reroute > 0
    hold_like = (
        full_differ > 0 and line_differ > 0 and reroute == 0 and dead_end > 0
        and leave_take == 0 and hold_take == 0 and fire_skip == 0 and loc == 0
    )
    integrity = []
    for name in COUNTS:
        if int(mech[f"ref_{name}"]) > 0:
            integrity.append(f"sc1 counted sc50_{name}")
    if line_differ > 0 and reroute == 0 and dead_end == 0 and leave_take == 0 and hold_take == 0 and fire_skip == 0:
        integrity.append("line-avoid hash differs with no reroute and no dead-end aimOrWait")
    if leave_take > 0:
        integrity.append("candidate recorded a leave take under the line-avoid gate")
    if hold_take > 0:
        integrity.append("candidate recorded a hold take under the line-avoid gate")
    if fire_skip > 0:
        integrity.append("candidate recorded a fire skip under the line-avoid gate")
    reasons = []
    if fault_hit:
        reasons.append("errors or fallbacks are not zero")
    if not budget_ok:
        reasons.append("runtime budget is not ok")
    if loc:
        reasons.append("a row that never meets the line-avoid predicate changed cmd_hash")
    if label == "II" or full_differ == 0:
        reasons.append("commands match sc1 on every row")
    if line_differ == 0:
        reasons.append("command hashes do not diverge on line-avoid ticks")
        if reroute > 0 or dead_end > 0:
            reasons.append("reroute and dead-end counts do not make the lever non-null")
    if hold_like:
        reasons.append("STOPPED-as-hold-like: reroute takes are 0 and the only substitutions are dead-end aimOrWait")
    if label == "H":
        reasons.append("primary place label H")
    if label == "I":
        reasons.append("primary place label I")
    if label == "S+":
        if early_flag:
            reasons.append("early-naked flag vs sc1")
        if not lever and not hold_like:
            reasons.append("lever is null")
    reasons.extend(integrity)
    if fault_hit or not budget_ok:
        status = "NO-GO"
    elif label == "II" or full_differ == 0 or line_differ == 0:
        status = "STOPPED"
    elif integrity:
        status = "NO-GO"
    elif hold_like:
        status = "STOPPED"
    elif label == "H":
        status = "NO-GO_HARM"
    elif label == "I":
        status = "INCONCLUSIVE"
    elif early_flag:
        status = "BLOCKED"
    else:
        status = "PASS"
    return {
        "status": status,
        "release_ready": status == "PASS",
        "place_label": label,
        "reasons": reasons,
        "closes_family": False,
        "tip_main": False,
        "tip_test": False,
        "pa_may_test_tip": status == "PASS",
        "main_held": True,
        "early_flag_is_not_a_place_kill": True,
        "inconclusive_is_not_safety": label == "I",
        "stopped_as_null": status == "STOPPED" and line_differ == 0,
        "stopped_as_hold_like": status == "STOPPED" and hold_like,
        "stars_down": stars_down,
        "stars_are_descriptive": True,
        "deaths_are_descriptive": True,
        "stars_down_rule": "descriptive only; a star upper bound below 0 does not block PASS",
        "lever_non_null": lever,
        "lineavoid_cmd_rows_differ": line_differ,
        "localization_rows": loc,
        "integrity": integrity,
        "integrity_ok": not integrity,
        "predicate": int(mech["cand_predicate"]),
        "reroute": reroute,
        "dead_end": dead_end,
        "leave_take": leave_take,
        "hold_take": hold_take,
        "fire_skip": fire_skip,
        "reroute_is_the_lever": True,
        "dead_end_is_not_the_lever": True,
        "faults": faults,
        "early_margin": EARLY_MARGIN,
    }


def archive(full: Path, dest: Path, prereg_path: Path, ref_sha: str, n: int = SEEDS,
            ranges: tuple[tuple[int, int], ...] = RANGES) -> dict:
    prereg = json.loads(prereg_path.read_text())
    if int(prereg["seeds"]) != n:
        raise ValueError("archive seed count does not match the preregistration")
    covered = []
    for start, end in ranges:
        covered.extend(range(start, end + 1))
    if covered != list(range(n)):
        raise ValueError("archive ranges do not cover every locked seed once")
    source_sha = sha256_file(full)
    doc = json.loads(full.read_text())
    rows = doc.pop("rows")
    prereg_sha = hashlib.sha256(prereg_path.read_bytes()).hexdigest()
    _check_summary(doc, prereg, prereg_sha, ref_sha)
    by = _index(rows, n)
    dest.mkdir(parents=True, exist_ok=True)
    parts = []
    for start, end in ranges:
        name = f"rows-{start:04d}-{end:04d}.jsonl"
        lines = []
        for s in range(start, end + 1):
            for r in range(4):
                for side in ("cand", "ref"):
                    lines.append(json.dumps(by[(side, s, r)], separators=(",", ":")))
        path = dest / name
        path.write_text("\n".join(lines) + "\n")
        parts.append({"name": name, "seeds": [start, end], "rows": (end - start + 1) * 8,
                      "sha256": sha256_file(path), "bytes": path.stat().st_size})
    manifest = {
        "source_sha256": source_sha,
        "source_bytes": full.stat().st_size,
        "rows": n * 8,
        "parts": parts,
    }
    (dest / "summary.json").write_text(json.dumps(doc, indent=1) + "\n")
    (dest / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    return manifest


def score_dir(directory: Path, prereg_path: Path, ref_sha: str, n: int = SEEDS) -> dict:
    prereg = json.loads(prereg_path.read_text())
    summary = json.loads((directory / "summary.json").read_text())
    prereg_sha = hashlib.sha256(prereg_path.read_bytes()).hexdigest()
    _check_summary(summary, prereg, prereg_sha, ref_sha)
    measured = analyze(_load_rows(directory, n), n)
    harness_ok = all(agrees(summary[k], measured["place"][field])
                     for k, field in (("mean_delta", "mean"), ("se_delta", "se"), ("ucb_delta", "ub")))
    if not harness_ok:
        raise ValueError(f"recomputed place does not match the harness summary in {directory}")
    if int(summary["cand"]["errors"]) != measured["faults"]["cand_errors"]:
        raise ValueError("recomputed errors do not match the harness summary")
    measured["harness_agreement"] = True
    measured["seed_base"] = summary["seed_base"]
    measured["recomputed_from_shards"] = True
    return measured


def main(argv=None) -> int:
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("archive")
    a.add_argument("--full", type=Path, required=True)
    a.add_argument("--dest", type=Path, required=True)
    a.add_argument("--prereg", type=Path, required=True)
    a.add_argument("--ref-sha", required=True)
    s = sub.add_parser("ready")
    s.add_argument("--primary", type=Path, required=True)
    s.add_argument("--prereg", type=Path, required=True)
    s.add_argument("--primary-sha", required=True)
    s.add_argument("--budget", type=Path, required=True)
    s.add_argument("--out", type=Path, required=True)
    args = p.parse_args(argv)
    if args.cmd == "archive":
        archive(args.full, args.dest, args.prereg, args.ref_sha)
        return 0
    measured = score_dir(args.primary, args.prereg, args.primary_sha)
    budget = json.loads(args.budget.read_text())
    out = release_ready(measured, bool(budget.get("ok")))
    out["primary"] = measured
    out["budget_ok"] = bool(budget.get("ok"))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("status", "release_ready", "place_label", "reasons", "closes_family")}, indent=1))
    return 0 if out["status"] != "BROKEN" else 1


if __name__ == "__main__":
    raise SystemExit(main())
