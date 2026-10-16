"""H1-v7 rule opponent for training tables. Not a live tip.

Port of the agx version 7 runscript (branch tip `f8cb1d2`, code_hash
`72dbc29446d3`). The source header calls it H1-v7: H1-v6 plus HJ on
LATE_3BET and a tighter UTG continue (JJ and AQ only). This module is a
non-learned act() so a v10 table can seat the rule bot without the live
tip file and without posting anything.

Action dicts use the platform shape `{type, to?}`. `to` is a street total.
The trainer converts that into the engine's 4-way class and checks the mask
before the action is applied.
"""
import math

SB_STEAL = True
CBET = True
CBET_POT = 1.0 / 3.0
BLOCKER_X = 3
STACK_FOLD = 0.8
LATE_3BET = True
BTN_WIDE = True
VOLUNTARY = ("fold", "check", "call", "bet", "raise", "allin")
_RANKS = "23456789TJQKA"


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def p4_rank(card):
    return _RANKS.index(card[0]) + 2


def hand_parts(cards):
    ordered = sorted(cards, key=lambda c: (-p4_rank(c), c[1]))
    a, b = ordered[0], ordered[1]
    return {"a": a, "b": b, "pair": a[0] == b[0], "suited": a[1] == b[1]}


def is_premium(h):
    if h["pair"] and p4_rank(h["a"]) >= 12:
        return True
    return (not h["pair"]) and h["a"][0] == "A" and h["b"][0] == "K"


def is_medium_broadway(h):
    if h["suited"]:
        if h["a"][0] == "A" and p4_rank(h["b"]) >= 11:
            return True
        if h["a"][0] == "K" and h["b"][0] == "Q":
            return True
    elif (not h["pair"]) and h["a"][0] == "A" and h["b"][0] == "Q":
        return True
    return False


def is_open_band(h):
    if is_premium(h):
        return False
    if h["pair"] and p4_rank(h["a"]) >= 7:
        return True
    return is_medium_broadway(h)


def is_utg_open_band(h):
    """UTG / unlabeled: JJ and AQ only. 77–TT, AJs, KQs fold."""
    if is_premium(h):
        return False
    if h["pair"] and p4_rank(h["a"]) >= 11:
        return True
    return (not h["pair"]) and h["a"][0] == "A" and h["b"][0] == "Q"


def is_blocker(h):
    if is_premium(h) or is_open_band(h):
        return False
    if h["suited"] and h["a"][0] == "A":
        return True
    return (not h["pair"]) and (not h["suited"]) and h["a"][0] == "K" and h["b"][0] == "Q"


def is_late_steal(h):
    if is_premium(h) or is_open_band(h):
        return False
    if h["suited"] and h["a"][0] == "A":
        return True
    if h["suited"] and h["a"][0] == "K" and h["b"][0] == "J":
        return True
    if h["suited"] and h["a"][0] == "Q" and h["b"][0] == "J":
        return True
    if (not h["pair"]) and (not h["suited"]) and h["a"][0] == "K" and h["b"][0] == "Q":
        return True
    if (not h["pair"]) and (not h["suited"]) and h["a"][0] == "A" and h["b"][0] == "T":
        return True
    return False


def is_sb_steal_band(h):
    hi, lo = p4_rank(h["a"]), p4_rank(h["b"])
    if h["pair"]:
        return True
    if h["suited"]:
        if hi >= 13:
            return True
        min_lo = {12: 4, 11: 6, 10: 6, 9: 6, 8: 5, 7: 5, 6: 4, 5: 4}.get(hi)
        return min_lo is not None and lo >= min_lo
    if hi == 14:
        return True
    min_lo = {13: 5, 12: 8, 11: 8, 10: 8, 9: 8}.get(hi)
    return min_lo is not None and lo >= min_lo


def is_btn_wide(h):
    hi, lo = p4_rank(h["a"]), p4_rank(h["b"])
    if h["pair"]:
        return hi <= 6
    if h["suited"]:
        return lo == 10 and hi >= 11
    return (hi == 13 and lo == 11) or (hi == 14 and lo == 9)


