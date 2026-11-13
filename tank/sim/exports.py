"""Checks against official own-seat exports.

``tank.sim.parity`` replays whole matches. This repository's history also holds policy-input
exports of single seats without a public replay (2026-10-14 to 2026-11-09, ``rules_version``
rsi-tank-3.1). One seat's inputs cannot reproduce a match, because the other three seats'
packets are unknown, but they do pin down these things:

* the map and the spawn, from the seed alone;
* the observation format (schema, rounding, list order, cell conventions, event tuples);
* the seat's own mechanics, by a **solo replay**: the seat's recorded packets are run through
  the real parser and queue on the real map with the three rivals parked out of play. At every
  recorded call the simulator must be due at the same tick with the same own state (position,
  cell, hull, turret, ammunition, reload, cooldowns, skill, effects), the same rejection events,
  and the seat's own shells at the same half-cell with the same direction;
* the respawn cell (``respawns``): every recorded respawn against the search of section 13, with
  the cells the recording shows as occupied. This covers every export, with or without a replay;
* the strategy host (``policies``): where the export names a ``source_hash`` that is the hash of
  a strategy file in this repository, that file is given the recorded observations and must
  return the recorded packets, under Node and under QuickJS.

What a solo replay cannot know is what the other three seats did. Where the recording itself
shows that something outside the seat's control happened (a hit taken, a death, a respawn, a
cell blocked by a tank, a supply collected, a shield point lost, a map re-sent with terrain the
solo world did not change), the seat's state is copied from the recording and the comparison
goes on from there. A difference at a row without such evidence is counted as ``unexplained``.
A shell that only the solo world still has is removed and counted: officially it ended on a
rival or on a rival's shell, which is not something this check can confirm, so it tests where a
shell is while it exists and not when it ends.

    python3 -m tank.sim.exports --out sim_exports.json [--mutations] [--respawns] [--policies]
"""

from __future__ import annotations

import argparse
import glob
import gzip
import hashlib
import json
import os
import re
import subprocess
from collections import Counter
from fractions import Fraction

from . import corpus
from . import rules as R
from .arena import VARIANTS, Arena
from .corpus import ROOT
from .mapgen import generate, spawn_cells

# (date of the matches, commit that holds the files, directory, branch to fetch if the commit is
# absent, file-name pattern). Sets that also have replays are listed in corpus.SETS.
SOURCES = (
    ("2026-10-14", "100f1fbe0e091ef39cb12b9eb200a2f31bd3232b", "docs/tank/traces", "cursor/tank-h1-v2-more-traces-b03c", r"/2026-10-14_[0-9a-f]{8}-"),
    ("2026-10-14", "2b7a47403dff3e6059a4126febd8132c286ac048", "docs/tank/traces", "cursor/tank-h1-v2-trace-d2e4", r"/2026-10-14_[0-9a-f]{8}-"),
    ("2026-10-15", "58f50031a65566fc1381aec6416d2dacd43908c8", "docs/tank/traces", "cursor/overnight-2026-10-15-traces-5911", r"/2026-10-15_overnight_"),
    ("2026-11-06", "9d895dda54fe6283c7f3dd769c32af2b09a54d8d", "docs/tank/traces/2026-11-06_20hkt_weak", "main", ""),
    ("2026-11-07", "6380c17a6715b57dc4be6f184ea66461e94f5365", "docs/tank/traces/2026-11-07_22hkt_v9/raw", "cursor/tank-sc4-terrain-dig-8bfc", ""),
    ("2026-11-08", "3295901dcff329136bff81926465a2cb41e6ff20", "docs/tank/traces/2026-11-08_sc4_maps/raw", "cursor/tank-sc4-terrain-dig-8bfc", ""),
    ("2026-11-09", "8e112339e05e0f6a4c3b419c7ed213ad89f07a35", "docs/tank/traces/sc40_2026-11-09/live/training", "main", ""),
)  # fmt: skip

OWN = ("x", "y", "cell", "moving", "hull", "turret", "ammo", "fireCd", "reload", "skill", "skillCd", "effects",
       "shieldHp", "pierce")  # fmt: skip
