"""Terrain complexity against outcome on official MAIN traces, as pre-declared in PREREG.md.

Reads own-seat ``training.jsonl`` exports and job json only. No weights, no network, no API.

    python3 docs/tank/traces/2026-12-03_terrain_review/terrain.py maps > maps.json
    python3 docs/tank/traces/2026-12-03_terrain_review/terrain.py outcomes > terrain.json
    python3 docs/tank/traces/2026-12-03_terrain_review/terrain.py explore > explore.json   # not pre-declared
    python3 docs/tank/traces/2026-12-03_terrain_review/terrain.py debug     # v11 only; not evidence

``maps`` reads the first observation of each export and the training seeds; it computes no outcome.
"""

from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from tank.sim import mapgen  # noqa: E402
from tank.sim.rules import OPAQUE, PASSABLE  # noqa: E402
from tank.v10 import splits  # noqa: E402
from tank.v10.clones import parse  # noqa: E402
from tank.v10.official import place_of  # noqa: E402

V11 = "f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a"
V12 = "0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe"
V13 = "3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04"
CORPORA = {
    "v12_1dec": ("docs/tank/traces/2026-12-01_08hkt", "", V12, "v12"),
    "v12_2dec": ("docs/tank/traces/2026-12-03_08hkt", os.path.join("excluded", "v12"), V12, "v12"),
    "v13_2dec": ("docs/tank/traces/2026-12-03_08hkt", "", V13, "v13"),
}
DEBUG = {"v11_1dec": ("docs/tank/traces/2026-12-01_08hkt", os.path.join("excluded", "v11"), V11, "v11")}
N = 21
BLOCKED = "sbmw"
SPAWN, CENTRE = (2, 2), (10, 10)
STALL_TICKS = 8
TRAIN_FIRST, TRAIN_STEP, TRAIN_N = 2_500_000, 600, 4000
MEASURES = ("C", "S1", "S2", "S3", "S4")
OUTCOMES = ("place", "win", "fourth", "deaths", "eliminated", "stars", "star_none", "first_star_tick", "kills", "points",
            "rejected_go_per_100", "blocked_terrain_per_100", "blocked_tank_per_100", "stalled_go_share")  # fmt: skip


# ---- map measures


def _bfs_all(passable: np.ndarray, cells: list[tuple[int, int]]) -> np.ndarray:
    """Route length from every cell in ``cells`` to every grid cell (-1 unreachable), 4-neighbour, all sources at once."""
    s = len(cells)
    xs = np.array([c[0] for c in cells])
    ys = np.array([c[1] for c in cells])
    reach = np.zeros((s, N, N), bool)
    dist = np.full((s, N, N), -1, np.int32)
    reach[np.arange(s), ys, xs] = True
    dist[np.arange(s), ys, xs] = 0
    frontier, t = reach.copy(), 0
    while frontier.any():
        t += 1
        nb = np.zeros_like(frontier)
        nb[:, 1:, :] |= frontier[:, :-1, :]
        nb[:, :-1, :] |= frontier[:, 1:, :]
        nb[:, :, 1:] |= frontier[:, :, :-1]
        nb[:, :, :-1] |= frontier[:, :, 1:]
        new = nb & passable[None] & ~reach
        dist[new] = t
        reach |= new
        frontier = new
    return dist


def measures(grid: list[str]) -> dict:
    inner = [grid[y][x] for y in range(1, N - 1) for x in range(1, N - 1)]
    k = len(inner)
    passable = np.array([[t in PASSABLE for t in row] for row in grid])
    d0 = _bfs_all(passable, [SPAWN])[0]
    comp = [(x, y) for y in range(N) for x in range(N) if d0[y, x] >= 0]
    d = _bfs_all(passable, comp)
    xs = np.array([c[0] for c in comp])
    ys = np.array([c[1] for c in comp])
    route = d[:, ys, xs].astype(float)
    manhattan = np.abs(xs[:, None] - xs[None, :]) + np.abs(ys[:, None] - ys[None, :])
    off = manhattan > 0
    return {
        "C": sum(t in BLOCKED for t in inner) / k,
        "S1": float((route[off] / manhattan[off]).mean()),
        "S2": sum(t in OPAQUE for t in inner) / k,
        "S3": int(d0[CENTRE[1], CENTRE[0]]),
        "S4": sum(t == "g" for t in inner) / k,
    }


