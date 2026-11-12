"""Locked scorer for the sc51 stream-86_000_000 protocol.

Place delta is cand minus ref. Lower place is better, so a negative delta
favours sc51. Four rotations of one seed are one cluster. The primary label
is ``tank.scripted.labels.decide`` on sc51 versus live sc45. The early-naked
flag uses ``labels.early_noninferiority`` and does not change that label.

The lever is the kit-band cap. It is non-null only when sc51 refuses routes
in (8, 16] that sc45 still takes, short takes in [1, 8] remain, sc51 long
takes in that band are 0, sc45 long refusals are 0, and band mismatches are 0.
Identical command hashes, or a command-hash split whose kit-band counters
still match, are II / STOPPED-as-null. Stars, first-star tick, and stars at
first death are descriptive and do not rewrite the place label.

``closes_family`` stays false. This module does not tip MAIN or TEST and does
not edit ``tank/runscript.js``.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

from tank.scripted.labels import EARLY_MARGIN, Z, decide, early_noninferiority

SEEDS = 5400
SEED_BASE = 86_000_000
RANGES = tuple((i, i + 899) for i in range(0, SEEDS, 900))
OUTCOME = ("place", "stars", "kills", "deaths", "early_naked", "stars_at_first_death")
KIT_BAND = ("kit_long_take", "kit_long_refuse", "kit_band_mismatch")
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


def _optional_means(by: dict, n: int, field: str) -> list[float]:
    """Per-seed mean of (cand - ref) on rotations where both sides recorded the field."""
    out = []
    for s in range(n):
        ds = []
        for r in range(4):
            left = by[("cand", s, r)].get(field)
            right = by[("ref", s, r)].get(field)
            if left is None or right is None:
                continue
            ds.append(float(left) - float(right))
        if ds:
            out.append(sum(ds) / len(ds))
    return out


def _optional_cluster(by: dict, n: int, field: str) -> dict | None:
    xs = _optional_means(by, n, field)
    if len(xs) < 2:
        return None
    got = cluster(xs)
    got["rotations_compared"] = sum(
        1
        for s in range(n)
        for r in range(4)
        if by[("cand", s, r)].get(field) is not None and by[("ref", s, r)].get(field) is not None
    )
    return got


def _bands(by: dict, n: int) -> tuple[int, int]:
    """Rows whose long-band counters match, and rows where sc51 refuses a path sc45 takes."""
    match = 0
    moved = 0
    for s in range(n):
        for r in range(4):
            a, b = by[("cand", s, r)], by[("ref", s, r)]
            if all(int(a.get(k) or 0) == int(b.get(k) or 0) for k in KIT_BAND):
                match += 1
            if int(a.get("kit_long_refuse") or 0) > int(b.get("kit_long_refuse") or 0) and int(
                b.get("kit_long_take") or 0
            ) > int(a.get("kit_long_take") or 0):
                moved += 1
    return match, moved


def analyze(rows: list[dict], n: int = SEEDS) -> dict:
    by = _index(rows, n)
    place = cluster(seed_means(by, n, lambda row: float(row["place"])))
    cmd_rows = _differ(by, n, ("cmd_hash",))
    label = decide(place["mean"], place["se"], confirmatory=True, n_tests=1, cmd_identical=cmd_rows == 0)
    decide_label = label["label"]
    band_match_rows, moved_rows = _bands(by, n)
    behaviour_matches = band_match_rows == n * 4
    if behaviour_matches and decide_label != "II":
        label = dict(label)
        label["decide_place_label"] = decide_label
        label["label"] = "II"
        label["promotable"] = False
        label["why"] = "command hashes differ but kit-band behaviour matches on every row"
    elif "decide_place_label" not in label:
        label = dict(label)
        label["decide_place_label"] = decide_label
    stars = cluster(seed_means(by, n, lambda row: float(row["stars"])))
    kills = cluster(seed_means(by, n, lambda row: float(row["kills"])))
    deaths = cluster(seed_means(by, n, lambda row: float(row["deaths"])))
    first_star = _optional_cluster(by, n, "first_star_tick")
    sad = _optional_cluster(by, n, "stars_at_first_death")

    def rows_pos(side: str, field: str) -> int:
        return sum(1 for s in range(n) for r in range(4) if int(by[(side, s, r)].get(field) or 0) > 0)

    mechanism = {
        "cand_long_refuse": _sum(by, n, "cand", "kit_long_refuse"),
        "ref_long_refuse": _sum(by, n, "ref", "kit_long_refuse"),
        "cand_long_take": _sum(by, n, "cand", "kit_long_take"),
        "ref_long_take": _sum(by, n, "ref", "kit_long_take"),
        "cand_short_take": _sum(by, n, "cand", "kit_short_take"),
        "ref_short_take": _sum(by, n, "ref", "kit_short_take"),
        "cand_mismatch": _sum(by, n, "cand", "kit_band_mismatch"),
        "ref_mismatch": _sum(by, n, "ref", "kit_band_mismatch"),
        "cand_long_refuse_rows": rows_pos("cand", "kit_long_refuse"),
        "cand_short_take_rows": rows_pos("cand", "kit_short_take"),
        "ref_long_take_rows": rows_pos("ref", "kit_long_take"),
        "ref_long_refuse_rows": rows_pos("ref", "kit_long_refuse"),
        "ref_short_take_rows": rows_pos("ref", "kit_short_take"),
        "band_match_rows": band_match_rows,
        "moved_rows": moved_rows,
        "behaviour_matches": behaviour_matches,
    }
    return {
        "place": place,
        "label": label,
        "decide_place_label": decide_label,
        "early": _early(by, n),
        "faults": _faults(by, n),
        "stars": stars,
        "kills": kills,
        "deaths": deaths,
        "first_star_tick": first_star,
        "stars_at_first_death": sad,
        "stars_down": stars["ub"] < 0,
        "first_star_down": bool(first_star and first_star["ub"] < 0),
        "sad_down": bool(sad and sad["ub"] < 0),
        "cand_place": cluster(side_means(by, n, "cand", lambda row: float(row["place"])))["mean"],
        "ref_place": cluster(side_means(by, n, "ref", lambda row: float(row["place"])))["mean"],
        "mechanism": mechanism,
        "cmd_rows_differ": cmd_rows,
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


def _lever(measured: dict) -> tuple[bool, list[str]]:
    mech = measured["mechanism"]
    integrity = []
    if int(mech["cand_long_take"]) > 0:
        integrity.append("sc51 took a kit path in (8, 16]")
    if int(mech["ref_long_refuse"]) > 0:
        integrity.append("sc45 refused a kit path in (8, 16]")
    if int(mech["cand_mismatch"]) or int(mech["ref_mismatch"]):
        integrity.append("kit band counter disagreed with goFor")
    if int(mech["cand_short_take"]) <= 0 or int(mech["ref_short_take"]) <= 0:
        integrity.append("short kit takes in [1, 8] did not remain")
    clean = not integrity
    lever = (
        clean
        and int(measured["cmd_rows_differ"]) > 0
        and not bool(mech["behaviour_matches"])
        and int(mech["moved_rows"]) > 0
        and int(mech["cand_long_refuse"]) > 0
        and int(mech["ref_long_take"]) > 0
    )
    return lever, integrity


def release_ready(measured: dict, budget_ok: bool) -> dict:
    """A place pass is not a tip. A null lever or a broken band blocks it.

    Stars, first-star tick, and stars at first death stay descriptive. The
    early-naked flag does not rewrite the place label. A harmful early-naked
    breach is NO-GO_HARM.
    """
    label = measured["label"]["label"]
    decide_label = measured.get("decide_place_label", label)
    faults = measured["faults"]
    fault_hit = any(v != 0 for v in faults.values())
    early_flag = bool(measured["early"]["flag"])
    stars_down = bool(measured["stars_down"])
    mech = measured["mechanism"]
    lever, integrity = _lever(measured)
    behaviour_matches = bool(mech["behaviour_matches"])
    cmd_differ = int(measured["cmd_rows_differ"])
    reasons = []
    if fault_hit:
        reasons.append("errors or fallbacks are not zero")
    if not budget_ok:
        reasons.append("runtime budget is not ok")
    if cmd_differ == 0:
        reasons.append("commands match sc45 on every row")
    elif behaviour_matches or label == "II":
        reasons.append("command hashes differ and kit-band behaviour still matches")
    if integrity:
        reasons.extend(integrity)
    elif not lever and cmd_differ > 0 and not behaviour_matches and label != "II":
        reasons.append("long-kit refusals did not move; a place pass is not this lever")
    if decide_label == "H":
        reasons.append("primary place label H")
    if decide_label == "I":
        reasons.append("primary place label I")
    if early_flag:
        reasons.append("early-naked breach vs sc45")
    if decide_label == "S+" and not lever:
        reasons.append("lever is null")
    null_file = label == "II" or cmd_differ == 0 or behaviour_matches
    if fault_hit or not budget_ok:
        status = "NO-GO"
    elif null_file:
        status = "STOPPED"
    elif integrity:
        status = "BLOCKED" if decide_label == "S+" else "NO-GO"
    elif not lever:
        status = "STOPPED"
    elif early_flag or decide_label == "H":
        status = "NO-GO_HARM"
    elif decide_label == "I":
        status = "INCONCLUSIVE"
    elif decide_label == "S+" and lever:
        status = "PASS"
    else:
        status = "NO-GO"
    return {
        "status": status,
        "release_ready": status == "PASS",
        "place_label": label if null_file else decide_label,
        "decide_place_label": decide_label,
        "reasons": reasons,
        "closes_family": False,
        "tip_main": False,
        "tip_test": False,
        "pa_may_test_tip": status == "PASS",
        "main_held": True,
        "early_flag_is_not_a_place_kill": True,
        "inconclusive_is_not_safety": decide_label == "I",
        "stopped_as_null": status == "STOPPED",
        "stars_down": stars_down,
        "first_star_down": bool(measured.get("first_star_down")),
        "sad_down": bool(measured.get("sad_down")),
        "stars_are_descriptive": True,
        "first_star_tick_is_descriptive": True,
        "stars_at_first_death_are_descriptive": True,
        "deaths_are_descriptive": True,
        "midrank_rule": "stars, first-star tick, and stars at first death do not rewrite the place label",
        "stars_down_rule": "descriptive only; a star upper bound below 0 does not block PASS",
        "lever_non_null": lever,
        "long_refusals": int(mech["cand_long_refuse"]),
        "moved_rows": int(mech["moved_rows"]),
        "integrity": integrity,
        "integrity_ok": not integrity,
        "faults": faults,
        "early_margin": EARLY_MARGIN,
        "early_flag": early_flag,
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
    s.add_argument("--kitband", type=Path, default=None)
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
    if args.kitband:
        args.kitband.write_text(json.dumps(measured["mechanism"], indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("status", "release_ready", "place_label", "reasons", "closes_family")}, indent=1))
    return 0 if out["status"] != "BROKEN" else 1


if __name__ == "__main__":
    raise SystemExit(main())