OWN_BOMB = ("bombCd", "bombActive")
OUTSIDE = ("hit_taken", "died", "respawn", "pickup")
JOB = re.compile(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}")


class NoSupply:
    """Supplies come from the recording (every seat sees every pickup), not from the stream."""

    def star(self, arena, eligible):
        return None

    def crates(self, arena, kind):
        return None


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, check=True).stdout


def load(commit: str, path: str, pattern: str = "") -> list[tuple[str, bytes]]:
    try:
        names = git("ls-tree", "-r", "--name-only", commit, "--", path).decode().split()
    except subprocess.CalledProcessError:
        return []
    return [(n, git("show", f"{commit}:{n}")) for n in names if n.endswith("_training.jsonl") and re.search(pattern, n)]


def parse(blob: bytes) -> tuple[dict | None, list[dict]]:
    meta, rows = None, []
    for line in blob.splitlines():
        r = json.loads(line)
        if "observation" in r:
            rows.append(r)
        elif r.get("type") == "metadata":
            meta = r
    return meta, rows


def decimals(v: float) -> int:
    s = repr(float(v))
    return len(s.split(".")[1]) if "." in s and "e" not in s else 0


def own_pos(me: dict) -> tuple[float, float]:
    """The seat's position before rounding, built the way ``Tank.pos`` builds it.

    The shell list is sorted by squared distance from this value in double precision. With a
    tank a third of a cell into a move, two shells at exactly equal distance come out a few
    units in the last place apart, and the official order follows that (``shell_order``).
    """
    cx, cy = me["cell"]
    if not me["moving"]:
        return cx + 0.5, cy + 0.5
    dx, dy = R.HULL[me["hull"]]
    sx, sy = cx - dx, cy - dy  # own cell is the destination
    for p, total in ((1, 3), (2, 3), (1, 2)):
        x, y = sx + 0.5 + dx * (p / total), sy + 0.5 + dy * (p / total)
        if round(x, 4) == me["x"] and round(y, 4) == me["y"]:
            return x, y
    return me["x"], me["y"]


def shell_order() -> dict:
    """How the official shell list is ordered when two shells are at exactly the same distance.

    Positions are thirds or halves of a cell and shells sit on cell centres, so equality is
    decided in exact arithmetic. Three keys are tried on every such pair: the engine's
    (double precision, unrounded position), the same from the rounded position of the
    observation, and plain equality (the pair would then be in id order, which an export does
    not show).
    """
    tot: Counter = Counter()
    for _date, _name, blob in every_export():
        meta, rows = parse(blob)
        for r in rows:
            o = r["observation"]
            me, sh = o["me"], o["shells"]
            tot["observations"] += 1
            if len(sh) < 2:
                continue
            tot["observations_with_two_or_more_shells"] += 1
            x, y = own_pos(me)
            ex, ey = Fraction(round(x * 6), 6), Fraction(round(y * 6), 6)
            exact = [(Fraction(s[0]) - ex) ** 2 + (Fraction(s[1]) - ey) ** 2 for s in sh]
            unrounded = [(s[0] - x) ** 2 + (s[1] - y) ** 2 for s in sh]
            rounded = [(s[0] - me["x"]) ** 2 + (s[1] - me["y"]) ** 2 for s in sh]
            for i in range(len(sh) - 1):
                tot["adjacent_pairs"] += 1
                tot["pairs_out_of_order.exact"] += exact[i + 1] < exact[i]
                tot["pairs_out_of_order.double_unrounded"] += unrounded[i + 1] < unrounded[i]
                if exact[i] != exact[i + 1]:
                    continue
                tot["exact_ties"] += 1
                tot["exact_ties.own_tank_moving"] += bool(me["moving"])
                for name, d in (("double_unrounded", unrounded), ("double_rounded", rounded)):
                    tot[f"exact_ties.{name}." + ("agrees" if d[i] < d[i + 1] else "equal" if d[i] == d[i + 1] else "contradicts")] += 1
    return {"kind": "order of the official shell list at exactly equal distances", "totals": dict(sorted(tot.items()))}


