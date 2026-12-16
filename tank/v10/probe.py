"""Stage 1 capacity and representation probe: can the v10 actor play like a scripted strategy?

Before any long run, this asks two things about the front end and the 84k-parameter option
scorer, with a strong scripted strategy (sc45 by default) as the yardstick:

1. representation: on what share of the strategy's decisions does the v10 option list contain
   what the strategy did (``coverage``);
2. capacity: fitted to those decisions by maximum likelihood, how often does the actor choose
   the same option on matches it was not fitted on, and how does it place when it plays in the
   strategy's seat (paired, dev split).

The gate is the paired place: fitted actor minus strategy at most +0.15 on the dev split.
The fitted weights are a diagnostic. They are never an initialisation for training (v10 starts
from random weights), are not exported for submission, and are not committed.

    python3 -m tank.v10.probe --run runs/v10_probe_sc45 --workers 12            # full probe
    python3 -m tank.v10.probe --run /tmp/v10_probe_smoke --smoke                # plumbing only

Recording seeds are the last 100,000 indices of the train stream (fit: 9,900,000 onward,
held-out matches: 9,950,000 onward); play uses dev seeds. ``--smoke`` uses smoke seeds only.
"""

from __future__ import annotations

import os

# Before the CUDA context exists. See train.py.
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import argparse
import json
import random
import time
from collections import Counter

import numpy as np
import torch

from . import VERSION, splits
from .evaluate import POOLS, paired
from .fit import coverage, fit
from .rollout import Pool
from .spec import REPO, load
from .train import file_sha, host_info, pick_device, sim_sha

GATE = 0.15
GATE_SEEDS = 200  # fewer dev seeds than this is an indication, not the gate
FIT_FIRST, HELD_FIRST = 9_900_000, 9_950_000


def tables(teacher: str, stream: str, first: int, matches: int):
    """Half the tables are four copies of the teacher; the rest two copies and two other training anchors."""
    file = os.path.join(REPO, splits.ANCHORS[teacher])
    others = sorted(set(splits.ANCHORS) - {teacher})
    for i in range(matches):
        seed = splits.seed(stream, first + i)
        rng = random.Random(seed)
        seats = [{"kind": "shadow", "file": file, "name": teacher} for _ in range(4 if rng.random() < 0.5 else 2)]
        while len(seats) < 4:
            name = rng.choice(others)
            seats.append({"kind": "js", "file": os.path.join(REPO, splits.ANCHORS[name]), "name": name})
        rng.shuffle(seats)
        yield {"seed": seed, "seats": seats, "tag": "probe"}


def record(teacher: str, stream: str, first: int, matches: int, workers: int, match: dict | None = None) -> tuple[dict, dict]:
    """Play and label. Returns ``{"rec", "lab"}`` and a summary (rows, skills, errors)."""
    pool = Pool(workers, match)
    recs, labs = [], []
    info: Counter = Counter()
    try:
        outs = sorted(pool.run(list(tables(teacher, stream, first, matches))), key=lambda o: o["seed"])
    finally:
        pool.close()
    spec = load()
    parts = []
    while outs:  # release each match as it is copied: the rows are large (3.4 kB per decision)
        out = outs.pop(0)
        info["matches"] += 1
        info["errors"] += len(out["errors"])
        info["label_errors"] += out.get("label_errors", 0)
        for part in out.get("labels", []):
            parts.append((part["rec"], part["lab"]))
            info["seats"] += 1
            info["skill:" + str(part.get("skill"))] += 1
    n = sum(len(r) for r, _ in parts)
    data = {"rec": np.zeros((n, spec["rec"]), np.float32), "lab": np.zeros((n, spec["labelCols"]), np.float32)}
    at = 0
    while parts:
        r, la = parts.pop(0)
        data["rec"][at : at + len(r)] = r
        data["lab"][at : at + len(r)] = la
        at += len(r)
    return data, dict(sorted(info.items()))