# ---- one match


def _alive(obs: dict, seat: int) -> bool:
    for s, _points, _lives, alive in obs.get("board") or []:
        if s == seat:
            return bool(alive)
    return False


def _has(row: dict, kind: str) -> bool:
    return any(c.get("type") == kind for c in (row.get("applied_action") or {}).get("commands") or [])


def eliminated(reason: str, winner: int, seat: int, steps: int, last: dict) -> bool:
    """``review.py`` rule: last_standing ends with every seat but the winner out; a time_limit seat called last more
    than 40 ticks before the end with at most one life was out."""
    if reason == "last_standing":
        return winner != seat
    return steps - last["tick"] > 40 and last["me"]["lives"] <= 1


def outcomes(p: dict, rel: str) -> dict:
    rows, seat = p["rows"], p["seat"]
    obs = [r["observation"] for r in rows]
    out = p["outcome"]
    last = obs[-1]
    me = last["me"]
    place = place_of(p)
    first_star = died_at = None
    rejected: Counter = Counter()
    for i, o in enumerate(obs):
        for e in o.get("events") or []:
            if not isinstance(e, list) or not e:
                continue
            if e[0] == "pickup" and len(e) > 1 and e[1] == "star" and first_star is None:
                first_star = {"tick": o["tick"], "line": i + 2}
            elif e[0] == "died" and died_at is None:
                died_at = {"tick": o["tick"], "line": i + 2, "killer": e[1] if len(e) > 1 else None}
            elif e[0] == "rejected" and len(e) > 2 and e[1] == "go":
                rejected[e[2]] += 1
    go_rows = stalled = 0
    first_stall = None
    j = 0
    for i, o in enumerate(obs):
        if not (_alive(o, seat) and _has(rows[i], "go")):
            continue
        j = max(j, i + 1)
        while j < len(obs) and obs[j]["tick"] < o["tick"] + STALL_TICKS:
            j += 1
        if j >= len(obs):
            break
        go_rows += 1
        later = obs[j]
        if later["me"]["cell"] == o["me"]["cell"] and later["me"]["deaths"] == o["me"]["deaths"]:
            stalled += 1
            if first_stall is None:
                first_stall = {"tick": o["tick"], "line": i + 2, "cell": o["me"]["cell"], "later_tick": later["tick"], "later_line": j + 2}
    n = len(rows)
    return {
        "place": place, "win": int(place == 1), "fourth": int(place == 4),
        "deaths": me["deaths"], "eliminated": int(eliminated(out.get("reason"), out.get("winner"), seat, out.get("steps", 1200), last)),
        "stars": me["stars"], "star_none": int(first_star is None), "first_star_tick": first_star["tick"] if first_star else None,
        "kills": me["kills"], "points": me["score"],
        "rejected_go_per_100": 100 * sum(rejected.values()) / n, "blocked_terrain_per_100": 100 * rejected["blocked_terrain"] / n,
        "blocked_tank_per_100": 100 * rejected["blocked_tank"] / n,
        "stalled_go_share": stalled / go_rows if go_rows else None,
        "rows": n, "go_rows": go_rows, "stalled_rows": stalled, "rejected_go": dict(rejected),
        "reason": out.get("reason"), "steps": out.get("steps"),
        "at": {"file": rel, "first_star": first_star, "first_death": died_at, "first_stall": first_stall,
               "last_row": {"line": n + 1, "tick": last["tick"]}},
    }  # fmt: skip


