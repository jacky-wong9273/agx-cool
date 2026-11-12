"""Plan A rules layer: R0 facts, R1 size menu, R2 premium floor, R3 jam floor.

PLAN_v11_A_hybrid.md §3.1–§3.4 and §4.1. These functions decide which classes
the residual may choose from. The net never sees an illegal class, never
emits a chip total, and cannot remove a floor.

Classes (7), in order: FOLD, CC (check or call), RS, RM, RL, JAM, RX
(raise_x, the 2x-pot bucket). JAM stays 5 and RX stays 6. Do not swap them.

Size contract (§3.3, plus the C1' bucket as a policy class):
- Preflop RS / RM / RL are unchanged: multiples of the amount to match
  (`me.bet + toCall`, the last raise-to): RS = 2.5x, RM = 3x, RL = pot-raise
  (cur + pot + toCall). Unopened: 250 / 300 / 350. Facing an open to 300:
  750 / 900 / 1,050. Preflop is not a pot-fraction menu for those three.
- Postflop RS / RM / RL are unchanged: cur + f * (pot + toCall), f = 1/3, 1/2, 1.
- RX, both streets: cur + 2 * span, where cur = int(me.bet) + int(toCall) and
  span = int(pot) + int(toCall). There is no second size above 2x pot.
- A bucket is clamped up to minRaiseTo. It is legal only when canRaise holds,
  `raise` or `bet` is in legal, and the clamped total is <= maxRaiseTo - 1.
  A bucket that would reach maxRaiseTo is illegal; it is not turned into a jam.
- Buckets that land on the same chip total collapse into the smaller class.
- RX uses that same R1 rule. It has no SPR gate. "Preflop raise above pot at
  SPR > 3" is an attribution class, not a legality predicate. The jam floor
  drops JAM only, and only when SPR_eff > 3.
- `extra_2x` defaults on, so allowed() includes RX. Pass False for the
  six-class C1 probe. A default-off allowed() would drop the lever.
"""
import bootstrap  # noqa: F401
from reward_xform import spr_of

FOLD, CC, RS, RM, RL, JAM = range(6)
RX = 6  # raise_x. Not reordered with JAM.
NC = 7
CLASS_NAMES = ("fold", "check_call", "raise_s", "raise_m", "raise_l", "jam", "raise_x")
assert CLASS_NAMES[JAM] == "jam" and CLASS_NAMES[RX] == "raise_x"
assert (JAM, RX, NC) == (5, 6, 7) and len(CLASS_NAMES) == NC
BUCKETS = (RS, RM, RL, RX)
JAM_SPR_MAX = 3.0
PREMIUM_ANY_PREFLOP = ("AA", "KK")
PREMIUM_FIRST_PREFLOP = ("QQ", "AK")
_RANKS = "23456789TJQKA"
_AGG = ("raise", "bet", "allin")


def card_rank(card):
    """Rank 2..14. Accepts 'Ts' and '10s' for ten."""
    s = str(card)
    if s.startswith("10"):
        return 10
    return _RANKS.index(s[0].upper()) + 2


def card_suit(card):
    return str(card)[-1].lower()


def hole_code(view):
    """'AK', 'QQ', 'T9', ... high rank first. Suit and card order do not matter."""
    cards = ((view.get("me") or {}).get("cards")) or []
    if len(cards) != 2:
        return None
    hi, lo = sorted((card_rank(c) for c in cards), reverse=True)
    return _RANKS[hi - 2] + _RANKS[lo - 2]


def premium_code(view):
    """AA, KK, QQ, or AK (either order, any suits); else None."""
    code = hole_code(view)
    if code in PREMIUM_ANY_PREFLOP + PREMIUM_FIRST_PREFLOP:
        return code
    return None


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def is_me(view, a):
    me = view.get("me") or {}
    if _is_int(a.get("player")) and _is_int(me.get("player")):
        return a.get("player") == me.get("player")
    if _is_int(a.get("seat")) and _is_int(me.get("seat")):
        return a.get("seat") == me.get("seat")
    return False


def _on_street(a, street):
    s = a.get("street")
    if street == "preflop":
        return (not s) or s == "preflop"
    return s == street


def street_raises(view, street=None):
    street = street or view.get("street") or "preflop"
    return sum(1 for a in (view.get("actions") or []) if a and a.get("type") in _AGG and _on_street(a, street))


def pf_raises(view):
    return street_raises(view, "preflop")


def acted_this_street(view):
    street = view.get("street") or "preflop"
    return any(a and _on_street(a, street) and is_me(view, a) for a in (view.get("actions") or []))


def first_preflop_decision(view):
    return (view.get("street") or "preflop") == "preflop" and not acted_this_street(view)


