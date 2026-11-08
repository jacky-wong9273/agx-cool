"""Discrete heads → a legal AGX command list.

Heads
  move  0 wait, 1..4 face N/E/S/W then one ``go`` if the cell is legal
  aim   0..7 turret direction (emitted only when it changes)
  fire  0 no, 1 fire (only if ammo and fireCd allow it)
  util  0 none, 1 skill, 2 bomb

Hard blocks: no go onto solid, water, or a cell a rival holds (both ends
of a rival's move in progress, as the platform rejects it); no aim outside
0..7; queue length ≤ 16; empty plans become a single wait. Bombs do not
block a go on the platform (TRACE), so they are not masked. The v8.2
engine (observations with ``_engine``) blocks a go onto a bomb or a rival's
destination only, so there the mask is the v8.3 one.

Fire guard (v8.4, ``guarded_fire``): fire is also illegal when the shot is
stopped by steel on its first cell, or when its path on the current map,
after at least one bounce, enters the cell the shell leaves from, the
tank's cell, or the cell the chosen move heads to. It depends on the move
and aim, so the trainer draws fire after them.
"""

from __future__ import annotations

import math

from tank.scripted.engine.constants import (
    CELL_UNITS,
    HEAD4,
    MAX_COMMANDS,
    N_AIM,
    N_BOMB,
    N_CAST,
    N_FIRE,
    N_MOVE,
    N_UTIL,
    PASSABLE,
    SPEED_BOOST,
    SPEED_NORMAL,
)
from tank.scripted.engine.ricochet import fire_hazard

WAIT = {"type": "wait"}


def fallback_act(first: bool = False, loadout: str | None = None) -> dict:
    """NaN / throw soft-fail. Never empty. No rule-policy fallback."""
    out = {"commands": [dict(WAIT)], "speech": []}
    if first and loadout:
        out["loadout"] = loadout[:16]
    return out


def _cell_of_me(obs: dict) -> tuple[int, int]:
    me = obs["me"]
    cell = me.get("cell")
    if cell is not None:
        return int(cell[0]), int(cell[1])
    return int(math.floor(float(me["x"]))), int(math.floor(float(me["y"])))


