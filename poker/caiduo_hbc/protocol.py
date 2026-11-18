"""Load the sealed paradigm and recompute the split from its own rule.

The 54 jobs, hashes, and row counts stay in the JSON. This module does not
rewrite them. If the file hash or a stored role disagrees with the rule, the
fit aborts.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.sealed import (
    DEFAULT_RUN_DIR,
    G1_EXACT,
    G2_BOTH_RAISE,
    G2_EXACT,
    G2_POSTFLOP,
    G2_TYPE,
    G3_EXPANDED_MIN,
    G3_EXPANDED_N,
    G3_ORIGINAL_MIN,
    G3_ORIGINAL_N,
    G3_RATE,
    HOLDOUT_JOBS,
    HOLDOUT_ROWS,
    INNER_JOBS,
    INNER_JOBS_IDS,
    INNER_ROWS,
    LINE_V1_ID,
    LINE_V2_ID,
    MAX_EPOCHS,
    MEMORY_FRACTION,
    ORIGINAL4,
    ORIGINAL4_ROWS,
    PARADIGM_ID,
    PARAM_COUNT_WITHOUT_RECENT,
    PATIENCE_EPOCHS,
    PROTOCOL_SHA256,
    REFUSED_RUN_DIR_NAMES,
    SEED,
    SIZE_LOSS_NAME,
    V2_PROTOCOL_SHA256,
    V3_PROTOCOL_SHA256,
    TRAIN_JOBS,
    TRAIN_ROWS,
    WALL_SECONDS,
)

PROTOCOL_PATH = (
    Path(__file__).resolve().parents[2]
    / "docs"
    / "poker"
    / "traces"
    / "2026-11-14_caiduo_hbc_line.json"
)
V2_PROTOCOL_PATH = (
    Path(__file__).resolve().parents[2]
    / "docs"
    / "poker"
    / "traces"
    / "2026-11-17_caiduo_hbc_size.json"
)
V3_PROTOCOL_PATH = (
    Path(__file__).resolve().parents[2]
    / "docs"
    / "poker"
    / "traces"
    / "2026-11-18_caiduo_hbc_bb_offset"
    / "measurement.json"
)


def file_for(job: dict) -> str:
    return f"{job['job_id']}_seat{job['seat']}.jsonl"


def learning_rate(epoch: int) -> float:
    """Cosine by epoch. Epoch 1 is 3e-4 and epoch 40 is 3e-5."""
    if epoch < 1 or epoch > MAX_EPOCHS:
        raise RecipeError(f"epoch {epoch} is outside 1..{MAX_EPOCHS}")
    import math

    return 3e-5 + (3e-4 - 3e-5) * (1.0 + math.cos(math.pi * (epoch - 1) / 39.0)) / 2.0


def assert_split(doc: dict) -> None:
    jobs = doc["jobs"]
    ids = [job["job_id"] for job in jobs]
    if ids != sorted(ids):
        raise RecipeError("protocol jobs are not in job-id order")
    if len(ids) != len(set(ids)):
        raise RecipeError("duplicate job id")
    discovery_i = 0
    counts = {"train": 0, "inner": 0, "holdout": 0}
    rows = {"train": 0, "inner": 0, "holdout": 0}
    original_rows = 0
    inner_ids = []
    for index, job in enumerate(jobs):
        if job["sorted_index"] != index:
            raise RecipeError(f"sorted_index mismatch at {job['job_id']}")
        split = job["split_216"]
        if split == "holdout":
            role = "holdout"
        elif split == "discovery":
            role = "inner" if discovery_i % 5 == 0 else "train"
            discovery_i += 1
        else:
            raise RecipeError(f"unknown split_216 on {job['job_id']}")
        if job["role"] != role:
            raise RecipeError(f"stored role {job['role']} != rule {role} for {job['job_id']}")
        counts[role] += 1
        rows[role] += int(job["rows"])
        original = job["job_id"] in ORIGINAL4
        if bool(job["in_original_holdout4"]) != original:
            raise RecipeError(f"original-four flag mismatch {job['job_id']}")
        if original and role != "holdout":
            raise RecipeError(f"original-four job {job['job_id']} is not holdout")
        if original:
            original_rows += int(job["rows"])
        if role == "inner":
            inner_ids.append(job["job_id"])
    if counts["train"] != TRAIN_JOBS or counts["inner"] != INNER_JOBS or counts["holdout"] != HOLDOUT_JOBS:
        raise RecipeError(f"job counts {counts}")
    if rows["train"] != TRAIN_ROWS or rows["inner"] != INNER_ROWS or rows["holdout"] != HOLDOUT_ROWS:
        raise RecipeError(f"row counts {rows}")
    if original_rows != ORIGINAL4_ROWS:
        raise RecipeError(f"original four rows {original_rows}")
    if tuple(inner_ids) != INNER_JOBS_IDS:
        raise RecipeError("inner job ids do not match the sealed list")
    if doc["split"]["train_rows"] != TRAIN_ROWS or doc["split"]["inner_rows"] != INNER_ROWS:
        raise RecipeError("split block row counts moved")
    if doc["split"]["holdout_rows"] != HOLDOUT_ROWS or doc["split"]["original4_rows"] != ORIGINAL4_ROWS:
        raise RecipeError("holdout row counts moved")


def assert_knobs(doc: dict) -> None:
    recipe = doc["recipe"]
    gates = doc["gates"]
    if doc.get("paradigm_id") != LINE_V1_ID:
        raise RecipeError("paradigm_id")
    if int(recipe["seed"]) != SEED:
        raise RecipeError("seed")
    if int(recipe["max_epochs"]) != MAX_EPOCHS:
        raise RecipeError("max_epochs")
    if float(recipe["memory_fraction"]) != MEMORY_FRACTION:
        raise RecipeError("memory_fraction")
    if int(recipe["wall_kill_minutes_from_first_gradient"]) * 60 != WALL_SECONDS:
        raise RecipeError("wall clock")
    if float(gates["g1"]["exact_requested_min"]) != G1_EXACT:
        raise RecipeError("g1")
    g2 = gates["g2"]
    if (
        float(g2["exact_requested_min"]) != G2_EXACT
        or float(g2["type_requested_min"]) != G2_TYPE
        or float(g2["postflop_exact_requested_min"]) != G2_POSTFLOP
        or float(g2["both_raise_to_exact_min"]) != G2_BOTH_RAISE
    ):
        raise RecipeError("g2")
    g3 = gates["g3"]
    if float(g3["exact_full_requested_min"]) != G3_RATE:
        raise RecipeError("g3 rate")
    minimum = g3["minimum_counts"]
    if minimum["expanded"] != f"{G3_EXPANDED_MIN}/{G3_EXPANDED_N}":
        raise RecipeError("g3 expanded count")
    if minimum["original4"] != f"{G3_ORIGINAL_MIN}/{G3_ORIGINAL_N}":
        raise RecipeError("g3 original4 count")
    if g3.get("will_not_be_lowered") is not True:
        raise RecipeError("g3 was marked lowerable")
    derived = doc["derived_arithmetic"]
    if derived["bar_min_exact_expanded"] != f"{G3_EXPANDED_MIN}/{G3_EXPANDED_N}":
        raise RecipeError("derived expanded bar")
    if derived["bar_min_exact_original4"] != f"{G3_ORIGINAL_MIN}/{G3_ORIGINAL_N}":
        raise RecipeError("derived original4 bar")
    if doc.get("no_tip") is not True or doc.get("no_runscript_edit") is not True:
        raise RecipeError("paradigm no longer refuses a tip")


def assert_overlay_body(doc: dict, sealed_sha: str) -> None:
    """The v3 file may change the size map. It may not move the bars or the net."""
    if doc.get("paradigm_id") != PARADIGM_ID:
        raise RecipeError("trainer paradigm")
    if doc.get("parent_paradigm_id") != LINE_V2_ID:
        raise RecipeError("parent paradigm")
    if doc.get("parent_protocol_sha256") != V2_PROTOCOL_SHA256:
        raise RecipeError("parent protocol")
    if doc.get("sealed_split_paradigm_id") != LINE_V1_ID:
        raise RecipeError("sealed split paradigm")
    if doc.get("sealed_split_sha256") != sealed_sha or sealed_sha != PROTOCOL_SHA256:
        raise RecipeError("sealed split")
    if doc.get("base_commit") != "98376dbd956a1fd1269585df31adac258dc09eaa":
        raise RecipeError("base commit")
    gates = doc["gates"]
    if float(gates["g1_exact_requested_min"]) != G1_EXACT:
        raise RecipeError("g1")
    if float(gates["g2_exact_requested_min"]) != G2_EXACT:
        raise RecipeError("g2 exact")
    if float(gates["g2_type_requested_min"]) != G2_TYPE:
        raise RecipeError("g2 type")
    if float(gates["g2_postflop_exact_requested_min"]) != G2_POSTFLOP:
        raise RecipeError("g2 postflop")
    if float(gates["g2_both_raise_to_exact_min"]) != G2_BOTH_RAISE:
        raise RecipeError("g2 both-raise")
    if float(gates["g3_exact_full_requested_min"]) != G3_RATE:
        raise RecipeError("g3 rate")
    if gates["g3_expanded_min"] != f"{G3_EXPANDED_MIN}/{G3_EXPANDED_N}":
        raise RecipeError("g3 expanded")
    if gates["g3_original4_min"] != f"{G3_ORIGINAL_MIN}/{G3_ORIGINAL_N}":
        raise RecipeError("g3 original4")
    if gates.get("will_not_be_lowered") is not True:
        raise RecipeError("gates were marked lowerable")
    if int(gates.get("legality_faults_max", 1)) != 0:
        raise RecipeError("legality")
    loss = doc["loss"]
    if loss.get("name") != SIZE_LOSS_NAME:
        raise RecipeError("size loss")
    if float(loss.get("coefficient", 0)) != 1.0:
        raise RecipeError("size loss coefficient")
    if loss.get("no_dataset_statistic") is not True:
        raise RecipeError("size loss scope")
    if loss.get("stop_grad_into_trunk") is not True:
        raise RecipeError("size stop-grad")
    if loss.get("sigmoid_fraction_removed") is not True or loss.get("log1p_removed") is not True:
        raise RecipeError("v2 size map still in the protocol")
    if loss.get("v1_bce_removed") is not True or loss.get("softplus_not_used") is not True:
        raise RecipeError("size map")
    if "log1p" in str(loss.get("L_size", "")):
        raise RecipeError("size loss still log1p")
    recipe = doc["recipe"]
    if int(recipe["max_epochs"]) != MAX_EPOCHS or int(recipe["patience_epochs"]) != PATIENCE_EPOCHS:
        raise RecipeError("schedule")
    if float(recipe["min_absolute_improvement"]) != 0.005:
        raise RecipeError("patience")
    model = doc["model"]
    if int(model["parameter_count_without_recent_flag"]) != PARAM_COUNT_WITHOUT_RECENT:
        raise RecipeError("parameter count")
    if int(model["gru_hidden"]) != 64 or int(model["trunk_width"]) != 128:
        raise RecipeError("width")
    if doc.get("run_dir") != DEFAULT_RUN_DIR:
        raise RecipeError("run dir")
    refused = doc.get("do_not_reuse_run_dirs")
    expected = [f"$HOME/caiduo-hbc/runs/{name}" for name in REFUSED_RUN_DIR_NAMES]
    if refused != expected:
        raise RecipeError("refused run dirs")
    if doc.get("no_tip") is not True or doc.get("holdout_not_opened") is not True:
        raise RecipeError("v3 scope")
    if doc.get("measurement_only") is not True or doc.get("claims_g2_pass") is not False:
        raise RecipeError("this file is a measurement and does not claim a pass")


def load_overlay(path: Path, sealed_sha: str) -> dict:
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if path.resolve() == V3_PROTOCOL_PATH.resolve() and digest != V3_PROTOCOL_SHA256:
        raise RecipeError(
            "v3 protocol sha256 does not match the trainer lock "
            f"(file {digest}, lock {V3_PROTOCOL_SHA256})"
        )
    doc = json.loads(raw)
    assert_overlay_body(doc, sealed_sha)
    doc["_sha256"] = digest
    doc["_path"] = str(path)
    return doc


def load_protocol(path: Path | None = None) -> dict:
    protocol_path = Path(path) if path is not None else PROTOCOL_PATH
    v2_digest = hashlib.sha256(V2_PROTOCOL_PATH.read_bytes()).hexdigest()
    if v2_digest != V2_PROTOCOL_SHA256:
        raise RecipeError(
            "v2 protocol sha256 does not match the historical lock "
            f"(file {v2_digest}, lock {V2_PROTOCOL_SHA256})"
        )
    raw = protocol_path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PROTOCOL_SHA256:
        raise RecipeError(
            "sealed protocol sha256 does not match the trainer lock "
            f"(file {digest}, lock {PROTOCOL_SHA256})"
        )
    doc = json.loads(raw)
    assert_split(doc)
    assert_knobs(doc)
    doc["_sha256"] = digest
    doc["_path"] = str(protocol_path)
    overlay = load_overlay(V3_PROTOCOL_PATH, digest)
    doc["trainer_paradigm_id"] = overlay["paradigm_id"]
    doc["_trainer_sha256"] = overlay["_sha256"]
    return doc


def jobs_by_role(doc: dict, role: str) -> list[dict]:
    return [job for job in doc["jobs"] if job["role"] == role]
