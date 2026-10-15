"""Self-play league. Ten from-scratch nets, frozen v5/v6, PPO.

Default reward is Jacky's windowed dense term + taken-out curve + place
+50/0/−40/−60, plus two small shaping terms (idle −0.5 per idle 50-tick
window, −0.25 per star a rival picks up) and tie-shared place bonuses.
``--reward locked`` is the PR #39 reward exactly. Ablations: ``place_only``,
``place_jacky``.

Dense ``−0.5×hp_lost`` is hull damage inside the 50-tick window only.
A lost life is not subtracted again there; the taken-out curve covers it.

    python -m tank.v8.train --full
    bash tank/v8/run.sh --full

CUDA when it is present (batch-1 forwards, PPO update). CPU smoke otherwise,
unless ``--full``.

PPO regresses the critic on return / ``--value-scale`` (50), splits each epoch
into ``--minibatches`` (2), and stops a net's round early past 1.5 x
``--target-kl`` (0.02). See docs/tank/v8/TRAINING.md.

A full run is exactly ``--rounds`` (1000) rounds of 1200 ticks at hidden
width 256. There is no early stop. Every ``--eval-every`` rounds (default 5)
a fixed greedy held league scores mean place (tied seats share their mean
place), then mean score. That league is 3 greedy partitions plus
``--scripted-tables`` v5/v6 tables (default 3). Each check that improves the
metric saves ``checkpoints/best``; every check also refreshes
``checkpoints/last``. Adam's peak is ``--lr`` (3e-4): a 5-round linear warmup,
then cosine decay to ``--lr-end`` (3e-5) on the last round. Entropy anneals
linearly from 0.01 to 0.001 over the same rounds. The JS export loads
``checkpoints/best``.
"""

from __future__ import annotations

import atexit
import argparse
import json
import math
import random
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import torch
import torch.nn as nn
from torch.distributions import Categorical

from tank.v8.actions import commands_from_heads, fallback_act, masks, sanitize_commands
from tank.v8.constants import (
    DEFAULT_SEED,
    IDLE_PENALTY,
    LOADOUTS,
    N_AIM,
    N_BOTS,
    N_FIRE,
    N_MOVE,
    N_NETS,
    N_UTIL,
    STAR_DENIED,
)
from tank.v8.export_js import write_module
from tank.v8.features import encode_obs, feature_dim, feature_names
from tank.v8.model import DecisionNet, export_state, head_logp, masked_logits, weights_sha256
from tank.v8.parity import check_features, check_forward
from tank.v8.reward import REWARD_MODES
from tank.v8.sim import REWARD_TERMS, Match

ROOT = Path(__file__).resolve().parents[2]
FROZEN = Path(__file__).resolve().parent / "frozen"
V5 = 10
V6 = 11
# Early-stop flags from PR #33 / #39. A run always spends the full --rounds budget.
REMOVED_FLAGS = ("--patience", "--min-rounds", "--frozen-place-ceiling")


