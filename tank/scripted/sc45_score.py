"""Locked scorer for the sc45 stream-80_000_000 protocol.

Place delta is cand minus ref. Lower place is better, so a negative delta
favours sc45. Four rotations of one seed are one cluster. The primary label
is ``tank.scripted.labels.decide`` on sc45 versus sc1. The early-naked flag
uses ``labels.early_noninferiority`` and does not change that label.

Stars, kills, and deaths are descriptive. A star upper bound below 0 does not
block a place pass and does not change the place label.

The dodge counts are soft. ``incoming_cmd_hash`` is the command steps issued
on calls where ``incoming()`` returned a shell. The lever is a difference in
that hash. Identical commands, and a full command-hash difference whose
incoming hash still matches, are STOPPED-as-null. ``closes_family`` stays
false. This module does not tip MAIN or TEST.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

from tank.scripted.labels import EARLY_MARGIN, Z, decide, early_noninferiority

SEEDS = 5400
SEED_BASE = 80_000_000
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


def analyze(rows: list[dict], n: int = SEEDS) -> dict:
    by = _index(rows, n)
    place = cluster(seed_means(by, n, lambda row: float(row["place"])))
    label = decide(place["mean"], place["se"], confirmatory=True, n_tests=1,
                   cmd_identical=_differ(by, n, ("cmd_hash",)) == 0)
    stars = cluster(seed_means(by, n, lambda row: float(row["stars"])))
    kills = cluster(seed_means(by, n, lambda row: float(row["kills"])))
    deaths = cluster(seed_means(by, n, lambda row: float(row["deaths"])))

    def rows_pos(side: str, field: str) -> int:
        return sum(
            1 for s in range(n) for r in range(4) if int(by[(side, s, r)].get(field) or 0) > 0
        )

    mechanism = {
        "cand_would": _sum(by, n, "cand", "dodge_would"),
        "ref_would": _sum(by, n, "ref", "dodge_would"),
        "cand_refused": _sum(by, n, "cand", "dodge_refused"),
        "ref_refused": _sum(by, n, "ref", "dodge_refused"),
        "cand_returns": _sum(by, n, "cand", "dodge_returns"),
        "ref_returns": _sum(by, n, "ref", "dodge_returns"),
        "cand_mismatch": _sum(by, n, "cand", "dodge_mismatch"),
        "ref_mismatch": _sum(by, n, "ref", "dodge_mismatch"),
        "cand_naked_would": _sum(by, n, "cand", "dodge_naked_would"),
        "ref_naked_would": _sum(by, n, "ref", "dodge_naked_would"),
        "cand_naked_refused": _sum(by, n, "cand", "dodge_naked_refused"),
        "ref_naked_refused": _sum(by, n, "ref", "dodge_naked_refused"),
        "cand_incoming": _sum(by, n, "cand", "incoming_calls"),
        "ref_incoming": _sum(by, n, "ref", "incoming_calls"),
        "cand_shield_would": _sum(by, n, "cand", "dodge_shield_would"),
        "ref_shield_would": _sum(by, n, "ref", "dodge_shield_would"),
        "cand_shield_returns": _sum(by, n, "cand", "dodge_shield_returns"),
        "ref_shield_returns": _sum(by, n, "ref", "dodge_shield_returns"),
        "cand_shield_refused": _sum(by, n, "cand", "dodge_shield_refused"),
        "ref_shield_refused": _sum(by, n, "ref", "dodge_shield_refused"),
        "cand_refused_rows": rows_pos("cand", "dodge_refused"),
        "ref_returns_rows": rows_pos("ref", "dodge_returns"),
        "cand_naked_refused_rows": rows_pos("cand", "dodge_naked_refused"),
    }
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
        "cmd_rows_differ": _differ(by, n, ("cmd_hash",)),
        "incoming_cmd_rows_differ": _differ(by, n, ("incoming_cmd_hash",)),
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
    """A place pass is not a tip. The lever is command divergence under incoming().

    Stars and deaths stay descriptive. Dodge counts are reported and do not
    replace that lever. ``stars_down`` does not select the status.
    """
    label = measured["label"]["label"]
    faults = measured["faults"]
    fault_hit = any(v != 0 for v in faults.values())
    early_flag = bool(measured["early"]["flag"])
    stars_down = bool(measured["stars_down"])
    mech = measured["mechanism"]
    full_differ = int(measured["cmd_rows_differ"])
    incoming_differ = int(measured["incoming_cmd_rows_differ"])
    lever = incoming_differ > 0
    integrity = []
    if int(mech["cand_returns"]) > 0:
        integrity.append("sc45 dodged")
    if int(mech["cand_refused"]) == 0:
        integrity.append("sc45 never refused a would-dodge")
    if int(mech["ref_refused"]) > 0:
        integrity.append("sc1 refused a would-dodge")
    if int(mech["ref_returns"]) == 0:
        integrity.append("sc1 never dodged")
    if int(mech["cand_mismatch"]) or int(mech["ref_mismatch"]):
        integrity.append("dodge counter disagreed with dodge()")
    if int(mech["cand_would"]) != int(mech["cand_refused"]):
        integrity.append("sc45 would-dodge count is not the refusal count")
    if int(mech["ref_would"]) != int(mech["ref_returns"]):
        integrity.append("sc1 would-dodge count is not the return count")
    reasons = []
    if fault_hit:
        reasons.append("errors or fallbacks are not zero")
    if not budget_ok:
        reasons.append("runtime budget is not ok")
    if label == "II" or full_differ == 0:
        reasons.append("commands match sc1 on every row")
    if incoming_differ == 0:
        reasons.append("command hashes do not diverge under incoming()")
    if label == "H":
        reasons.append("primary place label H")
    if label == "I":
        reasons.append("primary place label I")
    if label == "S+":
        if early_flag:
            reasons.append("early-naked flag vs sc1")
        if not lever:
            reasons.append("lever is null")
        if measured["outcome_rows_differ"] == 0:
            reasons.append("outcome rows are identical")
        reasons.extend(integrity)
    if fault_hit or not budget_ok:
        status = "NO-GO"
    elif label == "II" or full_differ == 0:
        status = "STOPPED"
    elif label == "H":
        status = "NO-GO_HARM"
    elif label == "I":
        status = "INCONCLUSIVE"
    elif incoming_differ == 0:
        status = "STOPPED"
    elif integrity:
        status = "NO-GO"
    elif reasons:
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
        "stopped_as_null": status == "STOPPED",
        "stars_down": stars_down,
        "stars_are_descriptive": True,
        "deaths_are_descriptive": True,
        "stars_down_rule": "descriptive only; a star upper bound below 0 does not block PASS",
        "lever_non_null": lever,
        "incoming_cmd_rows_differ": incoming_differ,
        "dodge_refused": int(mech["cand_refused"]),
        "dodge_naked_refused": int(mech["cand_naked_refused"]),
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
