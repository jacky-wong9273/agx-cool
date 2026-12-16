"""Self-play for the cash-rnn paradigm: official-shaped views in seating phases.

What changes from `selfplay.py` (cash-nn v1):

- Every table is `table_seats`-max and runs in phases of `phase_hands` hands
  (`official.PhaseContext`). Player ids, `recent`, and the hand counters follow
  the published observation, and the policy behind each player id is fixed for
  the whole phase, so a `recent` read describes an opponent who is still at the
  table, as it does in an official match.
- Each phase is dealt at the published level `blinds` (50/100) or, with
  probability `teacher_share` (ramped down over the run), at `teacher_blinds`
  (100/200, where the cash-nn v1 teacher was trained). In a teacher-level phase
  every learner decision also stores the teacher's v1 inputs, encoded from the
  simulator view the teacher was trained on, for the learner's distillation
  prepass, and the frozen teacher sits in non-learner seats with probability
  `teacher_opponents`.
- The learner and league snapshots read the v2 encoding of the official view;
  scripted bots read its auxiliary features and legal mask; the teacher reads
  the v1 encoding of the simulator view and its own v1 legal mask.
- Rewards are street chip flow (`rewards.street_rewards`), or with
  `reward_mode` "terminal" the v1 terminal result. Either is in units of
  `reward_scale * bb / 100` chips, so a big blind is the same reward at both
  levels.

Like v1, the worker reads the table only through `start_hand`, `to_act`,
`observation`, `act`, and `result`; nothing reads `operator_record`.
"""

from __future__ import annotations

from collections import OrderedDict, defaultdict
from typing import Sequence

import numpy as np
import torch

from poker.sim import CashTable
from poker.train import actions as act
from poker.train import bots
from poker.train.checkpoint import load, load_weights, weights_sha256
from poker.train.config import TrainConfig, lerp, ramp
from poker.train.features import Encoder
from poker.train.features_rnn import EncoderRNN, quantize_v2
from poker.train.model import ModelConfig, PolicyValueNet, batch_to_tensors, build_model
from poker.train.model_rnn import RecurrentConfig, RecurrentPolicyNet, batch_to_tensors_rnn
from poker.train.official import OFFICIAL_BLINDS, PhaseContext, official_view
from poker.train.rewards import chips_added, hand_invested, hand_rewards, street_rewards
from poker.train.selfplay import NET_KEYS, HandStats, quantize

LEARNER = "learner"
TEACHER = "teacher"
RNN_NET_KEYS = ("scalars", "hand_class", "street", "tokens", "token_mask", "legal")
TEACHER_KEYS = tuple("t_" + key for key in NET_KEYS)
STEP_KEYS_RNN = RNN_NET_KEYS + ("action", "logp", "version", "reward", "invested")


def reward_unit(cfg: TrainConfig, bb: int) -> float:
    """Chips per reward unit at a table whose big blind is `bb`."""
    return cfg.reward_scale * bb / OFFICIAL_BLINDS[1]


def load_teacher(path: str, expected_sha256: str = "") -> tuple[PolicyValueNet, dict]:
    """A frozen cash-nn v1 policy from a checkpoint (normally full24h `best.pt`), pinned by weights sha256."""
    payload = load(path)
    if not (isinstance(payload, dict) and "learner" in payload and "meta" in payload):
        raise ValueError(f"teacher {path} is not a poker.train checkpoint with meta")
    meta = payload["meta"]
    model_dict = meta.get("model_config") or {}
    if model_dict.get("arch", "mlp") != "mlp":
        raise ValueError(f"teacher {path} is not a cash-nn v1 checkpoint")
    weights = payload["learner"]["model"]
    sha = weights_sha256(weights)
    if expected_sha256 and sha != expected_sha256:
        raise ValueError(f"teacher {path} weights sha256 {sha} != expected {expected_sha256}")
    model = build_model(ModelConfig(**model_dict))
    model.load_state_dict(weights)
    model.eval()
    for parameter in model.parameters():
        parameter.requires_grad_(False)
    state = meta.get("state") or {}
    info = {
        "path": str(path),
        "weights_sha256": sha,
        "parameters": int(sum(t.numel() for t in weights.values())),
        "preset": (meta.get("config") or {}).get("preset"),
        "encoding_version": meta.get("encoding_version"),
        **{key: state[key] for key in ("updates", "hands", "version") if key in state},
    }
    if meta.get("best_eval"):
        info["best_eval"] = {key: meta["best_eval"].get(key) for key in ("name", "score", "elapsed_hours")}
    return model, info