def format_faults(o: dict) -> list[str]:
    """Format rules recovered from the 2026-10-16 corpus, tested on one observation."""
    bad = []
    me = o["me"]
    if set(o) - {"map"} != {"tick", "first", "size", "center", "me", "rivals", "board", "shells", "pickups", "bombs", "events"}:
        bad.append("keys")
    nums = [me["x"], me["y"]] + [v for r in o["rivals"] for v in (r["x"], r["y"])] + [v for s in o["shells"] for v in s[:2]]
    if any(decimals(v) > 4 for v in nums):
        bad.append("decimals")
    x, y = own_pos(me)
    d = [(s[0] - x) ** 2 + (s[1] - y) ** 2 for s in o["shells"]]
    if any(b < a for a, b in zip(d, d[1:])) or len(d) > R.OBS_SHELLS:
        bad.append("shell_order")
    if len(o["events"]) > R.OBS_EVENTS:
        bad.append("event_count")
    for r in o["rivals"]:
        # the nearest cell; a tank exactly on a cell boundary is skipped (either side is consistent here)
        if r["x"] != int(r["x"]) and r["y"] != int(r["y"]) and r["cell"] != [int(r["x"]), int(r["y"])]:
            bad.append("rival_cell")
    if me["moving"]:
        dx, dy = R.HULL[me["hull"]]
        sx, sy = me["cell"][0] - dx, me["cell"][1] - dy  # own cell is the destination
        f = (me["x"] - (sx + 0.5)) * dx + (me["y"] - (sy + 0.5)) * dy
        if not any(abs(f - k) < 2e-4 for k in (1 / 3, 2 / 3, 0.5, 1.0)):
            bad.append("own_cell")
    elif [int(me["x"]), int(me["y"])] != me["cell"]:
        bad.append("own_cell")
    for e in o["events"]:
        ok = (
            (e[0] == "rejected" and len(e) == 3 and e[2] in R.REJECT_REASONS)
            or (e[0] in ("hit_dealt", "hit_taken") and len(e) == 3 and e[1] in (0, 1, 2, 3) and e[2] >= 1)
            or (e[0] == "kill" and len(e) == 2 and e[1] in (0, 1, 2, 3))
            or (e[0] == "died" and len(e) == 2 and e[1] in (-1, 0, 1, 2, 3))
            or (e[0] == "pickup" and len(e) == 2 and e[1] in ("star", "ammo", "repair"))
            or (e[0] == "respawn" and len(e) == 3)
        )
        if not ok:
            bad.append("event:" + str(e[0]))
    return bad


def resync(a: Arena, seat: int, me: dict, state: dict) -> None:
    """Copy the seat's recorded state into the arena."""
    t = a.tanks[seat]
    t.alive, t.respawn_at, t.eliminated_tick = True, None, None
    t.lives, t.hp, t.kills, t.deaths, t.stars = me["lives"], me["hp"], me["kills"], me["deaths"], me["stars"]
    t.hull, t.turret = me["hull"], me["turret"]
    cx, cy = me["cell"]
    if me["moving"]:
        dx, dy = R.HULL[me["hull"]]
        t.tx, t.ty, t.cx, t.cy = cx, cy, cx - dx, cy - dy
        f = (me["x"] - (t.cx + 0.5)) * dx + (me["y"] - (t.cy + 0.5)) * dy
        t.total = R.BOOST_MOVE_TICKS if abs(f - 0.5) < 2e-4 else R.MOVE_TICKS
        t.progress = round(f * t.total)
        t.moving = True
    else:
        t.cx = t.tx = cx
        t.cy = t.ty = cy
        t.moving, t.progress = False, 0
    t.ammo, t.fire_cd, t.reload = me["ammo"], me["fireCd"], me["reload"]
    t.skill, t.skill_cd = me["skill"], me["skillCd"]
    t.effects, t.shield_hp = dict(me["effects"]), me["shieldHp"]
    t.bomb_cd = me["bombCd"]
    t.queue = []
    mine = [b for b in a.bombs if b[1] == seat]
    if me["bombActive"] != bool(mine):
        # the fuse of a bomb we did not see placed is unknown: leave the bomb fields out until it is gone
        a.bombs = [b for b in a.bombs if b[1] != seat]
        state["bomb_unknown"] = me["bombActive"]


