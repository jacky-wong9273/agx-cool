"""Leak-free observation encoder for the cash-table policy.

The only input is the dict returned by `CashTable.observation(seat)` /
`Hand.observation(seat)`. The encoder reads these keys and nothing else:

- top level: `seats`, `seat`, `street`, `button`, `pot`, `level`,
  `startingStack`, `me`, `board`, `players`, `actions`, `toCall`,
  `minRaiseTo`, `maxRaiseTo`, `canRaise`, `legal`
- `me`: `cards`, `stack`, `bet`, `invested`
- each player: `seat`, `stack`, `bet`, `invested`, `state`
- each action: `seat`, `street`, `type`, `to`

`hand` (the session hand counter), `position` strings, and terminal-only keys
are not read. `test_features` checks the read set, and checks that two deals
which differ only in cards the seat cannot see produce byte-identical
encodings at every decision.

Output per decision (see `ENCODING_VERSION`):

- `scalars` (float32, `SCALAR_DIM`): table geometry, pot odds, per-seat public
  state in seat order starting from the acting seat, betting-history counts,
  engineered hand-strength and draw features, and 52-card hole/board planes
- `hand_class` (int): 169-grid starting hand index
- `tokens` (float32, `MAX_TOKENS` x `TOKEN_DIM`) and `token_mask`: the most
  recent public actions, left-aligned, each with actor, street, type codes and
  exact sizes relative to the pot at that moment (`TOKEN_FIELDS`)
- `legal` (bool, action count): the discrete legal mask from `actions.py`
"""

from __future__ import annotations

import math
from typing import Mapping, Sequence

import numpy as np

from poker.sim.cards import parse_card
from poker.train import actions as act
from poker.train import equity
from poker.train.fasteval import CATEGORY_SHIFT, rank_hands

ENCODING_VERSION = 1
STREETS = ("preflop", "flop", "turn", "river")
STREET_INDEX = {name: index for index, name in enumerate(STREETS)}
BOARD_LEN = {"preflop": 0, "flop": 3, "turn": 4, "river": 5}
ACTION_TYPES = ("fold", "check", "call", "bet", "raise", "allin")
TYPE_INDEX = {name: index for index, name in enumerate(ACTION_TYPES)}
STATES = ("in", "allin", "folded")
MAX_SEATS = 6
MAX_TOKENS = 32
TOKEN_FIELDS = (
    "relative_seat",      # (actor - me) % seats, integer code 0..5
    "button_distance",    # (actor - button) % seats, integer code 0..5
    "street",             # integer code 0..3
    "type",               # ACTION_TYPES index, integer code 0..5
    "to_stack",           # street total / starting stack
    "added_stack",        # chips added by this action / starting stack
    "log_added_pot",      # log1p(added / pot before the action)
    "log_increase_pot",   # log1p(raise over the current bet / pot before the action)
    "pot_stack",          # pot before the action / starting stack
    "allin_after",        # 1 if the actor has no chips left afterwards
)
TOKEN_DIM = len(TOKEN_FIELDS)
TOKEN_CODES = (6, 6, 4, 6)
SEAT_DIM = 1 + 3 + 6 + 3 + 1 + 3 + 7
READ_KEYS = frozenset(
    {
        "seats", "seat", "street", "button", "pot", "level", "startingStack", "me",
        "board", "players", "actions", "toCall", "minRaiseTo", "maxRaiseTo",
        "canRaise", "legal",
    }
)
ME_READ_KEYS = frozenset({"cards", "stack", "bet", "invested"})
PLAYER_READ_KEYS = frozenset({"seat", "stack", "bet", "invested", "state"})
ACTION_READ_KEYS = frozenset({"seat", "street", "type", "to"})


def _log_ratio(value: float, base: float) -> float:
    return math.log1p(max(value, 0.0) / max(base, 1.0))


def _one_hot(index: int, size: int) -> list[float]:
    row = [0.0] * size
    if 0 <= index < size:
        row[index] = 1.0
    return row


