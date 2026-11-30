"""Public features for the distilled act(view). Dimension is locked.FEAT_DIM.

Bet, raise, and a legacy all-in log token all count as aggression, so a
platform history and an engine history of the same chips land on the same
count. The abstract mask is appended so the net sees the menu.
"""

from __future__ import annotations

from poker.cfr_blueprint.abstraction import legal_names
from poker.cfr_blueprint.buckets import RANKS, STREETS, SUITS
from poker.cfr_blueprint.locked import ACTIONS, FEAT_DIM

_POS = ("BTN", "SB", "BB", "UTG", "HJ", "CO")


def _category_bits(engine, view: dict) -> list[float]:
    bits = [0.0] * 9
    if view["board"]:
        from poker.cfr_blueprint.buckets import hand_category

        cat = hand_category(engine, view["me"]["cards"], view["board"])
        if not 0 <= cat <= 8:
            raise ValueError(f"hand category {cat}")
        bits[cat] = 1.0
    return bits


def featurize(engine, view: dict) -> list[float]:
    cards = view["me"]["cards"]
    r1 = RANKS.index(cards[0][0])
    r2 = RANKS.index(cards[1][0])
    hi, lo = max(r1, r2), min(r1, r2)
    hole = [0.0] * 26
    hole[hi] = 1.0
    hole[13 + lo] = 1.0
    suited = 1.0 if cards[0][1] == cards[1][1] else 0.0
    pair = 1.0 if r1 == r2 else 0.0
    ranks = [0.0] * 13
    suits = [0.0] * 4
    for card in view["board"]:
        ranks[RANKS.index(card[0])] += 1.0
        suits[SUITS.index(card[1])] += 1.0
    street = [0.0] * 4
    street[STREETS.index(view["street"])] = 1.0
    pot = float(view["pot"])
    to_call = float(view["toCall"])
    me = view["me"]
    scale = 10000.0
    scalars = [
        pot / scale,
        to_call / scale,
        float(me["stack"]) / scale,
        float(me["bet"]) / scale,
        float(me["invested"]) / scale,
        float(view["minRaiseTo"]) / scale,
        float(view["maxRaiseTo"]) / scale,
        1.0 if view["canRaise"] else 0.0,
        to_call / max(1.0, pot + to_call),
    ]
    position = [0.0] * 6
    position[_POS.index(me["position"])] = 1.0
    opponents: list[float] = []
    players = view["players"]
    seat = int(view["seat"])
    n = len(players)
    for offset in range(1, 6):
        if offset < n:
            player = players[(seat + offset) % n]
            opponents.extend(
                [
                    float(player["stack"]) / scale,
                    float(player["bet"]) / scale,
                    float(player["invested"]) / scale,
                    1.0 if player["state"] == "in" else 0.0,
                    1.0 if player["state"] == "folded" else 0.0,
                    1.0 if player["state"] == "allin" else 0.0,
                ]
            )
        else:
            opponents.extend([0.0] * 6)
    aggression = [0.0] * 4
    last = -1
    n_this = 0
    for action in view["actions"]:
        if action.get("type") in ("bet", "raise", "allin"):
            aggression[STREETS.index(action["street"])] += 0.25
            last = int(action["seat"])
        if action.get("street") == view["street"]:
            n_this += 1
    history = aggression + [1.0 if last == seat else 0.0, n_this / 10.0]
    listed = view["legal"]
    legal_bits = [1.0 if name in listed else 0.0 for name in ("fold", "check", "call", "raise", "allin")]
    offered = set(legal_names(view))
    menu_bits = [1.0 if name in offered else 0.0 for name in ACTIONS]
    values = (
        hole
        + [suited, pair]
        + ranks
        + suits
        + _category_bits(engine, view)
        + street
        + scalars
        + position
        + opponents
        + history
        + legal_bits
        + menu_bits
    )
    if len(values) != FEAT_DIM:
        raise RuntimeError(f"feature width {len(values)} != {FEAT_DIM}")
    return values