def solo(meta: dict, rows: list[dict]) -> dict:
    seed, seat = meta["seed"], rows[0]["seat"]
    n = rows[0]["observation"]["size"]
    a = Arena(seed, n, supply=NoSupply(), record=True)
    a.external = {s for s in range(4) if s != seat}
    corners = [(0, 0), (n - 1, 0), (n - 1, n - 1), (0, n - 1)]
    for t in a.tanks:
        if t.seat != seat:  # parked inside the steel border: cannot be seen, hit, bombed or driven into
            t.cx = t.tx = corners[t.seat][0]
            t.cy = t.ty = corners[t.seat][1]
    me_t = a.tanks[seat]
    by_step = {r["step"]: r for r in rows}
    c: Counter = Counter()
    examples: list[dict] = []
    state = {"bomb_unknown": False, "rivals": []}
    synced, late, untracked, log_pos = True, False, 0, 0
    for tick in range(1, rows[-1]["step"] + 1):
        due = a.begin()
        row = by_step.get(tick)
        packets = {}
        sim_pickups = [e for _, e in a.log[log_pos:] if e["type"] == "pickup" and e.get("seat") == seat]
        log_pos = len(a.log)
        if row is None:
            if seat in due:
                # the recording has no call where the simulator expects one: the seat is dead
                # there (the next row must say so) or the two disagree about the queue
                packets[seat] = {}
                late = late or synced
                synced = False
                me_t.alive = False  # out of play until the next recorded row, so that shells fly through
        else:
            o = row["observation"]
            me, ev = o["me"], o["events"]
            c["rows"] += 1
            outside = [e[0] for e in ev if e[0] in OUTSIDE or (e[0] == "rejected" and e[2] == "blocked_tank")]
            if "map" in o and o["map"] != a.rows():
                outside.append("terrain")
            if (me["hp"], me["lives"]) != (me_t.hp, me_t.lives):
                outside.append("damage")
            elif me["shieldHp"] < me_t.shield_hp and "shield" in me["effects"]:
                outside.append("shield_absorbed")  # a blocked hit leaves no event in the seat's inbox
            if sim_pickups and not any(e[0] == "pickup" for e in ev):
                outside.append("supply_race")
            if state["bomb_unknown"] and not me["bombActive"] and me["bombCd"] == 0:
                state["bomb_unknown"] = False
                me_t.bomb_cd = 0
            diff = []
            g = due.get(seat, {}).get("me")
            if late or (synced and g is None):
                diff.append("call_tick")
            elif synced:
                fields = OWN if state["bomb_unknown"] else OWN + OWN_BOMB
                diff = [k for k in fields if g[k] != me[k]]
                if not diff and "terrain" not in outside:
                    rej = lambda events: [e for e in events if e[0] == "rejected" and e[2] != "blocked_tank"]  # noqa: E731
                    if rej(due[seat]["events"]) != rej(ev):
                        diff.append("rejected_events")
            if len(o["shells"]) < R.OBS_SHELLS:  # a seat always sees its own shells
                theirs = [s[:3] for s in o["shells"] if s[3] == seat]
                c["own_shells"] += len(theirs)
                for sh in [s for s in a.shells if s.owner == seat]:
                    k = [sh.x / 2, sh.y / 2, sh.dir]
                    if k in theirs:
                        theirs.remove(k)
                        c["own_shells_equal"] += 1
                    else:
                        # only the solo world has it: officially it ended on a rival, on another
                        # shell or on terrain the seat had not been told about
                        a.shells.remove(sh)
                        c["own_shells_only_in_solo_world"] += 1
                        near = any(max(abs(q["x"] - k[0]), abs(q["y"] - k[1])) <= 2 for q in o["rivals"] + state["rivals"])
                        why = (
                            "hit_dealt" if any(e[0] == "hit_dealt" for e in ev)
                            else "other_outside_event" if not (synced or late) or outside
                            else "rival_within_2_cells" if near
                            else "no_rival_in_view"
                        )  # fmt: skip
                        c["own_shells_only_in_solo_world." + why] += 1
                # a recorded shell the solo world lost cannot be rebuilt (its bounce count is unknown): count it once
                if len(theirs) > untracked and (synced or late):
                    diff.append("own_shells")
                untracked = len(theirs)
            # two causes only the recording shows, each tied to the fields it can explain
            if diff and set(diff) <= {"effects", "shieldHp"} and any(e[0] == "hit_dealt" for e in ev):
                outside.append("own_shell_flew_on")  # officially it ended on a rival; the solo copy came back off a wall
            if diff == ["own_shells"] and "map" in o:
                outside.append("terrain_changed_by_others")  # the solo shell ended on a tile a rival's shot had just changed
            state["rivals"] = o["rivals"]
            if synced or late:
                c["compared"] += 1
                if not diff:
                    c["equal"] += 1
                    c["equal_with_outside_event"] += bool(outside)
                elif outside:
                    c["differs_after_outside_event"] += 1
                    for k in set(outside):
                        c["outside:" + k] += 1
                else:
                    c["unexplained"] += 1
                    for k in diff:
                        c["unexplained:" + k] += 1
                    if len(examples) < 3:
                        examples.append({"tick": tick, "fields": diff, "sim": {k: (g or {}).get(k) for k in diff},
                                         "official": {k: me.get(k) for k in diff}, "events": ev})  # fmt: skip
            else:
                c["not_compared"] += 1
            if diff or outside or not synced or seat not in due:
                resync(a, seat, me, state)
            if "map" in o and o["map"] != a.rows():
                a.grid = [list(r) for r in o["map"]]
                a.brick_hp = {k: v for k, v in a.brick_hp.items() if a.grid[k[1]][k[0]] == "b"}
                a.map_version += 1
                me_t.map_seen = a.map_version
            a.pickups = [[a._id(), kind, int(x), int(y)] for kind, x, y in o["pickups"]]
            if seat not in due:
                a._due.append(seat)
                me_t.last_call = tick
            packets[seat] = row["action"]
            for cmd in row["action"].get("commands") or []:
                c["command:" + str(cmd.get("type") if isinstance(cmd, dict) else cmd)] += 1
            for e in ev:
                c["event:" + (e[0] + "." + e[2] if e[0] == "rejected" else e[0])] += 1
            synced, late = True, False
        if a.finish(packets, {s: [] for s in a.external}):
            break
    return {"counts": dict(sorted(c.items())), "examples": examples}


