"""Encoder for the cash-rnn paradigm (encoding version 2) on the published observation.

Input: an rsi-poker-4.1 observation as agx.cool sends it (`official.official_view`
builds the same shape from `poker.sim`). The encoder reads these keys and
nothing else:

- top level: `seat`, `street`, `button`, `pot`, `level`, `startingStack`,
  `me`, `board`, `players`, `actions`, `toCall`, `minRaiseTo`, `maxRaiseTo`,
  `canRaise`, `legal`, `rotationHand`, `recent`
- `me`: `cards`, `stack`, `bet`, `invested`
- each player: `seat`, `player`, `stack`, `bet`, `invested`, `state`
- each action: `seat`, `street`, `type`, `to`
- each `recent` entry: `winners[].player`, `winners[].amount`,
  `shown[].player`, `shown[].cards`, `shown[].rank`

`hand`, `rotation`, `rules`, positions, and the actor `player` of an action
are not read. Everything in `recent` is public and from the current seating
phase only (the platform clears it at each boundary).

Output per decision:

- `scalars` (float32, `SCALAR_DIM_V2`): the v1 scalar block (`features.py`)
  with two changes, then `EXTRA_FIELDS`:
  - hs is `equity.postflop_strength_mc`'s sampled value, not the exact one
  - the two minRaiseTo features are 0 when `canRaise` is false (the guide:
    "use only when raising is permitted")
- `hand_class`, `legal` (the v1 mask plus the free-check fold ban), `aux`
  (the v1 layout, for the scripted bots)
- `street` (0..3): selects the street-specialized policy and value heads
- `tokens` (`MAX_TOKENS_V2` x `TOKEN_DIM_V2`) and `token_mask`: the most
  recent public actions, left-aligned, `TOKEN_FIELDS_V2`
"""

from __future__ import annotations

import math
from typing import Mapping, Sequence

import numpy as np

from poker.sim.cards import parse_card
from poker.train import actions as act
from poker.train import equity
from poker.train.fasteval import rank_hands
from poker.train.features import AUX_DIM, MAX_SEATS, SCALAR_DIM, TYPE_INDEX, Encoder, seat_count

ENCODING_VERSION_V2 = 2
MAX_TOKENS_V2 = 48
TOKEN_FIELDS_V2 = (
    "relative_seat",      # (actor - me) % seats, integer code 0..5
    "button_distance",    # (actor - button) % seats, integer code 0..5
    "street",             # integer code 0..3
    "type",               # OFFICIAL_TYPES index, integer code 0..4
    "to_stack",           # street total / starting stack
    "added_stack",        # chips added by this action / starting stack
    "log_added_pot",      # log1p(added / pot before the action)
    "log_increase_pot",   # log1p(raise over the current bet / pot before the action)
    "pot_stack",          # pot before the action / starting stack
    "allin_after",        # 1 if the actor has no chips left afterwards
    "hand_index",         # min(index in the hand, 48) / 48
    "street_index",       # min(index within its street, 16) / 16
    "log_to_bb",          # log1p(street total / big blind) / 6
)
TOKEN_DIM_V2 = len(TOKEN_FIELDS_V2)
OFFICIAL_TYPES = ("fold", "check", "call", "bet", "raise")
TOKEN_CODES_V2 = (6, 6, 4, len(OFFICIAL_TYPES))
READ_FIELDS = ("won", "won_uncontested", "showed", "won_amount", "shown_percentile", "weak_showdowns")
EXTRA_FIELDS = (
    "stack_bb_100", "log_effective_bb", "log_stack_bb", "log_to_call_bb",
    "my_actions", "hand_actions", "street_actions", "my_street_actions",
    "rotation_hand", "recent_hands", "recent_showdowns",
) + tuple(f"opp{k}_{name}" for k in range(1, MAX_SEATS) for name in READ_FIELDS)
EXTRA_DIM = len(EXTRA_FIELDS)
SCALAR_DIM_V2 = SCALAR_DIM + EXTRA_DIM
# The v1 global block's minRaiseTo / stack and log1p((minRaiseTo - curbet) / pot) columns.
MIN_RAISE_COLUMNS = (32, 33)
WEAK_RANKS = frozenset({"high_card", "pair"})
READ_KEYS_V2 = frozenset(
    {
        "seat", "street", "button", "pot", "level", "startingStack", "me", "board", "players", "actions",
        "toCall", "minRaiseTo", "maxRaiseTo", "canRaise", "legal", "rotationHand", "recent",
    }
)
PLAYER_READ_KEYS_V2 = frozenset({"seat", "player", "stack", "bet", "invested", "state"})