def load(name: str, spec: tuple, with_outcomes: bool) -> tuple[list[dict], dict]:
    root, sub, code_hash, actor = spec
    base = os.path.join(REPO, root, sub)
    out, skipped = [], Counter()
    for fname in sorted(os.listdir(os.path.join(base, "training"))):
        path = os.path.join(base, "training", fname)
        with open(path, "rb") as f:
            p = parse(f.read())
        if p.get("problem"):
            skipped[p["problem"]] += 1
            continue
        if (p.get("who") or {}).get("source_hash") != code_hash:
            skipped["other source_hash"] += 1
            continue
        rel = os.path.relpath(path, REPO)
        first = p["rows"][0]["observation"]
        grid = first.get("map")
        seed = p["meta"]["seed"]
        gen, attempt = mapgen.generate(seed, first.get("size", N))
        rec = {"job_id": p["meta"]["job_id"], "corpus": name, "actor": actor, "file": rel, "seed": seed,
               "map_line": 2, "map_matches_generator": grid == gen, "generator_attempt": attempt, **measures(grid)}  # fmt: skip
        if with_outcomes:
            rec.update(outcomes(p, rel))
        out.append(rec)
    out.sort(key=lambda m: m["job_id"])
    return out, dict(skipped)


# ---- statistics


def mean_se(x) -> dict:
    x = np.asarray([v for v in x if v is not None], float)
    n = len(x)
    if n == 0:
        return {"n": 0, "mean": None, "se": None}
    sd = float(x.std(ddof=1)) if n > 1 else float("nan")
    return {"n": n, "mean": float(x.mean()), "se": sd / math.sqrt(n) if n > 1 else None}


def quantiles(x) -> dict:
    x = np.asarray(x, float)
    return {"n": len(x), "mean": float(x.mean()), "sd": float(x.std(ddof=1)),
            **{f"q{int(q * 100):02d}": float(np.quantile(x, q)) for q in (0.01, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99)},
            "min": float(x.min()), "max": float(x.max())}  # fmt: skip


def ols_hc1(y, cols: dict) -> dict:
    """OLS of y on an intercept and ``cols``; HC1 robust standard errors; normal 95% intervals."""
    y = np.asarray(y, float)
    names = ["intercept", *cols]
    x = np.column_stack([np.ones(len(y)), *[np.asarray(v, float) for v in cols.values()]])
    n, k = x.shape
    xtx_inv = np.linalg.inv(x.T @ x)
    beta = xtx_inv @ x.T @ y
    resid = y - x @ beta
    meat = (x * resid[:, None] ** 2).T @ x
    cov = xtx_inv @ meat @ xtx_inv * n / (n - k)
    se = np.sqrt(np.diag(cov))
    return {nm: {"coef": float(b), "se": float(s), "z": float(b / s), "ci95": [float(b - 1.96 * s), float(b + 1.96 * s)],
                 "p_two_sided": float(math.erfc(abs(b / s) / math.sqrt(2)))} for nm, b, s in zip(names, beta, se)} | {"n": n}  # fmt: skip


def ks(a, b) -> dict:
    """Two-sample Kolmogorov-Smirnov statistic and its asymptotic p value."""
    a, b = np.sort(np.asarray(a, float)), np.sort(np.asarray(b, float))
    grid = np.concatenate([a, b])
    d = float(np.max(np.abs(np.searchsorted(a, grid, "right") / len(a) - np.searchsorted(b, grid, "right") / len(b))))
    lam = math.sqrt(len(a) * len(b) / (len(a) + len(b))) * d
    p = 2 * sum((-1) ** (k - 1) * math.exp(-2 * k * k * lam * lam) for k in range(1, 101))
    return {"D": d, "p": float(min(1.0, max(0.0, p))), "n_official": len(a), "n_training": len(b)}


def holm(ps: dict) -> dict:
    order = sorted(ps, key=ps.get)
    out, run = {}, 0.0
    for i, k in enumerate(order):
        run = max(run, min(1.0, (len(order) - i) * ps[k]))
        out[k] = run
    return out


