"""Self-play league, v8.12. Shared encoder, three parallel trunks, PPO.

v8.12 is the ``--full`` default. 40000 rounds: 4000 path-warm, 28000
nets-only, 8000 late (v5 + v6 + the four nets). The learning rate
re-warms every 4000 rounds. Weights and Adam moments are not reset.
Path α/β are the exp formula of the length after the step. The tip is
still only the late block.

``--curriculum v811`` is the previous plan: 80000 rounds, flat path
0.04/0.06, break +0.05, star +2.

v8.11 is the ``--curriculum v811`` sheet. Same 80000 rounds as v8.10: 10000 warm,
60000 nets-only, 10000 late. The tip is still only that late block.
Path α/β stay 0.04/0.06, delta only, with no mid-zero scale and no wave
cap. Move, shoot, and ability each have their own advantage. The ability
trunk does not run while the skill is on cooldown.

``--curriculum v810`` is the previous plan: the same blocks on the v8.9
reward sheet and the sequential trunks. Warm path α/β start elevated and
anneal to 0.05/0.02; the wave cap stays ±1. Warm Adam peaks at 5e-3.

``--curriculum v89`` is the previous 50000-round plan (no warm, 4→8
copy, the four v8.8 teachers, three matches).

v8.9 is ``--curriculum v89``. 50000 rounds and no star-stage warm.
Rounds 1–40000 are the platform's one star, four nets, one match, with
the learning rate re-warmed every 5000 rounds and no weight or Adam
reset. Rounds 40001–50000 true-copy those four nets to eight (a separate
Adam each), shuffle in the same teachers as v8.8, and play three matches
a round. Held checks every 500 rounds in the first 40000 do not tip. The
tip is taken only from the last 10000. Each bot is three trunks: move,
shoot, and ability, about 60/30/10 of ~64k parameters. The ability trunk
runs first. Its gate and raw logit are extra inputs on move and shoot.
``--curriculum v88`` is the previous 50000-round plan (warm, then one
star, then the late block, one shared trunk, ability-scale charges).
``--curriculum v87`` (or ``stages``) is the v8.7 10000-round A/B/C plan.
``--curriculum v86`` is the bridge.

Self-play league, v8.8. Four nets, then a true copy to eight, PPO.

``--curriculum v88`` is 50000 rounds: 2000 warm rounds drop the star
wave 5, 4, 3, 2, then 38000 rounds of the platform's one star, then
10000 rounds with the four nets copied to eight (separate Adam states),
three matches a round, and the edge-clearer, kill-focus, v5, and v6
teachers shuffled in. The learning rate re-warms at each warm boundary
and every 5000 rounds after warm. Weights are not reset. Nothing is
checkpointed or evaluated during warm, and the tip is taken only from
the last 10000 rounds.

Self-play league, v8.7. Twelve locked nets, three of each loadout, PPO.

v8.7 keeps the v8.6 league and the v8.5 reward, and replaces the 50-round
warm-up plus the 200-round bridge with a staged star curriculum over the
10000 rounds. Stage A is 1000 rounds at 5 stars on all five sites, stage B
is 5000 rounds at 3 stars on the center and the sites north and south of
it, and stage C is 4000 rounds of the platform one-star game. The star
coefficient steps 8, then 5, then 2, and stage C is +2 from its first
round. Between stages the learning rate and the entropy bonus re-warm part
of the way back toward their peaks and then cosine down again. Weights and
Adam moments are not reset. ``--curriculum v86`` is the v8.6 schedule
(50 warm rounds, then the bridge). Each stage writes
``checkpoints/stage{A,B,C}/net_XX.pt`` and ``opt_XX.pt`` and does not
touch the other stages' files.

v8.6 keeps the v8.5 reward and takes the teachers out of the training
tables. v5 and v6 were taking the stars, so a net's star term almost
never fired. The four free nets had collapsed onto shield, so boost,
pierce, and cloak were not trained. Every seat is locked:

    shield  0, 4, 8
    boost   1, 5, 9
    pierce  2, 6, 10
    cloak   3, 7, 11

Each table is one of each skill. ``--farmers 0`` (the default) seats no
v5, no v6, no edge, and no hunter. ``--farmers 1`` puts v5 in place of
one shield net, rotating through seats 0, 4, and 8. ``--league v85`` is
the v8.5 roster exactly: eight nets (four locked, four free) and the
four teachers, with the v8.5 seating.

The reward is still v8.5. The breadcrumb (``--breadcrumb star``) is a
potential on the shortest open path, on the current terrain, from the
seat to the nearest live star, else the nearest star site, paid on every
tick the distance changes. It anneals from 0.5 a cell to
``--breadcrumb-full`` (0.1) over the bridge and stays on. The place
reward (``--place-key points``) ranks on official points alone, seats
tied on points sharing, so a hull chip in a points tie no longer costs a
place. Logs, samples and the held league keep the official standings.
``--league v85 --breadcrumb center --breadcrumb-full 0 --place-key
standings`` replays v8.4.

v8.4 keeps the v8.3 rank reward and plays it on the platform engine
(``--engine platform``) and the 32 recorded AGX maps (``--map platform``):
the platform executor, call cadence, vision, shell hits, reload, skills,
bombs, kill credit, spawns, and observation schema, as traced. Under its
shell rules (``--shell-rules platform``) diagonal shells bounce off steel
and can hit their owner, straight shells stop on steel, brick and mounds
absorb. The fire head is drawn after move and aim, and ``--fire-guard``
masks a shot that is a steel dud or can bounce back onto the shooter's
cell or its move cell. ``--wasted-shot`` (0.05) charges each shell that
ends without touching a rival tank or shell. ``--shell-rules v8.2
--fire-guard off --wasted-shot 0 --hidden 256 --breadcrumb center
--breadcrumb-full 0 --place-key standings`` replays v8.3 (the v8.2 engine
and the generated maps).

Default reward (v8.3, ``--reward rank``) is official points: +2 per star,
+3 per kill, −0.5 per hull point, and each death −(2 + ρ × ticks out / 50),
where ρ is the league's points per live window and the final death is out
for every tick left. Place is +9/+3/−3/−9 on the official standings, and
an eliminated seat's place is not discounted for the ticks it sat out.
Idle −0.5 and star-denied −0.25 per wave stay. The platform's star, pickup,
and standings rules apply. ``--reward default`` is the v8.2 reward
(windowed dense + taken-out curve + place +50/0/−40/−60 + idle and
star-denied) on the v8.2 simulator. ``--reward locked`` is the PR #39
reward exactly. Ablations: ``place_only``, ``place_jacky``.

Dense ``−0.5×hp_lost`` is hull damage inside the 50-tick window only.
A lost life is not subtracted again there; the taken-out curve covers it.

    python3 -m tank.v8.train --full
    bash tank/v8/run.sh --full

CUDA when it is present (batch-1 forwards, PPO update). CPU smoke otherwise,
unless ``--full``.

PPO regresses the critic on return / ``--value-scale`` (10 under rank, 50
under the v8.2 modes, so the targets are the same size), splits each epoch
into ``--minibatches`` (2), and stops a net's round early past 1.5 x
``--target-kl`` (0.02). See docs/tank/v8/TRAINING.md.

``--full`` plays exactly ``--rounds`` (10000) rounds of 1200 ticks on a
348 -> 128 -> 128 trunk (``--hidden 128``; v8.3 was ``--hidden 256``,
256 -> 256, and ``python3 -m tank.v8.budget`` measures both against the
seat CPU budget). There is no early stop. Those 10000 rounds are stages
A (1000 × 5 stars, coefficient 8, breadcrumb 0.5, bombs off), B (5000 × 3
stars on the center column, coefficient 5, breadcrumb halfway to
``--breadcrumb-full``, bombs on), and C (4000 × 1 star, coefficient 2,
breadcrumb ``--breadcrumb-full``, the platform one-star rule). Stage A
ramps Adam from ``--lr / --stage-rewarm`` to ``--lr`` over 50 rounds and
then cosines to ``--lr-end``. Stages B and C re-warm to halfway and a
quarter of the way from the floor back to the peak, over the same 50
rounds, then cosine to the floor again. Entropy uses that same shape.
``--curriculum v86`` restores the 50-round warm-up and the ``--bridge``
anneal. v8.6 warm and full rounds use the same skill tables: three tables,
one of each loadout, no teacher. The breadcrumb is the v8.1 lesson: a
corner seat's 5×5 tile view does not show the center, so the star term
never fires until the walk inward is paid. v8.7 does not anneal seating.
``--league v85`` is the v8.5 roster and, unless ``--curriculum stages`` is
set, the v8.5 bridge. Every ``--eval-every`` full rounds (default 20) a
fixed greedy held league scores

    mean_place - 0.05 * mean_score - 0.15 * mean_kills

Place is tie-shared. The held league keeps the platform one-star rules.
Each net keeps its own best 3 weight files under
``checkpoints/net_XX/top{1,2,3}.pt``. Those files are that net only, not a
shared pack of every net. ``best.js`` loads the single top1 with the best
score (``checkpoints/tip.json``). The end of each stage also writes
``checkpoints/stageA`` (and B, C): one weight file and one Adam file per
net, and that directory is not overwritten by a later stage.
"""

from __future__ import annotations

import atexit
import argparse
import copy
import itertools
import json
import math
import random
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from functools import partial
from pathlib import Path

import torch
import torch.nn as nn
from torch.distributions import Categorical

from tank.v8.actions import (
    commands_from_heads,
    commands_from_split,
    fallback_act,
    guarded_fire,
    masks,
    sanitize_commands,
)
from tank.v8.constants import (
    ABILITY_HORIZON,
    ABILITY_SUCCESS,
    ABILITY_WASTE,
    BOT_EDGE,
    BOT_HUNTER,
    BOT_V5,
    BOT_V6,
    BREADCRUMB_FULL,
    BRIDGE_ROUNDS,
    DEFAULT_SEED,
    FORFEIT_EMA,
    FORFEIT_RATE,
    FORFEIT_RATE_MAX,
    FORFEIT_RATE_MIN,
    FULL_ROUNDS,
    HIDDEN,
    IDLE_NO_STAR,
    IDLE_PENALTY,
    IDLE_STAR_PRESENT,
    LOADOUTS,
    N_AIM,
    N_BOMB,
    N_BOTS,
    N_CAST,
    N_FIRE,
    N_LOCKED,
    N_MOVE,
    N_NETS,
    N_UTIL,
    SEAT_SKILLS,
    SKILL_COPIES,
    V85_EDGE,
    V85_HUNTER,
    V85_N_BOTS,
    V85_N_LOCKED,
    V85_N_NETS,
    V85_SKILLS,
    V85_V5,
    V85_V6,
    SCORE_KILL,
    SCORE_STAR,
    STAR_CELLS,
    STAR_COEF,
    STAR_DENIED,
    STAR_WARMUP_CENTER,
    STAR_WARMUP_COEF,
    STAR_WARMUP_PER_WAVE,
    STAR_WARMUP_ROUNDS,
    STAGE_B_SITES,
    STAGE_REWARM_FRAC,
    STAGE_REWARM_ROUNDS,
    STAGE_ROUNDS,
    STAGE_WAVES,
    STARS_PER_WAVE,
    USELESS_MOVE_WALL,
    USELESS_SELF_BOMB,
    USELESS_WALL_FIRE,
    V88_EVAL_LATE,
    V88_EVAL_REAL,
    V88_LATE_ROUNDS,
    V88_LATE_START,
    V88_N_EARLY,
    V88_N_LATE,
    V88_REAL_ROUNDS,
    V88_REAL_START,
    V88_REWARM_EVERY,
    V88_ROUNDS,
    V88_SKILLS,
    V88_WARM_ROUNDS,
    V88_WARM_STEP,
    V88_WARM_WAVES,
    V88_EDGE,
    V88_HUNTER,
    V88_V5,
    V88_V6,
    V89_EARLY_ROUNDS,
    V89_EVAL_EARLY,
    V89_EVAL_LATE,
    V89_LATE_ROUNDS,
    V89_LATE_START,
    V89_N_EARLY,
    V89_N_LATE,
    V89_REWARM_EVERY,
    V89_ROUNDS,
    V89_SKILLS,
    V89_ABILITY_IDLE_COEF,
    V89_ABILITY_IDLE_TAU,
    V89_ACTIVE_HIT,
    V89_ACTIVE_KILL,
    V89_ACTIVE_STAR,
    V89_LIFE_LOSS,
    V89_PATH_CLOSER,
    V89_PATH_FARTHER,
    V89_PATH_WAVE_CAP,
    V89_MOVE_STAR,
    V89_RANK_TABLE,
    V89_REPAIR_BASE,
    V89_RICOCHET,
    V89_SHOOT_BREAK,
    V89_SHOOT_HIT,
    V89_SHOOT_KILL,
    V89_UNSEEN_CANCEL,
    V89_UNSEEN_ENTER,
    V89_WAVE,
    V810_EVAL_LATE,
    V810_EVAL_NETS,
    V810_LATE_ROUNDS,
    V810_LATE_START,
    V810_N_NETS,
    V810_NETS_ROUNDS,
    V810_NETS_START,
    V810_PATH_CLOSER_WARM,
    V810_PATH_FARTHER_WARM,
    V810_POOL,
    V810_REWARM_EVERY,
    V810_ROUNDS,
    V810_V5,
    V810_V6,
    V810_WARM_LR,
    V810_WARM_LR_END,
    V810_WARM_ROUNDS,
    V811_ACTIVE_BASE,
    V811_ACTIVE_KILL,
    V811_ACTIVE_STAR,
    V811_ABILITY_IDLE_COEF,
    V811_ABILITY_IDLE_TAU,
    V811_EVAL_LATE,
    V811_LATE_ROUNDS,
    V811_LATE_START,
    V811_MOVE_KILL_SHARE,
    V811_MOVE_STAR,
    V811_MOVE_STAR_SHARE,
    V811_NETS_ROUNDS,
    V811_PATH_CLOSER,
    V811_PATH_FARTHER,
    V811_ROUNDS,
    V811_SHOOT_BREAK,
    V811_SHOOT_HIT,
    V811_SHOOT_KILL,
    V811_TICK_IDLE,
    V811_WAVE,
    V811_WARM_ROUNDS,
    V812_EVAL_LATE,
    V812_EVAL_NETS,
    V812_LATE_ROUNDS,
    V812_LATE_START,
    V812_NETS_ROUNDS,
    V812_NETS_START,
    V812_PATH_ALPHA0,
    V812_PATH_ALPHA0_WARM,
    V812_PATH_BETA0,
    V812_PATH_BETA0_WARM,
    V812_PATH_D_MAX,
    V812_PATH_GAMMA,
    V812_REWARM_EVERY,
    V812_ROUNDS,
    V812_WARM_ROUNDS,
    V812_ACTIVE_BASE,
    V812_ACTIVE_KILL,
    V812_ACTIVE_STAR,
    V812_BREAK_SIGHT,
    V812_MOVE_KILL_SHARE,
    V812_MOVE_STAR,
    V812_MOVE_STAR_SHARE,
    V812_SHOOT_BREAK,
    V812A_ABILITY_IDLE_FLOOR,
    V812A_BC_KL0,
    V812A_BC_KL_ROUNDS,
    V812A_EVAL_ROUNDS,
    V812A_FRESH_SEED_OFFSET,
    V812A_GRASS_FLOOR,
    V812A_PICK_Z,
    V812A_POOL,
    V812A_SCRIPTED_TABLES,
    V812A_V7,
    SAMPLE_EARLY_EVERY,
    SAMPLE_EARLY_ROUNDS,
    SAMPLE_LATE_EVERY,
    VALUE_SCALE,
    VALUE_SCALE_RANK,
    WASTED_SHOT,
)
from tank.v8.export_js import write_module
from tank.v8.features import ability_on_from_obs, encode_obs, feature_dim, feature_names
from tank.v8.model import (
    DecisionNet,
    ParallelNet,
    SplitNet,
    export_state,
    head_logp,
    hidden_spec,
    hidden_text,
    masked_logits,
    parallel_param_counts,
    param_count,
    parse_hidden,
    split_param_counts,
    trunk_widths,
    weights_sha256,
)
from tank.v8.parity import check_features, check_forward
from tank.v8.reward import BREADCRUMBS, PLACE_KEYS, REWARD_MODES, repair_force_ready, stops_clock
from tank.v8.arena import MAP_NAMES
from tank.v8.sim import ENGINES, PART_TERMS, REWARD_TERMS, SHELL_RULES, Match

VERSION_DIR = Path(__file__).resolve().parent
FROZEN = Path(__file__).resolve().parent / "frozen"


def _teacher_files(edge: int, hunter: int, v5: int, v6: int) -> dict:
    return {
        edge: ("edge", "pierce", "edge.js"),
        hunter: ("hunter", "boost", "hunter.js"),
        v5: ("v5", "shield", "v5.js"),
        v6: ("v6", "shield", "v6.js"),
    }


@dataclass(frozen=True)
class League:
    """Who sits, and which skill a seat is locked to.

    ``skills[bot]`` is the locked loadout, or None when that net samples
    the loadout head (v8.5 seats 4–7). Teacher ids are the keys of
    ``teachers``.
    """

    name: str
    n_nets: int
    n_locked: int
    n_bots: int
    skills: tuple
    teachers: dict
    edge: int
    hunter: int
    v5: int
    v6: int
    v7: int = -1

    def is_net(self, bot: int) -> bool:
        return 0 <= bot < self.n_nets

    def skill_for(self, bot: int) -> str | None:
        if self.is_net(bot):
            return self.skills[bot]
        row = self.teachers.get(bot)
        return None if row is None else row[1]

    def bot_who(self, bot: int) -> str:
        row = self.teachers.get(bot)
        if row is not None:
            return row[0]
        if self.is_net(bot):
            skill = self.skills[bot]
            if skill is None:
                return f"net {bot} free"
            return f"net {bot} {skill}"
        return f"bot {bot}"

    def loadout_lock(self, bot: int) -> str:
        if self.is_net(bot):
            skill = self.skills[bot]
            return "free" if skill is None else skill
        return "teacher"


def _league(name, n_nets, n_locked, n_bots, skills, edge, hunter, v5, v6) -> League:
    return League(
        name=name,
        n_nets=n_nets,
        n_locked=n_locked,
        n_bots=n_bots,
        skills=tuple(skills),
        teachers=_teacher_files(edge, hunter, v5, v6),
        edge=edge,
        hunter=hunter,
        v5=v5,
        v6=v6,
    )


# v8.6 is the default league flag. v8.5 is ``--league v85``.
V86 = _league("v86", N_NETS, N_LOCKED, N_BOTS, SEAT_SKILLS, BOT_EDGE, BOT_HUNTER, BOT_V5, BOT_V6)
V85 = _league("v85", V85_N_NETS, V85_N_LOCKED, V85_N_BOTS, V85_SKILLS, V85_EDGE, V85_HUNTER, V85_V5, V85_V6)


def _v88_league(n_nets: int, n_bots: int, skills, name: str = "v88") -> League:
    """v8.8 roster. Teachers keep the frozen files; the names say what they do.

    edge.js patrols the outer ring and shoots (the edge clearer). hunter.js
    chases the scoreboard leader (kill-focus). v5 and v6 farm stars. Early
    rounds seat only the four learning nets. The late block seats eight
    nets plus these four, twelve seats.
    """
    teachers = {
        V88_EDGE: ("edge-cleaner", "pierce", "edge.js"),
        V88_HUNTER: ("kill-focus", "boost", "hunter.js"),
        V88_V5: ("v5", "shield", "v5.js"),
        V88_V6: ("v6", "shield", "v6.js"),
    }
    return League(
        name=name,
        n_nets=n_nets,
        n_locked=n_nets,
        n_bots=n_bots,
        skills=tuple(skills),
        teachers=teachers,
        edge=V88_EDGE,
        hunter=V88_HUNTER,
        v5=V88_V5,
        v6=V88_V6,
    )


# Early: one of each skill. Late: a true copy of each, so two nets per skill.
V88_EARLY = _v88_league(V88_N_EARLY, V88_N_EARLY, V88_SKILLS)
V88_LATE = _v88_league(V88_N_LATE, V88_N_LATE + 4, V88_SKILLS + V88_SKILLS)
# Same teachers and the same 4-then-8 copy. The name is v89 so logs and the
# held-league seating can tell the curricula apart.
V89_EARLY = _v88_league(V89_N_EARLY, V89_N_EARLY, V89_SKILLS, name="v89")
V89_LATE = _v88_league(V89_N_LATE, V89_N_LATE + 4, V89_SKILLS + V89_SKILLS, name="v89")


def _v810_league(n_bots: int, name: str = "v810") -> League:
    """Four learning nets, plus v5 and v6. No edge-cleaner, no kill-focus.

    Early and nets-only pass ``n_bots`` of 4, so seating is the four nets.
    Late passes 6. The teacher dict is the same either way, so the frozen
    pool can load v5 and v6 before the late block seats them. ``edge`` and
    ``hunter`` are not keys of ``teachers``.
    """
    teachers = {
        V810_V5: ("v5", "shield", "v5.js"),
        V810_V6: ("v6", "shield", "v6.js"),
    }
    return League(
        name=name,
        n_nets=V810_N_NETS,
        n_locked=V810_N_NETS,
        n_bots=n_bots,
        skills=tuple(V89_SKILLS),
        teachers=teachers,
        edge=-1,
        hunter=-1,
        v5=V810_V5,
        v6=V810_V6,
    )


V810_EARLY = _v810_league(V810_N_NETS)
V810_LATE = _v810_league(len(V810_POOL))
# v8.11 uses the same 4-net roster and the same late pool. The sheet and the
# net are the v8.11 ones. The name is v811 so a log can tell the cuts apart.
V811_EARLY = _v810_league(V810_N_NETS, name="v811")
V811_LATE = _v810_league(len(V810_POOL), name="v811")
# v8.12 keeps the four nets and the v5+v6 late pool. The name is v812.
V812_EARLY = _v810_league(V810_N_NETS, name="v812")
V812_LATE = _v810_league(len(V810_POOL), name="v812")


def _v812a_league() -> League:
    """v8.12a: the four nets plus v5, v6, and MAIN v7 (``frozen/v7.js``), all run long.

    One roster for the whole run, because the teachers sit from round 1
    (TK-R2). The frozen pool loads all three at the start.
    """
    teachers = {
        V810_V5: ("v5", "shield", "v5.js"),
        V810_V6: ("v6", "shield", "v6.js"),
        V812A_V7: ("v7", "shield", "v7.js"),
    }
    return League(
        name="v812a",
        n_nets=V810_N_NETS,
        n_locked=V810_N_NETS,
        n_bots=len(V812A_POOL),
        skills=tuple(V89_SKILLS),
        teachers=teachers,
        edge=-1,
        hunter=-1,
        v5=V810_V5,
        v6=V810_V6,
        v7=V812A_V7,
    )


V812A = _v812a_league()
EDGE = V86.edge
HUNTER = V86.hunter
V5 = V86.v5
V6 = V86.v6
TEACHERS = V86.teachers


def league_of(name: str) -> League:
    if name == "v86":
        return V86
    if name == "v85":
        return V85
    raise SystemExit(f"--league must be v86 or v85, got {name}")


def is_stage_curriculum(name: str | None) -> bool:
    """``v87`` and ``stages`` are the v8.7 10000-round A/B/C plan."""
    return name in ("stages", "v87")


# Lower is better. One place is the unit. 20 official points, or about 7 kills
# of score-plus-kill-term, match one place. See docs/tank/v8/TRAINING.md.
SCORE_WEIGHT = 0.05
KILL_WEIGHT = 0.15
TOP_K = 3
FORMULA = "mean_place - 0.05*mean_score - 0.15*mean_kills"
# Early-stop flags from PR #33 / #39. A run always spends the full --rounds budget.
REMOVED_FLAGS = ("--patience", "--min-rounds", "--frozen-place-ceiling")


