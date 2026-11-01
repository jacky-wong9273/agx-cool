"""Train-only chip target and step shaping for GAE.

True chip delta is not modified here. PFSP, the rolling CSV, greedy
panels, and eval honesty all keep the raw per-hand delta
(`raw_mbb` = delta × 10, platform mbb with BB = 100). R1–R3 never enter that number.

`train_chip_delta` is the copy that becomes the terminal GAE reward, after
`/ reward_scale` (default 1000). Defaults are raw: `--reward-cap-bb 0` and
`--spr-jam-cap-bb 0`. The winsorize functions stay so a later soft clamp
can be turned on, but they are not the primary path.

Step shaping is already in GAE units (the same units as chip_delta /
reward_scale). It is added on the decision that took the action:

- R1 `fold_penalty` −0.02 on an ordinary fold (`to_call > 0`, or check
  is not legal).
- R2 `free_check_fold_penalty` −0.20 when the seat folds with `to_call == 0`
  and check is legal. R1 is not also added.
- R3 `check_bonus` +0.01 on a check. A call (`to_call > 0`) does not get it.
- R4 raise / all-in / call: 0 here. The raw terminal chip delta flows back
  through GAE only.

AA / KK / QQ skip a clamp when one is on. A monster jam has to keep its
full chip delta in the advantage.
"""
import bootstrap  # noqa: F401
from poker import BB as BB_CHIPS
from poker import CHECK_CALL, FOLD

# GAE units after / reward_scale. 1 bb = 100 chips = 0.1 GAE at scale 1000.
# |R2| = 10 × |R1|, |R3| = 0.5 × |R1|.
FOLD_PENALTY = -0.02
FREE_CHECK_FOLD_PENALTY = -0.20
CHECK_BONUS = 0.01


def raw_mbb(delta):
    """Logged platform mbb/hand. R1–R3 are not added.

    BB = 100 chips, so 1 chip = 0.01 BB = 10 mbb and mbb = delta × 10.
    v10 divided by 10 here, which made every trainer mbb 100× too small.
    """
    return float(delta) * 10.0


def shape_step_reward(
    action,
    to_call,
    check_legal,
    fold_penalty=FOLD_PENALTY,
    free_check_fold_penalty=FREE_CHECK_FOLD_PENALTY,
    check_bonus=CHECK_BONUS,
):
    """Constant step reward in GAE units for the action that was taken.

    Raise, all-in, and call return 0. There is no second, untaken fold
    outcome mixed in.
    """
    action = int(action)
    to_call = int(to_call or 0)
    if action == FOLD:
        if to_call == 0 and check_legal:
            return float(free_check_fold_penalty)
        return float(fold_penalty)
    if action == CHECK_CALL and to_call == 0:
        return float(check_bonus)
    return 0.0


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
