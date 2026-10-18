"""Check the simulator's platform shell rules against an agx.cool replay.

    python3 -m tank.v8.replay_check docs/tank/traces

A replay (``GET /api/v1/jobs/{id}/replay.json``) carries the authority
state every tick: every shell with its cell center, heading, ``bounces``
and ``kind``, plus ``shot``, ``ricochet``, ``blocked`` (with the tile, or
``bounce_limit``), ``terrain_damaged`` / ``terrain_destroyed``, ``clash``
and ``hit`` events. Each shell tick is replayed through ``ricochet.step``
on the replay's own map, with the simulator's pierce break-through, and
compared with what the platform did next.
"""

from __future__ import annotations

import argparse
import gzip
import json
import math
import sys
from collections import Counter
from pathlib import Path

from tank.v8 import ricochet
from tank.v8.constants import HEAD8, PIERCE_DAMAGE, SHELL_RANGE

BREAKABLE = ("b", "m")
TILE_HP = {"b": 2, "m": 1}


def read_trace(path) -> str:
    """A trace file's text; ``.gz`` files are gunzipped."""
    path = Path(path)
    if path.suffix == ".gz":
        return gzip.decompress(path.read_bytes()).decode("utf-8")
    return path.read_text()


def replay_files(paths) -> list[Path]:
    """Replay files, and every ``*_replay.json[.gz]`` under directories."""
    out: list[Path] = []
    for p in map(Path, paths):
        if p.is_dir():
            out.extend(sorted(q for q in p.rglob("*_replay.json*") if q.name.endswith(("_replay.json", "_replay.json.gz"))))
        else:
            out.append(p)
    return out


def load(path) -> dict:
    """Map, per-tick states and events, and the job result of one replay."""
    doc = json.loads(read_trace(path))
    meta = doc["streams"]["public_static"][0]["replay"]
    states: dict[int, dict] = {}
    for frame in doc["streams"]["public_frames"]:
        states.setdefault(int(frame["source_tick"]), frame["state"])
    return {
        "job_id": doc["descriptor"]["job_id"],
        "rules_version": doc["descriptor"].get("rules_version"),
        "simulation_version": doc["descriptor"].get("simulation_version"),
        "result": doc["descriptor"].get("result") or {},
        "tiles": list(meta["map"]["tiles"]),
        "states": states,
    }


def _cell(x: float, y: float) -> tuple[int, int]:
    return int(math.floor(x)), int(math.floor(y))


def _shells(state: dict) -> dict[int, dict]:
    return {int(s["id"]): s for s in state.get("shells") or []}


def _events(state: dict, kind: str) -> list[dict]:
    return [e for e in state.get("events") or [] if e.get("type") == kind]


def predict(rows, cell, direc: int, bounces: int, kind: str, pierced: bool):
    """The simulator's platform step: ``ricochet.step`` plus one pierce break-through."""
    x, y, d, b, outcome, struck = ricochet.step(rows, cell[0], cell[1], direc, bounces)
    if outcome == ricochet.STOP and struck is not None:
        tile = ricochet.tile_of(rows, *struck)
        if kind == "pierce" and not pierced and tile in BREAKABLE:
            return {"outcome": "pierce", "cell": struck, "dir": direc, "bounces": bounces, "struck": struck, "tile": tile}
        return {"outcome": "stop", "struck": struck, "tile": tile}
    if outcome == ricochet.STOP:
        sides = ricochet.squeeze_sides(rows, cell[0], cell[1], direc)
        if kind == "pierce" and not pierced and sides:
            dx, dy = HEAD8[direc]
            return {"outcome": "pierce_squeeze", "cell": (cell[0] + dx, cell[1] + dy), "dir": direc, "bounces": bounces, "sides": sides}
        return {"outcome": "stop", "struck": None, "tile": None}
    return {"outcome": outcome, "cell": (x, y), "dir": d, "bounces": b}