def _removed_dest(flag: str) -> str:
    return "removed_" + flag.lstrip("-").replace("-", "_")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="tank v8 self-play")
    p.add_argument("--seed", type=int, default=DEFAULT_SEED)
    p.add_argument("--reward", choices=REWARD_MODES, default="rank")
    p.add_argument(
        "--idle-penalty",
        type=float,
        default=IDLE_PENALTY,
        help="rank and default rewards: charge per idle 50-tick window; 0 disables",
    )
    p.add_argument(
        "--star-denied",
        type=float,
        default=STAR_DENIED,
        help="rank and default rewards: charge per star a rival picks up (rank divides by the wave size); 0 disables",
    )
    p.add_argument(
        "--forfeit-rate",
        type=float,
        default=FORFEIT_RATE,
        help="rank reward: starting points per 50-tick window a death forfeits while the seat is out",
    )
    p.add_argument(
        "--forfeit-ema",
        type=float,
        default=FORFEIT_EMA,
        help="rank reward: per-round EMA step toward the league's measured rate after the bridge; 0 keeps it fixed",
    )
    p.add_argument(
        "--bridge",
        type=int,
        default=None,
        help="v86 curriculum: full rounds that anneal the warm settings into the full ones; default 200 for rank with a warm-up, else 0",
    )
    p.add_argument(
        "--curriculum",
        choices=("v812a", "v812", "v811", "v810", "v89", "v88", "v87", "stages", "v86"),
        default=None,
        help=(
            "v812a: the v812 blocks and dials with Amendment A (default for --full rank "
            "on the v86 league): grass and ability-idle floors at -0.5/tick, the "
            "potential path term with the new-best idle rule, MAIN v7 as a teacher, "
            "teachers seated in odd warm/nets rounds and every late round, 40 held "
            "matches per net, pick on the upper bound, a fresh-seed re-score of the tip. "
            "v812: the locked v8.12 sheet, kept byte-for-byte as the ablation: "
            "40000 rounds, 4000 path-warm, 28000 nets-only, 8000 late, "
            "parallel trunks and the v8.12 reward sheet. "
            "v811: 80000 rounds, the v8.10 blocks, parallel trunks and the v8.11 "
            "reward sheet. "
            "v810: the same 80000 rounds on the v8.9 sheet and the sequential trunks. "
            "v89: 50000 rounds, no warm, one star for 40000 rounds then a late block. "
            "v88: 50000 rounds, warm 5→4→3→2 then 38000 one-star rounds then a late block. "
            "v87 or stages: the v8.7 10000-round A/B/C plan. "
            "v86: the 50-round warm-up and the bridge"
        ),
    )
    p.add_argument(
        "--stage-rounds",
        default=None,
        help=f"A,B,C round counts for --curriculum stages; default {','.join(str(n) for n in STAGE_ROUNDS)}",
    )
    p.add_argument(
        "--stage-rewarm",
        type=int,
        default=STAGE_REWARM_ROUNDS,
        help="rounds of linear LR and entropy re-warm at the start of each stage",
    )
    p.add_argument(
        "--shell-rules",
        choices=SHELL_RULES,
        default=None,
        help="platform: steel ricochet and own-shell self-hits (default for rank); v8.2: the v8.2 shells (default otherwise)",
    )
    p.add_argument(
        "--engine",
        choices=ENGINES,
        default=None,
        help=(
            "platform: the AGX executor, call cadence, vision, shell hits, skills and bombs as traced "
            "(default with platform shells); v8.2: the v8.3 simulator"
        ),
    )
    p.add_argument(
        "--fire-guard",
        choices=("on", "off"),
        default=None,
        help="mask fire that is a steel dud or can bounce back onto the shooter; default on with platform shells",
    )
    p.add_argument(
        "--wasted-shot",
        type=float,
        default=None,
        help="charge per shell that ends without touching a rival tank or shell; default 0.05 for rank, else 0",
    )
    p.add_argument("--rounds", type=int, default=None)
    p.add_argument("--ticks", type=int, default=None)
    p.add_argument(
        "--hidden",
        type=parse_hidden,
        default=hidden_spec(HIDDEN),
        help=f"trunk widths fc1,fc2 (default {hidden_text(HIDDEN)}); one width is a square trunk, 256 is v8.3",
    )
    p.add_argument("--lr", type=float, default=1e-3, help="Adam peak learning rate")
    p.add_argument("--lr-end", type=float, default=1e-4, help="cosine floor at the last round of the 10k")
    p.add_argument(
        "--warmup",
        type=int,
        default=20,
        help="linear warmup rounds inside the full budget, used only when --star-warmup is 0",
    )
    p.add_argument(
        "--star-warmup",
        type=int,
        default=None,
        help=f"star-curriculum rounds before the full budget; default {STAR_WARMUP_ROUNDS} on --full, 0 on smoke",
    )
    p.add_argument(
        "--star-warmup-coef",
        type=float,
        default=STAR_WARMUP_COEF,
        help="dense star coefficient during the curriculum (full run stays +2)",
    )
    p.add_argument(
        "--star-warmup-wave",
        type=int,
        default=STAR_WARMUP_PER_WAVE,
        help="stars spawned per wave during the curriculum (full run stays 1)",
    )
    p.add_argument(
        "--star-warmup-center",
        type=float,
        default=STAR_WARMUP_CENTER,
        help="curriculum breadcrumb per cell closed toward the --breadcrumb target; 0 disables",
    )
    p.add_argument(
        "--breadcrumb",
        choices=BREADCRUMBS,
        default=None,
        help=(
            "star: shortest open path to the nearest live star, else star site, paid each tick (default for rank); "
            "center: the v8.4 Manhattan cells to (10, 10), paid each window"
        ),
    )
    p.add_argument(
        "--breadcrumb-full",
        type=float,
        default=None,
        help=f"breadcrumb per cell kept after the bridge; default {BREADCRUMB_FULL:g} for rank, else 0 (v8.4 is 0)",
    )
    p.add_argument(
        "--place-key",
        choices=PLACE_KEYS,
        default=None,
        help=(
            "points: the place reward ranks on official points, ties shared (default for rank); "
            "standings: the mode's standings (v8.4). Logs and the held league use the standings"
        ),
    )
    p.add_argument("--gamma", type=float, default=0.999)
    p.add_argument("--lam", type=float, default=0.95)
    p.add_argument("--clip", type=float, default=0.2)
    p.add_argument("--epochs", type=int, default=4)
    p.add_argument(
        "--minibatches",
        type=int,
        default=2,
        help="shuffled minibatches per epoch; 1 is one full-batch step per epoch (the previous behaviour)",
    )
    p.add_argument(
        "--target-kl",
        type=float,
        default=0.02,
        help="stop a net's remaining PPO steps this round once approx-KL passes 1.5x this; 0 disables",
    )
    p.add_argument(
        "--value-scale",
        type=float,
        default=None,
        help=(
            "critic targets are return / this; the reward itself is unchanged. "
            "Default 10 for --reward rank, 50 otherwise. 1 restores raw-return targets"
        ),
    )
    p.add_argument("--entropy", type=float, default=0.01, help="entropy bonus on round 1")
    p.add_argument("--entropy-end", type=float, default=0.001, help="entropy bonus on the last round of the cap")
    p.add_argument("--window", type=int, default=50)
    p.add_argument("--taken-c", type=float, default=2.0)
    p.add_argument("--device", default="auto")
    p.add_argument(
        "--map",
        choices=MAP_NAMES,
        default=None,
        help="platform: the 32 recorded AGX maps (default on the platform engine); arena: the local generator; iron: one fixed map",
    )
    p.add_argument("--out", default=str(VERSION_DIR / "exports"))
    p.add_argument("--eval-rounds", type=int, default=None)
    p.add_argument("--eval-every", type=int, default=20, help="held-league period in full rounds; 0 disables it")
    p.add_argument(
        "--league",
        choices=("v86", "v85"),
        default="v86",
        help=(
            "v86: 12 locked nets, three per loadout, teachers out of training (default). "
            "v85: the v8.5 roster, 8 nets plus edge, hunter, v5, and v6"
        ),
    )
    p.add_argument(
        "--farmers",
        type=int,
        default=0,
        help="v86 only: 0 seats no teacher (default); 1 seats v5 in place of one rotating shield net. v6, edge, and hunter stay out",
    )
    p.add_argument(
        "--scripted-tables",
        type=int,
        default=None,
        help="v5/v6 tables inside each held league, not in training; default 3, smoke 1",
    )
    p.add_argument(
        "--sample-every",
        type=int,
        default=None,
        help=(
            "readable round dump. Omit for the staged default (Jacky 2026-10-21): "
            "at most one sample per 100 rounds through round 1000, then one per 1000. "
            "0 disables. A positive N dumps every N rounds and is not the default"
        ),
    )
    for flag in REMOVED_FLAGS:
        p.add_argument(flag, dest=_removed_dest(flag), default=None, help=argparse.SUPPRESS)
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--full", action="store_true")
    p.add_argument("--skip-eval", action="store_true")
    p.add_argument("--skip-frozen", action="store_true", help="debug only: replace v5/v6 with idle waits")
    p.add_argument("--log", default=None, help="append the console log to this file; default is a UTC-stamped txt")
    p.add_argument(
        "--pick-z",
        type=float,
        default=None,
        help=(
            "held pick on checkpoint_score + z*SE(place); default "
            f"{V812A_PICK_Z:g} on v812a, 0 (the point reading) otherwise"
        ),
    )
    p.add_argument(
        "--bc-init",
        default=None,
        help="TK-R1: load this bc.py state dict into every net before RL and use it as the KL reference",
    )
    p.add_argument(
        "--bc-kl0",
        type=float,
        default=None,
        help=f"TK-R1: beta of KL(pi || pi_BC) per trunk at round 1; default {V812A_BC_KL0:g} with --bc-init",
    )
    p.add_argument(
        "--bc-kl-rounds",
        type=int,
        default=V812A_BC_KL_ROUNDS,
        help="TK-R1: beta anneals linearly to 0 by this round",
    )
    return p.parse_args(argv)


class _Tee:
    """Write each chunk to the original stream and to the log file."""

    def __init__(self, stream, handle):
        self._stream = stream
        self._handle = handle

    def write(self, data):
        self._stream.write(data)
        self._handle.write(data)
        if isinstance(data, str) and "\n" in data:
            self._handle.flush()
        return len(data)

    def flush(self):
        self._stream.flush()
        self._handle.flush()

    def isatty(self):
        return self._stream.isatty()

    def fileno(self):
        return self._stream.fileno()

    @property
    def encoding(self):
        return getattr(self._stream, "encoding", "utf-8")


_log_handle = None
_log_restore = None
_log_atexit = False


def resolve_train_log(args) -> Path:
    """Default path is ``{out}/logs/train_YYYYMMDD_HHMMSSZ.txt`` (UTC)."""
    if args.log:
        return Path(args.log)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%SZ")
    return Path(args.out) / "logs" / f"train_{stamp}.txt"


def start_train_log(path: Path) -> None:
    """Tee stdout and stderr into ``path`` until process exit."""
    global _log_handle, _log_restore, _log_atexit
    stop_train_log()
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = path.open("a", encoding="utf-8", buffering=1)
    _log_handle = handle
    _log_restore = (sys.stdout, sys.stderr)
    sys.stdout = _Tee(sys.stdout, handle)
    sys.stderr = _Tee(sys.stderr, handle)
    if not _log_atexit:
        atexit.register(stop_train_log)
        _log_atexit = True


def stop_train_log() -> None:
    global _log_handle, _log_restore
    if _log_handle is None:
        return
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except Exception:
            pass
    if _log_restore is not None:
        sys.stdout, sys.stderr = _log_restore
    try:
        _log_handle.close()
    except Exception:
        pass
    _log_handle = None
    _log_restore = None


def log(msg: str) -> None:
    print(msg, flush=True)


LOG_EVERY_ROUNDS = 100


def log_this_round(round_no: int, cap: int) -> bool:
    """Train stdout every 100 rounds. Smoke and other short caps still log each round."""
    if int(cap) < LOG_EVERY_ROUNDS:
        return True
    number = int(round_no)
    return number % LOG_EVERY_ROUNDS == 0 or number == int(cap)


def sample_due(round_no: int, sample_every: int | None) -> bool:
    """Whether this training round writes a readable sample.

    Jacky 2026-10-21: the built-in default is staged, not a flat dump every
    20 rounds. Rounds 1 through ``SAMPLE_EARLY_ROUNDS`` (1000) are due at
    most once per ``SAMPLE_EARLY_EVERY`` (100) rounds. Later rounds are due
    once per ``SAMPLE_LATE_EVERY`` (1000) rounds. ``sample_every`` of 0, or
    any other non-positive value, writes nothing. A positive ``sample_every``
    is a flat override.
    """
    number = int(round_no)
    if number <= 0:
        return False
    if sample_every is None:
        if number <= SAMPLE_EARLY_ROUNDS:
            return number % SAMPLE_EARLY_EVERY == 0
        return number % SAMPLE_LATE_EVERY == 0
    every = int(sample_every)
    if every <= 0:
        return False
    return number % every == 0


def sample_cadence_text(sample_every: int | None) -> str:
    """Log and summary label for the sample schedule."""
    if sample_every is None:
        return (
            f"staged({SAMPLE_EARLY_EVERY} through {SAMPLE_EARLY_ROUNDS}, "
            f"then {SAMPLE_LATE_EVERY})"
        )
    every = int(sample_every)
    if every <= 0:
        return "off"
    return str(every)


def round_log(msg: str) -> None:
    if round_log.enabled:
        log(msg)


round_log.enabled = True


def _parse_stage_rounds(text: str) -> tuple[int, int, int]:
    try:
        parts = tuple(int(part.strip()) for part in str(text).split(","))
    except ValueError:
        parts = ()
    if len(parts) != 3 or any(n < 1 for n in parts):
        raise SystemExit(f"--stage-rounds must be three comma-separated integers >= 1, got {text}")
    return parts


def staged_value(
    local: int,
    length: int,
    high: float,
    low: float,
    rewarm_rounds: int,
    rewarm_frac: float,
    entry: float,
) -> float:
    """One stage of a schedule that re-warms, then cosine-decays to ``low``.

    ``high`` is the original peak (``--lr``, or the entropy at the start).
    ``low`` is the floor (``--lr-end``, or ``--entropy-end``). The re-warm
    target is ``low + rewarm_frac * (high - low)``: fraction 1 is the peak,
    and the later stages use a half and a quarter. Rounds ``1 .. rewarm``
    move linearly from ``entry`` (the previous stage's last value; 0 for
    the first stage's learning rate) up to that target. The rest of the
    stage cosine-decays from the target to ``low``. ``local`` is 1-based.
    A stage shorter than the re-warm is only the ramp. Past ``length`` the
    value stays at ``low``.
    """
    length = max(int(length), 1)
    local = max(int(local), 1)
    warm = max(int(rewarm_rounds), 0)
    target = float(low) + float(rewarm_frac) * (float(high) - float(low))
    if warm > 0 and local <= warm:
        return float(entry) + (target - float(entry)) * (local / warm)
    if length <= 1:
        progress = 1.0
    elif warm <= 0:
        progress = (local - 1) / (length - 1)
    else:
        progress = (local - warm) / (length - warm)
    progress = min(1.0, max(0.0, progress))
    return float(low) + 0.5 * (target - float(low)) * (1.0 + math.cos(math.pi * progress))


def curriculum_stages(args) -> list[dict]:
    """The three v8.7 stages for this args object.

    Star coefficients are the warm coefficient, the midpoint on the way to
    +2, then +2. Breadcrumbs are the warm value, the midpoint, then
    ``--breadcrumb-full``. Waves are 5, 3, 1. Stage B's sites are the
    center column. Stage A has bombs off; B and C have them on.
    """
    lengths = tuple(int(n) for n in args.stage_rounds)
    center_a = float(args.star_warmup_center)
    center_c = float(args.breadcrumb_full)
    centers = (center_a, 0.5 * (center_a + center_c), center_c)
    high = float(args.star_warmup_coef)
    coefs = (high, 0.5 * (high + STAR_COEF), float(STAR_COEF))
    bombs = (0.0, 1.0, 1.0)
    names = ("A", "B", "C")
    start = 1
    stages = []
    for i, name in enumerate(names):
        n = lengths[i]
        sites = STAGE_B_SITES if name == "B" else STAR_CELLS
        stages.append(
            {
                "name": name,
                "rounds": n,
                "start": start,
                "end": start + n - 1,
                "stars_per_wave": int(STAGE_WAVES[i]),
                "star_coef": float(coefs[i]),
                "center_coef": float(centers[i]),
                "star_sites": tuple(sites),
                "net_bomb_ok": bombs[i],
                "rewarm_frac": float(STAGE_REWARM_FRAC[i]),
            }
        )
        start += n
    return stages


def _stage_rate_entries(stages: list[dict], lr: float, lr_end: float, entropy: float, entropy_end: float, rewarm: int):
    """Learning rate and entropy at the round before each stage.

    Stage A's learning rate enters at 0, so the first re-warm is the cold
    start. Its entropy enters at the peak and stays there through the
    re-warm. Each later entry is the previous stage's last value.
    """
    lr_entry = 0.0
    ent_entry = float(entropy)
    entries = []
    for stage in stages:
        entries.append((lr_entry, ent_entry))
        lr_entry = staged_value(stage["rounds"], stage["rounds"], lr, lr_end, rewarm, stage["rewarm_frac"], lr_entry)
        ent_entry = staged_value(
            stage["rounds"], stage["rounds"], entropy, entropy_end, rewarm, stage["rewarm_frac"], ent_entry
        )
    return entries


def _locate_stage(stages: list[dict], round_no: int) -> tuple[dict, int, int]:
    """Stage, 1-based local round, and index. Past the plan, stay on stage C."""
    if not stages:
        raise RuntimeError("stage plan is empty")
    number = max(int(round_no), 1)
    for idx, stage in enumerate(stages):
        if number <= stage["end"]:
            return stage, number - stage["start"] + 1, idx
    last = stages[-1]
    return last, number - last["start"] + 1, len(stages) - 1


def stage_round_settings(round_no: int, args) -> dict:
    """Star, breadcrumb, bombs, learning rate, and entropy for one staged round."""
    stages = curriculum_stages(args)
    rewarm = int(args.stage_rewarm)
    entries = _stage_rate_entries(stages, args.lr, args.lr_end, args.entropy, args.entropy_end, rewarm)
    stage, local, idx = _locate_stage(stages, round_no)
    lr_entry, ent_entry = entries[idx]
    return {
        "stage": stage["name"],
        "local": local,
        "stage_rounds": stage["rounds"],
        "stage_end": bool(int(round_no) == stage["end"]),
        "star_coef": stage["star_coef"],
        "stars_per_wave": stage["stars_per_wave"],
        "star_sites": stage["star_sites"],
        "center_coef": stage["center_coef"],
        "net_bomb_ok": stage["net_bomb_ok"],
        "mix": 1.0,
        "bridge_p": 1.0 if stage["name"] == "C" else 0.0,
        "lr": staged_value(local, stage["rounds"], args.lr, args.lr_end, rewarm, stage["rewarm_frac"], lr_entry),
        "entropy": staged_value(
            local, stage["rounds"], args.entropy, args.entropy_end, rewarm, stage["rewarm_frac"], ent_entry
        ),
        "rewarm_frac": stage["rewarm_frac"],
    }


def v88_blocks() -> list[dict]:
    """The v8.8 blocks on the 50000-round plan.

    Warm is four blocks of 500, waves 5 then 4 then 3 then 2. Real is
    38000 one-star rounds in blocks of 5000, the last of those 3000 so it
    ends at round 40000. Late is two blocks of 5000. The first late block
    is where the four nets are true-copied to eight.
    """
    blocks = []
    for i, wave in enumerate(V88_WARM_WAVES):
        start = 1 + i * V88_WARM_STEP
        blocks.append(
            {
                "block": "warm",
                "wave": int(wave),
                "start": start,
                "end": start + V88_WARM_STEP - 1,
                "copy": False,
            }
        )
    real_end = V88_LATE_START - 1
    start = V88_REAL_START
    while start <= real_end:
        end = min(start + V88_REWARM_EVERY - 1, real_end)
        blocks.append({"block": "real", "wave": 1, "start": start, "end": end, "copy": False})
        start = end + 1
    start = V88_LATE_START
    first = True
    while start <= V88_ROUNDS:
        end = min(start + V88_REWARM_EVERY - 1, V88_ROUNDS)
        blocks.append({"block": "late", "wave": 1, "start": start, "end": end, "copy": first})
        first = False
        start = end + 1
    return blocks


def v88_round_settings(round_no: int, args) -> dict:
    """Star wave, bombs, learning rate, and entropy for one v8.8 round.

    Each block re-warms to the original peak (fraction 1, not the v8.7
    half and quarter) and then cosines to the floor. The first block's
    learning rate enters at 0. Its entropy enters at the peak. Later
    blocks enter at the previous block's last value. The optimizer object
    is not rebuilt.
    """
    blocks = v88_blocks()
    rewarm = int(args.stage_rewarm)
    lr_entry = 0.0
    ent_entry = float(args.entropy)
    number = max(int(round_no), 1)
    chosen = None
    chosen_lr = lr_entry
    chosen_ent = ent_entry
    for block in blocks:
        if block["start"] <= number <= block["end"]:
            chosen = block
            chosen_lr = lr_entry
            chosen_ent = ent_entry
            break
        length = block["end"] - block["start"] + 1
        lr_entry = staged_value(length, length, args.lr, args.lr_end, rewarm, 1.0, lr_entry)
        ent_entry = staged_value(length, length, args.entropy, args.entropy_end, rewarm, 1.0, ent_entry)
    if chosen is None:
        chosen = blocks[-1]
        chosen_lr = float(args.lr_end)
        chosen_ent = float(args.entropy_end)
    local = number - chosen["start"] + 1
    length = chosen["end"] - chosen["start"] + 1
    warm = chosen["block"] == "warm"
    crumb = float(args.star_warmup_center) if warm else float(args.breadcrumb_full)
    return {
        "block": chosen["block"],
        "local": local,
        "stage_rounds": length,
        "copy": bool(chosen["copy"] and number == chosen["start"]),
        "star_coef": float(args.star_warmup_coef) if warm else float(STAR_COEF),
        "stars_per_wave": int(chosen["wave"]),
        "star_sites": STAR_CELLS,
        "center_coef": crumb,
        "net_bomb_ok": 0.0 if warm else 1.0,
        "mix": 0.0 if warm else 1.0,
        "bridge_p": 0.0 if warm else 1.0,
        "lr": staged_value(local, length, args.lr, args.lr_end, rewarm, 1.0, chosen_lr),
        "entropy": staged_value(local, length, args.entropy, args.entropy_end, rewarm, 1.0, chosen_ent),
        "rewarm_frac": 1.0,
    }


def v88_eval_due(round_no: int) -> bool:
    """Held checks: none in warm, every 500 real rounds, every 200 late rounds."""
    number = int(round_no)
    if number <= V88_WARM_ROUNDS:
        return False
    if number < V88_LATE_START:
        return (number - V88_WARM_ROUNDS) % V88_EVAL_REAL == 0
    return (number - V88_WARM_ROUNDS - V88_REAL_ROUNDS) % V88_EVAL_LATE == 0


def v89_blocks() -> list[dict]:
    """v8.9 blocks. No warm. Eight early blocks of 5000, then two late blocks.

    The first late block is the 4→8 true copy. 40000 divides by 5000, so
    the copy lands on round 40001 without a short block in front of it.
    """
    blocks = []
    start = 1
    early_end = V89_LATE_START - 1
    while start <= early_end:
        end = min(start + V89_REWARM_EVERY - 1, early_end)
        blocks.append({"block": "early", "wave": 1, "start": start, "end": end, "copy": False})
        start = end + 1
    start = V89_LATE_START
    first = True
    while start <= V89_ROUNDS:
        end = min(start + V89_REWARM_EVERY - 1, V89_ROUNDS)
        blocks.append({"block": "late", "wave": 1, "start": start, "end": end, "copy": first})
        first = False
        start = end + 1
    return blocks


def v89_round_settings(round_no: int, args) -> dict:
    """One-star settings. Each block re-warms to the original peak, moments kept.

    There is no warm wave, no curriculum star coefficient, and no breadcrumb.
    Bombs are legal from round 1. The core penalty is what pays for the walk in.
    """
    blocks = v89_blocks()
    rewarm = int(args.stage_rewarm)
    lr_entry = 0.0
    ent_entry = float(args.entropy)
    number = max(int(round_no), 1)
    chosen = None
    chosen_lr = lr_entry
    chosen_ent = ent_entry
    for block in blocks:
        if block["start"] <= number <= block["end"]:
            chosen = block
            chosen_lr = lr_entry
            chosen_ent = ent_entry
            break
        length = block["end"] - block["start"] + 1
        lr_entry = staged_value(length, length, args.lr, args.lr_end, rewarm, 1.0, lr_entry)
        ent_entry = staged_value(length, length, args.entropy, args.entropy_end, rewarm, 1.0, ent_entry)
    if chosen is None:
        chosen = blocks[-1]
        chosen_lr = float(args.lr_end)
        chosen_ent = float(args.entropy_end)
    local = number - chosen["start"] + 1
    length = chosen["end"] - chosen["start"] + 1
    return {
        "block": chosen["block"],
        "local": local,
        "stage_rounds": length,
        "copy": bool(chosen["copy"] and number == chosen["start"]),
        "star_coef": float(STAR_COEF),
        "stars_per_wave": 1,
        "star_sites": STAR_CELLS,
        "center_coef": 0.0,
        "net_bomb_ok": 1.0,
        "mix": 1.0,
        "bridge_p": 1.0,
        "lr": staged_value(local, length, args.lr, args.lr_end, rewarm, 1.0, chosen_lr),
        "entropy": staged_value(local, length, args.entropy, args.entropy_end, rewarm, 1.0, chosen_ent),
        "rewarm_frac": 1.0,
    }


def v89_eval_due(round_no: int) -> bool:
    """Every 500 rounds in the first 40000, every 200 after that."""
    number = int(round_no)
    if number <= 0:
        return False
    if number <= V89_EARLY_ROUNDS:
        return number % V89_EVAL_EARLY == 0
    return (number - V89_EARLY_ROUNDS) % V89_EVAL_LATE == 0


def v810_blocks() -> list[dict]:
    """v8.10 blocks. Warm 10000, nets-only 60000, late 10000.

    Each phase divides by 5000, so every block is 5000 rounds. Nothing is
    true-copied: the four nets stay four. Warm and the train+real phase
    (nets-only, then late) are separate learning-rate schedules. The first
    block of each schedule is marked ``reset`` so its entry is a cold start.
    """
    blocks = []

    def _fill(block: str, start: int, end: int, schedule: str, reset_first: bool) -> None:
        first = True
        while start <= end:
            stop = min(start + V810_REWARM_EVERY - 1, end)
            blocks.append(
                {
                    "block": block,
                    "wave": 1,
                    "start": start,
                    "end": stop,
                    "copy": False,
                    "schedule": schedule,
                    "reset": first and reset_first,
                }
            )
            first = False
            start = stop + 1

    _fill("warm", 1, V810_WARM_ROUNDS, "warm", True)
    _fill("nets", V810_NETS_START, V810_LATE_START - 1, "train", True)
    # Late stays on the train schedule. It does not cold-start again.
    _fill("late", V810_LATE_START, V810_ROUNDS, "train", False)
    return blocks


def v810_path_dial(round_no: int) -> tuple[float, float, float]:
    """Path α, β, and the wave cap for one v8.10 round.

    Warm round 1 is the elevated pair. The last warm round, and every
    round after it, is the v8.9 dial. The cap is ±1 on every round. Warm
    does not raise it to ±1.5.
    """
    number = max(int(round_no), 1)
    cap = float(V89_PATH_WAVE_CAP)
    if number >= V810_WARM_ROUNDS:
        return float(V89_PATH_CLOSER), float(V89_PATH_FARTHER), cap
    span = max(V810_WARM_ROUNDS - 1, 1)
    t = (number - 1) / span
    closer = float(V810_PATH_CLOSER_WARM) + t * (float(V89_PATH_CLOSER) - float(V810_PATH_CLOSER_WARM))
    farther = float(V810_PATH_FARTHER_WARM) + t * (float(V89_PATH_FARTHER) - float(V810_PATH_FARTHER_WARM))
    return closer, farther, cap


def v810_round_settings(round_no: int, args) -> dict:
    """One-star settings. Warm and train+real do not share a learning rate.

    Warm peaks at ``V810_WARM_LR`` (5e-3) and floors at ``V810_WARM_LR_END``.
    Nets-only and late peak at ``--lr`` and floor at ``--lr-end``. The first
    block of each schedule enters the way v8.9's first block does: learning
    rate 0, entropy at its peak. A later block of the same schedule enters
    at the previous block's last value and re-warms to that schedule's own
    peak. Stars stay one per wave. Bombs stay legal. There is no copy.
    """
    blocks = v810_blocks()
    rewarm = int(args.stage_rewarm)
    lr_entry = 0.0
    ent_entry = float(args.entropy)
    number = max(int(round_no), 1)
    chosen = None
    chosen_lr = lr_entry
    chosen_ent = ent_entry
    for block in blocks:
        if block["reset"]:
            lr_entry = 0.0
            ent_entry = float(args.entropy)
        if block["start"] <= number <= block["end"]:
            chosen = block
            chosen_lr = lr_entry
            chosen_ent = ent_entry
            break
        length = block["end"] - block["start"] + 1
        peak = V810_WARM_LR if block["schedule"] == "warm" else args.lr
        floor = V810_WARM_LR_END if block["schedule"] == "warm" else args.lr_end
        lr_entry = staged_value(length, length, peak, floor, rewarm, 1.0, lr_entry)
        ent_entry = staged_value(length, length, args.entropy, args.entropy_end, rewarm, 1.0, ent_entry)
    if chosen is None:
        chosen = blocks[-1]
        chosen_lr = float(args.lr_end)
        chosen_ent = float(args.entropy_end)
    local = number - chosen["start"] + 1
    length = chosen["end"] - chosen["start"] + 1
    peak = V810_WARM_LR if chosen["schedule"] == "warm" else args.lr
    floor = V810_WARM_LR_END if chosen["schedule"] == "warm" else args.lr_end
    closer, farther, cap = v810_path_dial(number)
    return {
        "block": chosen["block"],
        "schedule": chosen["schedule"],
        "local": local,
        "stage_rounds": length,
        "copy": False,
        "star_coef": float(STAR_COEF),
        "stars_per_wave": 1,
        "star_sites": STAR_CELLS,
        "center_coef": 0.0,
        "net_bomb_ok": 1.0,
        "mix": 1.0,
        "bridge_p": 1.0,
        "lr": staged_value(local, length, peak, floor, rewarm, 1.0, chosen_lr),
        "entropy": staged_value(local, length, args.entropy, args.entropy_end, rewarm, 1.0, chosen_ent),
        "rewarm_frac": 1.0,
        "path_closer": closer,
        "path_farther": farther,
        "path_wave_cap": cap,
    }


def v811_round_settings(round_no: int, args) -> dict:
    """v8.10 blocks and learning-rate schedule, with the v8.11 path sheet.

    α/β stay 0.04/0.06 for the whole run. There is no warm anneal, no
    mid-zero scale, and no wave cap. ``sheet`` tells the match which reward
    to book. The late tip gate is unchanged.
    """
    row = dict(v810_round_settings(round_no, args))
    row["path_closer"] = float(V811_PATH_CLOSER)
    row["path_farther"] = float(V811_PATH_FARTHER)
    row["path_wave_cap"] = None
    row["sheet"] = "v811"
    return row


