"""Cards and showdown ranking for the cash-game Hold'em simulator.

Ranking uses every 5-card subset of the available cards (21 subsets for a
7-card Hold'em hand). That is the straightforward reading of the hand-rank
rules. It is not a port of a lookup-table evaluator.
"""

from __future__ import annotations

import itertools

RANKS = "23456789TJQKA"
SUITS = "shdc"

HIGH_CARD = 0
PAIR = 1
TWO_PAIR = 2
TRIPS = 3
STRAIGHT = 4
FLUSH = 5
FULL_HOUSE = 6
QUADS = 7
STRAIGHT_FLUSH = 8


def card_int(token: str) -> int:
    """Parse a platform card such as 'As' into 0..51.

    Rank is `card % 13` (2..A as 0..12) and suit is `card // 13` in
    'shdc' order. That is the encoding used by the in-repo engines.
    """
    if not isinstance(token, str) or len(token) != 2:
        raise ValueError(f"bad card {token!r}")
    try:
        rank = RANKS.index(token[0])
        suit = SUITS.index(token[1])
    except ValueError as exc:
        raise ValueError(f"bad card {token!r}") from exc
    return suit * 13 + rank


def card_str(card: int) -> str:
    if isinstance(card, bool) or not isinstance(card, int) or not 0 <= card < 52:
        raise ValueError(f"bad card id {card!r}")
    return RANKS[card % 13] + SUITS[card // 13]


def parse_card(card: int | str) -> int:
    if isinstance(card, str):
        return card_int(card)
    if isinstance(card, bool) or not isinstance(card, int) or not 0 <= card < 52:
        raise ValueError(f"bad card {card!r}")
    return card


def _five_rank(cards: tuple[int, ...]) -> tuple[int, ...]:
    ranks = [card % 13 for card in cards]
    suits = [card // 13 for card in cards]
    counts = [0] * 13
    for rank in ranks:
        counts[rank] += 1
    distinct = [rank for rank in range(12, -1, -1) if counts[rank]]
    flush = all(suit == suits[0] for suit in suits)
    straight_high = None
    if len(distinct) == 5:
        if distinct[0] - distinct[4] == 4:
            straight_high = distinct[0]
        elif distinct == [12, 3, 2, 1, 0]:
            straight_high = 3  # wheel: ace plays as low, the five is the high card
    if flush and straight_high is not None:
        return (STRAIGHT_FLUSH, straight_high)
    quads = [rank for rank in range(12, -1, -1) if counts[rank] == 4]
    if quads:
        kicker = max(rank for rank in range(13) if counts[rank] and rank != quads[0])
        return (QUADS, quads[0], kicker)
    trips = [rank for rank in range(12, -1, -1) if counts[rank] == 3]
    pairs = [rank for rank in range(12, -1, -1) if counts[rank] == 2]
    if trips and pairs:
        return (FULL_HOUSE, trips[0], pairs[0])
    if flush:
        return (FLUSH, *distinct)
    if straight_high is not None:
        return (STRAIGHT, straight_high)
    if trips:
        kickers = [rank for rank in distinct if rank != trips[0]]
        return (TRIPS, trips[0], *kickers)
    if len(pairs) >= 2:
        kicker = next(rank for rank in distinct if rank not in pairs[:2])
        return (TWO_PAIR, pairs[0], pairs[1], kicker)
    if pairs:
        kickers = [rank for rank in distinct if rank != pairs[0]]
        return (PAIR, pairs[0], *kickers)
    return (HIGH_CARD, *distinct)


def evaluate(cards: list[int] | tuple[int, ...]) -> tuple[int, ...]:
    """Return a rank tuple. Larger is a better Hold'em hand.

    Suits do not break ties. With more than five cards, the rank is the best
    five-card subset. Callers pass already-known cards; this function does
    not look at a deck.
    """
    if len(cards) < 5:
        raise ValueError("need at least 5 cards")
    if len(set(cards)) != len(cards):
        raise ValueError("duplicate card")
    best: tuple[int, ...] | None = None
    for combo in itertools.combinations(tuple(cards), 5):
        rank = _five_rank(combo)
        if best is None or rank > best:
            best = rank
    if best is None:
        raise RuntimeError("no five-card subset")
    return best