def is_bb_vs_sb_extra(h):
    return is_late_steal(h) or is_btn_wide(h)


def _has_straight(ranks):
    present = set(ranks)
    if 14 in present:
        present.add(1)
    run = 0
    for rank in range(1, 15):
        run = run + 1 if rank in present else 0
        if run >= 5:
            return True
    return False


def p4_made(view):
    cards = list(view["me"]["cards"]) + list(view.get("board") or [])
    counts, suits = {}, {}
    for card in cards:
        rank = p4_rank(card)
        counts[rank] = counts.get(rank, 0) + 1
        suits.setdefault(card[1], []).append(rank)
    groups = sorted(counts.values(), reverse=True)
    flush_ranks = next((r for r in suits.values() if len(r) >= 5), None)
    straight = _has_straight(counts.keys())
    category = 0
    if flush_ranks and _has_straight(flush_ranks):
        category = 8
    elif groups[0] == 4:
        category = 7
    elif groups[0] == 3 and (groups[1] if len(groups) > 1 else 0) >= 2:
        category = 6
    elif flush_ranks:
        category = 5
    elif straight:
        category = 4
    elif groups[0] == 3:
        category = 3
    elif groups[0] == 2 and (groups[1] if len(groups) > 1 else 0) == 2:
        category = 2
    elif groups[0] == 2:
        category = 1
    board_ranks = [p4_rank(c) for c in (view.get("board") or [])]
    hole_ranks = [p4_rank(c) for c in view["me"]["cards"]]
    pocket = hole_ranks[0] == hole_ranks[1]
    board_top = max(board_ranks) if board_ranks else 0
    uses = pocket or any(r in board_ranks for r in hole_ranks)
    top_pair = uses and (board_top in hole_ranks or (pocket and hole_ranks[0] > board_top))
    return {"category": category, "usesHolePair": uses, "topPair": top_pair}


def short_spr(view):
    pot = view.get("pot") or 0
    me = view.get("me") or {}
    stack = me["stack"] if isinstance(me.get("stack"), (int, float)) and not isinstance(me.get("stack"), bool) else 10000
    if pot <= 0:
        return False
    return stack / pot <= 2.5


def safe_legal(view):
    legal = view.get("legal") or []
    for t in ("check", "fold", "call", "allin"):
        if t in legal:
            return {"type": t}
    return {"type": "check"}


def can_type(view, t):
    return t in (view.get("legal") or [])


def clamp_to(view, desired):
    lo, hi = view.get("minRaiseTo"), view.get("maxRaiseTo")
    if lo is None or hi is None:
        return None
    # JS `desired | 0` truncates toward zero. Chip totals here are non-negative.
    d = int(math.trunc(float(desired)))
    return max(lo, min(hi, d))


def aggressive_count(view):
    n = 0
    for a in view.get("actions") or []:
        if a and a.get("type") in ("raise", "bet", "allin"):
            n += 1
    return n


def facing_raise(view):
    return aggressive_count(view) > 0


def _preflop(a):
    street = a.get("street")
    return not street or street == "preflop"


def preflop_call_count(view):
    n = 0
    for a in view.get("actions") or []:
        if not a or a.get("type") != "call":
            continue
        if a.get("street") and a["street"] != "preflop":
            continue
        n += 1
    return n


def preflop_raise_count(view):
    n = 0
    for a in view.get("actions") or []:
        if not a or (a.get("street") and a["street"] != "preflop"):
            continue
        if a.get("type") in ("raise", "bet", "allin"):
            n += 1
    return n


def blind_bb(view):
    level = view.get("level") or {}
    bb = level.get("bb")
    if isinstance(bb, (int, float)) and not isinstance(bb, bool) and bb > 0:
        return bb
    return 0


def is_min_open(view):
    bb = blind_bb(view)
    if not bb:
        return False
    return (view.get("toCall") or 0) <= 3 * bb


