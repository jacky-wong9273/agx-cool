"""Check the simulator's platform engine against agx.cool traces.

    python3 -m tank.v8.platform_check docs/tank/traces

Directories are searched recursively for ``*_replay.json[.gz]`` with the
matching ``*_training.jsonl[.gz]``.

A trace is a GET-only download of a finished job: ``replay.json`` (every
tick's authority state and public events) and, for the seat the account
owns, ``training.jsonl`` (each recorded ``act`` input and the commands that
were applied). Every check below runs the simulator's own code
(``Match`` with ``engine="platform"``) on the trace's state and counts
agreements. ``tank.v8.replay_check`` covers shell flight and terrain.

  executor   commands of the traced seat, tick by tick: position, hull,
             turret, shots, rejections, and the tick of the next call
             (``empty_call``: after a faulted or empty act)
  moves      every seat's go on every tick: started or rejected, two gos
             into one cell, a go into a cell left on the same tick
  vision     which rivals, shells and bombs each observation listed
  reload     ammo, fire cooldown and reload of every seat every tick
  shell_hit  every shell step against every tank (hit or passed)
  shell_phase  every tick's shells together: survivors, hits, clashes
             (half-step and end-cell), block damage
  bombs      placement cell, fuse, cross, damage and who was hit
  skills     cooldown per skill, and the cooldown across a death
  spawns     seat -> spawn rotation, spawn hull and turret
  kills      kill credit, and the score 3 kills + 2 stars + 2 lives
  schema     map / first / me.skill on the observation, event shapes
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

from tank.v8.constants import (
    BOMB_CD,
    BOMB_DAMAGE,
    BOMB_FUSE,
    BOOST_TIME,
    CELL_UNITS,
    CLOAK_TIME,
    HEAD4,
    HEAD8,
    SKILL_CD,
    SPEED_BOOST,
    SPEED_NORMAL,
)
from tank.v8.replay_check import read_trace, replay_files
from tank.v8.sim import Bomb, Match, Shell

PICKUP_KINDS = ("star", "ammo", "repair")


def load_replay(path) -> dict:
    doc = json.loads(read_trace(path))
    meta = doc["streams"]["public_static"][0]["replay"]
    states: dict[int, dict] = {}
    for frame in doc["streams"]["public_frames"]:
        states.setdefault(int(frame["state"]["tick"]), frame["state"])
    events: dict[int, list] = defaultdict(list)
    for e in doc["streams"]["public_events"]:
        events[int(e["frame"])].append(e["event"])
    destroyed = sorted((t, e["i"], e["j"]) for t, es in events.items() for e in es if e["type"] == "terrain_destroyed")
    return {
        "job_id": doc["descriptor"]["job_id"],
        "tiles": list(meta["map"]["tiles"]),
        "roster": {int(r["seat"]): r for r in meta["roster"]},
        "states": states,
        "events": events,
        "destroyed": destroyed,
    }


def load_training(path) -> dict:
    lines = [json.loads(line) for line in read_trace(path).splitlines() if line.strip()]
    rows = [x for x in lines if "observation" in x]
    return {"seat": int(rows[0]["seat"]), "rows": rows}


def tiles_at(rep: dict, tick: int) -> list[str]:
    """The map after every ``terrain_destroyed`` up to and including ``tick``."""
    tiles = [list(r) for r in rep["tiles"]]
    for t, i, j in rep["destroyed"]:
        if t > tick:
            break
        tiles[j][i] = "."
    return ["".join(r) for r in tiles]


def _floor_cell(x: float, y: float) -> tuple[int, int]:
    return int(math.floor(x)), int(math.floor(y))


def place(match: Match, tk: dict, prev: dict | None = None) -> None:
    """Put a replay tank state into the match. ``prev`` (the tick before) gives a move's speed."""
    t = match.tanks[int(tk["seat"])]
    t.alive = bool(tk.get("alive"))
    t.ux = round(float(tk["x"]) * CELL_UNITS)
    t.uy = round(float(tk["y"]) * CELL_UNITS)
    t.hull = int(tk["hull"])
    t.turret = int(tk["turret"])
    t.hp = int(tk.get("hp") or 0)
    t.ammo = int(tk.get("ammo") or 0)
    t.fire_cd = int(tk.get("fire_cd") or 0)
    t.reload = int(tk.get("reload") or 0)
    t.skill_cd = int(tk.get("skill_cd") or 0)
    t.queue = []
    t.go_left = 0
    t.moving = False
    if tk.get("moving"):
        dx, dy = HEAD4[t.hull]
        half = CELL_UNITS // 2
        # Destination center: the next cell center ahead of the hull.
        dest = _floor_cell(tk["x"] + 0.5 * dx + dx * 1e-9, tk["y"] + 0.5 * dy + dy * 1e-9)
        t.move_dir = t.hull
        t.go_left = abs(dest[0] * CELL_UNITS + half - t.ux) + abs(dest[1] * CELL_UNITS + half - t.uy)
        t.moving = t.go_left > 0
        t.move_speed = SPEED_NORMAL
        if prev is not None and prev.get("alive"):
            step = abs(t.ux - round(prev["x"] * CELL_UNITS)) + abs(t.uy - round(prev["y"] * CELL_UNITS))
            if step == SPEED_BOOST:
                t.move_speed = SPEED_BOOST
    t.tick_ux, t.tick_uy = t.ux, t.uy
    t.tick_cell = t.pos_cell
    t.tick_origin = t.origin_cell


