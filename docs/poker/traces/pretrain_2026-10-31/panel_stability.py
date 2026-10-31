"""How stable is a duplicate-panel ranking, and how many deals does a screen need?

Inputs: per-hand arrays (mbb, 6 rotations per deal) from two independent
seed sets of the same 25 candidates:
    run 1  = ../review_2026-10-31/offline_rescore.py (seeds 91020001/91020002)
    run 2  = replicate_seedset.py (same seeds + 7777)
Arrays are not committed (25 x 2 x 2 x 144 KB); regenerate with the two scripts.

    python3 panel_stability.py /tmp/rescore /tmp/rescore2 panel_stability.json
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

LIVE = "net3_h505000_mbb+96"
PANELS = ("h1v7x5", "mixed5")
SCREEN_SIZES = (100, 200, 500, 1000, 1500, 3000)
BOOT = 400
Z90 = 1.645


def spearman(a, b):
    ra = np.argsort(np.argsort(a))
    rb = np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def per_deal(path):
    return np.load(path).reshape(-1, 6).mean(1)


def load(run_dir, names):
    return {n: {p: per_deal(Path(run_dir) / f"hands_{n}_{p}.npy") for p in PANELS} for n in names}


def composite(d):
    return 0.5 * (d["h1v7x5"] + d["mixed5"])


def summary(x):
    return float(x.mean()), float(x.std(ddof=1) / math.sqrt(len(x)))


def main():
    run1_dir, run2_dir, out_path = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    names = sorted(p.name[len("hands_"):-len("_h1v7x5.npy")] for p in Path(run2_dir).glob("hands_*_h1v7x5.npy"))
    r1, r2 = load(run1_dir, names), load(run2_dir, names)
    trained = [n for n in names if not n.startswith("gaussian")]
    out = {"n_candidates": len(names), "n_trained": len(trained), "live": LIVE, "per_candidate": {}, "rank_stability": {}}

    for n in names:
        row = {}
        for tag, r in (("run1", r1), ("run2", r2)):
            for p in PANELS + ("composite",):
                x = composite(r[n]) if p == "composite" else r[n][p]
                m, se = summary(x)
                live = composite(r[LIVE]) if p == "composite" else r[LIVE][p]
                dm, dse = summary(x - live)
                row[f"{tag}_{p}"] = {"mbb": round(m, 1), "se": round(se, 1),
                                     "paired_vs_live": round(dm, 1), "paired_se": round(dse, 1),
                                     "paired_lcb90": round(dm - Z90 * dse, 1)}
        out["per_candidate"][n] = row

    for p in PANELS + ("composite",):
        def vals(r, ns):
            return np.array([(composite(r[n]) if p == "composite" else r[n][p]).mean() for n in ns])
        a1, a2 = vals(r1, trained), vals(r2, trained)
        se1 = np.array([summary(composite(r1[n]) if p == "composite" else r1[n][p])[1] for n in trained])
        se2 = np.array([summary(composite(r2[n]) if p == "composite" else r2[n][p])[1] for n in trained])
        z = (a1 - a2) / np.sqrt(se1 ** 2 + se2 ** 2)
        top1, top2 = np.argsort(-a1)[:3], np.argsort(-a2)[:3]
        out["rank_stability"][p] = {
            "spearman_run1_vs_run2_trained24": round(spearman(a1, a2), 3),
            "spearman_with_gaussian25": round(spearman(vals(r1, names), vals(r2, names)), 3),
            "top3_run1": [trained[i] for i in top1],
            "top3_run2": [trained[i] for i in top2],
            "top3_overlap": int(len(set(top1) & set(top2))),
            "run1_minus_run2_z_sd": round(float(z.std(ddof=1)), 2),
            "run1_minus_run2_abs_z_gt2": int((np.abs(z) > 2).sum()),
        }

    key = np.array([float(n.split("mbb")[1]) if "mbb" in n else np.nan for n in trained])
    have = ~np.isnan(key)
    tr_snap = [n for n, h in zip(trained, have) if h]
    out["best3_key_vs_run2"] = {p: round(spearman(key[have], np.array(
        [(composite(r2[n]) if p == "composite" else r2[n][p]).mean() for n in tr_snap])), 3)
        for p in PANELS + ("composite",)}

    rng = np.random.default_rng(20261031)
    live_idx = trained.index(LIVE)
    out["screen_size"] = {"truth": "run2 (3000 independent deals per panel)", "screen": "random subsets of run1 deals",
                          "boot": BOOT, "panels": {}}
    for p in PANELS + ("composite",):
        pick = (lambda r, n: composite(r[n])) if p == "composite" else (lambda r, n, p=p: r[n][p])
        truth = np.array([pick(r2, n).mean() for n in trained])
        truth_top = int(np.argmax(truth))
        truth_rank = np.argsort(np.argsort(-truth))
        top5_truth = set(np.argsort(-truth)[:5])
        arr1 = np.stack([pick(r1, n) for n in trained])
        screen = {}
        for size in SCREEN_SIZES:
            hit1, hit5, top5_overlap, rho, pick_rank, beats_live, regret = 0, 0, [], [], [], 0, []
            k = BOOT if size < arr1.shape[1] else 1
            for _ in range(k):
                idx = rng.choice(arr1.shape[1], size, replace=False) if size < arr1.shape[1] else np.arange(size)
                m = arr1[:, idx].mean(1)
                order = np.argsort(-m)
                hit1 += int(order[0] == truth_top)
                hit5 += int(truth_top in order[:5])
                top5_overlap.append(len(top5_truth & set(order[:5])))
                rho.append(spearman(m, truth))
                pick_rank.append(int(truth_rank[order[0]]) + 1)
                beats_live += int(truth[order[0]] > truth[live_idx])
                regret.append(float(truth[truth_top] - truth[order[0]]))
            screen[str(size)] = {
                "p_screen_top1_is_true_top1": round(hit1 / k, 3),
                "p_true_top1_in_screen_top5": round(hit5 / k, 3),
                "mean_top5_overlap": round(float(np.mean(top5_overlap)), 2),
                "median_spearman_vs_truth": round(float(np.median(rho)), 3),
                "median_true_rank_of_screen_pick": float(np.median(pick_rank)),
                "mean_regret_mbb": round(float(np.mean(regret)), 1),
                "p_screen_pick_beats_live_in_truth": round(beats_live / k, 3),
            }
        gaps = np.sort(truth)[::-1]
        out["screen_size"]["panels"][p] = {"true_top1": trained[truth_top], "true_top1_minus_top2_mbb": round(float(gaps[0] - gaps[1]), 1),
                                           "sizes": screen}
    out_path.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("rank_stability", "best3_key_vs_run2")}, indent=1))
    for p, v in out["screen_size"]["panels"].items():
        print(p, v["true_top1"], v["true_top1_minus_top2_mbb"])
        for s, row in v["sizes"].items():
            print("  ", s, row)


if __name__ == "__main__":
    main()
