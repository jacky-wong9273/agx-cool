"""Differential check of the simulator against official replays and policy-input exports.

For every tick of a public replay the commands each seat executed are read back from
the recording (hull and turret changes, movement starts, shot / skill / bomb / rejected
events) and replayed through ``Arena.finish(forced=...)``. The state after the tick is
compared with the recorded frame and the events with the recorded events.

Where the match has an own-seat export, that seat is not forced. It receives the packets
it actually returned, through the ordinary queue, and three more things are compared: the
tick of every call, every observation, and the call count.

The corpus is not stored on this branch; see docs/tank/SIM_PARITY.md for how to fetch it.

    python3 -m tank.sim.parity --corpus <dir> --out report.json
"""

from __future__ import annotations

import argparse
import glob
import gzip
import hashlib
import json
import os
from collections import Counter

from . import rules as R
from .arena import VARIANTS, Arena, SeededSupply
from .mapgen import generate

TANK_OPTIONAL = ("moving", "effects", "shield_hp", "reload", "respawn_in", "eliminated")
TANK_FIELDS = (
    "x", "y", "hull", "turret", "hp", "ammo", "fire_cd", "skill_cd", "alive", "lives", "score", "kills",
    "deaths", "stars", "visible_to_enemy",
) + TANK_OPTIONAL  # fmt: skip
IGNORED_EVENTS = ("speech",)


def load_replay(path: str) -> dict:
    with gzip.open(path) as f:
        d = json.load(f)
    s = d["streams"]
    rp = s["public_static"][0]["replay"]
    frames = {}
    for fr in s["public_frames"]:
        frames.setdefault(fr["source_tick"], fr["state"])
    events: dict[int, list] = {}
    for e in s["public_events"]:
        events.setdefault(e["frame"], []).append(e["event"])
    return {"static": rp, "frames": frames, "events": events, "result": d["descriptor"].get("result"),
            "job": d["descriptor"]["job_id"], "sim": d["descriptor"].get("simulation_version")}  # fmt: skip


def load_export(path: str) -> dict:
    meta, rows, outcome = None, [], None
    with gzip.open(path) as f:
        for line in f:
            r = json.loads(line)
            if "observation" in r:
                rows.append(r)
            elif r.get("type") == "metadata":
                meta = r
            elif r.get("type") == "outcome":
                outcome = r
    return {"meta": meta, "rows": rows, "outcome": outcome}


class OracleSupply:
    """Places stars and crates where the recording shows them."""

    def __init__(self, frames: dict):
        self.frames = frames

    def _new(self, tick: int) -> list:
        before = {p["id"] for p in self.frames[tick - 1]["pickups"]}
        return sorted((p for p in self.frames[tick]["pickups"] if p["id"] not in before), key=lambda p: p["id"])

    def star(self, arena, eligible):
        for p in self._new(arena.tick):
            if p["kind"] == "star":
                return (int(p["x"]), int(p["y"]))
        return None

    def crates(self, arena, kind):
        cells = [(int(p["x"]), int(p["y"])) for p in self._new(arena.tick) if p["kind"] == kind]
        return cells or None


class CheckedSupply(SeededSupply):
    """Seeded supply that also records whether each placement equals the recording."""

    def __init__(self, seed: int, frames: dict, tally: Counter):
        super().__init__(seed)
        self.oracle = OracleSupply(frames)
        self.tally = tally

    def star(self, arena, eligible):
        got = super().star(arena, eligible)
        want = self.oracle.star(arena, eligible)
        self.tally["star_ok" if got == want else "star_diff"] += 1
        return got

    def crates(self, arena, kind):
        got = super().crates(arena, kind)
        want = self.oracle.crates(arena, kind)
        self.tally["crate_ok" if (got or None) == want else "crate_diff"] += 1
        return got


def infer_commands(prev: dict, cur: dict, events: list, seat: int) -> list[dict]:
    """Commands seat executed in the tick between two recorded frames."""
    out = []
    p, c = prev["tanks"][seat], cur["tanks"][seat]
    if not p["alive"]:
        return out
    for e in events:
        ty = e["type"]
        if ty == "skill" and e["seat"] == seat:
            out.append({"type": "skill"})
        elif ty == "shot" and e["seat"] == seat:
            out.append({"type": "fire"})
        elif ty == "bomb_placed" and e["seat"] == seat:
            out.append({"type": "bomb"})
        elif ty == "rejected" and e["seat"] == seat:
            out.append({"type": e["command"]})
    if c["turret"] != p["turret"]:
        out.append({"type": "aim", "dir": c["turret"]})
    d = (c["hull"] - p["hull"]) % 4
    if d == 1:
        out.append({"type": "turn", "side": "right"})
    elif d == 3:
        out.append({"type": "turn", "side": "left"})
    elif d == 2:
        out += [{"type": "turn", "side": "right"}, {"type": "turn", "side": "right"}]
    if c["alive"]:
        if not p.get("moving") and c.get("moving"):
            out.append({"type": "go"})
    elif not p.get("moving"):
        # Died this tick. The frame shows the nearest cell; the kill event keeps the exact position.
        for e in events:
            if e["type"] == "kill" and e["victim"] == seat and (e["x"], e["y"]) != (p["x"], p["y"]):
                out.append({"type": "go"})
    return out