def _sample(log_probs: np.ndarray, legal: np.ndarray, rng: np.random.Generator, greedy: bool) -> np.ndarray:
    if greedy:
        picks = log_probs.argmax(axis=1)
    else:
        gumbel = -np.log(-np.log(rng.random(log_probs.shape).clip(1e-12, 1 - 1e-12)))
        picks = (log_probs + gumbel).argmax(axis=1)
    bad = ~legal[np.arange(len(picks)), picks]
    if bad.any():
        picks[bad] = np.where(legal[bad], log_probs[bad], -np.inf).argmax(axis=1)
    return picks


class RecurrentBank:
    """Policy id -> decision for recurrent nets, scripted bots, and the v1 teacher."""

    def __init__(self, fractions: Sequence[float], rng: np.random.Generator) -> None:
        self.fractions = tuple(fractions)
        self.rng = rng
        self.nets: dict[str, RecurrentPolicyNet] = {}
        self.teacher: PolicyValueNet | None = None

    def set_net(self, policy_id: str, model: RecurrentPolicyNet) -> None:
        model.eval()
        self.nets[policy_id] = model

    def drop(self, policy_id: str) -> None:
        self.nets.pop(policy_id, None)

    def decide(self, policy_ids: Sequence[str], batch: dict, teacher_batch: dict | None = None,
               teacher_rows: dict[int, int] | None = None, greedy: bool = False) -> tuple[np.ndarray, np.ndarray]:
        count = len(policy_ids)
        chosen = np.zeros(count, dtype=np.int64)
        logp = np.zeros(count, dtype=np.float32)
        groups: dict[str, list[int]] = defaultdict(list)
        for index, policy_id in enumerate(policy_ids):
            groups[policy_id].append(index)
        for policy_id, indices in groups.items():
            if policy_id.startswith("bot:"):
                for index in indices:
                    chosen[index] = bots.choose(policy_id[4:], batch["aux"][index], batch["legal"][index],
                                                self.fractions, self.rng)
                continue
            if policy_id == TEACHER:
                rows = [teacher_rows[index] for index in indices]
                sub = {key: teacher_batch[key][rows] for key in NET_KEYS}
                with torch.inference_mode():
                    logits, _ = self.teacher(**batch_to_tensors(sub))
                legal = sub["legal"]
            else:
                sub = {key: batch[key][indices] for key in RNN_NET_KEYS}
                with torch.inference_mode():
                    logits, _ = self.nets[policy_id](**batch_to_tensors_rnn(sub))
                legal = sub["legal"]
            log_probs = torch.log_softmax(logits, dim=-1).numpy()
            picks = _sample(log_probs, legal, self.rng, greedy)
            chosen[indices] = picks
            logp[indices] = log_probs[np.arange(len(indices)), picks]
        return chosen, logp


class _Slot:
    __slots__ = ("table", "ctx", "assign", "steps", "teacher_level", "bb")

    def __init__(self, table: CashTable, ctx: PhaseContext) -> None:
        self.table = table
        self.ctx = ctx
        self.assign: list[str] = []
        self.steps: dict[int, list[dict]] = {}
        self.teacher_level = False
        self.bb = OFFICIAL_BLINDS[1]


