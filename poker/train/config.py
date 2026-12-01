"""Training configuration and presets.

`full24h` is the intended complete job: one RTX 4080 (16 GB), one desktop CPU,
24 hours of wall clock including the final evaluation. Every schedule (learning
rate, regularizers, opponent mix) is a function of `progress`, the fraction of
the training budget already spent, so the run is complete at 24 hours whatever
the CPU's actor throughput turns out to be. `smoke` shrinks everything so a
CPU-only run finishes in minutes.

The budget math behind the `full24h` numbers is in
`docs/poker/DESIGN_cash_nn_trainer.md`.
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, fields, replace

from poker.train.actions import DEFAULT_RAISE_FRACTIONS


def allocated_cpus() -> int:
    """CPUs this job should use.

    Under Slurm, `SLURM_CPUS_PER_TASK` is the `--cpus-per-task` request.
    `os.cpu_count()` is the whole machine, so it is only the last fallback:
    using it on a shared node would start an actor per core.
    """
    requested = os.environ.get("SLURM_CPUS_PER_TASK", "")
    if requested.isdigit() and int(requested) > 0:
        return int(requested)
    try:
        return max(len(os.sched_getaffinity(0)), 1)
    except (AttributeError, OSError):
        return os.cpu_count() or 1


def default_actors() -> int:
    """Actor processes: every allocated CPU except the learner and the evaluator."""
    return max(1, allocated_cpus() - 2)


@dataclass(frozen=True)
class TrainConfig:
    preset: str = "full24h"
    seed: int = 20261201
    device: str = "auto"
    budget_hours: float = 24.0
    final_eval_reserve_minutes: float = 30.0

    # self-play
    actors: int = 0
    tables_per_actor: int = 64
    seat_weights: tuple[tuple[int, float], ...] = ((4, 0.2), (5, 0.2), (6, 0.6))
    raise_fractions: tuple[float, ...] = DEFAULT_RAISE_FRACTIONS
    mc_samples: int = 64
    allin_ev: bool = True
    allin_samples: int = 256
    chunk_decisions: int = 2048
    max_policy_lag: int = 3

    # opponent mix: probability per non-learner seat, interpolated over progress
    self_play_start: float = 0.7
    self_play_end: float = 0.5
    bots_start: float = 0.3
    bots_end: float = 0.15
    bot_weights: tuple[tuple[str, float], ...] = (
        ("tag", 0.25), ("lag", 0.25), ("station", 0.15), ("maniac", 0.15), ("nit", 0.1), ("random", 0.1),
    )
    snapshot_minutes: float = 60.0
    league_size: int = 16
    league_recent: int = 3
    max_loaded_snapshots: int = 4

    # model
    width: int = 512
    blocks: int = 3
    token_width: int = 64
    token_layers: int = 2
    token_heads: int = 4

    # optimization (PPO with dual clip, value Huber loss, magnet KL)
    batch_decisions: int = 131072
    minibatch: int = 16384
    epochs: int = 3
    lr: float = 3e-4
    lr_final: float = 3e-5
    warmup_fraction: float = 0.01
    weight_decay: float = 1e-5
    clip: float = 0.2
    dual_clip: float = 3.0
    gae_lambda: float = 0.9
    value_coef: float = 0.5
    huber_delta: float = 1.0
    entropy_start: float = 0.01
    entropy_end: float = 0.002
    magnet_start: float = 0.05
    magnet_end: float = 0.01
    magnet_minutes: float = 120.0
    max_grad_norm: float = 1.0
    amp: bool = True
    gpu_memory_limit_gb: float = 14.5

    # bookkeeping
    checkpoint_minutes: float = 10.0
    log_every_hands: int = 1000
    status_seconds: float = 60.0
    eval_decks: int = 1000
    final_eval_decks: int = 4000
    eval_parallel_hands: int = 96

    def resolved_actors(self) -> int:
        return self.actors if self.actors > 0 else default_actors()

    @property
    def budget_seconds(self) -> float:
        return self.budget_hours * 3600.0

    @property
    def train_seconds(self) -> float:
        return max(self.budget_seconds - self.final_eval_reserve_minutes * 60.0, 1.0)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, payload: dict) -> "TrainConfig":
        names = {item.name for item in fields(cls)}
        clean = {}
        for key, value in payload.items():
            if key not in names:
                continue
            if isinstance(value, list):
                value = tuple(tuple(item) if isinstance(item, list) else item for item in value)
            clean[key] = value
        return cls(**clean)

    def with_overrides(self, **overrides) -> "TrainConfig":
        return replace(self, **{key: value for key, value in overrides.items() if value is not None})

    def dumps(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)


PRESETS: dict[str, TrainConfig] = {
    "full24h": TrainConfig(),
    "smoke": TrainConfig(
        preset="smoke",
        budget_hours=3.0 / 60.0,
        final_eval_reserve_minutes=0.5,
        actors=2,
        tables_per_actor=16,
        mc_samples=32,
        allin_samples=128,
        chunk_decisions=256,
        snapshot_minutes=0.5,
        league_size=4,
        max_loaded_snapshots=2,
        width=128,
        blocks=1,
        token_width=32,
        token_layers=1,
        token_heads=2,
        batch_decisions=2048,
        minibatch=512,
        epochs=2,
        lr=1e-3,
        lr_final=1e-4,
        magnet_minutes=1.0,
        checkpoint_minutes=0.5,
        status_seconds=10.0,
        eval_decks=12,
        final_eval_decks=24,
        eval_parallel_hands=32,
    ),
}


def preset(name: str) -> TrainConfig:
    if name not in PRESETS:
        raise ValueError(f"unknown preset {name!r}; choose from {sorted(PRESETS)}")
    return PRESETS[name]


def lerp(start: float, end: float, progress: float) -> float:
    progress = min(max(progress, 0.0), 1.0)
    return start + (end - start) * progress
