"""Jacky v8 reward.

Rank (training default from v8.3), ``--reward rank``. Every term is in
official points:
  Every W=50 ticks: +2 * Δstars + 3 * Δkills − 0.5 * hp_lost
    − 0.25 / stars_per_wave per star a rival picked up (while this seat has lives)
    − 0.5 if the window was idle
  Each death at tick t: −(2 + ρ × ticks_out / W), the life plus the points a
    live seat earns while this one is out. ticks_out is the respawn trip
    (78) for a death with lives left and every tick left for the final one.
  Place when the match ends: +9 / +3 / −3 / −9. v8.5 (``--place-key
    points``) ranks on official points alone and seats tied on points
    share, so a hull chip in a 6-point tie moves nothing. v8.4
    (``standings``) ranks on the official standings (points, lives, alive
    hp, damage dealt, elimination tick), full ties shared. Logs and the
    held league always use the official standings.
  The breadcrumb is a potential: a dead seat stands at its spawn, so a
    death returns the walk in and a respawn cannot be paid for it twice.
    v8.5 (``--breadcrumb star``) pays each tick for the shortest open path
    to the nearest live star, else the nearest star site, and keeps
    ``--breadcrumb-full`` after the bridge. v8.4 (``center``) pays each
    window for Manhattan cells to (10, 10) and ends at 0.

Default (v8.2), ``--reward default``:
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

from tank.scripted.engine.constants import (
    ABILITY_SUCCESS,
    ABILITY_WASTE,
    FORFEIT_RATE,
    FORFEIT_RESPAWN_TICKS,
    IDLE_STAR_PRESENT,
    MAX_TICKS,
    PLACE_DEFAULT,
    PLACE_JACKY,
    PLACE_RANK,
    PLACE_SPAN,
    PLACE_STEP,
    REWARD_WINDOW,
    SCORE_LIFE,
    TAKEN_OUT_C,
    TAKEN_OUT_SCALE,
    USELESS_MOVE_WALL,
    USELESS_SELF_BOMB,
    USELESS_WALL_FIRE,
    V89_ABILITY_IDLE_COEF,
    V89_ABILITY_IDLE_TAU,
    V89_ACTIVE_HIT,
    V89_ACTIVE_KILL,
    V89_ACTIVE_STAR,
    V89_LIFE_LOSS,
    V89_MOVE_STAR,
    PATH_EDGE_CHEBYSHEV,
    PATH_MID_CELL,
    PATH_MID_HALF,
    V89_PATH_CLOSER,
    V89_PATH_FARTHER,
    V89_PATH_WAVE_CAP,
    V89_RANK_TABLE,
    V89_REPAIR_BASE,
    V89_RICOCHET,
    V89_SHOOT_BREAK,
    V89_SHOOT_HIT,
    V89_SHOOT_KILL,
    V89_UNSEEN_CANCEL,
    V89_UNSEEN_ENTER,
    V89_WAVE,
    V811_ABILITY_IDLE_COEF,
    V811_ABILITY_IDLE_TAU,
    V811_ACTIVE_BASE,
    V811_ACTIVE_KILL,
    V811_ACTIVE_STAR,
    V811_GRASS_BASE,
    V811_IDLE_TAU,
    V811_LIFE_1,
    V811_LIFE_2,
    V811_LIFE_3,
    V811_MOVE_KILL_SHARE,
    V811_MOVE_STAR,
    V811_MOVE_STAR_SHARE,
    V811_PATH_CLOSER,
    V811_PATH_FARTHER,
    V811_RICOCHET,
    V811_SHOOT_BREAK,
    V811_SHOOT_HIT,
    V811_SHOOT_KILL,
    V812_ACTIVE_BASE,
    V812_ACTIVE_KILL,
    V812_ACTIVE_STAR,
    V812_BREAK_SIGHT,
    V812_MOVE_KILL_SHARE,
    V812_MOVE_STAR,
    V812_MOVE_STAR_SHARE,
    V812_PATH_ALPHA0,
    V812_PATH_BETA0,
    V812_PATH_D_MAX,
    V812_PATH_GAMMA,
    V812_SHOOT_BREAK,
    V812_SHOOT_KILL,
    V812_SIGHT_CHEB,
    V812A_ABILITY_IDLE_BIND,
    V812A_ABILITY_IDLE_FLOOR,
    V812A_GRASS_BIND,
    V812A_GRASS_FLOOR,
    MAX_HP,
    SOLID,
    WASTED_SHOT,
)

REWARD_MODES = ("rank", "default", "locked", "place_only", "place_jacky")
# Breadcrumb target: the v8.5 star path or the v8.4 Manhattan center.
BREADCRUMBS = ("star", "center")
# Place-reward ranking: v8.5 points only, or the mode's standings key.
PLACE_KEYS = ("points", "standings")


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


def forfeit_penalty(
    t: float,
    match_ticks: float,
    final: bool,
    rate: float = FORFEIT_RATE,
    window: float = REWARD_WINDOW,
    respawn_ticks: float = FORFEIT_RESPAWN_TICKS,
) -> float:
    """Rank-mode death: −(life + rate × ticks out of play / window).

    A death with lives left is out for the respawn trip, capped at the
    ticks left. The final death is out for every tick left, so being taken
    out early costs the farming the seat can no longer do. ``match_ticks``
    is the scheduled length, as for the taken-out curve.
    """
    left = max(0.0, float(match_ticks) - float(t))
    out = left if final else min(float(respawn_ticks), left)
    return -(float(SCORE_LIFE) + float(rate) * out / float(window))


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
    """Signed dense breadcrumb toward the target. Added inside the dense term.

    ``dist_*`` is cells to the target: the star path (v8.5) or Manhattan
    to the floored center (v8.4). The result is positive when the seat
    ended closer than it started. A trip out and back sums to zero, so
    pacing does not farm it. v8.1 lesson: the 5×5 tile view from a corner
    does not show the center, so the star term never fires until
    something pays for the walk in.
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
    elif mode == "rank":
        table = PLACE_RANK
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