def v811_eval_due(round_no: int) -> bool:
    """Same rounds as ``v810_eval_due``. Warm writes nothing. Late is the only tip."""
    return v810_eval_due(round_no)


def v812_blocks() -> list[dict]:
    """4000-round blocks. One path-warm, seven nets-only, two late.

    ``reset`` is the learning-rate entry only. The first block of a
    schedule starts its LR at 0. A later block of the same schedule
    enters at the previous block's last LR and re-warms. Nothing here
    resets weights or Adam moments.
    """
    blocks = []

    def _fill(block: str, start: int, end: int, schedule: str, reset_first: bool) -> None:
        first = True
        while start <= end:
            stop = min(start + V812_REWARM_EVERY - 1, end)
            blocks.append(
                {
                    "block": block,
                    "wave": 1,
                    "start": start,
                    "end": stop,
                    "copy": False,
                    "schedule": schedule,
                    "reset": first and reset_first,
                }
            )
            first = False
            start = stop + 1

    _fill("warm", 1, V812_WARM_ROUNDS, "warm", True)
    _fill("nets", V812_NETS_START, V812_LATE_START - 1, "train", True)
    _fill("late", V812_LATE_START, V812_ROUNDS, "train", False)
    return blocks


def v812_path_knobs(round_no: int) -> tuple[float, float]:
    """α0, β0 for one v8.12 round.

    Warm round 1 is the elevated pair. The last warm round, and every
    round after it, is the locked pair. γ and d_max do not anneal.
    """
    number = max(int(round_no), 1)
    if number >= V812_WARM_ROUNDS:
        return float(V812_PATH_ALPHA0), float(V812_PATH_BETA0)
    span = max(V812_WARM_ROUNDS - 1, 1)
    t = (number - 1) / span
    alpha0 = float(V812_PATH_ALPHA0_WARM) + t * (float(V812_PATH_ALPHA0) - float(V812_PATH_ALPHA0_WARM))
    beta0 = float(V812_PATH_BETA0_WARM) + t * (float(V812_PATH_BETA0) - float(V812_PATH_BETA0_WARM))
    return alpha0, beta0


def v812_round_settings(round_no: int, args) -> dict:
    """v8.12 blocks. Path-warm has its own LR. Nets-only cold-starts the train LR.

    Late stays on the train schedule and re-warms every 4000 from the
    previous floor. It does not cold-start and it does not reset weights
    or Adam. ``path_closer`` / ``path_farther`` on the row are α0 / β0 for
    the exp formula, not a flat per-cell step. ``path_wave_cap`` is None.
    """
    blocks = v812_blocks()
    rewarm = int(args.stage_rewarm)
    lr_entry = 0.0
    ent_entry = float(args.entropy)
    number = max(int(round_no), 1)
    chosen = None
    chosen_lr = lr_entry
    chosen_ent = ent_entry
    for block in blocks:
        if block["reset"]:
            lr_entry = 0.0
            ent_entry = float(args.entropy)
        if block["start"] <= number <= block["end"]:
            chosen = block
            chosen_lr = lr_entry
            chosen_ent = ent_entry
            break
        length = block["end"] - block["start"] + 1
        peak = V810_WARM_LR if block["schedule"] == "warm" else args.lr
        floor = V810_WARM_LR_END if block["schedule"] == "warm" else args.lr_end
        lr_entry = staged_value(length, length, peak, floor, rewarm, 1.0, lr_entry)
        ent_entry = staged_value(length, length, args.entropy, args.entropy_end, rewarm, 1.0, ent_entry)
    if chosen is None:
        chosen = blocks[-1]
        chosen_lr = float(args.lr_end)
        chosen_ent = float(args.entropy_end)
    local = number - chosen["start"] + 1
    length = chosen["end"] - chosen["start"] + 1
    peak = V810_WARM_LR if chosen["schedule"] == "warm" else args.lr
    floor = V810_WARM_LR_END if chosen["schedule"] == "warm" else args.lr_end
    alpha0, beta0 = v812_path_knobs(number)
    return {
        "block": chosen["block"],
        "schedule": chosen["schedule"],
        "local": local,
        "stage_rounds": length,
        "copy": False,
        "star_coef": float(STAR_COEF),
        "stars_per_wave": 1,
        "star_sites": STAR_CELLS,
        "center_coef": 0.0,
        "net_bomb_ok": 1.0,
        "mix": 1.0,
        "bridge_p": 1.0,
        "lr": staged_value(local, length, peak, floor, rewarm, 1.0, chosen_lr),
        "entropy": staged_value(local, length, args.entropy, args.entropy_end, rewarm, 1.0, chosen_ent),
        "rewarm_frac": 1.0,
        "path_closer": alpha0,
        "path_farther": beta0,
        "path_alpha0": alpha0,
        "path_beta0": beta0,
        "path_gamma": float(V812_PATH_GAMMA),
        "path_d_max": int(V812_PATH_D_MAX),
        "path_wave_cap": None,
        "sheet": "v812",
        "reset_weights": False,
        "reset_optimizer": False,
    }


def v812_eval_due(round_no: int) -> bool:
    """No held check in path-warm. Every 500 nets-only rounds, every 200 late rounds.

    Late is the only block that may tip. Warm writes nothing.
    """
    number = int(round_no)
    if number <= V812_WARM_ROUNDS:
        return False
    if number < V812_LATE_START:
        return (number - V812_WARM_ROUNDS) % V812_EVAL_NETS == 0
    return (number - V812_WARM_ROUNDS - V812_NETS_ROUNDS) % V812_EVAL_LATE == 0


def v812_seating(round_no: int, league: League) -> tuple[str, list[list[int]]]:
    """Path-warm and nets-only: the four nets. Late: 4 of 6, same cycle as v8.11.

    The cycle origin is the v8.12 late start, not the v8.10 one.
    """
    if int(league.n_bots) <= V810_N_NETS:
        return "quad", [list(range(league.n_nets))]
    cycle = v810_late_cycle(league)
    number = max(int(round_no), 1)
    origin = V812_LATE_START if number >= V812_LATE_START else 1
    offset = number - origin
    seats = list(cycle[offset % len(cycle)])
    shift = offset % 4
    if shift:
        seats = seats[shift:] + seats[:shift]
    return "balanced-4of6", [seats]


def v812a_cycle(league: League | None = None) -> tuple[tuple[int, ...], ...]:
    """Every 4-subset of {nets, v5, v6, v7}, lexicographic. 35 blocks, each id in 20."""
    league = league or V812A
    pool = tuple(range(league.n_nets)) + (int(league.v5), int(league.v6), int(league.v7))
    return tuple(tuple(combo) for combo in itertools.combinations(pool, 4))


def v812a_seating(round_no: int, league: League) -> tuple[str, list[list[int]]]:
    """TK-R2. Warm and nets-only: even rounds are the four nets, odd rounds walk the 4-of-7 cycle.

    Late: the 4-of-7 cycle every round, from the late start. Seat order
    rotates by the cycle offset, so over 140 steps every block sits in
    every rotation. One match, no duplicate id.
    """
    number = max(int(round_no), 1)
    if number >= V812_LATE_START:
        offset = number - V812_LATE_START
    elif number % 2 == 0:
        return "quad", [list(range(league.n_nets))]
    else:
        offset = (number - 1) // 2
    cycle = v812a_cycle(league)
    seats = list(cycle[offset % len(cycle)])
    shift = offset % 4
    if shift:
        seats = seats[shift:] + seats[:shift]
    return "teachers-4of7", [seats]


def v810_eval_due(round_no: int) -> bool:
    """No held check in warm. Every 500 nets-only rounds, every 200 late rounds."""
    number = int(round_no)
    if number <= V810_WARM_ROUNDS:
        return False
    if number < V810_LATE_START:
        return (number - V810_WARM_ROUNDS) % V810_EVAL_NETS == 0
    return (number - V810_WARM_ROUNDS - V810_NETS_ROUNDS) % V810_EVAL_LATE == 0


def v810_late_cycle(league: League | None = None) -> tuple[tuple[int, ...], ...]:
    """Every 4-subset of the 6-pool, lexicographic, nets then v5 then v6.

    Fifteen blocks. Each id sits in ten of them, so a full cycle gives
    every net the same number of seats and the same number of seats next
    to a farmer. This is not a random shuffle of the six.
    """
    league = league or V810_LATE
    pool = (0, 1, 2, 3, int(league.v5), int(league.v6))
    return tuple(tuple(combo) for combo in itertools.combinations(pool, 4))


def v810_seating(round_no: int, league: League) -> tuple[str, list[list[int]]]:
    """Warm and nets-only: the four nets, one match. Late: 4 of 6, one match.

    Late membership walks ``v810_late_cycle``. Seat order rotates inside
    the four so the same id does not always spawn in the same corner.
    A round never seats a duplicate and never opens a second match.
    """
    if int(league.n_bots) <= V810_N_NETS:
        return "quad", [list(range(league.n_nets))]
    cycle = v810_late_cycle(league)
    number = max(int(round_no), 1)
    origin = V810_LATE_START if number >= V810_LATE_START else 1
    offset = number - origin
    seats = list(cycle[offset % len(cycle)])
    shift = offset % 4
    if shift:
        seats = seats[shift:] + seats[:shift]
    return "balanced-4of6", [seats]


def v88_seating(rng: random.Random, league: League) -> tuple[str, list[list[int]]]:
    """Early and real: the four learning nets, one match. Late: shuffle all 12."""
    if league.n_bots <= V88_N_EARLY:
        return "quad", [list(range(league.n_nets))]
    seats = list(range(league.n_bots))
    rng.shuffle(seats)
    return "shuffle-12", [seats[0:4], seats[4:8], seats[8:12]]


def true_copy_nets(nets: list, opts: list, dim: int, hidden, device: str) -> None:
    """Append a true copy of each net and a separate Adam with the same moments.

    The new optimizer is not the parent's object. Its moment tensors are
    copies, so the two seats diverge after the next step. Weights match
    on the copy round.
    """
    twins_n = []
    twins_o = []
    for net, opt in zip(list(nets), list(opts)):
        if isinstance(net, ParallelNet):
            twin = ParallelNet(net.in_dim).to(device)
        elif isinstance(net, SplitNet):
            twin = SplitNet(net.in_dim).to(device)
        else:
            twin = DecisionNet(dim, hidden).to(device)
        twin.load_state_dict({k: v.detach().cpu().clone() for k, v in net.state_dict().items()})
        twin_opt = torch.optim.Adam(twin.parameters(), lr=float(opt.param_groups[0]["lr"]))
        twin_opt.load_state_dict(copy.deepcopy(opt.state_dict()))
        twins_n.append(twin)
        twins_o.append(twin_opt)
    nets.extend(twins_n)
    opts.extend(twins_o)


def format_star_sites(sites) -> str:
    if tuple(sites) == tuple(STAR_CELLS):
        return "all"
    return ",".join(f"{int(x)}:{int(y)}" for x, y in sites)


def scheduled_lr(round_no: int, rounds_cap: int, lr_start: float, lr_end: float, warmup: int) -> float:
    """Learning rate for this 1-based round.

    The Adam peak is ``lr_start``. When the cap is longer than ``warmup``,
    rounds 1..warmup ramp linearly from ``lr_start / warmup`` up to
    ``lr_start``, and the remaining rounds cosine-decay from that peak to
    ``lr_end``. A shorter cap (smoke is 2) skips warmup, so round 1 is
    ``lr_start`` and the last round is ``lr_end``.
    """
    cap = max(int(rounds_cap), 1)
    warm = int(warmup)
    if warm > 0 and cap > warm and round_no <= warm:
        return lr_start * (round_no / warm)
    if warm > 0 and cap > warm:
        progress = (round_no - warm) / (cap - warm)
    elif cap == 1:
        progress = 1.0
    else:
        progress = (round_no - 1) / (cap - 1)
    progress = min(1.0, max(0.0, progress))
    return lr_end + 0.5 * (lr_start - lr_end) * (1.0 + math.cos(math.pi * progress))


def scheduled_entropy(round_no: int, rounds_cap: int, start: float, end: float) -> float:
    """Linear anneal. Round 1 is ``start``. The last round of the cap is ``end``."""
    cap = max(int(rounds_cap), 1)
    if cap == 1:
        return end
    progress = min(1.0, max(0.0, (round_no - 1) / (cap - 1)))
    return start + (end - start) * progress


def apply_round_schedule(opts, round_no: int, args) -> tuple[float, float]:
    lr_now = scheduled_lr(round_no, args.rounds, args.lr, args.lr_end, args.warmup)
    ent_now = scheduled_entropy(round_no, args.rounds, args.entropy, args.entropy_end)
    for opt in opts:
        for group in opt.param_groups:
            group["lr"] = lr_now
    return lr_now, ent_now


def pick_device(name: str) -> str:
    if name == "auto":
        return "cuda" if torch.cuda.is_available() else "cpu"
    if name.startswith("cuda") and not torch.cuda.is_available():
        print("CUDA requested but not available; using CPU", file=sys.stderr)
        return "cpu"
    return name


def apply_defaults(args: argparse.Namespace) -> None:
    smoke = args.smoke or (not args.full and pick_device(args.device) == "cpu" and args.rounds is None)
    if args.smoke:
        smoke = True
    args.smoke = smoke and not args.full
    if args.ticks is None:
        args.ticks = 100 if args.smoke else 1200
    if args.league == "v85":
        if int(args.farmers) != 0:
            raise SystemExit("--league v85 is the v8.5 roster. It does not take --farmers.")
    elif int(args.farmers) not in (0, 1):
        raise SystemExit(f"--farmers must be 0 or 1, got {args.farmers}")
    if args.curriculum is None:
        # v8.11 is the rank run on the default league. v8.10 and v8.9 are explicit.
        # v8.5 (--league v85) and the v8.2 reward keep the bridge unless set.
        if args.full and args.reward == "rank" and args.league == "v86":
            args.curriculum = "v812a"
        else:
            args.curriculum = "v86"
    # v8.12a runs every v812 branch (blocks, LR, path knobs, eval cadence) and
    # switches the amended pieces on ``args.v812a``.
    args.v812a = args.curriculum == "v812a"
    if args.v812a:
        args.curriculum = "v812"
    if args.curriculum not in ("v812", "v811", "v810", "v89", "v88", "v87", "stages", "v86"):
        raise SystemExit(
            f"--curriculum must be v812a, v812, v811, v810, v89, v88, v87, stages, or v86, got {args.curriculum}"
        )
    if args.eval_rounds is None:
        args.eval_rounds = 1 if args.smoke else (V812A_EVAL_ROUNDS if args.v812a else 3)
    if args.scripted_tables is None:
        args.scripted_tables = 1 if args.smoke else (V812A_SCRIPTED_TABLES if args.v812a else 3)
    if args.pick_z is None:
        args.pick_z = V812A_PICK_Z if args.v812a else 0.0
    if not (args.pick_z >= 0 and math.isfinite(args.pick_z)):
        raise SystemExit(f"--pick-z must be a finite number >= 0, got {args.pick_z}")
    if args.bc_kl0 is None:
        args.bc_kl0 = V812A_BC_KL0 if args.bc_init else 0.0
    if not (args.bc_kl0 >= 0 and math.isfinite(args.bc_kl0)):
        raise SystemExit(f"--bc-kl0 must be a finite number >= 0, got {args.bc_kl0}")
    if args.bc_kl_rounds < 1:
        raise SystemExit(f"--bc-kl-rounds must be >= 1, got {args.bc_kl_rounds}")
    if args.bc_init and args.curriculum not in ("v811", "v812"):
        raise SystemExit("--bc-init loads a parallel-trunk net; use --curriculum v812a, v812, or v811")
    if args.curriculum in ("v88", "v89", "v810", "v811", "v812") and args.league != "v86":
        raise SystemExit(
            f"--curriculum {args.curriculum} has its own roster. Use --curriculum v87 with --league v85."
        )
    if args.rounds is None:
        if args.smoke:
            args.rounds = 2
        elif args.curriculum == "v812":
            args.rounds = V812_ROUNDS
        elif args.curriculum == "v811":
            args.rounds = V811_ROUNDS
        elif args.curriculum == "v810":
            args.rounds = V810_ROUNDS
        elif args.curriculum == "v89":
            args.rounds = V89_ROUNDS
        elif args.curriculum == "v88":
            args.rounds = V88_ROUNDS
        else:
            args.rounds = FULL_ROUNDS
    if args.stage_rounds is None:
        args.stage_rounds = STAGE_ROUNDS
    else:
        args.stage_rounds = _parse_stage_rounds(args.stage_rounds)
    if args.stage_rewarm < 0:
        raise SystemExit(f"--stage-rewarm must be >= 0, got {args.stage_rewarm}")
    if args.star_warmup is None:
        # Stage A is the multi-star warm-up, so the staged run does not add
        # another 50 rounds in front of the 10000.
        if is_stage_curriculum(args.curriculum) or args.curriculum in ("v88", "v89", "v810", "v811", "v812") or args.smoke:
            args.star_warmup = 0
        else:
            args.star_warmup = STAR_WARMUP_ROUNDS
    if args.star_warmup < 0:
        raise SystemExit(f"--star-warmup must be >= 0, got {args.star_warmup}")
    if not (args.star_warmup_coef > 0 and math.isfinite(args.star_warmup_coef)):
        raise SystemExit(f"--star-warmup-coef must be a positive finite number, got {args.star_warmup_coef}")
    if args.star_warmup_wave < 1:
        raise SystemExit(f"--star-warmup-wave must be >= 1, got {args.star_warmup_wave}")
    if not (args.star_warmup_center >= 0 and math.isfinite(args.star_warmup_center)):
        raise SystemExit(f"--star-warmup-center must be a finite number >= 0, got {args.star_warmup_center}")
    if args.breadcrumb is None:
        args.breadcrumb = "star" if args.reward == "rank" else "center"
    if args.breadcrumb_full is None:
        args.breadcrumb_full = BREADCRUMB_FULL if args.reward == "rank" else 0.0
    if not (args.breadcrumb_full >= 0 and math.isfinite(args.breadcrumb_full)):
        raise SystemExit(f"--breadcrumb-full must be a finite number >= 0, got {args.breadcrumb_full}")
    if args.place_key is None:
        args.place_key = "points" if args.reward == "rank" else "standings"
    if args.value_scale is None:
        args.value_scale = VALUE_SCALE_RANK if args.reward == "rank" else VALUE_SCALE
    if not (args.value_scale > 0 and math.isfinite(args.value_scale)):
        raise SystemExit(f"--value-scale must be a positive finite number, got {args.value_scale}")
    for flag in REMOVED_FLAGS:
        if getattr(args, _removed_dest(flag)) is not None:
            raise SystemExit(
                f"{flag} was removed: there is no early stop, every run trains all --rounds "
                f"({args.rounds}) rounds and keeps each net's own top 3. Drop the flag."
            )
    for name in ("idle_penalty", "star_denied"):
        value = getattr(args, name)
        if not (value >= 0 and math.isfinite(value)):
            raise SystemExit(f"--{name.replace('_', '-')} must be a finite number >= 0, got {value}")
    if not (FORFEIT_RATE_MIN <= args.forfeit_rate <= FORFEIT_RATE_MAX):
        raise SystemExit(
            f"--forfeit-rate must be in [{FORFEIT_RATE_MIN:g}, {FORFEIT_RATE_MAX:g}], got {args.forfeit_rate}"
        )
    if not (0 <= args.forfeit_ema <= 1):
        raise SystemExit(f"--forfeit-ema must be in [0, 1], got {args.forfeit_ema}")
    if args.bridge is None:
        if is_stage_curriculum(args.curriculum) or args.curriculum in ("v88", "v89", "v810", "v811", "v812"):
            args.bridge = 0
        else:
            args.bridge = BRIDGE_ROUNDS if args.reward == "rank" and args.star_warmup > 0 else 0
    if args.bridge < 0:
        raise SystemExit(f"--bridge must be >= 0, got {args.bridge}")
    if args.shell_rules is None:
        args.shell_rules = "platform" if args.reward == "rank" else "v8.2"
    if args.engine is None:
        args.engine = "platform" if args.shell_rules == "platform" else "v8.2"
    if args.engine == "platform" and args.shell_rules != "platform":
        raise SystemExit("--engine platform plays --shell-rules platform")
    if args.map is None:
        args.map = "platform" if args.engine == "platform" else "arena"
    if args.fire_guard is None:
        args.fire_guard = args.shell_rules == "platform"
    elif not isinstance(args.fire_guard, bool):
        args.fire_guard = args.fire_guard == "on"
    if args.wasted_shot is None:
        args.wasted_shot = WASTED_SHOT if args.reward == "rank" else 0.0
    if not (args.wasted_shot >= 0 and math.isfinite(args.wasted_shot)):
        raise SystemExit(f"--wasted-shot must be a finite number >= 0, got {args.wasted_shot}")
    args.hidden = hidden_spec(args.hidden)
    if min(trunk_widths(args.hidden)) < 1:
        raise SystemExit(f"--hidden widths must be >= 1, got {hidden_text(args.hidden)}")
    # AD hard-block: the v8.8 charges are the named constants, not flags.
    # v8.9 replaces them. It does not take --wasted-shot, and it does not
    # pay the v8.8 ability success / waste pair.
    args.split_reward = args.curriculum in ("v89", "v810", "v811", "v812") and args.reward == "rank"
    args.ability_scale = args.curriculum == "v88" and args.reward == "rank"
    args.skill_once = bool(args.ability_scale)
    if args.curriculum == "v812":
        args.reward_sheet = "v812"
    elif args.curriculum == "v811":
        args.reward_sheet = "v811"
    elif args.split_reward:
        args.reward_sheet = "v89"
    else:
        args.reward_sheet = args.reward
    if args.split_reward:
        args.wasted_shot = 0.0


class FrozenPool:
    def __init__(self, league: League | None = None) -> None:
        self.proc = subprocess.Popen(
            ["node", str(FROZEN / "bridge.js")],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
            bufsize=1,
        )
        self.league = league or V86
        for bot, (_name, _skill, filename) in self.league.teachers.items():
            self._rpc({"op": "load", "slot": str(bot), "file": str(FROZEN / filename)})

    def _rpc(self, msg: dict) -> dict:
        assert self.proc.stdin and self.proc.stdout
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError("frozen bridge closed")
        return json.loads(line)

    def reset(self, bot: int) -> None:
        self._rpc({"op": "reset", "slot": str(bot)})

    def act(self, bot: int, obs: dict) -> dict:
        res = self._rpc({"op": "act", "slot": str(bot), "obs": {k: v for k, v in obs.items() if not k.startswith("_")}})
        if not res.get("ok"):
            return fallback_act(bool(obs.get("first")))
        out = res.get("out") or {}
        if not isinstance(out, dict) or not out.get("commands"):
            return fallback_act(bool(obs.get("first")))
        return out

    def close(self) -> None:
        try:
            if self.proc.stdin and not self.proc.stdin.closed:
                self.proc.stdin.write(json.dumps({"op": "close"}) + "\n")
                self.proc.stdin.flush()
                self.proc.stdin.close()
        except Exception:
            pass
        try:
            self.proc.wait(timeout=2)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass
            try:
                self.proc.wait(timeout=2)
            except Exception:
                pass
        try:
            if self.proc.stdout and not self.proc.stdout.closed:
                self.proc.stdout.close()
        except Exception:
            pass


@dataclass
class TR:
    feat: list
    mask_move: list
    mask_aim: list
    mask_fire: list
    mask_util: list
    move: int
    aim: int
    fire: int
    util: int
    logp: float
    value: float
    reward: float = 0.0
    gamma_next: float = 1.0
    done: bool = False
    loadout_feat: list | None = None
    loadout_index: int | None = None
    loadout_logp: float = 0.0
    loadout_value: float = 0.0
    bomb: int = 0
    cast: int = 0
    mask_bomb: list | None = None
    mask_cast: list | None = None
    logp_move: float = 0.0
    logp_shoot: float = 0.0
    logp_ability: float = 0.0
    value_move: float = 0.0
    value_shoot: float = 0.0
    value_ability: float = 0.0
    gate: float = 0.0
    raw_logit: float = 0.0
    reward_move: float = 0.0
    reward_shoot: float = 0.0
    reward_ability: float = 0.0
    # v8.11. ability_on is the bit move and shoot read. ability_policy is 0
    # when the cast was not sampled (cooldown, or a repair the env forced),
    # so those rows stay out of the ability policy loss. ability_value is 0
    # on cooldown, where the ability trunk did not run and the stored value
    # is 0; GAE still carries the reward back to the last real cast.
    ability_on: float = 0.0
    ability_policy: int = 1
    ability_value: int = 1


def _finite(x: float) -> bool:
    return math.isfinite(x)


def sample_loadout(net: DecisionNet, feat: list, device: str) -> tuple[int, float, float]:
    """Index, log-prob, and the critic's value of the pre-choice features."""
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        out = net(x)
        logits = out["loadout"]
        value = float(out["value"].reshape(-1)[0].item())
        if not torch.isfinite(logits).all() or not _finite(value):
            return 0, 0.0, 0.0
        dist = Categorical(logits=logits)
        a = dist.sample()
        return int(a.item()), float(dist.log_prob(a).item()), value


def greedy_loadout(net: DecisionNet, feat: list, device: str) -> int:
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        logits = net(x)["loadout"].squeeze(0)
    if not torch.isfinite(logits).all():
        return 0
    return int(torch.argmax(logits).item())


_HEADS = ("move", "aim", "fire", "util")
_HEAD_SIZES = (N_MOVE, N_AIM, N_FIRE, N_UTIL)


def sample_heads(
    net: DecisionNet, feat: list, mask: dict, device: str, greedy: bool, fire_mask=None
) -> tuple[dict, float, float, bool]:
    """One forward and one device-to-host copy per decision.

    Masking and sampling run on CPU tensors, so a CUDA net costs one sync
    per decision instead of one per head operation.

    Heads are drawn in order move, aim, fire, util. ``fire_mask(move, aim)``,
    when given, replaces ``mask["fire"]`` after move and aim are drawn. The
    fire logits do not see them; only the legal set does. Storing that
    mask with the transition keeps the PPO log-prob exact.
    """
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        out = net(x)
        flat = torch.cat([out[h].reshape(-1) for h in _HEADS] + [out["value"].reshape(-1)]).cpu()
    if not torch.isfinite(flat).all():
        return {"move": 0, "aim": 0, "fire": 0, "util": 0}, 0.0, 0.0, False
    actions = {}
    logp = 0.0
    start = 0
    for head, size in zip(_HEADS, _HEAD_SIZES):
        logits = flat[start : start + size].unsqueeze(0)
        start += size
        legal = mask[head]
        if head == "fire" and fire_mask is not None:
            legal = fire_mask(actions["move"], actions["aim"])
        m = torch.tensor([legal], dtype=torch.float32)
        masked = masked_logits(logits, m)
        dist = Categorical(logits=masked, validate_args=False)
        if greedy:
            a = torch.argmax(masked.squeeze(0)).view(1)
        else:
            a = dist.sample()
        actions[head] = int(a.item())
        logp += float(dist.log_prob(a).item())
    value = float(flat[start].item())
    if not _finite(logp) or not _finite(value):
        return {"move": 0, "aim": 0, "fire": 0, "util": 0}, 0.0, 0.0, False
    return actions, logp, value, True