def floor_scope(view):
    """R2. True when FOLD must be removed. Preflop only; no postflop floor.

    AA/KK: every preflop decision. QQ/AK: the first preflop decision.
    """
    if (view.get("street") or "preflop") != "preflop":
        return False
    code = premium_code(view)
    if code in PREMIUM_ANY_PREFLOP:
        return True
    return code in PREMIUM_FIRST_PREFLOP and first_preflop_decision(view)


def spr_eff(view):
    return spr_of(view)


def jam_allowed_by_spr(view):
    """R3. All-in is allowed only when SPR_eff <= 3.0."""
    s = spr_of(view)
    return s is not None and s <= JAM_SPR_MAX


def raise_kind(view):
    legal = view.get("legal") or []
    if "raise" in legal:
        return "raise"
    if "bet" in legal:
        return "bet"
    return None


def raw_bucket_totals(view, extra_2x=True):
    """Unclamped bucket totals for this street, as integers.

    RX is cur + 2 * span on every street. RS / RM / RL are unchanged.
    extra_2x=False keeps the six-class probe menu.
    """
    me = view.get("me") or {}
    tc = int(view.get("toCall") or 0)
    cur = int(me.get("bet") or 0) + tc
    pot = int(view.get("pot") or 0)
    span = pot + tc
    if (view.get("street") or "preflop") == "preflop":
        raw = {RS: (5 * cur) // 2, RM: 3 * cur, RL: cur + span}
    else:
        raw = {RS: cur + span // 3, RM: cur + span // 2, RL: cur + span}
    if extra_2x:
        raw[RX] = cur + 2 * span
    return raw


def menu(view, extra_2x=True):
    """R1. Returns (totals, alias).

    totals: legal bucket class -> street-total chips.
    alias: deduped class -> the smaller class that holds the same total.
    """
    totals, alias = {}, {}
    if not view.get("canRaise") or raise_kind(view) is None:
        return totals, alias
    lo = int(view.get("minRaiseTo") or 0)
    hi = int(view.get("maxRaiseTo") or 0) - 1
    seen = {}
    for cls, t in sorted(raw_bucket_totals(view, extra_2x).items()):
        t = max(int(t), lo)
        if t > hi:
            continue
        if t in seen:
            alias[cls] = seen[t]
            continue
        seen[t] = cls
        totals[cls] = t
    return totals, alias


def allowed(view, extra_2x=True):
    """Allowed set A(view) = platform legal ∩ menu ∩ floors. Never empty.

    Returns (A, totals, alias, facts). `facts` records why a class is absent.
    RX is in the menu by default and is removed only by the R1 size rules
    (clamp, maxRaiseTo - 1, dedupe). The jam floor does not remove it.
    """
    legal = view.get("legal") or []
    tc = int(view.get("toCall") or 0)
    totals, alias = menu(view, extra_2x)
    A = {CC}
    if tc > 0 and "fold" in legal:
        A.add(FOLD)
    A |= set(totals)
    if "allin" in legal:
        A.add(JAM)
    prem = floor_scope(view)
    jam_ok = jam_allowed_by_spr(view)
    if prem:
        A.discard(FOLD)
    if not jam_ok:
        A.discard(JAM)
    facts = {
        "premium_floor": prem,
        "premium": premium_code(view),
        "jam_floor": ("allin" in legal) and not jam_ok,
        "spr_eff": spr_of(view),
        "pf_raises": pf_raises(view),
    }
    return A, totals, alias, facts


def resolve(cls, A, alias):
    """A class after dedupe, or None when it is not allowed."""
    c = alias.get(cls, cls)
    return c if c in A else None


def encode(cls, view, totals):
    """R5. Class -> platform action {type, to?}."""
    legal = view.get("legal") or []
    tc = int(view.get("toCall") or 0)
    if cls == FOLD:
        return {"type": "fold"}
    if cls == JAM:
        return {"type": "allin"}
    if cls in totals:
        return {"type": raise_kind(view), "to": int(totals[cls])}
    if tc == 0 and "check" in legal:
        return {"type": "check"}
    if "call" in legal:
        return {"type": "call"}
    return {"type": "check"}


def failsafe(view):
    """R6. Check if free; else call inside the premium scope, fold outside.

    When the scope cannot be computed (bad view), call: never fold a hand
    that might be a premium. Unlike v10's `passive_`, this never folds a
    premium facing a bet.
    """
    legal = (view or {}).get("legal") or []
    try:
        tc = int((view or {}).get("toCall") or 0)
    except Exception:
        tc = 1
    if tc == 0 and "check" in legal:
        return {"type": "check"}
    try:
        prem = floor_scope(view)
    except Exception:
        prem = True
    if not prem and "fold" in legal:
        return {"type": "fold"}
    if "call" in legal:
        return {"type": "call"}
    if "check" in legal:
        return {"type": "check"}
    if "fold" in legal:
        return {"type": "fold"}
    return {"type": "check"}