def norm_tank(t: dict) -> dict:
    out = {k: t[k] for k in TANK_FIELDS if k in t}
    for k in TANK_OPTIONAL:
        if not out.get(k):
            out.pop(k, None)
    return out


def norm_event(e: dict) -> str:
    e = dict(e)
    e.pop("error", None)
    return json.dumps(e, sort_keys=True)


def diff_obs(a: dict, b: dict) -> list[str]:
    out = []
    for k in sorted(set(a) | set(b)):
        if a.get(k) == b.get(k):
            continue
        if k == "me" and isinstance(a.get(k), dict) and isinstance(b.get(k), dict):
            out += [f"me.{j}" for j in sorted(set(a[k]) | set(b[k])) if a[k].get(j) != b[k].get(j)]
        else:
            out.append(k)
    return out


def vis_case(a: Arena, viewer, target) -> str:
    """Which visibility branch decides whether ``viewer`` sees ``target`` (for the coverage table)."""
    o, c = viewer.near(), target.near()
    dx, dy = c[0] - o[0], c[1] - o[1]
    if dx * dx + dy * dy > R.VISION * R.VISION:
        return "out_of_range"
    adjacent = -1 <= dx <= 1 and -1 <= dy <= 1
    los = "los" if a.los(o, c) else "no_los"
    if "cloak" in target.effects:
        return f"cloak.{'adjacent' if adjacent else 'distant'}.{los}"
    if a.grid[c[1]][c[0]] == "g":
        if adjacent:
            return f"grass.adjacent.{los}"
        return f"grass.distant.{'revealed' if target.reveal > 0 else 'concealed'}.{los}"
    return f"open.{los}"


