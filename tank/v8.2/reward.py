"""Jacky v8 reward.

Default (training), ``--reward default``:
  Every W=50 ticks, on windows [0, W), [W, 2W), ...
    +2 * Δstars + 3 * Δkills − 0.5 * hp_lost
    − 0.25 per star a rival picked up in the window (while this seat has lives)
    − 0.5 if the window was idle (see ``window_idle``)
  hp_lost is hull damage inside that window only.
  Shield absorbs are not hull damage.
  A lost life is not an extra dense subtraction: the taken-out curve
  is the only death / life term. Official 2×lives still affects place
  via the score, and is not also charged inside the window.
  Each death at tick t adds the taken-out curve. t/T uses the
  scheduled match length, including when the match ends early.
  Place when the match ends (sole survivor, same-tick wipe, or tick T):
  +50 / 0 / −40 / −60, and seats tied on (score, kills, stars, lives,
  deaths) share the mean bonus of the places they occupy.

Ablations:
  locked      — the PR #39 reward: dense, taken-out, and the place table
                with the seat-index tiebreak. No idle, no star-denied.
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

REWARD_MODES = ("default", "locked", "place_only", "place_jacky")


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


def window_dense(
    delta_stars: float,
    delta_kills: float,
    hp_lost: float,
    star_coef: float = 2.0,
) -> float:
    """Hull-only window term. No lives, no shield absorbs, no death lump.

    ``star_coef`` is +2 in the full run. The v8.2 star curriculum passes +8.
    """
    return float(star_coef) * float(delta_stars) + 3.0 * float(delta_kills) - 0.5 * float(hp_lost)


def window_center(dist_before: float, dist_after: float, coef: float = 0.0) -> float:
    """Signed dense breadcrumb toward the map center. Added inside the dense term.

    ``dist_*`` is Manhattan distance in cells to the floored center. The
    result is positive when the seat ended the window closer than it
    started. A trip out and back sums to zero, so pacing the edge does not
    farm it. ``coef`` is 0 outside the star curriculum (v8.1 lesson: the
    5×5 tile view from a corner does not show the center, so the heavy
    star term never fires until something pays for the walk in).
    """
    if not coef:
        return 0.0
    return float(coef) * (float(dist_before) - float(dist_after))


def window_idle(
    alive_ticks: int,
    window: int,
    engaged: bool,
    delta_stars: int,
    delta_kills: int,
    dealt: int,
) -> bool:
    """True when a whole window passed with no progress and no contact.

    The seat was alive on every tick of a full window, never came within
    ``IDLE_NEAR`` of a live star or a living rival, picked up no star, took
    no kill, and dealt no hull damage. A death or a respawn inside the
    window, and the short window when a match ends early, are never idle.
    """
    if alive_ticks < window:
        return False
    return not engaged and delta_stars == 0 and delta_kills == 0 and dealt == 0


def place_bonus(place_index: int, mode: str) -> float:
    """place_index 0 is 1st."""
    if mode == "place_jacky":
        table = PLACE_JACKY
    else:
        # default, locked, and place_only share the +50/0/−40/−60 table
        table = PLACE_DEFAULT
    if place_index < 0 or place_index >= len(table):
        return 0.0
    return float(table[place_index])


def shared_place_bonus(order: list[int], keys: list[tuple], mode: str) -> list[float]:
    """Place bonus per seat, with full ties sharing the mean of their places.

    ``order`` is seats from 1st to last. ``keys[seat]`` is the ranking key
    without the seat index. Seats whose keys are equal split the bonuses of
    the places they cover, so a four-way tie on the default table is −12.5
    each instead of +50 / 0 / −40 / −60 by seat index.
    """
    out = [0.0] * len(order)
    rank = 0
    while rank < len(order):
        end = rank + 1
        while end < len(order) and keys[order[end]] == keys[order[rank]]:
            end += 1
        share = sum(place_bonus(r, mode) for r in range(rank, end)) / (end - rank)
        for r in range(rank, end):
            out[order[r]] = share
        rank = end
    return out


def shares_ties(mode: str) -> bool:
    return mode == "default"


def uses_dense(mode: str) -> bool:
    return mode in ("default", "locked")


def uses_taken_out(mode: str) -> bool:
    return mode in ("default", "locked")


def uses_shaping(mode: str) -> bool:
    """Idle and star-denied terms. Only the default mode has them."""
    return mode == "default"
