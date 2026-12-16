"""Vectorized 5- to 7-card Hold'em ranking for feature and reward math.

`poker.sim.cards.evaluate` stays the rules authority. This module packs the
same ordering into one int32 per hand so numpy can rank thousands of hands per
call. `test_fasteval` checks the packing against `evaluate` on random hands.

Value layout: ``category << 20 | k1 << 16 | k2 << 12 | k3 << 8 | k4 << 4 | k5``
where the categories and kicker order match `poker.sim.cards`.

Non-flush hands are ranked from the rank multiset. Counts are at most 4, so a
base-5 count vector is exact. It is split into ranks 2..8 and 9..A, each half
is mapped to a dense id, and a 2-D table holds the value. Flushes are ranked
from the 13-bit rank mask of the flush suit. With seven or fewer cards a flush
cannot coexist with quads or a full house, so the larger of the two lookups is
the hand value.
"""

from __future__ import annotations

import itertools

import numpy as np

from poker.sim.cards import (
    FLUSH,
    FULL_HOUSE,
    HIGH_CARD,
    PAIR,
    QUADS,
    STRAIGHT,
    STRAIGHT_FLUSH,
    TRIPS,
    TWO_PAIR,
)

CATEGORY_SHIFT = 20


def pack(rank_tuple: tuple[int, ...]) -> int:
    """Pack a `poker.sim.cards.evaluate` tuple into the int32 layout above."""
    category, *kickers = rank_tuple
    value = category << CATEGORY_SHIFT
    for index, kicker in enumerate(kickers):
        value |= kicker << (16 - 4 * index)
    return value


def _straight_high(ranks_present: set[int]) -> int | None:
    for high in range(12, 3, -1):
        if all(rank in ranks_present for rank in range(high - 4, high + 1)):
            return high
    if {12, 0, 1, 2, 3} <= ranks_present:
        return 3
    return None


def _nonflush_value(counts: tuple[int, ...]) -> int:
    present = {rank for rank in range(13) if counts[rank]}
    desc = sorted(present, reverse=True)
    quads = [rank for rank in desc if counts[rank] == 4]
    trips = [rank for rank in desc if counts[rank] == 3]
    pairs = [rank for rank in desc if counts[rank] == 2]
    if quads:
        kicker = max(rank for rank in desc if rank != quads[0])
        return pack((QUADS, quads[0], kicker))
    if trips and (len(trips) >= 2 or pairs):
        top = trips[0]
        second = max([rank for rank in trips[1:]] + pairs)
        return pack((FULL_HOUSE, top, second))
    high = _straight_high(present)
    if high is not None:
        return pack((STRAIGHT, high))
    if trips:
        kickers = [rank for rank in desc if rank != trips[0]][:2]
        return pack((TRIPS, trips[0], *kickers))
    if len(pairs) >= 2:
        kicker = max(rank for rank in desc if rank not in pairs[:2])
        return pack((TWO_PAIR, pairs[0], pairs[1], kicker))
    if pairs:
        kickers = [rank for rank in desc if rank != pairs[0]][:3]
        return pack((PAIR, pairs[0], *kickers))
    return pack((HIGH_CARD, *desc[:5]))


def _flush_value(mask: int) -> int:
    present = {rank for rank in range(13) if mask >> rank & 1}
    if len(present) < 5:
        return 0
    high = _straight_high(present)
    if high is not None:
        return pack((STRAIGHT_FLUSH, high))
    return pack((FLUSH, *sorted(present, reverse=True)[:5]))


_LOW_RANKS = 7
_LOW_SPAN = 5**_LOW_RANKS
_HIGH_SPAN = 5 ** (13 - _LOW_RANKS)


def _half_ids(span: int, ranks: int) -> np.ndarray:
    """Dense ids for base-5 half keys with counts <= 4 and total <= 7; -1 elsewhere."""
    ids = np.full(span, -1, dtype=np.int32)
    next_id = 0
    for key in range(span):
        rest, total = key, 0
        for _ in range(ranks):
            rest, digit = divmod(rest, 5)
            total += digit
        if total <= 7:
            ids[key] = next_id
            next_id += 1
    return ids


def _build_tables() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    low_ids = _half_ids(_LOW_SPAN, _LOW_RANKS)
    high_ids = _half_ids(_HIGH_SPAN, 13 - _LOW_RANKS)
    n_low = int(low_ids.max()) + 1
    n_high = int(high_ids.max()) + 1
    table = np.zeros((n_low, n_high), dtype=np.int32)
    for total in (5, 6, 7):
        for combo in itertools.combinations_with_replacement(range(13), total):
            counts = [0] * 13
            for rank in combo:
                counts[rank] += 1
            if max(counts) > 4:
                continue
            low = sum(counts[rank] * 5**rank for rank in range(_LOW_RANKS))
            high = sum(counts[rank] * 5 ** (rank - _LOW_RANKS) for rank in range(_LOW_RANKS, 13))
            table[low_ids[low], high_ids[high]] = _nonflush_value(tuple(counts))
    flush = np.array([_flush_value(mask) for mask in range(1 << 13)], dtype=np.int32)
    rank_code = np.zeros(52, dtype=np.int64)
    suit_code = np.zeros(52, dtype=np.int64)
    for card in range(52):
        rank, suit = card % 13, card // 13
        if rank < _LOW_RANKS:
            rank_code[card] = 5**rank
        else:
            rank_code[card] = (5 ** (rank - _LOW_RANKS)) << 32
        suit_code[card] = 1 << (13 * suit + rank)
    return low_ids, high_ids, table, flush, rank_code, suit_code


_LOW_IDS, _HIGH_IDS, _TABLE, _FLUSH, _RANK_CODE, _SUIT_CODE = _build_tables()
_MASK13 = (1 << 13) - 1
_MASK32 = (1 << 32) - 1


def rank_hands(cards: np.ndarray) -> np.ndarray:
    """Rank hands of 5 to 7 distinct cards. `cards` has shape (..., k), ints 0..51.

    Returns an int32 array of shape `cards.shape[:-1]`. Larger is better and
    equal values tie, matching `poker.sim.cards.evaluate` ordering.
    """
    cards = np.asarray(cards)
    if cards.shape[-1] < 5 or cards.shape[-1] > 7:
        raise ValueError("rank_hands needs 5 to 7 cards per hand")
    rank_sum = _RANK_CODE[cards].sum(axis=-1)
    nonflush = _TABLE[_LOW_IDS[rank_sum & _MASK32], _HIGH_IDS[rank_sum >> 32]]
    suit_sum = _SUIT_CODE[cards].sum(axis=-1)
    best = np.array(nonflush, dtype=np.int32)
    for suit in range(4):
        np.maximum(best, _FLUSH[(suit_sum >> (13 * suit)) & _MASK13], out=best)
    return best


def category_of(value):
    """Hand category (HIGH_CARD..STRAIGHT_FLUSH) of a packed value or array of values."""
    return value >> CATEGORY_SHIFT