def points_place_bonus(scores: list[int], mode: str) -> list[float]:
    """Place bonus per seat on official points alone, seats tied on points sharing.

    Four seats on 6 share (+9 +3 −3 −9) / 4 = 0 on the rank table. Under
    the official standings their hull points order them, +9 for the
    fullest hull down to −9 for the most chipped; here a chip is worth
    only its dense −0.5.
    """
    keys = [(-int(s),) for s in scores]
    order = sorted(range(len(scores)), key=lambda i: keys[i] + (i,))
    return shared_place_bonus(order, keys, mode)


def shares_ties(mode: str) -> bool:
    return mode in ("default", "rank")


def uses_dense(mode: str) -> bool:
    return mode in ("default", "locked", "rank")


def uses_taken_out(mode: str) -> bool:
    """The v8.2 exponential curve. Rank mode prices deaths with ``forfeit_penalty``."""
    return mode in ("default", "locked")


def uses_forfeit(mode: str) -> bool:
    return mode == "rank"


def uses_shaping(mode: str) -> bool:
    """Idle and star-denied terms."""
    return mode in ("default", "rank")


def shaping_budget_typical() -> float:
    """One ordinary bad match of the v8.8 shaping charges, in official points.

    One ability that does nothing (−3), one idle window while a star is
    live (−1), two shells that die on steel or the border (−0.30), two
    gos rejected by terrain (−0.20), one bomb that hits only its owner
    (−0.5), and ten ordinary misses (−0.50). The pile is −5.5. The place
    table runs from +9 to −9, a span of 18, and one place step is 6, so
    this pile does not buy or lose a place by itself. Dense stays +2 a
    star, +3 a kill, and −0.5 a hull point.
    """
    return (
        float(ABILITY_WASTE)
        + float(IDLE_STAR_PRESENT)
        + 2.0 * float(USELESS_WALL_FIRE)
        + 2.0 * float(USELESS_MOVE_WALL)
        + float(USELESS_SELF_BOMB)
        + 10.0 * -float(WASTED_SHOT)
    )


