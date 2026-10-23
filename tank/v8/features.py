"""Egocentric feature vector. Training and export both call ``encode_obs``.

The JS bot reimplements this layout in ``js_policy.js``. The exporter inlines it.
``feature_names()`` is the schema: same order, same scales.
"""

from __future__ import annotations

import math

from tank.v8.constants import (
    EVENT_KINDS,
    FEAT_KILLS,
    FEAT_SCORE,
    FEAT_STARS,
    FIRE_CD_MAX,
    HEAD8,
    LOADOUTS,
    MAP_SIZE,
    MAX_AMMO,
    MAX_HP,
    MAX_TICKS,
    RELOAD_TICKS,
    SHIELD_HP,
    SHIELD_TIME,
    SKILL_CD_MAX,
    SPAWN_GUARD_TIME,
    TILES,
    BOMB_CD,
    BOMB_FUSE,
    BOOST_TIME,
    BOOST_TIME_V82,
    CLOAK_TIME,
    CLOAK_TIME_V82,
    LIVES,
    PIERCE_TIME,
    PIERCE_TIME_V82,
)

RIVAL_SLOTS = 3
PICKUP_SLOTS = 8
SHELL_SLOTS = 6
BOMB_SLOTS = 4
MAP_RADIUS = 2  # 5×5
_TILE_INDEX = {ch: i for i, ch in enumerate(TILES)}


def _effect(effects, key: str) -> float:
    if not effects:
        return 0.0
    try:
        return float(effects.get(key, 0) or 0)
    except AttributeError:
        return 0.0


def _xy_of_pickup(p):
    if isinstance(p, dict):
        return float(p["x"]), float(p["y"]), p.get("kind")
    return float(p[1]), float(p[2]), p[0]


def _xy_of_shell(s):
    if isinstance(s, dict):
        return float(s["x"]), float(s["y"]), int(s["dir"]), int(s["owner"])
    return float(s[0]), float(s[1]), int(s[2]), int(s[3])


def _xy_of_bomb(b):
    if isinstance(b, dict):
        return float(b["x"]), float(b["y"]), float(b.get("fuse", 0)), int(b.get("owner", -1))
    return float(b[0]), float(b[1]), float(b[2]), int(b[3])


def _board_rows(board):
    rows = []
    for b in board or []:
        if isinstance(b, dict):
            rows.append((int(b["seat"]), float(b["score"]), float(b["lives"]), 1.0 if b["alive"] else 0.0))
        else:
            rows.append((int(b[0]), float(b[1]), float(b[2]), 1.0 if b[3] else 0.0))
    return rows


def _cheb(ax, ay, bx, by) -> float:
    return max(abs(ax - bx), abs(ay - by))


def effect_times(obs: dict) -> tuple[int, int, int]:
    """Cloak, boost, and pierce scales: the platform's, or 30 each on the v8.2 engine (v8.3's encoding)."""
    if obs.get("_engine") == "v8.2":
        return CLOAK_TIME_V82, BOOST_TIME_V82, PIERCE_TIME_V82
    return CLOAK_TIME, BOOST_TIME, PIERCE_TIME