def side_tiles(rows, cell, direc: int) -> tuple[str, str, str]:
    """Tiles A (diagonal ahead), X and Y for a shell at ``cell`` heading ``direc``."""
    dx, dy = HEAD8[direc]
    x, y = cell
    return (
        ricochet.tile_of(rows, x + dx, y + dy),
        ricochet.tile_of(rows, x + dx, y) if dx and dy else "",
        ricochet.tile_of(rows, x, y + dy) if dx and dy else "",
    )


def _hp(hp: dict, cell, tile) -> int:
    return hp.get(tuple(cell), TILE_HP.get(tile, 0))


def _terrain(pending: dict, cell, tile, damage: int, sid: int) -> None:
    """Add ``damage`` to the struck tile. Two shells on one block in one tick sum."""
    entry = pending.setdefault(tuple(cell), {"tile": tile, "damage": 0, "shells": []})
    entry["damage"] += damage
    entry["shells"].append(sid)


def _settle(c: Counter, mismatches: list, state: dict, hp: dict, pending: dict, t: int) -> None:
    """Each struck tile's terrain event this tick against the summed damage."""
    for cell, entry in pending.items():
        tile, damage = entry["tile"], entry["damage"]
        left = max(0, _hp(hp, cell, tile) - damage)
        seen = [e for e in state.get("events") or [] if e.get("type", "").startswith("terrain_") and (e.get("i"), e.get("j")) == cell]
        want = ("terrain_destroyed", None) if left == 0 else ("terrain_damaged", left)
        got = [(e["type"], e.get("hp")) for e in seen]
        ok = got == [want]
        c[f"terrain_{'match' if ok else 'mismatch'}_damage{damage}"] += 1
        if len(entry["shells"]) > 1:
            c["terrain_same_tick_shells"] += 1
        if not ok:
            mismatches.append({"tick": t, "shells": entry["shells"], "why": "terrain", "cell": cell, "tile": tile, "damage": damage, "want": want, "got": got})