def check(name: str, blob: bytes) -> dict:
    meta, rows = parse(blob)
    out = {"file": name.rsplit("/", 1)[-1], "sha256": hashlib.sha256(blob).hexdigest(), "rows": len(rows)}
    if not meta or not rows or meta.get("seed") is None:
        out["skipped"] = "no seed or no rows"
        return out
    seed, seat = meta["seed"], rows[0]["seat"]
    first = rows[0]["observation"]
    n = first["size"]
    gen, attempt = generate(seed, n)
    spawn = (seat + seed % 4) % 4
    me = first["me"]
    out.update({
        "seed": seed, "seat": seat, "rules_version": meta.get("rules_version"), "skill": rows[1]["observation"]["me"]["skill"] if len(rows) > 1 else None,
        "map_from_seed": gen == first.get("map"), "map_attempt": attempt,
        "spawn_rule": (me["cell"], me["hull"], me["turret"]) == (list(spawn_cells(n)[spawn]), (1 + spawn) % 4, (3 + 2 * spawn) % 8),
        "first_call_tick": rows[0]["step"],
        "min_call_gap": min((b["step"] - a["step"] for a, b in zip(rows, rows[1:])), default=None),
        "faults": sum(bool(r.get("fault")) for r in rows),
    })  # fmt: skip
    fmt: Counter = Counter()
    for r in rows:
        for k in format_faults(r["observation"]):
            fmt[k] += 1
    out["format_faults"] = dict(fmt)
    out["solo"] = solo(meta, rows)
    return out


