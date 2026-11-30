"""Locked farm entry. The sbatch command is `train`.

`python -m poker.cfr_blueprint train --run-dir "$RUN"` is the farm run.
It uses the constants in locked.py. `--probe` on that command is the CPU
construction check. A flag-only `--probe` still reaches the same check.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
import time
from pathlib import Path

import numpy as np

from poker.cfr_blueprint.engine import load_engine
from poker.cfr_blueprint.export_js import render
from poker.cfr_blueprint.locked import (
    DEFAULT_RUN_DIR,
    DISTILL_BATCH,
    DISTILL_EPOCHS,
    DISTILL_HANDS,
    MAX_CYCLES,
    MAX_INFOSETS,
    MCCFR_WALL_SECONDS,
    MIN_CYCLES,
    N_SEATS,
    PARADIGM_ID,
    SEED,
)
from poker.cfr_blueprint.mccfr import Blueprint, one_traversal
from poker.cfr_blueprint.net import init_weights, train_numpy, train_torch
from poker.cfr_blueprint.preflight import assert_run_dir, reserve_cuda
from poker.cfr_blueprint.scorecard import score_role

COMMANDS = ("train",)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m poker.cfr_blueprint",
        description="Coarse CFR blueprint. The farm command is train.",
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="{train}")
    train = commands.add_parser(
        "train",
        help="Train the coarse CFR blueprint and distill act(view).",
        description=(
            "Train the coarse CFR blueprint and distill act(view). "
            "The sbatch does not pass --probe. "
            "--probe is the CPU construction check, not the locked farm run."
        ),
        prog="python -m poker.cfr_blueprint train",
    )
    train.add_argument("--run-dir", default=DEFAULT_RUN_DIR)
    train.add_argument(
        "--probe",
        action="store_true",
        help="CPU construction probe. Not the locked farm run.",
    )
    return parser


def cli_argv(argv: list[str] | None = None) -> list[str]:
    """Keep `train` required on the parser, and still accept a flag-only probe.

    `train.sbatch` passes `train` before `--run-dir`. The construction check
    used to be `--probe` with no subcommand. A word other than `train` is
    left unchanged so argparse rejects it.
    """
    raw = list(sys.argv[1:] if argv is None else argv)
    if (raw[:1] and raw[0] in COMMANDS) or (raw and not raw[0].startswith("-")):
        return raw
    return ["train", *raw]


def _save_blueprint(run_dir: Path, blueprint: Blueprint, traversals: int) -> None:
    keys = []
    regret = []
    strategy = []
    for key, row in blueprint.regret.items():
        button, seat, private, history = key
        keys.append(
            {
                "button": button,
                "seat": seat,
                "private": list(private),
                "history": list(history),
            }
        )
        regret.append(row)
        strategy.append(blueprint.strategy[key])
    regret_arr = np.asarray(regret, dtype=np.float64) if regret else np.zeros((0, 5))
    strategy_arr = np.asarray(strategy, dtype=np.float64) if strategy else np.zeros((0, 5))
    np.savez_compressed(run_dir / "blueprint.npz", regret=regret_arr, strategy=strategy_arr)
    (run_dir / "blueprint.keys.json").write_text(
        json.dumps({"traversals": traversals, "infosets": len(keys), "keys": keys})
    )


def run(argv: list[str] | None = None) -> dict:
    args = build_parser().parse_args(cli_argv(argv))
    if args.command != "train":
        raise SystemExit(f"unknown command {args.command}")
    probe = bool(args.probe)
    engine, hashes = load_engine()
    if probe:
        run_dir = Path(args.run_dir)
        if args.run_dir == DEFAULT_RUN_DIR:
            run_dir = Path("/tmp/cfr-blueprint-probe")
        run_dir.mkdir(parents=True, exist_ok=True)
        cycles = 1
        distill_hands = 4
        epochs = 1
        device = "numpy"
        gpu_index = None
    else:
        run_dir = assert_run_dir(Path(os.path.expandvars(args.run_dir)).expanduser())
        run_dir.mkdir(parents=True, exist_ok=True)
        cycles = MAX_CYCLES
        distill_hands = DISTILL_HANDS
        epochs = DISTILL_EPOCHS
        device = "cuda"
        gpu_index = reserve_cuda()
    rng = random.Random(SEED)
    blueprint = Blueprint()
    started = time.time()
    traversals = 0
    stopped = "max_cycles"
    target = cycles * N_SEATS * N_SEATS
    while traversals < target:
        if not probe and time.time() - started >= MCCFR_WALL_SECONDS:
            stopped = "wall_clock"
            break
        if len(blueprint) >= MAX_INFOSETS:
            stopped = "infoset_cap"
            break
        traversals += 1
        one_traversal(engine, blueprint, traversals, rng)
        if traversals % (N_SEATS * N_SEATS) == 0:
            done = traversals // (N_SEATS * N_SEATS)
            print(
                f"cycle {done} traversals {traversals} infosets {len(blueprint)} "
                f"expansions {blueprint.expansions} visits {blueprint.visits}",
                flush=True,
            )
    cycles_done = traversals // (N_SEATS * N_SEATS)
    if not probe and cycles_done < MIN_CYCLES:
        raise SystemExit(
            f"MCCFR finished {cycles_done} cycles, under the minimum {MIN_CYCLES}, stop {stopped}"
        )
    from poker.cfr_blueprint.distill import collect

    features, target_p, legal = collect(engine, blueprint, distill_hands, rng)
    weights = init_weights(SEED)
    if device == "cuda":
        weights, loss = train_torch(weights, features, target_p, legal, epochs, DISTILL_BATCH, SEED)
        optimizer = "adamw"
    else:
        weights, loss = train_numpy(weights, features, target_p, legal, epochs, DISTILL_BATCH, SEED)
        optimizer = "numpy-sgd"
    source = render(weights)
    (run_dir / "act.js").write_text(source)
    np.savez_compressed(
        run_dir / "distill.npz",
        **{key: value for key, value in weights.items()},
    )
    _save_blueprint(run_dir, blueprint, traversals)
    report = {
        "paradigm_id": PARADIGM_ID,
        "command": args.command,
        "probe": probe,
        "poker_py_sha256": hashes,
        "seed": SEED,
        "traversals": traversals,
        "cycles": cycles_done,
        "stop": stopped,
        "infosets": len(blueprint),
        "visits": blueprint.visits,
        "expansions": blueprint.expansions,
        "mccfr_seconds": round(time.time() - started, 3),
        "distill_rows": int(features.shape[0]),
        "distill_epochs": epochs,
        "distill_loss": loss,
        "optimizer": optimizer,
        "gpu_index": gpu_index,
        "act_bytes": len(source.encode()),
        "nash_claim": False,
        "holdout_parsed": False,
        "search_inside_act": False,
    }
    if not probe:
        report["g1"] = score_role(engine, weights, "train")
        report["g2"] = score_role(engine, weights, "inner")
        report["g3"] = None
    (run_dir / "train_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("command", "probe", "traversals", "infosets", "distill_rows", "distill_loss", "act_bytes", "stop")}), flush=True)
    return report


def main(argv: list[str] | None = None) -> int:
    run(argv)
    return 0
