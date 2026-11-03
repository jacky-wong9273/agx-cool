"""TK-M6 paired sim gate of a candidate against MAIN v7, and the TK-M5 sim-fidelity check.

    python3 -m tank.v8.gate_v7 --cand runs/v812a/checkpoints/net_00/top1.pt --out gate.json
    python3 -m tank.v8.gate_v7 --cand v7 --seeds 20              # calibration (a): delta is 0
    python3 -m tank.v8.gate_v7 --cand tank/v8/exports/best.js    # calibration (b): must fail
    python3 -m tank.v8.gate_v7 --fidelity 200                    # TK-M5: v7 in sim

For each seed ``s`` and each rotation ``r`` (the candidate sits in seat r):

    A = rotate([cand, v7, v5, v6], r)
    B = rotate([v7', v7, v5, v6], r)

Both matches draw their match seed from ``Random(seed_base + s)``, so they
are the same map, spawns and pickups. ``v7'`` is a second, separately reset
copy of ``frozen/v7.js``. ``delta = place_A(cand) - place_B(v7')``,
tie-shared and 1-indexed; negative means the candidate placed better than
v7 would have in that seat. The unit of the SE is the seed (the mean over
its four rotations). The gate passes when ``n_seeds >= --min-seeds`` and
``mean + z * SE < 0``.

The 1-vs-3 table ``rotate([cand, v7, v7', v7''], r)`` is reported, not
gated. The matches use the held-eval path: ``train.play_round`` with
``greedy=True`` and the ``--full`` engine, map and shell rules. Rewards do
not enter either reading.

``--cand`` takes a ``.pt`` ParallelNet state dict (``top1.pt``, ``bc.pt``),
an exported ``.js`` module, or ``v7``. A ``.js`` candidate runs in the same
node bridge as the teachers. A ``.pt`` candidate's loadout is
``--cand-skill``, else the locked skill of the ``net_XX`` in its path.

Exit 0 on pass (or fidelity ok), 1 on fail, 2 on bad input.
"""

from __future__ import annotations

import argparse
import json
import math
import multiprocessing as mp
import random
import re
import sys
import time
from pathlib import Path

from tank.v8.constants import LOADOUTS, V810_V5, V810_V6, V812A_PICK_Z, V812A_V7, V89_SKILLS

FROZEN = Path(__file__).resolve().parent / "frozen"
V7_LIVE_PLACE = 2.435
V7_LIVE_STARS = 6.01
# Gate seeds. Training draws from Random(seed), the held eval from
# Random(seed + 10007 + offset) and Random(seed + 5000 + i); these streams
# start far from all of them.
GATE_SEED_BASE = 61_000_000
FIDELITY_SEED_BASE = 62_000_000
# League ids inside the gate. 0 is a .pt candidate; the rest are bridge slots.
V7B = 7
V7C = 8
CAND_JS = 9

_STATE: dict = {}


def gate_league(cand: str, skill: str):
    from tank.v8.train import League

    teachers = {
        V810_V5: ("v5", "shield", "v5.js"),
        V810_V6: ("v6", "shield", "v6.js"),
        V812A_V7: ("v7", "shield", "v7.js"),
        V7B: ("v7'", "shield", "v7.js"),
        V7C: ("v7''", "shield", "v7.js"),
    }
    n_nets = 0
    skills: tuple = ()
    if cand == "v7":
        teachers[CAND_JS] = ("cand", "shield", "v7.js")
    elif cand.endswith(".js"):
        teachers[CAND_JS] = ("cand", "shield", str(Path(cand).resolve()))
    else:
        n_nets = 1
        skills = (skill,)
    return League(
        name="gate-v7",
        n_nets=n_nets,
        n_locked=n_nets,
        n_bots=CAND_JS + 1,
        skills=skills,
        teachers=teachers,
        edge=-1,
        hunter=-1,
        v5=V810_V5,
        v6=V810_V6,
        v7=V812A_V7,
    )


def cand_id(cand: str) -> int:
    return CAND_JS if cand == "v7" or cand.endswith(".js") else 0


def infer_skill(cand: str, skill: str | None) -> str:
    if skill:
        if skill not in LOADOUTS:
            raise SystemExit(f"--cand-skill must be one of {', '.join(LOADOUTS)}, got {skill}")
        return skill
    if cand == "v7" or cand.endswith(".js"):
        return "shield"
    found = re.search(r"net_(\d\d)", str(cand))
    if found and int(found.group(1)) < len(V89_SKILLS):
        return V89_SKILLS[int(found.group(1))]
    raise SystemExit("a .pt candidate outside net_XX/ needs --cand-skill")


def rotate(base: list[int], r: int) -> list[int]:
    """Seat ``r`` gets ``base[0]``; the others keep their cyclic order."""
    return [base[(i - r) % 4] for i in range(4)]