def tercile(c: float, cuts: tuple[float, float]) -> int:
    return 0 if c <= cuts[0] else 1 if c <= cuts[1] else 2


def diff(a, b) -> dict:
    a = np.asarray([v for v in a if v is not None], float)
    b = np.asarray([v for v in b if v is not None], float)
    se = math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    d = float(a.mean() - b.mean())
    return {"diff": d, "se": se, "z": d / se if se else None, "ci95": [d - 1.96 * se, d + 1.96 * se]}


# ---- reports


def training_maps() -> list[dict]:
    out = []
    for k in range(TRAIN_N):
        seed = splits.seed("train", TRAIN_FIRST + k * TRAIN_STEP)
        grid, _ = mapgen.generate(seed, N)
        out.append({"seed": seed, **measures(grid)})
    return out


def maps_report(ms: list[dict], skipped: dict) -> dict:
    cs = [m["C"] for m in ms]
    cuts = tuple(float(q) for q in np.quantile(cs, [1 / 3, 2 / 3]))
    train = training_maps()
    by_actor = {a: {k: quantiles([m[k] for m in ms if m["actor"] == a]) for k in MEASURES} for a in sorted({m["actor"] for m in ms})}
    zc = np.asarray(cs)
    return {
        "matches": len(ms), "by_corpus": dict(Counter(m["corpus"] for m in ms)), "skipped": skipped,
        "map_matches_generator": sum(m["map_matches_generator"] for m in ms),
        "map_mismatches": [{"job_id": m["job_id"], "file": m["file"], "line": 2} for m in ms if not m["map_matches_generator"]],
        "official": {k: quantiles([m[k] for m in ms]) for k in MEASURES}, "official_by_actor": by_actor,
        "correlation_with_C": {k: float(np.corrcoef(zc, [m[k] for m in ms])[0, 1]) for k in MEASURES if k != "C"},
        "tercile_cuts_C": list(cuts), "tercile_counts": dict(Counter(str(tercile(c, cuts)) for c in cs)),
        "training": {"seeds": f"splits.seed('train', {TRAIN_FIRST} + k * {TRAIN_STEP}), k < {TRAIN_N}",
                     **{k: quantiles([t[k] for t in train]) for k in MEASURES}},
        "official_vs_training_ks": {k: ks([m[k] for m in ms], [t[k] for t in train]) for k in MEASURES},
        "official_C_above_training_q99": int(sum(c > np.quantile([t["C"] for t in train], 0.99) for c in cs)),
        "extremes": {"most_blocked": [{k: m[k] for k in ("job_id", "corpus", "file", "map_line", "seed", "C", "S1")}
                                      for m in sorted(ms, key=lambda m: -m["C"])[:3]],
                     "least_blocked": [{k: m[k] for k in ("job_id", "corpus", "file", "map_line", "seed", "C", "S1")}
                                       for m in sorted(ms, key=lambda m: m["C"])[:3]]},
    }  # fmt: skip


