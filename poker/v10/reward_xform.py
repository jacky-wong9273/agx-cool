"""Train-only chip target for GAE. True chip delta is not modified here.

PFSP, the rolling CSV, greedy baselines, and eval honesty all keep the raw
per-hand delta (mbb = delta/10 with bb = 100). The number returned from
`train_chip_delta` is the copy that becomes the terminal GAE reward, after
`/ reward_scale`.

Two mild winsorizes, both in big blinds of chips:

- `--reward-cap-bb` (default 80, 0 = off) clamps |delta| on every non-premium
  hand.
- `--spr-jam-cap-bb` (default 40, 0 = off) tightens that clamp when the hand
  ended all-in and effective SPR at the all-in decision is above
  `--spr-jam-thr` (default 6). The sign is kept and up to 40bb still trains.
  It is not a multiplier that can zero the pot. Deeper SPR does not shrink
  the cap further — the signed default is already the mild setting.

AA / KK / QQ skip both clamps. A monster jam has to keep its full chip
delta in the advantage, or the cap teaches the net to give up the nuts.
"""
import bootstrap  # noqa: F401
from poker import BB as BB_CHIPS


def spr_of(view):
    """Effective stack / pot at this decision.

    Stack is `me.stack`. When other players are still in the pot, effective
    stack is min(hero, the largest remaining opponent stack): that is the
    most that can be won or lost from this decision. Folded seats are not
    in the effective stack. Returns None when the pot is empty.
    """
    pot = float(view.get("pot") or 0)
    if pot <= 0:
        return None
    me = view.get("me") or {}
    stack = float(me.get("stack") or 0)
    me_seat = me.get("seat")
    opp = []
    for p in view.get("players") or []:
        if p.get("seat") == me_seat:
            continue
        if p.get("state") == "folded":
            continue
        opp.append(float(p.get("stack") or 0))
    eff = min(stack, max(opp)) if opp else stack
    return eff / pot


def train_chip_delta(delta, spr, ended_allin, reward_cap_bb, spr_jam_cap_bb, spr_jam_thr, premium):
    """Return (train_chips, capped).

    `capped` is true when the GAE target differs from the raw chip delta.
    Premiums (AA/KK/QQ) return the raw delta and capped=False.
    """
    delta = float(delta)
    if premium:
        return delta, False
    cap = None
    if reward_cap_bb and float(reward_cap_bb) > 0:
        cap = float(reward_cap_bb) * float(BB_CHIPS)
    deep_jam = (
        spr_jam_cap_bb
        and float(spr_jam_cap_bb) > 0
        and ended_allin
        and spr is not None
        and float(spr) > float(spr_jam_thr)
    )
    if deep_jam:
        jam_cap = float(spr_jam_cap_bb) * float(BB_CHIPS)
        cap = jam_cap if cap is None else min(cap, jam_cap)
    if cap is None:
        return delta, False
    clipped = delta
    if clipped > cap:
        clipped = cap
    elif clipped < -cap:
        clipped = -cap
    return clipped, clipped != delta
