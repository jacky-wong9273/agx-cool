"""Duplicate evaluation of a checkpoint against fixed opponent panels.

Each deck is dealt once per rotation. In rotation `r` player `j` sits in seat
`(j + r) % seats`, with the candidate as player 0, so the candidate holds every
seat's cards and position once against the same opponents in the same
relative order. The per-deck mean over rotations removes most card luck; the
standard error is taken across decks.

Results are reported in mbb per hand (1/1000 of the 200-chip big blind), both
raw and with the all-in luck adjustment from `rewards.py`. The candidate's
policy is sampled (the trained stochastic policy) unless `greedy` is set.

Panels: every scripted style at 6-max and a mixed scripted field at 6, 5, and
4 seats (the fixed panels), plus 6-max against each named league snapshot
(progress against the initial weights and earlier hours). The `score` used to
pick `best.pt` is the mean adjusted mbb/hand over the fixed panels only, so it
is comparable across the run; snapshot panels are reported beside it.

Decks for each panel come from their own seed, so two checkpoints evaluated
with the same `seed` play identical deals.

CLI:

    python -m poker.train.evaluate --checkpoint runs/cash24/final.pt --decks 2000 \
        --snapshot s000=runs/cash24/snapshots/s000.pt
"""

from __future__ import annotations

import argparse
import json
import math
import random
import time
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

import numpy as np
import torch

from poker.sim import BB, Hand
from poker.train import actions as act
from poker.train.checkpoint import load, load_weights
from poker.train.config import TrainConfig
from poker.train.features import Encoder
from poker.train.model import ModelConfig, PolicyValueNet, build_model
from poker.train.rewards import hand_rewards
from poker.train.selfplay import PolicyBank, quantize

CANDIDATE = "candidate"
MIXED_FIELD = ("bot:tag", "bot:lag", "bot:station", "bot:maniac", "bot:nit")


@dataclass(frozen=True)
class Panel:
    name: str
    seats: int
    field: tuple[str, ...]


def fixed_panels() -> list[Panel]:
    panels = [Panel(f"6max_{name}", 6, (f"bot:{name}",)) for name in ("tag", "lag", "station", "nit", "maniac")]
    panels += [Panel(f"{seats}max_mixed", seats, MIXED_FIELD) for seats in (6, 5, 4)]
    return panels


def default_panels(snapshots: Sequence[str] = ()) -> list[Panel]:
    return fixed_panels() + [Panel(f"6max_snap_{name}", 6, (f"snap:{name}",)) for name in snapshots]


def run_panel(
    bank: PolicyBank,
    encoder: Encoder,
    panel: Panel,
    decks: int,
    rng: np.random.Generator,
    parallel: int = 96,
    greedy: bool = False,
    allin_samples: int = 512,
    deck_rng: np.random.Generator | None = None,
) -> dict:
    seats = panel.seats
    deck_rng = rng if deck_rng is None else deck_rng
    jobs = []
    for deck_index in range(decks):
        deck = deck_rng.permutation(52).tolist()
        button = int(deck_rng.integers(seats))
        opponents = [panel.field[(deck_index + k) % len(panel.field)] for k in range(seats - 1)]
        for rotation in range(seats):
            assign = [""] * seats
            assign[rotation] = CANDIDATE
            for k, policy in enumerate(opponents):
                assign[(rotation + 1 + k) % seats] = policy
            jobs.append((deck_index, rotation, deck, button, assign))
    raw = np.zeros((decks, seats))
    adjusted = np.zeros((decks, seats))
    dummy = random.Random(0)
    pending = list(reversed(jobs))
    active: list[tuple[Hand, tuple]] = []
    while pending or active:
        while pending and len(active) < parallel:
            job = pending.pop()
            active.append((Hand(seats, job[3], dummy, deck=job[2]), job))
        observations = [hand.observation(hand.to_act) for hand, _ in active]
        policies = [job[4][hand.to_act] for hand, job in active]
        batch = quantize(encoder.encode_batch(observations))
        chosen, _ = bank.decide(policies, batch, greedy=greedy)
        still = []
        for (hand, job), obs, choice in zip(active, observations, chosen):
            hand.act(hand.to_act, act.decode(int(choice), obs, encoder.fractions))
            if hand.to_act is None:
                result = hand.result()
                public_actions = hand.observation(0)["actions"]
                rewards = hand_rewards(result, public_actions, seats, rng=rng, samples=allin_samples)
                hero = job[1]
                raw[job[0], job[1]] = result["deltas"][hero]
                adjusted[job[0], job[1]] = rewards[hero]
            else:
                still.append((hand, job))
        active = still
    scale = 1000.0 / BB
    per_deck_raw = raw.mean(axis=1) * scale
    per_deck_adj = adjusted.mean(axis=1) * scale
    stderr = lambda values: float(values.std(ddof=1) / math.sqrt(len(values))) if len(values) > 1 else float("nan")
    return {
        "panel": panel.name,
        "seats": seats,
        "decks": decks,
        "hands": decks * seats,
        "mbb_raw": float(per_deck_raw.mean()),
        "se_raw": stderr(per_deck_raw),
        "mbb_adjusted": float(per_deck_adj.mean()),
        "se_adjusted": stderr(per_deck_adj),
    }