def check_replay(replay: dict, export: dict | None, supply_mode: str = "oracle", detail: int = 3,
                 variants: dict | None = None, cover: Counter | None = None) -> dict:  # fmt: skip
    st = replay["static"]
    frames, events = replay["frames"], replay["events"]
    cfg = st["config"]
    roster = st["roster"]
    seed = export["meta"].get("seed") if export else None
    rows = st["map"]["tiles"]
    rep: dict = {"job": replay["job"], "seed": seed, "ticks": st["summary"]["ticks"], "reason": st["summary"]["reason"]}
    if seed is not None:
        gen, attempt = generate(seed, cfg["map_size"])
        rep["map_from_seed"] = {"equal": gen == rows, "attempt": attempt}
        rep["spawn_rule"] = all(r["spawn_index"] == (r["seat"] + seed % 4) % 4 for r in roster)
    fake_seed = seed if seed is not None else (roster[0]["spawn_index"] - roster[0]["seat"]) % 4
    tally: Counter = Counter()
    if supply_mode == "seeded" and seed is not None:
        supply = CheckedSupply(seed, frames, tally)
    else:
        supply = OracleSupply(frames)
    a = Arena(fake_seed, cfg["map_size"], cfg["max_ticks"], cfg["lives"], rows=rows, supply=supply, variants=variants)
    own = export["rows"][0]["seat"] if export and export["rows"] else None
    a.external = {s for s in range(4) if s != own}
    for r in roster:
        if r["seat"] != own:
            a.tanks[r["seat"]].skill = r["skill"]
    # frame zero
    f0 = frames[0]
    rep["frame0"] = all(norm_tank(x) == norm_tank(y) for x, y in zip(a.frame()["tanks"], f0["tanks"]))
    by_step = {r["step"]: r for r in export["rows"]} if export else {}
    counts: Counter = Counter()
    first = None
    examples = []
    obs_counts: Counter = Counter()
    obs_examples = []
    calls_sim = []
    ticks = st["summary"]["ticks"]
    log_pos = 0
    for tick in range(1, ticks + 1):
        due = a.begin()
        packets = {}
        if own is not None and own in due:
            calls_sim.append(tick)
            if cover is not None:
                me = a.tanks[own]
                for o in a.tanks:
                    if o is not me and o.alive:
                        cover["visibility." + vis_case(a, me, o)] += 1
            row = by_step.get(tick)
            if row is None:
                obs_counts["call_not_in_export"] += 1
            else:
                obs_counts["rows"] += 1
                d = diff_obs(due[own], row["observation"])
                if d:
                    obs_counts["rows_diff"] += 1
                    for k in d:
                        obs_counts["key:" + k.split(".")[0] if not k.startswith("me.") else "key:" + k] += 1
                    if len(obs_examples) < detail:
                        k = d[0]
                        g, w = due[own], row["observation"]
                        if k.startswith("me."):
                            g, w, k2 = g["me"], w["me"], k[3:]
                        else:
                            k2 = k
                        obs_examples.append({"tick": tick, "keys": d, "sim": g.get(k2), "official": w.get(k2)})
                packets[own] = row["action"]
        ev = events.get(tick, [])
        forced = {s: infer_commands(frames[tick - 1], frames[tick], ev, s) for s in a.external}
        a.finish(packets, forced)
        # state
        got, want = a.frame(), frames[tick]
        bad = []
        for s in range(4):
            g, w = norm_tank(got["tanks"][s]), norm_tank(want["tanks"][s])
            if g != w:
                bad += [f"tank.{k}" for k in sorted(set(g) | set(w)) if g.get(k) != w.get(k)]
        for k in ("shells", "pickups", "bombs"):
            if got[k] != want[k]:
                bad.append(k)
        terrain = sorted(a.terrain_changes)
        if terrain != sorted(want.get("terrain", [])):
            bad.append("terrain")
        new = [e for t, e in a.log[log_pos:] if t == tick]
        log_pos = len(a.log)
        ge = sorted(norm_event(e) for e in new if e["type"] not in IGNORED_EVENTS and not (e["type"] in ("loadout", "fault") and e["seat"] != own))
        we = sorted(norm_event(e) for e in ev if e["type"] not in IGNORED_EVENTS and not (e["type"] in ("loadout", "fault") and e["seat"] != own))
        if ge != we:
            bad.append("events")
        if bad:
            counts["ticks_diff"] += 1
            for k in set(bad):
                counts[k] += 1
            if first is None:
                first = tick
            if len(examples) < detail:
                ex = {"tick": tick, "fields": sorted(set(bad))}
                if "events" in bad:
                    ex["events_sim_only"] = [e for e in ge if e not in we][:4]
                    ex["events_official_only"] = [e for e in we if e not in ge][:4]
                for s in range(4):
                    g, w = norm_tank(got["tanks"][s]), norm_tank(want["tanks"][s])
                    if g != w:
                        ex[f"seat{s}"] = {k: [g.get(k), w.get(k)] for k in sorted(set(g) | set(w)) if g.get(k) != w.get(k)}
                for k in ("shells", "pickups", "bombs"):
                    if got[k] != want[k]:
                        ex[k] = [got[k][:3], want[k][:3]]
                if "terrain" in bad:
                    ex["terrain"] = [terrain[:4], sorted(want.get("terrain", []))[:4]]
                examples.append(ex)
        if a.done and tick < ticks:
            counts["ended_early"] += 1
            break
    rep["state"] = {"ticks_checked": a.tick, "first_diff_tick": first, "counts": dict(counts), "examples": examples}
    res = a.result()
    sm = st["summary"]
    rep["result"] = {
        "done": a.done,
        "reason": res["reason"] == sm["reason"],
        "ticks": res["ticks"] == sm["ticks"],
        "points": res["points"] == sm["points"],
        "ranks": res["ranks"] == sm["ranks"],
        "scores": res["scores"] == sm["scores"],
        "standings": res["standings"] == sm["standings"],
    }
    if not rep["result"]["standings"]:
        rep["result"]["standings_diff"] = [[g, w] for g, w in zip(res["standings"], sm["standings"]) if g != w][:2]
    if own is not None:
        steps = [r["step"] for r in export["rows"]]
        rep["own_seat"] = {
            "seat": own,
            "calls_official": len(steps),
            "calls_sim": len(calls_sim),
            "call_ticks_equal": steps == calls_sim,
            "first_call_tick_diff": next((x for x, y in zip(steps, calls_sim) if x != y), None),
            "observations": dict(obs_counts),
            "examples": obs_examples,
            "faults_official": sm["faults"][own],
            "faults_sim": res["faults"][own],
            "summary_calls_equal": sm["calls"][own] == res["calls"][own],
        }
    if tally:
        rep["supply"] = dict(tally)
    if cover is not None:
        cover.update(a.cover)
        for ev in events.values():
            for e in ev:
                cover["event." + e["type"]] += 1
    return rep


