"""Self-play data generation on `poker.sim.CashTable`.

A worker drives many tables in lockstep. Each tick it asks every table for its
current actor's `observation(seat)`, encodes the whole batch, lets each seat's
policy (the learner network, a frozen league snapshot, or a scripted bot)
choose, and applies the actions. Only seats played by the learner produce
training steps.

The worker touches the table through `start_hand`, `to_act`, `observation`,
`act`, and `result`. Rewards come from `result()` plus the public action list
(`rewards.py`). Nothing reads `operator_record` or hand internals.

Seat assignment is drawn per hand: one learner seat is guaranteed, and every
other seat is the learner, a scripted bot, or a league snapshot with
probabilities that move with training progress (`config.py`).
"""

from __future__ import annotations

from collections import OrderedDict, defaultdict
from typing import Sequence

import numpy as np
import torch

from poker.sim import BB, STACK, CashTable
from poker.train import actions as act
from poker.train import bots
from poker.train.checkpoint import load_weights
from poker.train.config import TrainConfig, lerp
from poker.train.features import Encoder
from poker.train.model import ModelConfig, PolicyValueNet, batch_to_tensors, build_model
from poker.train.rewards import hand_rewards, runouts_after_last_decision

LEARNER = "learner"
NET_KEYS = ("scalars", "hand_class", "tokens", "token_mask", "legal")
STEP_KEYS = NET_KEYS + ("action", "logp", "version")


def quantize(batch: dict) -> dict:
    """Round float features to float16 once, so actor inference and learner replay see identical inputs."""
    out = dict(batch)
    out["scalars"] = batch["scalars"].astype(np.float16)
    out["tokens"] = batch["tokens"].astype(np.float16)
    return out


class PolicyBank:
    """Policy id -> decision. Network ids are batched; `bot:<name>` ids call `bots.choose`."""

    def __init__(self, fractions: Sequence[float], rng: np.random.Generator) -> None:
        self.fractions = tuple(fractions)
        self.rng = rng
        self.nets: dict[str, PolicyValueNet] = {}

    def set_net(self, policy_id: str, model: PolicyValueNet) -> None:
        model.eval()
        self.nets[policy_id] = model

    def drop(self, policy_id: str) -> None:
        self.nets.pop(policy_id, None)

    def decide(self, policy_ids: Sequence[str], batch: dict, greedy: bool = False) -> tuple[np.ndarray, np.ndarray]:
        count = len(policy_ids)
        chosen = np.zeros(count, dtype=np.int64)
        logp = np.zeros(count, dtype=np.float32)
        groups: dict[str, list[int]] = defaultdict(list)
        for index, policy_id in enumerate(policy_ids):
            groups[policy_id].append(index)
        for policy_id, indices in groups.items():
            if policy_id.startswith("bot:"):
                name = policy_id[4:]
                for index in indices:
                    chosen[index] = bots.choose(name, batch["aux"][index], batch["legal"][index], self.fractions, self.rng)
                continue
            net = self.nets[policy_id]
            sub = {key: batch[key][indices] for key in NET_KEYS}
            with torch.inference_mode():
                logits, _ = net(**batch_to_tensors(sub))
                log_probs = torch.log_softmax(logits, dim=-1).numpy()
            if greedy:
                picks = log_probs.argmax(axis=1)
            else:
                gumbel = -np.log(-np.log(self.rng.random(log_probs.shape).clip(1e-12, 1 - 1e-12)))
                picks = (log_probs + gumbel).argmax(axis=1)
            legal = batch["legal"][indices]
            bad = ~legal[np.arange(len(indices)), picks]
            if bad.any():
                picks[bad] = np.where(legal[bad], log_probs[bad], -np.inf).argmax(axis=1)
            chosen[indices] = picks
            logp[indices] = log_probs[np.arange(len(indices)), picks]
        return chosen, logp


