"""Frames for ``tank/v8/viewer/index.html``: a platform replay, a simulator match, or both.

    python3 -m tank.v8.viewer_export pair docs/tank/traces/<...>_replay.json
    python3 -m tank.v8.viewer_export replay docs/tank/traces/<...>_replay.json
    python3 -m tank.v8.viewer_export shadow docs/tank/traces/<...>_replay.json
    python3 -m tank.v8.viewer_export sim --seed 7 --policy v6,v5,hunter,edge
    python3 -m http.server -d tank/v8/viewer 8000   # then open http://localhost:8000/

``replay`` converts an agx.cool ``replay.json`` (or ``.gz``). ``sim`` plays
a ``Match`` (platform engine by default) with frozen bots, exported
``best.js`` modules, random legal heads, or waits. ``shadow`` replays a
platform match through the simulator: the traced seat runs the commands its
``training.jsonl`` recorded, the other seats, their shots and bombs and the
pickups are fed from the replay, and everything else (our tank, every
shell, every block) is simulated. Each shadow frame lists what differs from
the platform's frame of the same tick; by default the simulator is then put
back on the platform state (``--free`` lets it drift). ``pair`` writes the
replay and its shadow, which the viewer shows side by side.

Output is ``tank/v8/viewer/data/<name>.json.gz`` plus an ``index.json``
entry. Frame format ``tank-v8-viewer/1``: ``map`` rows, ``roster``, and per
tick ``tanks`` (the platform's replay tank fields), ``shells``, ``bombs``,
``pickups``, ``events``, ``terrain`` (``[x, y, tile, hp]`` changes) and,
for shadow frames, ``diff``.
"""

from __future__ import annotations

import argparse
import gzip
import json
import random
import subprocess
import sys
from pathlib import Path

from tank.v8.actions import commands_from_heads, guarded_fire, masks, sanitize_commands
from tank.v8.constants import BOMB_FUSE, CELL_UNITS, LOADOUTS, MAX_TICKS, SKILL_CD
from tank.v8.platform_check import load_replay, load_training, place
from tank.v8.replay_check import read_trace
from tank.v8.sim import Bomb, Match, Pickup, Shell

VIEWER = Path(__file__).resolve().parent / "viewer"
DATA = VIEWER / "data"
FROZEN = Path(__file__).resolve().parent / "frozen"
BOTS = {"edge": "edge.js", "hunter": "hunter.js", "v5": "v5.js", "v6": "v6.js"}
FORMAT = "tank-v8-viewer/1"
TANK_KEYS = ("seat", "x", "y", "hull", "turret", "hp", "ammo", "fire_cd", "skill_cd", "reload", "alive", "lives", "score", "kills", "deaths", "stars")


def _grid(rows: list[str], hp: list[list[int]] | None = None) -> dict:
    out = {}
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            out[(x, y)] = (ch, hp[y][x] if hp is not None else {"b": 2, "m": 1}.get(ch, 0))
    return out


def _terrain_delta(before: dict, after: dict) -> list:
    return [[x, y, after[(x, y)][0], after[(x, y)][1]] for (x, y) in sorted(after) if after[(x, y)] != before.get((x, y))]


# --- platform replay -----------------------------------------------------


