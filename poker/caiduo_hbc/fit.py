"""Orchestrate G0, the replay check, one AdamW fit, then G1, G2, and maybe G3.

Train and inner scoring are separate processes. Each receives only that
split's manifest. G3 runs once, and only after G0, G1, and G2 pass on the
frozen best checkpoint. Nothing here posts a tip or edits poker/runscript.js.

`run_g0` copies `poker/caiduo_hbc/data` into the data directory when the
sealed sha256 values match. A miss stops the fit before any gradient. The
fit does not fetch those files.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import torch

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.g0 import run_g0
from poker.caiduo_hbc.metrics import better_epoch, epoch_log, g1_pass, g2_pass, g3_pass, patience_improved
from poker.caiduo_hbc.model import LineNet, assert_parameter_band
from poker.caiduo_hbc.preflight import (
    assert_gpu_free,
    assert_isolated_dir,
    assert_not_tank_branch,
    assert_virtualenv,
    gpu_names,
    live_gpu_commands,
    redact,
    repo_root,
    scrubbed_env,
    select_4080,
)
from poker.caiduo_hbc.protocol import file_for, jobs_by_role, load_protocol
from poker.caiduo_hbc.replay import check_jobs
from poker.caiduo_hbc.sealed import (
    INNER_ROWS,
    LINE_V2_ID,
    MAX_EPOCHS,
    PARADIGM_ID,
    PATIENCE_EPOCHS,
    REFUSED_RUN_DIR_NAMES,
    SEED,
    TRAIN_ROWS,
    WALL_SECONDS,
)


def _spawn(module: str, args: list[str]) -> None:
    command = [sys.executable, "-m", module, *args]
    completed = subprocess.run(command, cwd=repo_root(), env=scrubbed_env())
    if completed.returncode != 0:
        raise RecipeError(f"{module} exited {completed.returncode}")


def _job_record(job: dict, data_dir: Path) -> dict:
    record = dict(job)
    record["path"] = str((data_dir / file_for(job)).resolve())
    return record


def _write_manifest(
    path: Path,
    role: str,
    jobs: list[dict],
    recent_flag: bool,
    sha: str,
    g3: bool,
) -> None:
    path.write_text(
        json.dumps(
            {
                "role": role,
                "recent_flag": recent_flag,
                "manifest_sha256": sha,
                "g3": g3,
                "jobs": jobs,
            }
        )
        + "\n"
    )


def _gpu_preflight() -> None:
    assert_gpu_free(live_gpu_commands())
    select_4080(gpu_names())


def _read(path: Path) -> dict:
    return json.loads(path.read_text())


def publish_checkpoint(
    weights: Path,
    dest: Path,
    epoch: int,
    count: int,
    recent_flag: bool,
    sha: str,
    train_metrics: dict | None,
    inner_metrics: dict | None,
) -> None:
    state = torch.load(weights, map_location="cpu", weights_only=True)
    torch.save(
        {
            "state_dict": state,
            "epoch": epoch,
            "seed": SEED,
            "parameter_count": count,
            "paradigm_id": PARADIGM_ID,
            "manifest_sha256": sha,
            "recent_flag": recent_flag,
            "train_metrics": train_metrics,
            "inner_metrics": inner_metrics,
        },
        dest,
    )


def _score(manifest: Path, checkpoint: Path, run_dir: Path, out: Path, g3: bool = False) -> dict:
    args = [
        "--manifest",
        str(manifest),
        "--checkpoint",
        str(checkpoint),
        "--run-dir",
        str(run_dir),
        "--out",
        str(out),
    ]
    if g3:
        args.append("--g3")
    _spawn("poker.caiduo_hbc.score_split", args)
    return _read(out)


def _train_args(
    manifest: Path,
    run_dir: Path,
    epoch: int,
    weights: Path,
    optim: Path,
    steps: int,
    result_path: Path,
) -> list[str]:
    args = [
        "--manifest",
        str(manifest),
        "--run-dir",
        str(run_dir),
        "--epoch",
        str(epoch),
        "--weights-out",
        str(weights),
        "--optim-out",
        str(optim),
        "--steps-already",
        str(steps),
        "--result",
        str(result_path),
    ]
    if weights.is_file() and optim.is_file():
        args.extend(["--weights-in", str(weights), "--optim-in", str(optim)])
    return args


def _cleanup_work(run_dir: Path, work: Path) -> None:
    for path in (work / "weights.pt", work / "optim.pt", run_dir / "rng.pt"):
        path.unlink(missing_ok=True)


def consider_epoch(
    best: dict | None,
    candidate: dict,
    patience_rate: float | None,
    stall: int,
) -> tuple[dict | None, float | None, int, bool]:
    """Return updated best, patience baseline, stall, and whether best changed.

    A legality fault is ineligible: it is not best, and it counts as a
    non-improving epoch. The first eligible epoch sets the patience baseline.
    A later exact gain below 0.005 can still replace best without resetting
    patience.
    """
    inner = candidate["inner"]
    if inner.get("legality_faults", 1) > 0:
        return best, patience_rate, stall + 1, False
    ranked = {
        "epoch": candidate["epoch"],
        "exact_requested_rate": inner["exact_requested_rate"],
        "type_requested_rate": inner["type_requested_rate"],
        "both_raise_abs_gap": inner["both_raise_abs_gap"],
        "train": candidate.get("train"),
        "inner": inner,
    }
    rate = float(inner["exact_requested_rate"])
    if patience_rate is None:
        patience_rate = rate
        stall = 0
    elif patience_improved(rate, patience_rate):
        patience_rate = rate
        stall = 0
    else:
        stall += 1
    if better_epoch(ranked, best):
        return ranked, patience_rate, stall, True
    return best, patience_rate, stall, False


def open_holdout(g1_ok: bool, g2_ok: bool) -> bool:
    """G3 is reached only when G1 and G2 both pass. G2 is the earning gate."""
    return bool(g1_ok and g2_ok)


def assert_new_run_dir(run_dir: Path) -> Path:
    """Refuse the two finished runs, then refuse a directory that already started."""
    run_dir = assert_isolated_dir(run_dir, "run dir")
    if run_dir.name in REFUSED_RUN_DIR_NAMES:
        raise RecipeError(
            f"refusing {run_dir.name}: that directory already ran. "
            "The default is $HOME/caiduo-hbc/runs/size-bb-offset-stopgrad."
        )
    run_dir.mkdir(parents=True, exist_ok=True)
    if (run_dir / "gradient_started.json").exists() or (run_dir / "g3_started.json").exists():
        raise RecipeError(
            "this run directory already started a gradient or a holdout score. "
            "One seed only. Use a new directory."
        )
    return run_dir


def run_fit(data_dir: Path, run_dir: Path, protocol_path: Path | None = None) -> dict:
    assert_not_tank_branch()
    assert_virtualenv()
    data_dir = assert_isolated_dir(data_dir, "data dir")
    run_dir = assert_new_run_dir(run_dir)
    doc = load_protocol(protocol_path)
    # Copies the vendored sealed files into data_dir, then hashes them.
    # A missing file or a sha256 mismatch aborts. This does not fetch.
    report = run_g0(data_dir, protocol_path)
    (run_dir / "g0.json").write_text(json.dumps(report, indent=2) + "\n")
    print(
        f"g0 pass rows {report['rows']['train']}/{report['rows']['inner']}/{report['rows']['holdout']} "
        f"recent_flag {report['recent_flag']}",
        flush=True,
    )
    replay = check_jobs(data_dir, jobs_by_role(doc, "train") + jobs_by_role(doc, "inner"))
    (run_dir / "replay_check.json").write_text(json.dumps(replay, indent=2) + "\n")
    print(f"replay checked {replay['checked_jobs']} skipped {len(replay['skipped'])}", flush=True)
    recent_flag = bool(report["recent_flag"])
    sha = doc["_sha256"]
    work = run_dir / "work"
    work.mkdir(parents=True, exist_ok=True)
    train_jobs = [_job_record(job, data_dir) for job in jobs_by_role(doc, "train")]
    inner_jobs = [_job_record(job, data_dir) for job in jobs_by_role(doc, "inner")]
    train_manifest = work / "train_manifest.json"
    inner_manifest = work / "inner_manifest.json"
    _write_manifest(train_manifest, "train", train_jobs, recent_flag, sha, False)
    _write_manifest(inner_manifest, "inner", inner_jobs, recent_flag, sha, False)
    probe = LineNet(recent_flag).float()
    count = assert_parameter_band(probe)
    print(f"parameter_count {count}", flush=True)
    del probe
    _gpu_preflight()

    best: dict | None = None
    patience_rate: float | None = None
    stall = 0
    steps = 0
    history = run_dir / "history.jsonl"
    weights = work / "weights.pt"
    optim = work / "optim.pt"
    stopped_reason = "epochs"
    for epoch in range(1, MAX_EPOCHS + 1):
        if stall >= PATIENCE_EPOCHS:
            stopped_reason = "patience"
            print(f"early stop after {PATIENCE_EPOCHS} epochs without a 0.005 exact gain", flush=True)
            break
        marker = run_dir / "gradient_started.json"
        if marker.is_file() and time.time() > float(_read(marker)["first_gradient_unix"]) + WALL_SECONDS:
            stopped_reason = "wall"
            print("wall clock from the first gradient exceeded 30 minutes", flush=True)
            break
        _gpu_preflight()
        result_path = work / f"epoch_{epoch}.json"
        _spawn(
            "poker.caiduo_hbc.train_epoch",
            _train_args(train_manifest, run_dir, epoch, weights, optim, steps, result_path),
        )
        trained = _read(result_path)
        if not trained.get("completed"):
            stopped_reason = trained.get("stopped") or "incomplete"
            print(f"epoch {epoch} discarded ({stopped_reason})", flush=True)
            break
        steps += int(trained["steps"])
        snapshot = work / f"epoch_{epoch}.pt"
        publish_checkpoint(weights, snapshot, epoch, count, recent_flag, sha, None, None)
        train_metrics = _score(train_manifest, snapshot, run_dir, work / f"score_train_{epoch}.json")
        inner_metrics = _score(inner_manifest, snapshot, run_dir, work / f"score_inner_{epoch}.json")
        snapshot.unlink()
        candidate = {"epoch": epoch, "train": train_metrics, "inner": inner_metrics}
        best, patience_rate, stall, updated = consider_epoch(best, candidate, patience_rate, stall)
        publish_checkpoint(weights, run_dir / "last.pt", epoch, count, recent_flag, sha, train_metrics, inner_metrics)
        if updated and best is not None:
            publish_checkpoint(
                weights,
                run_dir / "best.pt",
                epoch,
                count,
                recent_flag,
                sha,
                train_metrics,
                inner_metrics,
            )
        record, text = epoch_log(
            epoch,
            trained,
            train_metrics,
            inner_metrics,
            stall,
            None if best is None else best["epoch"],
        )
        with history.open("a") as handle:
            handle.write(json.dumps(record) + "\n")
        print(text, flush=True)

    result = _finish_gates(
        run_dir,
        work,
        data_dir,
        doc,
        recent_flag,
        sha,
        best,
        steps,
        stopped_reason,
        count,
    )
    _cleanup_work(run_dir, work)
    (run_dir / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("g1", "g2", "g3", "stopped", "best_epoch")}), flush=True)
    return result


def _finish_gates(
    run_dir: Path,
    work: Path,
    data_dir: Path,
    doc: dict,
    recent_flag: bool,
    sha: str,
    best: dict | None,
    steps: int,
    stopped_reason: str,
    count: int,
) -> dict:
    result = {
        "paradigm_id": PARADIGM_ID,
        "parent_paradigm_id": LINE_V2_ID,
        "seed": SEED,
        "parameter_count": count,
        "recent_flag": recent_flag,
        "steps": steps,
        "stopped": stopped_reason,
        "best_epoch": None if best is None else best["epoch"],
        "g1": False,
        "g2": False,
        "g3": None,
        "g3_scored": False,
        "no_tip": True,
    }
    best_path = run_dir / "best.pt"
    if best is None or not best_path.is_file():
        result["note"] = "no eligible checkpoint; holdout was not opened"
        return result
    train_manifest = work / "train_manifest.json"
    inner_manifest = work / "inner_manifest.json"
    g1 = _score(train_manifest, best_path, run_dir, run_dir / "g1_score.json")
    g2 = _score(inner_manifest, best_path, run_dir, run_dir / "g2_score.json")
    g1_ok = g1_pass(g1) and g1.get("n") == TRAIN_ROWS
    g2_ok = g2_pass(g2) and g2.get("n") == INNER_ROWS
    result["g1"] = g1_ok
    result["g2"] = g2_ok
    (run_dir / "g1.json").write_text(json.dumps({"pass": g1_ok, "metrics": g1}, indent=2) + "\n")
    (run_dir / "g2.json").write_text(json.dumps({"pass": g2_ok, "metrics": g2}, indent=2) + "\n")
    if not open_holdout(g1_ok, g2_ok):
        result["note"] = "G2 did not earn the holdout look" if not g2_ok else "G1 failed; holdout was not opened"
        return result
    digest = hashlib.sha256(best_path.read_bytes()).hexdigest()
    (run_dir / "g2_pass.json").write_text(
        json.dumps({"checkpoint_sha256": digest, "epoch": best["epoch"], "seed": SEED}) + "\n"
    )
    holdout_jobs = [_job_record(job, data_dir) for job in jobs_by_role(doc, "holdout")]
    holdout_manifest = work / "holdout_manifest.json"
    _write_manifest(holdout_manifest, "holdout", holdout_jobs, recent_flag, sha, True)
    g3 = _score(holdout_manifest, best_path, run_dir, run_dir / "g3_score.json", g3=True)
    passed = g3_pass(g3["expanded"], g3["original4"])
    result["g3"] = passed
    result["g3_scored"] = True
    result["g3_expanded_exact_n"] = g3["expanded"]["exact_requested_n"]
    result["g3_original4_exact_n"] = g3["original4"]["exact_requested_n"]
    (run_dir / "g3.json").write_text(json.dumps({"pass": passed, "metrics": g3}, indent=2) + "\n")
    return result


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Run the sealed 財多身子弱 hierarchical BC fit.")
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--protocol", type=Path, default=None)
    args = parser.parse_args(argv)
    try:
        run_fit(args.data_dir, args.run_dir, args.protocol)
    except RecipeError as exc:
        print(f"caiduo-hbc fit: {redact(str(exc))}", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
