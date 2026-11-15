"""Load the examples named by one split manifest.

A train manifest has train jobs only. An inner manifest has inner jobs only.
A holdout manifest is loaded only when `g3` is set on it, which the fit writes
after G2 passes.
"""

from __future__ import annotations

import json
from pathlib import Path

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.schema import parse_examples


def load_manifest(path: Path) -> tuple[dict, list[dict]]:
    doc = json.loads(Path(path).read_text())
    role = doc.get("role")
    if role not in ("train", "inner", "holdout"):
        raise RecipeError(f"manifest role {role!r}")
    if role == "holdout" and doc.get("g3") is not True:
        raise RecipeError("holdout decisions are not loaded until G3")
    recent_flag = bool(doc.get("recent_flag"))
    examples: list[dict] = []
    for job in doc["jobs"]:
        if job.get("role") != role:
            raise RecipeError(f"manifest role {role} contains {job.get('role')}")
        path_job = Path(job["path"])
        rows, _audit = parse_examples(path_job, job, recent_flag)
        examples.extend(rows)
    return doc, examples
