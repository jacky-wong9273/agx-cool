"""Helpers shared by the v10 tests."""

from __future__ import annotations

import json
import os

from tank.sim.jshost import JsHost, JsPolicy
from tank.sim.match import Match
from tank.v10 import splits
from tank.v10.model import Actor
from tank.v10.spec import AGENT_JS, REPO, load

SPEC = load()
SKILLS = tuple(SPEC["skills"])


def weights_file(directory: str, seed: int = 0, name: str | None = None) -> str:
    path = os.path.join(directory, name or f"w{seed}.bin")
    Actor(SPEC, seed=seed).blob().tofile(path)
    return path


def self_play(weights: str, learn: bool = True, mode: str = "sample", shift: int = 0) -> list[dict]:
    """Four v10 seats with different skills; ``shift`` rotates through the five loadouts."""
    return [{"kind": "v10", "weights": weights, "loadout": SKILLS[(shift + i) % len(SKILLS)], "learn": learn, "mode": mode}
            for i in range(4)]  # fmt: skip


def record(weights: str, seed: int, seat: int, loadout: str = "boost", rivals=("controller", "rusher", "sniper"),
           opts: dict | None = None):  # fmt: skip
    """Observations and packets of one v10 seat (argmax unless ``opts`` says otherwise) against scripted anchors."""
    obs, packets = [], []
    with JsHost() as host:
        host.put("w", weights)

        class Tap(JsPolicy):
            def act(self, o):
                p = super().act(o)
                obs.append(o)
                packets.append(p)
                return p

        pol, names = [], list(rivals)
        for s in range(4):
            if s == seat:
                pol.append(Tap(host, "me", file=AGENT_JS, shared={"V10_WEIGHTS": "w"}, seed=seed,
                               globals={"V10_OPTS": {"mode": "argmax", "loadout": loadout, "strict": True, **(opts or {})}}))  # fmt: skip
            else:
                pol.append(JsPolicy(host, f"r{s}", file=os.path.join(REPO, splits.ANCHORS[names.pop()]), seed=seed + s))
        res = Match(seed, pol).run()
    return obs, packets, res


def replay(weights: str, observations: list[dict], loadout: str = "boost", opts: dict | None = None) -> list:
    """Packets of a fresh agent (argmax unless ``opts`` says otherwise) fed ``observations`` in order (an error string where it throws)."""
    out = []
    with JsHost() as host:
        host.put("w", weights)
        host.load("a", file=AGENT_JS, shared={"V10_WEIGHTS": "w"}, seed=1,
                  globals={"V10_OPTS": {"mode": "argmax", "loadout": loadout, "strict": True, **(opts or {})}})  # fmt: skip
        for o in observations:
            r = host.act("a", o)
            out.append(r["packet"] if "packet" in r else "ERROR " + str(r.get("error")))
    return out


def rotate(o: dict, turns: int = 1) -> dict:
    """The same situation with the whole arena turned clockwise by ``turns`` quarter turns."""
    o = json.loads(json.dumps(o))
    n = o["size"]
    for _ in range(turns % 4):
        for t in [o["me"]] + o["rivals"]:
            t["x"], t["y"] = n - t["y"], t["x"]
            t["cell"] = [n - 1 - t["cell"][1], t["cell"][0]]
            t["hull"] = (t["hull"] + 1) & 3
            t["turret"] = (t["turret"] + 2) & 7
        o["shells"] = [[n - y, x, (d + 2) & 7, owner] for x, y, d, owner in o["shells"]]
        o["pickups"] = [[kind, n - y, x] for kind, x, y in o["pickups"]]
        o["bombs"] = [[n - y, x, fuse, owner] for x, y, fuse, owner in o["bombs"]]
        o["events"] = [["respawn", n - 1 - e[2], e[1]] if e[0] == "respawn" else e for e in o["events"]]
        if "map" in o:
            old = o["map"]
            o["map"] = ["".join(old[n - 1 - x][y] for x in range(n)) for y in range(n)]
    return o


def rotate_packet(p: dict, turns: int = 1) -> dict:
    p = json.loads(json.dumps(p))
    for c in p["commands"]:
        if c["type"] == "aim":
            c["dir"] = (c["dir"] + 2 * turns) & 7
    return p