def evaluate_weights(
    cfg: TrainConfig,
    model_config: ModelConfig,
    candidate_state: dict,
    snapshots: dict[str, str | Path],
    decks: int,
    seed: int,
    greedy: bool = False,
) -> dict:
    started = time.time()
    rng = np.random.default_rng(seed)
    encoder = Encoder(cfg.raise_fractions, cfg.mc_samples)
    bank = PolicyBank(encoder.fractions, rng)
    candidate = build_model(model_config)
    candidate.load_state_dict(candidate_state)
    bank.set_net(CANDIDATE, candidate)
    for name, path in snapshots.items():
        model: PolicyValueNet = build_model(model_config)
        model.load_state_dict(load_weights(path))
        bank.set_net(f"snap:{name}", model)
    fixed = {panel.name for panel in fixed_panels()}
    panels = []
    for panel in default_panels(list(snapshots)):
        deck_rng = np.random.default_rng([seed, zlib.crc32(panel.name.encode())])
        row = run_panel(bank, encoder, panel, decks, rng, cfg.eval_parallel_hands, greedy, cfg.allin_samples, deck_rng)
        row["fixed"] = panel.name in fixed
        panels.append(row)
    score = float(np.mean([row["mbb_adjusted"] for row in panels if row["fixed"]]))
    return {"score": score, "panels": panels, "decks": decks, "greedy": greedy, "seconds": time.time() - started}


def format_table(report: dict) -> str:
    lines = [f"{'panel':<22}{'hands':>8}{'mbb/h adj':>12}{'±se':>9}{'mbb/h raw':>12}{'±se':>9}"]
    for row in report["panels"]:
        lines.append(
            f"{row['panel']:<22}{row['hands']:>8}{row['mbb_adjusted']:>12.1f}{row['se_adjusted']:>9.1f}"
            f"{row['mbb_raw']:>12.1f}{row['se_raw']:>9.1f}"
        )
    lines.append(f"score (mean adjusted mbb/hand over the fixed scripted panels): {report['score']:.1f}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> dict:
    parser = argparse.ArgumentParser(description="Duplicate evaluation of a cash-table checkpoint.")
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--decks", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--greedy", action="store_true")
    parser.add_argument("--snapshot", action="append", default=[], help="name=path of a league snapshot to play against")
    parser.add_argument("--json", help="also write the report here")
    args = parser.parse_args(argv)
    torch.set_num_threads(1)
    payload = load(args.checkpoint)
    meta = payload["meta"]
    cfg = TrainConfig.from_dict(meta["config"])
    model_config = ModelConfig(**meta["model_config"])
    snapshots = dict(item.split("=", 1) for item in args.snapshot)
    report = evaluate_weights(cfg, model_config, payload["learner"]["model"], snapshots, args.decks, args.seed, args.greedy)
    print(format_table(report))
    if args.json:
        Path(args.json).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    main()
