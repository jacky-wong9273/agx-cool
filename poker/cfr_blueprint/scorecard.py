"""G1 and G2 on a frozen act(). Holdout is refused.

The bars stay the sealed constants. A miss is the expected scorecard result
for a blueprint that is not trying to be 財多身子弱. It is not a reason to
move a bar, and it does not open G3.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from poker.caiduo_hbc.metrics import g1_pass, g2_pass, summarize
from poker.caiduo_hbc.sealed import (
    G1_EXACT,
    G2_BOTH_RAISE,
    G2_EXACT,
    G2_POSTFLOP,
    G2_TYPE,
    G3_RATE,
)
from poker.cfr_blueprint.act import act
from poker.cfr_blueprint.engine import repo_root

PROTOCOL = repo_root() / "docs" / "poker" / "traces" / "2026-11-14_caiduo_hbc_line.json"


def _to(action: dict):
    if action.get("type") in ("bet", "raise") and isinstance(action.get("to"), int) and not isinstance(action.get("to"), bool):
        return int(action["to"])
    return None


def load_role(role: str, data_dir: Path | None = None) -> list[dict]:
    if role not in ("train", "inner"):
        raise SystemExit(f"refusing to parse the {role} split")
    protocol = json.loads(PROTOCOL.read_text())
    jobs = [job for job in protocol["jobs"] if job["role"] == role]
    root = data_dir or (repo_root() / "poker" / "caiduo_hbc" / "data")
    rows = []
    for job in jobs:
        path = root / f"{job['job_id']}_seat{job['seat']}.jsonl"
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != job["sha256"]:
            raise SystemExit(f"sha256 mismatch {path.name}")
        for line in raw.splitlines()[1:-2]:
            rows.append(json.loads(line))
    return rows


def score_rows(engine, weights, rows: list[dict]) -> dict:
    examples = []
    preds = []
    for row in rows:
        obs = row["observation"]
        action, legal = act(engine, weights, obs)
        examples.append(
            {
                "requested_type": (row.get("action") or {}).get("type"),
                "requested_to": _to(row.get("action") or {}),
                "applied_type": (row.get("applied_action") or {}).get("type"),
                "applied_to": _to(row.get("applied_action") or {}),
                "street": obs.get("street"),
            }
        )
        pred = {"type": action["type"], "legal": bool(legal)}
        if action["type"] in ("bet", "raise"):
            pred["to"] = action.get("to")
        preds.append(pred)
    summary = summarize(examples, preds)
    return summary


def score_role(engine, weights, role: str, data_dir: Path | None = None) -> dict:
    rows = load_role(role, data_dir)
    summary = score_rows(engine, weights, rows)
    passed = g1_pass(summary) if role == "train" else g2_pass(summary)
    return {
        "role": role,
        "rows": len(rows),
        "summary": summary,
        "pass": bool(passed),
        "holdout_parsed": False,
        "bars": {
            "G1_exact": G1_EXACT,
            "G2_exact": G2_EXACT,
            "G2_type": G2_TYPE,
            "G2_postflop": G2_POSTFLOP,
            "G2_both_raise": G2_BOTH_RAISE,
            "G3": G3_RATE,
        },
    }
