"""Full simulator state as seen from one seat, for the training-only critic.

Nothing here is available to the deployed policy. The state is stored compactly (terrain
codes, a short list of plane entries, one vector) and expanded to planes on the learner's
device. Like the actor it uses the canonical frame: the board is rotated so that the seat's
spawn corner is corner 0, and other seats are indexed relative to it.
"""

from __future__ import annotations

import math

import numpy as np

from tank.sim import rules as R

TERRAIN = 7  # ., g, w, brick, damaged brick, mound, steel
PLANES = 15
ITEMS = 72
MAX_SHELLS = 16
TANK_V = 27
VEC = 4 * TANK_V + 4
SKILL_INDEX = {k: i for i, k in enumerate(("shield", "boost", "cloak", "repair", "pierce"))}
_CODE = {".": 0, "g": 1, "w": 2, "b": 3, "m": 5, "s": 6}

P_OWN, P_OWN_DEST, P_RIVAL, P_RIVAL_DEST, P_STAR, P_AMMO, P_REPAIR = 0, 1, 2, 5, 6, 7, 8
P_OWN_BOMB, P_BOMB, P_OWN_SHELL, P_SHELL, P_SHELL_DX, P_SHELL_DY = 9, 10, 11, 12, 13, 14


def potential(points: list[int], seat: int) -> float:
    """Phi of the design: mean of tanh((P_i - P_j) / 4) over the three rivals. Zero-sum across seats."""
    p = points[seat]
    return sum(math.tanh((p - q) / 4.0) for s, q in enumerate(points) if s != seat) / 3.0


def utility(placement: list[int], seat: int) -> float:
    """Pairwise place utility: +1 for each seat placed behind, -1 for each ahead, over 3. Ties count 0."""
    r = placement[seat]
    return sum((o > r) - (o < r) for s, o in enumerate(placement) if s != seat) / 3.0


class Encoder:
    """Encodes ``arena`` for a seat. Terrain is cached per map version and rotation."""

    def __init__(self, arena):
        self.a = arena
        self.n = arena.n
        self._version = -1
        self._grids: dict[int, np.ndarray] = {}

    def _grid(self, k: int) -> np.ndarray:
        a = self.a
        if a.map_version != self._version:
            self._version = a.map_version
            self._grids = {}
        g = self._grids.get(k)
        if g is None:
            w = self._grids.get(-1)
            if w is None:
                w = np.array([[_CODE[c] for c in row] for row in a.grid], dtype=np.uint8)
                for (x, y), hp in a.brick_hp.items():
                    if hp < R.BRICK_HP and w[y, x] == 3:
                        w[y, x] = 4
                self._grids[-1] = w
            g = np.ascontiguousarray(np.rot90(w, k)).reshape(-1)
            self._grids[k] = g
        return g

    def encode(self, seat: int):
        a, n = self.a, self.n
        me = a.tanks[seat]
        k = me.spawn_index

        def cell(x: int, y: int) -> int:
            if k == 0:
                return y * n + x
            if k == 1:
                return (n - 1 - x) * n + y
            if k == 2:
                return (n - 1 - y) * n + (n - 1 - x)
            return x * n + (n - 1 - y)

        cells = np.full(ITEMS, -1, dtype=np.int16)
        planes = np.zeros(ITEMS, dtype=np.uint8)
        vals = np.zeros(ITEMS, dtype=np.float32)
        i = 0

        def put(plane: int, c: int, v: float) -> None:
            nonlocal i
            if i < ITEMS:
                cells[i], planes[i], vals[i] = c, plane, v
                i += 1

        vec = np.zeros(VEC, dtype=np.float32)
        tick = a.tick
        for t in a.tanks:
            rel = (t.seat - seat) & 3
            o = rel * TANK_V
            if t.alive:
                c = t.near()
                put(P_OWN if rel == 0 else P_RIVAL + rel - 1, cell(c[0], c[1]), 1.0)
                if t.moving:
                    put(P_OWN_DEST if rel == 0 else P_RIVAL_DEST, cell(t.tx, t.ty), 1.0)
            e = t.effects
            vec[o : o + TANK_V] = (
                t.alive, t.hp / 3, t.lives / 3, t.ammo / 4, t.fire_cd / 5, t.reload / 12,
                t.skill == "shield", t.skill == "boost", t.skill == "cloak", t.skill == "repair", t.skill == "pierce",
                t.skill_cd / 150, t.bomb_cd / 40,
                e.get("shield", 0) / 30, e.get("boost", 0) / 40, e.get("cloak", 0) / 40, e.get("pierce", 0) / 60,
                e.get("spawn_guard", 0) / 20, t.shield_hp / 2, t.kills / 5, t.stars / 5, t.points() / 30, t.moving,
                0.0 if t.alive or t.respawn_at is None else max(0, t.respawn_at - tick) / 30,
                t.left, t.eliminated_tick is not None, t.damage / 10,
            )  # fmt: skip
        vec[4 * TANK_V :] = (tick / a.max_ticks, (a.max_ticks - tick) / a.max_ticks,
                             (tick % R.STAR_INTERVAL) / R.STAR_INTERVAL, (tick % R.CRATE_INTERVAL) / R.CRATE_INTERVAL)  # fmt: skip
        for p in a.pickups:
            put(P_STAR if p[1] == "star" else P_AMMO if p[1] == "ammo" else P_REPAIR, cell(p[2], p[3]), 1.0)
        for b in a.bombs:
            put(P_OWN_BOMB if b[1] == seat else P_BOMB, cell(b[2], b[3]), b[4] / R.BOMB_FUSE)
        for sh in a.shells[:MAX_SHELLS]:
            x, y = min(n - 1, sh.x // 2), min(n - 1, sh.y // 2)
            c = cell(x, y)
            dx, dy = R.TURRET[(sh.dir - 2 * k) & 7]
            put(P_OWN_SHELL if sh.owner == seat else P_SHELL, c, 1.0)
            put(P_SHELL_DX, c, dx)
            put(P_SHELL_DY, c, dy)
        own = me.near()
        return self._grid(k), cells, planes, vals, vec, cell(own[0], own[1])
