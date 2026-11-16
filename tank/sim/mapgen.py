"""Seeded map generation (official text sections 5 and 13).

The stream string, thresholds, rotation, cleared cells and the connectivity rule
are the official text. The order in which orbits draw is NOT in the text. It was
recovered from data: one draw per orbit, visiting cells row by row and drawing
only at the orbit member that is the smallest ``(x, y)`` tuple. With that order
the generator reproduces the seed-17 map printed in the official text and every
official map whose seed is known (``tests/test_mapgen.py``, parity report).

A failed attempt (a spawn or star site not reachable) continues the same stream.
"""

from __future__ import annotations

import random
from collections import deque

from .rules import CONFIG_RANGES, PASSABLE, STAR_RING

MAX_ATTEMPTS = 64


def rot(p: tuple[int, int], n: int) -> tuple[int, int]:
    """Clockwise rotation ``(x, y) -> (n-1-y, x)``."""
    return (n - 1 - p[1], p[0])


def orbit(p: tuple[int, int], n: int) -> list[tuple[int, int]]:
    out = [p]
    for _ in range(3):
        out.append(rot(out[-1], n))
    return out


def spawn_cells(n: int) -> list[tuple[int, int]]:
    """Spawn 0 is (2, 2); spawn k is its k-th clockwise rotation."""
    return orbit((2, 2), n)


def star_sites(n: int) -> list[tuple[int, int]]:
    """Centre, then north, east, south, west at ``STAR_RING`` (order of the replay metadata)."""
    c = n // 2
    return [(c, c), (c, c - STAR_RING), (c + STAR_RING, c), (c, c + STAR_RING), (c - STAR_RING, c)]


def _tile(r: float) -> str:
    if r < 0.06:
        return "s"
    if r < 0.21:
        return "b"
    if r < 0.28:
        return "m"
    if r < 0.41:
        return "g"
    if r < 0.45:
        return "w"
    return "."


def reachable(grid: list[list[str]], start: tuple[int, int]) -> set[tuple[int, int]]:
    seen = {start}
    todo = deque([start])
    while todo:
        x, y = todo.popleft()
        for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            q = (x + dx, y + dy)
            if q not in seen and grid[q[1]][q[0]] in PASSABLE:
                seen.add(q)
                todo.append(q)
    return seen


def generate(seed: int, n: int = 21) -> tuple[list[str], int]:
    """Return ``(rows, attempt)``; ``rows[y][x]`` is the tile, ``attempt`` the 0-based try that passed."""
    lo, hi = CONFIG_RANGES["map_size"]
    if not (lo <= n <= hi and n % 2 == 1):
        raise ValueError(f"map_size {n} outside odd {lo}..{hi}")
    rng = random.Random(f"tank-v3-map:{seed}:{n}")
    c = n // 2
    spawns = spawn_cells(n)
    stars = star_sites(n)
    for attempt in range(MAX_ATTEMPTS):
        g = [["s"] * n for _ in range(n)]
        for y in range(1, n - 1):
            for x in range(1, n - 1):
                orb = orbit((x, y), n)
                if min(orb) != (x, y):
                    continue
                t = _tile(rng.random())
                for px, py in orb:
                    g[py][px] = t
        for sx, sy in spawns:
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    g[sy + dy][sx + dx] = "."
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                g[c + dy][c + dx] = "."
        for sx, sy in stars:
            g[sy][sx] = "."
        seen = reachable(g, spawns[0])
        if all(p in seen for p in spawns) and all(p in seen for p in stars):
            return ["".join(row) for row in g], attempt
    raise RuntimeError(f"no connected map for seed {seed} size {n} in {MAX_ATTEMPTS} attempts")