def seat_count(obs: Mapping) -> int:
    """`seats` on a `poker.sim` view; the published observation has no such key, only six `players` rows."""
    return obs["seats"] if "seats" in obs else len(obs["players"])


def replay_public(obs: Mapping) -> dict:
    """Rebuild per-action pot geometry and per-seat history from public facts.

    Blinds come from `level` and the button. Each seat's starting chips are
    `stack + invested`, which the simulator conserves within a hand. The
    replayed `invested` must equal the observation's; a mismatch raises.
    """
    n = seat_count(obs)
    button = obs["button"]
    players = obs["players"]
    start = [players[seat]["stack"] + players[seat]["invested"] for seat in range(n)]
    invested = [0] * n
    bet = [0] * n
    for seat, blind in (((button + 1) % n, obs["level"]["sb"]), ((button + 2) % n, obs["level"]["bb"])):
        posted = min(blind, start[seat])
        invested[seat] += posted
        bet[seat] += posted
    curbet = max(bet)
    street = "preflop"
    tokens = []
    aggressive = [[0] * 4 for _ in range(n)]
    calls = [0] * n
    vpip = [False] * n
    last_type = [-1] * n
    street_raises = [0, 0, 0, 0]
    street_calls = [0, 0, 0, 0]
    street_checks = [0, 0, 0, 0]
    last_aggressor = [-1, -1, -1, -1]
    for action in obs["actions"]:
        if action["street"] != street:
            street = action["street"]
            bet = [0] * n
            curbet = 0
        seat = action["seat"]
        kind = action["type"]
        total = action["to"]
        street_id = STREET_INDEX[street]
        pot_before = sum(invested)
        added = max(total - bet[seat], 0)
        increase = max(total - curbet, 0)
        tokens.append(
            {
                "seat": seat,
                "street": street_id,
                "type": TYPE_INDEX[kind],
                "to": total,
                "added": added,
                "increase": increase,
                "pot_before": pot_before,
                "allin_after": start[seat] - (invested[seat] + added) <= 0 and kind != "fold",
            }
        )
        invested[seat] += added
        bet[seat] = max(bet[seat], total)
        if kind in ("bet", "raise") or (kind == "allin" and increase > 0):
            aggressive[seat][street_id] += 1
            street_raises[street_id] += 1
            last_aggressor[street_id] = seat
        elif kind == "call" or kind == "allin":
            calls[seat] += 1
            street_calls[street_id] += 1
        elif kind == "check":
            street_checks[street_id] += 1
        if street_id == 0 and kind in ("call", "bet", "raise", "allin"):
            vpip[seat] = True
        last_type[seat] = TYPE_INDEX[kind]
        curbet = max(curbet, total)
    for seat in range(n):
        if invested[seat] != players[seat]["invested"]:
            raise ValueError("public replay does not match the observation")
    return {
        "start": start,
        "tokens": tokens,
        "aggressive": aggressive,
        "calls": calls,
        "vpip": vpip,
        "last_type": last_type,
        "street_raises": street_raises,
        "street_calls": street_calls,
        "street_checks": street_checks,
        "last_aggressor": last_aggressor,
    }


_STRAIGHT_WINDOWS = tuple(sum(1 << rank for rank in range(high - 4, high + 1)) for high in range(12, 3, -1)) + (
    (1 << 12) | 0b1111,
)


def _rank_mask(ranks) -> int:
    mask = 0
    for rank in ranks:
        mask |= 1 << rank
    return mask


def _straight_in(mask: int) -> bool:
    for window in _STRAIGHT_WINDOWS:
        if mask & window == window:
            return True
    return False


def _window_max(mask: int) -> int:
    """Most distinct ranks inside any 5-rank straight window (ace plays low too)."""
    return max((mask & window).bit_count() for window in _STRAIGHT_WINDOWS)


