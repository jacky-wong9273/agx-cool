"""Train-loop clocks for poker-v11 (unchanged from v10). Not a tip.

`frac` is table-hands / target, the same clock the aux terms already use.
These helpers do not write checkpoints and do not touch the tip schema.
"""

ENT0 = 0.02
ENT1 = 0.008
TEMP0 = 1.3
TEMP1 = 1.0
EPS0 = 0.15
EPS1 = 0.05

HEAT0 = 0.15
HEAT1 = 0.03

FOLD_DIST_MIN_HANDS = 5_000_000
FOLD_DIST_THRESH = 0.85
FOLD_DIST_K = 3
STOP_FOLD_DIST = "fold_dist_abort"


def lin(x0, x1, frac):
    return x0 + (x1 - x0) * frac


def aux_coef(base, frac):
    """Linear anneal from the flag down to 20% of it. Stays inside [0, 0.05]."""
    return lin(base, base * 0.2, frac)


def _frac(frac):
    if frac < 0.0:
        return 0.0
    if frac > 1.0:
        return 1.0
    return frac


def heat_applied(bias):
    """True only when a caller opted into a positive heat nudge.

    The train default is 0, so the primary anti-war path does not add
    `heat_fold_loss`. A positive bias is still the old anneal helper, not
    the default.
    """
    return bias is not None and float(bias) > 0.0


def heat_fold_bias(frac, heat0=HEAT0, heat1=HEAT1):
    """Own linear clock: lin(heat0, heat1, frac). Default 0.15 → 0.03.

    This is not `aux_coef`. A disabled nudge (`heat0 <= 0`) stays off.
    The locked end is the residual 0.03, which keeps a thin anti-war
    nudge on non-premium `pf_raise_n >= 2` rows.
    """
    if heat0 <= 0.0:
        return 0.0
    return lin(heat0, heat1, _frac(frac))


def explore_schedule(frac, ent0=ENT0, ent1=ENT1, eps0=EPS0, eps1=EPS1, temp0=TEMP0, temp1=TEMP1):
    """Entropy, ε, and temperature at `frac`. End floors are ent1, eps1, temp1.

    Fold mass does not add an extra entropy bonus. The caller passes only the clock.
    """
    f = _frac(frac)
    return {
        "ent_c": lin(ent0, ent1, f),
        "eps": lin(eps0, eps1, f),
        "temp": lin(temp0, temp1, f),
    }


def fold_mass(dist):
    """Fold share of a rolling `[f, c, r, a]` window, or a bare fold fraction."""
    if isinstance(dist, (int, float)):
        return float(dist)
    return float(dist[0])


def observe_fold_window(
    hands,
    dist,
    streak,
    *,
    min_hands=FOLD_DIST_MIN_HANDS,
    thresh=FOLD_DIST_THRESH,
    k=FOLD_DIST_K,
):
    """One rolling dist window, the same window the train log prints.

    Returns `(streak, decision)`. `decision` is None when training continues.
    An abort is fail-closed: non-zero exit, `stop_reason=fold_dist_abort`,
    live nets not tippable, no export, no promote of latest.
    """
    mass = fold_mass(dist)
    if mass >= thresh:
        streak = int(streak) + 1
    else:
        streak = 0
    if hands >= min_hands and streak >= k:
        return streak, {
            "stop_reason": STOP_FOLD_DIST,
            "exit_code": 1,
            "tippable": False,
            "promote_latest": False,
            "write_export": False,
            "dist_f": mass,
            "hands": int(hands),
            "streak": streak,
        }
    return streak, None


def fold_abort_message(decision):
    return (
        f"stop_reason={decision['stop_reason']} hands={decision['hands']} "
        f"dist_f={decision['dist_f']:.4f} streak={decision['streak']} tippable=0"
    )


def checkpoint_blocks_resume(ck):
    """An aborted foldbot checkpoint must not resume and must not be tipped."""
    if not isinstance(ck, dict):
        return False
    if ck.get("stop_reason") == STOP_FOLD_DIST:
        return True
    return ck.get("tippable") is False