def shaping_budget_fits() -> bool:
    """The typical pile is under one place step, and the step is under the span."""
    pile = abs(shaping_budget_typical())
    return pile < float(PLACE_STEP) < float(PLACE_SPAN) and float(ABILITY_SUCCESS) == 2.0


def shared_table_bonus(scores: list[int], table: tuple[float, ...]) -> list[float]:
    """Place-style share of ``table`` on a higher-is-better score. Ties split the places they cover."""
    keys = [(-int(s),) for s in scores]
    order = sorted(range(len(scores)), key=lambda i: keys[i] + (i,))
    out = [0.0] * len(scores)
    rank = 0
    while rank < len(order):
        end = rank + 1
        while end < len(order) and keys[order[end]] == keys[order[rank]]:
            end += 1
        share = sum(float(table[r]) for r in range(rank, end)) / (end - rank)
        for r in range(rank, end):
            out[order[r]] = share
        rank = end
    return out


def dense_rank_bonus(scores: list[int]) -> list[float]:
    """v8.9 points-rank: +0.15 / +0.05 / 0 / 0 every 50 ticks. Ties share. No end place."""
    return shared_table_bonus(scores, V89_RANK_TABLE)


def ability_idle_penalty(ticks: int) -> float:
    """−0.1 · exp(t/80). ``ticks`` is the consecutive ready-idle streak and starts at 1."""
    if ticks <= 0:
        return 0.0
    return float(V89_ABILITY_IDLE_COEF) * math.exp(float(ticks) / float(V89_ABILITY_IDLE_TAU))


def life_loss_penalty(lives_left: int, tick: int) -> float:
    """Each lost life is −2. Life 1, life 2, and life 3 are the same flat charge.

    ``lives_left`` is the count after the death. 2 is the first life lost,
    1 the second, 0 the third. ``tick`` is the death tick. Neither scales
    the charge: the (1200 − t) / 50 curve is gone.
    """
    del lives_left, tick
    return float(V89_LIFE_LOSS)


def repair_pickup_bonus(hp_before: float) -> float:
    """+(2.5 − hp_before). Full hull (3) is −0.5."""
    return float(V89_REPAIR_BASE) - float(hp_before)


def path_farther_scale(
    x: int,
    y: int,
    mid: int = PATH_MID_CELL,
    half: int = PATH_MID_HALF,
    edge: int = PATH_EDGE_CHEBYSHEV,
) -> float:
    """β multiplier from Chebyshev distance to map mid. α is not scaled.

    0 when ``max(|x − mid|, |y − mid|) <= half`` (the centered near-middle
    box). Rises linearly to 1 at ``edge`` (the map border). Monotone in
    that distance. A cell past the border stays at 1.
    """
    dist = max(abs(int(x) - int(mid)), abs(int(y) - int(mid)))
    if dist <= int(half):
        return 0.0
    span = float(edge) - float(half)
    if span <= 0.0:
        return 1.0
    return min(1.0, (float(dist) - float(half)) / span)