def brief(r: dict) -> dict:
    """One export's row in the report: enough to find the file and see how it did."""
    if "skipped" in r:
        return r
    c = r["solo"]["counts"]
    out = {k: r[k] for k in ("date", "file", "sha256", "seed", "seat", "rows", "map_from_seed", "map_attempt", "spawn_rule")}
    out["sha256"] = out["sha256"][:16]
    out["format_faults"] = sum(r["format_faults"].values())
    out["solo"] = [c.get("equal", 0), c.get("differs_after_outside_event", 0), c.get("unexplained", 0)]
    if r["solo"]["examples"]:
        out["examples"] = r["solo"]["examples"]
    return out


def sources(later_only: bool = False):
    """Every export-only file, once per job: ``(date, name, blob)``."""
    seen = set()
    for date, commit, path, _branch, pattern in SOURCES:
        if later_only and date < "2026-11":
            continue
        for name, blob in load(commit, path, pattern):
            job = JOB.search(name).group(0)
            if job not in seen:
                seen.add(job)
                yield date, name, blob


def every_export():
    """Every official export this clone can reach, once per job: the replay sets, then the export-only sets."""
    seen = set()
    for st in corpus.SETS:
        if not corpus.available(st):
            continue
        for name in corpus.files(st):
            if "_training.jsonl" in name:
                blob = git("show", f"{st.commit}:{name}")
                seen.add(JOB.search(name).group(0))
                yield st.date, name, gzip.decompress(blob) if name.endswith(".gz") else blob
    for date, commit, path, _branch, pattern in SOURCES:
        for name, blob in load(commit, path, pattern):
            job = JOB.search(name).group(0)
            if job not in seen:
                seen.add(job)
                yield date, name, blob


def replay_jobs() -> set[str]:
    """Jobs whose replay is in a replay set of ``corpus.SETS``."""
    out = set()
    for st in corpus.SETS:
        if corpus.available(st):
            out.update(JOB.search(n).group(0) for n in corpus.files(st) if "_training.jsonl" not in n and JOB.search(n))
    return out


def run(later_only: bool = False) -> dict:
    """Solo replay, map, spawn and format checks over the export-only directories. The replay is not used here.

    Some of these exports also have a replay in a held-out replay set and are checked in full by ``parity``; the totals say how many.
    ``later_only`` keeps the four sets of November 2026 (the faster subset the tests mutate).
    """
    paired = replay_jobs()
    report = {
        "kind": "tank.sim against official own-seat exports, the seat alone (no replay used)",
        "export_columns": {"sha256": "first 16 hex digits", "solo": ["rows equal", "rows that differ with outside evidence", "rows unexplained"]},
        "sources": [],
        "exports": [],
    }
    for date, commit, path, branch, pattern in SOURCES:
        if not (later_only and date < "2026-11"):
            report["sources"].append({"date": date, "commit": commit, "path": path, "fetch": branch,
                                      "files": len(load(commit, path, pattern))})  # fmt: skip
    tot: Counter = Counter()
    for date, name, blob in sources(later_only):
        r = check(name, blob)
        r["date"] = date
        report["exports"].append(brief(r))
        if "skipped" in r:
            tot["skipped"] += 1
            continue
        tot["exports"] += 1
        tot["observations"] += r["rows"]
        tot["exports_with_a_replay_elsewhere" if JOB.search(name).group(0) in paired else "exports_with_no_replay"] += 1
        tot["map_from_seed"] += r["map_from_seed"]
        tot["spawn_rule"] += r["spawn_rule"]
        tot["first_call_tick_1"] += r["first_call_tick"] == 1
        tot["min_call_gap_at_least_2"] += r["min_call_gap"] is None or r["min_call_gap"] >= R.DECISION_GAP
        tot["exports_without_format_fault"] += not r["format_faults"]
        for k, v in r["format_faults"].items():
            tot["format_fault:" + k] += v
        for k, v in r["solo"]["counts"].items():
            tot["solo." + k] += v
        tot["skill:" + str(r["skill"])] += 1
        tot[f"map_attempt:{r['map_attempt']}"] += 1
        tot["rules_version:" + str(r["rules_version"])] += 1
        tot["date:" + date] += 1
    report["totals"] = dict(sorted(tot.items()))
    return report


