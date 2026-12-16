"""Per-seat training rewards from a finished hand.

Input is public settlement only: `result()` (status, board, shown live hands,
side-pot layers, deltas) and the public action list. `operator_record` is not
used anywhere in `poker.train`.

All-in luck adjustment (on by default): when a hand goes to showdown and the
last decision happened before the river, the cards dealt after that decision
are pure chance. The reward then replaces the realized runout with the
expected payout over runouts, holding the shown live hands and the board
known at the last decision fixed. One card to come is enumerated, two cards
are enumerated, and a preflop all-in samples `samples` five-card boards.
Every side-pot layer is paid per runout to the best eligible hand, ties split,
so the adjusted deltas still sum to zero.

The runout is drawn uniformly from cards that are not shown and not on the
board, so folded hole cards are treated as unseen. That ignores the small
card-removal effect of folded hands; it is the usual all-in-EV approximation.

Street chip-flow rewards (`street_rewards`, the cash-rnn paradigm): every
decision is charged the chips it puts in when it is made, and the seat's last
decision receives the chips the seat takes back (adjusted net plus everything
it invested, so uncalled chips coming back count). Over a hand they sum to the
adjusted net plus the blind already posted, a per-seat constant that no
decision can change. A decision's return-to-go is therefore only future chip
flow; chips put in earlier are never charged again. A constant `fold_reward`
lands on a fold and `check_bonus` on a check.
"""

from __future__ import annotations

import itertools
from typing import Mapping, Sequence

import numpy as np

from poker.sim.cards import parse_card
from poker.train.fasteval import rank_hands

KNOWN_BOARD = {"preflop": 0, "flop": 3, "turn": 4, "river": 5}


def runouts_after_last_decision(result: Mapping, actions: Sequence[Mapping]) -> int:
    """Board cards dealt after the last decision of a showdown hand (0 if none or not a showdown)."""
    if result["status"] != "showdown":
        return 0
    last_street = actions[-1]["street"] if actions else "preflop"
    return 5 - KNOWN_BOARD[last_street]


def hand_rewards(
    result: Mapping,
    actions: Sequence[Mapping],
    seats: int,
    allin_ev: bool = True,
    rng: np.random.Generator | None = None,
    samples: int = 512,
) -> np.ndarray:
    """Chip reward per seat. Raw deltas unless the all-in adjustment applies."""
    deltas = np.array(result["deltas"], dtype=np.float64)
    if len(deltas) != seats:
        raise ValueError("result deltas do not match the seat count")
    need = runouts_after_last_decision(result, actions)
    if not allin_ev or need == 0:
        return deltas
    known = 5 - need
    shown = {row["seat"]: [parse_card(card) for card in row["cards"]] for row in result["shown"]}
    board = [parse_card(card) for card in result["board"][:known]]
    seen = set(board)
    for cards in shown.values():
        seen.update(cards)
    remaining = np.array([card for card in range(52) if card not in seen], dtype=np.int64)
    if need <= 2:
        runouts = remaining[np.array(list(itertools.combinations(range(remaining.size), need)), dtype=np.int64)]
    else:
        generator = rng if rng is not None else np.random.default_rng()
        order = np.argsort(generator.random((samples, remaining.size)), axis=1)[:, :need]
        runouts = remaining[order]
    count = runouts.shape[0]
    full_board = np.concatenate([np.broadcast_to(np.array(board, dtype=np.int64), (count, known)), runouts], axis=1)
    order_seats = sorted(shown)
    column = {seat: index for index, seat in enumerate(order_seats)}
    values = np.stack(
        [
            rank_hands(np.concatenate([np.broadcast_to(np.array(shown[seat]), (count, 2)), full_board], axis=1))
            for seat in order_seats
        ],
        axis=1,
    )
    expected = np.zeros(seats, dtype=np.float64)
    realized = np.zeros(seats, dtype=np.float64)
    for layer in result["layers"]:
        for paid in layer["paid"]:
            realized[paid["seat"]] += paid["chips"]
        eligible = list(layer["eligible"])
        if len(eligible) == 1:
            expected[eligible[0]] += layer["amount"]
            continue
        layer_values = values[:, [column[seat] for seat in eligible]]
        winners = layer_values == layer_values.max(axis=1, keepdims=True)
        share = winners / winners.sum(axis=1, keepdims=True)
        expected[eligible] += layer["amount"] * share.mean(axis=0)
    invested = realized - deltas
    return expected - invested


STEP_FOLD, STEP_CHECK, STEP_OTHER = 0, 1, 2


def hand_invested(result: Mapping) -> np.ndarray:
    """Chips each seat put in over the hand: blinds, bets, and uncalled chips that came back."""
    deltas = np.array(result["deltas"], dtype=np.float64)
    realized = np.zeros(len(deltas), dtype=np.float64)
    for layer in result["layers"]:
        for paid in layer["paid"]:
            realized[paid["seat"]] += paid["chips"]
    return realized - deltas


def chips_added(obs: Mapping, action: Mapping) -> tuple[int, int]:
    """Chips a simulator action adds from the acting seat's stack, and its step kind."""
    kind = action["type"]
    me = obs["me"]
    if kind == "fold":
        return 0, STEP_FOLD
    if kind == "check":
        return 0, STEP_CHECK
    if kind == "call":
        return min(int(obs["toCall"]), int(me["stack"])), STEP_OTHER
    if kind in ("bet", "raise"):
        return int(action["to"]) - int(me["bet"]), STEP_OTHER
    if kind == "allin":
        return int(me["stack"]), STEP_OTHER
    raise ValueError(f"unknown action type {kind!r}")


def street_rewards(added: Sequence[int], kinds: Sequence[int], payout: float, scale: float,
                   fold_reward: float = 0.0, check_bonus: float = 0.0) -> np.ndarray:
    """Per-decision rewards of one seat's hand (module docstring), in units of `scale` chips."""
    kinds = np.asarray(kinds)
    rewards = -np.asarray(added, dtype=np.float64) / scale
    rewards[kinds == STEP_FOLD] += fold_reward
    rewards[kinds == STEP_CHECK] += check_bonus
    rewards[-1] += payout / scale
    return rewards