class HandStats:
    """Learner-seat behavior and results, emitted every `block` table hands."""

    def __init__(self, worker: int, block: int, num_actions: int, bb: int = BB, level: str | None = None) -> None:
        self.worker = worker
        self.block = block
        self.num_actions = num_actions
        self.bb = bb
        self.level = level
        self.blocks_emitted = 0
        self.ready: list[dict] = []
        self._reset()

    def _reset(self) -> None:
        self.hands = 0
        self.seat_hands = 0
        self.raw = 0.0
        self.adjusted = 0.0
        self.vpip = 0
        self.pfr = 0
        self.showdown = 0
        self.adjusted_hands = 0
        self.decisions = 0
        self.action_counts = np.zeros(self.num_actions, dtype=np.int64)
        self.seat_counts = defaultdict(int)
        self.versus: dict[str, list[float]] = defaultdict(lambda: [0.0, 0])

    def record_action(self, index: int) -> None:
        self.decisions += 1
        self.action_counts[index] += 1

    def record_hand(self, assign: list[str], result: dict, actions: list, rewards: np.ndarray) -> None:
        self.hands += 1
        self.seat_counts[len(assign)] += 1
        if result["status"] == "showdown":
            self.showdown += 1
        if runouts_after_last_decision(result, actions) > 0:
            self.adjusted_hands += 1
        opponents = {policy for policy in assign if policy != LEARNER}
        for seat, policy in enumerate(assign):
            if policy != LEARNER:
                continue
            self.seat_hands += 1
            self.raw += result["deltas"][seat]
            self.adjusted += float(rewards[seat])
            pre = [a for a in actions if a["seat"] == seat and a["street"] == "preflop"]
            if any(a["type"] in ("call", "bet", "raise", "allin") for a in pre):
                self.vpip += 1
            if any(a["type"] in ("bet", "raise", "allin") for a in pre):
                self.pfr += 1
            for policy in opponents:
                entry = self.versus[policy]
                entry[0] += float(rewards[seat])
                entry[1] += 1
        if self.hands >= self.block:
            self._emit()

    def _emit(self) -> None:
        per = max(self.seat_hands, 1)
        mbb = 1000.0 / self.bb
        total_actions = max(int(self.action_counts.sum()), 1)
        level = {} if self.level is None else {"level": self.level}
        self.ready.append(
            {
                **level,
                "worker": self.worker,
                "block": self.blocks_emitted,
                "hands": self.hands,
                "seat_hands": self.seat_hands,
                "mbb_raw": round(self.raw / per * mbb, 1),
                "mbb_adjusted": round(self.adjusted / per * mbb, 1),
                "vpip": round(self.vpip / per, 4),
                "pfr": round(self.pfr / per, 4),
                "showdown": round(self.showdown / max(self.hands, 1), 4),
                "allin_adjusted": round(self.adjusted_hands / max(self.hands, 1), 4),
                "decisions_per_seat_hand": round(self.decisions / per, 3),
                "action_freq": [round(int(count) / total_actions, 4) for count in self.action_counts],
                "tables": dict(sorted(self.seat_counts.items())),
                "versus_mbb": {
                    policy: round(total / max(count, 1) * mbb, 1)
                    for policy, (total, count) in sorted(self.versus.items())
                },
            }
        )
        self.blocks_emitted += 1
        self._reset()

    def pop(self) -> list[dict]:
        ready, self.ready = self.ready, []
        return ready


class _Slot:
    __slots__ = ("table", "assign", "steps")

    def __init__(self, table: CashTable) -> None:
        self.table = table
        self.assign: list[str] = []
        self.steps: dict[int, list[tuple]] = {}