def match_at(rep: dict, tick: int) -> Match:
    """A platform match holding the replay state after ``tick``."""
    m = Match(seed=0, reward_mode="rank", engine="platform", map_rows=tiles_at(rep, tick))
    m.tick = tick
    for t, es in rep["events"].items():
        if t <= tick:
            for e in es:
                if e["type"] == "terrain_damaged" and m.tiles[int(e["j"])][int(e["i"])] in ("b", "m"):
                    m.hp_grid[int(e["j"])][int(e["i"])] = int(e["hp"])
    state = rep["states"][tick]
    prev = rep["states"].get(tick - 1)
    for tk in state["tanks"]:
        place(m, tk, prev["tanks"][int(tk["seat"])] if prev else None)
        m.tanks[int(tk["seat"])].skill = rep["roster"][int(tk["seat"])].get("skill") or "shield"
    return m


def _boost_left(rep: dict, seat: int, tick: int) -> int:
    """Boost ticks left after ``tick`` from the last boost skill event, as the simulator counts them."""
    starts = [t for t, es in rep["events"].items() if t <= tick for e in es if e["type"] == "skill" and e.get("seat") == seat and e.get("kind") == "boost"]
    if not starts:
        return 0
    return max(0, BOOST_TIME - 1 - (tick - max(starts)))