def _board_category(board_ranks: list[int]) -> int:
    """0 none, 1 pair, 2 two pair, 3 trips, 4 full house or quads, from board ranks alone."""
    counts = sorted((board_ranks.count(rank) for rank in set(board_ranks)), reverse=True)
    if not counts:
        return 0
    if counts[0] >= 4 or (counts[0] == 3 and len(counts) > 1 and counts[1] >= 2):
        return 4
    if counts[0] == 3:
        return 3
    if counts[0] == 2 and len(counts) > 1 and counts[1] == 2:
        return 2
    if counts[0] == 2:
        return 1
    return 0


def _card_features(hole: list[int], board: list[int], made_value: int | None) -> list[float]:
    """Made-hand, draw, and board-texture features. 40 values."""
    hole_ranks = [card % 13 for card in hole]
    hole_suits = [card // 13 for card in hole]
    board_ranks = [card % 13 for card in board]
    board_suits = [card // 13 for card in board]
    high, low = max(hole_ranks), min(hole_ranks)
    out = _one_hot(high, 13) + _one_hot(low, 13)
    out += [float(hole_suits[0] == hole_suits[1]), float(high == low)]
    if not board:
        return out + [0.0] * 12
    category = made_value >> CATEGORY_SHIFT if made_value is not None else 0
    board_cat = _board_category(board_ranks)
    top = max(board_ranks)
    distinct_board = sorted(set(board_ranks), reverse=True)
    all_ranks = set(hole_ranks) | set(board_ranks)
    suit_all = [hole_suits.count(s) + board_suits.count(s) for s in range(4)]
    open_board = len(board) < 5
    flush_draw = nut_flush_draw = backdoor = 0.0
    for suit in range(4):
        mine_in_suit = [rank for rank, s in zip(hole_ranks, hole_suits) if s == suit]
        if not mine_in_suit:
            continue
        if open_board and suit_all[suit] == 4:
            flush_draw = 1.0
            board_in_suit = {r for r, s in zip(board_ranks, board_suits) if s == suit}
            nut_rank = max(r for r in range(13) if r not in board_in_suit)
            if max(mine_in_suit) == nut_rank:
                nut_flush_draw = 1.0
        if len(board) == 3 and suit_all[suit] == 3:
            backdoor = 1.0
    straight_outs = 0
    all_mask = _rank_mask(all_ranks)
    if open_board and not _straight_in(all_mask):
        board_mask = _rank_mask(board_ranks)
        for rank in range(13):
            bit = 1 << rank
            if all_mask & bit:
                continue
            if _straight_in(all_mask | bit) and not _straight_in(board_mask | bit):
                straight_outs += 1
    overpair = top_pair = middle_pair = weak_pair = underpair = 0.0
    kicker = 0.0
    if high == low:
        if high > top:
            overpair = 1.0
        elif high < top and high not in board_ranks:
            underpair = 1.0
    for rank, other in ((hole_ranks[0], hole_ranks[1]), (hole_ranks[1], hole_ranks[0])):
        if rank in board_ranks and high != low:
            if rank == top:
                top_pair = 1.0
                kicker = max(kicker, other / 12.0)
            elif len(distinct_board) > 1 and rank == distinct_board[1]:
                middle_pair = 1.0
            else:
                weak_pair = 1.0
    out += [
        float(category > board_cat or (category >= 1 and board_cat == 0)),
        flush_draw,
        nut_flush_draw,
        backdoor,
        min(straight_outs, 2) / 2.0,
        sum(1 for rank in hole_ranks if rank > top) / 2.0,
        overpair,
        top_pair,
        kicker,
        middle_pair,
        weak_pair,
        underpair,
    ]
    return out


def _texture(board: list[int]) -> list[float]:
    """Board texture. 10 values, zeros preflop."""
    if not board:
        return [0.0] * 10
    ranks = [card % 13 for card in board]
    suits = [card // 13 for card in board]
    max_suit = max(suits.count(s) for s in range(4))
    window = _window_max(_rank_mask(ranks))
    return [
        max(ranks) / 12.0,
        len(set(ranks)) / 5.0,
        *_one_hot(_board_category(ranks), 5),
        float(max_suit >= 3),
        float(max_suit >= 4),
        float(window >= 3) + float(window >= 4),
    ]


class Encoder:
    """Batch encoder. Holds only caches of pure functions of observed cards."""

    def __init__(self, fractions: Sequence[float] = act.DEFAULT_RAISE_FRACTIONS, mc_samples: int = 64,
                 cache_size: int = 200_000) -> None:
        self.fractions = tuple(fractions)
        self.num_actions = act.num_actions(self.fractions)
        self.mc_samples = mc_samples
        self.cache_size = cache_size
        self._strength_cache: dict[tuple, np.ndarray] = {}
        self._preflop = equity.preflop_table()
        self._percentile = equity.preflop_percentile()
        self.scalar_dim = SCALAR_DIM

    def encode(self, obs: Mapping) -> dict:
        batch = self.encode_batch([obs])
        return {key: value[0] for key, value in batch.items() if isinstance(value, np.ndarray)}

    def encode_batch(self, observations: Sequence[Mapping]) -> dict:
        count = len(observations)
        scalars = np.zeros((count, self.scalar_dim), dtype=np.float32)
        hand_class = np.zeros(count, dtype=np.int64)
        tokens = np.zeros((count, MAX_TOKENS, TOKEN_DIM), dtype=np.float32)
        token_mask = np.zeros((count, MAX_TOKENS), dtype=bool)
        legal = np.zeros((count, self.num_actions), dtype=bool)
        aux = np.zeros((count, AUX_DIM), dtype=np.float32)
        rows = []
        pending: dict[int, list[int]] = {3: [], 4: [], 5: []}
        token_rows: list[int] = []
        token_slots: list[int] = []
        token_fields: list[tuple] = []
        for index, obs in enumerate(observations):
            row = self._encode_public(obs)
            rows.append(row)
            hand_class[index] = row["hand_class"]
            legal[index] = act.legal_mask(obs, self.fractions)
            if row["board"]:
                pending[len(row["board"])].append(index)
            for slot, fields in enumerate(row["tokens"]):
                token_rows.append(index)
                token_slots.append(slot)
                token_fields.append(fields)
        if token_fields:
            _fill_tokens(tokens, token_mask, np.array(token_rows), np.array(token_slots),
                         np.array(token_fields, dtype=np.float64))
        strength = np.zeros((count, 3), dtype=np.float32)
        made = np.full(count, -1, dtype=np.int64)
        for board_len, indices in pending.items():
            if indices:
                holes = [rows[i]["hole"] for i in indices]
                boards = [rows[i]["board"] for i in indices]
                strength[indices] = self._postflop(holes, boards, [rows[i]["opponents"] for i in indices])
                made[indices] = rank_hands(np.concatenate([np.array(holes), np.array(boards)], axis=1))
        for index, row in enumerate(rows):
            self._finish(row, strength[index], int(made[index]), scalars[index], aux[index])
        return {
            "scalars": scalars,
            "hand_class": hand_class,
            "tokens": tokens,
            "token_mask": token_mask,
            "legal": legal,
            "aux": aux,
        }

    def _postflop(self, holes: list, boards: list, opponents: list) -> np.ndarray:
        out = np.zeros((len(holes), 3), dtype=np.float32)
        missing = []
        keys = []
        for position, (hole, board, opp) in enumerate(zip(holes, boards, opponents)):
            key = (tuple(sorted(hole)), tuple(sorted(board)), opp)
            keys.append(key)
            cached = self._strength_cache.get(key)
            if cached is None:
                missing.append(position)
            else:
                out[position] = cached
        if missing:
            computed = equity.postflop_strength(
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

    def _encode_public(self, obs: Mapping) -> dict:
        n = seat_count(obs)
        me = obs["seat"]
        button = obs["button"]
        players = obs["players"]
        stack_unit = float(obs["startingStack"])
        bb = float(obs["level"]["bb"])
        hole = [parse_card(card) for card in obs["me"]["cards"]]
        board = [parse_card(card) for card in obs["board"]]
        history = replay_public(obs)
        street = obs["street"]
        street_id = STREET_INDEX[street]
        pot = float(obs["pot"])
        to_call = float(obs["toCall"])
        my_stack = float(obs["me"]["stack"])
        curbet = float(act.current_bet(obs))
        live = [seat for seat in range(n) if players[seat]["state"] != "folded"]
        active = [seat for seat in range(n) if players[seat]["state"] == "in"]
        opponents_live = [seat for seat in live if seat != me]
        my_pos = (me - button) % n
        if street_id == 0:
            order = [(button + 3 + k) % n for k in range(n)]
        else:
            order = [(button + 1 + k) % n for k in range(n)]
        my_order = order.index(me)
        behind = sum(1 for seat in order[my_order + 1:] if seat in active)
        max_opp_stack = max((players[s]["stack"] + players[s]["bet"] for s in opponents_live), default=0)
        effective = min(my_stack + obs["me"]["bet"], max_opp_stack)
        raises = history["street_raises"]
        last_aggr = history["last_aggressor"]
        preflop_aggressor = last_aggr[0]
        prev_aggressor = last_aggr[street_id - 1] if street_id > 0 else -1
        tok = history["tokens"]
        last_increase = 0.0
        for item in reversed(tok):
            if item["street"] != street_id:
                break
            if item["increase"] > 0:
                last_increase = _log_ratio(item["increase"], item["pot_before"])
                break

        g = []
        g += _one_hot(n - 4, 3)
        g += _one_hot(street_id, 4)
        g += _one_hot(my_pos, MAX_SEATS)
        g += [my_pos / (n - 1), float(my_order == n - 1), behind / 5.0]
        g += [len(live) / 6.0, len(opponents_live) / 5.0, len(active) / 6.0, (len(live) - len(active)) / 5.0]
        g += [
            pot / stack_unit,
            math.log1p(pot / bb) / 6.0,
            to_call / stack_unit,
            to_call / max(pot + to_call, 1.0),
            _log_ratio(to_call, pot),
            my_stack / stack_unit,
            obs["me"]["bet"] / stack_unit,
            obs["me"]["invested"] / stack_unit,
            min(my_stack / max(pot, 1.0), 20.0) / 20.0,
            effective / stack_unit,
            min(effective / max(pot, 1.0), 20.0) / 20.0,
            curbet / stack_unit,
            obs["minRaiseTo"] / stack_unit,
            _log_ratio(obs["minRaiseTo"] - curbet, pot),
            float(bool(obs["canRaise"])),
            last_increase,
        ]
        for sid in range(4):
            g += [min(raises[sid], 4) / 4.0, min(history["street_calls"][sid], 6) / 6.0,
                  min(history["street_checks"][sid], 6) / 6.0]
        g += _one_hot(min(raises[street_id], 4), 5)
        g += [
            float(preflop_aggressor == me),
            float(prev_aggressor == me),
            float(prev_aggressor >= 0 and prev_aggressor != me),
            float(last_aggr[street_id] == me),
            float(history["vpip"][me]),
            sum(1 for seat in range(n) if history["vpip"][seat] and seat != me) / 5.0,
        ]
        if len(g) != GLOBAL_DIM:
            raise RuntimeError(f"global feature width {len(g)} != {GLOBAL_DIM}")

        seats_block = []
        for offset in range(MAX_SEATS):
            if offset >= n:
                seats_block += [0.0] * SEAT_DIM
                continue
            seat = (me + offset) % n
            player = players[seat]
            pos = (seat - button) % n
            aggressive = history["aggressive"][seat]
            seats_block += [1.0]
            seats_block += _one_hot(STATES.index(player["state"]), 3)
            seats_block += _one_hot(pos, MAX_SEATS)
            seats_block += [
                player["stack"] / stack_unit,
                player["bet"] / stack_unit,
                player["invested"] / stack_unit,
            ]
            seats_block += [float(history["vpip"][seat])]
            seats_block += [
                min(aggressive[street_id], 3) / 3.0,
                min(sum(aggressive), 6) / 6.0,
                min(history["calls"][seat], 6) / 6.0,
            ]
            seats_block += _one_hot(history["last_type"][seat] + 1, 7)

        first = max(0, len(tok) - MAX_TOKENS)
        token_fields = [
            (
                (item["seat"] - me) % n,
                (item["seat"] - button) % n,
                item["street"],
                item["type"],
                item["to"] / stack_unit,
                item["added"] / stack_unit,
                item["added"] / max(item["pot_before"], 1),
                item["increase"] / max(item["pot_before"], 1),
                item["pot_before"] / stack_unit,
                float(item["allin_after"]),
            )
            for item in tok[first:]
        ]

        return {
            "tokens": token_fields,
            "hole": hole,
            "board": board,
            "opponents": max(len(opponents_live), 1),
            "hand_class": equity.hand_class(hole[0], hole[1]),
            "globals": g,
            "seats": seats_block,
            "street_id": street_id,
            "pot": pot,
            "to_call": to_call,
            "my_stack": my_stack,
            "curbet": curbet,
            "raises_now": raises[street_id],
            "position": my_pos / (n - 1),
            "behind": behind,
            "effective": effective,
            "history": history,
        }

    def _finish(self, row: dict, strength: np.ndarray, made: int, scalar_out: np.ndarray, aux_out: np.ndarray) -> None:
        hole, board = row["hole"], row["board"]
        cls = row["hand_class"]
        opponents = row["opponents"]
        pre = self._preflop[cls]
        pre_now = float(pre[min(opponents, equity.MAX_OPPONENTS) - 1])
        made_value = made if board else None
        made_category = made_value >> CATEGORY_SHIFT if made_value is not None else -1
        postflop = 1.0 if board else 0.0
        hs, eq1, eqn = (float(value) for value in strength)
        strength_block = [
            *pre.tolist(),
            pre_now,
            float(self._percentile[cls]),
            postflop,
            hs,
            eq1,
            eqn,
            eqn - row["to_call"] / max(row["pot"] + row["to_call"], 1.0) if board else
            pre_now - row["to_call"] / max(row["pot"] + row["to_call"], 1.0),
            *_one_hot(made_category, 9),
            *_card_features(hole, board, made_value),
            *_texture(board),
        ]
        if len(strength_block) != STRENGTH_DIM:
            raise RuntimeError(f"strength width {len(strength_block)} != {STRENGTH_DIM}")
        planes = [0.0] * 104
        for card in hole:
            planes[card] = 1.0
        for card in board:
            planes[52 + card] = 1.0
        scalar_out[:] = row["globals"] + row["seats"] + strength_block + planes
        aux_out[:] = [
            row["street_id"],
            row["pot"],
            row["to_call"],
            row["my_stack"],
            row["curbet"],
            row["raises_now"],
            pre_now,
            float(self._percentile[cls]),
            hs if board else pre_now,
            eqn if board else pre_now,
            row["position"],
            opponents,
            row["behind"],
            made_category,
        ]


def _fill_tokens(tokens: np.ndarray, mask: np.ndarray, rows: np.ndarray, slots: np.ndarray, fields: np.ndarray) -> None:
    """Token layout (`TOKEN_FIELDS`): four small integer codes, then six sizes. The model embeds the codes."""
    out = fields.astype(np.float32)
    out[:, 6] = np.log1p(fields[:, 6])
    out[:, 7] = np.log1p(fields[:, 7])
    tokens[rows, slots] = out
    mask[rows, slots] = True


GLOBAL_DIM = 3 + 4 + MAX_SEATS + 3 + 4 + 16 + 12 + 5 + 6
STRENGTH_DIM = 5 + 1 + 1 + 1 + 3 + 1 + 9 + 40 + 10
SCALAR_DIM = GLOBAL_DIM + MAX_SEATS * SEAT_DIM + STRENGTH_DIM + 104
AUX_FIELDS = (
    "street", "pot", "to_call", "stack", "curbet", "raises_now", "pre_eq", "percentile",
    "hs", "eqn", "position", "opponents", "behind", "made_category",
)
AUX_DIM = len(AUX_FIELDS)
AUX = {name: index for index, name in enumerate(AUX_FIELDS)}