def path_shaping(
    dist_before: float,
    dist_after: float,
    closer: float | None = None,
    farther: float | None = None,
    *,
    cell: tuple[int, int] | None = None,
) -> float:
    """Signed path potential for one tick. Closer is +α, farther is −β·scale, else 0.

    ``dist_*`` is the open-tile BFS length to the live star, or to the map
    center when no star is live. Pay is only that change. An unchanged
    length pays 0 at every level: there is no flat distance wage. The
    result is ``+α · max(0, d_prev − d_now)`` or
    ``−β · scale · max(0, d_now − d_prev)``.

    ``cell`` is the tank cell when the Δ is booked. ``scale`` is
    ``path_farther_scale`` of that cell: 0 inside the near-middle box, 1
    at the map edge. Omitting ``cell`` uses scale 1, the raw β knob.
    The match always passes the cell. α is not scaled. A round trip of N
    cells at the edge nets ``+(α − β) · N``. The same trip inside the box
    nets ``+α · N``, because the farther half is 0.

    ``closer`` and ``farther`` default to the v8.9 dial. v8.10 warm passes
    the elevated pair; the signs, the mid-zero, and the wave cap stay.
    """
    alpha = float(V89_PATH_CLOSER if closer is None else closer)
    beta = float(V89_PATH_FARTHER if farther is None else farther)
    before = float(dist_before)
    after = float(dist_after)
    closed = before - after
    if closed > 0.0:
        return alpha * closed
    opened = after - before
    if opened > 0.0:
        scale = 1.0 if cell is None else path_farther_scale(cell[0], cell[1])
        if scale == 0.0:
            return 0.0
        return -beta * scale * opened
    return 0.0


def path_wave_pay(
    dist_before: float,
    dist_after: float,
    wave_sum: float,
    closer: float | None = None,
    farther: float | None = None,
    cap: float | None = None,
    *,
    cell: tuple[int, int] | None = None,
) -> tuple[float, float]:
    """``path_shaping`` clipped so the wave's running sum stays within ±cap.

    Returns ``(this tick's pay, the new running sum)``. The cap is on the
    sum, so a later step the other way spends room the clip held back.
    A zero distance change pays 0. A step that would push further past the
    cap pays 0 and does not flip sign. The default cap is ±1, so a wave of
    path gains sums to at most +1. v8.10 warm elevates α and β and leaves
    this cap at ±1 (not ±1.5). ``cell`` is forwarded to the β scale.
    """
    raw = path_shaping(dist_before, dist_after, closer, farther, cell=cell)
    total = float(wave_sum)
    if raw == 0.0:
        return 0.0, total
    limit = float(V89_PATH_WAVE_CAP if cap is None else cap)
    if raw > 0.0 and total >= limit:
        return 0.0, total
    if raw < 0.0 and total <= -limit:
        return 0.0, total
    updated = total + raw
    if updated > limit:
        updated = limit
    elif updated < -limit:
        updated = -limit
    return updated - total, updated


def unseen_total(entered: bool, converted: bool) -> float:
    """+1 for ever being unseen. −1 cancels it when that never becomes a hit or a star."""
    if not entered:
        return 0.0
    return float(V89_UNSEEN_ENTER) + (0.0 if converted else float(V89_UNSEEN_CANCEL))


def v89_role_rewards(events: dict) -> dict[str, float]:
    """Split one seat-tick of v8.9 events into the three PPO rewards.

    Ability idle and the ``active_*`` counts are added to every role.
    Points-rank and the empty wave are added to move only. Move, shoot,
    and ability specifics stay on their own role. Counts are already the
    tick's deltas. ``path`` is the already-scaled path potential for this
    tick (closer positive, farther negative, unchanged 0). It is move-only.
    There is no never-mid charge.
    """
    rank = float(events.get("rank", 0.0))
    wave = float(events.get("wave", 0.0))
    idle = float(events.get("idle", 0.0))
    active = (
        float(V89_ACTIVE_STAR) * float(events.get("active_stars", 0.0))
        + float(V89_ACTIVE_HIT) * float(events.get("active_hits", 0.0))
        + float(V89_ACTIVE_KILL) * float(events.get("active_kills", 0.0))
    )
    shared = idle + active
    move = (
        shared
        + rank
        + wave
        + float(V89_MOVE_STAR) * float(events.get("stars", 0.0))
        + float(events.get("life", 0.0))
        + float(events.get("path", 0.0))
        + float(events.get("unseen", 0.0))
        + float(events.get("repair", 0.0))
    )
    shoot = (
        shared
        + float(V89_SHOOT_KILL) * float(events.get("kills", 0.0))
        + float(V89_SHOOT_HIT) * float(events.get("hits", 0.0))
        + float(V89_SHOOT_BREAK) * float(events.get("breaks", 0.0))
        + float(V89_RICOCHET) * float(events.get("ricochets", 0.0))
    )
    return {"move": move, "shoot": shoot, "ability": shared}