def from_replay(path) -> dict:
    """The replay's own frames, one per tick, in the viewer format."""
    doc = json.loads(read_trace(path))
    meta = doc["streams"]["public_static"][0]["replay"]
    rows = list(meta["map"]["tiles"])
    states: dict[int, dict] = {}
    for frame in doc["streams"]["public_frames"]:
        states.setdefault(int(frame["state"]["tick"]), frame["state"])
    events: dict[int, list] = {}
    for e in doc["streams"]["public_events"]:
        events.setdefault(int(e["frame"]), []).append(e["event"])
    grid = _grid(rows)
    frames = []
    for tick in sorted(states):
        st = states[tick]
        before = dict(grid)
        for e in events.get(tick, []):
            if e.get("type") == "terrain_destroyed":
                grid[(int(e["i"]), int(e["j"]))] = (".", 0)
            elif e.get("type") == "terrain_damaged":
                key = (int(e["i"]), int(e["j"]))
                grid[key] = (grid[key][0], int(e["hp"]))
        frames.append(
            {
                "tick": tick,
                "tanks": [dict(t) for t in st.get("tanks") or []],
                "shells": [dict(s) for s in st.get("shells") or []],
                "bombs": [dict(b) for b in st.get("bombs") or []],
                "pickups": [dict(p) for p in st.get("pickups") or []],
                "events": [e for e in events.get(tick, []) if e.get("type") != "loadout"],
                "terrain": _terrain_delta(before, grid),
            }
        )
    desc = doc["descriptor"]
    return {
        "format": FORMAT,
        "source": "platform",
        "title": f"AGX Cool replay {desc['job_id'][:8]}",
        "job_id": desc["job_id"],
        "rules_version": desc.get("rules_version"),
        "size": int(meta["map"].get("width") or len(rows)),
        "map": rows,
        "roster": [{"seat": int(r["seat"]), "skill": r.get("skill"), "spawn_index": r.get("spawn_index")} for r in meta["roster"]],
        "result": desc.get("result") or {},
        "frames": frames,
    }


# --- simulator frames ----------------------------------------------------


