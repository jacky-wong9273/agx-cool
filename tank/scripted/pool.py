"""Opponent roster and the table mixture the tuner and gates draw from.

The live sample of 2026-11-05 (348 seats in 90 public replays,
docs/tank/traces/opinion_v8_fresh_2026-11-05.json) is 86% shield. Of those,
59% of all seats are silent custom shield bots, 10% speak the official
controller greeting, and boost, repair, cloak and pierce are 6%, 3%, 3% and
2%. The roster stands in for that field:

* custom shield star farmers: our own v5, v6, v7 (MAIN versions 5-7);
* the controller family: stock controller.js plus four fixed sc variants that
  model modified copies (they are guesses, chosen before tuning, never tuned);
* the other loadouts: rusher (boost), hunter (boost), sniper (pierce),
  edge (pierce), ambusher (cloak).

``HOLDOUT`` bots never enter a tuning table; the gates report them separately
as the leave-out check.
"""

from __future__ import annotations

import random

from tank.scripted.harness import REPO, Bot

BASE = REPO / "tank" / "baselines"
BOTS_DIR = REPO / "tank" / "scripted" / "bots"
SC = REPO / "tank" / "scripted" / "sc.js"


def _bot(name: str, path) -> Bot:
    return Bot(name, str(path))


ROSTER: dict[str, Bot] = {
    "controller": _bot("controller", BASE / "controller.js"),
    "rusher": _bot("rusher", BASE / "rusher.js"),
    "sniper": _bot("sniper", BASE / "sniper.js"),
    "ambusher": _bot("ambusher", BASE / "ambusher.js"),
    "v5": _bot("v5", BOTS_DIR / "v5.js"),
    "v6": _bot("v6", BOTS_DIR / "v6.js"),
    "v7": _bot("v7", BOTS_DIR / "v7.js"),
    "edge": _bot("edge", BOTS_DIR / "edge.js"),
    "hunter": _bot("hunter", BOTS_DIR / "hunter.js"),
}

# Modified-controller stand-ins. Fixed before any tuning run.
VARIANTS: dict[str, dict] = {
    "ctrl_tight": {"fireRange": 5, "approachR": 4, "holdR": 2},
    "ctrl_wide": {"fireRange": 10, "approachR": 9, "holdR": 4},
    "ctrl_turtle": {"approachR": 0, "skillHp": 3, "repairHp": 3},
    "ctrl_route": {"turnAware": 1, "stride": 2},
}
for _name, _p in VARIANTS.items():
    ROSTER[_name] = Bot(_name, str(SC), tuple(sorted(_p.items())))

HOLDOUT = ("ambusher", "edge")
CONTROLLER_FAMILY = ("controller", "controller", "ctrl_tight", "ctrl_wide", "ctrl_turtle", "ctrl_route")
# Field weights for the "field" table type, by the live loadout shares above.
FIELD = {
    "v5": 0.13,
    "v6": 0.13,
    "v7": 0.13,
    "controller": 0.12,
    "ctrl_tight": 0.05,
    "ctrl_wide": 0.05,
    "ctrl_turtle": 0.05,
    "ctrl_route": 0.05,
    "rusher": 0.08,
    "hunter": 0.06,
    "sniper": 0.06,
    "ambusher": 0.05,
    "edge": 0.04,
}
# Table types: [cand, v7, v6, v5] is our tier; ctrl is the controller-heavy tier above it.
MIXTURE = (("tier", 0.35), ("ctrl", 0.30), ("field", 0.35))


def sc(name: str, params: dict | None = None) -> Bot:
    return Bot(name, str(SC), tuple(sorted((params or {}).items())))


def draw_table(rng: random.Random, holdout: bool = False) -> tuple[str, list[str]]:
    """A table type and three opponent names. ``holdout`` False keeps HOLDOUT bots out."""
    r = rng.random()
    acc = 0.0
    kind = MIXTURE[-1][0]
    for name, w in MIXTURE:
        acc += w
        if r < acc:
            kind = name
            break
    if kind == "tier":
        return kind, ["v7", "v6", "v5"]
    if kind == "ctrl":
        return kind, [rng.choice(CONTROLLER_FAMILY) for _ in range(3)]
    names = [n for n in FIELD if holdout or n not in HOLDOUT]
    weights = [FIELD[n] for n in names]
    return kind, rng.choices(names, weights=weights, k=3)


def rotate(base: list, r: int) -> list:
    """Seat ``r`` gets ``base[0]``; the others keep their cyclic order (as tank.v8.gate_v7)."""
    return [base[(i - r) % 4] for i in range(4)]