def v811_life_loss(lives_left: int) -> float:
    """Stepped life charge. ``lives_left`` is the count after the death.

    2 is the first life (−0.25), 1 the second (−0.75), 0 the third (−1).
    The three sum to −2. Any other count is 0.
    """
    return {
        2: float(V811_LIFE_1),
        1: float(V811_LIFE_2),
        0: float(V811_LIFE_3),
    }.get(int(lives_left), 0.0)


def grass_idle_pay(ticks: int) -> float:
    """+0.5 − 0.5·exp(t/50). ``ticks`` is the consecutive grass streak and starts at 1.

    For t > 0 the value is negative. The first tick is milder than the open-ground
    −0.05. The streak growing without a bound is the camp penalty.
    """
    if ticks <= 0:
        return 0.0
    coef = float(V811_GRASS_BASE)
    return coef - coef * math.exp(float(ticks) / float(V811_IDLE_TAU))


def v811_ability_idle(ticks: int) -> float:
    """−0.2 · exp(t/50). Ability trunk only. ``ticks`` starts at 1."""
    if ticks <= 0:
        return 0.0
    return float(V811_ABILITY_IDLE_COEF) * math.exp(float(ticks) / float(V811_ABILITY_IDLE_TAU))


def v811_path_shaping(
    dist_before: float,
    dist_after: float,
    closer: float | None = None,
    farther: float | None = None,
) -> float:
    """Δ-only path pay. +α closer, −β farther, else 0.

    No mid-zero scale and no wave cap. The cell is not an argument: β is the
    same on the map edge and in the middle. Unchanged distance pays 0.
    """
    alpha = float(V811_PATH_CLOSER if closer is None else closer)
    beta = float(V811_PATH_FARTHER if farther is None else farther)
    closed = float(dist_before) - float(dist_after)
    if closed > 0.0:
        return alpha * closed
    opened = float(dist_after) - float(dist_before)
    if opened > 0.0:
        return -beta * opened
    return 0.0


def repair_force_ready(skill: str, hp: float, skill_cd: int) -> bool:
    """True only for a repair seat below full hull with the skill off cooldown.

    Shield, boost, pierce, and cloak never take this path. hp >= 3 does not.
    A cooldown does not. The caller forces the cast and does not sample it.
    """
    return str(skill) == "repair" and float(hp) < float(MAX_HP) and int(skill_cd) <= 0


def v811_active(effect: bool, cast: bool, stars: float, kills: float) -> tuple[float, float]:
    """Ability active pay and the move half-share.

    ``−2`` is booked once, on the cast tick, and only when the effect is up
    (repair is instant and does not pay it). ``+2`` per star and ``+3`` per
    kill are booked on the tick they happen while the effect is up. Move
    receives half of those additives (+1 / +1.5) and not half of the −2.
    Returns ``(ability, move_share)``.
    """
    if not effect:
        return 0.0, 0.0
    ability = (float(V811_ACTIVE_BASE) if cast else 0.0) + float(V811_ACTIVE_STAR) * float(stars) + float(
        V811_ACTIVE_KILL
    ) * float(kills)
    share = float(V811_MOVE_STAR_SHARE) * float(stars) + float(V811_MOVE_KILL_SHARE) * float(kills)
    return ability, share