def _init(cand: str, skill: str, ticks: int) -> None:
    import torch

    from tank.v8.features import feature_dim
    from tank.v8.model import ParallelNet
    from tank.v8.train import FrozenPool, apply_defaults, parse_args

    torch.set_num_threads(1)
    args = parse_args(["--full", "--ticks", str(ticks), "--device", "cpu"])
    apply_defaults(args)
    league = gate_league(cand, skill)
    nets = []
    if league.n_nets:
        net = ParallelNet(feature_dim())
        net.load_state_dict(torch.load(cand, map_location="cpu", weights_only=True))
        net.eval()
        nets.append(net)
    _STATE.update(args=args, league=league, nets=nets, pool=FrozenPool(league))


def _play(bots: list[int], src: int) -> dict:
    from tank.v8.train import play_round

    _traj, stats = play_round(
        _STATE["nets"],
        _STATE["pool"],
        random.Random(src),
        _STATE["args"],
        "cpu",
        greedy=True,
        groups=[list(bots)],
        league=_STATE["league"],
    )
    return stats[0]


def _seat(stat: dict, seat: int) -> dict:
    row = stat["seats"][seat]
    return {
        "place": float(stat["shared_places"][seat]) + 1.0,
        "stars": int(row["stars"]),
        "kills": int(row["kills"]),
        "score": int(row["score"]),
    }


def _gate_task(task: tuple) -> dict:
    s, src, cid, one_v_three = task
    rows = []
    for r in range(4):
        a = _play(rotate([cid, V812A_V7, V810_V5, V810_V6], r), src)
        b = _play(rotate([V7B, V812A_V7, V810_V5, V810_V6], r), src)
        if a["match_seed"] != b["match_seed"]:
            raise RuntimeError(f"seed {s} rotation {r}: A and B drew different match seeds")
        ca, cb = _seat(a, r), _seat(b, r)
        rows.append(
            {
                "seed": s,
                "rot": r,
                "match_seed": int(a["match_seed"]),
                "delta": ca["place"] - cb["place"],
                "cand": ca,
                "v7_same_seat": cb,
            }
        )
    trio = []
    if one_v_three:
        for r in range(4):
            m = _play(rotate([cid, V812A_V7, V7B, V7C], r), src)
            trio.append({"seed": s, "rot": r, **_seat(m, r)})
    return {"seed": s, "rows": rows, "trio": trio}


def _fidelity_task(task: tuple) -> dict:
    i, src = task
    r = i % 4
    bots = rotate([V812A_V7, V810_V5, V810_V6, V7B], r)
    m = _play(bots, src)
    out = {}
    for seat, bot in enumerate(bots):
        name = {V812A_V7: "v7", V7B: "v7", V810_V5: "v5", V810_V6: "v6"}[bot]
        out.setdefault(name, []).append(_seat(m, seat))
    return {"i": i, "match_seed": int(m["match_seed"]), "by": out}


def _run(tasks, fn, init_args, workers: int, label: str) -> list:
    t0 = time.perf_counter()
    out = []
    if workers <= 1:
        _init(*init_args)
        try:
            for k, task in enumerate(tasks, 1):
                out.append(fn(task))
                if k % 10 == 0 or k == len(tasks):
                    print(f"{label} {k}/{len(tasks)}  {time.perf_counter() - t0:.0f}s", flush=True)
        finally:
            _STATE["pool"].close()
        return out
    ctx = mp.get_context("spawn")
    with ctx.Pool(workers, initializer=_init, initargs=init_args) as pool:
        for k, row in enumerate(pool.imap(fn, tasks), 1):
            out.append(row)
            if k % 10 == 0 or k == len(tasks):
                print(f"{label} {k}/{len(tasks)}  {time.perf_counter() - t0:.0f}s", flush=True)
    return out


def _mean(xs):
    return sum(xs) / len(xs) if xs else None


def _se(xs):
    if len(xs) < 2:
        return None
    m = sum(xs) / len(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1) / len(xs))


