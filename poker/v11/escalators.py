"""Frozen escalator scripts. Additives to the v10 pool, not a replacement.

Patterned on the H1-v7 rule actor: a pure function of the platform view
that returns `{type, to?}`. The trainer maps that through the same mask
check as H1-v7. They do not learn, and they are not a tip.

The point is preflop heat, with fold equity and a size mix. None of these
is an always-jam cartoon.

| id | when | mix (mix_unit over non-QQ+ hands) |
| --- | --- | --- |
| esc3 | facing one open (a 3bet spot) | 28% raise to ~3× open_to, next 18% call, else fold |
| esc4 | facing a 3bet (pf raises == 2) | 8% jam + 10% raise to ~3× the 3bet (18% 4bet, near the 17.6% field 4bet-vs-3bet) + 4% call, else fold |
| esc5 | facing a 4bet (pf raises >= 3) | 45% jam, else fold. Never calls. 30% 3bet of opens so it is actually in the hand to face the 4bet |

AA/KK/QQ always take the aggressive branch (3bet / 4bet / 5bet jam) so the
script still has monsters. Everyone else has a real fold share.

PFSP prior: unseen escalators use `--escalator-floor` (default 0.20) instead
of the usual unseen weight 1, and after they have hands their weight is
clamped to `[floor, --escalator-cap]` (default cap 1.50). The floor is the
early prior and the later minimum. It is not a pin: a raw weight already
above 0.20 is left alone. The cap is what stops a hot escalator from
filling all six frozen seats while v8, H1-v7, discrete v1, and best3 are
still near weight 1. `--pfsp-power` stays 1 and `--pfsp-mbb-scale` stays
10000. The clamp applies to esc3/esc4/esc5 only, not to v10_live.
"""
import h1v7
from spots import is_qq_plus, pf_raise_n


ESCALATOR_IDS = ("esc3", "esc4", "esc5")

# Faced-open mix for esc3. 0.28 sits inside the signed 25–30% band.
ESC3_3BET = 0.28
ESC3_CALL = 0.18

# Facing a 3bet. 0.08 + 0.10 = 0.18, just above the 17.6% field 4bet rate.
# Calls are the thin slice after that, so a continue is usually a 4bet.
ESC4_JAM = 0.08
ESC4_SIZE = 0.10
ESC4_CALL = 0.04

# esc5 3bets some opens so a later 4bet has someone to answer, then
# jam-or-fold. No call facing the 4bet.
ESC5_3BET = 0.30
ESC5_JAM = 0.45


def adjust_escalator_weights(ids, weights, stats, floor, cap):
    """See the module docstring. Non-escalator weights are copied through."""
    out = []
    stats = stats or {}
    for fid, w in zip(ids, weights):
        if fid not in ESCALATOR_IDS:
            out.append(float(w))
            continue
        hands = int((stats.get(fid) or {}).get("hands", 0) or 0)
        if hands <= 0:
            out.append(float(floor))
        else:
            out.append(min(float(cap), max(float(floor), float(w))))
    return out


def _legalize(view, act):
    legal = view.get("legal") or []
    if not isinstance(act, dict) or act.get("type") not in legal:
        return h1v7.safe_legal(view)
    if act["type"] in ("raise", "bet"):
        to = act.get("to")
        lo, hi = view.get("minRaiseTo"), view.get("maxRaiseTo")
        if lo is None or hi is None or isinstance(to, bool) or not isinstance(to, int):
            return h1v7.safe_legal(view)
        if not (int(lo) <= to <= int(hi) - 1):
            return h1v7.safe_legal(view)
    return act


def _finish(view, act):
    try:
        return _legalize(view, act)
    except Exception:
        return h1v7.safe_legal(view)


def _last_raise_to(view):
    last = None
    for a in view.get("actions") or []:
        if not a or (a.get("street") and a["street"] != "preflop"):
            continue
        if a.get("type") not in ("raise", "bet", "allin"):
            continue
        to = a.get("to")
        if isinstance(to, bool) or not isinstance(to, (int, float)) or to <= 0:
            continue
        last = float(to)
    return last


def _sized_multiple(view, multiple, base):
    """A legal street total near `multiple * base`, or None.

    Does not convert a too-big size into a jam. The caller decides whether
    this branch jams, calls, or folds.
    """
    if base is None or not view.get("canRaise"):
        return None
    kind = h1v7.raise_kind(view)
    if not kind:
        return None
    to = h1v7.clamp_to(view, float(multiple) * float(base))
    if to is None:
        return None
    hi = view.get("maxRaiseTo")
    if hi is None or to >= hi:
        return None
    if to < int(view["minRaiseTo"]) or to > int(hi) - 1:
        return None
    return {"type": kind, "to": int(to)}