def encode_obs(obs: dict, map_rows: list[str] | None = None) -> list[float]:
    """Flat float vector. ``obs`` is a platform observation (or the same shape)."""
    size = float(obs.get("size") or MAP_SIZE)
    cloak_time, boost_time, pierce_time = effect_times(obs)
    me = obs["me"]
    mx = float(me["x"])
    my = float(me["y"])
    cell = me.get("cell") or [math.floor(mx), math.floor(my)]
    cx = float(cell[0])
    cy = float(cell[1])
    effects = me.get("effects") or {}
    skill = me.get("skill") or ""
    center = obs.get("center") or [size / 2.0, size / 2.0]
    rows = obs.get("map") or obs.get("_map") or map_rows

    v: list[float] = []
    v.append(float(obs.get("tick") or 0) / MAX_TICKS)
    for name in LOADOUTS:
        v.append(1.0 if skill == name else 0.0)
    v.extend(
        [
            mx / size,
            my / size,
            float(me.get("hull") or 0) / 3.0,
            float(me.get("turret") or 0) / 7.0,
            float(me.get("hp") or 0) / MAX_HP,
            float(me.get("ammo") or 0) / MAX_AMMO,
            float(me.get("fireCd") or 0) / FIRE_CD_MAX,
            float(me.get("skillCd") or 0) / SKILL_CD_MAX,
            float(me.get("reload") or 0) / RELOAD_TICKS,
            float(me.get("lives") or 0) / LIVES,
            1.0 if me.get("moving") else 0.0,
            float(me.get("bombCd") or 0) / BOMB_CD,
            1.0 if me.get("bombActive") else 0.0,
            _effect(effects, "shield") / SHIELD_TIME,
            float(me.get("shieldHp") or 0) / SHIELD_HP,
            _effect(effects, "cloak") / cloak_time,
            _effect(effects, "boost") / boost_time,
            _effect(effects, "spawn_guard") / SPAWN_GUARD_TIME,
            max(_effect(effects, "pierce") / pierce_time, 1.0 if me.get("pierce") else 0.0),
            float(me.get("kills") or 0) / FEAT_KILLS,
            float(me.get("stars") or 0) / FEAT_STARS,
            float(me.get("deaths") or 0) / LIVES,
            float(me.get("score") or 0) / FEAT_SCORE,
            (float(center[0]) - mx) / size,
            (float(center[1]) - my) / size,
        ]
    )

    rivals = []
    for r in obs.get("rivals") or []:
        rx = float(r["x"])
        ry = float(r["y"])
        rivals.append(( _cheb(mx, my, rx, ry), int(r.get("seat", 0)), r, rx, ry))
    rivals.sort(key=lambda t: (t[0], t[1]))
    for i in range(RIVAL_SLOTS):
        if i >= len(rivals):
            v.extend([0.0] * 13)
            continue
        _d, _s, r, rx, ry = rivals[i]
        ef = r.get("effects") or {}
        rc = r.get("cell") or [math.floor(rx), math.floor(ry)]
        v.extend(
            [
                1.0,
                (rx - mx) / size,
                (ry - my) / size,
                float(r.get("hull") or 0) / 3.0,
                float(r.get("turret") or 0) / 7.0,
                float(r.get("hp") or 0) / MAX_HP,
                1.0 if r.get("moving") else 0.0,
                _effect(ef, "shield") / SHIELD_TIME,
                _effect(ef, "cloak") / cloak_time,
                _effect(ef, "boost") / boost_time,
                _effect(ef, "spawn_guard") / SPAWN_GUARD_TIME,
                _effect(ef, "pierce") / pierce_time,
                _cheb(float(rc[0]), float(rc[1]), cx, cy) / size,
            ]
        )

    picks = []
    for p in obs.get("pickups") or []:
        px, py, kind = _xy_of_pickup(p)
        picks.append((_cheb(mx, my, px, py), kind, px, py))
    picks.sort(key=lambda t: t[0])
    for i in range(PICKUP_SLOTS):
        if i >= len(picks):
            v.extend([0.0] * 6)
            continue
        _d, kind, px, py = picks[i]
        v.extend(
            [
                1.0,
                1.0 if kind == "star" else 0.0,
                1.0 if kind == "repair" else 0.0,
                1.0 if kind == "ammo" else 0.0,
                (px - mx) / size,
                (py - my) / size,
            ]
        )

    shells = []
    my_seat = int(me.get("seat") or 0)
    for s in obs.get("shells") or []:
        sx, sy, direc, owner = _xy_of_shell(s)
        shells.append((_cheb(mx, my, sx, sy), sx, sy, direc, owner))
    shells.sort(key=lambda t: t[0])
    for i in range(SHELL_SLOTS):
        if i >= len(shells):
            v.extend([0.0] * 7)
            continue
        _d, sx, sy, direc, owner = shells[i]
        dx, dy = HEAD8[direc] if 0 <= direc <= 7 else (0, 0)
        toward_x = mx - sx
        toward_y = my - sy
        closing = (dx * toward_x + dy * toward_y) / max(size, 1.0)
        v.extend(
            [
                1.0,
                (sx - mx) / size,
                (sy - my) / size,
                float(dx),
                float(dy),
                0.0 if owner == my_seat else 1.0,
                closing,
            ]
        )

    bombs = []
    for b in obs.get("bombs") or []:
        bx, by, fuse, _owner = _xy_of_bomb(b)
        bombs.append((_cheb(mx, my, bx, by), bx, by, fuse))
    bombs.sort(key=lambda t: t[0])
    for i in range(BOMB_SLOTS):
        if i >= len(bombs):
            v.extend([0.0] * 4)
            continue
        _d, bx, by, fuse = bombs[i]
        v.extend([1.0, (bx - mx) / size, (by - my) / size, fuse / BOMB_FUSE])

    rad = MAP_RADIUS
    side = rad * 2 + 1
    if not rows:
        for _ in range(side * side * len(TILES)):
            v.append(0.0)
    else:
        for dy in range(-rad, rad + 1):
            for dx in range(-rad, rad + 1):
                x = int(cx) + dx
                y = int(cy) + dy
                ch = "s"
                if 0 <= y < len(rows) and 0 <= x < len(rows[y]):
                    ch = rows[y][x]
                idx = _TILE_INDEX.get(ch, _TILE_INDEX["s"])
                for t_i in range(len(TILES)):
                    v.append(1.0 if t_i == idx else 0.0)

    board = {seat: (score, lives, alive) for seat, score, lives, alive in _board_rows(obs.get("board"))}
    for seat in range(4):
        score, lives, alive = board.get(seat, (0.0, 0.0, 0.0))
        v.extend(
            [
                score / FEAT_SCORE,
                lives / LIVES,
                alive,
                1.0 if seat == my_seat else 0.0,
            ]
        )

    happened = {k: 0.0 for k in EVENT_KINDS}
    for e in obs.get("events") or []:
        kind = e[0] if not isinstance(e, dict) else e.get("type")
        if kind in happened:
            happened[kind] = 1.0
    for k in EVENT_KINDS:
        v.append(happened[k])
    return v


