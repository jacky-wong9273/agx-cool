"""Training configuration and presets.

`full24h` is the intended complete job: one RTX 4080 (16 GB), one desktop CPU,
24 hours of wall clock including the final evaluation. Every schedule (learning
rate, regularizers, opponent mix) is a function of `progress`, the fraction of
the training budget already spent, so the run is complete at 24 hours whatever
the CPU's actor throughput turns out to be. `smoke` shrinks everything so a
CPU-only run finishes in minutes.

The budget math behind the `full24h` numbers is in
`docs/poker/DESIGN_cash_nn_trainer.md`.

`rnn-distill` is the cash-rnn paradigm (`docs/poker/DESIGN_cash_rnn_distill.md`):
the recurrent network of `model_rnn.py` on the published observation
(`official.py`, `features_rnn.py`) at blinds 50/100, street chip-flow rewards
with a constant fold reward and the free-check fold ban, and a decaying
distillation term from a frozen cash-nn v1 teacher (`teacher`, normally the
full24h `best.pt`) on tables dealt at the teacher's 100/200 level.
`rnn-smoke` is its CPU-sized shape check. Every field below the `paradigm`
marker defaults to the v1 behavior, so `full24h` and `smoke` are unchanged.

`rnn-trace-ft` is the offline fine-tune of a cash-rnn checkpoint on official
match traces (`trace_ft.py`, `docs/poker/DESIGN_cash_rnn_trace_ft.md`). Only
its `TRACE_FT_FIELDS` are used; the rest comes from the init checkpoint.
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

    # paradigm: "mlp" is cash-nn v1; "rnn" is cash-rnn (model_rnn.py, features_rnn.py, official views)
    arch: str = "mlp"
    table_seats: int = 0  # > 0 deals every self-play table at this size instead of seat_weights
    blinds: tuple[int, int] = (100, 200)
    phase_hands: int = 40  # rnn: hands per seating phase (opponents, player ids, `recent`)
    rnn_token_embed: int = 16
    rnn_action_hidden: int = 24
    rnn_street_hidden: int = 24

    # rewards. "terminal" is v1 (hand result / 10000 on the last decision);
    # "street" charges each decision its own chips and pays the settled pot on the last one.
    reward_mode: str = "terminal"
    reward_scale: float = 10000.0
    fold_reward: float = 0.0
    check_bonus: float = 0.0
    ban_free_fold: bool = False
    street_lambda: float = -1.0  # < 0: same as gae_lambda; else the lambda across a street boundary
    street_adv_norm: bool = False
    fold_abort_share: float = 0.0  # > 0: stop when the learner folds this share of decisions ...
    fold_abort_after: int = 5_000_000  # ... after this many learner decisions ...
    fold_abort_blocks: int = 3  # ... in this many consecutive hands.jsonl blocks

    # distillation from a frozen cash-nn v1 teacher checkpoint (rnn only)
    teacher: str = ""
    teacher_sha256: str = ""
    teacher_blinds: tuple[int, int] = (100, 200)
    teacher_share_start: float = 0.0  # share of seating phases dealt at teacher_blinds
    teacher_share_end: float = 0.0
    teacher_share_until: float = 1.0  # progress at which the share reaches its end value
    teacher_opponents: float = 0.0  # share of non-learner seats the teacher plays in teacher-level phases
    distill_start: float = 0.0  # weight of KL(teacher || student) on teacher-level decisions
    distill_end: float = 0.0
    distill_until: float = 1.0
    teacher_value_start: float = 0.0  # weight of the value loss toward the teacher's value
    teacher_value_end: float = 0.0
    teacher_value_until: float = 1.0

    # offline fine-tune on official traces (trace_ft.py, rnn-trace-ft only)
    trace_updates: int = 0  # PPO passes over the training jobs' own decisions
    trace_val_fraction: float = 0.25  # share of jobs held out for selection and the KL stop
    trace_max_kl: float = 0.02  # stop once mean KL(pi || behavior) on held-out decisions passes this
    trace_critic_warmup: int = 8  # value-head-only passes before any policy step
    trace_critic_lr: float = 1e-4
    trace_ratio_cap: float = 2.0  # importance ratios in the held-out gain estimate are capped here
    trace_lcb_z: float = 1.645  # best.pt needs a held-out gain whose lower bound beats the init's 0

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

PRESETS["rnn-distill"] = TrainConfig(
    preset="rnn-distill",
    arch="rnn",
    table_seats=6,
    seat_weights=((6, 1.0),),
    blinds=(50, 100),
    width=128,
    blocks=2,
    reward_mode="street",
    reward_scale=1000.0,
    fold_reward=-0.02,
    check_bonus=0.0,
    ban_free_fold=True,
    gae_lambda=0.9,
    street_lambda=0.0,
    street_adv_norm=True,
    fold_abort_share=0.85,
    fold_abort_after=5_000_000,
    fold_abort_blocks=3,
    # export_js.weights_sha256 of full24h best.pt (s011, job 146369), from the PR #252 receipt
    teacher_sha256="729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f",
    teacher_opponents=0.25,
    teacher_share_start=0.5,
    teacher_share_end=0.0,
    teacher_share_until=0.6,
    distill_start=1.0,
    distill_end=0.0,
    distill_until=0.5,
    teacher_value_start=0.5,
    teacher_value_end=0.0,
    teacher_value_until=0.3,
)
PRESETS["rnn-smoke"] = replace(
    PRESETS["rnn-distill"],
    preset="rnn-smoke",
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
    phase_hands=8,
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
    fold_abort_after=0,
    teacher_sha256="",
)
PRESETS["rnn-trace-ft"] = replace(
    PRESETS["rnn-distill"],
    preset="rnn-trace-ft",
    budget_hours=1.0,
    final_eval_reserve_minutes=0.0,
    minibatch=4096,
    epochs=2,
    lr=3e-5,
    lr_final=1e-5,
    warmup_fraction=0.05,
    clip=0.1,
    entropy_start=0.002,
    entropy_end=0.002,
    magnet_start=0.05,
    magnet_end=0.05,
    fold_abort_share=0.0,
    teacher_sha256="",
    teacher_opponents=0.0,
    teacher_share_start=0.0,
    teacher_share_end=0.0,
    distill_start=0.0,
    distill_end=0.0,
    teacher_value_start=0.0,
    teacher_value_end=0.0,
    trace_updates=40,
)
# The fields trace_ft.py takes from rnn-trace-ft (and the command line). Everything else,
# including the encoder, the action set, the rewards, and the model shape, comes from the
# init checkpoint's own config, so the fine-tuned net exports through the same export_rnn path.
TRACE_FT_FIELDS = (
    "preset", "seed", "device", "amp", "minibatch", "epochs", "lr", "lr_final", "warmup_fraction", "weight_decay",
    "clip", "dual_clip", "value_coef", "huber_delta", "entropy_start", "entropy_end", "magnet_start", "magnet_end",
    "max_grad_norm", "teacher", "teacher_sha256", "teacher_opponents", "teacher_share_start", "teacher_share_end",
    "distill_start", "distill_end", "teacher_value_start", "teacher_value_end", "fold_abort_share",
    "trace_updates", "trace_val_fraction", "trace_max_kl", "trace_critic_warmup", "trace_critic_lr",
    "trace_ratio_cap", "trace_lcb_z",
)


def preset(name: str) -> TrainConfig:
    if name not in PRESETS:
        raise ValueError(f"unknown preset {name!r}; choose from {sorted(PRESETS)}")
    return PRESETS[name]


def lerp(start: float, end: float, progress: float) -> float:
    progress = min(max(progress, 0.0), 1.0)
    return start + (end - start) * progress


def ramp(start: float, end: float, until: float, progress: float) -> float:
    """`start` at progress 0, linear to `end` at `until`, then held."""
    return lerp(start, end, progress / until if until > 0 else 1.0)