def single_uncalled_min_open(view):
    return (
        view.get("street") == "preflop"
        and preflop_raise_count(view) == 1
        and preflop_call_count(view) == 0
        and is_min_open(view)
    )


def single_open_to(view):
    for a in view.get("actions") or []:
        if not a or (a.get("street") and a["street"] != "preflop"):
            continue
        to = a.get("to")
        if a.get("type") in ("raise", "bet", "allin") and isinstance(to, (int, float)) and not isinstance(to, bool) and to > 0:
            return to
    return view.get("minRaiseTo")


def opener_position(view):
    for a in view.get("actions") or []:
        if not a or (a.get("street") and a["street"] != "preflop"):
            continue
        if a.get("type") not in ("raise", "bet", "allin"):
            continue
        for p in view.get("players") or []:
            if not p or not isinstance(p.get("position"), str):
                continue
            if _is_int(a.get("player")) and p.get("player") == a.get("player"):
                return p["position"]
            if (not _is_int(a.get("player"))) and _is_int(a.get("seat")) and p.get("seat") == a.get("seat"):
                return p["position"]
        return ""
    return ""


def folded_to_us(view):
    for a in view.get("actions") or []:
        if not a or (a.get("street") and a["street"] != "preflop"):
            continue
        if a.get("type") in VOLUNTARY and a.get("type") != "fold":
            return False
    return True


def chips(view):
    me = view.get("me") or {}
    stack = me["stack"] if isinstance(me.get("stack"), (int, float)) and not isinstance(me.get("stack"), bool) else 0
    bet = me["bet"] if isinstance(me.get("bet"), (int, float)) and not isinstance(me.get("bet"), bool) else 0
    return stack + bet


def raise_kind(view):
    if can_type(view, "raise"):
        return "raise"
    if can_type(view, "bet"):
        return "bet"
    return None


def is_me(view, a):
    me = view.get("me") or {}
    if _is_int(a.get("player")) and _is_int(me.get("player")):
        return a.get("player") == me.get("player")
    if _is_int(a.get("seat")) and _is_int(me.get("seat")):
        return a.get("seat") == me.get("seat")
    return False


def cbet_spot(view):
    acts = view.get("actions") or []
    pre = [a for a in acts if a and a.get("street") == "preflop"]
    if not pre:
        return False
    last = None
    for a in pre:
        if a.get("type") in ("raise", "bet", "allin"):
            last = a
    if not last or not is_me(view, last):
        return False
    folded = set()
    for a in pre:
        if a.get("type") == "fold":
            folded.add("p" + str(a["player"]) if _is_int(a.get("player")) else "s" + str(a.get("seat")))
    total = len(view.get("players") or []) or 6
    if total - len(folded) != 2:
        return False
    return not any(
        a and a.get("street") == "flop" and a.get("type") in ("raise", "bet", "allin") for a in acts
    )


def seat_position(view):
    me = view.get("me") or {}
    p = me.get("position")
    return p if isinstance(p, str) else ""


def keeps_small_pairs(view):
    return seat_position(view) in ("HJ", "CO", "BTN", "SB", "BB")


def is_co_or_btn(view):
    return seat_position(view) in ("CO", "BTN")


def is_late_blocker_seat(view):
    return seat_position(view) in ("CO", "BTN", "SB")


def mix_unit(view):
    """FNV-1a, matching JS Math.imul + unsigned >>> 0. Hole cards, pot, street."""
    cards = ",".join(sorted((view.get("me") or {}).get("cards") or []))
    text = "|".join([cards, str(view.get("pot")), str(view.get("street"))])
    hash_ = 2166136261
    for ch in text:
        mixed = (hash_ ^ ord(ch)) & 0xFFFFFFFF
        if mixed >= 0x80000000:
            mixed -= 0x100000000
        hash_ = (mixed * 16777619) & 0xFFFFFFFF
    return hash_ / 4294967296