class RecurrentSelfPlayWorker:
    def __init__(self, cfg: TrainConfig, model_config: RecurrentConfig, worker_id: int = 0, seed: int | None = None,
                 teacher: PolicyValueNet | None = None) -> None:
        self.cfg = cfg
        self.worker_id = worker_id
        base = cfg.seed if seed is None else seed
        self.rng = np.random.default_rng([base, worker_id])
        self.encoder = EncoderRNN(cfg.raise_fractions, cfg.mc_samples, ban_free_fold=cfg.ban_free_fold)
        self.teacher_encoder = Encoder(cfg.raise_fractions, cfg.mc_samples) if teacher is not None else None
        self.fractions = self.encoder.fractions
        self.bank = RecurrentBank(self.fractions, self.rng)
        self.bank.teacher = teacher
        self.model = build_model(model_config)
        self.model_config = model_config
        self.bank.set_net(LEARNER, self.model)
        self.version = 0
        seats = cfg.table_seats if cfg.table_seats > 0 else 6
        self.slots = []
        for _ in range(cfg.tables_per_actor):
            table = CashTable(seats=seats, seed=int(self.rng.integers(2**31 - 1)),
                              first_button=int(self.rng.integers(seats)), blinds=tuple(cfg.blinds))
            ctx = PhaseContext(seats, np.random.default_rng(int(self.rng.integers(2**31 - 1))),
                               rotation=int(self.rng.integers(6)), hands_per_rotation=cfg.phase_hands)
            ctx.rotation_hand = int(self.rng.integers(cfg.phase_hands))
            self.slots.append(_Slot(table, ctx))
        self.bot_names = [name for name, _ in cfg.bot_weights]
        bot_probs = np.array([weight for _, weight in cfg.bot_weights], dtype=np.float64)
        self.bot_probs = bot_probs / bot_probs.sum()
        self.league: list[dict] = []
        self.loaded: OrderedDict[str, RecurrentPolicyNet] = OrderedDict()
        self.loaded_weights: np.ndarray = np.zeros(0)
        self.hands_since_resample = 0
        self.finished: list[dict] = []
        self.finished_steps = 0
        self.stats = HandStats(worker_id, cfg.log_every_hands, self.encoder.num_actions, bb=cfg.blinds[1],
                               level="official")
        self.teacher_stats = HandStats(worker_id, cfg.log_every_hands, self.encoder.num_actions,
                                       bb=cfg.teacher_blinds[1], level="teacher")
        self.hands_played = 0

    def set_weights(self, state_dict: dict, version: int) -> None:
        self.model.load_state_dict(state_dict)
        self.version = version

    def set_league(self, entries: list[dict]) -> None:
        self.league = list(entries)
        self._resample_league()

    def _resample_league(self) -> None:
        """Pick the snapshots new phases draw from. Phases already seated keep their opponents."""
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

    def teacher_share(self, progress: float) -> float:
        if self.bank.teacher is None:
            return 0.0
        return ramp(self.cfg.teacher_share_start, self.cfg.teacher_share_end, self.cfg.teacher_share_until, progress)

    def _seat_phase(self, slot: _Slot, progress: float) -> None:
        """Level and seat policies for a new phase. One learner seat is guaranteed."""
        cfg = self.cfg
        slot.teacher_level = bool(self.rng.random() < self.teacher_share(progress))
        blinds = tuple(cfg.teacher_blinds) if slot.teacher_level else tuple(cfg.blinds)
        slot.table.blinds = blinds
        slot.bb = blinds[1]
        seats = slot.table.n
        p_self = lerp(cfg.self_play_start, cfg.self_play_end, progress)
        p_bot = lerp(cfg.bots_start, cfg.bots_end, progress)
        p_teacher = cfg.teacher_opponents if slot.teacher_level else 0.0
        if not self.loaded:
            p_self = 1.0 - p_bot
        hero = int(self.rng.integers(seats))
        snapshot_ids = list(self.loaded)
        assign = []
        for seat in range(seats):
            if seat == hero:
                assign.append(LEARNER)
                continue
            if self.rng.random() < p_teacher:
                assign.append(TEACHER)
                continue
            roll = self.rng.random()
            if roll < p_self:
                assign.append(LEARNER)
            elif roll < p_self + p_bot:
                assign.append("bot:" + self.bot_names[int(self.rng.choice(len(self.bot_names), p=self.bot_probs))])
            else:
                assign.append(snapshot_ids[int(self.rng.choice(len(snapshot_ids), p=self.loaded_weights))])
        slot.assign = assign

    def step(self, progress: float = 0.0) -> int:
        """Advance every table by one decision. Returns the number of decisions taken."""
        observations, views, policy_ids = [], [], []
        for slot in self.slots:
            table = slot.table
            if table.to_act is None:
                if slot.ctx.start_hand() or not slot.assign:
                    self._seat_phase(slot, progress)
                table.start_hand()
                slot.steps = {seat: [] for seat, policy in enumerate(slot.assign) if policy == LEARNER}
            obs = table.observation(table.to_act)
            observations.append(obs)
            views.append(official_view(obs, slot.ctx))
            policy_ids.append(slot.assign[table.to_act])
        batch = quantize_v2(self.encoder.encode_batch(views))
        teacher_batch, teacher_rows = None, {}
        if self.teacher_encoder is not None:
            wanted = [index for index, slot in enumerate(self.slots)
                      if slot.teacher_level and policy_ids[index] in (LEARNER, TEACHER)]
            if wanted:
                teacher_batch = quantize(self.teacher_encoder.encode_batch([observations[i] for i in wanted]))
                teacher_rows = {index: row for row, index in enumerate(wanted)}
        chosen, logp = self.bank.decide(policy_ids, batch, teacher_batch, teacher_rows)
        for index, slot in enumerate(self.slots):
            table = slot.table
            seat = table.to_act
            choice = int(chosen[index])
            action = act.decode(choice, observations[index], self.fractions)
            if slot.assign[seat] == LEARNER:
                added, kind = chips_added(observations[index], action)
                step = {key: batch[key][index] for key in RNN_NET_KEYS}
                step.update(action=choice, logp=float(logp[index]), version=self.version, added=added, kind=kind,
                            invested=float(observations[index]["me"]["invested"]))
                if index in teacher_rows:
                    step["teacher"] = {key: teacher_batch[key[2:]][teacher_rows[index]] for key in TEACHER_KEYS}
                slot.steps[seat].append(step)
                (self.teacher_stats if slot.teacher_level else self.stats).record_action(choice)
            table.act(seat, action)
            if table.to_act is None:
                self._finish_hand(slot)
        return len(self.slots)

    def _finish_hand(self, slot: _Slot) -> None:
        table = slot.table
        cfg = self.cfg
        result = table.result()
        public_actions = table.observation(0)["actions"]
        adjusted = hand_rewards(result, public_actions, table.n, allin_ev=cfg.allin_ev, rng=self.rng,
                                samples=cfg.allin_samples)
        invested = hand_invested(result)
        unit = reward_unit(cfg, slot.bb)
        for seat, steps in slot.steps.items():
            if not steps:
                continue
            if cfg.reward_mode == "street":
                rewards = street_rewards([s["added"] for s in steps], [s["kind"] for s in steps],
                                         float(adjusted[seat] + invested[seat]), unit, cfg.fold_reward, cfg.check_bonus)
            else:
                rewards = np.zeros(len(steps))
                rewards[-1] = float(adjusted[seat]) / unit
            episode = {key: np.stack([s[key] for s in steps]) for key in RNN_NET_KEYS}
            episode["action"] = np.array([s["action"] for s in steps])
            episode["logp"] = np.array([s["logp"] for s in steps])
            episode["version"] = np.array([s["version"] for s in steps])
            episode["reward"] = rewards.astype(np.float32)
            episode["invested"] = np.array([s["invested"] for s in steps], dtype=np.float32) / unit
            if "teacher" in steps[0]:
                episode["teacher"] = {key: np.stack([s["teacher"][key] for s in steps]) for key in TEACHER_KEYS}
            self.finished.append(episode)
            self.finished_steps += len(steps)
        (self.teacher_stats if slot.teacher_level else self.stats).record_hand(slot.assign, result, public_actions,
                                                                              adjusted)
        slot.ctx.finish_hand(result)
        retired = any(policy.startswith("snap:") and policy not in self.loaded for policy in slot.assign)
        slot.steps = {}
        if slot.ctx.rotation_hand >= cfg.phase_hands:
            slot.assign = []
        self.hands_played += 1
        self.hands_since_resample += 1
        if self.league and self.hands_since_resample >= 4 * cfg.log_every_hands:
            self._resample_league()
        elif retired and not slot.assign:
            self._release_snapshots()

    def pop_stats(self) -> list[dict]:
        return self.stats.pop() + self.teacher_stats.pop()

    def pop_chunk(self, min_steps: int) -> dict | None:
        if self.finished_steps < min_steps or not self.finished:
            return None
        episodes, self.finished, self.finished_steps = self.finished, [], 0
        return pack_episodes_rnn(episodes)