def summarize_gate(results: list[dict], z: float, min_seeds: int) -> dict:
    """Seed-clustered mean and SE of delta, the pass rule, and the side readings."""
    per_seed = [_mean([row["delta"] for row in res["rows"]]) for res in results]
    rows = [row for res in results for row in res["rows"]]
    trio = [row for res in results for row in res["trio"]]
    mean = _mean(per_seed)
    se = _se(per_seed)
    ucb = None if mean is None or se is None else mean + z * se
    passed = bool(len(per_seed) >= min_seeds and ucb is not None and ucb < 0.0)
    if mean is not None and se == 0.0 and mean < 0.0 and len(per_seed) >= min_seeds:
        passed = True
    return {
        "n_seeds": len(per_seed),
        "n_pairs": len(rows),
        "mean_delta": mean,
        "se_delta": se,
        "z": z,
        "ucb_delta": ucb,
        "min_seeds": min_seeds,
        "pass": passed,
        "delta_by_rotation": [_mean([row["delta"] for row in rows if row["rot"] == r]) for r in range(4)],
        "cand_place": _mean([row["cand"]["place"] for row in rows]),
        "v7_same_seat_place": _mean([row["v7_same_seat"]["place"] for row in rows]),
        "cand_stars": _mean([row["cand"]["stars"] for row in rows]),
        "v7_same_seat_stars": _mean([row["v7_same_seat"]["stars"] for row in rows]),
        "cand_kills": _mean([row["cand"]["kills"] for row in rows]),
        "v7_same_seat_kills": _mean([row["v7_same_seat"]["kills"] for row in rows]),
        "one_v_three": {
            "n": len(trio),
            "mean_place": _mean([row["place"] for row in trio]),
            "se_place": _se([row["place"] for row in trio]),
            "stars": _mean([row["stars"] for row in trio]),
            "kills": _mean([row["kills"] for row in trio]),
        },
    }


def summarize_fidelity(results: list[dict]) -> dict:
    """TK-M5 falsifier, read as: v7 collects at least half its live stars and places at or above the table mean."""
    out = {"n_matches": len(results)}
    for name in ("v7", "v5", "v6"):
        rows = [row for res in results for row in res["by"].get(name, [])]
        out[name] = {
            "n": len(rows),
            "mean_place": _mean([row["place"] for row in rows]),
            "se_place": _se([row["place"] for row in rows]),
            "stars": _mean([row["stars"] for row in rows]),
            "kills": _mean([row["kills"] for row in rows]),
            "last_rate": _mean([1.0 if row["place"] >= 4.0 else 0.0 for row in rows]),
        }
    v7 = out["v7"]
    out["live_v7"] = {"mean_place": V7_LIVE_PLACE, "stars": V7_LIVE_STARS}
    out["ok_rule"] = "v7 stars/match >= 0.5 * live 6.01 and v7 mean place <= 2.5"
    out["ok"] = bool(
        v7["stars"] is not None and v7["stars"] >= 0.5 * V7_LIVE_STARS and v7["mean_place"] <= 2.5
    )
    return out


def parse(argv=None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cand", default=None, help="a .pt ParallelNet state dict, an exported .js, or v7")
    p.add_argument("--cand-skill", default=None, help=f"loadout of a .pt candidate ({', '.join(LOADOUTS)})")
    p.add_argument("--seeds", type=int, default=200, help="seeds; each plays 4 rotations of A and B")
    p.add_argument("--min-seeds", type=int, default=200, help="the pass rule needs at least this many")
    p.add_argument("--one-v-three", type=int, default=50, help="seeds of the reported [cand, v7, v7, v7] table")
    p.add_argument("--seed-base", type=int, default=None)
    p.add_argument("--z", type=float, default=V812A_PICK_Z)
    p.add_argument("--ticks", type=int, default=1200)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--fidelity", type=int, default=0, help="TK-M5: play this many [v7, v5, v6, v7'] matches instead")
    p.add_argument("--out", default=None, help="write the JSON summary and rows here")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse(argv)
    if args.fidelity:
        base = FIDELITY_SEED_BASE if args.seed_base is None else args.seed_base
        tasks = [(i, base + i) for i in range(args.fidelity)]
        results = _run(tasks, _fidelity_task, ("v7", "shield", args.ticks), args.workers, "fidelity")
        summary = summarize_fidelity(results)
        report = {"mode": "fidelity", "seed_base": base, "ticks": args.ticks, "summary": summary, "rows": results}
        ok = summary["ok"]
    else:
        if not args.cand:
            print("--cand is required unless --fidelity", file=sys.stderr)
            return 2
        cand = args.cand
        if cand != "v7" and not Path(cand).is_file():
            print(f"--cand {cand}: no such file", file=sys.stderr)
            return 2
        skill = infer_skill(cand, args.cand_skill)
        base = GATE_SEED_BASE if args.seed_base is None else args.seed_base
        cid = cand_id(cand)
        tasks = [(s, base + s, cid, s < args.one_v_three) for s in range(args.seeds)]
        results = _run(tasks, _gate_task, (cand, skill, args.ticks), args.workers, "gate")
        summary = summarize_gate(results, args.z, args.min_seeds)
        report = {
            "mode": "gate",
            "cand": cand,
            "cand_skill": skill,
            "seed_base": base,
            "ticks": args.ticks,
            "v7_sha256": _sha256(FROZEN / "v7.js"),
            "cand_sha256": _sha256(FROZEN / "v7.js" if cand == "v7" else Path(cand)),
            "summary": summary,
            "rows": results,
        }
        ok = summary["pass"]
    print(json.dumps(report["summary"], indent=2))
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(report, indent=1))
    return 0 if ok else 1


def _sha256(path: Path) -> str:
    import hashlib

    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    sys.exit(main())
