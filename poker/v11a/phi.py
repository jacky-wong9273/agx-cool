"""phi(view, k_T): the 49 residual-net features. PLAN_v11_A_hybrid.md §4.4.

Read-only to the net: computed here from the view and the teacher class.
Mirrored 1:1 by `phi_` in act_template.js (test_export.py checks parity).

| idx | feature |
| --- | --- |
| 0-8 | hole: hi/14, lo/14, pair, suited, (hi-lo)/12, preflop_score/20, premium QQ+/AK, H1-v7 open band, H1-v7 late-steal or blocker band |
| 9-19 | made hand (0 preflop): category {none, pair, two pair, trips, straight+}, top pair, overpair, flush draw, straight draw (draws 0 on the river), board paired, board 3+ suited |
| 20-23 | street one-hot |
| 24-29 | position one-hot BTN SB BB UTG HJ CO |
| 30-33 | toCall/(pot+toCall), min(SPR_eff,20)/20, log2(1+pot/100)/8, min(toCall/pot,3)/3 |
| 34-41 | preflop raises {0,1,2,3+}, min(raises this street,4)/4, hero was last aggressor, live players/6, players behind still in /5 |
| 42-47 | teacher class one-hot, six wide (t_fold..t_jam). No t_rx slot. |
| 48 | u = H1-v7 mix_unit (FNV-1a over hole cards, pot, street) |
"""
import math

import numpy as np

import bootstrap  # noqa: F401
import h1v7
from features import made, preflop_score
from rules import card_rank, card_suit, is_me, pf_raises, spr_eff, street_raises

D = 49
# Not NC. NC is 7; a guard of `k_teacher < NC` writes f[48] when k_teacher is
# RX (6), and the mix_unit assignment then overwrites that write. The teacher
# one-hot stays t_fold..t_jam. RX has no feature.
TEACHER_ONEHOT = 6
POSN = ("BTN", "SB", "BB", "UTG", "HJ", "CO")
STREETS = ("preflop", "flop", "turn", "river")
ORDER_PRE = ("UTG", "HJ", "CO", "BTN", "SB", "BB")
ORDER_POST = ("SB", "BB", "UTG", "HJ", "CO", "BTN")
NAMES = (
    ["hi", "lo", "pair", "suited", "gap", "pre_score", "premium", "open_band", "steal_band"]
    + ["cat_none", "cat_pair", "cat_two_pair", "cat_trips", "cat_straight_plus",
       "top_pair", "overpair", "flush_draw", "straight_draw", "board_paired", "board_3suited"]
    + ["st_" + s for s in STREETS]
    + ["pos_" + p for p in POSN]
    + ["pot_odds", "spr20", "log_pot", "faced_frac"]
    + ["pfr0", "pfr1", "pfr2", "pfr3p", "st_raises", "last_aggr", "live6", "behind5"]
    + ["t_fold", "t_cc", "t_rs", "t_rm", "t_rl", "t_jam"]
    + ["u"]
)
assert len(NAMES) == D


def last_aggressor_is_me(view):
    last = None
    for a in view.get("actions") or []:
        if a and a.get("type") in ("raise", "bet", "allin"):
            last = a
    return bool(last) and is_me(view, last)


def players_behind(view):
    me = view.get("me") or {}
    order = ORDER_PRE if (view.get("street") or "preflop") == "preflop" else ORDER_POST
    mine = me.get("position")
    if mine not in order:
        return 0
    after = set(order[order.index(mine) + 1:])
    n = 0
    for p in view.get("players") or []:
        if p.get("seat") == me.get("seat"):
            continue
        if p.get("state") == "in" and p.get("position") in after:
            n += 1
    return n


def phi(view, k_teacher):
    f = np.zeros(D, dtype=np.float64)
    me = view["me"]
    cards = me["cards"]
    r = [card_rank(c) for c in cards]
    hi, lo = max(r), min(r)
    pair = hi == lo
    suited = card_suit(cards[0]) == card_suit(cards[1])
    h = h1v7.hand_parts(cards)
    f[0], f[1] = hi / 14.0, lo / 14.0
    f[2], f[3] = float(pair), float(suited)
    f[4] = (hi - lo) / 12.0
    f[5] = preflop_score(view) / 20.0
    f[6] = float(h1v7.is_premium(h))
    f[7] = float(h1v7.is_open_band(h))
    f[8] = float(h1v7.is_late_steal(h) or h1v7.is_blocker(h))
    street = view.get("street") or "preflop"
    board = view.get("board") or []
    if street != "preflop" and len(board) >= 3:
        cat, _uses, top_pair, fd, sd = made(view)
        f[9 + min(cat, 4)] = 1.0
        f[14] = float(top_pair)
        br = [card_rank(c) for c in board]
        f[15] = float(pair and hi > max(br))
        if street != "river":
            f[16], f[17] = float(fd), float(sd)
        f[18] = float(len(set(br)) < len(br))
        suits = {}
        for c in board:
            suits[card_suit(c)] = suits.get(card_suit(c), 0) + 1
        f[19] = float(max(suits.values()) >= 3)
    f[20 + STREETS.index(street)] = 1.0
    if me.get("position") in POSN:
        f[24 + POSN.index(me["position"])] = 1.0
    pot = float(view.get("pot") or 0)
    tc = float(view.get("toCall") or 0)
    f[30] = tc / max(1.0, pot + tc)
    s = spr_eff(view)
    f[31] = (min(s, 20.0) / 20.0) if s is not None else 1.0
    f[32] = math.log2(1.0 + pot / 100.0) / 8.0
    f[33] = min(tc / max(1.0, pot), 3.0) / 3.0
    f[34 + min(pf_raises(view), 3)] = 1.0
    f[38] = min(street_raises(view), 4) / 4.0
    f[39] = float(last_aggressor_is_me(view))
    f[40] = sum(1 for p in view.get("players") or [] if p.get("state") != "folded") / 6.0
    f[41] = players_behind(view) / 5.0
    if 0 <= int(k_teacher) < TEACHER_ONEHOT:
        f[42 + int(k_teacher)] = 1.0
    f[48] = h1v7.mix_unit(view)
    return f