def _removed_dest(flag: str) -> str:
    return "removed_" + flag.lstrip("-").replace("-", "_")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="tank v8 self-play")
    p.add_argument("--seed", type=int, default=DEFAULT_SEED)
    p.add_argument("--reward", choices=REWARD_MODES, default="default")
    p.add_argument(
        "--idle-penalty",
        type=float,
        default=IDLE_PENALTY,
        help="default reward: charge per idle 50-tick window; 0 disables",
    )
    p.add_argument(
        "--star-denied",
        type=float,
        default=STAR_DENIED,
        help="default reward: charge per star a rival picks up; 0 disables",
    )
    p.add_argument("--rounds", type=int, default=None)
    p.add_argument("--ticks", type=int, default=None)
    p.add_argument("--hidden", type=int, default=256)
    p.add_argument("--lr", type=float, default=3e-4, help="Adam peak learning rate")
    p.add_argument("--lr-end", type=float, default=3e-5, help="cosine floor at the last round of the cap")
    p.add_argument("--warmup", type=int, default=5, help="linear warmup rounds when the cap is longer than this")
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
        default=50.0,
        help="critic targets are return / this; the reward itself is unchanged. 1 restores raw-return targets",
    )
    p.add_argument("--entropy", type=float, default=0.01, help="entropy bonus on round 1")
    p.add_argument("--entropy-end", type=float, default=0.001, help="entropy bonus on the last round of the cap")
    p.add_argument("--window", type=int, default=50)
    p.add_argument("--taken-c", type=float, default=2.0)
    p.add_argument("--device", default="auto")
    p.add_argument("--map", choices=("arena", "iron"), default="arena")
    p.add_argument("--out", default=str(ROOT / "tank" / "v8" / "exports"))
    p.add_argument("--eval-rounds", type=int, default=None)
    p.add_argument("--eval-every", type=int, default=5, help="held-league period in rounds; 0 disables it")
    p.add_argument(
        "--scripted-tables",
        type=int,
        default=None,
        help="v5/v6 scripted tables inside each held league; default 3, smoke 1",
    )
    p.add_argument(
        "--sample-every",
        type=int,
        default=20,
        help="write a readable dump of that training round; 0 disables",
    )
    for flag in REMOVED_FLAGS:
        p.add_argument(flag, dest=_removed_dest(flag), default=None, help=argparse.SUPPRESS)
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--full", action="store_true")
    p.add_argument("--skip-eval", action="store_true")
    p.add_argument("--skip-frozen", action="store_true", help="debug only: replace v5/v6 with idle waits")
    p.add_argument("--log", default=None, help="append the console log to this file; default is a UTC-stamped txt")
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
    if args.rounds is None:
        args.rounds = 2 if args.smoke else 1000
    if args.ticks is None:
        args.ticks = 100 if args.smoke else 1200
    if args.eval_rounds is None:
        args.eval_rounds = 1 if args.smoke else 3
    if args.scripted_tables is None:
        args.scripted_tables = 1 if args.smoke else 3
    if not (args.value_scale > 0 and math.isfinite(args.value_scale)):
        raise SystemExit(f"--value-scale must be a positive finite number, got {args.value_scale}")
    for flag in REMOVED_FLAGS:
        if getattr(args, _removed_dest(flag)) is not None:
            raise SystemExit(
                f"{flag} was removed: there is no early stop, every run trains all --rounds "
                f"({args.rounds}) rounds and keeps checkpoints/best. Drop the flag."
            )
    for name in ("idle_penalty", "star_denied"):
        value = getattr(args, name)
        if not (value >= 0 and math.isfinite(value)):
            raise SystemExit(f"--{name.replace('_', '-')} must be a finite number >= 0, got {value}")


class FrozenPool:
    def __init__(self) -> None:
        self.proc = subprocess.Popen(
            ["node", str(FROZEN / "bridge.js")],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
            bufsize=1,
        )
        self._rpc({"op": "load", "slot": "10", "file": str(FROZEN / "v5.js")})
        self._rpc({"op": "load", "slot": "11", "file": str(FROZEN / "v6.js")})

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
        res = self._rpc({"op": "act", "slot": str(bot), "obs": obs})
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


