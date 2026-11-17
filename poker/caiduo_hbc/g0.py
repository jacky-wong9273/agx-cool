"""G0. Hashes and row counts for all 54 files. Decision JSON for train and inner only.

Holdout files are hashed. Their decision lines are not parsed. A failure aborts
before any gradient. The account key is not written into the report.

`run_g0` first copies `poker/caiduo_hbc/data` into the data directory when
every sealed sha256 matches. A missing file or a bad hash stops here. It
does not fetch.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.fetch import stage_sealed
from poker.caiduo_hbc.protocol import file_for, load_protocol
from poker.caiduo_hbc.schema import any_recent_kept, inspect_edges, parse_examples
from poker.caiduo_hbc.sealed import (
    HOLDOUT_ROWS,
    INNER_ROWS,
    ORIGINAL4_ROWS,
    PARADIGM_ID,
    TRAIN_ROWS,
)


def _dir_for(data_dir: Path, job: dict) -> Path:
    path = data_dir / file_for(job)
    if not path.is_file():
        raise RecipeError(f"missing {path.name}")
    return path


def scan_files(data_dir: Path, jobs: list[dict]) -> dict:
    """Hash every job. Parse decision JSON for train and inner only."""
    edges = []
    audits = []
    rules: Counter[str] = Counter()
    recent: Counter[str] = Counter()
    key_sets: set[tuple[str, ...]] = set()
    chair_eq = 0
    parsed_rows = {"train": 0, "inner": 0}
    parsed_jobs = []
    for job in jobs:
        path = _dir_for(data_dir, job)
        edge = inspect_edges(path, job)
        edges.append(edge)
        if job["role"] == "holdout":
            continue
        if job["role"] not in ("train", "inner"):
            raise RecipeError(f"unknown role {job['role']}")
        _examples, audit = parse_examples(path, job, recent_flag=False)
        audits.append(audit)
        parsed_jobs.append(job)
        parsed_rows[job["role"]] += int(audit["rows"])
        rules.update(audit["rules"])
        recent.update(audit["recent"])
        for keys in audit["recent_key_sets"]:
            key_sets.add(tuple(keys))
        chair_eq += int(audit["chair_eq"])
    recent_flag = any_recent_kept(audits)
    if recent_flag:
        for job in parsed_jobs:
            parse_examples(_dir_for(data_dir, job), job, recent_flag=True)
    sums = {"train": 0, "inner": 0, "holdout": 0}
    original = 0
    for edge in edges:
        sums[edge["role"]] += int(edge["rows"])
        if edge["in_original_holdout4"]:
            original += int(edge["rows"])
    return {
        "pass": True,
        "files": len(edges),
        "rows": sums,
        "parsed_rows": parsed_rows,
        "original4_rows": original,
        "label_illegal": 0,
        "recent_flag": recent_flag,
        "recent": dict(recent),
        "recent_key_sets": [list(item) for item in sorted(key_sets)],
        "rules_obs": dict(rules),
        "chair_eq_train_inner": chair_eq,
        "holdout_decisions_parsed": 0,
    }


def assert_population(report: dict) -> None:
    sums = report["rows"]
    if sums["train"] != TRAIN_ROWS or sums["inner"] != INNER_ROWS or sums["holdout"] != HOLDOUT_ROWS:
        raise RecipeError(
            f"row counts {sums['train']}/{sums['inner']}/{sums['holdout']} "
            f"are not {TRAIN_ROWS}/{INNER_ROWS}/{HOLDOUT_ROWS}"
        )
    if report["original4_rows"] != ORIGINAL4_ROWS:
        raise RecipeError(f"original four rows {report['original4_rows']} are not {ORIGINAL4_ROWS}")
    parsed = report["parsed_rows"]
    if parsed["train"] != TRAIN_ROWS or parsed["inner"] != INNER_ROWS:
        raise RecipeError(f"parsed rows {parsed}")


def execute_g0(data_dir: Path, jobs: list[dict]) -> dict:
    report = scan_files(data_dir, jobs)
    assert_population(report)
    return report


def run_g0(data_dir: Path, protocol_path: Path | None = None) -> dict:
    doc = load_protocol(protocol_path)
    stage_sealed(data_dir, doc, refresh=False)
    report = execute_g0(data_dir, doc["jobs"])
    report["paradigm_id"] = doc["paradigm_id"]
    report["trainer_paradigm_id"] = PARADIGM_ID
    report["manifest_sha256"] = doc["_sha256"]
    return report


def main(argv: list[str] | None = None) -> int:
    import argparse

    from poker.caiduo_hbc.preflight import assert_isolated_dir, redact

    parser = argparse.ArgumentParser(description="G0 hash and count check. No gradient.")
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--protocol", type=Path, default=None)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)
    try:
        data_dir = assert_isolated_dir(args.data_dir, "data dir")
        report = run_g0(data_dir, args.protocol)
    except RecipeError as exc:
        print(f"caiduo-hbc g0: {redact(str(exc))}", flush=True)
        return 1
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text)
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