def v811_role_rewards(events: dict) -> dict[str, float]:
    """One seat-tick of v8.11 events, split by trunk.

    No dense rank and no triple copy. ``rank`` is ignored if a caller passes
    it. ``hits`` are ignored (the rival-hit chip is 0). ``ability_idle`` is
    added to the ability trunk only. ``effect`` gates the active formula.
    ``cast`` gates the one-time −2. Stars and kills still book their own
    move and shoot terms; the half share is extra and only while the effect
    is up.
    """
    stars = float(events.get("stars", 0.0))
    kills = float(events.get("kills", 0.0))
    effect = bool(events.get("effect", False))
    active_stars = float(events.get("active_stars", stars if effect else 0.0))
    active_kills = float(events.get("active_kills", kills if effect else 0.0))
    ability_active, move_share = v811_active(effect, bool(events.get("cast", False)), active_stars, active_kills)
    move = (
        move_share
        + float(V811_MOVE_STAR) * stars
        + float(events.get("life", 0.0))
        + float(events.get("invalid", 0.0))
        + float(events.get("repair", 0.0))
        + float(events.get("grass", 0.0))
        + float(events.get("idle", 0.0))
        + float(events.get("wave", 0.0))
        + float(events.get("path", 0.0))
    )
    shoot = (
        float(V811_SHOOT_KILL) * kills
        + float(V811_SHOOT_HIT) * float(events.get("hits", 0.0))
        + float(V811_SHOOT_BREAK) * float(events.get("breaks", 0.0))
        + float(V811_RICOCHET) * float(events.get("ricochets", 0.0))
    )
    ability = float(events.get("ability_idle", 0.0)) + ability_active
    return {"move": move, "shoot": shoot, "ability": ability}


def axis_los_clear(tiles, a: tuple[int, int], b: tuple[int, int]) -> bool:
    """Same row or same column, and no solid or breakable wall strictly between.

    Steel, brick, and mound block (``SOLID``). Water, grass, and open ground
    do not. The end cells are not tested. A diagonal is not an axis line.
    This is the axis case of ``Match.los``: that helper also accepts a clear
    diagonal, which this dial does not.
    """
    ax, ay = int(a[0]), int(a[1])
    bx, by = int(b[0]), int(b[1])
    if ax != bx and ay != by:
        return False
    if ax == bx and ay == by:
        return True
    sx = 0 if bx == ax else (1 if bx > ax else -1)
    sy = 0 if by == ay else (1 if by > ay else -1)
    n = max(abs(bx - ax), abs(by - ay))
    size = len(tiles)
    for i in range(1, n):
        x = ax + sx * i
        y = ay + sy * i
        if not (0 <= y < size and 0 <= x < len(tiles[y])):
            return False
        if tiles[y][x] in SOLID:
            return False
    return True


def v812_enemy_in_sight(origin, enemies, tiles, cheb: int | None = None) -> bool:
    """True when any living rival is Chebyshev ≤ 3 or on a clear axis line.

    ``enemies`` is already the living rivals. A dead seat and the shooter
    are the caller's job to leave out. Cloak and grass do not hide a seat
    from this dial: it is geometry, not the platform vision check.
    """
    limit = int(V812_SIGHT_CHEB if cheb is None else cheb)
    ox, oy = int(origin[0]), int(origin[1])
    for cell in enemies:
        ex, ey = int(cell[0]), int(cell[1])
        if max(abs(ox - ex), abs(oy - ey)) <= limit:
            return True
        if axis_los_clear(tiles, (ox, oy), (ex, ey)):
            return True
    return False


def v812_break_pay(breaks: float, in_sight: float) -> tuple[float, float]:
    """``(+0.01 per break, additional −0.02 per break with an enemy in sight)``.

    ``in_sight`` cannot exceed ``breaks``. No break pays (0, 0). A break
    with nobody in sight is (+0.01, 0). A break with someone in sight is
    (+0.01, −0.02), net −0.01.
    """
    n = max(0.0, float(breaks))
    seen = min(n, max(0.0, float(in_sight)))
    return float(V812_SHOOT_BREAK) * n, float(V812_BREAK_SIGHT) * seen