def _finite(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _shot_cells(obs: dict, aim: int | None = None) -> list[tuple[int, int]]:
    """Cells the shell can leave from when this plan's fire runs.

    The platform fires from the cell holding the hull's center at the start
    of the fire tick, the cell being entered on a boundary (TRACE: 4,742 of
    4,742 shots). Fire waits one tick behind an aim and one more behind a
    skill or bomb, and a move in progress keeps sliding meanwhile, so a
    moving tank's shot can leave from either side of the boundary. A
    stationary tank's is ``me.cell``: the plan's go comes after the fire.
    """
    me = obs["me"]
    dest = _cell_of_me(obs)
    x, y = me.get("x"), me.get("y")
    if not me.get("moving") or not (_finite(x) and _finite(y)):
        return [dest]
    dx, dy = HEAD4[int(me.get("hull") or 0) % 4]
    half = CELL_UNITS // 2
    left = round(CELL_UNITS * abs((dest[0] + 0.5 - x) if dx else (dest[1] + 0.5 - y)))
    effects = me.get("effects")
    boost = effects.get("boost", 0) if isinstance(effects, dict) else 0
    speed = SPEED_BOOST if _finite(boost) and boost > 0 else SPEED_NORMAL
    wait = 0 if aim is None or int(aim) % 8 == int(me.get("turret") or 0) % 8 else 1
    out = []
    for delay in (wait, wait + 1):
        r = max(0, left - delay * speed)
        if r == 0:
            cell = dest
        else:
            ux = dest[0] * CELL_UNITS + half - dx * r
            uy = dest[1] * CELL_UNITS + half - dy * r
            cell = ((2 * ux + dx) // (2 * CELL_UNITS), (2 * uy + dy) // (2 * CELL_UNITS))
        if cell not in out:
            out.append(cell)
    return out


def _shot_cell(obs: dict) -> tuple[int, int]:
    """The cell a fire issued with nothing ahead of it leaves from."""
    return _shot_cells(obs)[0]


def _rows(obs: dict):
    return obs.get("map") or obs.get("_map")


def _rival_cells(r: dict) -> list[tuple[int, int]]:
    """``r.cell`` (a move's destination) and, mid-move, the cell it left. TRACE: 143 of 143 blocked_tank."""
    rc = r.get("cell")
    if rc is None:
        rc = [int(math.floor(float(r["x"]))), int(math.floor(float(r["y"])))]
    cells = [(int(rc[0]), int(rc[1]))]
    if r.get("moving"):
        dx, dy = HEAD4[int(r.get("hull") or 0) % 4]
        cells.append((cells[0][0] - dx, cells[0][1] - dy))
    return cells


def blocked_cell(obs: dict, x: int, y: int) -> bool:
    rows = _rows(obs)
    size = int(obs.get("size") or (len(rows) if rows else 0))
    if x < 0 or y < 0 or x >= size or y >= size:
        return True
    if rows is None:
        return True
    ch = rows[y][x]
    if ch not in PASSABLE:
        return True
    v82 = obs.get("_engine") == "v8.2"
    for r in obs.get("rivals") or []:
        if (x, y) in (_rival_cells(r)[:1] if v82 else _rival_cells(r)):
            return True
    if v82:
        for b in obs.get("bombs") or []:
            bx, by = (float(b["x"]), float(b["y"])) if isinstance(b, dict) else (float(b[0]), float(b[1]))
            if int(math.floor(bx)) == x and int(math.floor(by)) == y:
                return True
    return False


def turn_commands(hull: int, face: int) -> list[dict]:
    cmds = []
    h = int(hull) % 4
    face = int(face) % 4
    for _ in range(4):
        if h == face:
            break
        if (face - h + 4) % 4 == 3:
            cmds.append({"type": "turn", "side": "left"})
            h = (h + 3) % 4
        else:
            cmds.append({"type": "turn", "side": "right"})
            h = (h + 1) % 4
    return cmds


def masks(obs: dict) -> dict[str, list[int]]:
    """1 = legal. Wait / no-fire / no-util / every aim are always legal."""
    me = obs["me"]
    cx, cy = _cell_of_me(obs)
    move = [1]
    for face in range(4):
        dx, dy = HEAD4[face]
        move.append(0 if blocked_cell(obs, cx + dx, cy + dy) else 1)
    fire = [1, 1 if int(me.get("ammo") or 0) >= 1 and int(me.get("fireCd") or 0) <= 0 else 0]
    util = [1, 1 if int(me.get("skillCd") or 0) <= 0 else 0]
    bomb_ok = int(me.get("bombCd") or 0) <= 0 and not me.get("bombActive")
    util.append(1 if bomb_ok else 0)
    aim = [1] * N_AIM
    # v8.9 heads. ``util`` stays for the single trunk. Bomb and cast are
    # independent of each other: a ready skill does not block a bomb.
    bomb = [1, 1 if bomb_ok else 0]
    cast = [1, 1 if int(me.get("skillCd") or 0) <= 0 else 0]
    return {"move": move, "aim": aim, "fire": fire, "util": util, "bomb": bomb, "cast": cast}


def guarded_fire(obs: dict, move: int, aim: int, fire: list[int] | None = None) -> list[int]:
    """The fire mask for this move and aim. ``fire`` is the ammo / cooldown mask."""
    out = list(fire if fire is not None else masks(obs)["fire"])
    rows = _rows(obs)
    if not out[1] or rows is None:
        return out
    origins = _shot_cells(obs, aim)
    cx, cy = _cell_of_me(obs)
    foot = origins + [(cx, cy)]
    if 1 <= int(move) <= 4:
        dx, dy = HEAD4[int(move) - 1]
        foot.append((cx + dx, cy + dy))
    pierce = obs["me"].get("pierce") is True
    if any(fire_hazard(rows, o, int(aim) % 8, foot, pierce=pierce) for o in origins):
        out[1] = 0
    return out


def commands_from_heads(
    obs: dict,
    move: int,
    aim: int,
    fire: int,
    util: int,
    legal: dict | None = None,
    fire_guard: bool = False,
) -> list[dict]:
    me = obs["me"]
    legal = legal if legal is not None else masks(obs)
    if not (0 <= int(move) < N_MOVE) or not legal["move"][int(move)]:
        move = 0
    if not (0 <= int(aim) < N_AIM):
        aim = int(me.get("turret") or 0) % 8
    if fire_guard:
        legal = dict(legal, fire=guarded_fire(obs, move, aim, legal["fire"]))
    if not (0 <= int(fire) < N_FIRE) or not legal["fire"][int(fire)]:
        fire = 0
    if not (0 <= int(util) < N_UTIL) or not legal["util"][int(util)]:
        util = 0

    cmds: list[dict] = []
    if util == 1:
        cmds.append({"type": "skill"})
    elif util == 2:
        cmds.append({"type": "bomb"})
    turret = int(me.get("turret") or 0)
    if int(aim) != turret:
        cmds.append({"type": "aim", "dir": int(aim)})
    if fire == 1:
        cmds.append({"type": "fire"})
    if int(move) == 0:
        cmds.append(dict(WAIT))
    else:
        face = int(move) - 1
        cmds.extend(turn_commands(int(me.get("hull") or 0), face))
        dx, dy = HEAD4[face]
        cx, cy = _cell_of_me(obs)
        if blocked_cell(obs, cx + dx, cy + dy):
            cmds.append(dict(WAIT))
        else:
            cmds.append({"type": "go"})
    if len(cmds) > MAX_COMMANDS:
        cmds = cmds[:MAX_COMMANDS]
    if not cmds:
        cmds = [dict(WAIT)]
    # Last-line scrub: drop illegal aims and illegal gos.
    safe = []
    hull = int(me.get("hull") or 0)
    cx, cy = _cell_of_me(obs)
    for c in cmds:
        if c["type"] == "aim":
            d = c.get("dir")
            if not isinstance(d, int) or d < 0 or d > 7:
                continue
        if c["type"] == "go":
            dx, dy = HEAD4[hull % 4]
            # Turns earlier in this list update the facing we will have.
            if blocked_cell(obs, cx + dx, cy + dy):
                safe.append(dict(WAIT))
                continue
        if c["type"] == "turn":
            side = c.get("side")
            if side == "left":
                hull = (hull + 3) % 4
            elif side == "right":
                hull = (hull + 1) % 4
            else:
                continue
        safe.append(c)
    if not safe:
        safe = [dict(WAIT)]
    return safe[:MAX_COMMANDS]


def commands_from_split(
    obs: dict,
    move: int,
    aim: int,
    fire: int,
    bomb: int,
    cast: int,
    legal: dict | None = None,
    fire_guard: bool = False,
) -> list[dict]:
    """v8.9 heads. Cast and bomb are separate, so both can be queued.

    Order matches the old util-first plan: skill, then bomb, then aim,
    fire, and the move. The fire guard still depends on the chosen move
    and aim; it does not couple the ability head.
    """
    me = obs["me"]
    legal = legal if legal is not None else masks(obs)
    if not (0 <= int(move) < N_MOVE) or not legal["move"][int(move)]:
        move = 0
    if not (0 <= int(aim) < N_AIM):
        aim = int(me.get("turret") or 0) % 8
    if fire_guard:
        legal = dict(legal, fire=guarded_fire(obs, move, aim, legal["fire"]))
    if not (0 <= int(fire) < N_FIRE) or not legal["fire"][int(fire)]:
        fire = 0
    bomb_mask = legal.get("bomb") or [1, 0]
    if not (0 <= int(bomb) < N_BOMB) or int(bomb) >= len(bomb_mask) or not bomb_mask[int(bomb)]:
        bomb = 0
    cast_mask = legal.get("cast") or [1, 0]
    if not (0 <= int(cast) < N_CAST) or int(cast) >= len(cast_mask) or not cast_mask[int(cast)]:
        cast = 0
    # Reuse the single-trunk builder. util 1 is skill, 2 is bomb, and it
    # cannot emit both, so a bomb is appended after a cast.
    util = 1 if int(cast) == 1 else (2 if int(bomb) == 1 else 0)
    cmds = commands_from_heads(obs, move, aim, fire, util, legal=legal, fire_guard=False)
    if int(cast) == 1 and int(bomb) == 1:
        cmds = [{"type": "skill"}, {"type": "bomb"}] + [c for c in cmds if c.get("type") != "skill"]
        if len(cmds) > MAX_COMMANDS:
            cmds = cmds[:MAX_COMMANDS]
    return cmds


def heads_from_realised(
    go_dir: int | None, turret: int, fired: bool, cast: bool, bombed: bool
) -> dict[str, int]:
    """Net heads for one realised teacher step; ``commands_from_split`` is the forward map.

    ``go_dir`` is the hull direction (0..3, N/E/S/W) of the first go the
    tank started in the step, None when it started none. ``turret`` is the
    turret when the step ended. ``fired``, ``cast`` and ``bombed`` are what
    the simulator did, not what the queue asked for: a JS queue can span
    several steps, and a queued fire on cooldown does nothing.
    """
    return {
        "move": 0 if go_dir is None else 1 + int(go_dir) % 4,
        "aim": int(turret) % 8,
        "fire": 1 if fired else 0,
        "bomb": 1 if bombed else 0,
        "cast": 1 if cast else 0,
    }


def plan_intent(obs: dict, commands: list[dict]) -> dict:
    """What a command list asks for, without timing: the first go's hull, the last aim, and the turret commands.

    ``go_dir`` follows the turns in front of the first go. A go onto a
    blocked cell has already been rewritten to a wait by the builders.
    """
    me = obs["me"]
    hull = int(me.get("hull") or 0) % 4
    turret = int(me.get("turret") or 0) % 8
    go_dir = None
    fired = cast = bombed = False
    for c in commands:
        typ = c.get("type")
        if typ == "turn" and go_dir is None:
            hull = (hull + (3 if c.get("side") == "left" else 1)) % 4
        elif typ == "go" and go_dir is None:
            go_dir = hull
        elif typ == "aim":
            turret = int(c.get("dir")) % 8
        elif typ == "fire":
            fired = True
        elif typ == "skill":
            cast = True
        elif typ == "bomb":
            bombed = True
    return {"go_dir": go_dir, "turret": turret, "fired": fired, "cast": cast, "bombed": bombed}


def sanitize_commands(commands, obs: dict | None = None) -> list[dict]:
    """Clamp an external command list (frozen bot or NaN path)."""
    out = []
    if not isinstance(commands, list):
        return [dict(WAIT)]
    hull = 0
    cx = cy = 0
    if obs is not None:
        hull = int(obs["me"].get("hull") or 0)
        cx, cy = _cell_of_me(obs)
    for c in commands:
        if not isinstance(c, dict):
            continue
        typ = c.get("type")
        if typ == "wait" or typ == "go" or typ == "fire" or typ == "skill" or typ == "bomb":
            if typ == "go" and obs is not None:
                dx, dy = HEAD4[hull % 4]
                if blocked_cell(obs, cx + dx, cy + dy):
                    out.append(dict(WAIT))
                    continue
            out.append({"type": typ})
        elif typ == "turn" and c.get("side") in ("left", "right"):
            out.append({"type": "turn", "side": c["side"]})
            if c["side"] == "left":
                hull = (hull + 3) % 4
            else:
                hull = (hull + 1) % 4
        elif typ == "aim":
            d = c.get("dir")
            if isinstance(d, int) and 0 <= d <= 7:
                out.append({"type": "aim", "dir": d})
        if len(out) >= MAX_COMMANDS:
            break
    if not out:
        out = [dict(WAIT)]
    return out