def respawn_case(seed: int, seat: int, o: dict, grid: list[str]) -> dict:
    """One recorded respawn against the search, with the cells the observation shows as taken.

    The observation is frozen one tick after the respawn and lists only the rivals the seat
    sees, so ``blocked`` is what is known, not everything: ``hidden_possible`` says whether an
    unseen tank could stand on a cell that an alternative order would have chosen instead.
    """
    n = o["size"]
    a = Arena(seed, n, rows=grid, record=False)
    me = a.tanks[seat]
    me.alive = False
    for t in a.tanks:
        if t.seat != seat:
            t.alive = False
    for r in o["rivals"]:
        t = a.tanks[r["seat"]]
        t.alive = True
        # a moving rival holds the two cells its centre lies between
        lo = (int(r["x"] - 0.5), int(r["y"] - 0.5))
        hi = (int(r["x"] - 0.5 + 0.999), int(r["y"] - 0.5 + 0.999))
        (t.cx, t.cy), (t.tx, t.ty), t.moving = lo, hi, lo != hi
    got = tuple(o["me"]["cell"])
    picks = {}
    for order in VARIANTS["respawn_order"]:
        a.v["respawn_order"] = order
        picks[order] = a._respawn_cell(me.spawn)
    unseen = 3 - len(o["rivals"])
    return {"seed": seed, "seat": seat, "step": o["tick"], "spawn": list(me.spawn), "respawn": list(got),
            "seen_rivals": [[r["seat"], r["cell"], bool(r.get("moving"))] for r in o["rivals"]], "unseen_rivals": unseen,
            "picks": {k: list(v) if v else None for k, v in picks.items()},
            "agrees": sorted(k for k, v in picks.items() if v == got)}  # fmt: skip


def respawns() -> dict:
    """Every respawn in every export: on the spawn cell, or which search order explains the cell."""
    tot: Counter = Counter()
    cases = []
    for date, name, blob in every_export():
        meta, rows = parse(blob)
        if not meta or not rows or meta.get("seed") is None:
            continue
        tot["exports"] += 1
        seat = rows[0]["seat"]
        grid = None
        for r in rows:
            o = r["observation"]
            grid = o.get("map", grid)
            for e in o["events"]:
                if e[0] != "respawn":
                    continue
                tot["respawns"] += 1
                case = respawn_case(meta["seed"], seat, o, grid)
                if tuple(o["me"]["cell"]) != (e[1], e[2]):
                    tot["event_cell_differs_from_me.cell"] += 1
                if case["respawn"] == case["spawn"]:
                    tot["on_spawn_cell"] += 1
                    continue
                tot["off_spawn_cell"] += 1
                case.update({"date": date, "job": JOB.search(name).group(0), "rules_version": meta.get("rules_version")})
                cases.append(case)
                for k in VARIANTS["respawn_order"]:
                    tot[f"off_spawn.{'agrees' if k in case['agrees'] else 'differs'}.{k}"] += 1
    return {"kind": "official respawn cells against the respawn search", "totals": dict(sorted(tot.items())), "off_spawn": cases}


def strategy_files() -> dict[str, str]:
    """sha256 of every strategy file under tank/ -> path, for matching an export's ``source_hash``."""
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "tank", "**", "*.js"), recursive=True)):
        with open(f, "rb") as fh:
            out.setdefault(hashlib.sha256(fh.read()).hexdigest(), os.path.relpath(f, ROOT))
    return out