def official_type(token: Mapping) -> int:
    """OFFICIAL_TYPES index of a replayed action. A simulator `allin` maps as `official.py` does."""
    kind = token["type"]
    if kind != TYPE_INDEX["allin"]:
        return kind
    if token["increase"] <= 0:
        return OFFICIAL_TYPES.index("call")
    return OFFICIAL_TYPES.index("bet" if token["to"] - token["increase"] == 0 else "raise")


class EncoderRNN(Encoder):
    """v1 public and strength blocks, sampled hs, opponent reads, and recurrent-history tokens."""

    def __init__(self, fractions: Sequence[float] = act.DEFAULT_RAISE_FRACTIONS, mc_samples: int = 64,
                 cache_size: int = 200_000, ban_free_fold: bool = True) -> None:
        super().__init__(fractions, mc_samples, cache_size)
        self.ban_free_fold = ban_free_fold
        self.scalar_dim = SCALAR_DIM_V2

    def encode_batch(self, observations: Sequence[Mapping]) -> dict:
        count = len(observations)
        scalars = np.zeros((count, SCALAR_DIM_V2), dtype=np.float32)
        hand_class = np.zeros(count, dtype=np.int64)
        street = np.zeros(count, dtype=np.int64)
        tokens = np.zeros((count, MAX_TOKENS_V2, TOKEN_DIM_V2), dtype=np.float32)
        token_mask = np.zeros((count, MAX_TOKENS_V2), dtype=bool)
        legal = np.zeros((count, self.num_actions), dtype=bool)
        aux = np.zeros((count, AUX_DIM), dtype=np.float32)
        rows = []
        pending: dict[int, list[int]] = {3: [], 4: [], 5: []}
        for index, obs in enumerate(observations):
            row = self._encode_public(obs)
            rows.append(row)
            hand_class[index] = row["hand_class"]
            street[index] = row["street_id"]
            legal[index] = act.legal_mask(obs, self.fractions, ban_free_fold=self.ban_free_fold)
            if not obs["canRaise"]:
                for column in MIN_RAISE_COLUMNS:
                    row["globals"][column] = 0.0
            if row["board"]:
                pending[len(row["board"])].append(index)
            fields = _token_fields(obs, row["history"])
            if fields:
                tokens[index, :len(fields)] = fields
                token_mask[index, :len(fields)] = True
            scalars[index, SCALAR_DIM:] = self._extras(obs, row)
        strength = np.zeros((count, 3), dtype=np.float32)
        made = np.full(count, -1, dtype=np.int64)
        for board_len, indices in pending.items():
            if indices:
                holes = [rows[i]["hole"] for i in indices]
                boards = [rows[i]["board"] for i in indices]
                strength[indices] = self._postflop(holes, boards, [rows[i]["opponents"] for i in indices])
                made[indices] = rank_hands(np.concatenate([np.array(holes), np.array(boards)], axis=1))
        for index, row in enumerate(rows):
            self._finish(row, strength[index], int(made[index]), scalars[index, :SCALAR_DIM], aux[index])
        return {
            "scalars": scalars,
            "hand_class": hand_class,
            "street": street,
            "tokens": tokens,
            "token_mask": token_mask,
            "legal": legal,
            "aux": aux,
        }

    def _postflop(self, holes: list, boards: list, opponents: list) -> np.ndarray:
        out = np.zeros((len(holes), 3), dtype=np.float32)
        missing, keys = [], []
        for position, (hole, board, opp) in enumerate(zip(holes, boards, opponents)):
            key = (tuple(sorted(hole)), tuple(sorted(board)), opp)
            keys.append(key)
            cached = self._strength_cache.get(key)
            if cached is None:
                missing.append(position)
            else:
                out[position] = cached
        if missing:
            computed = equity.postflop_strength_mc(
                np.array([holes[i] for i in missing]),
                np.array([boards[i] for i in missing]),
                np.array([opponents[i] for i in missing]),
                samples=self.mc_samples,
            )
            if len(self._strength_cache) > self.cache_size:
                self._strength_cache.clear()
            for slot, position in enumerate(missing):
                out[position] = computed[slot]
                self._strength_cache[keys[position]] = computed[slot]
        return out

    def _extras(self, obs: Mapping, row: Mapping) -> list[float]:
        n = seat_count(obs)
        me = obs["seat"]
        su = float(obs["startingStack"])
        bb = float(obs["level"]["bb"])
        tok = row["history"]["tokens"]
        street_id = row["street_id"]
        mine = [item for item in tok if item["seat"] == me]
        out = [
            su / bb / 100.0,
            math.log1p(max(row["effective"], 0.0) / bb) / 5.0,
            math.log1p(row["my_stack"] / bb) / 5.0,
            math.log1p(row["to_call"] / bb) / 5.0,
            min(len(mine), 8) / 8.0,
            min(len(tok), MAX_TOKENS_V2) / MAX_TOKENS_V2,
            min(sum(1 for item in tok if item["street"] == street_id), 16) / 16.0,
            min(sum(1 for item in mine if item["street"] == street_id), 4) / 4.0,
        ]
        recent = obs.get("recent") or []
        out += [
            obs.get("rotationHand", 0) / 40.0,
            len(recent) / 3.0,
            sum(1 for entry in recent if entry["shown"]) / 3.0,
        ]
        players = obs["players"]
        for offset in range(1, MAX_SEATS):
            if offset >= n or "player" not in players[(me + offset) % n]:
                out += [0.0] * len(READ_FIELDS)
                continue
            out += self._reads(players[(me + offset) % n]["player"], recent, su)
        return out

    def _reads(self, player: int, recent: Sequence[Mapping], su: float) -> list[float]:
        won = uncontested = showed = weak = 0
        amount = 0.0
        percentiles = []
        for entry in recent:
            paid = [row["amount"] for row in entry["winners"] if row["player"] == player]
            if paid:
                won += 1
                amount += sum(paid)
                if not entry["shown"]:
                    uncontested += 1
            for row in entry["shown"]:
                if row["player"] != player:
                    continue
                showed += 1
                weak += row["rank"] in WEAK_RANKS
                first, second = (parse_card(card) for card in row["cards"])
                percentiles.append(float(self._percentile[equity.hand_class(first, second)]))
        return [
            won / 3.0,
            uncontested / 3.0,
            showed / 3.0,
            min(amount / su, 3.0) / 3.0,
            float(np.mean(percentiles)) if percentiles else 0.0,
            weak / 3.0,
        ]