class SelfPlayWorker:
    def __init__(self, cfg: TrainConfig, model_config: ModelConfig, worker_id: int = 0, seed: int | None = None) -> None:
        self.cfg = cfg
        self.worker_id = worker_id
        base = cfg.seed if seed is None else seed
        self.rng = np.random.default_rng([base, worker_id])
        self.encoder = Encoder(cfg.raise_fractions, cfg.mc_samples)
        self.fractions = self.encoder.fractions
        self.bank = PolicyBank(self.fractions, self.rng)
        self.model = build_model(model_config)
        self.model_config = model_config
        self.bank.set_net(LEARNER, self.model)
        self.version = 0
        seat_choices = [seats for seats, _ in cfg.seat_weights]
        seat_probs = np.array([weight for _, weight in cfg.seat_weights], dtype=np.float64)
        seat_probs /= seat_probs.sum()
        self.slots = []
        for index in range(cfg.tables_per_actor):
            seats = int(self.rng.choice(seat_choices, p=seat_probs))
            table_seed = int(self.rng.integers(2**31 - 1))
            first_button = int(self.rng.integers(seats))
            self.slots.append(_Slot(CashTable(seats=seats, seed=table_seed, first_button=first_button)))
        self.bot_names = [name for name, _ in cfg.bot_weights]
        bot_probs = np.array([weight for _, weight in cfg.bot_weights], dtype=np.float64)
        self.bot_probs = bot_probs / bot_probs.sum()
        self.league: list[dict] = []
        self.loaded: OrderedDict[str, PolicyValueNet] = OrderedDict()
        self.loaded_weights: np.ndarray = np.zeros(0)
        self.hands_since_resample = 0
        self.finished: list[dict] = []
        self.finished_steps = 0
        self.stats = HandStats(worker_id, cfg.log_every_hands, self.encoder.num_actions)
        self.hands_played = 0

    def set_weights(self, state_dict: dict, version: int) -> None:
        self.model.load_state_dict(state_dict)
        self.version = version

    def set_league(self, entries: list[dict]) -> None:
        self.league = list(entries)
        self._resample_league()

    def _resample_league(self) -> None:
        """Pick the snapshots new hands draw from. Hands already dealt keep their opponents until they end."""
        self.hands_since_resample = 0
        self.loaded.clear()
        self.loaded_weights = np.zeros(0)
        if self.league:
            weights = np.array([entry.get("weight", 1.0) for entry in self.league], dtype=np.float64)
            weights /= weights.sum()
            count = min(self.cfg.max_loaded_snapshots, len(self.league))
            picks = self.rng.choice(len(self.league), size=count, replace=False, p=weights)
            chosen_weights = []
            for pick in picks:
                entry = self.league[int(pick)]
                policy_id = "snap:" + entry["name"]
                model = self.bank.nets.get(policy_id)
                if model is None:
                    model = build_model(self.model_config)
                    model.load_state_dict(load_weights(entry["path"]))
                    self.bank.set_net(policy_id, model)
                self.loaded[policy_id] = model
                chosen_weights.append(weights[int(pick)])
            self.loaded_weights = np.array(chosen_weights) / np.sum(chosen_weights)
        self._release_snapshots()

    def _release_snapshots(self) -> None:
        in_use = {policy for slot in self.slots for policy in slot.assign}
        for policy_id in [name for name in self.bank.nets if name.startswith("snap:")]:
            if policy_id not in self.loaded and policy_id not in in_use:
                self.bank.drop(policy_id)

    def _assign(self, seats: int, progress: float) -> list[str]:
        p_self = lerp(self.cfg.self_play_start, self.cfg.self_play_end, progress)
        p_bot = lerp(self.cfg.bots_start, self.cfg.bots_end, progress)
        if not self.loaded:
            p_self = 1.0 - p_bot
        hero = int(self.rng.integers(seats))
        assign = []
        snapshot_ids = list(self.loaded)
        for seat in range(seats):
            if seat == hero:
                assign.append(LEARNER)
                continue
            roll = self.rng.random()
            if roll < p_self:
                assign.append(LEARNER)
            elif roll < p_self + p_bot:
                assign.append("bot:" + self.bot_names[int(self.rng.choice(len(self.bot_names), p=self.bot_probs))])
            else:
                assign.append(snapshot_ids[int(self.rng.choice(len(snapshot_ids), p=self.loaded_weights))])
        return assign

    def step(self, progress: float = 0.0) -> int:
        """Advance every table by one decision. Returns the number of decisions taken."""
        observations = []
        policy_ids = []
        for slot in self.slots:
            table = slot.table
            if table.to_act is None:
                table.start_hand()
                slot.assign = self._assign(table.n, progress)
                slot.steps = {seat: [] for seat, policy in enumerate(slot.assign) if policy == LEARNER}
            seat = table.to_act
            observations.append(table.observation(seat))
            policy_ids.append(slot.assign[seat])
        batch = quantize(self.encoder.encode_batch(observations))
        chosen, logp = self.bank.decide(policy_ids, batch)
        for index, slot in enumerate(self.slots):
            table = slot.table
            seat = table.to_act
            choice = int(chosen[index])
            if slot.assign[seat] == LEARNER:
                slot.steps[seat].append(
                    (
                        batch["scalars"][index],
                        batch["hand_class"][index],
                        batch["tokens"][index],
                        batch["token_mask"][index],
                        batch["legal"][index],
                        choice,
                        float(logp[index]),
                        self.version,
                    )
                )
                self.stats.record_action(choice)
            table.act(seat, act.decode(choice, observations[index], self.fractions))
            if table.to_act is None:
                self._finish_hand(slot)
        return len(self.slots)

    def _finish_hand(self, slot: _Slot) -> None:
        table = slot.table
        result = table.result()
        public_actions = table.observation(0)["actions"]
        rewards = hand_rewards(
            result,
            public_actions,
            table.n,
            allin_ev=self.cfg.allin_ev,
            rng=self.rng,
            samples=self.cfg.allin_samples,
        )
        for seat, steps in slot.steps.items():
            if not steps:
                continue
            columns = list(zip(*steps))
            episode = {key: np.stack(columns[k]) if k < 5 else np.array(columns[k]) for k, key in enumerate(STEP_KEYS)}
            episode["reward"] = float(rewards[seat]) / STACK
            self.finished.append(episode)
            self.finished_steps += len(steps)
        self.stats.record_hand(slot.assign, result, public_actions, rewards)
        retired = any(policy.startswith("snap:") and policy not in self.loaded for policy in slot.assign)
        slot.steps = {}
        slot.assign = []
        self.hands_played += 1
        self.hands_since_resample += 1
        if self.league and self.hands_since_resample >= 4 * self.cfg.log_every_hands:
            self._resample_league()
        elif retired:
            self._release_snapshots()

    def pop_chunk(self, min_steps: int) -> dict | None:
        if self.finished_steps < min_steps or not self.finished:
            return None
        episodes, self.finished, self.finished_steps = self.finished, [], 0
        return pack_episodes(episodes)


