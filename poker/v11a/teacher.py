"""R4: teacher H1-v7' = H1-v7 (poker/v10/h1v7.py, port of agx version 7
`f8cb1d2`) projected onto the allowed set. PLAN_v11_A_hybrid.md §4.3.

| H1-v7 output | spot | H1-v7' class |
| --- | --- | --- |
| allin | JAM allowed (SPR_eff <= 3) | JAM |
| allin | preflop premium unopened, SPR_eff > 3 | RM, else RL, else CC |
| allin | preflop premium facing a raise, SPR_eff > 3 | RL, else RM, else CC |
| allin | postflop, SPR_eff > 3 | RL, else CC |
| allin | anything else not allowed | CC |
| raise / bet to X | any | the allowed bucket nearest X by |log| chip ratio, ties to the smaller class (RX included when it is in the menu), else CC |
| fold | premium inside the floor's scope | CC |
| check / call / fold | otherwise | same class |

H1-v7's own sizes land exactly on buckets: open to 300 = RM unopened,
3x the open = RM facing one open, flop c-bet floor(pot/3) = RS.
"""
import math

import bootstrap  # noqa: F401
import h1v7
from rules import CC, FOLD, JAM, RL, RM, pf_raises, resolve


def _first(chain, A, alias):
    for c in chain:
        r = resolve(c, A, alias)
        if r is not None:
            return r
    return CC


def nearest_bucket(to, A, totals):
    """Allowed bucket whose total is nearest `to` by |log ratio|; ties go to the smaller."""
    best, bd = None, None
    for cls in sorted(totals):
        if cls not in A:
            continue
        d = abs(math.log(max(1, int(totals[cls]))) - math.log(max(1, int(to))))
        if bd is None or d < bd - 1e-12:
            best, bd = cls, d
    return best


def project(view, A, totals, alias):
    """Returns (k_T, info). info: teacher raw action, rule used, snap source."""
    raw = h1v7.act(view)
    t = raw.get("type") if isinstance(raw, dict) else None
    preflop = (view.get("street") or "preflop") == "preflop"
    info = {"raw": raw, "rule": None}
    if t == "allin":
        if JAM in A:
            info["rule"] = "jam"
            return JAM, info
        if preflop and h1v7.is_premium(h1v7.hand_parts(view["me"]["cards"])):
            if pf_raises(view) == 0:
                info["rule"] = "premium_unopened_spr_gt3"
                return _first((RM, RL), A, alias), info
            info["rule"] = "premium_facing_spr_gt3"
            return _first((RL, RM), A, alias), info
        if not preflop:
            info["rule"] = "postflop_jam_spr_gt3"
            return _first((RL,), A, alias), info
        info["rule"] = "allin_not_allowed"
        return CC, info
    if t in ("raise", "bet"):
        to = raw.get("to")
        k = nearest_bucket(to, A, totals) if isinstance(to, (int, float)) and not isinstance(to, bool) else None
        if k is None:
            info["rule"] = "raise_no_bucket"
            return CC, info
        info["rule"] = "raise_snap"
        info["snap"] = [int(to), int(totals[k])]
        return k, info
    if t == "fold":
        if FOLD in A:
            info["rule"] = "fold"
            return FOLD, info
        info["rule"] = "fold_floor"
        return CC, info
    info["rule"] = "check_call" if t in ("check", "call") else "unknown"
    return CC, info