def sample_split(
    net: SplitNet, feat: list, mask: dict, device: str, greedy: bool, skill_ready: float, fire_mask=None
) -> tuple[dict, dict, dict, bool]:
    """Ability first, then move and shoot conditioned on the detached gate.

    Returns actions, per-role log-probs, and per-role values. Fire is still
    drawn after move and aim so the guard can see them. Cast and bomb do
    not mask each other.
    """
    ready = torch.tensor([skill_ready], dtype=torch.float32, device=device)
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        out = net(x, ready)
        flat = torch.cat(
            [
                out["cast"].reshape(-1),
                out["move"].reshape(-1),
                out["aim"].reshape(-1),
                out["fire"].reshape(-1),
                out["bomb"].reshape(-1),
                out["value_ability"].reshape(-1),
                out["value_move"].reshape(-1),
                out["value_shoot"].reshape(-1),
                out["gate"].reshape(-1),
                out["raw_logit"].reshape(-1),
            ]
        ).cpu()
    if not torch.isfinite(flat).all():
        return {"move": 0, "aim": 0, "fire": 0, "bomb": 0, "cast": 0}, {}, {}, False
    order = (("cast", N_CAST), ("move", N_MOVE), ("aim", N_AIM), ("fire", N_FIRE), ("bomb", N_BOMB))
    actions = {}
    logps = {"move": 0.0, "shoot": 0.0, "ability": 0.0}
    role_of = {"cast": "ability", "move": "move", "aim": "shoot", "fire": "shoot", "bomb": "shoot"}
    start = 0
    for head, size in order:
        logits = flat[start : start + size].unsqueeze(0)
        start += size
        legal = mask[head]
        if head == "fire" and fire_mask is not None:
            legal = fire_mask(actions["move"], actions["aim"])
        m = torch.tensor([legal], dtype=torch.float32)
        masked = masked_logits(logits, m)
        dist = Categorical(logits=masked, validate_args=False)
        if greedy:
            a = torch.argmax(masked.squeeze(0)).view(1)
        else:
            a = dist.sample()
        actions[head] = int(a.item())
        logps[role_of[head]] += float(dist.log_prob(a).item())
    values = {
        "ability": float(flat[start].item()),
        "move": float(flat[start + 1].item()),
        "shoot": float(flat[start + 2].item()),
    }
    gate = float(flat[start + 3].item())
    raw = float(flat[start + 4].item())
    if not all(_finite(v) for v in (*logps.values(), *values.values(), gate, raw)):
        return {"move": 0, "aim": 0, "fire": 0, "bomb": 0, "cast": 0}, {}, {}, False
    actions["gate"] = gate
    actions["raw_logit"] = raw
    return actions, logps, values, True


def sample_parallel(
    net: ParallelNet,
    feat: list,
    mask: dict,
    device: str,
    greedy: bool,
    skill_ready: float,
    ability_on: float,
    force_cast: bool,
    fire_mask=None,
) -> tuple[dict, dict, dict, dict, bool]:
    """Move and shoot always. The ability trunk runs only while the skill is ready.

    A cooldown does not read the cast head. The returned cast is 0, its
    log-prob is 0, and both ability flags are 0, so a later update cannot
    sample a logit from this forward or from an older one. ``force_cast``
    is the repair rule: the value head still runs, the cast is 1, and the
    policy flag stays 0 because the env chose it.
    """
    live = float(skill_ready) > 0.5
    ready = torch.tensor([float(skill_ready)], dtype=torch.float32, device=device)
    on = torch.tensor([float(ability_on)], dtype=torch.float32, device=device)
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        out = net(x, ready, on)
        chunks = [out[h].reshape(-1) for h in ("move", "aim", "fire", "bomb")]
        chunks.append(out["value_move"].reshape(-1))
        chunks.append(out["value_shoot"].reshape(-1))
        if live:
            chunks.append(out["cast"].reshape(-1))
            chunks.append(out["value_ability"].reshape(-1))
        flat = torch.cat(chunks).cpu()
    fail = {"move": 0, "aim": 0, "fire": 0, "bomb": 0, "cast": 0}
    dead_flags = {"policy": 0, "value": 0}
    if not torch.isfinite(flat).all():
        return fail, {}, {}, dead_flags, False
    actions = {}
    logps = {"move": 0.0, "shoot": 0.0, "ability": 0.0}
    order = (
        ("move", N_MOVE, "move"),
        ("aim", N_AIM, "shoot"),
        ("fire", N_FIRE, "shoot"),
        ("bomb", N_BOMB, "shoot"),
    )
    start = 0
    for head, size, role in order:
        logits = flat[start : start + size].unsqueeze(0)
        start += size
        legal = mask[head]
        if head == "fire" and fire_mask is not None:
            legal = fire_mask(actions["move"], actions["aim"])
        masked = masked_logits(logits, torch.tensor([legal], dtype=torch.float32))
        dist = Categorical(logits=masked, validate_args=False)
        if greedy:
            a = torch.argmax(masked.squeeze(0)).view(1)
        else:
            a = dist.sample()
        actions[head] = int(a.item())
        logps[role] += float(dist.log_prob(a).item())
    values = {"move": float(flat[start].item()), "shoot": float(flat[start + 1].item())}
    flags = {"policy": 0, "value": 0}
    if not live:
        actions["cast"] = 0
        values["ability"] = 0.0
    elif force_cast:
        actions["cast"] = 1
        values["ability"] = float(flat[start + 2 + N_CAST].item())
        flags["value"] = 1
    else:
        cast_at = start + 2
        logits = flat[cast_at : cast_at + N_CAST].unsqueeze(0)
        masked = masked_logits(logits, torch.tensor([mask["cast"]], dtype=torch.float32))
        dist = Categorical(logits=masked, validate_args=False)
        if greedy:
            a = torch.argmax(masked.squeeze(0)).view(1)
        else:
            a = dist.sample()
        actions["cast"] = int(a.item())
        logps["ability"] = float(dist.log_prob(a).item())
        values["ability"] = float(flat[cast_at + N_CAST].item())
        flags = {"policy": 1, "value": 1}
    if not all(_finite(v) for v in (*logps.values(), *values.values())):
        return fail, {}, {}, dead_flags, False
    actions["ability_on"] = float(ability_on)
    return actions, logps, values, flags, True


def bot_who(bot: int, league: League | None = None) -> str:
    return (league or V86).bot_who(bot)


def skill_for(bot: int, league: League | None = None) -> str | None:
    return (league or V86).skill_for(bot)


def skill_tables(
    rng: random.Random, farmers: int = 0, round_no: int = 1, league: League | None = None
) -> list[list[int]]:
    """Three v8.6 tables. Each table is one shield, one boost, one pierce, one cloak.

    The three copies of a skill are shuffled, then table ``t`` takes copy
    ``t`` of every skill. Order inside the table is shuffled. ``farmers=1``
    replaces one shield net with v5. Which shield sits out rotates through
    seats 0, 4, 8 as ``round_no`` increases. v6, edge, and hunter are not
    seated. ``farmers=0`` seats all twelve nets.
    """
    league = league or V86
    if league.name != "v86":
        raise ValueError("skill tables are the v8.6 roster")
    by = {skill: [] for skill in LOADOUTS}
    for bot, skill in enumerate(league.skills):
        by[skill].append(bot)
    for skill in LOADOUTS:
        if len(by[skill]) != SKILL_COPIES:
            raise RuntimeError(f"{skill} has {len(by[skill])} seats, want {SKILL_COPIES}")
        rng.shuffle(by[skill])
    tables = []
    for copy in range(SKILL_COPIES):
        table = [by[skill][copy] for skill in LOADOUTS]
        rng.shuffle(table)
        tables.append(table)
    if farmers <= 0:
        return tables
    shields = [bot for bot, skill in enumerate(league.skills) if skill == "shield"]
    drop = shields[(int(round_no) - 1) % len(shields)]
    for table in tables:
        if drop in table:
            table[table.index(drop)] = league.v5
            return tables
    raise RuntimeError(f"shield seat {drop} was not in the skill tables")


def partition(rng: random.Random, league: League | None = None) -> list[list[int]]:
    """Warm-round tables.

    v8.6 uses the skill tables, with no teacher. v8.5 puts edge, hunter,
    v5, and v6 on one table and the eight nets on the other two, so a
    star warm-up is not a match against a farmer. Order inside each v8.5
    table is shuffled.
    """
    league = league or V86
    if league.name == "v86":
        return skill_tables(rng, farmers=0, round_no=1, league=league)
    teachers = [league.edge, league.hunter, league.v5, league.v6]
    nets = list(range(league.n_nets))
    rng.shuffle(teachers)
    rng.shuffle(nets)
    return [nets[0:4], nets[4:8], teachers]


def mixed_partition(rng: random.Random, league: League | None = None) -> list[list[int]]:
    """v8.5 full-round shuffle: nets and the four teachers, three tables of four.

    v8.6 training does not call this. Passing the v8.6 league shuffles the
    twelve net ids with no skill balance and no teacher.
    """
    league = league or V85
    seats = list(range(league.n_bots))
    rng.shuffle(seats)
    return [seats[0:4], seats[4:8], seats[8:12]]


def pick_seating(
    phase: str,
    rng: random.Random,
    mix: float = 1.0,
    league: League | None = None,
    farmers: int = 0,
    round_no: int = 1,
) -> tuple[str, list[list[int]]]:
    """Seating for one round.

    v8.6 always returns ``("skill-tables", ...)``. ``mix`` is ignored:
    there is no teacher table to anneal toward. ``farmers`` is 0 or 1.

    v8.5 returns ``("teacher-table", partition)`` or ``("mixed",
    mixed_partition)``. Warm keeps the teacher table. During the bridge a
    full round is mixed with probability ``mix``; that coin is drawn only
    when ``0 < mix < 1``.
    """
    league = league or V86
    if league.name == "v85":
        if phase == "warm" or mix <= 0.0:
            return "teacher-table", partition(rng, league)
        if mix >= 1.0 or rng.random() < mix:
            return "mixed", mixed_partition(rng, league)
        return "teacher-table", partition(rng, league)
    return "skill-tables", skill_tables(rng, farmers=farmers, round_no=round_no, league=league)


def training_groups(
    phase: str,
    rng: random.Random,
    mix: float = 1.0,
    league: League | None = None,
    farmers: int = 0,
    round_no: int = 1,
) -> list[list[int]]:
    """v8.6 skill tables. v8.5 warm keeps the teacher table; full mixes them in."""
    return pick_seating(phase, rng, mix, league=league, farmers=farmers, round_no=round_no)[1]


def round_settings(phase: str, phase_round: int, args) -> dict:
    """Star coefficient, wave, breadcrumb, net bombs, and seating for one round.

    ``--curriculum stages`` (v8.7) uses :func:`stage_round_settings` for
    every full round: three blocks, not a bridge. The warm phase is only
    the v8.6 path.

    On ``--curriculum v86``, warm rounds use the curriculum values. Full
    round ``r`` of a bridge of ``B`` rounds is ``p = (r − 1) / B`` of the
    way to the full values, so full round 1 plays exactly the warm
    round-50 game and round ``B + 1`` is the full game. The wave steps
    5, 4, 3, 2, 1. A net's match has bombs legal with probability ``p``,
    and a round is mixed with probability ``p``. With no bridge, full
    rounds are the full game. The breadcrumb lands on ``--breadcrumb-full``
    (v8.5 and v8.6: 0.1, v8.4: 0). ``mix`` is the v8.5 seating coin. v8.6
    records it and does not use it.
    """
    if phase != "warm" and is_stage_curriculum(getattr(args, "curriculum", "v86")):
        return stage_round_settings(phase_round, args)
    crumb_full = float(getattr(args, "breadcrumb_full", 0.0) or 0.0)
    if phase == "warm":
        return {
            "star_coef": float(args.star_warmup_coef),
            "stars_per_wave": int(args.star_warmup_wave),
            "center_coef": float(args.star_warmup_center),
            "net_bomb_ok": 0.0,
            "mix": 0.0,
            "bridge_p": 0.0,
        }
    bridge = int(getattr(args, "bridge", 0) or 0)
    p = 1.0 if bridge <= 0 else min(1.0, (phase_round - 1) / bridge)
    if p >= 1.0:
        return {
            "star_coef": STAR_COEF,
            "stars_per_wave": STARS_PER_WAVE,
            "center_coef": crumb_full,
            "net_bomb_ok": 1.0,
            "mix": 1.0,
            "bridge_p": 1.0,
        }
    wave = float(args.star_warmup_wave) + (STARS_PER_WAVE - float(args.star_warmup_wave)) * p
    return {
        "star_coef": float(args.star_warmup_coef) + (STAR_COEF - float(args.star_warmup_coef)) * p,
        "stars_per_wave": max(STARS_PER_WAVE, int(math.floor(wave + 0.5))),
        "center_coef": float(args.star_warmup_center) * (1.0 - p) + crumb_full * p,
        "net_bomb_ok": p,
        "mix": p,
        "bridge_p": p,
    }


def league_rate(stats: list, window: int) -> float | None:
    """Points from stars and kills per live ``window`` ticks, over every seat this round."""
    points = 0.0
    alive = 0
    for st in stats:
        for row in st.get("seats") or []:
            points += SCORE_STAR * int(row.get("stars") or 0) + SCORE_KILL * int(row.get("kills") or 0)
            alive += int(row.get("alive_ticks") or 0)
    if alive <= 0:
        return None
    return points * float(window) / alive


def next_forfeit_rate(rate: float, measured: float | None, ema: float) -> float:
    """One EMA step toward the measured league rate, clamped to the documented band."""
    if measured is None or ema <= 0:
        return rate
    value = rate + float(ema) * (float(measured) - rate)
    return min(FORFEIT_RATE_MAX, max(FORFEIT_RATE_MIN, value))


def apply_net_bomb_mask(mask: dict, forbid: bool) -> dict:
    """Hard-illegal bomb for a trainable net. Teachers are not passed here.

    ``util`` is none, skill, bomb. Index 2 is bomb. A copy is returned so
    the stored PPO mask matches the commands that were emitted.
    """
    if not forbid:
        return mask
    out = dict(mask)
    util = list(mask["util"])
    if len(util) >= 3:
        util[2] = 0
    out["util"] = util
    if "bomb" in mask:
        bomb = list(mask["bomb"])
        if len(bomb) >= 2:
            bomb[1] = 0
        out["bomb"] = bomb
    return out


def apply_skill_once_mask(mask: dict, used: bool) -> dict:
    """One skill cast per match. ``util`` index 1 is skill.

    A late round seats each net in one match, so one cast per match is
    one cast per round. Teachers are not passed here.
    """
    if not used:
        return mask
    out = dict(mask)
    util = list(mask["util"])
    if len(util) >= 2:
        util[1] = 0
    out["util"] = util
    return out


def forced_order(order: list[int], seed: int) -> random.Random:
    """Random whose first shuffle is ``order``. Match seeds stay seeded."""
    rng = random.Random(seed)
    frozen = list(order)

    def _shuffle(seq):
        seq[:] = frozen

    rng.shuffle = _shuffle
    return rng


@dataclass
class SeatRT:
    bot: int
    open: TR | None = None
    acc: float = 0.0
    acc_move: float = 0.0
    acc_shoot: float = 0.0
    acc_ability: float = 0.0
    gnext: float = 1.0
    loadout_once: tuple | None = None
    used_loadout: bool = False
    no_bomb: bool = False
    skill_used: bool = False


def _bank_transition(rt: SeatRT, traj: dict, done: bool = False) -> None:
    """Close the open decision, or fold a trailing reward into the last one.

    A v8.9 transition (``mask_cast`` set) banks the three role returns. The
    scalar ``reward`` is their sum, which is what ``row["reward"]`` sums
    under γ = 1. A single-trunk transition banks ``acc`` only.
    """
    tr = rt.open
    if tr is None:
        if done and traj[rt.bot]:
            last = traj[rt.bot][-1]
            if last.mask_cast is not None:
                last.reward_move += rt.acc_move
                last.reward_shoot += rt.acc_shoot
                last.reward_ability += rt.acc_ability
                last.reward += rt.acc_move + rt.acc_shoot + rt.acc_ability
            else:
                last.reward += rt.acc
            last.done = True
        rt.acc = 0.0
        rt.acc_move = 0.0
        rt.acc_shoot = 0.0
        rt.acc_ability = 0.0
        return
    if tr.mask_cast is not None:
        tr.reward_move = rt.acc_move
        tr.reward_shoot = rt.acc_shoot
        tr.reward_ability = rt.acc_ability
        tr.reward = rt.acc_move + rt.acc_shoot + rt.acc_ability
    else:
        tr.reward = rt.acc
    tr.gamma_next = rt.gnext
    tr.done = done
    traj[rt.bot].append(tr)
    rt.open = None
    rt.acc = 0.0
    rt.acc_move = 0.0
    rt.acc_shoot = 0.0
    rt.acc_ability = 0.0
    rt.gnext = 1.0


def make_match(
    args,
    seed: int,
    skills: list[str],
    star_coef: float = STAR_COEF,
    stars_per_wave: int = STARS_PER_WAVE,
    center_coef: float = 0.0,
    forfeit_rate: float = FORFEIT_RATE,
    star_sites: tuple | None = None,
    path_closer: float | None = None,
    path_farther: float | None = None,
    path_wave_cap: float | None = None,
    match_cls=Match,
) -> Match:
    """The ``Match`` a training or held round plays, from the run's args. ``bc.py`` passes a recording subclass."""
    return match_cls(
        seed=seed,
        map_name=args.map,
        max_ticks=args.ticks,
        reward_mode=(
            getattr(args, "reward_sheet", None)
            if getattr(args, "reward_sheet", None) in ("v811", "v812")
            else ("v89" if getattr(args, "split_reward", False) else args.reward)
        ),
        window=args.window,
        taken_c=args.taken_c,
        loadouts=skills,
        idle_penalty=args.idle_penalty,
        star_denied=args.star_denied,
        star_coef=star_coef,
        stars_per_wave=stars_per_wave,
        center_coef=center_coef,
        forfeit_rate=forfeit_rate,
        shell_rules=getattr(args, "shell_rules", None),
        wasted_shot=float(getattr(args, "wasted_shot", 0.0) or 0.0),
        engine=getattr(args, "engine", None),
        breadcrumb=getattr(args, "breadcrumb", None) or "center",
        place_key=getattr(args, "place_key", None) or "standings",
        star_sites=star_sites,
        ability_scale=bool(getattr(args, "ability_scale", False)),
        path_closer=path_closer,
        path_farther=path_farther,
        path_wave_cap=path_wave_cap,
        v812a=bool(getattr(args, "v812a", False)),
    )


def play_round(
    nets,
    pool,
    rng,
    args,
    device,
    greedy: bool,
    groups: list[list[int]] | None = None,
    bench: set[int] | None = None,
    star_coef: float = STAR_COEF,
    stars_per_wave: int = STARS_PER_WAVE,
    center_coef: float = 0.0,
    forbid_net_bomb: bool = False,
    forfeit_rate: float = FORFEIT_RATE,
    net_bomb_ok: float = 1.0,
    league: League | None = None,
    star_sites: tuple | None = None,
    path_closer: float | None = None,
    path_farther: float | None = None,
    path_wave_cap: float | None = None,
) -> tuple[dict, list]:
    """Play ``groups`` (default: this league's warm seating) in lockstep.

    The training loop passes ``training_groups``. v8.6 is the skill tables
    in both phases. v8.5 warm uses ``partition`` and full uses
    ``mixed_partition``.

    Match seeds are drawn from ``rng`` in table order, so the first table
    of an explicit one-table call gets the same seed as the first table of
    the full partition.

    ``net_bomb_ok`` is the chance that a net seat's match has bombs legal
    (the bridge ramp). It draws from ``rng`` only when it is strictly
    between 0 and 1. Each seat row's ``reward`` is the undiscounted sum of
    what that seat was paid, and ``parts`` splits it by ``PART_TERMS``.
    """
    league = league or V86
    if groups is None:
        groups = partition(rng, league)
    bench = set(bench or ())
    clock_stops = stops_clock(args.reward)
    fire_guard = bool(getattr(args, "fire_guard", False))
    matches = []
    runtimes = []
    traj = {i: [] for i in range(league.n_nets)}
    for gi, bots in enumerate(groups):
        skills = []
        for bot in bots:
            skills.append(league.skill_for(bot) or "shield")
        match = make_match(
            args,
            rng.randrange(1 << 30),
            skills,
            star_coef=star_coef,
            stars_per_wave=stars_per_wave,
            center_coef=center_coef,
            forfeit_rate=forfeit_rate,
            star_sites=star_sites,
            path_closer=path_closer,
            path_farther=path_farther,
            path_wave_cap=path_wave_cap,
        )
        seats = []
        for seat, bot in enumerate(bots):
            rt = SeatRT(bot=bot)
            if league.is_net(bot):
                if forbid_net_bomb or net_bomb_ok <= 0.0:
                    rt.no_bomb = True
                elif net_bomb_ok < 1.0:
                    rt.no_bomb = rng.random() >= net_bomb_ok
            if league.skill_for(bot) is None:
                match.tanks[seat].skill = ""
                obs = match.observation(seat, consume=False)
                feat = encode_obs(obs)
                if greedy:
                    idx = greedy_loadout(nets[bot], feat, device)
                    lp, v_pre = 0.0, 0.0
                else:
                    idx, lp, v_pre = sample_loadout(nets[bot], feat, device)
                match.tanks[seat].skill = LOADOUTS[idx]
                rt.loadout_once = (feat, idx, lp, v_pre)
            seats.append(rt)
        matches.append(match)
        runtimes.append(seats)
        if pool:
            for bot in bots:
                if not league.is_net(bot) and bot not in bench:
                    pool.reset(bot)

    alive = [True] * len(matches)
    while any(alive):
        for mi, (match, seats) in enumerate(zip(matches, runtimes)):
            if not alive[mi]:
                continue
            if match.tick >= match.max_ticks:
                alive[mi] = False
                continue
            acting = match.begin()
            for seat in acting:
                rt = seats[seat]
                if rt.open is not None and league.is_net(rt.bot):
                    _bank_transition(rt, traj, done=False)
                obs = match.observation(seat)
                if not league.is_net(rt.bot):
                    if rt.bot in bench or not pool:
                        cmds = [{"type": "wait"}]
                    else:
                        out = pool.act(rt.bot, obs)
                        if obs.get("first") and out.get("loadout") in LOADOUTS:
                            match.tanks[seat].skill = out["loadout"]
                        cmds = sanitize_commands(out.get("commands"), obs)
                    match.tanks[seat].queue = cmds
                    continue
                feat = encode_obs(obs)
                mask = apply_net_bomb_mask(masks(obs), rt.no_bomb)
                if getattr(args, "skill_once", False):
                    mask = apply_skill_once_mask(mask, rt.skill_used)
                guard = partial(guarded_fire, obs, fire=mask["fire"]) if fire_guard else None
                split = bool(getattr(args, "split_reward", False))
                parallel = isinstance(nets[rt.bot], ParallelNet)
                if parallel:
                    ready = 1.0 if int(obs["me"].get("skillCd") or 0) <= 0 else 0.0
                    on = ability_on_from_obs(obs)
                    me = obs.get("me") or {}
                    force = repair_force_ready(
                        str(me.get("skill") or ""),
                        float(me.get("hp") or 0),
                        int(me.get("skillCd") or 0),
                    )
                    actions, logps, values, flags, ok = sample_parallel(
                        nets[rt.bot],
                        feat,
                        mask,
                        device,
                        greedy,
                        ready,
                        on,
                        force,
                        fire_mask=guard,
                    )
                    if not ok:
                        cmds = fallback_act()["commands"]
                        actions = {
                            "move": 0,
                            "aim": int(obs["me"].get("turret") or 0) % 8,
                            "fire": 0,
                            "bomb": 0,
                            "cast": 0,
                            "ability_on": on,
                        }
                        logps = {"move": 0.0, "shoot": 0.0, "ability": 0.0}
                        values = {"move": 0.0, "shoot": 0.0, "ability": 0.0}
                        flags = {"policy": 0, "value": 0}
                    if guard is not None:
                        mask = dict(mask, fire=guard(actions["move"], actions["aim"]))
                    if ok and int(actions["cast"]) == 1:
                        rt.skill_used = True
                    if ok:
                        cmds = commands_from_split(
                            obs,
                            actions["move"],
                            actions["aim"],
                            actions["fire"],
                            actions["bomb"],
                            actions["cast"],
                            legal=mask,
                        )
                    tr = TR(
                        feat=feat,
                        mask_move=mask["move"],
                        mask_aim=mask["aim"],
                        mask_fire=mask["fire"],
                        mask_util=mask["util"],
                        mask_bomb=list(mask["bomb"]),
                        mask_cast=list(mask["cast"]),
                        move=actions["move"],
                        aim=actions["aim"],
                        fire=actions["fire"],
                        util=1 if int(actions["cast"]) == 1 else (2 if int(actions["bomb"]) == 1 else 0),
                        bomb=actions["bomb"],
                        cast=actions["cast"],
                        logp=float(logps["move"] + logps["shoot"] + logps["ability"]),
                        value=float(values["move"]),
                        logp_move=float(logps["move"]),
                        logp_shoot=float(logps["shoot"]),
                        logp_ability=float(logps["ability"]),
                        value_move=float(values["move"]),
                        value_shoot=float(values["shoot"]),
                        value_ability=float(values["ability"]),
                        ability_on=float(on),
                        ability_policy=int(flags["policy"]),
                        ability_value=int(flags["value"]),
                    )
                elif split:
                    ready = 1.0 if int(obs["me"].get("skillCd") or 0) <= 0 else 0.0
                    actions, logps, values, ok = sample_split(
                        nets[rt.bot], feat, mask, device, greedy, ready, fire_mask=guard
                    )
                    if not ok:
                        cmds = fallback_act()["commands"]
                        actions = {
                            "move": 0,
                            "aim": int(obs["me"].get("turret") or 0) % 8,
                            "fire": 0,
                            "bomb": 0,
                            "cast": 0,
                            "gate": 0.0,
                            "raw_logit": 0.0,
                        }
                        logps = {"move": 0.0, "shoot": 0.0, "ability": 0.0}
                        values = {"move": 0.0, "shoot": 0.0, "ability": 0.0}
                    if guard is not None:
                        mask = dict(mask, fire=guard(actions["move"], actions["aim"]))
                    if ok and int(actions["cast"]) == 1:
                        rt.skill_used = True
                    if ok:
                        cmds = commands_from_split(
                            obs,
                            actions["move"],
                            actions["aim"],
                            actions["fire"],
                            actions["bomb"],
                            actions["cast"],
                            legal=mask,
                        )
                    tr = TR(
                        feat=feat,
                        mask_move=mask["move"],
                        mask_aim=mask["aim"],
                        mask_fire=mask["fire"],
                        mask_util=mask["util"],
                        mask_bomb=list(mask["bomb"]),
                        mask_cast=list(mask["cast"]),
                        move=actions["move"],
                        aim=actions["aim"],
                        fire=actions["fire"],
                        util=1 if int(actions["cast"]) == 1 else (2 if int(actions["bomb"]) == 1 else 0),
                        bomb=actions["bomb"],
                        cast=actions["cast"],
                        logp=float(logps["move"] + logps["shoot"] + logps["ability"]),
                        value=float(values["move"]),
                        logp_move=float(logps["move"]),
                        logp_shoot=float(logps["shoot"]),
                        logp_ability=float(logps["ability"]),
                        value_move=float(values["move"]),
                        value_shoot=float(values["shoot"]),
                        value_ability=float(values["ability"]),
                        gate=float(actions["gate"]),
                        raw_logit=float(actions["raw_logit"]),
                    )
                else:
                    actions, logp, value, ok = sample_heads(
                        nets[rt.bot], feat, mask, device, greedy, fire_mask=guard
                    )
                    if not ok:
                        cmds = fallback_act()["commands"]
                        actions = {"move": 0, "aim": int(obs["me"].get("turret") or 0) % 8, "fire": 0, "util": 0}
                        logp, value = 0.0, 0.0
                    if guard is not None:
                        mask = dict(mask, fire=guard(actions["move"], actions["aim"]))
                    if ok and int(actions["util"]) == 1:
                        rt.skill_used = True
                    if ok:
                        cmds = commands_from_heads(
                            obs,
                            actions["move"],
                            actions["aim"],
                            actions["fire"],
                            actions["util"],
                            legal=mask,
                        )
                    tr = TR(
                        feat=feat,
                        mask_move=mask["move"],
                        mask_aim=mask["aim"],
                        mask_fire=mask["fire"],
                        mask_util=mask["util"],
                        move=actions["move"],
                        aim=actions["aim"],
                        fire=actions["fire"],
                        util=actions["util"],
                        logp=logp,
                        value=value,
                    )
                if rt.loadout_once and not rt.used_loadout:
                    tr.loadout_feat, tr.loadout_index, tr.loadout_logp, tr.loadout_value = rt.loadout_once
                    rt.used_loadout = True
                rt.open = tr
                match.tanks[seat].queue = cmds
            # seats that were not acting keep their queues (mid-go)
        for mi, (match, seats) in enumerate(zip(matches, runtimes)):
            if not alive[mi]:
                continue
            # decisions already written onto queues; finish() would overwrite
            # empty queues. Pass nothing and let pre-set queues stand.
            # finish() sets queues only for seats_to_act — those queues are
            # already filled, and seats_to_act is now empty. Good.
            rewards, done = match.finish({})
            for s, rt in enumerate(seats):
                if getattr(args, "split_reward", False):
                    roles = match.last_roles[s]
                    rt.acc_move += rt.gnext * roles["move"]
                    rt.acc_shoot += rt.gnext * roles["shoot"]
                    rt.acc_ability += rt.gnext * roles["ability"]
                    rt.acc += rt.gnext * (roles["move"] + roles["shoot"] + roles["ability"])
                else:
                    rt.acc += rt.gnext * rewards[s]
                if not (clock_stops and match.tanks[s].lives <= 0):
                    rt.gnext *= args.gamma
            if done:
                alive[mi] = False
                for s, rt in enumerate(seats):
                    if not league.is_net(rt.bot):
                        continue
                    _bank_transition(rt, traj, done=True)
    stats = []
    for match, seats in zip(matches, runtimes):
        bots = [rt.bot for rt in seats]
        places = match.places()
        seat_rows = []
        for seat, bot in enumerate(bots):
            tank = match.tanks[seat]
            terms = {k: float(v) for k, v in match.terms[seat].items()}
            parts = {k: float(match.parts[seat][k]) for k in PART_TERMS}
            seat_rows.append(
                {
                    "seat": seat,
                    "bot": bot,
                    "who": league.bot_who(bot),
                    "loadout": tank.skill,
                    "place": int(places[seat]) + 1,
                    "score": int(tank.score()),
                    "kills": int(tank.kills),
                    "stars": int(tank.stars),
                    "lives": int(tank.lives),
                    "deaths": int(tank.deaths),
                    "suicides": int(tank.suicides),
                    "shots": int(tank.shots),
                    "wasted_shots": int(tank.wasted),
                    "self_hits": int(tank.self_hits),
                    "hp": int(tank.hp),
                    "alive": bool(tank.alive),
                    "idle_windows": int(tank.idle_windows),
                    "alive_ticks": int(tank.alive_ticks),
                    "reward": sum(terms.values()),
                    "terms": terms,
                    "parts": parts,
                    "role_rewards": {k: float(match.role_totals[seat][k]) for k in ("move", "shoot", "ability")},
                }
            )
            if match.v812a:
                seat_rows[-1]["counters"] = {k: int(v) for k, v in tank.v812a_counts.items()}
        highlights = []
        for item in match.highlights:
            row = dict(item)
            for key, dest in (("seat", "bot"), ("killer", "killer_bot"), ("victim", "victim_bot")):
                seat = row.get(key)
                if isinstance(seat, int) and 0 <= seat < len(bots):
                    row[dest] = bots[seat]
            highlights.append(row)
        stats.append(
            {
                "bots": bots,
                "places": places,
                "shared_places": match.shared_places(),
                "scores": [t.score() for t in match.tanks],
                "loadouts": [t.skill for t in match.tanks],
                "match_seed": match.seed,
                "tick": match.tick,
                "seats": seat_rows,
                "highlights": highlights,
                "stars_truncated": bool(match.stars_truncated),
            }
        )
    return traj, stats


