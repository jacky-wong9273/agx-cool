"""Train-time spot labels derived from the existing platform view.

Nothing here is written into the 120-d feature vector. `featurize` stays
continuous-v1. Labels come from actions, stacks, pot, toCall, invested,
position, legal, and the same `made()` categories the feature vector already
uses.
"""
import bootstrap  # noqa: F401
from features import made
from reward_xform import spr_of


_AGG = ("bet", "raise", "allin")
# Postflop action order, first to act → last. BTN is in position.
_POST_ORDER = ("SB", "BB", "UTG", "HJ", "CO", "BTN")
_PREMIUM_RANK = set("QKA")


def is_qq_plus(view):
    """AA, KK, or QQ. AK is not in this gate."""
    cards = ((view.get("me") or {}).get("cards")) or []
    if len(cards) != 2:
        return False
    a, b = cards[0], cards[1]
    if not a or not b or a[0] != b[0]:
        return False
    return a[0] in _PREMIUM_RANK


def _on_street(action, street):
    s = action.get("street")
    if street == "preflop":
        return (not s) or s == "preflop"
    return s == street


def raise_count(view, street):
    n = 0
    for a in view.get("actions") or []:
        if not a or a.get("type") not in _AGG:
            continue
        if not _on_street(a, street):
            continue
        n += 1
    return n


def pf_raise_n(view):
    """Preflop bet/raise/allin count already in the action list.

    0 unopened, 1 facing an open (a raise now is a 3bet), 2 facing a 3bet
    (a raise now is a 4bet).
    """
    return raise_count(view, "preflop")


def st_raise_n(view):
    """Bet/raise/allin count on the street we are on right now."""
    return raise_count(view, view.get("street") or "preflop")


def pot_commit(view):
    """Hero chips already in the pot, over the chips hero can still lose.

    invested / (invested + stack). 0 before hero puts a chip in.
    """
    me = view.get("me") or {}
    invested = float(me.get("invested") or 0)
    stack = float(me.get("stack") or 0)
    denom = invested + stack
    if denom <= 0:
        return 0.0
    return invested / denom


def facing_heat(view):
    """4bet-or-higher preflop spot. A single open is not heat.

    Heat is pf_raise_n >= 2: two raises are already in, so the next raise
    is a 4bet. The first 3bet (pf_raise_n == 1) is left alone.
    """
    street = view.get("street") or "preflop"
    if street != "preflop":
        return False
    return pf_raise_n(view) >= 2


def _n_active(view):
    return sum(1 for p in (view.get("players") or []) if p.get("state") != "folded")


def in_position(view):
    """Hero is last to act among players who can still act postflop.

    All-in seats are skipped: they have no more action. Folded seats are
    skipped. Preflop order is different; check-back only asks postflop.
    """
    me = view.get("me") or {}
    me_pos = me.get("position")
    if me_pos not in _POST_ORDER:
        return False
    me_i = _POST_ORDER.index(me_pos)
    me_seat = me.get("seat", view.get("seat"))
    for p in view.get("players") or []:
        if p.get("seat") == me_seat:
            continue
        if p.get("state") in ("folded", "allin"):
            continue
        pos = p.get("position")
        if pos in _POST_ORDER and _POST_ORDER.index(pos) > me_i:
            return False
    return True


def weak_made(view):
    """High card, or one pair that is not top pair. Uses features.made."""
    cat, _uses, top_pair, _fd, _sd = made(view)
    return int(cat) <= 1 and not bool(top_pair)


def made_at_least_pair(view):
    cat, _uses, _tp, _fd, _sd = made(view)
    return int(cat) >= 1


def checkback_spot(view, spr_thr):
    """IP, multiway, high-SPR, weak-made, toCall = 0, postflop.

    All five gates are required. A heads-up c-bet spot is not a check-back
    bonus. Top pair is not weak-made, so AA/KK/QQ overpairs are not paid
    to check.
    """
    if (view.get("street") or "preflop") == "preflop":
        return False
    if int(view.get("toCall") or 0) != 0:
        return False
    if "check" not in (view.get("legal") or []):
        return False
    if _n_active(view) < 3:
        return False
    if not in_position(view):
        return False
    spr = spr_of(view)
    if spr is None or float(spr) <= float(spr_thr):
        return False
    return weak_made(view)


def calldown_spot(view):
    """Postflop, facing a bet, made hand is at least one pair."""
    if (view.get("street") or "preflop") == "preflop":
        return False
    if int(view.get("toCall") or 0) <= 0:
        return False
    return made_at_least_pair(view)


def context_from_view(view, spr_thr):
    """Labels packed onto a learnable trajectory step. Not features."""
    cat, _uses, top_pair, _fd, _sd = made(view)
    return {
        "premium": is_qq_plus(view),
        "pf_raise_n": pf_raise_n(view),
        "st_raise_n": st_raise_n(view),
        "pot_commit": pot_commit(view),
        "facing_heat": facing_heat(view),
        "to_call": int(view.get("toCall") or 0),
        "check_legal": "check" in (view.get("legal") or []),
        "post": (view.get("street") or "preflop") != "preflop",
        "made_cat": int(cat),
        "top_pair": bool(top_pair),
        "spr": spr_of(view),
        "checkback_ok": checkback_spot(view, spr_thr),
        "calldown_ok": calldown_spot(view),
    }
