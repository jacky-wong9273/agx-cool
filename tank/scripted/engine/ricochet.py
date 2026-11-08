"""rsi-tank-3.1 shell flight on static terrain, one cell per tick.

The simulator's platform shell rules, the fire guard, and ``js_policy.js``
(``shellStep`` / ``fireHazard``) all use this step. The rules page says
straight shots are stopped by steel, diagonal shots bounce off steel at most
twice, and brick and mounds absorb a shell and lose 1 durability. The
platform traces fix the diagonal geometry. A is the diagonal cell ahead,
X = (x + dx, y) and Y = (x, y + dy) the two side cells:

  A open and not both sides solid   fly to A (a single solid side deflects nothing)
  A steel, X solid, Y open          mirror x, move to Y
  A steel, Y solid, X open          mirror y, move to X
  A steel, both sides open          reverse, stay in this cell (convex corner)
  both sides solid, steel among A/X/Y  reverse, stay in this cell
  A brick or mound                  stop on A
  both sides brick/mound, A open    stop, each side loses 1 (``squeeze_sides``)

A pierce shell breaks through the first brick or mound it would stop on,
destroying it, and flies on from that cell. In a squeeze it breaks through
both sides and flies on to A (replay cf343b16 tick 39). ``tank.scripted.engine.replay_check``
replays every shell of a platform replay through this step.
docs/tank/v8/TRAINING.md has the sources and counts.
"""

from __future__ import annotations

from tank.scripted.engine.constants import HEAD8, MAP_SIZE, MAX_BOUNCES, SOLID

FLY = "fly"
BOUNCE = "bounce"
STOP = "stop"
BREAKABLE = ("b", "m")

DIR8 = {v: i for i, v in enumerate(HEAD8)}
# Platform shells have no range. A shell ends by its third steel contact at
# the latest, so three crossings of the map bound every trace.
GUARD_STEPS = 3 * MAP_SIZE


def tile_of(rows, x: int, y: int) -> str:
    """Map character, steel off the map or past a short row."""
    if rows is None or y < 0 or x < 0 or y >= len(rows):
        return "s"
    row = rows[y]
    if x >= len(row):
        return "s"
    return row[x]


def step(rows, x: int, y: int, direc: int, bounces: int, cap: int = MAX_BOUNCES):
    """One cell of flight from cell (x, y).

    Returns ``(x, y, direc, bounces, outcome, struck)``. ``outcome`` is
    FLY, BOUNCE, or STOP. On STOP the shell is gone and ``struck`` is the
    tile it hit (None for a squeeze between two side tiles). Otherwise
    ``struck`` is None and (x, y) is where the shell is at the end of the tick.
    """
    dx, dy = HEAD8[direc]
    ax, ay = x + dx, y + dy
    a = tile_of(rows, ax, ay)
    a_solid = a in SOLID
    if not (dx and dy):
        if a_solid:
            return x, y, direc, bounces, STOP, (ax, ay)
        return ax, ay, direc, bounces, FLY, None
    xt = tile_of(rows, x + dx, y)
    yt = tile_of(rows, x, y + dy)
    x_solid = xt in SOLID
    y_solid = yt in SOLID
    if not a_solid and not (x_solid and y_solid):
        return ax, ay, direc, bounces, FLY, None
    steel = a == "s" if a_solid else "s" in (xt, yt)
    if not steel or bounces >= cap:
        return x, y, direc, bounces, STOP, ((ax, ay) if a_solid else None)
    if a_solid and x_solid and not y_solid:
        return x, y + dy, DIR8[(-dx, dy)], bounces + 1, BOUNCE, None
    if a_solid and y_solid and not x_solid:
        return x + dx, y, DIR8[(dx, -dy)], bounces + 1, BOUNCE, None
    return x, y, DIR8[(-dx, -dy)], bounces + 1, BOUNCE, None


def squeeze_sides(rows, x: int, y: int, direc: int) -> list[tuple[int, int]]:
    """X and Y when a diagonal from (x, y) stops between two breakable sides, else [].

    The replays damage both sides then. With steel among A, X, Y no
    breakable side is damaged, at the bounce cap too.
    """
    dx, dy = HEAD8[direc]
    if not (dx and dy) or tile_of(rows, x + dx, y + dy) in SOLID:
        return []
    sides = [(x + dx, y), (x, y + dy)]
    return sides if all(tile_of(rows, sx, sy) in BREAKABLE for sx, sy in sides) else []


def opened(rows, x: int, y: int) -> list[str]:
    """``rows`` with the tile at (x, y) broken open."""
    out = ["".join(r) if not isinstance(r, str) else r for r in rows]
    out[y] = out[y][:x] + "." + out[y][x + 1 :]
    return out


def trace(rows, x: int, y: int, direc: int, steps: int = GUARD_STEPS, cap: int = MAX_BOUNCES, pierce: bool = False) -> list:
    """Cells a shell fired from (x, y) ends each tick in, as ``(x, y, bounces)``.

    The first entry is the fire tick. The list ends when the shell stops or
    after ``steps`` ticks. A ``pierce`` shell breaks through the first brick
    or mound it would stop on, or both sides of a squeeze. Tanks, shells,
    and other tile damage are not modelled.
    """
    out = []
    b = 0
    for _ in range(steps):
        sx, sy, sd = x, y, direc
        x, y, direc, b, outcome, struck = step(rows, x, y, direc, b, cap)
        if outcome == STOP:
            if not pierce:
                break
            if struck is not None and tile_of(rows, *struck) in BREAKABLE:
                rows = opened(rows, *struck)
                x, y = struck
            else:
                sides = [] if struck is not None else squeeze_sides(rows, sx, sy, sd)
                if not sides:
                    break
                for side in sides:
                    rows = opened(rows, *side)
                dx, dy = HEAD8[sd]
                x, y = sx + dx, sy + dy
            pierce = False
        out.append((x, y, b))
    return out


def fire_hazard(rows, cell: tuple[int, int], direc: int, footprint, steps: int = GUARD_STEPS, pierce: bool = False) -> bool:
    """True when a shot from ``cell`` along ``direc`` is a dud or can come back.

    A dud is stopped by steel on its first cell. It comes back when, after
    at least one bounce, its path enters any cell of ``footprint`` (the
    shooter's cell and the cell its move heads to).
    """
    x, y = int(cell[0]), int(cell[1])
    first = step(rows, x, y, direc, 0)
    if first[4] == STOP and first[5] is not None and tile_of(rows, first[5][0], first[5][1]) == "s":
        return True
    cells = {(int(cx), int(cy)) for cx, cy in footprint}
    for cx, cy, b in trace(rows, x, y, direc, steps, pierce=pierce):
        if b > 0 and (cx, cy) in cells:
            return True
    return False
