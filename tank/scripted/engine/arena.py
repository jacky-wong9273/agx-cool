"""4-fold arenas, the traced 21×21 iron-ring map, and the recorded platform maps.

The official Arena(seed) RNG is not in this repo. ``generate_arena`` is a
local generator with the same symmetry, spawns, and star sites, but it puts
no steel inside the border; the platform's maps average 4.4% interior steel
and 12.6% brick (32 replays). ``map_name="platform"`` draws one of the 32
recorded maps in ``platform_maps.json`` instead, transposed half the time
(a transposed 4-fold map is 4-fold with the same spawn and star cells).
``IRON_RING_21`` is the map from the v3 replay ``8f76e226`` (static name
铁环-21) for calibration.
"""

from __future__ import annotations

import json
import random
from functools import lru_cache
from pathlib import Path

from tank.scripted.engine.constants import MAP_SIZE, STAR_CELLS

PLATFORM_MAPS = Path(__file__).resolve().parent / "platform_maps.json"
MAP_NAMES = ("arena", "iron", "platform")

# y-major rows, x increases to the right. From the v3 public replay static map.
IRON_RING_21 = (
    "sssssssssssssssssssss",
    "s...b.g...s....bb...s",
    "s.....g.g..ggwgg....s",
    "s...sgw.bg..m..s....s",
    "sb.....s..b.b..b.s.bs",
    "sbgsb..g.sss.w...g..s",
    "s.g...m.g....bm..wggs",
    "s.w..wbgsg...g.gs...s",
    "s.gmb...g...gsg..bg.s",
    "s.g..s.......g.s.g..s",
    "ss..bs.........sb..ss",
    "s..g.s.g.......s..g.s",
    "s.gb..gsg...g...bmg.s",
    "s...sg.g...gsgbw..w.s",
    "sggw..mb....g.m...g.s",
    "s..g...w.sss.g..bsgbs",
    "sb.s.b..b.b..s.....bs",
    "s....s..m..gb.wgs...s",
    "s....ggwgg..g.g.....s",
    "s...bb....s...g.b...s",
    "sssssssssssssssssssss",
)

SPAWN_CELLS = ((2, 2), (18, 2), (18, 18), (2, 18))


def rotate90(x: int, y: int, size: int) -> tuple[int, int]:
    """Clockwise if +y is south: (x, y) → (size-1-y, x). Matches the ammo-crate orbit."""
    return (size - 1 - y, x)


def orbit(x: int, y: int, size: int) -> list[tuple[int, int]]:
    pts = []
    cx, cy = x, y
    for _ in range(4):
        if (cx, cy) not in pts:
            pts.append((cx, cy))
        cx, cy = rotate90(cx, cy, size)
    return pts


def _paint_open(tiles: list[list[str]], cells: list[tuple[int, int]]) -> None:
    size = len(tiles)
    for x, y in cells:
        if 0 <= x < size and 0 <= y < size:
            tiles[y][x] = "."


def generate_arena(seed: int, size: int = MAP_SIZE) -> list[str]:
    """Seeded 4-fold map. Border is steel. Spawns and star sites stay open."""
    rng = random.Random(seed)
    tiles = [["s" if x == 0 or y == 0 or x == size - 1 or y == size - 1 else "." for x in range(size)] for y in range(size)]
    seen: set[tuple[int, int]] = set()
    forced_open = set(SPAWN_CELLS) | set(STAR_CELLS)
    # A one-cell exit in front of each spawn, rotated with the map.
    for sx, sy in SPAWN_CELLS:
        forced_open.add((sx + 1, sy))
        forced_open.add((sx - 1, sy))
        forced_open.add((sx, sy + 1))
        forced_open.add((sx, sy - 1))
    for y in range(size):
        for x in range(size):
            if (x, y) in seen:
                continue
            cells = orbit(x, y, size)
            for c in cells:
                seen.add(c)
            if any(c[0] in (0, size - 1) or c[1] in (0, size - 1) for c in cells):
                for cx, cy in cells:
                    tiles[cy][cx] = "s"
                continue
            if any(c in forced_open for c in cells):
                _paint_open(tiles, cells)
                continue
            r = rng.random()
            if r < 0.07:
                kind = "w"
            elif r < 0.16:
                kind = "b"
            elif r < 0.23:
                kind = "m"
            elif r < 0.40:
                kind = "g"
            else:
                kind = "."
            for cx, cy in cells:
                tiles[cy][cx] = kind
    _paint_open(tiles, list(forced_open))
    return ["".join(row) for row in tiles]


@lru_cache(maxsize=1)
def platform_maps() -> tuple[tuple[str, ...], ...]:
    """The recorded platform maps, in job-id order."""
    doc = json.loads(PLATFORM_MAPS.read_text())
    return tuple(tuple(rows) for _job, rows in sorted(doc["maps"].items()))


def transpose(rows: list[str]) -> list[str]:
    return ["".join(row[x] for row in rows) for x in range(len(rows[0]))]


def load_map(name: str, seed: int, size: int = MAP_SIZE) -> list[str]:
    if name == "iron":
        if size != 21:
            raise ValueError("iron ring map is 21×21")
        return list(IRON_RING_21)
    if name == "arena":
        return generate_arena(seed, size)
    if name == "platform":
        if size != 21:
            raise ValueError("platform maps are 21×21")
        # Not Random(seed): Match draws its spawn rotation first from that stream.
        rng = random.Random(f"platform-map:{seed}")
        rows = list(rng.choice(platform_maps()))
        return transpose(rows) if rng.random() < 0.5 else rows
    raise ValueError(f"unknown map {name}")


def tile_hp_grid(rows: list[str]) -> list[list[int]]:
    from tank.scripted.engine.constants import BRICK_HP, MOUND_HP

    grid = []
    for row in rows:
        hp_row = []
        for ch in row:
            if ch == "b":
                hp_row.append(BRICK_HP)
            elif ch == "m":
                hp_row.append(MOUND_HP)
            else:
                hp_row.append(0)
        grid.append(hp_row)
    return grid


def symmetric(rows: list[str]) -> bool:
    size = len(rows)
    for y, row in enumerate(rows):
        if len(row) != size:
            return False
        for x, ch in enumerate(row):
            rx, ry = rotate90(x, y, size)
            if rows[ry][rx] != ch:
                return False
    return True