def outcome_report(ms: list[dict], skipped: dict) -> dict:
    rep = maps_report(ms, skipped)
    cuts = tuple(rep["tercile_cuts_C"])
    c = np.asarray([m["C"] for m in ms])
    z = {k: (np.asarray([m[k] for m in ms], float) - np.mean([m[k] for m in ms])) / np.std([m[k] for m in ms], ddof=1) for k in MEASURES}
    actors = sorted({m["actor"] for m in ms})
    v13 = [int(m["actor"] == "v13") for m in ms]

    def cols(i_ok: list[int], **named) -> dict:
        out = {k: [v[i] for i in i_ok] for k, v in named.items()}
        if len(actors) > 1:
            out["v13"] = [v13[i] for i in i_ok]
        return out

    every = list(range(len(ms)))
    place = [m["place"] for m in ms]
    primary = ols_hc1(place, cols(every, zC=z["C"]))
    per_actor = {}
    for a in actors:
        idx = [i for i, m in enumerate(ms) if m["actor"] == a]
        per_actor[a] = ols_hc1([place[i] for i in idx], {"zC": z["C"][idx]})
    secondary = {k: ols_hc1(place, cols(every, **{f"z{k}": z[k]})) for k in ("S1", "S2", "S3", "S4")}
    adj = holm({k: v[f"z{k}"]["p_two_sided"] for k, v in secondary.items()})
    slopes = {}
    for o in OUTCOMES:
        ok = [i for i, m in enumerate(ms) if m[o] is not None]
        y = [ms[i][o] for i in ok]
        slopes[o] = ols_hc1(y, cols(ok, zC=z["C"]))["zC"] if len(set(y)) > 1 else None
    terc = {}
    groups = [("pooled", lambda m: True)] + [(a, lambda m, a=a: m["actor"] == a) for a in actors]
    for group, sel in groups:
        g = [m for m in ms if sel(m)]
        bins = {b: [m for m in g if tercile(m["C"], cuts) == b] for b in (0, 1, 2)}
        terc[group] = {
            "bins": {str(b): {"matches": len(v), "C": mean_se([m["C"] for m in v]),
                              "places": {str(k): sum(m["place"] == k for m in v) for k in (1, 2, 3, 4)},
                              **{o: mean_se([m[o] for m in v]) for o in OUTCOMES}} for b, v in bins.items()},
            "high_minus_low": {o: diff([m[o] for m in bins[2]], [m[o] for m in bins[0]]) for o in OUTCOMES},
        }  # fmt: skip
    pos = primary["zC"]
    supported = pos["coef"] > 0 and pos["ci95"][0] > 0
    same_sign = len({per_actor[a]["zC"]["coef"] > 0 for a in actors}) == 1 if len(actors) > 1 else None
    stalls = [m for m in ms if m["at"]["first_stall"]]
    return {
        **rep,
        "primary": {"model": "place ~ 1 + z(C) + v13, HC1", **primary,
                    "supported": supported, "rule": "slope > 0 and its 95% interval above 0 (PREREG.md, test 1)"},
        "per_actor": per_actor, "same_sign_v12_v13": same_sign,
        "secondary_measures": {k: {**v, "holm_p": adj[k]} for k, v in secondary.items()},
        "outcome_slopes_on_zC": slopes, "terciles": terc,
        "place_sd": float(np.std(place, ddof=1)), "c_sd": float(np.std(c, ddof=1)),
        "path": {"rejected_go_total": dict(sum((Counter(m["rejected_go"]) for m in ms), Counter())),
                 "go_rows": sum(m["go_rows"] for m in ms), "stalled_rows": sum(m["stalled_rows"] for m in ms),
                 "decision_rows": sum(m["rows"] for m in ms),
                 "first_stall_examples": [{"job_id": m["job_id"], "file": m["file"], **m["at"]["first_stall"], "C": m["C"]}
                                          for m in sorted(stalls, key=lambda m: -m["C"])[:5]]},
        "matches_table": [{k: m[k] for k in ("job_id", "actor", "corpus", "file", "seed", *MEASURES, *OUTCOMES, "rows", "go_rows",
                                              "stalled_rows", "reason", "steps")} | {"at": m["at"]} for m in ms],
    }  # fmt: skip


def stall_kinds(p: dict) -> Counter:
    """Exploratory, not in PREREG.md: each stalled-go row as ``reversal`` (the cell changed and came back before t + 8)
    or ``static`` (it never left), and static rows with a ``blocked_tank`` rejection in the window."""
    rows, seat = p["rows"], p["seat"]
    obs = [r["observation"] for r in rows]
    out: Counter = Counter()
    j = 0
    for i, o in enumerate(obs):
        if not (_alive(o, seat) and _has(rows[i], "go")):
            continue
        j = max(j, i + 1)
        while j < len(obs) and obs[j]["tick"] < o["tick"] + STALL_TICKS:
            j += 1
        if j >= len(obs):
            break
        if obs[j]["me"]["cell"] != o["me"]["cell"] or obs[j]["me"]["deaths"] != o["me"]["deaths"]:
            continue
        moved = any(obs[k]["me"]["cell"] != o["me"]["cell"] for k in range(i + 1, j))
        if moved:
            out["reversal"] += 1
        else:
            out["static"] += 1
            if any(e[:3] == ["rejected", "go", "blocked_tank"] for k in range(i + 1, j + 1) for e in obs[k].get("events") or []):
                out["static_blocked_tank"] += 1
    return out