def run(run_dir: str, teacher: str = "sc45", matches: int = 600, held_matches: int = 100, epochs: int = 30,
        play_seeds: int = 200, workers: int = 0, device: torch.device | None = None, smoke: bool = False,
        seed: int = 0, pool: str = "anchors", log=print) -> dict:  # fmt: skip
    if teacher not in splits.ANCHORS:
        raise ValueError(f"{teacher}: the teacher must be a training anchor, never a held-out opponent")
    os.makedirs(run_dir, exist_ok=True)
    device = device or torch.device("cpu")
    stream = "smoke" if smoke else "train"
    fit_first, held_first = (40_000, 45_000) if smoke else (FIT_FIRST, HELD_FIRST)
    t0 = time.time()
    train, info_t = record(teacher, stream, fit_first, matches, workers)
    held, info_h = record(teacher, stream, held_first, held_matches, workers)
    log({"recorded": {"fit": info_t, "held_out": info_h}, "seconds": round(time.time() - t0, 1)})
    if not len(train["rec"]) or not len(held["rec"]):
        raise RuntimeError("no labelled decisions were recorded")
    actor, fit_report = fit(load(), train, held, seed=seed, epochs=epochs, device=device, log=log)
    weights = os.path.join(run_dir, "probe_actor.bin")
    actor.blob().tofile(weights)
    skills = Counter({k[6:]: v for k, v in info_t.items() if k.startswith("skill:")})
    loadout = skills.most_common(1)[0][0] if skills else "shield"
    cand = {"kind": "v10", "weights": weights, "loadout": loadout, "mode": "argmax", "name": "probe_actor"}
    ref = {"kind": "js", "file": os.path.join(REPO, splits.ANCHORS[teacher]), "name": teacher}
    play = paired(cand, ref, "smoke" if smoke else "dev", 50_000 if smoke else 0, play_seeds, POOLS[pool], workers)
    within = bool(play["delta"] <= GATE)
    sized = play_seeds >= GATE_SEEDS and not smoke
    note = "a smoke run never passes the gate" if smoke else "" if sized else f"indication only: {play_seeds} dev seeds, the gate needs {GATE_SEEDS}"
    report = {
        "kind": "tank v10 stage 1 capacity and representation probe", "version": VERSION, "smoke": smoke,
        "teacher": teacher, "teacher_sha256": file_sha(ref["file"]), "host": host_info(device), "workers": workers,
        "agent_js_sha256": file_sha(os.path.join(REPO, "tank", "v10", "agent.js")), "sim_sha256": sim_sha(),
        "seeds": {"stream": stream, "fit_first": fit_first, "fit_matches": matches, "held_first": held_first,
                  "held_matches": held_matches, "play_split": "smoke" if smoke else "dev", "play_seeds": play_seeds},
        "recorded": {"fit": info_t, "held_out": info_h},
        "coverage": {"fit": coverage(train["lab"]), "held_out": coverage(held["lab"])},
        "fit": fit_report, "loadout_played": loadout, "play_pool": pool, "play": play,
        "gate": {"name": "stage1_capacity", "rule": f"fitted actor minus {teacher}, mean place on the dev split, at most +{GATE}",
                 "delta": play["delta"], "se": play["se"], "ub": play["ub"], "within_limit": within,
                 "passed": within and sized, "note": note},
        "weights": {"file": os.path.basename(weights), "sha256": file_sha(weights), "use": "diagnostic only: not an initialisation, not for submission, not committed"},
        "seconds": round(time.time() - t0, 1),
    }  # fmt: skip
    with open(os.path.join(run_dir, "probe.json"), "w") as f:
        json.dump(report, f, indent=1)
        f.write("\n")
    return report


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True, help="output directory (probe.json, probe_actor.bin)")
    ap.add_argument("--teacher", default="sc45", choices=sorted(splits.ANCHORS))
    ap.add_argument("--matches", type=int, default=600)
    ap.add_argument("--held-matches", type=int, default=100)
    ap.add_argument("--epochs", type=int, default=30)
    ap.add_argument("--play-seeds", type=int, default=200)
    ap.add_argument("--pool", default="anchors", choices=["anchors", "calibration", "controller"])
    ap.add_argument("--workers", type=int, default=0)
    ap.add_argument("--device", default="auto")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--smoke", action="store_true", help="smoke seeds, small defaults; never passes the gate")
    args = ap.parse_args()
    mismatch = splits.refusal()
    if mismatch:
        raise SystemExit(mismatch)
    if args.smoke:
        args.matches, args.held_matches = min(args.matches, 24), min(args.held_matches, 6)
        args.epochs, args.play_seeds = min(args.epochs, 8), min(args.play_seeds, 12)
    rep = run(args.run, args.teacher, args.matches, args.held_matches, args.epochs, args.play_seeds, args.workers,
              pick_device(args.device), args.smoke, args.seed, args.pool, log=lambda r: print(json.dumps(r), flush=True))  # fmt: skip
    print(json.dumps({k: rep[k] for k in ("coverage", "gate")} | {"held_out_after": rep["fit"]["held_out_after"],
                                                                 "place": rep["play"]["place"]}, indent=1))  # fmt: skip


if __name__ == "__main__":
    main()