def check_executor(rep: dict, tr: dict, c: Counter, bad: list) -> None:
    seat = tr["seat"]
    rows = tr["rows"]
    states, events = rep["states"], rep["events"]
    for i, row in enumerate(rows):
        cmds = (row.get("applied_action") or {}).get("commands") or []
        T = int(row["observation"]["tick"])
        nxt = int(rows[i + 1]["observation"]["tick"]) if i + 1 < len(rows) else None
        if not cmds:
            # A faulted or empty act queues nothing, mid-move included: the
            # next call is 2 ticks on (not after the move, as a wait would be).
            if nxt is not None and all(t in states and states[t]["tanks"][seat].get("alive") for t in range(T, nxt + 1)):
                key = "executor_empty_call_" + ("moving_" if row["observation"]["me"].get("moving") else "")
                c[key + ("ok" if nxt == T + 2 else "mismatch")] += 1
            continue
        if T - 1 not in states:
            continue
        m = match_at(rep, T - 1)
        me = m.tanks[seat]
        me.boost = _boost_left(rep, seat, T - 1)
        me.queue = [dict(x) for x in cmds]
        me.last_call = T
        predicted = None
        died = False
        for t in range(T, T + 80):
            if t not in states or t - 1 not in states:
                break
            evs = events.get(t, [])
            if any(e["type"] == "kill" and e.get("victim") == seat for e in evs):
                died = True
                break
            for tk in states[t - 1]["tanks"]:
                if int(tk["seat"]) != seat:
                    place(m, tk, states.get(t - 2, {}).get("tanks", [None] * 4)[int(tk["seat"])])
                    _feed_go(m, tk, states[t]["tanks"][int(tk["seat"])])
            m.tick = t
            m.tiles = [list(r) for r in tiles_at(rep, t - 1)]
            me.tick_ux, me.tick_uy = me.ux, me.uy
            me.tick_cell, me.tick_origin = me.pos_cell, me.origin_cell
            shells0, bombs0, ev0 = len(m.shells), len(m.bombs), len(me.events)
            m._execute_platform_tick()
            got = states[t]["tanks"][seat]
            want_rej = sorted((e["command"], e.get("reason")) for e in evs if e["type"] == "rejected" and e.get("seat") == seat)
            got_rej = sorted((e[1], e[2]) for e in me.events[ev0:] if e[0] == "rejected")
            if want_rej or got_rej:
                if want_rej == got_rej:
                    c["executor_reject_ok"] += 1
                    c["executor_conflict_ok"] += _conflict(states, seat, t, me)
                else:
                    c["executor_reject_mismatch"] += 1
                    if len(bad) < 40:
                        bad.append({"check": "reject", "job": rep["job_id"][:8], "call": T, "tick": t, "want": want_rej, "got": got_rej})
            if got.get("alive"):
                pos_ok = (round(got["x"] * CELL_UNITS), round(got["y"] * CELL_UNITS)) == (me.ux, me.uy)
                c["executor_position_" + ("ok" if pos_ok else "mismatch")] += 1
                c["executor_hull_" + ("ok" if got["hull"] == me.hull else "mismatch")] += 1
                c["executor_turret_" + ("ok" if got["turret"] == me.turret else "mismatch")] += 1
                if not pos_ok and len(bad) < 40:
                    bad.append({"check": "executor", "job": rep["job_id"][:8], "call": T, "tick": t, "want": (got["x"], got["y"]), "got": (me.x, me.y), "cmds": [x["type"] for x in cmds]})
            shot = [e for e in evs if e["type"] == "shot" and e.get("seat") == seat]
            new = m.shells[shells0:]
            if shot or new:
                ok = len(shot) == len(new) == 1 and (_floor_cell(shot[0]["x"], shot[0]["y"]), int(shot[0]["dir"])) == (
                    (new[0].ux // CELL_UNITS, new[0].uy // CELL_UNITS),
                    new[0].direc,
                )
                c["executor_shot_" + ("ok" if ok else "mismatch")] += 1
                if not ok and len(bad) < 40:
                    bad.append({"check": "shot", "job": rep["job_id"][:8], "call": T, "tick": t, "want": shot, "got": [(s.ux / 6, s.uy / 6, s.direc) for s in new]})
            m.shells = []
            placed = [e for e in evs if e["type"] == "bomb_placed" and e.get("seat") == seat]
            newb = m.bombs[bombs0:]
            if placed or newb:
                ok = len(placed) == len(newb) == 1 and _floor_cell(placed[0]["x"], placed[0]["y"]) == newb[0].cell
                c["executor_bomb_" + ("ok" if ok else "mismatch")] += 1
            m.bombs = []
            # Timers and ammo come from the trace; ``check_reload`` tests them.
            me.ammo = int(got.get("ammo") or 0)
            me.fire_cd = int(got.get("fire_cd") or 0)
            me.reload = int(got.get("reload") or 0)
            me.skill_cd = int(got.get("skill_cd") or 0)
            if me.boost > 0:
                me.boost -= 1
            if not me.queue and t + 1 - T >= 2:
                predicted = t + 1
                break
        if died or nxt is None:
            continue
        c["executor_call_" + ("ok" if predicted == nxt else "mismatch")] += 1
        if predicted != nxt and len(bad) < 40:
            bad.append({"check": "call", "job": rep["job_id"][:8], "call": T, "want": nxt, "got": predicted, "cmds": [x["type"] for x in cmds]})


def _conflict(states: dict, seat: int, t: int, me) -> bool:
    """Another tank started a move into the cell this go wanted on the same tick."""
    dx, dy = HEAD4[me.hull]
    target = (me.tick_origin[0] + dx, me.tick_origin[1] + dy)
    for tk in states[t]["tanks"]:
        if int(tk["seat"]) == seat or not tk.get("alive") or not tk.get("moving"):
            continue
        before = states[t - 1]["tanks"][int(tk["seat"])]
        hx, hy = HEAD4[int(tk["hull"])]
        dest = _floor_cell(tk["x"] + 0.5 * hx + hx * 1e-9, tk["y"] + 0.5 * hy + hy * 1e-9)
        if dest == target and not before.get("moving"):
            return True
    return False


def _starts_go(before: dict, after: dict) -> bool:
    """The tank sat on a cell center and moved on this tick: a go started."""
    return bool(before.get("alive") and after.get("alive") and not before.get("moving") and (after["x"], after["y"]) != (before["x"], before["y"]))


def _feed_go(m: Match, before: dict, after: dict) -> None:
    """A replayed rival has no commands: give it the go it started on this tick."""
    if _starts_go(before, after):
        t = m.tanks[int(after["seat"])]
        t.hull = int(after["hull"])
        t.queue = [{"type": "go"}]


def check_moves(rep: dict, c: Counter, bad: list) -> None:
    """Every seat's go on every tick: started, or rejected and why (``Match._execute_platform_tick``)."""
    states, events = rep["states"], rep["events"]
    for T in sorted(states):
        if T - 1 not in states:
            continue
        before, after = states[T - 1]["tanks"], [dict(tk) for tk in states[T]["tanks"]]
        for e in events.get(T, []):
            if e["type"] == "kill":
                # Killed on the tick: the frame keeps the old cell, the kill has where it was.
                after[int(e["victim"])].update(alive=True, x=e["x"], y=e["y"])
        rejected = {int(e["seat"]): e.get("reason") for e in events.get(T, []) if e["type"] == "rejected" and e.get("command") == "go"}
        started = {s for s in range(len(after)) if _starts_go(before[s], after[s])}
        if not rejected and not started:
            continue
        m = match_at(rep, T - 1)
        m.tick = T
        targets = {}
        for s in started | set(rejected):
            t = m.tanks[s]
            t.hull = int(after[s]["hull"])
            t.queue = [{"type": "go"}]
            dx, dy = HEAD4[t.hull]
            targets[s] = (t.cell[0] + dx, t.cell[1] + dy)
        left = {m.tanks[s].origin_cell for s in range(len(after)) if m.tanks[s].alive and 0 < m.tanks[s].go_left <= m.tanks[s].move_speed}
        pos = {t.seat: (t.ux, t.uy) for t in m.tanks}
        ev0 = {t.seat: len(t.events) for t in m.tanks}
        m._execute_platform_tick()
        for s in targets:
            t = m.tanks[s]
            got_rej = next((e[2] for e in t.events[ev0[s]:] if e[0] == "rejected" and e[1] == "go"), None)
            got_started = (t.ux, t.uy) != pos[s]
            ok = got_rej == rejected.get(s) and got_started == (s in started)
            c["move_" + ("ok" if ok else "mismatch")] += 1
            if sum(1 for x in targets.values() if x == targets[s]) > 1:
                c["move_same_cell_" + ("ok" if ok else "mismatch")] += 1
            if targets[s] in left:
                c["move_into_cell_left_this_tick_" + ("ok" if ok else "mismatch")] += 1
            if not ok and len(bad) < 40:
                bad.append({"check": "move", "job": rep["job_id"][:8], "tick": T, "seat": s, "want": (rejected.get(s), s in started), "got": (got_rej, got_started)})


def check_vision(rep: dict, tr: dict, c: Counter, bad: list) -> None:
    seat = tr["seat"]
    states, events = rep["states"], rep["events"]
    shots = defaultdict(list)
    cloaks = defaultdict(list)
    for t, es in events.items():
        for e in es:
            if e["type"] == "shot":
                shots[int(e["seat"])].append(t)
            if e["type"] == "skill" and e.get("kind") == "cloak":
                cloaks[int(e["seat"])].append(t)
    for row in tr["rows"]:
        if row.get("fault"):
            continue
        o = row["observation"]
        T = int(o["tick"])
        if T - 1 not in states:
            continue
        m = match_at(rep, T - 1)
        m.tick = T
        for t in m.tanks:
            fired = [s for s in shots[t.seat] if s <= T - 1]
            t.fired_at = max(fired) if fired else -999
            cast = [s for s in cloaks[t.seat] if s <= T - 1]
            if cast and not any(max(cast) <= s for s in fired):
                t.cloak = max(0, CLOAK_TIME - 1 - (T - 1 - max(cast)))
        me = m.tanks[seat]
        seen = {int(r["seat"]) for r in o["rivals"]}
        for t in m.tanks:
            if t.seat == seat or not t.alive:
                continue
            ok = m.can_see(me, t) == (t.seat in seen)
            c["vision_rival_" + ("ok" if ok else "mismatch")] += 1
            if not ok and len(bad) < 40:
                bad.append({"check": "vision", "job": rep["job_id"][:8], "tick": T, "me": me.pos_cell, "rival": t.pos_cell, "seen": t.seat in seen})
        listed = {(s[0], s[1], s[2], s[3]) for s in o["shells"]}
        for s in states[T - 1]["shells"]:
            shell = Shell(round(s["x"] * CELL_UNITS), round(s["y"] * CELL_UNITS), int(s["dir"]), int(s["owner"]), s.get("kind") or "std")
            ok = m._sees_shell(me, shell) == ((s["x"], s["y"], s["dir"], s["owner"]) in listed)
            c["vision_shell_" + ("ok" if ok else "mismatch")] += 1
        listed = {(b[0], b[1], b[3]) for b in o["bombs"]}
        for b in states[T - 1]["bombs"]:
            bomb = Bomb(round(b["x"] * CELL_UNITS), round(b["y"] * CELL_UNITS), int(b.get("fuse") or 0), int(b.get("owner", -1)))
            ok = m._sees_bomb(me, bomb) == ((b["x"], b["y"], b.get("owner")) in listed)
            c["vision_bomb_" + ("ok" if ok else "mismatch")] += 1


def check_reload(rep: dict, c: Counter, bad: list) -> None:
    states, events = rep["states"], rep["events"]
    ticks = sorted(states)
    m = Match(seed=0, reward_mode="rank", engine="platform", map_rows=rep["tiles"])
    for seat in range(4):
        t = m.tanks[seat]
        t.ammo, t.fire_cd, t.reload = 4, 0, 0
        for tick in ticks[1:]:
            got = states[tick]["tanks"][seat]
            evs = events.get(tick, [])
            if any(e["type"] == "respawn" and e.get("seat") == seat for e in evs):
                t.ammo, t.fire_cd, t.reload = 4, 0, 0
            if not got.get("alive"):
                continue
            if any(e["type"] == "shot" and e.get("seat") == seat for e in evs):
                m.spend_round(t)
            if any(e["type"] == "pickup" and e.get("seat") == seat and e.get("kind") == "ammo" for e in evs):
                t.ammo, t.reload = 4, 0
            m.tick_timers(t)
            want = (int(got.get("ammo") or 0), int(got.get("fire_cd") or 0), int(got.get("reload") or 0))
            ok = want == (t.ammo, t.fire_cd, t.reload)
            c["reload_" + ("ok" if ok else "mismatch")] += 1
            if not ok:
                if len(bad) < 40:
                    bad.append({"check": "reload", "job": rep["job_id"][:8], "seat": seat, "tick": tick, "want": want, "got": (t.ammo, t.fire_cd, t.reload)})
                t.ammo, t.fire_cd, t.reload = want


def check_shell_hits(rep: dict, c: Counter, bad: list) -> None:
    states, events = rep["states"], rep["events"]
    m = Match(seed=0, reward_mode="rank", engine="platform", map_rows=rep["tiles"])
    for tick in sorted(states):
        if tick - 1 not in states:
            continue
        prev = {int(s["id"]): s for s in states[tick - 1]["shells"]}
        now = {int(s["id"]): s for s in states[tick]["shells"]}
        evs = events.get(tick, [])
        hits = {int(e["id"]): int(e["target"]) for e in evs if e["type"] == "hit" and e.get("source") == "shell"}
        ended = set()
        for e in evs:
            if e["type"] in ("blocked", "clash", "ricochet"):
                for sid in e.get("shell_ids") or [e.get("shell_id")]:
                    if sid is not None:
                        ended.add(int(sid))
        for tk in states[tick]["tanks"]:
            place(m, tk)
            before = states[tick - 1]["tanks"][int(tk["seat"])]
            m.tanks[int(tk["seat"])].tick_ux = round(before["x"] * CELL_UNITS)
            m.tanks[int(tk["seat"])].tick_uy = round(before["y"] * CELL_UNITS)
        for sid, s in prev.items():
            if sid in ended or (sid not in now and sid not in hits):
                continue
            start = _floor_cell(s["x"], s["y"])
            cell = _floor_cell(now[sid]["x"], now[sid]["y"]) if sid in now else None
            if cell is None:
                dx, dy = HEAD8[int(s["dir"])]
                cell = (start[0] + dx, start[1] + dy)
            for t in m.tanks:
                if not t.alive or not states[tick - 1]["tanks"][t.seat].get("alive"):
                    continue
                if t.seat == int(s["owner"]) and int(s["bounces"]) == 0:
                    continue
                ok = m._shell_meets(t, cell, start, int(s["dir"])) == (hits.get(sid) == t.seat)
                c["shell_hit_" + ("ok" if ok else "mismatch")] += 1
                if not ok and len(bad) < 40:
                    bad.append({"check": "shell_hit", "job": rep["job_id"][:8], "tick": tick, "shell": sid, "tank": t.seat, "hit": hits.get(sid) == t.seat})


def check_shell_phase(rep: dict, c: Counter, bad: list) -> None:
    """Every tick's shells through ``Match._move_shells_platform``: survivors, tank hits, clashes, block damage.

    The tanks stand where the frame has them (a tank killed on the tick
    where its kill event has it) and started where the tick before had
    them; the new shells are the tick's ``shot`` events.
    """
    states, events = rep["states"], rep["events"]
    # The replay does not say whether a pierce shell has broken through yet.
    pierced: set[int] = set()
    for T in sorted(states):
        if T - 1 not in states:
            continue
        evs = events.get(T, [])
        shots = [e for e in evs if e["type"] == "shot"]
        if not states[T - 1]["shells"] and not shots:
            continue
        m = match_at(rep, T - 1)
        m.tick = T
        died = {int(e["victim"]): e for e in evs if e["type"] == "kill"}
        for tk in states[T]["tanks"]:
            s = int(tk["seat"])
            before = states[T - 1]["tanks"][s]
            t = m.tanks[s]
            t.alive = bool(before.get("alive"))
            where = died.get(s, tk)
            t.ux, t.uy = round(float(where["x"]) * CELL_UNITS), round(float(where["y"]) * CELL_UNITS)
            t.tick_ux, t.tick_uy = round(before["x"] * CELL_UNITS), round(before["y"] * CELL_UNITS)
            t.spawn_guard = 0
        m.shells = []
        for s in states[T - 1]["shells"]:
            shell = Shell(round(s["x"] * CELL_UNITS), round(s["y"] * CELL_UNITS), int(s["dir"]), int(s["owner"]), s.get("kind") or "std", bounces=int(s.get("bounces") or 0))
            shell.fresh, shell.sid, shell.pierced = False, int(s["id"]), int(s["id"]) in pierced
            m.shells.append(shell)
        for e in shots:
            x, y = _floor_cell(e["x"], e["y"])
            shell = Shell(x * CELL_UNITS + CELL_UNITS // 2, y * CELL_UNITS + CELL_UNITS // 2, int(e["dir"]), int(e["seat"]), e.get("kind") or "std")
            shell.fresh, shell.sid = False, int(e["shell_id"])
            m.shells.append(shell)
        shells = list(m.shells)
        known = {s.sid for s in shells}
        rows0 = m.map_rows()
        m._move_shells_platform()
        pierced |= {s.sid for s in shells if s.pierced}
        want_alive = {int(s["id"]): (_floor_cell(s["x"], s["y"]), int(s["dir"]), int(s["bounces"])) for s in states[T]["shells"] if int(s["id"]) in known}
        got_alive = {s.sid: ((s.ux // CELL_UNITS, s.uy // CELL_UNITS), s.direc, s.bounces) for s in m.shells}
        want_hits = {(int(e["id"]), int(e["target"])) for e in evs if e["type"] == "hit" and e.get("source") == "shell"}
        got_hits = {(s.sid, seat) for s in shells for seat in s.hit}
        want_clash = sorted(tuple(sorted(int(i) for i in e["shell_ids"])) for e in evs if e["type"] == "clash")
        got_clash = sorted(tuple(sorted(s.sid for s in group)) for group, _ in m.clashes)
        for name, want, got in (("survivors", want_alive, got_alive), ("hits", want_hits, got_hits), ("clashes", want_clash, got_clash)):
            ok = want == got
            c[f"shell_phase_{name}_" + ("ok" if ok else "mismatch")] += 1
            if not ok and len(bad) < 40:
                bad.append({"check": f"shell_phase_{name}", "job": rep["job_id"][:8], "tick": T, "want": want, "got": got})
        if want_clash:
            c["shell_phase_clash_ticks"] += 1
        if not any(e["type"] == "explosion" for e in evs):
            want_rows = tiles_at(rep, T)
            hp = {(int(e["i"]), int(e["j"])): int(e["hp"]) for e in evs if e["type"] == "terrain_damaged"}
            ok = m.map_rows() == want_rows and all(m.hp_grid[j][i] == v for (i, j), v in hp.items())
            changed = m.map_rows() != rows0 or bool(hp)
            if changed or not ok:
                c["shell_phase_blocks_" + ("ok" if ok else "mismatch")] += 1
                if not ok and len(bad) < 40:
                    bad.append({"check": "shell_phase_blocks", "job": rep["job_id"][:8], "tick": T, "hp": hp})


def check_bombs(rep: dict, c: Counter, bad: list) -> None:
    states, events = rep["states"], rep["events"]
    placed = {}
    last_blast = {}
    for tick in sorted(events):
        for e in events[tick]:
            if e["type"] == "bomb_placed" and tick - 1 in states:
                m = match_at(rep, tick - 1)
                t = m.tanks[int(e["seat"])]
                ok = _floor_cell(e["x"], e["y"]) == t.origin_cell and (e["x"] % 1, e["y"] % 1) == (0.5, 0.5)
                c["bomb_cell_" + ("ok" if ok else "mismatch")] += 1
                placed[int(e["bomb_id"])] = tick
                if int(e["seat"]) in last_blast:
                    c["bomb_cooldown_" + ("ok" if tick - last_blast[int(e["seat"])] > BOMB_CD else "mismatch")] += 1
            if e["type"] != "explosion" or tick - 1 not in states:
                continue
            if int(e["bomb_id"]) in placed:
                c["bomb_fuse_" + ("ok" if tick - placed[int(e["bomb_id"])] == BOMB_FUSE - 1 else "mismatch")] += 1
            last_blast[int(e["owner"])] = tick
            m = match_at(rep, tick - 1)
            cells, _struck = m.blast(_floor_cell(e["x"], e["y"]))
            ok = set(cells) == {tuple(x) for x in e["cells"]}
            c["bomb_cross_" + ("ok" if ok else "mismatch")] += 1
            if not ok and len(bad) < 40:
                bad.append({"check": "bomb_cross", "job": rep["job_id"][:8], "tick": tick, "want": sorted(map(tuple, e["cells"])), "got": sorted(cells)})
            hit = {int(x["target"]) for x in events[tick] if x["type"] == "hit" and x.get("source") == "bomb" and x.get("id") == e["bomb_id"]}
            for x in events[tick]:
                if x["type"] == "hit" and x.get("source") == "bomb" and x.get("id") == e["bomb_id"]:
                    c["bomb_damage_" + ("ok" if int(x["damage"]) == BOMB_DAMAGE else "mismatch")] += 1
                    c["bomb_self_hit"] += int(x.get("shooter")) == int(x["target"])
            blocked = {int(x["target"]) for x in events[tick] if x["type"] == "shield_block"}
            after = match_at(rep, tick)
            for tk in states[tick - 1]["tanks"]:
                if not tk.get("alive"):
                    continue
                s = int(tk["seat"])
                inside = after.tanks[s].cell in cells
                if not inside and s in blocked and s not in hit:
                    continue
                ok = inside == (s in hit or (inside and s in blocked))
                c["bomb_hit_" + ("ok" if ok else "mismatch")] += 1


def check_skills(rep: dict, c: Counter, bad: list) -> None:
    states, events = rep["states"], rep["events"]
    last = {}
    gaps = defaultdict(list)
    death = {}
    for tick in sorted(events):
        for e in events[tick]:
            if e["type"] == "skill":
                key = (int(e["seat"]), e.get("kind"))
                if key in last:
                    gaps[e.get("kind")].append(tick - last[key])
                last[key] = tick
            if e["type"] == "kill":
                death[int(e["victim"])] = tick
            if e["type"] == "respawn" and int(e["seat"]) in death and tick in states:
                d = death.pop(int(e["seat"]))
                if d not in states:
                    continue
                before = int(states[d]["tanks"][int(e["seat"])].get("skill_cd") or 0)
                now = int(states[tick]["tanks"][int(e["seat"])].get("skill_cd") or 0)
                ok = now == max(0, before - (tick - d))
                c["skill_cd_while_dead_" + ("ok" if ok else "mismatch")] += 1
                if not ok and len(bad) < 40:
                    bad.append({"check": "skill_cd_dead", "job": rep["job_id"][:8], "seat": int(e["seat"]), "died": d, "respawn": tick, "before": before, "now": now})
    for kind, values in gaps.items():
        c[f"skill_gap_{kind}_" + ("ok" if min(values) >= SKILL_CD.get(kind, 0) else "mismatch")] += len(values)
        c[f"skill_gap_{kind}_at_cooldown"] += sum(1 for v in values if v == SKILL_CD.get(kind))


def check_spawns(rep: dict, c: Counter, bad: list) -> None:
    roster = rep["roster"]
    shift = (int(roster[0]["spawn_index"]) - 0) % 4
    rotation = all((int(roster[s]["spawn_index"]) - s) % 4 == shift for s in range(4))
    c["spawn_rotation_" + ("ok" if rotation else "mismatch")] += 1
    m = Match(seed=0, reward_mode="rank", engine="platform", map_rows=rep["tiles"])
    m.spawn_shift = shift
    for tk in rep["states"][min(rep["states"])]["tanks"]:
        t = m._make_tank(int(tk["seat"]), "shield")
        ok = (t.x, t.y, t.hull, t.turret) == (tk["x"], tk["y"], tk["hull"], tk["turret"])
        c["spawn_pose_" + ("ok" if ok else "mismatch")] += 1


def check_kills(rep: dict, c: Counter, bad: list) -> None:
    states, events = rep["states"], rep["events"]
    for tick in sorted(events):
        for e in events[tick]:
            if e["type"] != "kill":
                continue
            victim = int(e["victim"])
            shooters = {int(x["shooter"]) for x in events[tick] if x["type"] == "hit" and int(x["target"]) == victim and x.get("shooter") is not None}
            want = sorted(s for s in shooters if s != victim)
            ok = sorted(int(k) for k in e.get("killers") or []) == want
            c["kill_credit_" + ("ok" if ok else "mismatch")] += 1
    final = states[max(states)]
    for tk in final["tanks"]:
        ok = int(tk["score"]) == 3 * int(tk["kills"]) + 2 * int(tk["stars"]) + 2 * int(tk["lives"])
        c["score_" + ("ok" if ok else "mismatch")] += 1


def check_schema(rep: dict, tr: dict, c: Counter, bad: list) -> None:
    rows = tr["rows"]
    changed = sorted(t for t, es in rep["events"].items() for e in es if e["type"] in ("terrain_damaged", "terrain_destroyed"))
    prev_t = None
    for i, row in enumerate(rows):
        o = row["observation"]
        T = int(o["tick"])
        c["schema_first_" + ("ok" if bool(o.get("first")) == (i == 0) else "mismatch")] += 1
        if i == 0:
            c["schema_first_skill_null_" + ("ok" if o["me"].get("skill") is None else "mismatch")] += 1
        want = i == 0 or any(prev_t - 1 < t <= T - 1 for t in changed)
        c["schema_map_" + ("ok" if ("map" in o) == want else "mismatch")] += 1
        prev_t = T
        for e in o.get("events") or []:
            shape = {"rejected": 3, "hit_taken": 3, "hit_dealt": 3, "respawn": 3, "pickup": 2, "died": 2, "kill": 2}.get(e[0])
            c["schema_event_" + ("ok" if shape == len(e) else "mismatch")] += 1


def pairs(paths: list[Path]) -> list[tuple[Path, Path | None]]:
    out = []
    for r in replay_files(paths):
        stem = str(r)[: -len("_replay.json.gz" if r.suffix == ".gz" else "_replay.json")]
        found = [Path(stem + "_training" + ext) for ext in (".jsonl", ".jsonl.gz")]
        out.append((r, next((t for t in found if t.exists()), None)))
    return out


def run(paths: list[Path]) -> tuple[Counter, list]:
    c: Counter = Counter()
    bad: list = []
    for rpath, tpath in pairs(paths):
        rep = load_replay(rpath)
        c["replays"] += 1
        check_reload(rep, c, bad)
        check_shell_hits(rep, c, bad)
        check_shell_phase(rep, c, bad)
        check_bombs(rep, c, bad)
        check_skills(rep, c, bad)
        check_spawns(rep, c, bad)
        check_kills(rep, c, bad)
        check_moves(rep, c, bad)
        if tpath is not None:
            tr = load_training(tpath)
            c["training_files"] += 1
            check_executor(rep, tr, c, bad)
            check_vision(rep, tr, c, bad)
            check_schema(rep, tr, c, bad)
    return c, bad


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("paths", nargs="+", type=Path, help="replay files or directories of *_replay.json (+ *_training.jsonl)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    c, bad = run(args.paths)
    if args.json:
        print(json.dumps({"counts": dict(sorted(c.items())), "mismatches": bad}))
    else:
        for k, v in sorted(c.items()):
            print(f"{k} {v}")
        for b in bad:
            print("MISMATCH", b)
    return 1 if any(k.endswith("_mismatch") for k in c) else 0


if __name__ == "__main__":
    sys.exit(main())
