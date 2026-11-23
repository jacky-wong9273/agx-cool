"""Coarse private buckets. The action history stays outside the bucket.

Preflop is the 169 canonical hands. Postflop is the made-hand category plus
a small public board texture. Exact boards are not stored. Two hole cards
that fall in the same bucket share an infoset on the same abstract line.
"""

from __future__ import annotations

RANKS = "23456789TJQKA"
SUITS = "shdc"
STREETS = ("preflop", "flop", "turn", "river")


def card_int(text: str) -> int:
    return RANKS.index(text[0]) + SUITS.index(text[1]) * 13


def preflop_bucket(cards: list[str]) -> int:
    r1 = RANKS.index(cards[0][0])
    r2 = RANKS.index(cards[1][0])
    suited = cards[0][1] == cards[1][1]
    hi, lo = max(r1, r2), min(r1, r2)
    if hi == lo:
        return hi
    combo = hi * (hi - 1) // 2 + lo
    return 13 + combo + (0 if suited else 78)


def hand_category(engine, hole: list[str], board: list[str]) -> int:
    cards = [card_int(text) for text in hole + board]
    return int(engine.eval7(cards) >> 20)


def postflop_private(engine, view: dict) -> tuple:
    hole = view["me"]["cards"]
    board = view["board"]
    category = hand_category(engine, hole, board)
    ranks = [RANKS.index(card[0]) for card in board]
    suits = [card[1] for card in board]
    high_band = max(ranks) // 4
    paired = 1 if len(set(ranks)) < len(ranks) else 0
    suit_cap = min(max(suits.count(suit) for suit in SUITS), 3)
    return (view["street"], category, high_band, paired, suit_cap)


def infoset_key(engine, view: dict, history: tuple[str, ...]) -> tuple:
    if view["street"] == "preflop":
        private: tuple = ("pre", preflop_bucket(view["me"]["cards"]))
    else:
        private = postflop_private(engine, view)
    return (int(view["button"]), int(view["seat"]), private, history)