def v812_path_u(d: float, d_max: float | None = None) -> float:
    """``clip(d / d_max, 0, 1)``. ``d`` is the path length after the step."""
    bound = float(V812_PATH_D_MAX if d_max is None else d_max)
    if bound <= 0.0:
        return 0.0
    return min(1.0, max(0.0, float(d) / bound))


def v812_path_alpha_beta(
    d: float,
    alpha0: float | None = None,
    beta0: float | None = None,
    gamma: float | None = None,
    d_max: float | None = None,
) -> tuple[float, float]:
    """Locked α(d), β(d). α rises and β falls as ``d`` goes to 0."""
    u = v812_path_u(d, d_max)
    a0 = float(V812_PATH_ALPHA0 if alpha0 is None else alpha0)
    b0 = float(V812_PATH_BETA0 if beta0 is None else beta0)
    g = float(V812_PATH_GAMMA if gamma is None else gamma)
    return a0 * math.exp(g * (1.0 - u)), b0 * math.exp(g * u)


def v812_path_shaping(
    dist_before: float,
    dist_after: float,
    alpha0: float | None = None,
    beta0: float | None = None,
    gamma: float | None = None,
    d_max: float | None = None,
) -> float:
    """Δ-only path pay. α and β are the exp formula of the length AFTER the step.

    Closer is ``+α(d)`` per cell closed. Farther is ``−β(d)`` per cell opened.
    An unchanged length pays 0. There is no mid-zero scale and no wave cap.
    The cell is not an argument.
    """
    alpha, beta = v812_path_alpha_beta(dist_after, alpha0, beta0, gamma, d_max)
    closed = float(dist_before) - float(dist_after)
    if closed > 0.0:
        return alpha * closed
    opened = float(dist_after) - float(dist_before)
    if opened > 0.0:
        return -beta * opened
    return 0.0


def v812a_grass_idle_pay(ticks: int) -> float:
    """``max(0.5 − 0.5·exp(t/50), −0.5)``. Equal to ``grass_idle_pay`` for t ≤ 34.

    From t = 35 the floor is returned without evaluating exp.
    """
    if ticks <= 0:
        return 0.0
    if int(ticks) >= int(V812A_GRASS_BIND):
        return float(V812A_GRASS_FLOOR)
    return max(grass_idle_pay(ticks), float(V812A_GRASS_FLOOR))


def v812a_ability_idle(ticks: int) -> float:
    """``max(−0.2·exp(t/50), −0.5)``. Equal to ``v811_ability_idle`` for t ≤ 45.

    From t = 46 the floor is returned without evaluating exp.
    """
    if ticks <= 0:
        return 0.0
    if int(ticks) >= int(V812A_ABILITY_IDLE_BIND):
        return float(V812A_ABILITY_IDLE_FLOOR)
    return max(v811_ability_idle(ticks), float(V812A_ABILITY_IDLE_FLOOR))


def v812a_path_phi(
    d: float,
    alpha0: float | None = None,
    gamma: float | None = None,
    d_max: float | None = None,
) -> float:
    """Φ(d) = −∫0^d α(x) dx with the locked α(x) = α0·exp(γ(1 − x/d_max)).

    Past ``d_max`` the slope stays α0, so the unreachable sentinel (42) is
    finite. Φ(0) = 0 and Φ falls as ``d`` grows, so closing a cell pays
    α at that distance and opening it costs the same.
    """
    a0 = float(V812_PATH_ALPHA0 if alpha0 is None else alpha0)
    g = float(V812_PATH_GAMMA if gamma is None else gamma)
    bound = float(V812_PATH_D_MAX if d_max is None else d_max)
    x = max(0.0, float(d))
    k = a0 * math.exp(g) * bound / g
    if x <= bound:
        return -k * (1.0 - math.exp(-g * x / bound))
    return -k * (1.0 - math.exp(-g)) - a0 * (x - bound)