def corpus_files(corpus: str) -> list[tuple[str, str | None]]:
    out = []
    for rp in sorted(glob.glob(os.path.join(corpus, "*_replay.json.gz"))):
        ex = rp.replace("_replay.json.gz", "_training.jsonl.gz")
        out.append((rp, ex if os.path.exists(ex) else None))
    return out


def sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def totals(reps: list[dict]) -> dict:
    tot: Counter = Counter()
    for r in reps:
        tot["replays"] += 1
        tot["ticks"] += r["state"]["ticks_checked"]
        tot["ticks_diff"] += r["state"]["counts"].get("ticks_diff", 0)
        tot["replays_state_exact"] += r["state"]["first_diff_tick"] is None
        tot["replays_result_exact"] += all(v for k, v in r["result"].items() if k != "standings_diff")
        if "own_seat" in r:
            o = r["own_seat"]
            tot["exports"] += 1
            tot["export_call_ticks_exact"] += o["call_ticks_equal"]
            tot["obs_rows"] += o["observations"].get("rows", 0)
            tot["obs_rows_diff"] += o["observations"].get("rows_diff", 0)
            tot["exports_obs_exact"] += o["observations"].get("rows_diff", 0) == 0 and o["call_ticks_equal"]
        if "map_from_seed" in r:
            tot["seeded"] += 1
            tot["map_from_seed_exact"] += r["map_from_seed"]["equal"]
            tot["map_attempt_" + str(r["map_from_seed"]["attempt"])] += 1
            tot["spawn_rule_ok"] += r["spawn_rule"]
        for k, v in r.get("supply", {}).items():
            tot["supply_" + k] += v
    return dict(tot)


def load_corpus(corpus: str) -> tuple[list, dict]:
    data, files = [], {}
    for rp, ex in corpus_files(corpus):
        data.append((os.path.basename(rp), load_replay(rp), load_export(ex) if ex else None))
        files[os.path.basename(rp)] = sha256(rp)
        if ex:
            files[os.path.basename(ex)] = sha256(ex)
    return data, files


def run(corpus: str, supply_mode: str = "seeded", detail: int = 3) -> dict:
    """Full differential. ``seeded``: map-independent state from the seed where the seed is known."""
    data, files = load_corpus(corpus)
    cover: Counter = Counter()
    reps = []
    for name, replay, export in data:
        r = check_replay(replay, export, supply_mode, detail, cover=cover)
        r["file"] = name
        reps.append(r)
    return {
        "supply_mode": supply_mode,
        "totals": totals(reps),
        "coverage": dict(sorted(cover.items())),
        "replays": reps,
        "files_sha256": files,
    }


def knockouts(corpus: str) -> dict:
    """Re-run the corpus with each alternative reading of an open behaviour."""
    data, _ = load_corpus(corpus)
    keep = ("ticks_diff", "replays_state_exact", "replays_result_exact", "obs_rows_diff", "exports_obs_exact",
            "export_call_ticks_exact")  # fmt: skip
    out = {}
    base = totals([check_replay(rp, ex, "seeded", 0) for _, rp, ex in data])
    out["default"] = {k: base.get(k, 0) for k in keep}
    for name, values in VARIANTS.items():
        for alt in values[1:]:
            tot = totals([check_replay(rp, ex, "seeded", 0, variants={name: alt}) for _, rp, ex in data])
            row = {k: tot.get(k, 0) for k in keep}
            row["distinguished_by_corpus"] = row != out["default"]
            out[f"{name}={alt}"] = row
    return {"replays": base["replays"], "exports": base.get("exports", 0), "ticks": base["ticks"],
            "obs_rows": base.get("obs_rows", 0), "defaults": {k: v[0] for k, v in VARIANTS.items()}, "runs": out}  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--out")
    ap.add_argument("--supply", default="seeded", choices=("oracle", "seeded"))
    ap.add_argument("--detail", type=int, default=3)
    ap.add_argument("--knockouts", action="store_true")
    args = ap.parse_args()
    if args.knockouts:
        rep = knockouts(args.corpus)
        show = {k: v.get("distinguished_by_corpus") for k, v in rep["runs"].items() if k != "default"}
    else:
        rep = run(args.corpus, args.supply, args.detail)
        show = rep["totals"]
    if args.out:
        with open(args.out, "w") as f:
            json.dump(rep, f, indent=1, sort_keys=True)
            f.write("\n")
    print(json.dumps(show, sort_keys=True))


if __name__ == "__main__":
    main()
