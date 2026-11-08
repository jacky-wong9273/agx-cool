"""Freeze check: the slim harness reproduces the v8.12a trainer's held-eval matches exactly.

    TANK_V812_TREE=/path/to/train-tank-v8.12-checkout python3 -m tank.scripted.freeze_check --seeds 8

For each gate seed (``tank.v8.gate_v7.GATE_SEED_BASE`` + s) and rotation,
the gate's three tables ``[cand, v7, v5, v6]``, ``[v7', v7, v5, v6]`` and
``[cand, v7, v7', v7'']`` are played twice, with ``--cand`` (default stock controller.js)
as the candidate: once through ``tank.v8.train.play_round`` in the v8.12 tree (its
own engine, frozen bridge and v812a reward sheet), once through
``tank.scripted.harness.play``. The match seed and every seat's place,
score, stars, kills, deaths, lives, shots, final hp, alive ticks and loadout
must agree. Needs torch for the trainer import.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
from pathlib import Path

from tank.scripted.harness import Bridge, play
from tank.scripted.pool import ROSTER, rotate

FIELDS = ("place", "score", "stars", "kills", "deaths", "lives", "shots", "hp", "alive_ticks", "loadout")
GATE_SEED_BASE = 61_000_000
TABLES = (("cand", "v7", "v5", "v6"), ("v7b", "v7", "v5", "v6"), ("cand", "v7", "v7b", "v7c"))
NAMES = {"cand": "controller", "v7": "v7", "v7b": "v7", "v7c": "v7", "v5": "v5", "v6": "v6"}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--tree", default=None, help="v8.12 checkout (else $TANK_V812_TREE)")
    p.add_argument("--seeds", type=int, default=8)
    p.add_argument("--cand", default="controller", help="roster name of the candidate seat")
    p.add_argument("--out", default=None)
    args = p.parse_args(argv)
    tree = Path(args.tree or os.environ.get("TANK_V812_TREE", ""))
    if not (tree / "tank" / "v8" / "train.py").is_file():
        print("set --tree or TANK_V812_TREE to a train/tank-v8.12 checkout", file=sys.stderr)
        return 2
    import tank

    tank.__path__.append(str(tree / "tank"))
    from tank.v8 import gate_v7
    from tank.v8.train import FrozenPool, apply_defaults, parse_args, play_round

    targs = parse_args(["--full", "--ticks", "1200", "--device", "cpu"])
    apply_defaults(targs)
    names = dict(NAMES, cand=args.cand)
    league = gate_v7.gate_league(str(ROSTER[args.cand].file), "shield")
    ids = {
        "cand": gate_v7.CAND_JS,
        "v7": gate_v7.V812A_V7,
        "v7b": gate_v7.V7B,
        "v7c": gate_v7.V7C,
        "v5": gate_v7.V810_V5,
        "v6": gate_v7.V810_V6,
    }
    tpool = FrozenPool(league)
    bridge = Bridge()
    rows = []
    try:
        for s in range(args.seeds):
            src = GATE_SEED_BASE + s
            for r in range(4):
                for table in TABLES:
                    seats = rotate(list(table), r)
                    _traj, stats = play_round(
                        [], tpool, random.Random(src), targs, "cpu", greedy=True,
                        groups=[[ids[x] for x in seats]], league=league,
                    )
                    t = stats[0]
                    tv = [{f: t["seats"][i][f] for f in FIELDS if f != "place"} for i in range(4)]
                    for i in range(4):
                        tv[i]["place"] = float(t["shared_places"][i]) + 1.0
                    h = play(bridge, [ROSTER[names[x]] for x in seats], src)
                    hv = [{f: h["seats"][i][f] for f in FIELDS} for i in range(4)]
                    same = tv == hv and int(t["match_seed"]) == h["match_seed"]
                    rows.append({"src": src, "rot": r, "seats": seats, "same": same, "trainer": tv, "harness": hv})
            print(f"seed {s}: {sum(x['same'] for x in rows)}/{len(rows)} identical", flush=True)
    finally:
        tpool.close()
        bridge.close()
    bad = sum(not x["same"] for x in rows)
    summary = {"cand": args.cand, "matches": len(rows), "identical": len(rows) - bad, "fields": list(FIELDS), "seed_base": GATE_SEED_BASE}
    print(json.dumps(summary))
    if args.out:
        Path(args.out).write_text(json.dumps({"summary": summary, "rows": rows}, indent=1))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