def feature_dim() -> int:
    return len(feature_names())


# Purpose of each contiguous span of ``feature_names()``. ``end`` is exclusive.
# The widths are the slot sizes in ``encode_obs``: 1 clock, 4 loadout,
# 25 self, 3×13 rivals, 8×6 pickups, 6×7 shells, 4×4 bombs, 5×5×6 tiles,
# 4×4 board, 7 events. That is the 348-input trunk.
FEATURE_RANGES = (
    ("tick", 0, 1, "match clock, tick / 1200"),
    ("loadout", 1, 5, "shield, boost, pierce, cloak one-hot"),
    ("self", 5, 30, "position, facing, hp, ammo, cooldowns, effects, score, center offset"),
    ("rivals", 30, 69, "three nearest rivals, 13 values each"),
    ("pickups", 69, 117, "eight nearest pickups, star / repair / ammo"),
    ("shells", 117, 159, "six nearest shells, including whether the shell is closing"),
    ("bombs", 159, 175, "four nearest bombs and their fuses"),
    ("tiles", 175, 325, "5×5 terrain around the seat, six tile types"),
    ("board", 325, 341, "four seats: score, lives, alive, and whether it is me"),
    ("events", 341, 348, "hit taken, hit dealt, pickup, died, respawn, kill, rejected"),
)


# v8.9 move and shoot trunks read the 348-vector, then these two numbers.
# They are not part of encode_obs. Index 348 is the gate, 349 the raw logit.
SPLIT_EXTRA = (
    ("ability_gate", 348, 349, "1 when skillCd is 0 and cast p>0.5, else 0"),
    ("ability_logit", 349, 350, "raw cast logit, cast minus none, detached"),
)


def split_input_ranges() -> tuple[tuple[str, int, int, str], ...]:
    """348 feature spans plus the two ability-ahead inputs on move and shoot."""
    return feature_ranges() + SPLIT_EXTRA


