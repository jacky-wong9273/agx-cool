"""Jacky v8 reward.

Default (training):
  Every W=50 ticks, on windows [0, W), [W, 2W), ...
    +2 * Δstars + 3 * Δkills − 0.5 * hp_lost
  hp_lost is hull damage inside that window only.
  Shield absorbs are not hull damage.
  A lost life is not an extra dense subtraction: the taken-out curve
  is the only death / life term. Official 2×lives still affects place
  via the score, and is not also charged inside the window.
  Each death at tick t adds the taken-out curve. t/T uses the
  scheduled match length, including when the match ends early.
  Place when the match ends (sole survivor, same-tick wipe, or tick T):
  +50 / 0 / −40 / −60.

Ablations:
  place_only  — place table only (no windows, no taken-out)
  place_jacky — +100 / −20 / −80 / −100 only
"""

from __future__ import annotations

import math

from tank.v8.constants import (
    PLACE_DEFAULT,
    PLACE_JACKY,
    TAKEN_OUT_C,
    TAKEN_OUT_SCALE,
)


def taken_out_penalty(t: float, match_ticks: float, c: float = TAKEN_OUT_C, scale: float = TAKEN_OUT_SCALE) -> float:
    """−scale × (1 − exp(c*(t/T − 1))) / (1 − exp(−c)).

    t = 0 → −scale. t = T → 0. With c = 2 and scale = 50 the midpoint
    t = T/2 is about −36.55 (the brief's "mid ≈ −31" does not match c = 2;
    the closed form is what training uses).
    """
    if match_ticks <= 0:
        return -float(scale)
    ratio = float(t) / float(match_ticks)
    num = 1.0 - math.exp(c * (ratio - 1.0))
    den = 1.0 - math.exp(-c)
    return -float(scale) * (num / den)


def window_dense(delta_stars: float, delta_kills: float, hp_lost: float) -> float:
    """Hull-only window term. No lives, no shield absorbs, no death lump."""
    return 2.0 * float(delta_stars) + 3.0 * float(delta_kills) - 0.5 * float(hp_lost)


def place_bonus(place_index: int, mode: str) -> float:
    """place_index 0 is 1st."""
    if mode == "place_jacky":
        table = PLACE_JACKY
    else:
        # default and place_only share the +50/0/−40/−60 table
        table = PLACE_DEFAULT
    if place_index < 0 or place_index >= len(table):
        return 0.0
    return float(table[place_index])


def uses_dense(mode: str) -> bool:
    return mode == "default"


def uses_taken_out(mode: str) -> bool:
    return mode == "default"
