"""Derivative-free tuning of sc.js on simulated place. CPU only.

    python3 -m tank.scripted.tune screen --tables 128 --out runs/screen.json
    python3 -m tank.scripted.tune cma --gens 40 --tables 96 --out runs/cma [--resume]
    python3 -m tank.scripted.tune ablate --params tuned.json --tables 96 --seed-base 68000000 --out runs/ablate.json

Fitness is the candidate seat's mean place (1 best, 4 worst) over a set of
tables drawn from the tuning mixture (``tank.scripted.pool.draw_table`` with
the leave-out bots excluded): 35% [cand, v7, v6, v5], 30% [cand, three of
the controller family], 35% [cand, three field bots by live loadout share].
Each table is one match at a random seat. Nothing else enters the fitness:
no stars, kills, or shaping terms.

``screen`` moves one knob at a time off the controller defaults and plays
every variant and the stock controller on the same tables, so each variant's
delta is paired.

``cma`` runs CMA-ES (``tank.scripted.cmaes``) in the unit cube of
``tank.scripted.params.SPACE``, starting at the controller defaults. Every
generation draws fresh tables (seed stream TUNE_SEED_BASE, disjoint from the
gates); all lambda candidates, the current mean, and stock controller.js play
the same tables. Out-of-cube points are clipped and charged the squared
distance. ``state.json`` is rewritten each generation; ``--resume`` continues it.

``ablate`` reverts each tuned knob to its controller default, one at a time,
and plays every variant against the tuned set on the same tables.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np

from tank.scripted.cmaes import CMA
from tank.scripted.evaluate import mean, se
from tank.scripted.harness import Pool
from tank.scripted.params import DEFAULTS, SPACE, decode, diff, encode
from tank.scripted.pool import ROSTER, draw_table, rotate, sc

TUNE_SEED_BASE = 70_000_000
SCREEN_SEED_BASE = 69_000_000

SCREEN = (
    ("threatLook", 4), ("threatLook", 12), ("threatR", 0.4), ("threatR", 0.9),
    ("skillOnThreat", 0), ("skillHp", 0), ("skillHp", 3), ("skillRivalD", 4), ("oneCast", 1),
    ("dodge", 0), ("dodgeShielded", 1),
    ("fireRange", 4), ("fireRange", 10), ("fireCdMax", 0), ("fireCdMax", 3), ("fireAmmoMin", 2),
    ("skipGuarded", 1), ("skipShielded", 1),
    ("starSteps", 12), ("repairHp", 1), ("repairHp", 3), ("repairSteps", 8),
    ("ammoAt", 0), ("ammoAt", 1), ("ammoAt", 3), ("ammoSteps", 8),
    ("approachR", 0), ("approachR", 10), ("approachCenterR", 2), ("approachCenterR", 8), ("approachHpMin", 2),
    ("holdR", 1.5), ("holdR", 4), ("waitTicks", 1), ("waitTicks", 4), ("stride", 2),
    ("skillLineR", 4), ("hitFloor", 1), ("earlyNoTrade", 120), ("starRace", 1),
    ("repairFirstHp", 1), ("turnAware", 1), ("lineStep", 4), ("lowRetreatHp", 1), ("coverWait", 1),
)


def tables(seed_base: int, n: int) -> list[tuple]:
    out = []
    for i in range(n):
        rng = random.Random(seed_base + i)
        kind, opps = draw_table(rng, holdout=False)
        out.append((kind, opps, rng.randrange(4), seed_base + i))
    return out


def play_all(pool: Pool, bots: list, tabs: list[tuple], label: str) -> np.ndarray:
    """places[b, t] of bots[b] at table t; also returns the seat rows."""
    tasks = []
    for bi, b in enumerate(bots):
        for ti, (_kind, opps, r, src) in enumerate(tabs):
            tasks.append(((bi, ti), rotate([b] + [ROSTER[o] for o in opps], r), src))
    res = pool.run(tasks, label=label, every=60.0)
    places = np.zeros((len(bots), len(tabs)))
    rows = [[None] * len(tabs) for _ in bots]
    for (bi, ti), m in res.items():
        seat = m["seats"][tabs[ti][2]]
        places[bi, ti] = seat["place"]
        rows[bi][ti] = seat
    return places, rows


def _side(rows: list[dict]) -> dict:
    return {k: mean([r[k] for r in rows]) for k in ("stars", "kills", "deaths", "lives")} | {
        "errors": sum(r["errors"] for r in rows)
    }


def screen(pool: Pool, n_tables: int, seed_base: int) -> dict:
    tabs = tables(seed_base, n_tables)
    bots = [ROSTER["controller"]] + [sc(f"{k}={v}", {k: v}) for k, v in SCREEN]
    places, rows = play_all(pool, bots, tabs, "screen")
    ref = places[0]
    out = []
    for bi, (k, v) in enumerate(SCREEN, 1):
        d = list(places[bi] - ref)
        out.append({"knob": k, "value": v, "default": DEFAULTS[k], "mean_delta": mean(d), "se_delta": se(d), **_side(rows[bi])})
    out.sort(key=lambda r: r["mean_delta"])
    return {
        "design": "one knob off the defaults; every variant and stock controller on the same tables (paired)",
        "seed_base": seed_base,
        "tables": n_tables,
        "kinds": {k: sum(1 for t in tabs if t[0] == k) for k in ("tier", "ctrl", "field")},
        "controller": {"place": float(ref.mean()), **_side(rows[0])},
        "variants": out,
    }


def ablate(pool: Pool, params: dict, n_tables: int, seed_base: int) -> dict:
    """Revert each tuned knob to the controller default alone; paired against the tuned set."""
    tuned = diff(params)
    tabs = tables(seed_base, n_tables)
    bots = [sc("tuned", params), ROSTER["controller"]] + [sc(f"-{k}", {**params, k: DEFAULTS[k]}) for k in tuned]
    places, rows = play_all(pool, bots, tabs, "ablate")
    ref = places[0]
    out = []
    for bi, k in enumerate(tuned, 2):
        d = list(places[bi] - ref)
        out.append({"knob": k, "tuned": tuned[k], "default": DEFAULTS[k], "mean_delta": mean(d), "se_delta": se(d)})
    out.sort(key=lambda r: -r["mean_delta"])
    d_ctrl = list(places[1] - ref)
    return {
        "design": "each tuned knob reverted alone; every variant, the tuned set and stock controller on the same tables (paired, delta vs tuned)",
        "seed_base": seed_base,
        "tables": n_tables,
        "tuned": {"place": float(ref.mean()), **_side(rows[0])},
        "controller_minus_tuned": {"mean_delta": mean(d_ctrl), "se_delta": se(d_ctrl)},
        "reverts": out,
    }


def penalty(x: np.ndarray) -> float:
    return float(np.sum((x - np.clip(x, 0.0, 1.0)) ** 2))


def cma(pool: Pool, out: Path, gens: int, n_tables: int, sigma: float, popsize: int | None, seed: int, resume: bool) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    state_path = out / "state.json"
    if resume and state_path.exists():
        doc = json.loads(state_path.read_text())
        es = CMA.from_state(doc["es"])
        history = doc["history"]
    else:
        es = CMA(encode(DEFAULTS), sigma, popsize, seed)
        history = []
    t_start = time.perf_counter()
    while es.gen < gens:
        g = es.gen
        t0 = time.perf_counter()
        xs = es.ask()
        cands = [sc(f"g{g}c{i}", decode(x)) for i, x in enumerate(xs)]
        mean_bot = sc(f"g{g}mean", decode(es.mean))
        bots = cands + [mean_bot, ROSTER["controller"]]
        tabs = tables(TUNE_SEED_BASE + g * 10_000, n_tables)
        places, rows = play_all(pool, bots, tabs, f"gen {g}")
        fit = places[: len(cands)].mean(axis=1) + np.array([penalty(x) for x in xs])
        d_mean = list(places[len(cands)] - places[len(cands) + 1])
        best = int(np.argmin(fit))
        rec = {
            "gen": g,
            "sigma": es.sigma,
            "tables": n_tables,
            "fit_best": float(fit[best]),
            "fit_median": float(np.median(fit)),
            "mean_place": float(places[len(cands)].mean()),
            "controller_place": float(places[len(cands) + 1].mean()),
            "mean_minus_controller": mean(d_mean),
            "se_mean_minus_controller": se(d_mean),
            "mean_side": _side(rows[len(cands)]),
            "mean_params": diff(decode(es.mean)),
            "best_params": diff(decode(xs[best])),
            "seconds": time.perf_counter() - t0,
        }
        es.tell(xs, fit)
        rec["next_mean_params"] = diff(decode(es.mean))
        history.append(rec)
        state_path.write_text(json.dumps({"es": es.state(), "history": history}, indent=1))
        print(
            f"gen {g}: mean {rec['mean_place']:.3f} ctrl {rec['controller_place']:.3f} "
            f"d {rec['mean_minus_controller']:+.3f}±{rec['se_mean_minus_controller']:.3f} best {rec['fit_best']:.3f} "
            f"sigma {es.sigma:.3f} {rec['seconds']:.0f}s",
            flush=True,
        )
    final = decode(es.mean)
    summary = {
        "space": [k.name for k in SPACE],
        "gens": es.gen,
        "tables_per_gen": n_tables,
        "popsize": es.lam,
        "sigma0": sigma,
        "seed": seed,
        "seed_base": TUNE_SEED_BASE,
        "matches": sum(h["tables"] * (es.lam + 2) for h in history),
        "seconds": sum(h["seconds"] for h in history),
        "params": final,
        "params_vs_controller": diff(final),
    }
    (out / "final.json").write_text(json.dumps(summary, indent=1))
    print(f"done: {es.gen} generations in {time.perf_counter() - t_start:.0f}s this session", flush=True)
    return summary


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("screen", "cma", "ablate"))
    p.add_argument("--params", default=None, help="ablate: tuned params JSON (or a summary with a params field)")
    p.add_argument("--tables", type=int, default=96)
    p.add_argument("--gens", type=int, default=40)
    p.add_argument("--sigma", type=float, default=0.2)
    p.add_argument("--pop", type=int, default=None)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--seed-base", type=int, default=SCREEN_SEED_BASE)
    p.add_argument("--resume", action="store_true")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--out", required=True)
    args = p.parse_args(argv)
    with Pool(args.workers) as pool:
        if args.mode == "screen":
            rep = screen(pool, args.tables, args.seed_base)
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(json.dumps(rep, indent=1))
            for v in rep["variants"]:
                print(f"{v['knob']}={v['value']}: {v['mean_delta']:+.3f} ± {v['se_delta']:.3f}")
        elif args.mode == "ablate":
            doc = json.loads(Path(args.params).read_text())
            rep = ablate(pool, {k: v for k, v in doc.get("params", doc).items() if k in DEFAULTS}, args.tables, args.seed_base)
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(json.dumps(rep, indent=1))
            for v in rep["reverts"]:
                print(f"-{v['knob']} ({v['tuned']} -> {v['default']}): {v['mean_delta']:+.3f} ± {v['se_delta']:.3f}")
        else:
            cma(pool, Path(args.out), args.gens, args.tables, args.sigma, args.pop, args.seed, args.resume)
    return 0


if __name__ == "__main__":
    sys.exit(main())
