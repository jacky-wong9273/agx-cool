"""Who sits at a training table.

Shares follow the design: tables of the current policy only, current against past
snapshots, current against scripted anchors, and one current seat farming three anchors
of one kind. Past snapshots are drawn with a preference for the ones the learner does
worst against. Held-out opponents can never be drawn here.

``clones`` (share 0 unless set) seats sparring clones from ``clone_dirs``: one or two
current seats, the rest clones and anchors. A clone is checked when the league is built
(``clones.check_clone``); one fitted with another agent.js is refused.

``frozen`` (share 0 unless set) seats three current seats and the weights a continuation
started from, played as MAIN plays them (boost, argmax). That file is passed in as
``frozen`` and is never in the snapshot pool, so eviction cannot reach it.
"""

from __future__ import annotations

import os
import random

from . import splits
from .spec import REPO, load

SKILLS = load()["skills"]
KINDS = ("self", "past", "anchors", "farm", "clones", "frozen")
FROZEN = "frozen"


def frozen_seat(path: str) -> dict:
    return {"kind": "v10", "weights": path, "loadout": "boost", "mode": "argmax", "name": FROZEN}


class League:
    def __init__(self, cfg: dict, frozen: str | None = None):
        self.cfg = cfg
        self.frozen = frozen
        if cfg.get("frozen", 0) > 0 and not frozen:
            raise ValueError("league.frozen > 0 needs the weights the run started from (init_from)")
        names = cfg.get("anchor_names") or list(splits.ANCHORS)
        bad = [n for n in names if n in splits.HOLDOUT or n not in splits.ANCHORS]
        if bad:
            raise ValueError(f"not training anchors: {bad}")
        self.anchors = {n: os.path.join(REPO, splits.ANCHORS[n]) for n in names}
        self.snapshots: list[dict] = []  # {"key", "path", "iteration", "u", "n"}
        self.clones: list[dict] = []
        if cfg.get("clones", 0) > 0:
            from . import clones

            if not cfg.get("clone_dirs"):
                raise ValueError("league.clones > 0 needs league.clone_dirs")
            self.clones = [clones.seat(d) for d in cfg["clone_dirs"]]
        self.kinds = [k for k in KINDS if cfg.get(k, 0) > 0]
        if not self.kinds:
            raise ValueError(f"league: no table kind has a share (one of {KINDS})")
        self.weights = [cfg[k] for k in self.kinds]

    # ---- state
    def state(self) -> dict:
        return {"snapshots": self.snapshots}

    def load_state(self, s: dict) -> None:
        self.snapshots = [x for x in s["snapshots"] if os.path.exists(x["path"])]

    def add_snapshot(self, key: str, path: str, iteration: int) -> list[str]:
        """Add a snapshot; returns paths that left the pool (oldest half is thinned first)."""
        self.snapshots.append({"key": key, "path": path, "iteration": iteration, "u": 0.0, "n": 0})
        dropped = []
        while len(self.snapshots) > self.cfg.get("max_snapshots", 40):
            # keep the newest quarter; drop the easiest of the rest
            old = self.snapshots[: -max(1, len(self.snapshots) // 4)]
            victim = max(old, key=lambda s: (s["u"], -s["iteration"]))
            self.snapshots.remove(victim)
            dropped.append(victim["path"])
        return dropped

    def _past(self, rng: random.Random) -> dict:
        w = [((1.0 - s["u"]) / 2.0) ** 2 + 0.05 for s in self.snapshots]
        return rng.choices(self.snapshots, weights=w)[0]

    # ---- tables
    def table(self, rng: random.Random, current: str) -> tuple[str, list[dict]]:
        """A table kind and four seat specs, in seat order."""
        kind = rng.choices(self.kinds, weights=self.weights)[0]
        if kind == "past" and not self.snapshots:
            kind = "self"
        if kind in ("anchors", "farm") and not self.anchors:
            kind = "self"

        def me() -> dict:
            return {"kind": "v10", "weights": current, "loadout": rng.choice(SKILLS), "learn": True, "name": "current"}

        if kind == "self":
            seats = [me() for _ in range(4)]
        elif kind == "frozen":
            seats = [me() for _ in range(3)] + [frozen_seat(self.frozen)]
        elif kind == "past":
            n = rng.choice((1, 2))
            seats = [me() for _ in range(n)]
            for _ in range(4 - n):
                s = self._past(rng)
                seats.append({"kind": "v10", "weights": s["path"], "loadout": rng.choice(SKILLS), "name": "past:" + s["key"]})
        elif kind == "anchors":
            n = rng.choice((1, 2))
            seats = [me() for _ in range(n)]
            for _ in range(4 - n):
                a = rng.choice(sorted(self.anchors))
                seats.append({"kind": "js", "file": self.anchors[a], "name": a})
        elif kind == "clones":
            n = rng.choice((1, 2))
            seats = [me() for _ in range(n)] + [dict(rng.choice(self.clones))]
            while len(seats) < 4:
                if self.anchors and rng.random() < 0.5:
                    a = rng.choice(sorted(self.anchors))
                    seats.append({"kind": "js", "file": self.anchors[a], "name": a})
                else:
                    seats.append(dict(rng.choice(self.clones)))
        else:
            a = rng.choice(sorted(self.anchors))
            seats = [me()] + [{"kind": "js", "file": self.anchors[a], "name": a} for _ in range(3)]
        rng.shuffle(seats)
        return kind, seats

    def record(self, seats: list[dict], placement: list[int]) -> None:
        """Update how the learner does against each past snapshot at this table."""
        from .state import utility

        mine = [utility(placement, s) for s in range(4) if seats[s].get("learn")]
        if not mine:
            return
        u = sum(mine) / len(mine)
        for name in {s["name"] for s in seats if s["name"].startswith("past:")}:
            for snap in self.snapshots:
                if snap["key"] == name[5:]:
                    snap["n"] += 1
                    snap["u"] += (u - snap["u"]) / min(snap["n"], 50)