def v812a_path_shaping(
    dist_before: float,
    dist_after: float,
    alpha0: float | None = None,
    gamma: float | None = None,
    d_max: float | None = None,
) -> float:
    """``Φ(d′) − Φ(d)``. A step and its reverse sum to exactly 0; a longer loop sums to 0 up to rounding."""
    return v812a_path_phi(dist_after, alpha0, gamma, d_max) - v812a_path_phi(dist_before, alpha0, gamma, d_max)


def v812_active(effect: bool, cast: bool, stars: float, kills: float) -> tuple[float, float]:
    """Ability active pay and the move half-share, with the v8.12 star scale.

    ``−2`` once on the cast tick, ``+6`` per star, ``+3`` per kill. Move's
    share is ``+3`` per star and ``+1.5`` per kill. The kill additives match
    v8.11. Returns ``(ability, move_share)``.
    """
    if not effect:
        return 0.0, 0.0
    ability = (float(V812_ACTIVE_BASE) if cast else 0.0) + float(V812_ACTIVE_STAR) * float(stars) + float(
        V812_ACTIVE_KILL
    ) * float(kills)
    share = float(V812_MOVE_STAR_SHARE) * float(stars) + float(V812_MOVE_KILL_SHARE) * float(kills)
    return ability, share


def v812_role_rewards(events: dict) -> dict[str, float]:
    """One seat-tick of v8.12 events. Same trunks as v8.11, new dials.

    ``break_sight`` is how many of ``breaks`` had a living enemy in sight.
    The +0.01 and the −0.02 are separate parts so a test can see each sign.
    """
    stars = float(events.get("stars", 0.0))
    kills = float(events.get("kills", 0.0))
    effect = bool(events.get("effect", False))
    active_stars = float(events.get("active_stars", stars if effect else 0.0))
    active_kills = float(events.get("active_kills", kills if effect else 0.0))
    ability_active, move_share = v812_active(effect, bool(events.get("cast", False)), active_stars, active_kills)
    break_base, break_sight = v812_break_pay(events.get("breaks", 0.0), events.get("break_sight", 0.0))
    move = (
        move_share
        + float(V812_MOVE_STAR) * stars
        + float(events.get("life", 0.0))
        + float(events.get("invalid", 0.0))
        + float(events.get("repair", 0.0))
        + float(events.get("grass", 0.0))
        + float(events.get("idle", 0.0))
        + float(events.get("wave", 0.0))
        + float(events.get("path", 0.0))
    )
    shoot = (
        float(V812_SHOOT_KILL) * kills
        + float(V811_SHOOT_HIT) * float(events.get("hits", 0.0))
        + break_base
        + break_sight
        + float(V811_RICOCHET) * float(events.get("ricochets", 0.0))
    )
    ability = float(events.get("ability_idle", 0.0)) + ability_active
    return {"move": move, "shoot": shoot, "ability": ability}


def official_rules(mode: str) -> bool:
    """One live star, no spawn on an occupied site, stationary pickup, official standings.

    Rank mode and the v8.9 split reward play the platform rules. The v8.2
    modes keep the v8.2 simulator so their runs reproduce.
    """
    return mode in ("rank", "v89", "v811", "v812")


def stops_clock(mode: str) -> bool:
    """An eliminated seat's last transition stops discounting.

    It makes no more decisions, so the place it is paid at match end is
    not shrunk by γ^(ticks it spent out). Under v8.2 a seat taken out at
    t = 300 felt its place at 0.999^900 ≈ 0.41. v8.9 has no end place, and
    the same stop keeps a flat life penalty from being discounted across the
    ticks the seat can no longer act. v8.11 uses the same stop.
    """
    return mode in ("rank", "v89", "v811", "v812")
