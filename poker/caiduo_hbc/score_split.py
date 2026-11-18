"""Score one frozen checkpoint on one split.

The inner process receives inner paths and a checkpoint. The train score
receives train paths. Holdout paths are loaded only with `--g3`, and only
after this run directory has a G2 pass whose checkpoint hash matches.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

import torch

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.examples import load_manifest
from poker.caiduo_hbc.metrics import filter_original4, summarize
from poker.caiduo_hbc.model import LineNet, collate, configure_fp32, decode_actions, request_determinism
from poker.caiduo_hbc.preflight import (
    assert_isolated_dir,
    assert_not_tank_branch,
    assert_virtualenv,
    redact,
    reserve_cuda,
)
from poker.caiduo_hbc.sealed import BATCH_DECISIONS, PARADIGM_ID, SEED


def predict(model: LineNet, examples: list[dict], device: torch.device) -> list[dict]:
    model.eval()
    predictions: list[dict] = []
    with torch.no_grad():
        for start in range(0, len(examples), BATCH_DECISIONS):
            chosen = examples[start : start + BATCH_DECISIONS]
            batch = collate(chosen, model.recent_flag, device)
            type_logits, size_offset = model(
                batch["type_idx"],
                batch["street_idx"],
                batch["pos_idx"],
                batch["self_bit"],
                batch["size_frac"],
                batch["recent_bit"],
                batch["lengths"],
                batch["static"],
            )
            predictions.extend(
                decode_actions(
                    type_logits,
                    size_offset,
                    batch["mask"],
                    batch["lo"],
                    batch["hi"],
                    batch["scale"],
                )
            )
    return predictions


def load_checkpoint(path: Path, device: torch.device) -> tuple[LineNet, dict]:
    blob = torch.load(path, map_location="cpu", weights_only=False)
    if "state_dict" not in blob:
        raise RecipeError("checkpoint has no state_dict")
    model = LineNet(bool(blob["recent_flag"])).float()
    model.load_state_dict(blob["state_dict"])
    model.to(device)
    return model, blob


def claim_g3(run_dir: Path, checkpoint: Path) -> None:
    gate = run_dir / "g2_pass.json"
    if not gate.is_file():
        raise RecipeError("G3 requires a recorded G2 pass")
    info = json.loads(gate.read_text())
    digest = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    if digest != info.get("checkpoint_sha256"):
        raise RecipeError("G3 checkpoint does not match the G2 pass")
    marker = run_dir / "g3_started.json"
    try:
        fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    except FileExistsError as exc:
        raise RecipeError("G3 already started in this run directory") from exc
    with os.fdopen(fd, "w") as handle:
        handle.write(json.dumps({"checkpoint_sha256": digest, "seed": SEED}) + "\n")


def score_examples(model: LineNet, examples: list[dict], device: torch.device) -> dict:
    return summarize(examples, predict(model, examples, device))


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Score a checkpoint on one split.")
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--g3", action="store_true")
    args = parser.parse_args(argv)
    try:
        assert_not_tank_branch()
        assert_virtualenv()
        assert_isolated_dir(args.run_dir, "run dir")
        device = torch.device(f"cuda:{reserve_cuda()}")
        configure_fp32()
        request_determinism([])
        if args.g3:
            claim_g3(args.run_dir, args.checkpoint)
        doc, examples = load_manifest(args.manifest)
        if doc["role"] == "holdout" and not args.g3:
            raise RecipeError("holdout score requires --g3")
        if args.g3 and doc["role"] != "holdout":
            raise RecipeError("G3 scores the holdout")
        model, blob = load_checkpoint(args.checkpoint, device)
        if blob.get("paradigm_id") != PARADIGM_ID:
            raise RecipeError("checkpoint paradigm id")
        predictions = predict(model, examples, device)
        summary = summarize(examples, predictions)
        summary["role"] = doc["role"]
        summary["epoch"] = blob.get("epoch")
        summary["parameter_count"] = blob.get("parameter_count")
        if doc["role"] == "holdout":
            summary = {
                "role": "holdout",
                "epoch": blob.get("epoch"),
                "parameter_count": blob.get("parameter_count"),
                "expanded": summary,
                "original4": summarize(*filter_original4(examples, predictions)),
            }
    except RecipeError as exc:
        print(f"caiduo-hbc score: {redact(str(exc))}", flush=True)
        return 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(summary, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