def fold_or_check(view):
    legal = view.get("legal") or []
    if "check" in legal:
        return {"type": "check"}
    if "fold" in legal:
        return {"type": "fold"}
    return safe_legal(view)


def _sized(view, desired):
    kind = raise_kind(view)
    to = clamp_to(view, desired) if kind else None
    if to is None:
        return None
    if to < view.get("maxRaiseTo") and to < STACK_FOLD * chips(view):
        return {"type": kind, "to": to}
    return None


def act(view):
    try:
        legal = view.get("legal") or []
        if not legal:
            return safe_legal(view)
        h = hand_parts(view["me"]["cards"])

        if view.get("street") != "preflop":
            made = p4_made(view)
            strong = made["category"] >= 3
            jam_ok = strong or (short_spr(view) and made["category"] >= 1 and made["topPair"])
            if jam_ok and "allin" in legal:
                return {"type": "allin"}
            if CBET and view.get("street") == "flop" and (view.get("toCall") or 0) == 0 and view.get("canRaise") and cbet_spot(view):
                bet = (view.get("me") or {}).get("bet") or 0
                bet = bet + math.floor((view.get("pot") or 0) * CBET_POT)
                sized = _sized(view, bet)
                if sized is not None:
                    return sized
            if (view.get("toCall") or 0) > 0:
                if strong and can_type(view, "call"):
                    return {"type": "call"}
                if can_type(view, "fold"):
                    return {"type": "fold"}
                return safe_legal(view)
            if can_type(view, "check"):
                return {"type": "check"}
            return safe_legal(view)

        if facing_raise(view):
            if is_premium(h):
                if "allin" in legal:
                    return {"type": "allin"}
                if view.get("canRaise") and can_type(view, "raise"):
                    to = clamp_to(view, view.get("minRaiseTo"))
                    if to is not None:
                        return {"type": "raise", "to": to}
                if can_type(view, "call"):
                    return {"type": "call"}
            if LATE_3BET and single_uncalled_min_open(view):
                me = seat_position(view)
                opener = opener_position(view)
                late_open = opener in ("HJ", "CO", "BTN", "SB")
                behind = me in ("BTN", "SB", "BB")
                hj_three = me == "HJ" and opener != me
                band = is_open_band(h) or (me == "BB" and opener == "SB" and is_bb_vs_sb_extra(h))
                if opener != me and band and (hj_three or (late_open and behind)) and view.get("canRaise") and can_type(view, "raise"):
                    sized = _sized(view, BLOCKER_X * single_open_to(view))
                    if sized is not None and sized["type"] == "raise":
                        return sized
            if (
                single_uncalled_min_open(view)
                and is_late_blocker_seat(view)
                and is_blocker(h)
                and mix_unit(view) < 0.21
            ):
                if view.get("canRaise") and can_type(view, "raise"):
                    sized = _sized(view, BLOCKER_X * single_open_to(view))
                    if sized is not None and sized["type"] == "raise":
                        return sized
            return fold_or_check(view)

        if is_premium(h) and "allin" in legal:
            return {"type": "allin"}
        if is_premium(h) and view.get("canRaise") and can_type(view, "raise"):
            to = clamp_to(view, 300)
            if to is not None:
                return {"type": "raise", "to": to}
        medium = is_open_band(h) if keeps_small_pairs(view) else is_utg_open_band(h)
        late = is_co_or_btn(view) and (
            is_late_steal(h) or (BTN_WIDE and seat_position(view) == "BTN" and folded_to_us(view) and is_btn_wide(h))
        )
        sb = SB_STEAL and seat_position(view) == "SB" and folded_to_us(view) and is_sb_steal_band(h)
        if (medium or late or sb) and view.get("canRaise") and can_type(view, "raise"):
            to = clamp_to(view, 300)
            if to is not None:
                return {"type": "raise", "to": to}
        if (view.get("toCall") or 0) == 0 and can_type(view, "check"):
            return {"type": "check"}
        return fold_or_check(view)
    except Exception:
        return safe_legal(view)