def sample_heads(net: DecisionNet, feat: list, mask: dict, device: str, greedy: bool) -> tuple[dict, float, float, bool]:
    """One forward and one device-to-host copy per decision.

    Masking and sampling run on CPU tensors, so a CUDA net costs one sync
    per decision instead of one per head operation.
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
        m = torch.tensor([mask[head]], dtype=torch.float32)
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


def bot_who(bot: int) -> str:
    if bot == V5:
        return "v5"
    if bot == V6:
        return "v6"
    if bot < 4:
        return f"net {bot} locked"
    if bot < N_NETS:
        return f"net {bot} free"
    return f"bot {bot}"


def skill_for(bot: int) -> str | None:
    if bot < 4:
        return LOADOUTS[bot]
    if bot in (V5, V6):
        # Both tipped scripts are shield: v5 star-farm and v6 low-hp D1–D5.
        return "shield"
    return None  # free net


def partition(rng: random.Random) -> list[list[int]]:
    seats = list(range(N_BOTS))
    rng.shuffle(seats)
    return [seats[0:4], seats[4:8], seats[8:12]]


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
    gnext: float = 1.0
    loadout_once: tuple | None = None
    used_loadout: bool = False


def play_round(nets, pool, rng, args, device, greedy: bool, groups: list[list[int]] | None = None) -> tuple[dict, list]:
    """Play ``groups`` (default: a fresh 3-table partition from ``rng``) in lockstep.

    Match seeds are drawn from ``rng`` in table order, so the first table
    of an explicit one-table call gets the same seed as the first table of
    the full partition.
    """
    if groups is None:
        groups = partition(rng)
    matches = []
    runtimes = []
    traj = {i: [] for i in range(N_NETS)}
    for gi, bots in enumerate(groups):
        skills = []
        for bot in bots:
            skills.append(skill_for(bot) or "shield")
        match = Match(
            seed=rng.randrange(1 << 30),
            map_name=args.map,
            max_ticks=args.ticks,
            reward_mode=args.reward,
            window=args.window,
            taken_c=args.taken_c,
            loadouts=skills,
            idle_penalty=args.idle_penalty,
            star_denied=args.star_denied,
        )
        seats = []
        for seat, bot in enumerate(bots):
            rt = SeatRT(bot=bot)
            if skill_for(bot) is None:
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
                if bot >= N_NETS:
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
                if rt.open is not None and rt.bot < N_NETS:
                    rt.open.reward = rt.acc
                    rt.open.gamma_next = rt.gnext
                    traj[rt.bot].append(rt.open)
                    rt.open = None
                    rt.acc = 0.0
                    rt.gnext = 1.0
                obs = match.observation(seat)
                if rt.bot >= N_NETS:
                    if pool:
                        out = pool.act(rt.bot, obs)
                        if obs.get("first") and out.get("loadout") in LOADOUTS:
                            match.tanks[seat].skill = out["loadout"]
                        cmds = sanitize_commands(out.get("commands"), obs)
                    else:
                        cmds = [{"type": "wait"}]
                    match.tanks[seat].queue = cmds
                    continue
                feat = encode_obs(obs)
                mask = masks(obs)
                actions, logp, value, ok = sample_heads(nets[rt.bot], feat, mask, device, greedy)
                if not ok:
                    cmds = fallback_act()["commands"]
                    actions = {"move": 0, "aim": int(obs["me"].get("turret") or 0) % 8, "fire": 0, "util": 0}
                    logp, value = 0.0, 0.0
                else:
                    cmds = commands_from_heads(obs, actions["move"], actions["aim"], actions["fire"], actions["util"])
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
                rt.acc += rt.gnext * rewards[s]
                rt.gnext *= args.gamma
            if done:
                alive[mi] = False
                for s, rt in enumerate(seats):
                    if rt.bot >= N_NETS:
                        continue
                    if rt.open is not None:
                        rt.open.reward = rt.acc
                        rt.open.gamma_next = rt.gnext
                        rt.open.done = True
                        traj[rt.bot].append(rt.open)
                        rt.open = None
                    elif traj[rt.bot]:
                        traj[rt.bot][-1].reward += rt.acc
                        traj[rt.bot][-1].done = True
    stats = []
    for match, seats in zip(matches, runtimes):
        bots = [rt.bot for rt in seats]
        places = match.places()
        seat_rows = []
        for seat, bot in enumerate(bots):
            tank = match.tanks[seat]
            terms = {k: float(v) for k, v in match.terms[seat].items()}
            seat_rows.append(
                {
                    "seat": seat,
                    "bot": bot,
                    "who": bot_who(bot),
                    "loadout": tank.skill,
                    "place": int(places[seat]) + 1,
                    "score": int(tank.score()),
                    "kills": int(tank.kills),
                    "stars": int(tank.stars),
                    "lives": int(tank.lives),
                    "deaths": int(tank.deaths),
                    "suicides": int(tank.suicides),
                    "hp": int(tank.hp),
                    "alive": bool(tank.alive),
                    "idle_windows": int(tank.idle_windows),
                    "reward": sum(terms.values()),
                    "terms": terms,
                }
            )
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


def ppo_rows(losses: list[dict]) -> list[dict]:
    rows = []
    for i in range(N_NETS):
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
        "hidden": args.hidden,
        "lr": lr,
        "entropy": entropy,
        "partition": [st["bots"] for st in stats],
        "reward_terms": reward_term_means(stats),
        "ppo": ppo_rows(losses),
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
        f"# Round {doc['round']} / {doc['rounds_cap']}",
        "",
        (
            f"Seed {doc['seed']}. Map {doc['map']}. Ticks {doc['ticks']}. "
            f"Reward {doc['reward']}. Hidden {doc['hidden']}. "
            f"lr {_fmt_lr(doc['lr'])}. entropy {float(doc['entropy']):.4f}."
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
            "| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive "
            "| Idle windows | Reward |"
        )
        lines.append(
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |"
        )
        for seat in match["seats"]:
            lines.append(
                "| {seat} | {bot} {who} | {loadout} | P{place} | {score} | {kills} | {stars} | {lives} | {deaths} "
                "| {suicides} | {hp} | {alive} | {idle} | {reward:.2f} |".format(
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
                    hp=seat.get("hp"),
                    alive=seat.get("alive"),
                    idle=int(seat.get("idle_windows") or 0),
                    reward=float(seat.get("reward") or 0.0),
                )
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


def ppo_update(net: DecisionNet, opt, trs: list[TR], args, device: str, entropy: float | None = None) -> dict:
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


def reward_term_means(stats: list) -> dict:
    """Mean undiscounted return per network seat this round, split by term."""
    rows = [row for st in stats for row in (st.get("seats") or []) if int(row.get("bot", N_NETS)) < N_NETS]
    if not rows:
        return {}
    n = len(rows)
    out = {k: sum(float((row.get("terms") or {}).get(k, 0.0)) for row in rows) / n for k in REWARD_TERMS}
    out["total"] = sum(out[k] for k in REWARD_TERMS)
    out["idle_windows"] = sum(int(row.get("idle_windows") or 0) for row in rows) / n
    out["n"] = n
    return out


def format_reward_terms_doc(means: dict) -> str:
    if not means:
        return "Reward terms: none."
    parts = ", ".join(f"{k} {means[k]:+.2f}" for k in REWARD_TERMS)
    return f"Reward terms, mean per network seat: {parts}, total {means['total']:+.2f}, idle windows {means['idle_windows']:.1f}."


def format_reward_terms(stats: list) -> str:
    """One line: mean return per net seat, by term. Shows whether a shaping term dominates."""
    means = reward_term_means(stats)
    if not means:
        return "  reward-terms none"
    parts = " ".join(f"{k}={means[k]:+.2f}" for k in REWARD_TERMS)
    return (
        f"  reward-terms net-seat mean  {parts} total={means['total']:+.2f} "
        f"idle_windows={means['idle_windows']:.1f} n={means['n']}"
    )


def summarize_eval(stats: list) -> dict:
    """Per-net held report. Place is tie-shared: a full tie is the mean of the places it covers."""
    per = {i: {"place": [], "score": [], "vs_frozen_place": [], "vs_frozen_score": []} for i in range(N_NETS)}
    for st in stats:
        frozen = V5 in st["bots"] or V6 in st["bots"]
        places = st.get("shared_places") or st["places"]
        for seat, bot in enumerate(st["bots"]):
            if bot >= N_NETS:
                continue
            per[bot]["place"].append(places[seat])
            per[bot]["score"].append(st["scores"][seat])
            if frozen:
                per[bot]["vs_frozen_place"].append(places[seat])
                per[bot]["vs_frozen_score"].append(st["scores"][seat])

    def avg(xs):
        return sum(xs) / len(xs) if xs else None

    report = {}
    for i in range(N_NETS):
        report[str(i)] = {
            "loadout_lock": LOADOUTS[i] if i < 4 else "free",
            "n": len(per[i]["place"]),
            "mean_place": avg(per[i]["place"]),
            "mean_score": avg(per[i]["score"]),
            "vs_v5_v6_n": len(per[i]["vs_frozen_place"]),
            "vs_v5_v6_mean_place": avg(per[i]["vs_frozen_place"]),
            "vs_v5_v6_mean_score": avg(per[i]["vs_frozen_score"]),
        }
    return report


def choose_best(report: dict) -> int:
    def key(i: int):
        row = report[str(i)]
        place = row["mean_place"]
        score = row["mean_score"]
        if place is None:
            return (99, 0, i)
        return (place, -(score or 0), i)

    return min(range(N_NETS), key=key)


def _fmt_score(score) -> str:
    value = float(score)
    if math.isfinite(value) and value == int(value):
        return str(int(value))
    return f"{value:.3f}"


def render_leaderboard(stats: list, losses: list[dict]) -> str:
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
    for i in range(N_NETS):
        info = losses[i] if i < len(losses) else {"skipped": 1}
        if not info or info.get("skipped") or "loss" not in info:
            cells.append(f"{i}:skip")
        else:
            cells.append(f"{i}:{float(info['loss']):.3f}")
    lines.append("  ppo  " + " ".join(cells))
    return "\n".join(lines)


def metric_key(report: dict) -> tuple[float, float, int]:
    """Lower is better: best net's mean place, then negative mean score, then net id."""
    best = choose_best(report)
    row = report[str(best)]
    place = row["mean_place"]
    score = row["mean_score"] or 0.0
    if place is None:
        return (99.0, 0.0, best)
    return (float(place), -float(score), best)