# v8.11 move and shoot trunks read the shared encoder of the 348-vector, then
# this one number. It is not part of encode_obs and it is not a cast logit.
# Index 348 is ability-on. The ability trunk does not receive it.
ABILITY_ON_INDEX = 348
V811_EXTRA = (
    (
        "ability_on",
        348,
        349,
        "1 while shield, cloak, boost, or pierce is up, else 0; move and shoot only",
    ),
)


def v811_input_ranges() -> tuple[tuple[str, int, int, str], ...]:
    """348 feature spans plus ability-on at index 348 on move and shoot."""
    return feature_ranges() + V811_EXTRA


def ability_on_from_obs(obs: dict) -> float:
    """Binary ability-on. 1 while any timed effect is up, else 0.

    Repair is instant and does not count. Spawn guard does not count.
    """
    me = obs.get("me") or {}
    effects = me.get("effects") or {}
    for key in ("shield", "cloak", "boost", "pierce"):
        try:
            if float(effects.get(key) or 0) > 0:
                return 1.0
        except (TypeError, ValueError):
            continue
    if me.get("pierce"):
        return 1.0
    return 0.0


def feature_ranges() -> tuple[tuple[str, int, int, str], ...]:
    """Index spans of the 348-vector, one row per purpose.

    ``start`` is inclusive and ``end`` is exclusive. The spans tile
    ``feature_names()`` with no gap, so a change to the encoder moves a
    test instead of a silent shift in the doc.
    """
    names = feature_names()
    cursor = 0
    for purpose, start, end, _what in FEATURE_RANGES:
        if start != cursor or end > len(names):
            raise RuntimeError(f"feature range {purpose} {start}:{end} left the names at {cursor}")
        cursor = end
    if cursor != len(names):
        raise RuntimeError(f"feature ranges cover {cursor} of {len(names)} inputs")
    return FEATURE_RANGES


def feature_names() -> list[str]:
    names = ["tick"]
    names += [f"loadout_{n}" for n in LOADOUTS]
    names += [
        "me_x",
        "me_y",
        "me_hull",
        "me_turret",
        "me_hp",
        "me_ammo",
        "me_fire_cd",
        "me_skill_cd",
        "me_reload",
        "me_lives",
        "me_moving",
        "me_bomb_cd",
        "me_bomb_active",
        "me_shield",
        "me_shield_hp",
        "me_cloak",
        "me_boost",
        "me_spawn_guard",
        "me_pierce",
        "me_kills",
        "me_stars",
        "me_deaths",
        "me_score",
        "center_dx",
        "center_dy",
    ]
    for i in range(RIVAL_SLOTS):
        p = f"rival{i}_"
        names += [
            p + "present",
            p + "dx",
            p + "dy",
            p + "hull",
            p + "turret",
            p + "hp",
            p + "moving",
            p + "shield",
            p + "cloak",
            p + "boost",
            p + "spawn_guard",
            p + "pierce",
            p + "cheb",
        ]
    for i in range(PICKUP_SLOTS):
        p = f"pick{i}_"
        names += [p + "present", p + "star", p + "repair", p + "ammo", p + "dx", p + "dy"]
    for i in range(SHELL_SLOTS):
        p = f"shell{i}_"
        names += [p + "present", p + "dx", p + "dy", p + "dirx", p + "diry", p + "enemy", p + "closing"]
    for i in range(BOMB_SLOTS):
        p = f"bomb{i}_"
        names += [p + "present", p + "dx", p + "dy", p + "fuse"]
    for dy in range(-MAP_RADIUS, MAP_RADIUS + 1):
        for dx in range(-MAP_RADIUS, MAP_RADIUS + 1):
            for ch in TILES:
                names.append(f"tile_{dx}_{dy}_{ch}")
    for seat in range(4):
        names += [f"board{seat}_score", f"board{seat}_lives", f"board{seat}_alive", f"board{seat}_me"]
    names += [f"ev_{k}" for k in EVENT_KINDS]
    return names