def pack_episodes(episodes: list[dict]) -> dict:
    """Stack episodes into one contiguous chunk. Steps of an episode stay adjacent and in order."""
    lengths = np.array([len(episode["action"]) for episode in episodes], dtype=np.int64)
    total = int(lengths.sum())
    chunk = {key: np.concatenate([episode[key] for episode in episodes]) for key in STEP_KEYS}
    chunk["action"] = chunk["action"].astype(np.int8)
    chunk["logp"] = chunk["logp"].astype(np.float32)
    chunk["version"] = chunk["version"].astype(np.int32)
    chunk["hand_class"] = chunk["hand_class"].astype(np.int16)
    last = np.zeros(total, dtype=bool)
    ends = np.cumsum(lengths) - 1
    last[ends] = True
    reward = np.zeros(total, dtype=np.float32)
    reward[ends] = [episode["reward"] for episode in episodes]
    chunk["last"] = last
    chunk["reward"] = reward
    chunk["episode"] = np.repeat(np.arange(len(episodes), dtype=np.int32), lengths)
    return chunk


def probe_observations(seats: int, hands: int, seed: int) -> list[dict]:
    """First-decision observations from fresh hands, for policy probes in tests and logs."""
    table = CashTable(seats=seats, seed=seed)
    observations = []
    for _ in range(hands):
        table.start_hand()
        observations.append(table.observation(table.to_act))
        while table.to_act is not None:
            legal = table.observation(table.to_act)["legal"]
            table.act(table.to_act, "fold" if "fold" in legal else "check")
    return observations