def _fold_or_check(view):
    return h1v7.fold_or_check(view)


def _postflop(view):
    """Check, or fold to a bet. The escalators are a preflop lesson."""
    legal = view.get("legal") or []
    if int(view.get("toCall") or 0) <= 0 and "check" in legal:
        return {"type": "check"}
    if "fold" in legal:
        return {"type": "fold"}
    return h1v7.safe_legal(view)


def _monster_continue(view):
    """QQ+ does not take the fold branch. Jam if a sized raise does not fit."""
    sized = _sized_multiple(view, 3.0, _last_raise_to(view) or view.get("minRaiseTo"))
    if sized is not None:
        return sized
    if "allin" in (view.get("legal") or []):
        return {"type": "allin"}
    if "call" in (view.get("legal") or []):
        return {"type": "call"}
    return _fold_or_check(view)


def act_esc3(view):
    """Wide 3bet of faced opens. Not a 4bet bot, and not a jam-only bot."""
    try:
        if view.get("street") != "preflop":
            return _finish(view, _postflop(view))
        nraise = pf_raise_n(view)
        monster = is_qq_plus(view)
        if nraise == 1:
            if monster:
                return _finish(view, _monster_continue(view))
            u = h1v7.mix_unit(view)
            if u < ESC3_3BET:
                sized = _sized_multiple(view, 3.0, _last_raise_to(view))
                if sized is not None:
                    return _finish(view, sized)
            if u < ESC3_3BET + ESC3_CALL and "call" in (view.get("legal") or []):
                return _finish(view, {"type": "call"})
            return _finish(view, _fold_or_check(view))
        if nraise >= 2 and monster:
            return _finish(view, _monster_continue(view))
        return _finish(view, _fold_or_check(view))
    except Exception:
        return h1v7.safe_legal(view)


def act_esc4(view):
    """Rarely calls a 3bet. 4bets or jams at about the field heat rate."""
    try:
        if view.get("street") != "preflop":
            return _finish(view, _postflop(view))
        nraise = pf_raise_n(view)
        monster = is_qq_plus(view)
        if nraise == 2:
            if monster:
                u = h1v7.mix_unit(view)
                if u < 0.5 and "allin" in (view.get("legal") or []):
                    return _finish(view, {"type": "allin"})
                return _finish(view, _monster_continue(view))
            u = h1v7.mix_unit(view)
            if u < ESC4_JAM and "allin" in (view.get("legal") or []):
                return _finish(view, {"type": "allin"})
            if u < ESC4_JAM + ESC4_SIZE:
                sized = _sized_multiple(view, 3.0, _last_raise_to(view))
                if sized is not None:
                    return _finish(view, sized)
            if u < ESC4_JAM + ESC4_SIZE + ESC4_CALL and "call" in (view.get("legal") or []):
                return _finish(view, {"type": "call"})
            return _finish(view, _fold_or_check(view))
        if nraise == 1 and monster:
            return _finish(view, _monster_continue(view))
        return _finish(view, _fold_or_check(view))
    except Exception:
        return h1v7.safe_legal(view)


def act_esc5(view):
    """After a 4bet: 5bet jam or fold. No call. Forces an escape line."""
    try:
        if view.get("street") != "preflop":
            return _finish(view, _postflop(view))
        nraise = pf_raise_n(view)
        monster = is_qq_plus(view)
        if nraise >= 3:
            if monster and "allin" in (view.get("legal") or []):
                return _finish(view, {"type": "allin"})
            if monster:
                return _finish(view, _monster_continue(view))
            u = h1v7.mix_unit(view)
            if u < ESC5_JAM and "allin" in (view.get("legal") or []):
                return _finish(view, {"type": "allin"})
            return _finish(view, _fold_or_check(view))
        if nraise == 1 and (monster or h1v7.mix_unit(view) < ESC5_3BET):
            sized = _sized_multiple(view, 3.0, _last_raise_to(view))
            if sized is not None:
                return _finish(view, sized)
            if monster and "allin" in (view.get("legal") or []):
                return _finish(view, {"type": "allin"})
            return _finish(view, _fold_or_check(view))
        if monster and nraise >= 1:
            return _finish(view, _monster_continue(view))
        return _finish(view, _fold_or_check(view))
    except Exception:
        return h1v7.safe_legal(view)


ACT_FNS = {"esc3": act_esc3, "esc4": act_esc4, "esc5": act_esc5}