def pack_episodes_rnn(episodes: list[dict]) -> dict:
    """Stack episodes into one chunk. Steps of an episode stay adjacent and in order.

    `last` marks each episode's final step; `cut` marks a step whose next step in the
    episode is on a later street. Teacher inputs (`t_*`) are stored only for rows with
    `teacher` set, in row order.
    """
    lengths = np.array([len(episode["action"]) for episode in episodes], dtype=np.int64)
    total = int(lengths.sum())
    chunk = {key: np.concatenate([episode[key] for episode in episodes]) for key in STEP_KEYS_RNN}
    chunk["action"] = chunk["action"].astype(np.int8)
    chunk["logp"] = chunk["logp"].astype(np.float32)
    chunk["version"] = chunk["version"].astype(np.int32)
    chunk["hand_class"] = chunk["hand_class"].astype(np.int16)
    chunk["street"] = chunk["street"].astype(np.int8)
    last = np.zeros(total, dtype=bool)
    last[np.cumsum(lengths) - 1] = True
    street = chunk["street"].astype(np.int64)
    cut = np.zeros(total, dtype=bool)
    cut[:-1] = (street[1:] != street[:-1]) & ~last[:-1]
    chunk["last"] = last
    chunk["cut"] = cut
    chunk["episode"] = np.repeat(np.arange(len(episodes), dtype=np.int32), lengths)
    chunk["teacher"] = np.repeat(np.array(["teacher" in episode for episode in episodes], dtype=bool), lengths)
    taught = [episode["teacher"] for episode in episodes if "teacher" in episode]
    for key in TEACHER_KEYS:
        if taught:
            chunk[key] = np.concatenate([item[key] for item in taught])
        else:
            chunk[key] = None
    if taught:
        chunk["t_hand_class"] = chunk["t_hand_class"].astype(np.int16)
    return chunk