def ppo_rows(losses: list[dict], n_nets: int | None = None) -> list[dict]:
    rows = []
    for i in range(N_NETS if n_nets is None else n_nets):
        info = losses[i] if i < len(losses) else {"skipped": 1}
        if not info or info.get("skipped") or "loss" not in info:
            rows.append({"net": i, "skipped": True})
        else:
            rows.append({"net": i, "loss": float(info["loss"]), "n": int(info.get("n") or 0)})
    return rows


def format_seat_cell(bot, loadout, place, score, kills, stars, lives, deaths) -> str:
    """One board cell. ``place`` is already 1-based (P1 is first)."""
    return (
        f"{int(bot)}/{loadout} P{int(place)} {_fmt_score(score)} "
        f"(k{int(kills)} s{int(stars)} L{int(lives)} d{int(deaths)})"
    )


def match_tally(seats: list) -> dict:
    """Sum of credited kills, deaths, and own-bomb suicides.

    ``flag`` is set when a death has neither a rival kill nor a suicide.
    That is an unattributed death. Production paths do not produce it.
    """
    kills = sum(int(row.get("kills") or 0) for row in seats)
    deaths = sum(int(row.get("deaths") or 0) for row in seats)
    suicides = sum(int(row.get("suicides") or 0) for row in seats)
    return {
        "kills": kills,
        "deaths": deaths,
        "suicides": suicides,
        "flag": deaths > kills + suicides,
    }


def format_tally(match_no: int, tally: dict) -> str:
    line = (
        f"  m{int(match_no)} tally  kills={int(tally['kills'])} "
        f"deaths={int(tally['deaths'])} suicides={int(tally['suicides'])}"
    )
    if tally.get("flag"):
        line += "  FLAG deaths>kills+suicides"
    return line


def board_line(seats: list) -> str:
    cells = [
        format_seat_cell(
            row.get("bot"),
            row.get("loadout"),
            row.get("place"),
            row.get("score"),
            row.get("kills") or 0,
            row.get("stars") or 0,
            row.get("lives") or 0,
            row.get("deaths") or 0,
        )
        for row in seats
    ]
    return " | ".join(cells)


def round_sample(round_no: int, stats: list, losses: list[dict], lr: float, entropy: float, args) -> dict:
    """One training round, three matches. No per-tick trace."""
    matches = []
    for i, st in enumerate(stats, start=1):
        seats = st.get("seats") or []
        matches.append(
            {
                "match": i,
                "match_seed": st.get("match_seed"),
                "tick": st.get("tick"),
                "bots": st["bots"],
                "seats": seats,
                "board": board_line(seats),
                "tally": match_tally(seats),
                "highlights": st.get("highlights") or [],
                "stars_truncated": bool(st.get("stars_truncated")),
            }
        )
    return {
        "round": round_no,
        "rounds_cap": args.rounds,
        "seed": args.seed,
        "map": args.map,
        "ticks": args.ticks,
        "reward": args.reward,
        "idle_penalty": getattr(args, "idle_penalty", IDLE_PENALTY),
        "star_denied": getattr(args, "star_denied", STAR_DENIED),
        "shell_rules": getattr(args, "shell_rules", None),
        "engine": getattr(args, "engine", None),
        "fire_guard": bool(getattr(args, "fire_guard", False)),
        "wasted_shot": float(getattr(args, "wasted_shot", 0.0) or 0.0),
        "breadcrumb": getattr(args, "breadcrumb", "center"),
        "breadcrumb_full": float(getattr(args, "breadcrumb_full", 0.0) or 0.0),
        "place_key": getattr(args, "place_key", "standings"),
        "league": getattr(args, "league", "v86"),
        "part_terms": list(PART_TERMS),
        "hidden": hidden_text(args.hidden),
        "lr": lr,
        "entropy": entropy,
        "partition": [st["bots"] for st in stats],
        "reward_terms": reward_term_means(stats, league_of(getattr(args, "league", "v86")).n_nets),
        "ppo": ppo_rows(losses, league_of(getattr(args, "league", "v86")).n_nets),
        "matches": matches,
        "note": "Human sample of one training round. P1 is first. Score is official points.",
    }


def _fmt_lr(value: float) -> str:
    return f"{float(value):.3e}"


def render_round_md(doc: dict) -> str:
    ppo = []
    for row in doc["ppo"]:
        if row.get("skipped"):
            ppo.append(f"{row['net']}:skip")
        else:
            ppo.append(f"{row['net']}:{float(row['loss']):.3f}")
    lines = [
        (
            f"# warm {doc['round']} / {doc['rounds_cap']}"
            if doc.get("phase") == "warm"
            else f"# Round {doc['round']} / {doc['rounds_cap']}"
        ),
        "",
        (
            f"Seed {doc['seed']}. Map {doc['map']}. Ticks {doc['ticks']}. "
            f"Reward {doc['reward']}. Hidden {doc['hidden']}. "
            f"lr {_fmt_lr(doc['lr'])}. entropy {float(doc['entropy']):.4f}. "
            f"Engine {doc.get('engine')}. Shells {doc.get('shell_rules')}. Fire guard {'on' if doc.get('fire_guard') else 'off'}. "
            f"Wasted shot {float(doc.get('wasted_shot') or 0.0):g}. "
            f"Breadcrumb {doc.get('breadcrumb') or 'center'} (full {float(doc.get('breadcrumb_full') or 0.0):g}). "
            f"Place key {doc.get('place_key') or 'standings'}."
        ),
        "",
        "Partition: " + " / ".join(" ".join(str(b) for b in group) for group in doc["partition"]),
        "",
        "PPO: " + " ".join(ppo),
        "",
        format_reward_terms_doc(doc.get("reward_terms") or {}),
        "",
        "P1 is first. Score is official points (3×kills + 2×stars + 2×lives).",
        "A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.",
        "Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.",
        (
            "P is the official standings. The place bonus ranks on points alone, seats tied on points sharing."
            if doc.get("place_key") == "points"
            else "The place bonus ranks on the same standings as P."
        ),
        "",
    ]
    for match in doc["matches"]:
        lines.append(f"## Match {match['match']}  seed {match.get('match_seed')}  ended tick {match.get('tick')}")
        lines.append("")
        board = match.get("board")
        if board:
            lines.append(board)
            lines.append("")
        tally = match.get("tally")
        if tally:
            lines.append(format_tally(match["match"], tally).strip())
            lines.append("")
        lines.append(
            "| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted "
            "| Self hits | HP | Alive | Idle windows | Reward |"
        )
        lines.append(
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- "
            "| ---: | ---: |"
        )
        for seat in match["seats"]:
            lines.append(
                "| {seat} | {bot} {who} | {loadout} | P{place} | {score} | {kills} | {stars} | {lives} | {deaths} "
                "| {suicides} | {shots} | {wasted} | {self_hits} | {hp} | {alive} | {idle} | {reward:.2f} |".format(
                    seat=seat.get("seat"),
                    bot=seat.get("bot"),
                    who=seat.get("who"),
                    loadout=seat.get("loadout"),
                    place=seat.get("place"),
                    score=seat.get("score"),
                    kills=int(seat.get("kills") or 0),
                    stars=int(seat.get("stars") or 0),
                    lives=int(seat.get("lives") or 0),
                    deaths=int(seat.get("deaths") or 0),
                    suicides=int(seat.get("suicides") or 0),
                    shots=int(seat.get("shots") or 0),
                    wasted=int(seat.get("wasted_shots") or 0),
                    self_hits=int(seat.get("self_hits") or 0),
                    hp=seat.get("hp"),
                    alive=seat.get("alive"),
                    idle=int(seat.get("idle_windows") or 0),
                    reward=float(seat.get("reward") or 0.0),
                )
            )
        lines.append("")
        if any(seat.get("parts") for seat in match["seats"]):
            heads = [head for _part, head in SEAT_REWARD_COLUMNS]
            lines.append("| Seat | Bot | " + " | ".join(heads) + " | Total |")
            lines.append("| --- | --- | " + " | ".join("---:" for _ in heads) + " | ---: |")
            for seat in match["seats"]:
                parts = seat.get("parts") or {}
                cells = " | ".join(f"{float(parts.get(p, 0.0)):+.2f}" for p, _head in SEAT_REWARD_COLUMNS)
                lines.append(
                    f"| {seat.get('seat')} | {seat.get('bot')} | {cells} | {float(seat.get('reward') or 0.0):+.2f} |"
                )
            lines.append("")
        highlights = match.get("highlights") or []
        if not highlights:
            lines.append("Highlights: none recorded.")
        else:
            lines.append("Highlights:")
            for item in highlights:
                kind = item.get("type")
                if kind == "kill":
                    lines.append(
                        f"- t{item.get('tick')} kill bot {item.get('killer_bot')} (seat {item.get('killer')}) "
                        f"→ bot {item.get('victim_bot')} (seat {item.get('victim')})"
                    )
                elif kind == "died":
                    cause = item.get("cause")
                    extra = f" ({cause})" if cause else ""
                    lines.append(
                        f"- t{item.get('tick')} died bot {item.get('bot')} (seat {item.get('seat')}) "
                        f"lives left {item.get('lives')}{extra}"
                    )
                elif kind == "star":
                    lines.append(f"- t{item.get('tick')} star bot {item.get('bot')} (seat {item.get('seat')})")
                else:
                    lines.append(f"- t{item.get('tick')} {kind}")
        if match.get("stars_truncated"):
            lines.append("- later star pickups omitted (kept the first 8)")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_round_sample(out: Path, doc: dict) -> Path:
    dest = out / "samples" / f"r{int(doc['round']):04d}"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "round.json").write_text(json.dumps(doc, indent=2) + "\n")
    (dest / "round.md").write_text(render_round_md(doc))
    return dest


def gae(trs: list[TR], lam: float, value_scale: float = 1.0) -> tuple[list[float], list[float]]:
    """GAE in critic units: each reward is divided by ``value_scale``.

    The reward itself is unchanged. A positive constant scale leaves the
    normalized advantages' ordering and the optimal policy unchanged; it only
    keeps the critic's targets near unit size.
    """
    advs = [0.0] * len(trs)
    adv = 0.0
    inv = 1.0 / float(value_scale)
    for i in range(len(trs) - 1, -1, -1):
        t = trs[i]
        next_v = 0.0 if t.done or i + 1 >= len(trs) else trs[i + 1].value
        boot = 0.0 if t.done else t.gamma_next * next_v
        delta = t.reward * inv + boot - t.value
        cont = 0.0 if t.done else t.gamma_next * lam
        adv = delta + cont * adv
        advs[i] = adv
    rets = [advs[i] + trs[i].value for i in range(len(trs))]
    return advs, rets


def mc_returns(trs: list[TR], value_scale: float = 1.0) -> list[float]:
    """Discounted reward-to-go in critic units, reset at each ``done``. No bootstrap."""
    out = [0.0] * len(trs)
    inv = 1.0 / float(value_scale)
    g = 0.0
    for i in range(len(trs) - 1, -1, -1):
        t = trs[i]
        g = t.reward * inv + (0.0 if t.done else t.gamma_next * g)
        out[i] = g
    return out


def loadout_advantages(trs: list[TR], value_scale: float = 1.0) -> dict[int, float]:
    """Advantage of each once-per-match loadout pick, in critic units.

    The pick's outcome is the whole match, so the target is the Monte Carlo
    return from the first decision. The baseline is the critic on the
    pre-choice features (skill one-hot empty). ``V(s0)`` cannot be the
    baseline: s0 already encodes the chosen skill, so a good critic would
    cancel exactly the signal the loadout head needs.
    """
    rows = [i for i, t in enumerate(trs) if t.loadout_index is not None and t.loadout_feat is not None]
    if not rows:
        return {}
    g = mc_returns(trs, value_scale)
    return {i: g[i] - float(trs[i].loadout_value) for i in rows}


def role_gae(trs: list[TR], args) -> tuple[dict, dict, dict, list]:
    """One GAE stream per trunk. The scalar reward and value are restored.

    Move, shoot, and ability do not share a value head on the summed reward.
    A caller that wants that sum assigns it and runs ``gae`` itself.
    """
    roles = ("move", "shoot", "ability")
    scale = getattr(args, "value_scale", 1.0)
    saved_reward = [t.reward for t in trs]
    saved_value = [t.value for t in trs]
    role_adv: dict[str, list[float]] = {}
    role_ret: dict[str, list[float]] = {}
    try:
        for role in roles:
            for t in trs:
                t.reward = getattr(t, f"reward_{role}")
                t.value = getattr(t, f"value_{role}")
            advs, rets = gae(trs, args.lam, scale)
            role_adv[role] = advs
            role_ret[role] = rets
        load_rows = [i for i, t in enumerate(trs) if t.loadout_index is not None and t.loadout_feat is not None]
        if load_rows:
            for t in trs:
                t.reward = t.reward_ability
                t.value = t.value_ability
            load_adv = loadout_advantages(trs, scale)
            load_ret = mc_returns(trs, scale)
        else:
            load_adv = {}
            load_ret = []
    finally:
        for t, reward, value in zip(trs, saved_reward, saved_value):
            t.reward = reward
            t.value = value
    return role_adv, role_ret, load_adv, load_ret