class Recorder:
    """Turns a ``Match`` into viewer frames, with shell ids and public-style events."""

    def __init__(self, match: Match) -> None:
        self.m = match
        self.next_id = 1
        self.grid = _grid(match.map_rows(), match.hp_grid)
        self.shells: dict[int, tuple] = {}
        self.bombs: set[int] = set()
        self.was = {t.seat: (t.alive, t.skill_cd, t.lives) for t in match.tanks}
        self.pickups = [(p.kind, p.ux / CELL_UNITS, p.uy / CELL_UNITS) for p in match.pickups if p.alive]

    def _sid(self, obj) -> int:
        """A shell's or bomb's id, from one counter as on the platform."""
        sid = getattr(obj, "viewer_id", None)
        if sid is None:
            sid = self.next_id
            self.next_id += 1
            obj.viewer_id = sid
        return sid

    def tank(self, t) -> dict:
        m = self.m
        out = {
            "seat": t.seat,
            "x": t.ux / CELL_UNITS,
            "y": t.uy / CELL_UNITS,
            "hull": t.hull,
            "turret": t.turret,
            "hp": t.hp,
            "ammo": t.ammo,
            "fire_cd": t.fire_cd,
            "skill_cd": t.skill_cd,
            "reload": t.reload,
            "alive": t.alive,
            "lives": t.lives,
            "score": t.score(),
            "kills": t.kills,
            "deaths": t.deaths,
            "stars": t.stars,
            "moving": t.go_left > 0,
            "effects": m._effects(t),
        }
        if t.shield_hp:
            out["shield_hp"] = t.shield_hp
        if t.lives <= 0 and not t.alive:
            out["eliminated"] = True
        elif not t.alive and t.respawn_at is not None:
            out["respawn_in"] = t.respawn_at - m.tick
        return out

    def frame(self, tank_events: dict[int, list] | None = None, fed: list | None = None) -> dict:
        """The match after its last tick, with that tick's events in the replay's shapes.

        ``fed`` lists shells put in from a replay this tick, as ``(shell,
        origin x/y, dir)`` like ``Match.fired``.
        """
        m = self.m
        events = []
        pos = {t.seat: (t.ux / CELL_UNITS, t.uy / CELL_UNITS) for t in m.tanks}
        tank_events = tank_events or {}
        for t in m.tanks:
            alive, skill_cd, lives = self.was[t.seat]
            if t.skill_cd > skill_cd and t.alive:
                events.append({"type": "skill", "seat": t.seat, "kind": t.skill})
        for s, (x, y), direc in list(m.fired) + list(fed or []):
            sid = self._sid(s)
            self.shells.setdefault(sid, (s.ux, s.uy, s.direc, s.bounces))
            events.append({"type": "shot", "seat": s.owner, "shell_id": sid, "x": x, "y": y, "dir": direc, "kind": s.kind})
        for b in m.bombs:
            if b.alive and self._sid(b) not in self.bombs:
                self.bombs.add(self._sid(b))
                events.append({"type": "bomb_placed", "seat": b.owner, "bomb_id": self._sid(b), "x": b.ux / CELL_UNITS, "y": b.uy / CELL_UNITS})
        for s, (x, y) in m.ricochets:
            events.append({"type": "ricochet", "shell_id": self._sid(s), "x": x, "y": y, "dir": s.direc})
        if not m.platform:
            for s in m.shells:
                sid = self._sid(s)
                if s.alive and sid not in self.shells:
                    events.append({"type": "shot", "seat": s.owner, "shell_id": sid, "dir": s.direc, "kind": s.kind})
                elif s.alive and s.bounces > self.shells[sid][3]:
                    events.append({"type": "ricochet", "shell_id": sid, "x": s.ux / CELL_UNITS, "y": s.uy / CELL_UNITS, "dir": s.direc})
        ended = set()
        for group, (x, y) in m.clashes:
            ids = [self._sid(s) for s in group]
            ended.update(ids)
            events.append({"type": "clash", "shell_ids": ids, "x": x, "y": y})
        for s, (x, y), tile in m.blocked:
            if self._sid(s) not in ended:
                ended.add(self._sid(s))
                events.append({"type": "blocked", "shell_id": self._sid(s), "x": x, "y": y, "tile": tile})
        for target, shooter, damage, absorbed, cause, at, source in m.hits:
            x, y = at if at is not None else pos[target]
            hit = {"type": "hit", "shooter": shooter, "target": target, "x": x, "y": y, "damage": damage, "source": cause}
            if source is not None:
                hit["id"] = self._sid(source)
                ended.add(hit["id"])
            events.append(hit)
            if absorbed:
                events.append({"type": "shield_block", "target": target, "x": pos[target][0], "y": pos[target][1], "absorbed": absorbed})
        now = {}
        for s in m.shells:
            if s.alive:
                now[self._sid(s)] = (s.ux, s.uy, s.direc, s.bounces)
        for sid, (ux, uy, direc, _) in self.shells.items():
            if sid not in now and sid not in ended:
                # The v8.2 engine logs no outcomes: the shell's last cell.
                events.append({"type": "shell_end", "shell_id": sid, "x": ux / CELL_UNITS, "y": uy / CELL_UNITS, "dir": direc})
        self.shells = now
        for bomb, cells in m.explosions:
            self.bombs.discard(self._sid(bomb))
            events.append({"type": "explosion", "owner": bomb.owner, "bomb_id": self._sid(bomb), "x": bomb.ux / CELL_UNITS, "y": bomb.uy / CELL_UNITS, "cells": [list(c) for c in cells]})
        left = [(p.kind, p.ux / CELL_UNITS, p.uy / CELL_UNITS) for p in m.pickups if p.alive]
        killers: dict[int, list[int]] = {}
        for seat, evs in sorted(tank_events.items()):
            for e in evs:
                if e[0] == "kill":
                    killers.setdefault(e[1], []).append(seat)
        for seat, evs in sorted(tank_events.items()):
            for e in evs:
                if e[0] == "rejected":
                    events.append({"type": "rejected", "seat": seat, "command": e[1], "reason": e[2]})
                elif e[0] == "pickup":
                    gone = [p for p in self.pickups if p[0] == e[1] and p not in left]
                    x, y = min(gone, key=lambda p: abs(p[1] - pos[seat][0]) + abs(p[2] - pos[seat][1]))[1:] if gone else pos[seat]
                    events.append({"type": "pickup", "seat": seat, "kind": e[1], "x": x, "y": y})
                elif e[0] == "died":
                    who = sorted(killers.get(seat, []))
                    events.append({"type": "kill", "killer": who[0] if who else None, "killers": who, "victim": seat, "x": pos[seat][0], "y": pos[seat][1]})
        for t in m.tanks:
            alive, skill_cd, lives = self.was[t.seat]
            if t.alive and not alive:
                events.append({"type": "respawn", "seat": t.seat, "x": pos[t.seat][0], "y": pos[t.seat][1]})
            if t.lives <= 0 < lives:
                events.append({"type": "eliminated", "seat": t.seat})
        self.was = {t.seat: (t.alive, t.skill_cd, t.lives) for t in m.tanks}
        self.pickups = left
        before = self.grid
        self.grid = _grid(m.map_rows(), m.hp_grid)
        for x, y, tile, hp in _terrain_delta(before, self.grid):
            was = before.get((x, y), (tile, hp))[0]
            if tile == "." and was in ("b", "m"):
                events.append({"type": "terrain_destroyed", "i": x, "j": y, "tile": was})
            elif tile in ("b", "m"):
                events.append({"type": "terrain_damaged", "i": x, "j": y, "tile": tile, "hp": hp})
        return {
            "tick": m.tick,
            "tanks": [self.tank(t) for t in m.tanks],
            "shells": [
                {"id": self._sid(s), "owner": s.owner, "x": s.ux / CELL_UNITS, "y": s.uy / CELL_UNITS, "dir": s.direc, "kind": s.kind, "bounces": s.bounces}
                for s in m.shells
                if s.alive
            ],
            "bombs": [{"owner": b.owner, "x": b.ux / CELL_UNITS, "y": b.uy / CELL_UNITS, "fuse": b.fuse} for b in m.bombs if b.alive],
            "pickups": [{"kind": p.kind, "x": p.ux / CELL_UNITS, "y": p.uy / CELL_UNITS} for p in m.pickups if p.alive],
            "events": events,
            "terrain": _terrain_delta(before, self.grid),
        }


