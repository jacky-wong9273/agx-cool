"""Run-local worker count and gate checks for the v10 sbatch jobs.

The scripts under ``tank/v10/*.sbatch`` call this. It does not train, probe, bench,
evaluate, export, or submit.

    python3 -m tank.v10.job apply-workers --bench runs/bench.json \\
        --config tank/v10/config.probe.json --out runs/probe1/config.json --cpus 16
    python3 -m tank.v10.job require-gate --file runs/capacity/probe.json --name stage1_capacity
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GATES = ("stage1_capacity", "stage1_learning")
BENCH_KIND = "tank v10 host benchmark"


class JobError(Exception):
    """This sbatch step cannot continue."""


def _load(path: str) -> dict:
    try:
        with open(path) as f:
            doc = json.load(f)
    except (OSError, ValueError) as e:
        raise JobError(f"{path}: {e}") from e
    if not isinstance(doc, dict):
        raise JobError(f"{path}: expected a JSON object")
    return doc


def _write(path: str, doc: dict) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    os.replace(tmp, path)


def _sha(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _inside_package(path: str) -> bool:
    package = os.path.abspath(HERE)
    return os.path.commonpath([package, os.path.abspath(path)]) == package


def choose_workers(report: dict, cpus: int) -> dict:
    """Process count with the highest ``decisions_per_s`` in a full bench.

    ``cpus`` is the job's ``--cpus-per-task``. Counts above it are left out.
    An equal rate resolves to the smaller count.
    """
    if report.get("kind") != BENCH_KIND or report.get("quick"):
        raise JobError("need a full bench.json from python3 -m tank.v10.bench (a --quick file is refused)")
    if isinstance(cpus, bool) or not isinstance(cpus, int) or cpus < 1:
        raise JobError(f"cpus {cpus!r}: a positive integer, the job's --cpus-per-task")
    rows = []
    for row in report.get("rollout") or []:
        if not isinstance(row, dict):
            continue
        procs, rate = row.get("processes"), row.get("decisions_per_s")
        if isinstance(procs, bool) or not isinstance(procs, int) or procs < 1:
            continue
        if isinstance(rate, bool) or not isinstance(rate, (int, float)) or not rate > 0:
            continue
        rows.append({"processes": procs, "decisions_per_s": float(rate)})
    if not rows:
        raise JobError("bench.json has no rollout decisions_per_s")
    eligible = [row for row in rows if row["processes"] <= cpus]
    if not eligible:
        raise JobError(f"bench.json measured no process count within {cpus} CPUs")
    best = max(eligible, key=lambda row: (row["decisions_per_s"], -row["processes"]))
    return {"workers": best["processes"], "decisions_per_s": best["decisions_per_s"], "cpus": cpus, "cap": cpus, "considered": eligible}


def apply_workers(bench: str, config: str, out: str, cpus: int) -> dict:
    """Copy ``config`` to ``out`` with ``rollout.workers`` taken from ``bench``.

    ``config`` is only read. ``out`` sits outside ``tank/v10`` (a run directory).
    The critic and the stage caps are copied as they are.
    """
    if _inside_package(out):
        raise JobError(f"refusing to write {out} inside tank/v10; pass a run-local path such as runs/probe1/config.json")
    report = _load(bench)
    choice = choose_workers(report, cpus)
    cfg = _load(config)
    rollout = cfg.get("rollout")
    if not isinstance(rollout, dict):
        raise JobError(f"{config}: rollout is missing")
    shipped = rollout.get("workers")
    rollout["workers"] = choice["workers"]
    note = {
        "kind": "tank v10 rollout.workers from bench.json",
        "workers": choice["workers"],
        "workers_in_shipped_config": shipped,
        "decisions_per_s": choice["decisions_per_s"],
        "cpus": choice["cpus"],
        "cap": choice["cap"],
        "considered": choice["considered"],
        "bench": bench,
        "bench_sha256": _sha(bench),
        "source_config": config,
        "out": out,
    }
    iteration = report.get("iteration") if isinstance(report.get("iteration"), dict) else {}
    if "learner_share" in iteration:
        note["learner_share"] = iteration["learner_share"]
        if isinstance(iteration.get("learner_share"), (int, float)) and not isinstance(iteration["learner_share"], bool):
            if iteration["learner_share"] > 0.5:
                note["critic_note"] = "learner_share is above 0.5 in this bench. The shipped critic is unchanged."
    _write(out, cfg)
    note_path = os.path.join(os.path.dirname(os.path.abspath(out)), "workers.json")
    _write(note_path, note)
    note["workers_file"] = note_path
    return note


def require_gate(path: str, name: str) -> dict:
    """The gate object when ``path`` records that ``name`` passed."""
    if name not in GATES:
        raise JobError(f"unknown gate {name}")
    if not os.path.isfile(path):
        raise JobError(f"gate file missing: {path}")
    gate = _load(path).get("gate")
    if not isinstance(gate, dict):
        raise JobError(f"{path}: no gate object")
    if gate.get("name") != name:
        raise JobError(f"{path}: gate is {gate.get('name')!r}, expected {name}")
    if not gate.get("passed"):
        extra = f" ({gate['note']})" if gate.get("note") else ""
        raise JobError(f"gate {name} did not pass{extra}")
    return gate


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    aw = sub.add_parser("apply-workers", help="write a run-local config whose rollout.workers is the bench best rate")
    aw.add_argument("--bench", required=True)
    aw.add_argument("--config", required=True)
    aw.add_argument("--out", required=True)
    aw.add_argument("--cpus", type=int, required=True)
    rg = sub.add_parser("require-gate", help="exit 1 unless the named gate file exists and passed")
    rg.add_argument("--file", required=True)
    rg.add_argument("--name", required=True, choices=GATES)
    args = ap.parse_args(argv)
    try:
        if args.cmd == "apply-workers":
            print(json.dumps(apply_workers(args.bench, args.config, args.out, args.cpus), indent=1))
        else:
            gate = require_gate(args.file, args.name)
            print(json.dumps({"gate": args.name, "passed": True, "file": args.file, "note": gate.get("note", "")}))
    except JobError as e:
        print(str(e), file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