def explore() -> dict:
    """Exploratory follow-ups to the pre-declared result (PREREG.md lists none of them)."""
    ms = []
    for name, spec in CORPORA.items():
        root, sub, code_hash, actor = spec
        base = os.path.join(REPO, root, sub)
        for fname in sorted(os.listdir(os.path.join(base, "training"))):
            with open(os.path.join(base, "training", fname), "rb") as f:
                p = parse(f.read())
            if p.get("problem") or (p.get("who") or {}).get("source_hash") != code_hash:
                continue
            o = outcomes(p, "")
            ms.append({"actor": actor, "C": measures(p["rows"][0]["observation"]["map"])["C"], "place": o["place"],
                       "stall": o["stalled_go_share"], "kinds": stall_kinds(p), "go_rows": o["go_rows"]})  # fmt: skip
    zc = (np.array([m["C"] for m in ms]) - np.mean([m["C"] for m in ms])) / np.std([m["C"] for m in ms], ddof=1)
    st = np.array([m["stall"] for m in ms], float)
    zs = (st - st.mean()) / st.std(ddof=1)
    v13 = [int(m["actor"] == "v13") for m in ms]
    kinds = sum((m["kinds"] for m in ms), Counter())
    cut = np.quantile([m["C"] for m in ms], [1 / 3, 2 / 3])
    by_bin = {}
    for b in (0, 1, 2):
        g = [m for m in ms if tercile(m["C"], tuple(cut)) == b]
        k = sum((m["kinds"] for m in g), Counter())
        go = sum(m["go_rows"] for m in g)
        by_bin[str(b)] = {"go_rows": go, **{key: k[key] / go for key in ("reversal", "static", "static_blocked_tank")}}
    q90 = float(np.quantile([m["C"] for m in ms], 0.9))
    top = [m["place"] for m in ms if m["C"] > q90]
    rest = [m["place"] for m in ms if m["C"] <= q90]
    return {
        "kind": "tank terrain review (explore)", "prereg": "docs/tank/traces/2026-12-03_terrain_review/PREREG.md",
        "not_preregistered": True, "matches": len(ms),
        "most_blocked_tenth": {"C_above": q90, "place": mean_se(top), "rest_place": mean_se(rest), "top_minus_rest": diff(top, rest)},
        "stall_kinds": dict(kinds), "stall_kind_share_of_go_rows_by_C_tercile": by_bin,
        "place_on_stall_and_C": ols_hc1([m["place"] for m in ms], {"zStall": zs, "zC": zc, "v13": v13}),
        "stall_sd": float(st.std(ddof=1)), "stall_mean": float(st.mean()),
    }  # fmt: skip


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "maps"
    if mode == "explore":
        json.dump(explore(), sys.stdout, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
        print()
        return
    corpora = DEBUG if mode == "debug" else CORPORA
    ms, skipped = [], {}
    if mode == "debug":
        global TRAIN_N
        TRAIN_N = 50
    for name, spec in corpora.items():
        got, sk = load(name, spec, with_outcomes=mode != "maps")
        ms += got
        if sk:
            skipped[name] = sk
    rep = maps_report(ms, skipped) if mode == "maps" else outcome_report(ms, skipped)
    head = {"kind": f"tank terrain review ({mode})", "prereg": "docs/tank/traces/2026-12-03_terrain_review/PREREG.md",
            "evidence": mode != "debug"}  # fmt: skip
    json.dump(head | rep, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