def _drain_events(m: Match, keep: dict[int, int]) -> dict[int, list]:
    """Tank events added since the last frame (observations consume them, so read by offset)."""
    out = {}
    for t in m.tanks:
        start = keep.get(t.seat, 0)
        if len(t.events) < start:
            start = 0
        if len(t.events) > start:
            out[t.seat] = [list(e) for e in t.events[start:]]
        keep[t.seat] = len(t.events)
    return out


class _Bridge:
    """Exported modules and frozen bots through ``frozen/bridge.js``, one slot per seat."""

    def __init__(self) -> None:
        self.proc = subprocess.Popen(["node", str(FROZEN / "bridge.js")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)

    def rpc(self, msg: dict) -> dict:
        assert self.proc.stdin and self.proc.stdout
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        return json.loads(self.proc.stdout.readline())

    def close(self) -> None:
        try:
            self.rpc({"op": "close"})
        except Exception:
            pass
        self.proc.wait(timeout=5)


def _policy_file(spec: str) -> Path | None:
    if spec in BOTS:
        return FROZEN / BOTS[spec]
    if spec.endswith(".js"):
        return Path(spec)
    return None


def from_sim(seed: int, policies: list[str], map_name: str = "platform", engine: str = "platform", ticks: int = MAX_TICKS, guard: bool = True) -> dict:
    """One simulator match. ``policies`` per seat: a frozen bot name, a ``.js`` module, ``random`` or ``wait``."""
    rng = random.Random(seed)
    shells = "platform" if engine == "platform" else None
    m = Match(seed=seed, map_name=map_name, max_ticks=ticks, reward_mode="rank" if shells else "default", shell_rules=shells, engine=engine)
    bridge = _Bridge() if any(_policy_file(p) for p in policies) else None
    try:
        for seat, spec in enumerate(policies):
            path = _policy_file(spec)
            if path is not None:
                res = bridge.rpc({"op": "load", "slot": str(seat), "file": str(path.resolve())})
                if not res.get("ok"):
                    raise SystemExit(f"seat {seat}: {spec} did not load: {res.get('error')}")
        rows0 = m.map_rows()
        rec = Recorder(m)
        offsets: dict[int, int] = {}
        frames = [rec.frame()]
        while not m.finished and m.tick < m.max_ticks:
            decisions = {}
            for seat in m.begin():
                obs = m.observation(seat)
                offsets[seat] = 0
                spec = policies[seat]
                if _policy_file(spec) is not None:
                    res = bridge.rpc({"op": "act", "slot": str(seat), "obs": {k: v for k, v in obs.items() if not k.startswith("_")}})
                    out = res.get("out") or {}
                    if obs.get("first") and out.get("loadout") in LOADOUTS:
                        m.tanks[seat].skill = out["loadout"]
                    decisions[seat] = sanitize_commands(out.get("commands"), obs)
                elif spec == "random":
                    legal = masks(obs)
                    move = rng.choice([i for i, ok in enumerate(legal["move"]) if ok])
                    aim = rng.randrange(8)
                    fire_mask = guarded_fire(obs, move, aim, legal["fire"]) if guard else legal["fire"]
                    fire = rng.choice([i for i, ok in enumerate(fire_mask) if ok])
                    util = rng.choice([i for i, ok in enumerate(legal["util"]) if ok])
                    decisions[seat] = commands_from_heads(obs, move, aim, fire, util, legal=dict(legal, fire=fire_mask))
                else:
                    decisions[seat] = [{"type": "wait"}]
            m.finish(decisions)
            frames.append(rec.frame(_drain_events(m, offsets)))
    finally:
        if bridge is not None:
            bridge.close()
    return {
        "format": FORMAT,
        "source": "sim",
        "title": f"simulator seed {seed} ({engine}, map {map_name}) {'/'.join(policies)}",
        "seed": seed,
        "engine": engine,
        "size": m.size,
        "map": rows0,
        "roster": [{"seat": t.seat, "skill": t.skill, "policy": policies[t.seat], "spawn_index": m.spawn_of(t.seat)} for t in m.tanks],
        "result": {"scores": [t.score() for t in m.tanks], "places": [int(p) + 1 for p in m.places()]},
        "frames": frames,
    }


# --- shadow: the simulator replaying a platform match --------------------


def _shell_key(s) -> tuple:
    if isinstance(s, dict):
        return (int(float(s["x"]) // 1), int(float(s["y"]) // 1), int(s["dir"]), int(s["owner"]), int(s.get("bounces") or 0))
    return (s.ux // CELL_UNITS, s.uy // CELL_UNITS, s.direc, s.owner, s.bounces)


def _ours(t) -> dict:
    out = {"alive": t.alive, "lives": t.lives, "score": t.score()}
    if t.alive:
        out |= {"x": t.ux / CELL_UNITS, "y": t.uy / CELL_UNITS, "hull": t.hull, "turret": t.turret, "hp": t.hp, "ammo": t.ammo}
    return out


def _theirs(tk: dict) -> dict:
    keys = ("alive", "lives", "score") + (("x", "y", "hull", "turret", "hp", "ammo") if tk.get("alive") else ())
    return {k: tk.get(k) for k in keys}


def _differs(a, b) -> bool:
    if isinstance(a, (int, float)) and not isinstance(a, bool) and isinstance(b, (int, float)) and not isinstance(b, bool):
        return abs(float(a) - float(b)) > 1e-3
    return a != b


def _bomb_key(b) -> tuple:
    if isinstance(b, dict):
        return (int(float(b["x"]) // 1), int(float(b["y"]) // 1), int(b["owner"]), int(b["fuse"]))
    return (b.ux // CELL_UNITS, b.uy // CELL_UNITS, b.owner, b.fuse)


def _force(m: Match, tk: dict, prev: dict | None) -> None:
    """A seat the replay drives: its whole state from the platform's frame."""
    t = m.tanks[int(tk["seat"])]
    place(m, tk, prev)
    t.lives = int(tk.get("lives") or 0)
    t.kills = int(tk.get("kills") or 0)
    t.deaths = int(tk.get("deaths") or 0)
    t.stars = int(tk.get("stars") or 0)
    t.respawn_at = None
    ef = tk.get("effects") or {}
    for name in ("shield", "cloak", "boost", "spawn_guard", "pierce"):
        setattr(t, name, int(ef.get(name) or 0))
    t.shield_hp = int(tk.get("shield_hp") or 0)
    t.events = []


def shadow(replay_path, training_path=None, free: bool = False) -> dict:
    """The simulator playing a platform match, seat by seat as described in the module docstring."""
    replay_path = Path(replay_path)
    if training_path is None:
        stem = str(replay_path)[: -len("_replay.json.gz" if replay_path.suffix == ".gz" else "_replay.json")]
        found = [Path(stem + "_training" + ext) for ext in (".jsonl", ".jsonl.gz")]
        training_path = next((p for p in found if p.exists()), None)
    if training_path is None:
        raise SystemExit(f"{replay_path}: no training.jsonl next to it; the shadow needs the traced seat's commands")
    rep = load_replay(replay_path)
    tr = load_training(training_path)
    seat = tr["seat"]
    states, events = rep["states"], rep["events"]
    last = max(states)
    roster = rep["roster"]
    m = Match(seed=0, reward_mode="rank", engine="platform", map_rows=rep["tiles"], max_ticks=last, loadouts=[roster[s].get("skill") or "shield" for s in range(4)])
    m.spawn_shift = (int(roster[0]["spawn_index"]) - 0) % 4
    for tk in states[0]["tanks"]:
        _force(m, tk, None)
    plans = {int(r["observation"]["tick"]): ((r.get("applied_action") or {}).get("commands") or []) for r in tr["rows"]}
    rec = Recorder(m)
    rec.next_id = 1_000_000
    first = rec.frame()
    first["tanks"] = [dict(tk) for tk in states[0]["tanks"]]
    frames = [first]
    offsets: dict[int, int] = {}
    totals = {"frames": 0, "diff_frames": 0, "calls": 0, "call_mismatch": 0}
    me = m.tanks[seat]
    now: dict = {}
    execute = m._execute

    def execute_then_place_rivals() -> None:
        # The replay has no rival commands, so a rival's move or skill that
        # starts this tick is taken from its frame before the shells fly.
        execute()
        for tk in now["tanks"]:
            t = m.tanks[int(tk["seat"])]
            if t.seat != seat and t.alive and tk.get("alive"):
                t.ux, t.uy = round(float(tk["x"]) * CELL_UNITS), round(float(tk["y"]) * CELL_UNITS)
                t.hull, t.turret = int(tk["hull"]), int(tk["turret"])
        for e in now["events"]:
            if e.get("type") == "skill" and e.get("seat") is not None and int(e["seat"]) != seat and e.get("kind") in SKILL_CD:
                t = m.tanks[int(e["seat"])]
                t.skill = e["kind"]
                m._skill_platform(t)

    m._execute = execute_then_place_rivals
    for T in range(1, last + 1):
        if T not in states or T - 1 not in states:
            break
        now["tanks"], now["events"] = states[T]["tanks"], events.get(T, [])
        acting = m.begin()
        prev2 = states.get(T - 2, {}).get("tanks") or [None] * 4
        for tk in states[T - 1]["tanks"]:
            if int(tk["seat"]) != seat:
                _force(m, tk, prev2[int(tk["seat"])])
                offsets[int(tk["seat"])] = 0
                nxt = states[T]["tanks"][int(tk["seat"])]
                if tk.get("alive") and nxt.get("alive") and not tk.get("moving") and (nxt["x"], nxt["y"]) != (tk["x"], tk["y"]):
                    rival = m.tanks[int(tk["seat"])]
                    rival.hull = int(nxt["hull"])
                    rival.queue = [{"type": "go"}]
        m.pickups = [Pickup(p["kind"], round(float(p["x"]) * CELL_UNITS), round(float(p["y"]) * CELL_UNITS)) for p in states[T - 1].get("pickups") or []]
        fed = []
        for e in events.get(T, []):
            owner = e.get("seat")
            if owner is None or int(owner) == seat:
                continue
            if e["type"] == "shot":
                cx, cy = int(float(e["x"])), int(float(e["y"]))
                shell = Shell(ux=cx * CELL_UNITS + CELL_UNITS // 2, uy=cy * CELL_UNITS + CELL_UNITS // 2, direc=int(e["dir"]), owner=int(owner), kind=e.get("kind") or "std")
                shell.fresh = False
                shell.viewer_id = e.get("shell_id")
                m.shells.append(shell)
                fed.append((shell, (cx + 0.5, cy + 0.5), int(e["dir"])))
            elif e["type"] == "bomb_placed":
                bomb = Bomb(round(float(e["x"]) * CELL_UNITS), round(float(e["y"]) * CELL_UNITS), BOMB_FUSE, int(owner))
                bomb.viewer_id = e.get("bomb_id")
                m.bombs.append(bomb)
        diff = []
        if seat in acting:
            totals["calls"] += 1
            if T not in plans:
                totals["call_mismatch"] += 1
                diff.append(f"call: the simulator calls seat {seat} at {T}, the platform did not")
            me.queue = [dict(c) for c in plans.get(T, [])]
        elif T in plans and me.alive:
            totals["call_mismatch"] += 1
            diff.append(f"call: the platform called seat {seat} at {T}, the simulator did not")
            if not me.queue:
                me.queue = [dict(c) for c in plans[T]]
                me.last_call = T
        m.finish({})
        for tk in states[T]["tanks"]:
            rival = m.tanks[int(tk["seat"])]
            if rival.seat != seat and tk.get("alive") and not rival.alive and not states[T - 1]["tanks"][rival.seat].get("alive"):
                # A respawn the replay drives; the next tick forces the same state.
                _force(m, tk, states[T - 1]["tanks"][rival.seat])
        ours_now = [e for e in events.get(T, []) if e.get("seat") == seat]
        # Our shells and bombs take the platform's ids when the platform made them this tick too.
        for s, ident in zip([s for s, _, _ in m.fired if s.owner == seat], [e.get("shell_id") for e in ours_now if e["type"] == "shot"]):
            s.viewer_id = ident
        for b, ident in zip([b for b in m.bombs if b.owner == seat and getattr(b, "viewer_id", None) is None], [e.get("bomb_id") for e in ours_now if e["type"] == "bomb_placed"]):
            b.viewer_id = ident
        frame = rec.frame(_drain_events(m, offsets), fed)
        want = states[T]
        ours, theirs = _ours(me), _theirs(want["tanks"][seat])
        for k in sorted(set(ours) | set(theirs)):
            a, b = ours.get(k), theirs.get(k)
            if _differs(a, b):
                diff.append(f"seat {seat} {k}: sim {a} platform {b}")
        sim_shells = sorted(_shell_key(s) for s in m.shells if s.alive)
        plat_shells = sorted(_shell_key(s) for s in want.get("shells") or [])
        if sim_shells != plat_shells:
            diff.append(f"shells: sim {sim_shells} platform {plat_shells}")
        sim_bombs = sorted(_bomb_key(b) for b in m.bombs if b.alive)
        plat_bombs = sorted(_bomb_key(b) for b in want.get("bombs") or [])
        if sim_bombs != plat_bombs:
            diff.append(f"bombs: sim {sim_bombs} platform {plat_bombs}")
        plat_rows = _rows_after(rep, T)
        if m.map_rows() != plat_rows:
            cells = [(x, y) for y in range(len(plat_rows)) for x in range(len(plat_rows)) if plat_rows[y][x] != m.tiles[y][x]]
            diff.append(f"terrain: {cells}")
        frame["tanks"] = [rec.tank(me) if tk["seat"] == seat else dict(tk, forced=True) for tk in want["tanks"]]
        frame["diff"] = diff
        frames.append(frame)
        totals["frames"] += 1
        totals["diff_frames"] += bool(diff)
        if diff and not free:
            _resync(m, rep, T, seat)
            rec.grid = _grid(m.map_rows(), m.hp_grid)
    return {
        "format": FORMAT,
        "source": "shadow",
        "title": f"simulator shadow of {rep['job_id'][:8]} (seat {seat} from training.jsonl{', free-running' if free else ''})",
        "job_id": rep["job_id"],
        "seat": seat,
        "free": free,
        "size": len(rep["tiles"]),
        "map": list(rep["tiles"]),
        "roster": [{"seat": s, "skill": roster[s].get("skill"), "spawn_index": roster[s].get("spawn_index")} for s in range(4)],
        "result": {"scores": [t.score() for t in m.tanks], "totals": totals},
        "frames": frames,
    }


def _rows_after(rep: dict, tick: int) -> list[str]:
    tiles = [list(r) for r in rep["tiles"]]
    for t, i, j in rep["destroyed"]:
        if t > tick:
            break
        tiles[j][i] = "."
    return ["".join(r) for r in tiles]


def _resync(m: Match, rep: dict, T: int, seat: int) -> None:
    """Put the simulator back on the platform's state after tick ``T`` (our seat keeps its queue and call clock)."""
    state = rep["states"][T]
    me = m.tanks[seat]
    keep = {name: getattr(me, name) for name in ("queue", "last_call", "respawn_at", "shield", "cloak", "boost", "spawn_guard", "pierce", "shield_hp", "events")}
    was_alive = me.alive
    tk = state["tanks"][seat]
    _force(m, tk, (rep["states"].get(T - 1) or {}).get("tanks", [None] * 4)[seat])
    for name, value in keep.items():
        setattr(me, name, value)
    if me.alive:
        me.respawn_at = None
    elif was_alive and me.lives > 0:
        me.respawn_at = T + max(1, int(tk.get("respawn_in") or 1))
    m.shells = []
    for s in state.get("shells") or []:
        shell = Shell(ux=round(float(s["x"]) * CELL_UNITS), uy=round(float(s["y"]) * CELL_UNITS), direc=int(s["dir"]), owner=int(s["owner"]), kind=s.get("kind") or "std", bounces=int(s.get("bounces") or 0))
        shell.fresh = False
        m.shells.append(shell)
    rows = _rows_after(rep, T)
    hp = {}
    for t, es in rep["events"].items():
        if t > T:
            continue
        for e in es:
            if e.get("type") == "terrain_damaged":
                hp[(int(e["i"]), int(e["j"]))] = int(e["hp"])
    m.tiles = [list(r) for r in rows]
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            m.hp_grid[y][x] = hp.get((x, y), {"b": 2, "m": 1}.get(ch, 0)) if ch in ("b", "m") else 0
    m.terrain_version += 1


# --- files ---------------------------------------------------------------


def write(doc: dict, name: str, out_dir: Path = DATA) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{name}.json.gz"
    path.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode("utf-8"), 9))
    index_path = out_dir / "index.json"
    index = json.loads(index_path.read_text()) if index_path.exists() else {"traces": []}
    entry = {"file": path.name, "title": doc["title"], "source": doc["source"], "job_id": doc.get("job_id"), "frames": len(doc["frames"])}
    if doc["source"] == "shadow":
        entry["totals"] = doc["result"]["totals"]
    index["traces"] = [e for e in index["traces"] if e["file"] != path.name] + [entry]
    index_path.write_text(json.dumps(index, indent=1) + "\n")
    return path


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="mode", required=True)
    for mode in ("replay", "shadow", "pair"):
        q = sub.add_parser(mode)
        q.add_argument("replay", type=Path)
        q.add_argument("--training", type=Path, default=None)
        q.add_argument("--free", action="store_true", help="shadow: let the simulator drift instead of resyncing on a difference")
        q.add_argument("--out", type=Path, default=DATA)
        q.add_argument("--name", default=None)
    q = sub.add_parser("sim")
    q.add_argument("--seed", type=int, default=7)
    q.add_argument("--policy", default="v6,v5,hunter,edge", help="four comma-separated seats: edge, hunter, v5, v6, a .js module, random, wait")
    q.add_argument("--map", default="platform")
    q.add_argument("--engine", default="platform")
    q.add_argument("--ticks", type=int, default=MAX_TICKS)
    q.add_argument("--out", type=Path, default=DATA)
    q.add_argument("--name", default=None)
    args = p.parse_args(argv)
    written = []
    if args.mode == "sim":
        policies = args.policy.split(",")
        if len(policies) != 4:
            raise SystemExit("--policy needs four seats")
        doc = from_sim(args.seed, policies, args.map, args.engine, args.ticks)
        written.append(write(doc, args.name or f"sim_{args.engine}_{args.map}_s{args.seed}", args.out))
    else:
        rep = load_replay(args.replay)
        job = rep["job_id"][:8]
        if args.mode in ("replay", "pair"):
            written.append(write(from_replay(args.replay), args.name or f"{job}_platform", args.out))
        if args.mode in ("shadow", "pair"):
            doc = shadow(args.replay, args.training, args.free)
            written.append(write(doc, (args.name + "_sim") if args.name and args.mode == "pair" else args.name or f"{job}_shadow{'_free' if args.free else ''}", args.out))
            print(f"shadow totals {doc['result']['totals']}")
    for path in written:
        print(path)
    print(f"view: python3 -m http.server -d {VIEWER} 8000  ->  http://localhost:8000/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
