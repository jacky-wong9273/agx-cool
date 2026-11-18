"""One training epoch on train decisions only.

The process refuses a manifest whose role is not train. It does not open
inner or holdout files. Optimizer moments and the torch RNG stay in the run
directory so the 40 epochs are one AdamW run. Weights are written only when
the epoch finishes inside the wall clock.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import torch

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.examples import load_manifest
from poker.caiduo_hbc.model import (
    LineNet,
    assert_parameter_band,
    clip_gradients,
    collate,
    loss_terms,
    configure_fp32,
    decay_groups,
    request_determinism,
    seed_everything,
)
from poker.caiduo_hbc.preflight import assert_isolated_dir, assert_not_tank_branch, assert_virtualenv, redact, reserve_cuda
from poker.caiduo_hbc.protocol import learning_rate
from poker.caiduo_hbc.sealed import (
    BATCH_DECISIONS,
    BETAS,
    MAX_EPOCHS,
    MAX_TRAIN_STEPS,
    PARADIGM_ID,
    SEED,
    WALL_SECONDS,
    WEIGHT_DECAY,
)


def _device_from_index(index: int) -> torch.device:
    return torch.device(f"cuda:{index}")


def _load_rng(path: Path) -> None:
    blob = torch.load(path, map_location="cpu", weights_only=False)
    torch.set_rng_state(blob["cpu"])
    if blob.get("cuda") is not None and torch.cuda.is_available():
        torch.cuda.set_rng_state_all(blob["cuda"])


def _save_rng(path: Path) -> None:
    blob = {"cpu": torch.get_rng_state(), "cuda": None}
    if torch.cuda.is_available():
        blob["cuda"] = torch.cuda.get_rng_state_all()
    torch.save(blob, path)


def mark_gradient(run_dir: Path) -> float:
    path = run_dir / "gradient_started.json"
    if path.exists():
        return float(json.loads(path.read_text())["first_gradient_unix"])
    started = time.time()
    path.write_text(
        json.dumps({"first_gradient_unix": started, "seed": SEED, "paradigm_id": PARADIGM_ID}) + "\n"
    )
    return started


def run_epoch(
    model: LineNet,
    examples: list[dict],
    optimizer: torch.optim.Optimizer,
    epoch: int,
    device: torch.device,
    deadline: float | None,
    steps_already: int,
    run_dir: Path | None = None,
) -> dict:
    model.train()
    generator = torch.Generator(device="cpu")
    generator.manual_seed(SEED + epoch)
    order = torch.randperm(len(examples), generator=generator).tolist()
    steps = 0
    loss_sum = 0.0
    type_sum = 0.0
    size_sum = 0.0
    stopped = None
    marked = run_dir is not None and (run_dir / "gradient_started.json").exists()
    for start in range(0, len(order), BATCH_DECISIONS):
        if steps_already + steps >= MAX_TRAIN_STEPS:
            stopped = "steps"
            break
        if deadline is not None and time.time() > deadline:
            stopped = "wall"
            break
        chosen = [examples[index] for index in order[start : start + BATCH_DECISIONS]]
        batch = collate(chosen, model.recent_flag, device)
        optimizer.zero_grad(set_to_none=True)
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
        loss, loss_type, loss_size = loss_terms(type_logits, size_offset, batch)
        if run_dir is not None and not marked:
            started = mark_gradient(run_dir)
            deadline = started + WALL_SECONDS
            marked = True
        loss.backward()
        clip_gradients(model)
        optimizer.step()
        steps += 1
        loss_sum += float(loss.detach().cpu())
        type_sum += float(loss_type.detach().cpu())
        size_sum += float(loss_size.detach().cpu())
        if deadline is not None and time.time() > deadline:
            stopped = "wall"
            break
    completed = stopped is None
    return {
        "epoch": epoch,
        "steps": steps,
        "loss_mean": (loss_sum / steps) if steps else None,
        "loss_type_mean": (type_sum / steps) if steps else None,
        "loss_size_mean": (size_sum / steps) if steps else None,
        "stopped": stopped,
        "completed": completed,
        "batch": BATCH_DECISIONS,
        "decisions": len(examples),
    }


def build_model(recent_flag: bool, weights: Path | None, device: torch.device) -> tuple[LineNet, int]:
    model = LineNet(recent_flag).float().to(device)
    if weights is not None:
        state = torch.load(weights, map_location="cpu", weights_only=True)
        model.load_state_dict(state)
    count = assert_parameter_band(model)
    return model, count


def build_optimizer(model: LineNet, epoch: int, optim_path: Path | None) -> torch.optim.Optimizer:
    decay, plain = decay_groups(model)
    optimizer = torch.optim.AdamW(
        [
            {"params": decay, "weight_decay": WEIGHT_DECAY},
            {"params": plain, "weight_decay": 0.0},
        ],
        lr=learning_rate(epoch),
        betas=BETAS,
    )
    if optim_path is not None:
        optimizer.load_state_dict(torch.load(optim_path, map_location="cpu", weights_only=False))
    for group in optimizer.param_groups:
        group["lr"] = learning_rate(epoch)
    return optimizer


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Train one epoch on the train split only.")
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--epoch", type=int, required=True)
    parser.add_argument("--weights-in", type=Path, default=None)
    parser.add_argument("--optim-in", type=Path, default=None)
    parser.add_argument("--weights-out", type=Path, required=True)
    parser.add_argument("--optim-out", type=Path, required=True)
    parser.add_argument("--steps-already", type=int, default=0)
    parser.add_argument("--result", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        assert_not_tank_branch()
        assert_virtualenv()
        run_dir = assert_isolated_dir(args.run_dir, "run dir")
        if args.epoch < 1 or args.epoch > MAX_EPOCHS:
            raise RecipeError(f"epoch {args.epoch} is outside 1..{MAX_EPOCHS}")
        doc, examples = load_manifest(args.manifest)
        if doc["role"] != "train":
            raise RecipeError("train process received a non-train manifest")
        if not examples:
            raise RecipeError("train split is empty")
        notes: list[str] = []
        device_index = reserve_cuda()
        configure_fp32()
        request_determinism(notes)
        device = _device_from_index(device_index)
        rng_path = run_dir / "rng.pt"
        if rng_path.is_file():
            _load_rng(rng_path)
        else:
            seed_everything(SEED)
        model, count = build_model(doc["recent_flag"], args.weights_in, device)
        print(f"parameter_count {count}", flush=True)
        optimizer = build_optimizer(model, args.epoch, args.optim_in)
        marker = run_dir / "gradient_started.json"
        deadline = None
        if marker.is_file():
            deadline = float(json.loads(marker.read_text())["first_gradient_unix"]) + WALL_SECONDS
        if deadline is not None and time.time() > deadline:
            result = {
                "epoch": args.epoch,
                "steps": 0,
                "loss_mean": None,
                "stopped": "wall",
                "completed": False,
                "parameter_count": count,
                "determinism": notes,
            }
        else:
            result = run_epoch(
                model,
                examples,
                optimizer,
                args.epoch,
                device,
                deadline,
                args.steps_already,
                run_dir,
            )
            result["parameter_count"] = count
            result["determinism"] = notes
            result["learning_rate"] = learning_rate(args.epoch)
            if result["completed"]:
                args.weights_out.parent.mkdir(parents=True, exist_ok=True)
                torch.save(model.state_dict(), args.weights_out)
                torch.save(optimizer.state_dict(), args.optim_out)
                _save_rng(rng_path)
    except RecipeError as exc:
        print(f"caiduo-hbc train: {redact(str(exc))}", flush=True)
        return 1
    args.result.parent.mkdir(parents=True, exist_ok=True)
    args.result.write_text(json.dumps(result) + "\n")
    print(json.dumps(result), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