def _token_fields(obs: Mapping, history: Mapping) -> list[tuple]:
    n = seat_count(obs)
    me = obs["seat"]
    button = obs["button"]
    su = float(obs["startingStack"])
    bb = float(obs["level"]["bb"])
    tok = history["tokens"]
    street_counts = [0, 0, 0, 0]
    fields = []
    for index, item in enumerate(tok):
        pot_before = max(item["pot_before"], 1)
        fields.append(
            (
                (item["seat"] - me) % n,
                (item["seat"] - button) % n,
                item["street"],
                official_type(item),
                item["to"] / su,
                item["added"] / su,
                math.log1p(item["added"] / pot_before),
                math.log1p(item["increase"] / pot_before),
                item["pot_before"] / su,
                float(item["allin_after"]),
                min(index, MAX_TOKENS_V2) / MAX_TOKENS_V2,
                min(street_counts[item["street"]], 16) / 16.0,
                math.log1p(item["to"] / bb) / 6.0,
            )
        )
        street_counts[item["street"]] += 1
    return fields[-MAX_TOKENS_V2:]


def quantize_v2(batch: dict) -> dict:
    """float16 features, as `selfplay.quantize` does for v1, so actors and the learner see identical inputs."""
    out = dict(batch)
    out["scalars"] = batch["scalars"].astype(np.float16)
    out["tokens"] = batch["tokens"].astype(np.float16)
    return out