def ppo_update_split(net: SplitNet, opt, trs: list[TR], args, device: str, entropy: float | None = None) -> dict:
    """Three PPO losses, one Adam step. Each role has its own advantage.

    The stored gate is replayed, so an ability update in this same step does
    not change the move and shoot inputs. KL is on the sum of the three
    log-probs, the same joint policy the old single-trunk update measured.
    """
    if len(trs) < 2:
        return {"skipped": 1}
    roles = ("move", "shoot", "ability")
    role_adv, role_ret, load_adv, load_ret = role_gae(trs, args)

    def _norm(advs: list[float]) -> torch.Tensor:
        adv_t = torch.tensor(advs, dtype=torch.float32, device=device)
        if float(adv_t.std()) > 1e-6:
            adv_t = (adv_t - adv_t.mean()) / (adv_t.std() + 1e-8)
        return adv_t

    adv = {role: _norm(role_adv[role]) for role in roles}
    ret = {role: torch.tensor(role_ret[role], dtype=torch.float32, device=device) for role in roles}
    feat = torch.tensor([t.feat for t in trs], dtype=torch.float32, device=device)
    ready = torch.tensor(
        [1.0 if t.mask_cast and len(t.mask_cast) > 1 and t.mask_cast[1] else 0.0 for t in trs],
        dtype=torch.float32,
        device=device,
    )
    extra = torch.tensor([[t.gate, t.raw_logit] for t in trs], dtype=torch.float32, device=device)
    old = {
        role: torch.tensor([getattr(t, f"logp_{role}") for t in trs], dtype=torch.float32, device=device)
        for role in roles
    }
    mv = torch.tensor([t.move for t in trs], dtype=torch.long, device=device)
    am = torch.tensor([t.aim for t in trs], dtype=torch.long, device=device)
    fr = torch.tensor([t.fire for t in trs], dtype=torch.long, device=device)
    bm = torch.tensor([t.bomb for t in trs], dtype=torch.long, device=device)
    cs = torch.tensor([t.cast for t in trs], dtype=torch.long, device=device)
    mm = torch.tensor([t.mask_move for t in trs], dtype=torch.float32, device=device)
    ma = torch.tensor([t.mask_aim for t in trs], dtype=torch.float32, device=device)
    mf = torch.tensor([t.mask_fire for t in trs], dtype=torch.float32, device=device)
    mbomb = torch.tensor([t.mask_bomb for t in trs], dtype=torch.float32, device=device)
    mcast = torch.tensor([t.mask_cast for t in trs], dtype=torch.float32, device=device)
    n = len(trs)
    mb = max(1, min(int(getattr(args, "minibatches", 1)), n // 2))
    entropy_coef = args.entropy if entropy is None else entropy
    load_rows = sorted(load_adv)

    def policy_terms(idx):
        out = net(feat[idx], ready[idx], extra[idx])
        move_lp, move_ent = head_logp(out["move"], mm[idx], mv[idx])
        aim_lp, aim_ent = head_logp(out["aim"], ma[idx], am[idx])
        fire_lp, fire_ent = head_logp(out["fire"], mf[idx], fr[idx])
        bomb_lp, bomb_ent = head_logp(out["bomb"], mbomb[idx], bm[idx])
        cast_lp, cast_ent = head_logp(out["cast"], mcast[idx], cs[idx])
        lp = {
            "move": move_lp,
            "shoot": aim_lp + fire_lp + bomb_lp,
            "ability": cast_lp,
        }
        ent = {
            "move": move_ent,
            "shoot": aim_ent + fire_ent + bomb_ent,
            "ability": cast_ent,
        }
        return out, lp, ent

    def joint(lp, idx):
        return lp["move"] + lp["shoot"] + lp["ability"] - (old["move"][idx] + old["shoot"][idx] + old["ability"][idx])

    full = torch.arange(n, device=device)
    diag = {}
    with torch.no_grad():
        out0, lp0, ent0 = policy_terms(full)
        evs = []
        for role in roles:
            var_r = float(ret[role].var())
            resid = float((ret[role] - out0[f"value_{role}"]).var())
            evs.append(1.0 - resid / var_r if var_r > 1e-12 else 0.0)
        diag["ev"] = sum(evs) / len(evs)
        diag["entropy"] = float(sum(ent0[role].mean() for role in roles))
    last = None
    nonfinite = 0
    steps = 0
    kl_stop = 0
    target_kl = float(getattr(args, "target_kl", 0.0) or 0.0)
    for _epoch in range(args.epochs):
        if kl_stop:
            break
        order = torch.randperm(n, device=device) if mb > 1 else full
        for idx in torch.chunk(order, mb):
            out, lp, ent = policy_terms(idx)
            log_r = joint(lp, idx)
            if target_kl > 0 and steps > 0:
                with torch.no_grad():
                    approx = float(((torch.exp(log_r) - 1.0) - log_r).mean())
                if approx > 1.5 * target_kl:
                    kl_stop = 1
                    break
            pi_loss = 0.0
            v_loss = 0.0
            ent_mean = 0.0
            for role in roles:
                ratio = torch.exp(lp[role] - old[role][idx])
                a = adv[role][idx]
                surr = ratio * a
                clipped = torch.clamp(ratio, 1.0 - args.clip, 1.0 + args.clip) * a
                pi_loss = pi_loss + (-torch.min(surr, clipped).mean())
                v_loss = v_loss + nn.functional.mse_loss(out[f"value_{role}"], ret[role][idx])
                ent_mean = ent_mean + ent[role].mean()
            loss = pi_loss + 0.5 * v_loss - entropy_coef * ent_mean
            load_terms = []
            if load_rows:
                picked = set(idx.tolist()) if mb > 1 else None
                for i in load_rows:
                    if picked is not None and i not in picked:
                        continue
                    t = trs[i]
                    lx = torch.tensor([t.loadout_feat], dtype=torch.float32, device=device)
                    lout = net(lx, torch.ones(1, device=device))
                    dist = Categorical(logits=lout["loadout"])
                    choice = torch.tensor([t.loadout_index], dtype=torch.long, device=device)
                    nlp = dist.log_prob(choice)
                    lratio = torch.exp(nlp - t.loadout_logp)
                    advantage = float(load_adv[i])
                    pick = -torch.min(
                        lratio * advantage, torch.clamp(lratio, 1.0 - args.clip, 1.0 + args.clip) * advantage
                    )
                    base = 0.5 * (lout["value_ability"].reshape(-1) - float(load_ret[i])) ** 2
                    load_terms.append(pick + base)
            if load_terms:
                loss = loss + torch.stack(load_terms).mean()
            opt.zero_grad()
            if not torch.isfinite(loss):
                nonfinite += 1
                continue
            loss.backward()
            gnorm = nn.utils.clip_grad_norm_(net.parameters(), 0.5)
            if not torch.isfinite(gnorm):
                opt.zero_grad()
                nonfinite += 1
                continue
            opt.step()
            steps += 1
            last = float(loss.detach().cpu())
            diag["v_loss"] = float(v_loss.detach())
            diag["pi_loss"] = float(pi_loss.detach())
            diag["gnorm"] = float(gnorm)
    if last is None:
        return {"skipped": 1, "nonfinite": nonfinite}
    with torch.no_grad():
        _out1, lp1, _ent1 = policy_terms(full)
        log_ratio = joint(lp1, full)
        diag["kl"] = float(((torch.exp(log_ratio) - 1.0) - log_ratio).mean())
        diag["clipfrac"] = float(((torch.exp(log_ratio) - 1.0).abs() > args.clip).float().mean())
    return {"loss": last, "n": n, "nonfinite": nonfinite, "steps": steps, "kl_stop": kl_stop, **diag}


def masked_kl(logits_p: torch.Tensor, logits_q: torch.Tensor, mask: torch.Tensor) -> torch.Tensor:
    """Row-wise KL(p ‖ q) over the legal actions of one head."""
    lp = torch.log_softmax(masked_logits(logits_p, mask), dim=-1)
    lq = torch.log_softmax(masked_logits(logits_q, mask), dim=-1)
    return (lp.exp() * (lp - lq)).sum(dim=-1)


def bc_beta_at(round_no: int, args) -> float:
    """TK-R1 β_t: ``--bc-kl0`` at round 1, linear to 0 at ``--bc-kl-rounds``. 0 without ``--bc-init``."""
    if not getattr(args, "bc_init", None):
        return 0.0
    beta0 = float(getattr(args, "bc_kl0", 0.0) or 0.0)
    span = max(int(getattr(args, "bc_kl_rounds", V812A_BC_KL_ROUNDS)), 1)
    frac = 1.0 - (max(int(round_no), 1) - 1) / span
    return beta0 * max(0.0, frac)


def ppo_update_parallel(
    net: ParallelNet,
    opt,
    trs: list[TR],
    args,
    device: str,
    entropy: float | None = None,
    bc_ref: ParallelNet | None = None,
    bc_beta: float = 0.0,
) -> dict:
    """Three PPO losses on the parallel trunks. One Adam step.

    Ability policy rows are the ones that sampled a cast. Cooldown rows and
    env-forced repair rows contribute 0 to that loss and to the joint KL.
    Ability value rows are the ones whose trunk ran. A cooldown stores value
    0 and is left out of the value loss so it does not dilute the mean.
    Move and shoot always train. Their forward reads the stored ability-on
    bit, not a cast logit.

    With ``bc_ref`` and ``bc_beta`` > 0 (TK-R1) the loss adds
    ``bc_beta · KL(π_θ ‖ π_BC)`` per trunk: move, the shoot heads, and the
    cast head on the rows that sampled a cast.
    """
    if len(trs) < 2:
        return {"skipped": 1}
    roles = ("move", "shoot", "ability")
    role_adv, role_ret, load_adv, load_ret = role_gae(trs, args)

    def _norm(advs: list[float]) -> torch.Tensor:
        adv_t = torch.tensor(advs, dtype=torch.float32, device=device)
        if float(adv_t.std()) > 1e-6:
            adv_t = (adv_t - adv_t.mean()) / (adv_t.std() + 1e-8)
        return adv_t

    adv = {role: _norm(role_adv[role]) for role in roles}
    ret = {role: torch.tensor(role_ret[role], dtype=torch.float32, device=device) for role in roles}
    feat = torch.tensor([t.feat for t in trs], dtype=torch.float32, device=device)
    ready = torch.tensor(
        [1.0 if t.mask_cast and len(t.mask_cast) > 1 and t.mask_cast[1] else 0.0 for t in trs],
        dtype=torch.float32,
        device=device,
    )
    aon = torch.tensor([t.ability_on for t in trs], dtype=torch.float32, device=device)
    apol = torch.tensor([1.0 if t.ability_policy else 0.0 for t in trs], dtype=torch.float32, device=device)
    aval = torch.tensor([1.0 if t.ability_value else 0.0 for t in trs], dtype=torch.float32, device=device)
    old = {
        role: torch.tensor([getattr(t, f"logp_{role}") for t in trs], dtype=torch.float32, device=device)
        for role in roles
    }
    mv = torch.tensor([t.move for t in trs], dtype=torch.long, device=device)
    am = torch.tensor([t.aim for t in trs], dtype=torch.long, device=device)
    fr = torch.tensor([t.fire for t in trs], dtype=torch.long, device=device)
    bm = torch.tensor([t.bomb for t in trs], dtype=torch.long, device=device)
    cs = torch.tensor([t.cast for t in trs], dtype=torch.long, device=device)
    mm = torch.tensor([t.mask_move for t in trs], dtype=torch.float32, device=device)
    ma = torch.tensor([t.mask_aim for t in trs], dtype=torch.float32, device=device)
    mf = torch.tensor([t.mask_fire for t in trs], dtype=torch.float32, device=device)
    mbomb = torch.tensor([t.mask_bomb for t in trs], dtype=torch.float32, device=device)
    mcast = torch.tensor([t.mask_cast for t in trs], dtype=torch.float32, device=device)
    n = len(trs)
    mb = max(1, min(int(getattr(args, "minibatches", 1)), n // 2))
    entropy_coef = args.entropy if entropy is None else entropy
    load_rows = sorted(load_adv)

    def policy_terms(idx):
        out = net(feat[idx], ready[idx], aon[idx])
        move_lp, move_ent = head_logp(out["move"], mm[idx], mv[idx])
        aim_lp, aim_ent = head_logp(out["aim"], ma[idx], am[idx])
        fire_lp, fire_ent = head_logp(out["fire"], mf[idx], fr[idx])
        bomb_lp, bomb_ent = head_logp(out["bomb"], mbomb[idx], bm[idx])
        pol = apol[idx]
        if float(pol.sum()) < 0.5:
            cast_lp = out["cast"].new_zeros(idx.shape[0])
            cast_ent = cast_lp
        else:
            cast_lp, cast_ent = head_logp(out["cast"], mcast[idx], cs[idx])
            zeros = torch.zeros_like(cast_lp)
            cast_lp = torch.where(pol > 0.5, cast_lp, zeros)
            cast_ent = torch.where(pol > 0.5, cast_ent, zeros)
            cast_lp = torch.where(torch.isfinite(cast_lp), cast_lp, zeros)
            cast_ent = torch.where(torch.isfinite(cast_ent), cast_ent, zeros)
        lp = {"move": move_lp, "shoot": aim_lp + fire_lp + bomb_lp, "ability": cast_lp}
        ent = {"move": move_ent, "shoot": aim_ent + fire_ent + bomb_ent, "ability": cast_ent}
        return out, lp, ent

    def joint(lp, idx):
        base = lp["move"] + lp["shoot"] - (old["move"][idx] + old["shoot"][idx])
        pol = apol[idx]
        ability = torch.where(pol > 0.5, lp["ability"] - old["ability"][idx], torch.zeros_like(lp["ability"]))
        return base + ability

    def masked_mean(values: torch.Tensor, mask: torch.Tensor) -> torch.Tensor:
        denom = mask.sum()
        if float(denom) < 0.5:
            return values.sum() * 0.0
        return (values * mask).sum() / denom

    use_bc = bc_ref is not None and float(bc_beta) > 0.0

    def bc_kl(out, idx) -> torch.Tensor:
        with torch.no_grad():
            ref = bc_ref(feat[idx], ready[idx], aon[idx])
        total = masked_kl(out["move"], ref["move"], mm[idx]).mean()
        for head, mask in (("aim", ma), ("fire", mf), ("bomb", mbomb)):
            total = total + masked_kl(out[head], ref[head], mask[idx]).mean()
        pol = apol[idx]
        if float(pol.sum()) >= 0.5:
            cast_kl = masked_kl(out["cast"], ref["cast"], mcast[idx])
            cast_kl = torch.where(torch.isfinite(cast_kl), cast_kl, torch.zeros_like(cast_kl))
            total = total + masked_mean(cast_kl, pol)
        return total

    full = torch.arange(n, device=device)
    diag = {}
    with torch.no_grad():
        out0, lp0, ent0 = policy_terms(full)
        evs = []
        for role in roles:
            if role == "ability":
                live = aval > 0.5
                if int(live.sum()) < 1:
                    evs.append(0.0)
                    continue
                target = ret[role][live]
                pred = out0["value_ability"][live]
            else:
                target = ret[role]
                pred = out0[f"value_{role}"]
            var_r = float(target.var()) if target.numel() > 1 else 0.0
            resid = float((target - pred).var()) if target.numel() > 1 else 0.0
            evs.append(1.0 - resid / var_r if var_r > 1e-12 else 0.0)
        diag["ev"] = sum(evs) / len(evs)
        diag["entropy"] = float(sum(ent0[role].mean() for role in ("move", "shoot")) + masked_mean(ent0["ability"], apol))
    last = None
    nonfinite = 0
    steps = 0
    kl_stop = 0
    target_kl = float(getattr(args, "target_kl", 0.0) or 0.0)
    for _epoch in range(args.epochs):
        if kl_stop:
            break
        order = torch.randperm(n, device=device) if mb > 1 else full
        for idx in torch.chunk(order, mb):
            out, lp, ent = policy_terms(idx)
            log_r = joint(lp, idx)
            if target_kl > 0 and steps > 0:
                with torch.no_grad():
                    approx = float(((torch.exp(log_r) - 1.0) - log_r).mean())
                if approx > 1.5 * target_kl:
                    kl_stop = 1
                    break
            pi_loss = lp["move"].sum() * 0.0
            v_loss = pi_loss
            ent_mean = pi_loss
            for role in roles:
                ratio = torch.exp(lp[role] - old[role][idx])
                a = adv[role][idx]
                chosen = torch.min(ratio * a, torch.clamp(ratio, 1.0 - args.clip, 1.0 + args.clip) * a)
                if role == "ability":
                    pi_loss = pi_loss + (-masked_mean(chosen, apol[idx]))
                    err = (out["value_ability"] - ret[role][idx]) ** 2
                    v_loss = v_loss + masked_mean(err, aval[idx])
                    ent_mean = ent_mean + masked_mean(ent[role], apol[idx])
                else:
                    pi_loss = pi_loss + (-chosen.mean())
                    v_loss = v_loss + nn.functional.mse_loss(out[f"value_{role}"], ret[role][idx])
                    ent_mean = ent_mean + ent[role].mean()
            loss = pi_loss + 0.5 * v_loss - entropy_coef * ent_mean
            if use_bc:
                kl_bc = bc_kl(out, idx)
                loss = loss + float(bc_beta) * kl_bc
                diag["bc_kl"] = float(kl_bc.detach())
                diag["bc_beta"] = float(bc_beta)
            load_terms = []
            if load_rows:
                picked = set(idx.tolist()) if mb > 1 else None
                for i in load_rows:
                    if picked is not None and i not in picked:
                        continue
                    t = trs[i]
                    lx = torch.tensor([t.loadout_feat], dtype=torch.float32, device=device)
                    lout = net(lx)
                    dist = Categorical(logits=lout["loadout"])
                    choice = torch.tensor([t.loadout_index], dtype=torch.long, device=device)
                    nlp = dist.log_prob(choice)
                    lratio = torch.exp(nlp - t.loadout_logp)
                    advantage = float(load_adv[i])
                    pick = -torch.min(
                        lratio * advantage, torch.clamp(lratio, 1.0 - args.clip, 1.0 + args.clip) * advantage
                    )
                    base = 0.5 * (lout["value_ability"].reshape(-1) - float(load_ret[i])) ** 2
                    load_terms.append(pick + base)
            if load_terms:
                loss = loss + torch.stack(load_terms).mean()
            opt.zero_grad()
            if not torch.isfinite(loss):
                nonfinite += 1
                continue
            loss.backward()
            gnorm = nn.utils.clip_grad_norm_(net.parameters(), 0.5)
            if not torch.isfinite(gnorm):
                opt.zero_grad()
                nonfinite += 1
                continue
            opt.step()
            steps += 1
            last = float(loss.detach().cpu())
            diag["v_loss"] = float(v_loss.detach())
            diag["pi_loss"] = float(pi_loss.detach())
            diag["gnorm"] = float(gnorm)
    if last is None:
        return {"skipped": 1, "nonfinite": nonfinite}
    with torch.no_grad():
        _out1, lp1, _ent1 = policy_terms(full)
        log_ratio = joint(lp1, full)
        diag["kl"] = float(((torch.exp(log_ratio) - 1.0) - log_ratio).mean())
        diag["clipfrac"] = float(((torch.exp(log_ratio) - 1.0).abs() > args.clip).float().mean())
    return {"loss": last, "n": n, "nonfinite": nonfinite, "steps": steps, "kl_stop": kl_stop, **diag}


def ppo_update(
    net: DecisionNet | SplitNet | ParallelNet,
    opt,
    trs: list[TR],
    args,
    device: str,
    entropy: float | None = None,
    bc_ref: ParallelNet | None = None,
    bc_beta: float = 0.0,
) -> dict:
    if isinstance(net, ParallelNet):
        return ppo_update_parallel(net, opt, trs, args, device, entropy, bc_ref=bc_ref, bc_beta=bc_beta)
    if isinstance(net, SplitNet):
        return ppo_update_split(net, opt, trs, args, device, entropy)
    if len(trs) < 2:
        return {"skipped": 1}
    advs, rets = gae(trs, args.lam, getattr(args, "value_scale", 1.0))
    adv_t = torch.tensor(advs, dtype=torch.float32, device=device)
    if float(adv_t.std()) > 1e-6:
        adv_t = (adv_t - adv_t.mean()) / (adv_t.std() + 1e-8)
    ret_t = torch.tensor(rets, dtype=torch.float32, device=device)
    feat = torch.tensor([t.feat for t in trs], dtype=torch.float32, device=device)
    old = torch.tensor([t.logp for t in trs], dtype=torch.float32, device=device)
    mv = torch.tensor([t.move for t in trs], dtype=torch.long, device=device)
    am = torch.tensor([t.aim for t in trs], dtype=torch.long, device=device)
    fr = torch.tensor([t.fire for t in trs], dtype=torch.long, device=device)
    ut = torch.tensor([t.util for t in trs], dtype=torch.long, device=device)
    mm = torch.tensor([t.mask_move for t in trs], dtype=torch.float32, device=device)
    ma = torch.tensor([t.mask_aim for t in trs], dtype=torch.float32, device=device)
    mf = torch.tensor([t.mask_fire for t in trs], dtype=torch.float32, device=device)
    mu = torch.tensor([t.mask_util for t in trs], dtype=torch.float32, device=device)
    n = len(trs)
    mb = max(1, min(int(getattr(args, "minibatches", 1)), n // 2))
    scale = getattr(args, "value_scale", 1.0)
    load_adv = loadout_advantages(trs, scale)
    load_rows = sorted(load_adv)
    load_ret = mc_returns(trs, scale) if load_rows else []
    entropy_coef = args.entropy if entropy is None else entropy

    def policy_terms(idx):
        out = net(feat[idx])
        lp = 0
        ent = 0
        for head, act, mask in (
            ("move", mv, mm),
            ("aim", am, ma),
            ("fire", fr, mf),
            ("util", ut, mu),
        ):
            hlp, hent = head_logp(out[head], mask[idx], act[idx])
            lp = lp + hlp
            ent = ent + hent
        return out, lp, ent

    full = torch.arange(n, device=device)
    diag = {}
    with torch.no_grad():
        out0, _lp0, ent0 = policy_terms(full)
        var_r = float(ret_t.var())
        resid = float((ret_t - out0["value"]).var())
        diag["ev"] = 1.0 - resid / var_r if var_r > 1e-12 else 0.0
        diag["entropy"] = float(ent0.mean())
    last = None
    nonfinite = 0
    steps = 0
    kl_stop = 0
    target_kl = float(getattr(args, "target_kl", 0.0) or 0.0)
    for _epoch in range(args.epochs):
        if kl_stop:
            break
        order = torch.randperm(n, device=device) if mb > 1 else full
        for idx in torch.chunk(order, mb):
            out, lp, ent = policy_terms(idx)
            log_r = lp - old[idx]
            if target_kl > 0 and steps > 0:
                with torch.no_grad():
                    approx = float(((torch.exp(log_r) - 1.0) - log_r).mean())
                if approx > 1.5 * target_kl:
                    kl_stop = 1
                    break
            ratio = torch.exp(log_r)
            a = adv_t[idx]
            surr = ratio * a
            clipped = torch.clamp(ratio, 1.0 - args.clip, 1.0 + args.clip) * a
            pi_loss = -torch.min(surr, clipped).mean()
            v_loss = nn.functional.mse_loss(out["value"], ret_t[idx])
            loss = pi_loss + 0.5 * v_loss - entropy_coef * ent.mean()
            load_terms = []
            if load_rows:
                picked = set(idx.tolist()) if mb > 1 else None
                for i in load_rows:
                    if picked is not None and i not in picked:
                        continue
                    t = trs[i]
                    lx = torch.tensor([t.loadout_feat], dtype=torch.float32, device=device)
                    lout = net(lx)
                    dist = Categorical(logits=lout["loadout"])
                    choice = torch.tensor([t.loadout_index], dtype=torch.long, device=device)
                    nlp = dist.log_prob(choice)
                    lratio = torch.exp(nlp - t.loadout_logp)
                    adv = float(load_adv[i])
                    pick = -torch.min(lratio * adv, torch.clamp(lratio, 1.0 - args.clip, 1.0 + args.clip) * adv)
                    # Fit the pre-choice baseline to the same return.
                    base = 0.5 * (lout["value"].reshape(-1) - float(load_ret[i])) ** 2
                    load_terms.append(pick + base)
            if load_terms:
                loss = loss + torch.stack(load_terms).mean()
            opt.zero_grad()
            if not torch.isfinite(loss):
                nonfinite += 1
                continue
            loss.backward()
            gnorm = nn.utils.clip_grad_norm_(net.parameters(), 0.5)
            if not torch.isfinite(gnorm):
                # A non-finite step would poison Adam's moments and the weights
                # for the rest of the run; drop it instead.
                opt.zero_grad()
                nonfinite += 1
                continue
            opt.step()
            steps += 1
            last = float(loss.detach().cpu())
            diag["v_loss"] = float(v_loss.detach())
            diag["pi_loss"] = float(pi_loss.detach())
            diag["gnorm"] = float(gnorm)
    if last is None:
        return {"skipped": 1, "nonfinite": nonfinite}
    with torch.no_grad():
        _out1, lp1, _ent1 = policy_terms(full)
        log_ratio = lp1 - old
        diag["kl"] = float(((torch.exp(log_ratio) - 1.0) - log_ratio).mean())
        diag["clipfrac"] = float(((torch.exp(log_ratio) - 1.0).abs() > args.clip).float().mean())
    return {"loss": last, "n": n, "nonfinite": nonfinite, "steps": steps, "kl_stop": kl_stop, **diag}


def format_v812a_counters(stats: list, losses: list[dict], league: League) -> str:
    """TK-O1, one line per logged round. Net seats only, summed over this round's matches.

    ``stars`` per net seat-match, the path re-baselines and the away-then-back
    pairs at d ≤ 11, the floor-hit ticks of the grass and ability-idle terms,
    the path pay, breaks and breaks with an enemy in sight, and the BC KL β.
    """
    seats = [row for st in stats for row in st.get("seats") or [] if league.is_net(int(row.get("bot", -1)))]
    teach = [row for st in stats for row in st.get("seats") or [] if not league.is_net(int(row.get("bot", -1)))]
    n = len(seats)
    if not n:
        return "  v812a-counters none"
    total = {"rebase": 0, "dither": 0, "grass_floor": 0, "ability_floor": 0}
    for row in seats:
        for key, value in (row.get("counters") or {}).items():
            total[key] = total.get(key, 0) + int(value)
    stars = sum(int(row.get("stars") or 0) for row in seats) / n
    path = sum(float((row.get("parts") or {}).get("move_path", 0.0)) for row in seats)
    breaks = sum(float((row.get("parts") or {}).get("shoot_break", 0.0)) for row in seats) / float(V812_SHOOT_BREAK)
    sight = sum(float((row.get("parts") or {}).get("shoot_break_sight", 0.0)) for row in seats) / float(V812_BREAK_SIGHT)
    teach_txt = "none"
    if teach:
        teach_txt = f"{sum(int(row.get('stars') or 0) for row in teach) / len(teach):.3f}"
    betas = [float(r["bc_beta"]) for r in losses if r and "bc_beta" in r]
    kls = [float(r["bc_kl"]) for r in losses if r and "bc_kl" in r]
    bc_txt = "off" if not betas else f"{sum(betas) / len(betas):.4f} kl={sum(kls) / len(kls):.4f}"
    return (
        f"  v812a-counters net_seats={n} stars/match={stars:.3f} teacher_stars/match={teach_txt} "
        f"rebase={total['rebase']} dither_d<=11={total['dither']} "
        f"grass_floor_ticks={total['grass_floor']} ability_floor_ticks={total['ability_floor']} "
        f"path_pay={path:+.3f} breaks={breaks:.0f} breaks_in_sight={sight:.0f} bc_beta={bc_txt}"
    )


def format_ppo_diag(losses: list[dict]) -> str:
    """One line: league mean / max of approx-KL, clip fraction, explained variance, value loss, grad norm.

    KL and clip fraction compare the policy after this round's update with
    the policy that collected the round, on every transition. A KL that stays
    near 0 means the rounds barely move the policy; above ~0.05 the clip is
    doing most of the work.
    """
    rows = [r for r in losses if r and "kl" in r]
    bad = sum(int(r.get("nonfinite") or 0) for r in losses if r)
    stopped = sum(int(r.get("kl_stop") or 0) for r in losses if r)
    if not rows:
        return f"  ppo-diag none  nonfinite={bad}"

    def stat(key: str) -> str:
        vals = [float(r[key]) for r in rows if key in r]
        if not vals:
            return "-"
        return f"{sum(vals) / len(vals):.4f}/{max(vals):.4f}"

    return (
        f"  ppo-diag mean/max  kl={stat('kl')} clipfrac={stat('clipfrac')} ev={stat('ev')} "
        f"v_loss={stat('v_loss')} gnorm={stat('gnorm')} H={stat('entropy')} "
        f"kl_stop={stopped} nonfinite={bad}"
    )


def reward_term_means(stats: list, n_nets: int | None = None) -> dict:
    """Mean undiscounted return per network seat this round, split by term."""
    limit = N_NETS if n_nets is None else n_nets
    rows = [row for st in stats for row in (st.get("seats") or []) if int(row.get("bot", limit)) < limit]
    if not rows:
        return {}
    n = len(rows)
    out = {k: sum(float((row.get("terms") or {}).get(k, 0.0)) for row in rows) / n for k in REWARD_TERMS}
    out["total"] = sum(out[k] for k in REWARD_TERMS)
    out["idle_windows"] = sum(int(row.get("idle_windows") or 0) for row in rows) / n
    for key in ("shots", "wasted_shots", "self_hits"):
        out[key] = sum(int(row.get(key) or 0) for row in rows) / n
    out["n"] = n
    return out


def format_reward_terms_doc(means: dict) -> str:
    if not means:
        return "Reward terms: none."
    parts = ", ".join(f"{k} {means[k]:+.2f}" for k in REWARD_TERMS)
    return (
        f"Reward terms, mean per network seat: {parts}, total {means['total']:+.2f}, "
        f"idle windows {means['idle_windows']:.1f}, shots {means.get('shots', 0.0):.1f}, "
        f"wasted {means.get('wasted_shots', 0.0):.1f}, self hits {means.get('self_hits', 0.0):.2f}."
    )


def format_reward_terms(stats: list, n_nets: int | None = None) -> str:
    """One line: mean return per net seat, by term. Shows whether a shaping term dominates."""
    means = reward_term_means(stats, n_nets)
    if not means:
        return "  reward-terms none"
    parts = " ".join(f"{k}={means[k]:+.2f}" for k in REWARD_TERMS)
    return (
        f"  reward-terms net-seat mean  {parts} total={means['total']:+.2f} "
        f"idle_windows={means['idle_windows']:.1f} shots={means['shots']:.1f} "
        f"wasted_shots={means['wasted_shots']:.1f} self_hits={means['self_hits']:.2f} n={means['n']}"
    )


# Per-seat log columns: (part, header). ``denied`` is star_denied, ``center`` the breadcrumb (star path under v8.5).
SEAT_REWARD_COLUMNS = (
    ("stars", "stars"),
    ("kills", "kills"),
    ("hp_lost", "hp_lost"),
    ("taken_out", "taken_out"),
    ("place", "place"),
    ("idle", "idle"),
    ("star_denied", "denied"),
    ("center", "center"),
    ("wasted", "wasted"),
    ("wall_fire", "wall"),
    ("move_wall", "move"),
    ("self_bomb", "bomb"),
    ("ability", "ability"),
    ("rank_move", "rank_m"),
    ("wave_move", "wave_m"),
    ("idle_move", "idle_m"),
    ("idle_shoot", "idle_s"),
    ("idle_ability", "idle_a"),
    ("active_move", "act_m"),
    ("active_shoot", "act_s"),
    ("active_ability", "act_a"),
    ("move_star", "mv_star"),
    ("move_life", "mv_life"),
    ("move_path", "mv_path"),
    ("move_unseen", "mv_hide"),
    ("move_repair", "mv_kit"),
    ("shoot_kill", "sh_kill"),
    ("shoot_hit", "sh_hit"),
    ("shoot_break", "sh_brk"),
    ("shoot_ricochet", "sh_rico"),
    ("grass_move", "grass"),
    ("move_invalid", "inv"),
    ("shoot_break_sight", "sh_see"),
)


def seat_reward_rows(stats: list) -> list[dict]:
    """Every seat of every match this round, nets and teachers, ordered by bot id."""
    rows = []
    for mi, st in enumerate(stats, start=1):
        for row in st.get("seats") or []:
            rows.append(dict(row, match=mi))
    rows.sort(key=lambda row: (int(row.get("bot", 0)), int(row.get("match", 0))))
    return rows


def format_seat_rewards(stats: list) -> str:
    """One header and one line per seat: that seat's return this round, by term, and the total.

    ``total`` is the seat's undiscounted reward for the match, the same
    number the PPO transitions of a net sum to at γ = 1.
    """
    rows = seat_reward_rows(stats)
    if not rows:
        return "  seat-reward none"
    widths = [max(8, len(head)) for _part, head in SEAT_REWARD_COLUMNS]
    head = " ".join(f"{h:>{w}}" for (_p, h), w in zip(SEAT_REWARD_COLUMNS, widths))
    lines = [f"  seat-reward bot {'who':<12} seat  P {head}    total"]
    for row in rows:
        parts = row.get("parts") or {}
        cells = " ".join(f"{float(parts.get(p, 0.0)):+{w}.2f}" for (p, _h), w in zip(SEAT_REWARD_COLUMNS, widths))
        lines.append(
            f"  seat-reward {int(row.get('bot', 0)):3d} {str(row.get('who') or bot_who(int(row.get('bot', 0)))):<14} "
            f"m{int(row.get('match', 0))}s{int(row.get('seat', 0))} P{int(row.get('place') or 0)} {cells} "
            f"{float(row.get('reward') or 0.0):+8.2f}"
        )
    return "\n".join(lines)


def summarize_eval(stats: list, league: League | None = None) -> dict:
    """Per-net held report. Place is tie-shared: a full tie is the mean of the places it covers."""
    league = league or V86
    teacher_ids = set(league.teachers)
    per = {
        i: {
            "place": [],
            "score": [],
            "kills": [],
            "vs_teacher_place": [],
            "vs_teacher_score": [],
            "vs_v5_v6_place": [],
            "vs_v5_v6_score": [],
        }
        for i in range(league.n_nets)
    }
    for st in stats:
        bots = st["bots"]
        has_teacher = any(b in teacher_ids for b in bots)
        has_v5_v6 = league.v5 in bots or league.v6 in bots
        places = st.get("shared_places") or st["places"]
        kills = {}
        for row in st.get("seats") or []:
            if isinstance(row, dict) and "seat" in row:
                kills[int(row["seat"])] = int(row.get("kills") or 0)
        for seat, bot in enumerate(bots):
            if not league.is_net(bot):
                continue
            per[bot]["place"].append(places[seat])
            per[bot]["score"].append(st["scores"][seat])
            per[bot]["kills"].append(kills.get(seat, 0))
            if has_teacher:
                per[bot]["vs_teacher_place"].append(places[seat])
                per[bot]["vs_teacher_score"].append(st["scores"][seat])
            if has_v5_v6:
                per[bot]["vs_v5_v6_place"].append(places[seat])
                per[bot]["vs_v5_v6_score"].append(st["scores"][seat])

    def avg(xs):
        return sum(xs) / len(xs) if xs else None

    def se(xs):
        if len(xs) < 2:
            return None
        mean = sum(xs) / len(xs)
        var = sum((x - mean) ** 2 for x in xs) / (len(xs) - 1)
        return math.sqrt(var / len(xs))

    report = {}
    for i in range(league.n_nets):
        report[str(i)] = {
            "loadout_lock": league.loadout_lock(i),
            "n": len(per[i]["place"]),
            "mean_place": avg(per[i]["place"]),
            "se_place": se(per[i]["place"]),
            "mean_score": avg(per[i]["score"]),
            "mean_kills": avg(per[i]["kills"]),
            "vs_teacher_n": len(per[i]["vs_teacher_place"]),
            "vs_teacher_mean_place": avg(per[i]["vs_teacher_place"]),
            "vs_teacher_mean_score": avg(per[i]["vs_teacher_score"]),
            "vs_v5_v6_n": len(per[i]["vs_v5_v6_place"]),
            "vs_v5_v6_mean_place": avg(per[i]["vs_v5_v6_place"]),
            "vs_v5_v6_mean_score": avg(per[i]["vs_v5_v6_score"]),
        }
    return report


def checkpoint_score(mean_place, mean_score, mean_kills) -> float:
    """Lower is better. Missing place sorts last. Missing kills count as zero."""
    if mean_place is None:
        return 99.0
    score = 0.0 if mean_score is None else float(mean_score)
    kills = 0.0 if mean_kills is None else float(mean_kills)
    return float(mean_place) - SCORE_WEIGHT * score - KILL_WEIGHT * kills


def pick_score(row: dict, z: float = 0.0) -> float | None:
    """``checkpoint_score + z·SE(place)``, the TK-M7 upper bound. z = 0 is the point reading.

    A row with no SE (fewer than two places) takes SE 0.5, a full place
    spread on a 0..3 scale, so a thin reading cannot win on luck.
    """
    place = row.get("mean_place")
    if place is None:
        return None
    base = checkpoint_score(float(place), row.get("mean_score"), row.get("mean_kills"))
    if z <= 0.0:
        return base
    spread = row.get("se_place")
    return base + float(z) * (0.5 if spread is None else float(spread))


def _row_key(row: dict, net_id: int, z: float = 0.0) -> tuple:
    place = row.get("mean_place")
    score = float(row.get("mean_score") or 0.0)
    kills = float(row.get("mean_kills") or 0.0)
    if place is None:
        return (99.0, 99.0, 0.0, 0.0, net_id)
    place_f = float(place)
    return (pick_score(row, z), place_f, -score, -kills, net_id)


def choose_best(report: dict, league: League | None = None, z: float = 0.0) -> int:
    league = league or V86
    return min(range(league.n_nets), key=lambda i: _row_key(report[str(i)], i, z))


def _fmt_score(score) -> str:
    value = float(score)
    if math.isfinite(value) and value == int(value):
        return str(int(value))
    return f"{value:.3f}"


def render_leaderboard(stats: list, losses: list[dict], n_nets: int | None = None) -> str:
    """Three matches, then one PPO-loss line. Place is shown 1-based (P1 is first).

    When the match recorded seats, each cell is
    ``bot/loadout Pplace score (kK sS LL dD)`` and the next line is the
    kill / death / suicide tally. ``FLAG`` means a death was neither a
    rival kill nor an own-bomb suicide.
    """
    lines = []
    for mi, st in enumerate(stats, start=1):
        recorded = st.get("seats") or []
        if recorded:
            lines.append(f"  m{mi}  " + board_line(recorded))
            lines.append(format_tally(mi, match_tally(recorded)))
            continue
        seats = []
        for bot, place, score, loadout in zip(st["bots"], st["places"], st["scores"], st["loadouts"]):
            seats.append(f"{int(bot)}/{loadout} P{int(place) + 1} {_fmt_score(score)}")
        lines.append(f"  m{mi}  " + " | ".join(seats))
    cells = []
    for i in range(N_NETS if n_nets is None else n_nets):
        info = losses[i] if i < len(losses) else {"skipped": 1}
        if not info or info.get("skipped") or "loss" not in info:
            cells.append(f"{i}:skip")
        else:
            cells.append(f"{i}:{float(info['loss']):.3f}")
    lines.append("  ppo  " + " ".join(cells))
    return "\n".join(lines)


def metric_key(report: dict, league: League | None = None, z: float = 0.0) -> tuple:
    """Lower is better. The last element is the net id and is not part of 'improved'.

    ``z`` > 0 (v8.12a) ranks on the upper bound ``checkpoint_score + z·SE``.
    """
    league = league or V86
    best = choose_best(report, league, z)
    return _row_key(report[str(best)], best, z)


def metric_improved(new_key: tuple, old_key: tuple | None) -> bool:
    if old_key is None:
        return True
    return tuple(new_key[:-1]) < tuple(old_key[:-1])


def frozen_vs_place(report: dict, net_id: int) -> float | None:
    row = report.get(str(net_id)) or {}
    value = row.get("vs_teacher_mean_place")
    if value is None:
        value = row.get("vs_v5_v6_mean_place")
    if value is None:
        return None
    return float(value)


def _net_meta(net_id: int, round_no: int, row: dict, rank: int, z: float = 0.0) -> dict:
    place = row.get("mean_place")
    score = row.get("mean_score")
    kills = row.get("mean_kills") or 0.0
    meta = {
        "net": net_id,
        "rank": rank,
        "round": round_no,
        "checkpoint_score": None if place is None else checkpoint_score(place, score, kills),
        "mean_place": place,
        "mean_score": score,
        "mean_kills": kills,
        "vs_teacher_mean_place": row.get("vs_teacher_mean_place"),
        "vs_v5_v6_mean_place": row.get("vs_v5_v6_mean_place"),
        "formula": FORMULA,
        "weights": f"net_{net_id:02d}/top{rank}.pt",
    }
    if z > 0.0:
        meta["n"] = row.get("n")
        meta["se_place"] = row.get("se_place")
        meta["pick_z"] = float(z)
        meta["pick_score"] = pick_score(row, z)
        meta["pick_formula"] = f"checkpoint_score + {float(z):g}*se_place"
    return meta


def _slot_key(meta: dict) -> tuple:
    return (
        float(meta.get("pick_score", meta["checkpoint_score"])),
        float(meta["mean_place"]),
        -float(meta.get("mean_score") or 0.0),
        -float(meta.get("mean_kills") or 0.0),
        int(meta["round"]),
        int(meta["net"]),
    )


def _read_net_slot(directory: Path, rank: int):
    pt = directory / f"top{rank}.pt"
    js = directory / f"top{rank}.json"
    if not pt.exists() or not js.exists():
        return None
    meta = json.loads(js.read_text())
    state = torch.load(pt, map_location="cpu", weights_only=True)
    return state, meta


def save_net_tops(nets, out: Path, round_no: int, report: dict, z: float = 0.0) -> dict:
    """Keep each net's own best 3 weight files. One file is one net, not a league pack.

    ``checkpoints/net_XX/top1.pt`` is that net's best held round. top2 and top3
    follow. ``checkpoints/tip.json`` names the single top1 that ``best.js`` loads.
    """
    root = out / "checkpoints"
    root.mkdir(parents=True, exist_ok=True)
    index = []
    for i, net in enumerate(nets):
        row = report.get(str(i)) or {}
        if row.get("mean_place") is None:
            continue
        directory = root / f"net_{i:02d}"
        directory.mkdir(parents=True, exist_ok=True)
        held = []
        for rank in range(1, TOP_K + 1):
            slot = _read_net_slot(directory, rank)
            if slot is None:
                continue
            _state, meta = slot
            if int(meta.get("round", -1)) == int(round_no):
                continue
            held.append(slot)
        state = {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
        held.append((state, _net_meta(i, round_no, row, 1, z)))
        held.sort(key=lambda item: _slot_key(item[1]))
        kept = held[:TOP_K]
        for rank in range(1, TOP_K + 1):
            for path in (directory / f"top{rank}.pt", directory / f"top{rank}.json"):
                if path.exists():
                    path.unlink()
        for rank, (state, meta) in enumerate(kept, start=1):
            meta = dict(meta)
            meta["rank"] = rank
            meta["weights"] = f"net_{i:02d}/top{rank}.pt"
            torch.save(state, directory / f"top{rank}.pt")
            (directory / f"top{rank}.json").write_text(json.dumps(meta, indent=2) + "\n")
            index.append(meta)
    tops = [meta for meta in index if meta["rank"] == 1]
    tip = min(tops, key=_slot_key) if tops else None
    if tip:
        payload = dict(tip)
        payload["note"] = (
            "best.js loads this one file. top1/top2/top3 under each net_XX directory "
            "are that net's weights only."
        )
        (root / "tip.json").write_text(json.dumps(payload, indent=2) + "\n")
    (root / "nets_index.json").write_text(json.dumps(index, indent=2) + "\n")
    return tip or {}


def fresh_rescore_tip(nets, pool, args, device: str, out: Path, round_no: int, league: League) -> dict | None:
    """TK-M7. When this reading wrote a new ``tip.json``, replay the pick on fresh seeds.

    The fresh held league has the same size as the selection one (40
    matches per net on v8.12a) and seeds moved by
    ``V812A_FRESH_SEED_OFFSET + round``, so none of its matches is a
    selection match. ``tip.json`` and the pick's ``topK.json`` keep both
    readings: ``selection`` and ``fresh``, with ``drift`` = fresh − selection
    checkpoint score. A tip from an earlier round already has its reading
    and is not replayed.
    """
    root = out / "checkpoints"
    tip_path = root / "tip.json"
    if not tip_path.exists():
        return None
    tip = json.loads(tip_path.read_text())
    if int(tip.get("round", -1)) != int(round_no) or "fresh" in tip:
        return None
    net_id = int(tip["net"])
    offset = int(V812A_FRESH_SEED_OFFSET) + int(round_no)
    report = held_league(
        nets, pool, args, device, prefix=f"held round {round_no} fresh", league=league, seed_offset=offset
    )
    row = report.get(str(net_id)) or {}
    z = float(getattr(args, "pick_z", 0.0) or 0.0)
    fresh_cs = pick_score(row)
    fresh = {
        "seed_offset": offset,
        "n": row.get("n"),
        "mean_place": row.get("mean_place"),
        "se_place": row.get("se_place"),
        "mean_score": row.get("mean_score"),
        "mean_kills": row.get("mean_kills"),
        "checkpoint_score": fresh_cs,
        "pick_score": pick_score(row, z),
        "drift": None if fresh_cs is None else float(fresh_cs) - float(tip["checkpoint_score"]),
    }
    selection = {k: tip.get(k) for k in ("checkpoint_score", "pick_score", "mean_place", "se_place", "n")}
    tip["selection"] = selection
    tip["fresh"] = fresh
    tip_path.write_text(json.dumps(tip, indent=2) + "\n")
    directory = root / f"net_{net_id:02d}"
    for rank in range(1, TOP_K + 1):
        js = directory / f"top{rank}.json"
        if not js.exists():
            continue
        meta = json.loads(js.read_text())
        if int(meta.get("round", -1)) == int(round_no):
            meta["selection"] = selection
            meta["fresh"] = fresh
            js.write_text(json.dumps(meta, indent=2) + "\n")
    return fresh


def save_checkpoint(nets, out: Path, round_no: int, report: dict, z: float = 0.0) -> Path:
    """Update each net's individual top-3 and return the tip net's top1 file."""
    tip = save_net_tops(nets, out, round_no, report, z)
    if not tip:
        return out / "checkpoints"
    return out / "checkpoints" / tip["weights"]


def _write_nets(nets, dest: Path, meta: dict) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for i, net in enumerate(nets):
        torch.save(net.state_dict(), dest / f"net_{i:02d}.pt")
    (dest / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")


def save_last(
    nets, out: Path, round_no: int, report: dict | None, league: League | None = None, z: float = 0.0
) -> Path:
    """Overwrite checkpoints/last with the current weights, one file per net.

    This is the latest training moment, not a ranked set and not the tip.
    """
    dest = out / "checkpoints" / "last"
    meta = {"round": round_no, "kind": "last", "best_net": None}
    if report:
        key = metric_key(report, league, z)
        row = report.get(str(key[-1])) or {}
        meta.update(
            {
                "best_net": key[-1],
                "checkpoint_score": None if key[0] >= 99 else pick_score(row),
                "mean_place": row.get("mean_place"),
                "mean_score": row.get("mean_score"),
                "mean_kills": row.get("mean_kills"),
                "formula": FORMULA,
            }
        )
        if z > 0.0 and key[0] < 99:
            meta.update({"pick_score": key[0], "pick_z": float(z), "se_place": row.get("se_place")})
    _write_nets(nets, dest, meta)
    return dest


def stage_final_dir(out: Path, stage: str) -> Path:
    """Directory of one stage's finals. Later stages use a different directory."""
    name = str(stage)
    if name not in ("A", "B", "C"):
        raise ValueError(f"stage must be A, B, or C, got {stage!r}")
    return out / "checkpoints" / f"stage{name}"


def save_stage_final(nets, opts, out: Path, stage: str, round_no: int, meta: dict | None = None) -> Path:
    """Write every bot's weights and Adam state at the end of one stage.

    Files land in ``checkpoints/stageA`` (or B, or C): ``net_XX.pt``,
    ``opt_XX.pt``, and ``meta.json``. The write does not open another
    stage's directory, so a later stage cannot replace an earlier final.
    ``net_XX.pt`` is a state dict, the same kind of file as
    ``checkpoints/last/net_XX.pt``, so it can be loaded and exported.
    ``opt_XX.pt`` is that net's Adam state, so a later resume can keep
    the moments. This function does not rebuild the optimizer.
    """
    dest = stage_final_dir(out, stage)
    dest.mkdir(parents=True, exist_ok=True)
    body = dict(meta or {})
    body.update({"stage": str(stage), "round": int(round_no), "kind": "stage_final", "n_nets": len(nets)})
    hashes = []
    for i, net in enumerate(nets):
        state = {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
        torch.save(state, dest / f"net_{i:02d}.pt")
        hashes.append(weights_sha256(net))
        if opts is not None:
            torch.save(opts[i].state_dict(), dest / f"opt_{i:02d}.pt")
    body["sha256"] = hashes
    body["weights"] = [f"net_{i:02d}.pt" for i in range(len(nets))]
    body["optimizers"] = [f"opt_{i:02d}.pt" for i in range(len(nets))] if opts is not None else []
    body["note"] = (
        f"Stage {stage} final. net_XX.pt is that bot's weights. opt_XX.pt is its Adam state. "
        "Loading these does not touch stageA, stageB, or stageC other than this directory."
    )
    (dest / "meta.json").write_text(json.dumps(body, indent=2) + "\n")
    return dest


def load_stage_final(nets, out: Path, stage: str, device: str = "cpu", opts=None) -> dict:
    """Load one stage's per-bot weights. Pass ``opts`` to restore Adam too."""
    dest = stage_final_dir(out, stage)
    meta_path = dest / "meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    for i, net in enumerate(nets):
        load_net_file(net, dest / f"net_{i:02d}.pt", device)
        if opts is not None:
            state = torch.load(dest / f"opt_{i:02d}.pt", map_location=device, weights_only=True)
            opts[i].load_state_dict(state)
    return meta


def load_net_file(net, path: Path, device: str) -> None:
    state = torch.load(path, map_location=device, weights_only=True)
    net.load_state_dict(state)


def load_checkpoint(nets, out: Path, device: str) -> dict:
    """Load each net from its own ``checkpoints/net_XX/top1.pt``. Returns tip.json."""
    root = out / "checkpoints" if (out / "checkpoints").is_dir() else out
    tip_path = root / "tip.json"
    tip = json.loads(tip_path.read_text()) if tip_path.exists() else {}
    for i, net in enumerate(nets):
        pt = root / f"net_{i:02d}" / "top1.pt"
        if pt.exists():
            load_net_file(net, pt, device)
    return tip


def scripted_plans(args, league: League | None = None, seed_offset: int = 0) -> list[tuple[list[int], int]]:
    """Recorded match and match-seed for each v5/v6 scripted table.

    These tables are held-league probes. They are not training tables.
    A full run plays ``[i % n_nets, v5, v6, (i+1) % n_nets]``. Smoke's
    single default table is ``[0, v5, v6, 4]``. Edge and hunter are not
    in these tables. v8.6 ids are 14 and 15; v8.5 ids are 10 and 11.
    v8.8 early ids are 10 and 11 as well, on the four-net roster.
    """
    if league is None:
        if getattr(args, "curriculum", None) == "v88":
            league = V88_EARLY
        elif getattr(args, "curriculum", None) == "v89":
            league = V89_EARLY
        elif getattr(args, "curriculum", None) == "v810":
            league = V810_EARLY
        elif getattr(args, "curriculum", None) == "v811":
            league = V811_EARLY
        elif getattr(args, "curriculum", None) == "v812":
            league = V812A if getattr(args, "v812a", False) else V812_EARLY
        else:
            league = league_of(getattr(args, "league", "v86"))
    n = max(0, int(args.scripted_tables))
    base = args.seed + 5000 + int(seed_offset)
    if args.smoke and n == 1 and league.name not in ("v88", "v89", "v810", "v811", "v812", "v812a"):
        return [([0, league.v5, league.v6, 4], base)]
    plans = []
    for i in range(n):
        seat = i % league.n_nets
        if league.name == "v812a":
            plans.append(([seat, league.v7, league.v5, league.v6], base + i))
            continue
        other = (seat + 1) % league.n_nets
        plans.append(([seat, league.v5, league.v6, other], base + i))
    return plans


def held_league(
    nets, pool, args, device: str, prefix: str = "", league: League | None = None, seed_offset: int = 0
) -> dict:
    """Greedy league plus scripted tables against v5 and v6.

    v8.6 greedy rounds are the skill tables, with no teacher. v8.5 greedy
    rounds shuffle teachers in with the nets. The scripted v5/v6 tables
    are probes in both leagues. A fresh ``Random(seed + 10007)`` is built
    on every call so successive checks see the same matches.

    v8.12a: the greedy rounds are the four nets, and the scripted tables
    are ``[net, v7, v5, v6]``, round-robin over the nets. ``seed_offset``
    moves both seed sets; the TK-M7 fresh re-score passes a new offset so
    its matches are not the selection matches.
    """
    league = league or league_of(getattr(args, "league", "v86"))
    head = f"{prefix} " if prefix else ""
    held = random.Random(args.seed + 10007 + int(seed_offset))
    eval_stats = []
    n_eval = args.eval_rounds
    for i in range(n_eval):
        log(f"{head}eval round {i + 1}/{n_eval} start")
        t0 = time.perf_counter()
        if league.name == "v812a":
            _name, groups = "quad", [list(range(league.n_nets))]
        elif league.name == "v812":
            _name, groups = v812_seating(i + 1, league)
        elif league.name in ("v810", "v811"):
            _name, groups = v810_seating(i + 1, league)
        elif league.name in ("v88", "v89"):
            _name, groups = v88_seating(held, league)
        else:
            _name, groups = pick_seating("full", held, 1.0, league=league, farmers=0, round_no=i + 1)
        _traj, stats = play_round(
            nets, pool, held, args, device, greedy=True, groups=groups, league=league
        )
        eval_stats.extend(stats)
        log(f"{head}eval round {i + 1}/{n_eval} end  {time.perf_counter() - t0:.2f}s")
    plans = scripted_plans(args, league, seed_offset)
    n_script = len(plans)
    for i, (bots, seed) in enumerate(plans):
        log(f"{head}scripted table {i + 1}/{n_script} start")
        t0 = time.perf_counter()
        # Only the scripted table is recorded, so only it is simulated. Its
        # seed is the first draw of Random(seed), as under forced_order.
        _traj, stats = play_round(
            nets, pool, random.Random(seed), args, device, greedy=True, groups=[list(bots)], league=league
        )
        eval_stats.extend(stats[:1])
        log(f"{head}scripted table {i + 1}/{n_script} end  {time.perf_counter() - t0:.2f}s")
    return summarize_eval(eval_stats, league)


def export_all(
    nets,
    report,
    out: Path,
    device: str,
    best_net: int | None = None,
    fire_guard: bool = False,
    engine: str = "platform",
    league: League | None = None,
) -> dict:
    league = league or V86
    out.mkdir(parents=True, exist_ok=True)
    hashes = {}
    chosen = {}
    n = len(nets)
    for i, net in enumerate(nets):
        log(f"export net {i + 1}/{n} start")
        skill = league.skills[i] if i < len(league.skills) else None
        if skill is not None:
            loadout = skill
        else:
            # Bake the greedy loadout on a zeroed vector of the right width
            # so a free net still emits one legal string. Eval frequency wins
            # when we have it; otherwise the loadout head on a zero feature.
            feat = [0.0] * feature_dim()
            loadout = LOADOUTS[greedy_loadout(net, feat, device)]
        chosen[str(i)] = loadout
        write_module(out / f"net_{i:02d}.js", net, loadout, fire_guard=fire_guard, engine=engine)
        hashes[str(i)] = weights_sha256(net)
        (out / f"net_{i:02d}.weights.json").write_text(
            json.dumps({"loadout": loadout, "sha256": hashes[str(i)], "state": export_state(net)})
        )
        log(f"export net {i + 1}/{n} end")
    if best_net is None:
        best = choose_best(report, league) if report else 0
    else:
        best = int(best_net)
    best_src = (out / f"net_{best:02d}.js").read_text()
    (out / "best.js").write_text(best_src)
    return {"best": best, "loadouts": chosen, "sha256": hashes}


def curriculum_label(args) -> str:
    """``v812a`` for the amended sheet (internally the v812 blocks), else ``--curriculum``."""
    if getattr(args, "v812a", False):
        return "v812a"
    return str(args.curriculum)


def _curriculum_detail(args) -> str:
    """The reward-sheet tail of the banner line. Empty for v8.6 and v8.7."""
    if args.curriculum == "v812" and getattr(args, "v812a", False):
        return (
            f" parallel=on ability_on=348 sheet=v812a "
            f"path=phi(d')-phi(d) phi=-int_0^d a0*exp({V812_PATH_GAMMA:g}*(1-x/{V812_PATH_D_MAX})) "
            f"rebase=key_change idle=not_new_best "
            f"path_warm_a0={V812_PATH_ALPHA0_WARM:g}->{V812_PATH_ALPHA0:g} beta0=unused "
            f"grass_floor={V812A_GRASS_FLOOR:g} ability_idle_floor={V812A_ABILITY_IDLE_FLOOR:g} "
            f"move_star={V812_MOVE_STAR:g} active_star={V812_ACTIVE_STAR:g} "
            f"move_share=+{V812_MOVE_STAR_SHARE:g}/star+{V812_MOVE_KILL_SHARE:g}/kill "
            f"active={V812_ACTIVE_BASE:g}+{V812_ACTIVE_STAR:g}/star+{V812_ACTIVE_KILL:g}/kill "
            f"shoot_break={V812_SHOOT_BREAK:g} break_sight={V812_BREAK_SIGHT:g} "
            f"teachers=v5,v6,v7 seating=odd-4of7+late-4of7 pick_z={args.pick_z:g} fresh_rescore=on "
            f"bc_init={args.bc_init or 'none'} bc_kl0={args.bc_kl0:g} bc_kl_rounds={args.bc_kl_rounds} "
            f"v812_rounds={V812_ROUNDS} warm={V812_WARM_ROUNDS} nets={V812_NETS_ROUNDS} late={V812_LATE_ROUNDS} "
            f"rewarm_every={V812_REWARM_EVERY}"
        )
    if args.curriculum == "v812":
        return (
            f" parallel=on ability_on=348 "
            f"path=a0*{V812_PATH_ALPHA0:g}*exp({V812_PATH_GAMMA:g}*(1-u))"
            f"/b0*{V812_PATH_BETA0:g}*exp({V812_PATH_GAMMA:g}*u)"
            f" d_max={V812_PATH_D_MAX} cap=off "
            f"path_warm_a0={V812_PATH_ALPHA0_WARM:g}/{V812_PATH_BETA0_WARM:g} "
            f"move_star={V812_MOVE_STAR:g} active_star={V812_ACTIVE_STAR:g} "
            f"move_share=+{V812_MOVE_STAR_SHARE:g}/star+{V812_MOVE_KILL_SHARE:g}/kill "
            f"active={V812_ACTIVE_BASE:g}+{V812_ACTIVE_STAR:g}/star+{V812_ACTIVE_KILL:g}/kill "
            f"shoot_break={V812_SHOOT_BREAK:g} break_sight={V812_BREAK_SIGHT:g} "
            f"v812_rounds={V812_ROUNDS} warm={V812_WARM_ROUNDS} nets={V812_NETS_ROUNDS} late={V812_LATE_ROUNDS} "
            f"rewarm_every={V812_REWARM_EVERY}"
        )
    if args.curriculum == "v811":
        return (
            f" parallel=on ability_on=348 "
            f"path=+{V811_PATH_CLOSER:.4f}/-{V811_PATH_FARTHER:.4f} cap=off "
            f"idle_ability={V811_ABILITY_IDLE_COEF:g}*exp(t/{V811_ABILITY_IDLE_TAU:g}) "
            f"active={V811_ACTIVE_BASE:g}+{V811_ACTIVE_STAR:g}/star+{V811_ACTIVE_KILL:g}/kill "
            f"move_share=+{V811_MOVE_STAR_SHARE:g}/star+{V811_MOVE_KILL_SHARE:g}/kill "
            f"move_star={V811_MOVE_STAR:g} tick_idle={V811_TICK_IDLE:g} wave={V811_WAVE:g} "
            f"shoot_kill={V811_SHOOT_KILL:g} shoot_hit={V811_SHOOT_HIT:g} shoot_break={V811_SHOOT_BREAK:g} "
            f"v811_rounds={V811_ROUNDS} warm={V811_WARM_ROUNDS} nets={V811_NETS_ROUNDS} late={V811_LATE_ROUNDS}"
        )
    if args.curriculum == "v89":
        return (
            f" split=on rank={V89_RANK_TABLE} wave={V89_WAVE:g} "
            f"idle={V89_ABILITY_IDLE_COEF:g}*exp(t/{V89_ABILITY_IDLE_TAU:g}) "
            f"active_star={V89_ACTIVE_STAR:g} active_hit={V89_ACTIVE_HIT:g} active_kill={V89_ACTIVE_KILL:g} "
            f"move_star={V89_MOVE_STAR:g} life={V89_LIFE_LOSS:g} "
            f"path=+{V89_PATH_CLOSER:g}/-{V89_PATH_FARTHER:g} cap=±{V89_PATH_WAVE_CAP:g}/wave "
            f"rank_book=move wave_book=move "
            f"unseen={V89_UNSEEN_ENTER:g}/{V89_UNSEEN_CANCEL:g} "
            f"repair_base={V89_REPAIR_BASE:g} shoot_kill={V89_SHOOT_KILL:g} "
            f"shoot_hit={V89_SHOOT_HIT:g} shoot_break={V89_SHOOT_BREAK:g} ricochet={V89_RICOCHET:g} "
            f"v89_rounds={V89_ROUNDS} early={V89_EARLY_ROUNDS} late={V89_LATE_ROUNDS}"
        )
    if args.curriculum == "v810":
        return (
            f" split=on rank={V89_RANK_TABLE} wave={V89_WAVE:g} "
            f"idle={V89_ABILITY_IDLE_COEF:g}*exp(t/{V89_ABILITY_IDLE_TAU:g}) "
            f"active_star={V89_ACTIVE_STAR:g} active_hit={V89_ACTIVE_HIT:g} active_kill={V89_ACTIVE_KILL:g} "
            f"move_star={V89_MOVE_STAR:g} life={V89_LIFE_LOSS:g} "
            f"path_warm=+{V810_PATH_CLOSER_WARM:g}/-{V810_PATH_FARTHER_WARM:g}"
            f"→+{V89_PATH_CLOSER:g}/-{V89_PATH_FARTHER:g} cap=±{V89_PATH_WAVE_CAP:g}/wave "
            f"rank_book=move wave_book=move "
            f"warm_lr={V810_WARM_LR:.3e} warm_lr_end={V810_WARM_LR_END:.3e} "
            f"v810_rounds={V810_ROUNDS} warm={V810_WARM_ROUNDS} nets={V810_NETS_ROUNDS} late={V810_LATE_ROUNDS}"
        )
    if args.curriculum == "v88":
        return (
            f" ability_scale=on idle_star_present={IDLE_STAR_PRESENT:g} "
            f"idle_no_star={IDLE_NO_STAR:g} useless_wall_fire={USELESS_WALL_FIRE:g} "
            f"useless_move_wall={USELESS_MOVE_WALL:g} useless_self_bomb={USELESS_SELF_BOMB:g} "
            f"ability_success={ABILITY_SUCCESS:g} ability_waste={ABILITY_WASTE:g} "
            f"ability_horizon={ABILITY_HORIZON} skill_once=on "
            f"v88_rounds={V88_ROUNDS} warm={V88_WARM_ROUNDS} real={V88_REAL_ROUNDS} late={V88_LATE_ROUNDS}"
        )
    return ""


def main(argv: list[str] | None = None) -> dict:
    args = parse_args(argv)
    apply_defaults(args)
    log_path = resolve_train_log(args)
    args.log_file = str(log_path)
    start_train_log(log_path)
    if args.curriculum == "v812" and args.v812a:
        log("======== VERSION tank-v8.12a ========")
    elif args.curriculum == "v812":
        log("======== VERSION tank-v8.12 ========")
    elif args.curriculum == "v811":
        log("======== VERSION tank-v8.11 ========")
    elif args.curriculum == "v810":
        log("======== VERSION tank-v8.10 ========")
    else:
        log("======== VERSION tank-v8.9 ========")
    started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    log(f"log file {log_path} timezone=UTC started={started}")
    device = pick_device(args.device)
    random.seed(args.seed)
    torch.manual_seed(args.seed)
    dim = feature_dim()
    assert dim == len(feature_names())
    if args.curriculum == "v812" and args.v812a:
        league = V812A
        cut = "v8.12a"
    elif args.curriculum == "v812":
        league = V812_EARLY
        cut = "v8.12"
    elif args.curriculum == "v811":
        league = V811_EARLY
        cut = "v8.11"
    elif args.curriculum == "v810":
        league = V810_EARLY
        cut = "v8.10"
    elif args.curriculum == "v89":
        league = V89_EARLY
        cut = "v8.9"
    elif args.curriculum == "v88":
        league = V88_EARLY
        cut = "v8.8"
    else:
        league = league_of(args.league)
        if is_stage_curriculum(args.curriculum):
            cut = "v8.7"
        elif league.name == "v86":
            cut = "v8.6"
        else:
            cut = "v8.5"
    if args.curriculum in ("v811", "v812"):
        nets = [ParallelNet(dim).to(device) for _ in range(league.n_nets)]
    elif args.curriculum in ("v89", "v810"):
        nets = [SplitNet(dim).to(device) for _ in range(league.n_nets)]
    else:
        nets = [DecisionNet(dim, args.hidden).to(device) for _ in range(league.n_nets)]
    bc_ref = None
    if args.bc_init:
        bc_state = torch.load(args.bc_init, map_location=device, weights_only=True)
        for net in nets:
            net.load_state_dict(bc_state)
        bc_ref = ParallelNet(dim).to(device)
        bc_ref.load_state_dict(bc_state)
        bc_ref.eval()
        for param in bc_ref.parameters():
            param.requires_grad_(False)
        log(f"bc-init {args.bc_init} sha256={weights_sha256(bc_ref)[:16]} into {len(nets)} nets")
    opts = [torch.optim.Adam(net.parameters(), lr=args.lr) for net in nets]
    pool = None if args.skip_frozen else FrozenPool(league)
    rng = random.Random(args.seed)
    log(
        f"tank {cut} seed={args.seed} device={device} reward={args.reward} "
        f"engine={args.engine} map={args.map} shell_rules={args.shell_rules} "
        f"fire_guard={'on' if args.fire_guard else 'off'} wasted_shot={args.wasted_shot:g} "
        f"league={league.name} farmers={args.farmers} "
        f"star_warmup={args.star_warmup} rounds={args.rounds} ticks={args.ticks} hidden={hidden_text(args.hidden)} "
        f"features={dim} smoke={args.smoke} early_stop=off eval_every={args.eval_every} "
        f"eval_rounds={args.eval_rounds} scripted_tables={args.scripted_tables} "
        f"lr={args.lr:.3e} lr_end={args.lr_end:.3e} warmup={args.warmup} "
        f"entropy={args.entropy:.4f} entropy_end={args.entropy_end:.4f} "
        f"star_warmup_coef={args.star_warmup_coef:g} star_warmup_wave={args.star_warmup_wave} "
        f"star_warmup_center={args.star_warmup_center:g} breadcrumb={args.breadcrumb} "
        f"breadcrumb_full={args.breadcrumb_full:g} place_key={args.place_key} "
        f"sample_every={sample_cadence_text(args.sample_every)} "
        f"idle_penalty={args.idle_penalty:g} star_denied={args.star_denied:g} "
        f"forfeit_rate={args.forfeit_rate:g} forfeit_ema={args.forfeit_ema:g} bridge={args.bridge} "
        f"curriculum={curriculum_label(args)} stage_rounds={','.join(str(n) for n in args.stage_rounds)} "
        f"stage_rewarm={args.stage_rewarm} "
        f"value_scale={args.value_scale:g} "
        f"minibatches={args.minibatches} target_kl={args.target_kl:g}"
        + _curriculum_detail(args)
    )
    if league.name in ("v86", "v88", "v89", "v810", "v811", "v812", "v812a"):
        log("skill-map " + " ".join(f"{i}={skill}" for i, skill in enumerate(league.skills)))
    train_t0 = time.perf_counter()
    try:
        rounds_ran = 0
        warmup_ran = 0
        stop_reason = "rounds"
        best_key = None
        best_round = None
        last_round = None
        out = Path(args.out)
        phases = []
        if args.star_warmup > 0:
            phases.append(("warm", args.star_warmup))
        phases.append(("full", args.rounds))
        rank = args.reward == "rank"
        forfeit_rate = float(args.forfeit_rate)
        stage_finals: dict[str, str] = {}
        # The same Adam objects for the whole run. A stage boundary only
        # writes a new learning rate into param_groups. It does not build
        # a new optimizer, so the moments survive the re-warm.
        for phase, cap in phases:
            for step in range(cap):
                phase_round = step + 1
                round_log.enabled = log_this_round(phase_round, cap)
                if args.curriculum in ("v810", "v811", "v812"):
                    if args.curriculum == "v812":
                        setting = v812_round_settings(phase_round, args)
                        late_league = V812A if args.v812a else V812_LATE
                    elif args.curriculum == "v811":
                        setting = v811_round_settings(phase_round, args)
                        late_league = V811_LATE
                    else:
                        setting = v810_round_settings(phase_round, args)
                        late_league = V810_LATE
                    if setting["block"] == "late" and league is not late_league:
                        league = late_league
                        log(
                            f"late pool at round {phase_round}  "
                            "v5+v6+4 nets  edge-cleaner and kill-focus out  one match"
                        )
                    rounds_ran = phase_round
                    if setting["block"] == "warm":
                        warmup_ran = phase_round
                    lr_now = float(setting["lr"])
                    ent_now = float(setting["entropy"])
                    label = f"round {phase_round}/{cap}"
                elif args.curriculum == "v89":
                    setting = v89_round_settings(phase_round, args)
                    if setting["copy"] and len(nets) == V89_N_EARLY:
                        true_copy_nets(nets, opts, dim, args.hidden, device)
                        league = V89_LATE
                        log(
                            f"true-copy 4→8 at round {phase_round}  "
                            f"separate Adam  skills={','.join(league.skills)}"
                        )
                    rounds_ran = phase_round
                    lr_now = float(setting["lr"])
                    ent_now = float(setting["entropy"])
                    label = f"round {phase_round}/{cap}"
                elif args.curriculum == "v88":
                    setting = v88_round_settings(phase_round, args)
                    if setting["copy"] and len(nets) == V88_N_EARLY:
                        true_copy_nets(nets, opts, dim, args.hidden, device)
                        league = V88_LATE
                        log(
                            f"true-copy 4→8 at round {phase_round}  "
                            f"separate Adam  skills={','.join(league.skills)}"
                        )
                    rounds_ran = phase_round
                    if setting["block"] == "warm":
                        warmup_ran = phase_round
                    lr_now = float(setting["lr"])
                    ent_now = float(setting["entropy"])
                    label = f"round {phase_round}/{cap}"
                else:
                    setting = round_settings(phase, phase_round, args)
                    if phase == "warm":
                        warmup_ran = phase_round
                        lr_now = args.lr * (phase_round / max(cap, 1))
                        ent_now = args.entropy
                        label = f"warm {phase_round}/{cap}"
                    elif is_stage_curriculum(args.curriculum):
                        rounds_ran = phase_round
                        lr_now = float(setting["lr"])
                        ent_now = float(setting["entropy"])
                        label = f"round {phase_round}/{cap}"
                    else:
                        rounds_ran = phase_round
                        warm_rounds = 0 if args.star_warmup > 0 else args.warmup
                        lr_now = scheduled_lr(phase_round, cap, args.lr, args.lr_end, warm_rounds)
                        ent_now = scheduled_entropy(phase_round, cap, args.entropy, args.entropy_end)
                        label = f"round {phase_round}/{cap}"
                bench = set()
                star_coef = setting["star_coef"]
                stars_per_wave = setting["stars_per_wave"]
                center_coef = setting["center_coef"]
                net_bomb_ok = setting["net_bomb_ok"]
                # v8.8 warm turns bombs off. v8.10 and later warm is the live one-star game, so bombs stay legal.
                forbid_net_bomb = phase == "warm" or (
                    args.curriculum not in ("v810", "v811", "v812") and setting.get("block") == "warm"
                )
                if args.curriculum == "v812" and args.v812a:
                    seating, groups = v812a_seating(phase_round, league)
                elif args.curriculum == "v812":
                    seating, groups = v812_seating(phase_round, league)
                elif args.curriculum in ("v810", "v811"):
                    seating, groups = v810_seating(phase_round, league)
                elif args.curriculum in ("v88", "v89"):
                    seating, groups = v88_seating(rng, league)
                else:
                    seating, groups = pick_seating(
                        phase, rng, setting["mix"], league=league, farmers=args.farmers, round_no=phase_round
                    )
                for opt in opts:
                    for group in opt.param_groups:
                        group["lr"] = lr_now
                if forbid_net_bomb or net_bomb_ok <= 0:
                    bomb_txt = "off"
                elif net_bomb_ok >= 1:
                    bomb_txt = "on"
                else:
                    bomb_txt = f"p{net_bomb_ok:.3f}"
                extra = ""
                if rank:
                    extra += f" forfeit_rate={forfeit_rate:.4f}"
                if phase == "full" and args.bridge > 0 and setting["bridge_p"] < 1:
                    extra += f" bridge={phase_round}/{args.bridge} p={setting['bridge_p']:.3f}"
                if is_stage_curriculum(args.curriculum) and phase == "full":
                    extra += (
                        f" stage={setting['stage']} {setting['local']}/{setting['stage_rounds']}"
                        f" star_sites={format_star_sites(setting['star_sites'])}"
                    )
                if args.curriculum in ("v810", "v811", "v812"):
                    if setting.get("path_wave_cap") is None:
                        cap_txt = "off"
                    else:
                        cap_txt = f"±{setting['path_wave_cap']:g}"
                    if args.curriculum == "v812":
                        path_txt = (
                            f" path_a0=+{setting['path_closer']:.4f}/-{setting['path_farther']:.4f}"
                        )
                    else:
                        path_txt = f" path=+{setting['path_closer']:.4f}/-{setting['path_farther']:.4f}"
                    extra += (
                        f" block={setting['block']} schedule={setting['schedule']}"
                        f" {setting['local']}/{setting['stage_rounds']}"
                        f" nets={league.n_nets}"
                        f"{path_txt}"
                        f" cap={cap_txt}"
                        f" star_sites={format_star_sites(setting['star_sites'])}"
                    )
                    farmer_txt = "v5,v6" if setting["block"] == "late" else "none"
                    if args.v812a:
                        seated = [league.bot_who(b) for b in groups[0] if not league.is_net(b)]
                        farmer_txt = ",".join(seated) if seated else "none"
                elif args.curriculum in ("v88", "v89"):
                    extra += (
                        f" block={setting['block']} {setting['local']}/{setting['stage_rounds']}"
                        f" nets={league.n_nets}"
                        f" star_sites={format_star_sites(setting['star_sites'])}"
                    )
                    farmer_txt = "none" if setting["block"] != "late" else "edge-cleaner,kill-focus,v5,v6"
                elif league.name == "v86":
                    farmer_txt = "v5" if args.farmers else "none"
                else:
                    farmer_txt = "edge,hunter,v5,v6"
                round_log(
                    f"{label} start  lr={lr_now:.3e}  entropy={ent_now:.4f}  "
                    f"star_coef={star_coef:g} stars_per_wave={stars_per_wave} "
                    f"center_coef={center_coef:g} "
                    f"farmers={farmer_txt} "
                    f"seating={seating} "
                    f"net_bomb={bomb_txt}{extra}"
                )
                rnd_t0 = time.perf_counter()
                traj, stats = play_round(
                    nets,
                    pool,
                    rng,
                    args,
                    device,
                    greedy=False,
                    groups=groups,
                    bench=bench,
                    star_coef=star_coef,
                    stars_per_wave=stars_per_wave,
                    center_coef=center_coef,
                    forbid_net_bomb=forbid_net_bomb,
                    forfeit_rate=forfeit_rate,
                    net_bomb_ok=net_bomb_ok,
                    league=league,
                    star_sites=setting.get("star_sites"),
                    path_closer=setting.get("path_closer"),
                    path_farther=setting.get("path_farther"),
                    path_wave_cap=setting.get("path_wave_cap"),
                )
                loss_rows = []
                bc_beta = bc_beta_at(phase_round, args) if bc_ref is not None else 0.0
                for i, net in enumerate(nets):
                    loss_rows.append(
                        ppo_update(net, opts[i], traj[i], args, device, entropy=ent_now, bc_ref=bc_ref, bc_beta=bc_beta)
                    )
                elapsed = time.perf_counter() - rnd_t0
                ntrans = sum(len(traj[i]) for i in range(league.n_nets))
                round_log(
                    f"{label} end  {elapsed:.2f}s  transitions={ntrans}  "
                    f"lr={lr_now:.3e}  entropy={ent_now:.4f}"
                )
                round_log(render_leaderboard(stats, loss_rows, league.n_nets))
                round_log(format_reward_terms(stats, league.n_nets))
                round_log(format_seat_rewards(stats))
                round_log(format_ppo_diag(loss_rows))
                if args.v812a:
                    round_log(format_v812a_counters(stats, loss_rows, league))
                measured = league_rate(stats, args.window)
                used_rate = forfeit_rate
                if rank:
                    if (
                        phase == "full"
                        and setting["bridge_p"] >= 1
                        and not getattr(args, "split_reward", False)
                    ):
                        forfeit_rate = next_forfeit_rate(forfeit_rate, measured, args.forfeit_ema)
                    league_txt = "none" if measured is None else f"{measured:.4f}"
                    round_log(f"  forfeit-rate used={used_rate:.4f} league={league_txt} next={forfeit_rate:.4f}")
                if sample_due(phase_round, args.sample_every):
                    doc = round_sample(phase_round, stats, loss_rows, lr_now, ent_now, args)
                    doc["phase"] = phase
                    doc["rounds_cap"] = cap
                    doc["forfeit_rate"] = used_rate
                    sample_settings = dict(setting, seating=seating)
                    if "star_sites" in sample_settings:
                        sample_settings["star_sites"] = [list(cell) for cell in sample_settings["star_sites"]]
                    doc["round_settings"] = sample_settings
                    sample_path = write_round_sample(out, doc)
                    round_log(f"sample {label} wrote {sample_path}")
                if is_stage_curriculum(args.curriculum) and phase == "full" and setting.get("stage_end"):
                    sites = [list(cell) for cell in setting["star_sites"]]
                    dest = save_stage_final(
                        nets,
                        opts,
                        out,
                        setting["stage"],
                        phase_round,
                        {
                            "local_round": setting["local"],
                            "stage_rounds": setting["stage_rounds"],
                            "star_coef": star_coef,
                            "stars_per_wave": stars_per_wave,
                            "star_sites": sites,
                            "center_coef": center_coef,
                            "net_bomb_ok": net_bomb_ok,
                            "lr": lr_now,
                            "entropy": ent_now,
                            "forfeit_rate": forfeit_rate,
                            "rewarm_frac": setting["rewarm_frac"],
                        },
                    )
                    stage_finals[setting["stage"]] = str(dest)
                    log(f"stage {setting['stage']} final  round {phase_round}  {dest}")
                if args.curriculum in ("v810", "v811", "v812"):
                    block = setting["block"]
                    if args.curriculum == "v812":
                        due = v812_eval_due(phase_round)
                    elif args.curriculum == "v811":
                        due = v811_eval_due(phase_round)
                    else:
                        due = v810_eval_due(phase_round)
                    eval_due = block != "warm" and not args.skip_eval and args.eval_every > 0 and due
                    tip_this = eval_due and block == "late"
                elif args.curriculum == "v89":
                    block = setting["block"]
                    eval_due = not args.skip_eval and args.eval_every > 0 and v89_eval_due(phase_round)
                    tip_this = eval_due and block == "late"
                elif args.curriculum == "v88":
                    block = setting["block"]
                    eval_due = (
                        block != "warm"
                        and not args.skip_eval
                        and args.eval_every > 0
                        and v88_eval_due(phase_round)
                    )
                    tip_this = eval_due and block == "late"
                else:
                    eval_due = not (
                        phase != "full" or args.skip_eval or args.eval_every <= 0 or phase_round % args.eval_every != 0
                    )
                    tip_this = eval_due
                if not eval_due:
                    continue
                log(f"held round {rounds_ran} start")
                held_report = held_league(nets, pool, args, device, prefix=f"held round {rounds_ran}", league=league)
                if not tip_this:
                    key = metric_key(held_report, league, args.pick_z)
                    row = held_report.get(str(key[-1])) or {}
                    place_txt = "none" if row.get("mean_place") is None else f"{float(row['mean_place']):.3f}"
                    score_txt = "none" if row.get("mean_score") is None else f"{float(row['mean_score']):.3f}"
                    kills_txt = "none" if row.get("mean_kills") is None else f"{float(row['mean_kills']):.3f}"
                    held_txt = "none" if key[0] >= 99 else f"{key[0]:.3f}"
                    log(
                        f"held round {rounds_ran} observe  not a tip  net={key[-1]:02d} "
                        f"checkpoint={held_txt} mean_place={place_txt} mean_score={score_txt} "
                        f"mean_kills={kills_txt} block={setting.get('block')}"
                    )
                    continue
                key = metric_key(held_report, league, args.pick_z)
                row = held_report.get(str(key[-1])) or {}
                place_txt = "none" if row.get("mean_place") is None else f"{float(row['mean_place']):.3f}"
                score_txt = "none" if row.get("mean_score") is None else f"{float(row['mean_score']):.3f}"
                kills_txt = "none" if row.get("mean_kills") is None else f"{float(row['mean_kills']):.3f}"
                held_txt = "none" if key[0] >= 99 else f"{key[0]:.3f}"
                vs = frozen_vs_place(held_report, key[-1])
                vs_txt = "none" if vs is None else f"{vs:.3f}"
                snap = save_checkpoint(nets, out, rounds_ran, held_report, args.pick_z)
                if args.v812a:
                    fresh = fresh_rescore_tip(nets, pool, args, device, out, rounds_ran, league)
                    if fresh is not None:

                        def _f3(value, sign: str = "") -> str:
                            return "none" if value is None else f"{float(value):{sign}.3f}"

                        log(
                            f"held round {rounds_ran} fresh re-score  net={key[-1]:02d} "
                            f"selection_pick={held_txt} fresh_pick={_f3(fresh['pick_score'])} "
                            f"fresh_checkpoint={_f3(fresh['checkpoint_score'])} drift={_f3(fresh['drift'], '+')} "
                            f"fresh_mean_place={_f3(fresh['mean_place'])} n={fresh['n']}"
                        )
                if metric_improved(key, best_key):
                    best_key = key
                    best_round = rounds_ran
                    log(
                        f"held round {rounds_ran} improved  net={key[-1]:02d} "
                        f"checkpoint={held_txt} mean_place={place_txt} mean_score={score_txt} "
                        f"mean_kills={kills_txt} vs_teacher_place={vs_txt}  tip {snap}"
                    )
                else:
                    log(
                        f"held round {rounds_ran} no improvement  net={key[-1]:02d} "
                        f"checkpoint={held_txt} mean_place={place_txt} mean_score={score_txt} "
                        f"mean_kills={kills_txt} vs_teacher_place={vs_txt}  "
                        f"best_round={best_round} since_best={rounds_ran - best_round}"
                    )
                save_last(nets, out, rounds_ran, held_report, league, args.pick_z)
                last_round = rounds_ran
        train_seconds = time.perf_counter() - train_t0
        warm_only = (args.curriculum == "v88" and rounds_ran <= V88_WARM_ROUNDS) or (
            args.curriculum in ("v810", "v811") and rounds_ran <= V810_WARM_ROUNDS
        ) or (args.curriculum == "v812" and rounds_ran <= V812_WARM_ROUNDS)
        if warm_only:
            log("warm block writes no checkpoint and no eval")
        elif last_round != rounds_ran:
            save_last(nets, out, rounds_ran, None, league)
        if args.curriculum == "v88":
            warm_cap = V88_WARM_ROUNDS
        elif args.curriculum in ("v810", "v811"):
            warm_cap = V810_WARM_ROUNDS
        elif args.curriculum == "v812":
            warm_cap = V812_WARM_ROUNDS
        else:
            warm_cap = args.star_warmup
        log(
            f"training done  warmup_ran={warmup_ran}/{warm_cap}  "
            f"rounds_ran={rounds_ran}/{args.rounds}  last weights {out / 'checkpoints' / 'last'}"
        )
        tip_path = out / "checkpoints" / "tip.json"
        tip = {}
        if best_round is not None and tip_path.exists():
            tip = load_checkpoint(nets, out, device)
            log(
                f"restored individual top1 checkpoints; tip net_{int(tip['net']):02d} "
                f"round {tip.get('round')} from {out / 'checkpoints' / tip.get('weights', '')}"
            )
        else:
            log("no held-league checkpoint this run; exporting the last training weights")
        report = {}
        if not args.skip_eval and not warm_only:
            report = held_league(nets, pool, args, device, prefix="", league=league)
        exported = export_all(
            nets,
            report,
            out,
            device,
            best_net=tip.get("net") if tip else None,
            fire_guard=args.fire_guard,
            engine=args.engine,
            league=league,
        )
        # Holdout features: real observations + uniform noise in [-1, 1].
        log("parity start")
        probe = Match(
            seed=args.seed,
            map_name="iron",
            max_ticks=30,
            reward_mode=args.reward,
            shell_rules=args.shell_rules,
            engine=args.engine,
        )
        obs_list = []
        seats = probe.begin()
        for s in seats:
            obs_list.append(probe.observation(s))
        worst_feat = check_features(obs_list, out / "_parity")
        gen = random.Random(args.seed + 17)
        vectors = [[gen.uniform(-1, 1) for _ in range(dim)] for _ in range(8)]
        # Also one real encoded obs.
        vectors.append(encode_obs(obs_list[0]))
        worst_fwd = check_forward(nets[exported["best"]], vectors, out / "_parity", exported["loadouts"][str(exported["best"])])
        log(f"parity done feature={worst_feat:.3e} forward={worst_fwd:.3e}")
        summary = {
            "seed": args.seed,
            "device": device,
            "reward": args.reward,
            "window": args.window,
            "taken_c": args.taken_c,
            "cut": cut,
            "league": league.name,
            "farmers": int(args.farmers),
            "skill_map": {str(i): (skill if skill is not None else "free") for i, skill in enumerate(league.skills)},
            "teacher_ids": {row[0]: bot for bot, row in league.teachers.items()},
            "teachers_in_training": (
                ["v5", "v6", "v7"]
                if args.v812a
                else ["v5", "v6"]
                if args.curriculum in ("v810", "v811", "v812")
                else (
                    ["edge-cleaner", "kill-focus", "v5", "v6"]
                    if league.name in ("v88", "v89")
                    else (
                        ["edge", "hunter", "v5", "v6"]
                        if league.name == "v85"
                        else (["v5"] if args.farmers else [])
                    )
                )
            ),
            "breadcrumb": args.breadcrumb,
            "breadcrumb_full": args.breadcrumb_full,
            "place_key": args.place_key,
            "engine": args.engine,
            "map": args.map,
            "shell_rules": args.shell_rules,
            "fire_guard": args.fire_guard,
            "wasted_shot": args.wasted_shot,
            "forfeit_rate": args.forfeit_rate,
            "forfeit_ema": args.forfeit_ema,
            "forfeit_rate_final": forfeit_rate,
            "bridge": args.bridge,
            "curriculum": curriculum_label(args),
            "v812a": bool(args.v812a),
            "pick_z": args.pick_z,
            "bc_init": args.bc_init,
            "bc_kl0": args.bc_kl0,
            "bc_kl_rounds": args.bc_kl_rounds,
            "stage_rounds": list(args.stage_rounds),
            "stage_rewarm": args.stage_rewarm,
            "stages": [
                {
                    "name": stage["name"],
                    "rounds": stage["rounds"],
                    "start": stage["start"],
                    "end": stage["end"],
                    "stars_per_wave": stage["stars_per_wave"],
                    "star_coef": stage["star_coef"],
                    "center_coef": stage["center_coef"],
                    "star_sites": [list(cell) for cell in stage["star_sites"]],
                    "net_bomb_ok": stage["net_bomb_ok"],
                    "rewarm_frac": stage["rewarm_frac"],
                }
                for stage in (curriculum_stages(args) if is_stage_curriculum(args.curriculum) else [])
            ],
            "stage_finals": stage_finals,
            "rounds": args.rounds,
            "rounds_cap": args.rounds,
            "rounds_ran": rounds_ran,
            "star_warmup": args.star_warmup,
            "star_warmup_ran": warmup_ran,
            "star_warmup_coef": args.star_warmup_coef,
            "star_warmup_wave": args.star_warmup_wave,
            "star_warmup_center": args.star_warmup_center,
            "checkpoint_formula": FORMULA,
            "tip": tip,
            "best_round": best_round,
            "rounds_since_best": None if best_round is None else rounds_ran - best_round,
            "stop_reason": stop_reason,
            "early_stop": False,
            "idle_penalty": args.idle_penalty,
            "star_denied": args.star_denied,
            "value_scale": args.value_scale,
            "minibatches": args.minibatches,
            "target_kl": args.target_kl,
            "eval_every": args.eval_every,
            "eval_rounds": args.eval_rounds,
            "scripted_tables": args.scripted_tables,
            "lr": args.lr,
            "lr_end": args.lr_end,
            "warmup": args.warmup,
            "entropy": args.entropy,
            "entropy_end": args.entropy_end,
            "sample_every": args.sample_every,
            "sample_cadence": sample_cadence_text(args.sample_every),
            "log_file": args.log_file,
            "last_checkpoint": str(out / "checkpoints" / "last"),
            "ticks": args.ticks,
            "hidden": (
                "96,64/72,64/48,40/24,20"
                if args.curriculum in ("v811", "v812")
                else ("87,84/47,45/17,19" if args.curriculum in ("v89", "v810") else hidden_text(args.hidden))
            ),
            "params": (
                parallel_param_counts(dim)["total"]
                if args.curriculum in ("v811", "v812")
                else (
                    split_param_counts(dim)["total"]
                    if args.curriculum in ("v89", "v810")
                    else param_count(dim, args.hidden)
                )
            ),
            "params_by_trunk": (
                parallel_param_counts(dim)
                if args.curriculum in ("v811", "v812")
                else (split_param_counts(dim) if args.curriculum in ("v89", "v810") else None)
            ),
            "feature_dim": dim,
            "smoke": args.smoke,
            "train_seconds": round(train_seconds, 3),
            "eval": report,
            "export": {k: exported[k] for k in ("best", "loadouts", "sha256")},
            "parity_feature_max_abs": worst_feat,
            "parity_forward_max_abs": worst_fwd,
            "schema": 1,
        }
        (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (out / "holdout_features.json").write_text(json.dumps({"seed": args.seed, "vectors": vectors}) + "\n")
        log(
            f"best net_{exported['best']:02d} loadout={exported['loadouts'][str(exported['best'])]} "
            f"sha256={exported['sha256'][str(exported['best'])][:16]} "
            f"feature_parity={worst_feat:.3e} forward_parity={worst_fwd:.3e} "
            f"warmup_ran={warmup_ran} rounds_ran={rounds_ran} stop={stop_reason} best_round={best_round}"
        )
        if worst_feat > 1e-9 or worst_fwd > 1e-5:
            print("PARITY FAIL", file=sys.stderr)
            sys.exit(1)
        return summary
    finally:
        if pool:
            pool.close()


if __name__ == "__main__":
    main()