def metric_improved(new_key: tuple, old_key: tuple | None) -> bool:
    if old_key is None:
        return True
    return (new_key[0], new_key[1]) < (old_key[0], old_key[1])


def frozen_vs_place(report: dict, net_id: int) -> float | None:
    row = report.get(str(net_id)) or {}
    value = row.get("vs_v5_v6_mean_place")
    if value is None:
        return None
    return float(value)


def _checkpoint_meta(round_no: int, report: dict | None) -> dict:
    if not report:
        return {"round": round_no, "best_net": None, "mean_place": None, "mean_score": None, "vs_v5_v6_mean_place": None}
    key = metric_key(report)
    return {
        "round": round_no,
        "best_net": key[2],
        "mean_place": None if key[0] >= 99 else key[0],
        "mean_score": None if key[0] >= 99 else -key[1],
        "vs_v5_v6_mean_place": frozen_vs_place(report, key[2]),
    }


def _write_nets(nets, dest: Path, meta: dict) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for i, net in enumerate(nets):
        torch.save(net.state_dict(), dest / f"net_{i:02d}.pt")
    (dest / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")


def save_checkpoint(nets, out: Path, round_no: int, report: dict) -> Path:
    """Write every net under checkpoints/rNNNN and refresh checkpoints/best."""
    meta = _checkpoint_meta(round_no, report)
    root = out / "checkpoints"
    snap = root / f"r{round_no:04d}"
    for dest in (snap, root / "best"):
        _write_nets(nets, dest, meta)
    return snap


def save_last(nets, out: Path, round_no: int, report: dict | None) -> Path:
    """Overwrite checkpoints/last with the current weights. Weights only, no optimizer state."""
    dest = out / "checkpoints" / "last"
    _write_nets(nets, dest, _checkpoint_meta(round_no, report))
    return dest


def load_checkpoint(nets, path: Path, device: str) -> dict:
    meta_path = path / "meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    for i, net in enumerate(nets):
        state = torch.load(path / f"net_{i:02d}.pt", map_location=device, weights_only=True)
        net.load_state_dict(state)
    return meta


def scripted_plans(args) -> list[tuple[list[int], int]]:
    """Recorded match and match-seed for each v5/v6 scripted table.

    A full run plays the first ``--scripted-tables`` seats of the old
    ten-table loop: ``[i, v5, v6, (i+1) % 10]``. Smoke's single default
    table stays ``[0, v5, v6, 4]``.
    """
    n = max(0, int(args.scripted_tables))
    if args.smoke and n == 1:
        return [([0, V5, V6, 4], args.seed + 5000)]
    plans = []
    for i in range(n):
        seat = i % N_NETS
        other = (seat + 1) % N_NETS
        plans.append(([seat, V5, V6, other], args.seed + 5000 + i))
    return plans


def held_league(nets, pool, args, device: str, prefix: str = "") -> dict:
    """Fixed greedy partitions plus scripted tables against v5 and v6.

    A fresh ``Random(seed + 10007)`` is built on every call so successive
    checks see the same matches.
    """
    head = f"{prefix} " if prefix else ""
    held = random.Random(args.seed + 10007)
    eval_stats = []
    n_eval = args.eval_rounds
    for i in range(n_eval):
        log(f"{head}eval round {i + 1}/{n_eval} start")
        t0 = time.perf_counter()
        _traj, stats = play_round(nets, pool, held, args, device, greedy=True)
        eval_stats.extend(stats)
        log(f"{head}eval round {i + 1}/{n_eval} end  {time.perf_counter() - t0:.2f}s")
    plans = scripted_plans(args)
    n_script = len(plans)
    for i, (bots, seed) in enumerate(plans):
        log(f"{head}scripted table {i + 1}/{n_script} start")
        t0 = time.perf_counter()
        # Only the scripted table is recorded, so only it is simulated. Its
        # seed is the first draw of Random(seed), as under forced_order.
        _traj, stats = play_round(nets, pool, random.Random(seed), args, device, greedy=True, groups=[list(bots)])
        eval_stats.extend(stats[:1])
        log(f"{head}scripted table {i + 1}/{n_script} end  {time.perf_counter() - t0:.2f}s")
    return summarize_eval(eval_stats)


def export_all(nets, report, out: Path, device: str) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    hashes = {}
    chosen = {}
    n = len(nets)
    for i, net in enumerate(nets):
        log(f"export net {i + 1}/{n} start")
        if i < 4:
            loadout = LOADOUTS[i]
        else:
            # Bake the greedy loadout on a zeroed vector of the right width
            # so a free net still emits one legal string. Eval frequency wins
            # when we have it; otherwise the loadout head on a zero feature.
            feat = [0.0] * feature_dim()
            loadout = LOADOUTS[greedy_loadout(net, feat, device)]
        chosen[str(i)] = loadout
        write_module(out / f"net_{i:02d}.js", net, loadout)
        hashes[str(i)] = weights_sha256(net)
        (out / f"net_{i:02d}.weights.json").write_text(
            json.dumps({"loadout": loadout, "sha256": hashes[str(i)], "state": export_state(net)})
        )
        log(f"export net {i + 1}/{n} end")
    best = choose_best(report) if report else 0
    best_src = (out / f"net_{best:02d}.js").read_text()
    (out / "best.js").write_text(best_src)
    return {"best": best, "loadouts": chosen, "sha256": hashes}


def main(argv: list[str] | None = None) -> dict:
    args = parse_args(argv)
    apply_defaults(args)
    log_path = resolve_train_log(args)
    args.log_file = str(log_path)
    start_train_log(log_path)
    started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    log(f"log file {log_path} timezone=UTC started={started}")
    device = pick_device(args.device)
    random.seed(args.seed)
    torch.manual_seed(args.seed)
    dim = feature_dim()
    assert dim == len(feature_names())
    nets = [DecisionNet(dim, args.hidden).to(device) for _ in range(N_NETS)]
    opts = [torch.optim.Adam(net.parameters(), lr=args.lr) for net in nets]
    pool = None if args.skip_frozen else FrozenPool()
    rng = random.Random(args.seed)
    log(
        f"tank v8 seed={args.seed} device={device} reward={args.reward} "
        f"rounds={args.rounds} ticks={args.ticks} hidden={args.hidden} features={dim} "
        f"smoke={args.smoke} early_stop=off eval_every={args.eval_every} "
        f"eval_rounds={args.eval_rounds} scripted_tables={args.scripted_tables} "
        f"lr={args.lr:.3e} lr_end={args.lr_end:.3e} warmup={args.warmup} "
        f"entropy={args.entropy:.4f} entropy_end={args.entropy_end:.4f} "
        f"sample_every={args.sample_every} "
        f"idle_penalty={args.idle_penalty:g} star_denied={args.star_denied:g} "
        f"value_scale={args.value_scale:g} "
        f"minibatches={args.minibatches} target_kl={args.target_kl:g}"
    )
    train_t0 = time.perf_counter()
    try:
        rounds_ran = 0
        stop_reason = "rounds"
        best_key = None
        best_round = None
        last_round = None
        out = Path(args.out)
        for rnd in range(args.rounds):
            rounds_ran = rnd + 1
            lr_now, ent_now = apply_round_schedule(opts, rounds_ran, args)
            log(f"round {rounds_ran}/{args.rounds} start  lr={lr_now:.3e}  entropy={ent_now:.4f}")
            rnd_t0 = time.perf_counter()
            traj, stats = play_round(nets, pool, rng, args, device, greedy=False)
            loss_rows = []
            for i, net in enumerate(nets):
                loss_rows.append(ppo_update(net, opts[i], traj[i], args, device, entropy=ent_now))
            elapsed = time.perf_counter() - rnd_t0
            ntrans = sum(len(traj[i]) for i in range(N_NETS))
            log(
                f"round {rounds_ran}/{args.rounds} end  {elapsed:.2f}s  transitions={ntrans}  "
                f"lr={lr_now:.3e}  entropy={ent_now:.4f}"
            )
            log(render_leaderboard(stats, loss_rows))
            log(format_reward_terms(stats))
            log(format_ppo_diag(loss_rows))
            if args.sample_every > 0 and rounds_ran % args.sample_every == 0:
                sample_path = write_round_sample(
                    out, round_sample(rounds_ran, stats, loss_rows, lr_now, ent_now, args)
                )
                log(f"sample round {rounds_ran} wrote {sample_path}")
            if args.skip_eval or args.eval_every <= 0 or rounds_ran % args.eval_every != 0:
                continue
            log(f"held round {rounds_ran} start")
            held_report = held_league(nets, pool, args, device, prefix=f"held round {rounds_ran}")
            key = metric_key(held_report)
            place_txt = "none" if key[0] >= 99 else f"{key[0]:.3f}"
            score_txt = "none" if key[0] >= 99 else f"{-key[1]:.3f}"
            vs = frozen_vs_place(held_report, key[2])
            vs_txt = "none" if vs is None else f"{vs:.3f}"
            if metric_improved(key, best_key):
                best_key = key
                best_round = rounds_ran
                snap = save_checkpoint(nets, out, rounds_ran, held_report)
                log(
                    f"held round {rounds_ran} improved  net={key[2]:02d} "
                    f"mean_place={place_txt} mean_score={score_txt} vs_v5_v6_place={vs_txt}  checkpoint {snap}"
                )
            else:
                log(
                    f"held round {rounds_ran} no improvement  net={key[2]:02d} "
                    f"mean_place={place_txt} mean_score={score_txt} vs_v5_v6_place={vs_txt}  "
                    f"best_round={best_round} since_best={rounds_ran - best_round}"
                )
            save_last(nets, out, rounds_ran, held_report)
            last_round = rounds_ran
        train_seconds = time.perf_counter() - train_t0
        if last_round != rounds_ran:
            save_last(nets, out, rounds_ran, None)
        log(f"training done  rounds_ran={rounds_ran}/{args.rounds}  last weights {out / 'checkpoints' / 'last'}")
        best_dir = out / "checkpoints" / "best"
        if best_round is not None and (best_dir / "net_00.pt").exists():
            meta = load_checkpoint(nets, best_dir, device)
            log(f"restored best checkpoint round {meta.get('round')} from {best_dir}")
        else:
            log("no held-league checkpoint this run; exporting the last training weights")
        report = {}
        if not args.skip_eval:
            report = held_league(nets, pool, args, device, prefix="")
        exported = export_all(nets, report, out, device)
        # Holdout features: real observations + uniform noise in [-1, 1].
        log("parity start")
        probe = Match(seed=args.seed, map_name="iron", max_ticks=30, reward_mode=args.reward)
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
            "rounds": args.rounds,
            "rounds_cap": args.rounds,
            "rounds_ran": rounds_ran,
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
            "log_file": args.log_file,
            "last_checkpoint": str(out / "checkpoints" / "last"),
            "ticks": args.ticks,
            "hidden": args.hidden,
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
            f"rounds_ran={rounds_ran} stop={stop_reason} best_round={best_round}"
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