def check(replay: dict) -> dict:
    """Every shell tick of one replay against the simulator step."""
    states = replay["states"]
    rows = [list(r) for r in replay["tiles"]]
    ticks = sorted(states)
    c: Counter = Counter()
    mismatches: list[dict] = []
    ricochets: list[dict] = []
    self_hits: list[dict] = []
    pierced: set[int] = set()
    shots: dict[int, dict] = {}
    hp: dict[tuple[int, int], int] = {}
    born: dict[int, int] = {}
    prev: dict[int, dict] = {}
    for t in ticks:
        state = states[t]
        now = _shells(state)
        view = ["".join(r) for r in rows]
        pending: dict = {}
        ended = {}
        for kind in ("blocked", "clash", "hit"):
            for e in _events(state, kind):
                ids = e.get("shell_ids") or [e.get("shell_id", e.get("id"))]
                for sid in ids:
                    if sid is not None:
                        ended.setdefault(int(sid), (kind, e))
        rics = {int(e["shell_id"]): e for e in _events(state, "ricochet")}
        owners = {sid: s["owner"] for sid, s in prev.items()}
        owners.update({int(e["shell_id"]): e["seat"] for e in _events(state, "shot")})
        for e in _events(state, "clash"):
            pair = {owners.get(int(sid)) for sid in e.get("shell_ids") or []}
            c["clash_events_same_owner" if len(pair) == 1 else "clash_events_rival_owners"] += 1
        starts = []
        for sid, s in prev.items():
            starts.append((sid, _cell(s["x"], s["y"]), int(s["dir"]), int(s["bounces"]), s["kind"], False))
        for e in _events(state, "shot"):
            sid = int(e["shell_id"])
            born[sid] = t
            starts.append((sid, _cell(e["x"], e["y"]), int(e["dir"]), 0, e.get("kind") or "std", True))
            shots[sid] = {"tick": t, "seat": e["seat"], "cell": _cell(e["x"], e["y"]), "dir": int(e["dir"]), "kind": e.get("kind") or "std", "rows": view, "outcome": None}
        for sid, cell, direc, bounces, kind, fresh in starts:
            straight = not (HEAD8[direc][0] and HEAD8[direc][1])
            want = predict(view, cell, direc, bounces, kind, sid in pierced)
            got = now.get(sid)
            end = ended.get(sid)
            tiles = side_tiles(view, cell, direc)
            if sid in rics:
                ricochets.append({"tick": t, "shell": sid, "kind": kind, "straight": straight, "A_X_Y": tiles, "bounces_before": bounces})
                c["ricochet"] += 1
                c["ricochet_straight"] += straight
                c["ricochet_steel_among_AXY"] += "s" in tiles
                c["ricochet_pierce"] += kind == "pierce"
            shot = shots.get(sid)
            if shot is not None and end is not None:
                if end[0] == "hit":
                    shot["outcome"] = "self" if end[1].get("shooter") == end[1].get("target") else "rival"
                elif end[0] == "clash":
                    shot["outcome"] = "clash"
                else:
                    tile = end[1].get("tile")
                    shot["outcome"] = {"s": "steel_dud" if fresh and straight else "steel", "b": "brick", "m": "mound"}.get(tile, tile)
            elif shot is not None and got is None:
                shot["outcome"] = "range"
            if end and end[0] == "hit":
                e = end[1]
                c["hit"] += 1
                c[f"hit_{kind}_damage{e.get('damage')}"] += 1
                target = next((k for k in state.get("tanks") or [] if k.get("seat") == e.get("target")), None)
                if target is not None and want["outcome"] != "stop":
                    c["hit_in_shell_cell" if _cell(target["x"], target["y"]) in (tuple(want["cell"]), cell) else "hit_elsewhere"] += 1
                if e.get("shooter") == e.get("target"):
                    self_hits.append({"tick": t, "seat": e.get("target"), "shell": sid, "bounces_before": bounces, "bounced_this_tick": sid in rics, "fired_this_tick": fresh})
                continue
            if end and end[0] == "clash":
                c["clash"] += 1
                continue
            if got is None and end is None:
                c["vanished"] += 1
                flown = t - born.get(sid, t)
                if want["outcome"] == "stop" or flown >= SHELL_RANGE:
                    c["vanished_expected"] += 1
                else:
                    mismatches.append({"tick": t, "shell": sid, "why": "vanished", "flown": flown, "want": want})
                continue
            if end and end[0] == "blocked":
                tile = end[1].get("tile")
                c[f"blocked_{tile}_{'straight' if straight else 'diagonal'}"] += 1
                if kind == "pierce":
                    c[f"pierce_blocked_{tile}"] += 1
                if tile == "bounce_limit":
                    ok = want["outcome"] == "stop" and bounces >= 2
                elif want["outcome"] == "stop":
                    ok = want["tile"] == tile or (want["tile"] is None and tile in BREAKABLE)
                else:
                    ok = False
                c["blocked_match" if ok else "blocked_mismatch"] += 1
                if not ok:
                    mismatches.append({"tick": t, "shell": sid, "why": "blocked", "tile": tile, "kind": kind, "want": want, "A_X_Y": tiles})
                elif tile in BREAKABLE and want.get("struck") is not None:
                    _terrain(pending, want["struck"], tile, 1, sid)
                elif tile in BREAKABLE:
                    sides = ricochet.squeeze_sides(view, cell[0], cell[1], direc)
                    c["squeeze" if sides else "squeeze_mismatch"] += 1
                    for side in sides:
                        _terrain(pending, side, ricochet.tile_of(view, *side), 1, sid)
                continue
            if got is None:
                continue
            obs = {"cell": _cell(got["x"], got["y"]), "dir": int(got["dir"]), "bounces": int(got["bounces"])}
            if want["outcome"] == "pierce":
                pierced.add(sid)
                c["pierce_through"] += 1
                sx, sy = want["struck"]
                c[f"pierce_through_{want['tile']}_hp{_hp(hp, (sx, sy), want['tile'])}"] += 1
                _terrain(pending, (sx, sy), want["tile"], PIERCE_DAMAGE, sid)
            if want["outcome"] == "pierce_squeeze":
                pierced.add(sid)
                c["pierce_squeeze"] += 1
                for side in want["sides"]:
                    _terrain(pending, side, ricochet.tile_of(view, *side), PIERCE_DAMAGE, sid)
            if want["outcome"] == "stop":
                ok = False
            else:
                ok = (tuple(want["cell"]), want["dir"], want["bounces"]) == (obs["cell"], obs["dir"], obs["bounces"])
            c["step_match" if ok else "step_mismatch"] += 1
            if not ok:
                mismatches.append({"tick": t, "shell": sid, "why": "step", "kind": kind, "from": cell, "dir": direc, "bounces": bounces, "want": want, "got": obs, "A_X_Y": tiles})
        _settle(c, mismatches, state, hp, pending, t)
        for e in _events(state, "terrain_destroyed"):
            key = (int(e["i"]), int(e["j"]))
            c[f"terrain_destroyed_{e.get('tile')}_from_hp{_hp(hp, key, e.get('tile'))}"] += 1
            rows[key[1]][key[0]] = "."
            hp[key] = 0
        for e in _events(state, "terrain_damaged"):
            hp[(int(e["i"]), int(e["j"]))] = int(e["hp"])
            c[f"terrain_damaged_{e.get('tile')}_to_hp{e.get('hp')}"] += 1
        prev = now
    seats: dict[int, Counter] = {}
    for sid, shot in shots.items():
        seat = seats.setdefault(int(shot["seat"]), Counter())
        seat["shots"] += 1
        seat[shot["outcome"] or "in_flight"] += 1
        # The guard's footprint, from the replay: the cell fired from and the
        # cells the shooter holds over the next two ticks.
        foot = {shot["cell"]}
        for k in range(3):
            tank = next((x for x in (states.get(shot["tick"] + k) or {}).get("tanks") or [] if x.get("seat") == shot["seat"]), None)
            if tank is not None:
                foot.add(_cell(tank["x"], tank["y"]))
        guarded = ricochet.fire_hazard(shot["rows"], shot["cell"], shot["dir"], sorted(foot), pierce=shot["kind"] == "pierce")
        seat["guard_masks"] += guarded
        if shot["outcome"] in ("self", "rival"):
            seat[f"{shot['outcome']}_masked_by_guard"] += guarded
    return {
        "job_id": replay["job_id"],
        "rules_version": replay["rules_version"],
        "simulation_version": replay["simulation_version"],
        "result": {k: replay["result"].get(k) for k in ("calls", "faults", "forfeits", "ranks", "reason", "runner_version", "steps")},
        "counts": dict(sorted(c.items())),
        "seats": {k: dict(sorted(v.items())) for k, v in sorted(seats.items())},
        "ricochets": ricochets,
        "self_hits": self_hits,
        "mismatches": mismatches,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("replays", nargs="+", type=Path, help="replay files or directories (searched recursively)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    bad = 0
    for path in replay_files(args.replays):
        out = check(load(path))
        bad += len(out["mismatches"])
        if args.json:
            print(json.dumps(out))
            continue
        print(f"{out['job_id']} ({out['rules_version']}, simulation {out['simulation_version']})")
        print(f"  result {out['result']}")
        for k, v in out["counts"].items():
            print(f"  {k} {v}")
        for seat, v in out["seats"].items():
            print(f"  seat {seat} shells {v}")
        print(f"  self_hits {len(out['self_hits'])}: {out['self_hits']}")
        for m in out["mismatches"]:
            print(f"  MISMATCH {m}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