def policies(quickjs_too: bool = True) -> dict:
    """Recorded observations into the strategy file that the export names; packets must equal the recording.

    This is the platform's QuickJS against this repository's two JavaScript engines on real
    inputs. It says nothing about strategies that draw from ``Math.random``: a file that does
    would not reproduce, and none of the matched files does.
    """
    from .jshost import JsHost

    try:
        import quickjs
    except ImportError:
        quickjs = None
    known = strategy_files()
    tot: Counter = Counter()
    per: dict[str, Counter] = {}
    with JsHost() as host:
        for date, name, blob in every_export():
            meta, rows = parse(blob)
            if not meta or not rows:
                continue
            tot["exports"] += 1
            who = {p["seat"]: p for p in meta.get("participants", [])}.get(rows[0]["seat"], {})
            path = known.get(who.get("source_hash"))
            if path is None:
                tot["exports_without_a_matching_file"] += 1
                continue
            c = per.setdefault(path, Counter())
            c["exports"] += 1
            c["rows"] += len(rows)
            host.load("p", file=os.path.join(ROOT, path), seed=meta.get("seed"))
            same = sum(host.act("p", r["observation"]).get("packet") == r["action"] for r in rows)
            c["node_equal"] += same
            c["node_exports_equal"] += same == len(rows)
            if quickjs_too and quickjs is not None:
                ctx = quickjs.Context()
                ctx.set_memory_limit(R.BUDGET["heap_bytes"])
                ctx.set_max_stack_size(R.BUDGET["stack_bytes"])
                with open(os.path.join(ROOT, path)) as fh:
                    ctx.eval(fh.read())
                ctx.eval("function __call(s) { return JSON.stringify(act(JSON.parse(s))); }")
                call = ctx.get("__call")
                same = 0
                for r in rows:
                    try:
                        same += json.loads(call(json.dumps(r["observation"], separators=(",", ":")))) == r["action"]
                    except Exception:
                        c["quickjs_throws"] += 1
                c["quickjs_equal"] += same
                c["quickjs_exports_equal"] += same == len(rows)
    for c in per.values():
        for k, v in c.items():
            tot["exports_with_a_matching_file" if k == "exports" else k] += v
    return {"kind": "official packets reproduced by the strategy file named in the export", "quickjs": quickjs is not None and quickjs_too,
            "totals": dict(sorted(tot.items())), "files": {k: dict(sorted(v.items())) for k, v in sorted(per.items())}}  # fmt: skip


MUTATIONS = (("MOVE_TICKS", 4), ("RELOAD_TICKS", 13), ("FIRE_COOLDOWN", 6), ("DECISION_GAP", 3), ("MAX_BOUNCES", 1),
             ("MAX_BOUNCES", 3), ("BOMB_COOLDOWN", 41))


def mutations() -> dict:
    """Does the solo replay notice a wrong constant? Each constant is changed alone and the check re-run."""
    out = {}
    for name, value in MUTATIONS:
        old = getattr(R, name)
        setattr(R, name, value)
        try:
            t = run(later_only=True)["totals"]
        finally:
            setattr(R, name, old)
        out[f"{name}={value}"] = {"default": old, "unexplained": t.get("solo.unexplained", 0), "equal": t["solo.equal"]}
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out")
    ap.add_argument("--mutations", action="store_true", help="also change one constant at a time and re-run (November sets)")
    ap.add_argument("--respawns", action="store_true", help="also check every recorded respawn cell")
    ap.add_argument("--policies", action="store_true", help="also re-run the strategy files the exports name")
    ap.add_argument("--shell-order", action="store_true", help="also report how equal-distance shells are ordered")
    args = ap.parse_args()
    rep = run()
    if args.mutations:
        rep["mutations"] = mutations()
        print(json.dumps(rep["mutations"]))
    if args.respawns:
        rep["respawns"] = respawns()
        print(json.dumps(rep["respawns"]["totals"]))
    if args.policies:
        rep["policies"] = policies()
        print(json.dumps(rep["policies"]["totals"]))
    if args.shell_order:
        rep["shell_order"] = shell_order()
        print(json.dumps(rep["shell_order"]["totals"]))
    if args.out:
        rows = rep.pop("exports")
        text = json.dumps(rep, indent=1)[:-2] + ',\n "exports": [\n  ' + ",\n  ".join(json.dumps(r) for r in rows) + "\n ]\n}\n"
        rep["exports"] = rows
        with open(args.out, "w") as f:
            f.write(text)
    print(json.dumps(rep["totals"], indent=1))
    print(json.dumps(rep["sources"]))


if __name__ == "__main__":
    main()
