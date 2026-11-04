"""Read the V11-M7 pilot: paired arm-vs-A0 comparison on the shared confirm deals. CPU only. Not a tip.

    python3 pilot_compare.py runs/pilot_m7_A0 runs/pilot_m7_A1 runs/pilot_m7_A2 [runs/pilot_m7_A3] \
        [--fresh --fresh-seed 91129001 --fresh-deals 3000 --workers 8] --out runs/pilot_m7_compare.json

The first directory is the baseline A0. Every arm must have used the same
--confirm-seed, so all confirm arrays are on identical deals and an arm-vs-arm
difference is a per-deal paired difference (MAIN v10 cancels out).

Decision rule (docs/poker/PLAN_v11_pretrain_2026-10-31.md V11-M7): adopt the arm
whose best confirmed net has the highest composite, if its paired LCB90 vs A0's
best confirmed net is > 0. Otherwise keep A0.

--fresh re-scores each arm's confirmed top 3 on a third seed set (V11-M2
falsifier 1): overfit if the Spearman of confirm vs fresh composites is < 0.5,
or the mean confirm-to-fresh drop exceeds 2 SE. Per-panel Spearman is reported.
Amendment B3: a fresh Spearman, including n=4 at 0.40, does not drop v10x5.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import torch

import panel_eval as PE

HERE = Path(__file__).resolve().parent


def _ranks(x):
    order = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2.0
        i = j + 1
    return r


def spearman(a, b):
    if len(a) < 3:
        return float("nan")
    ra, rb = np.array(_ranks(a)), np.array(_ranks(b))
    if ra.std() == 0 or rb.std() == 0:
        return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


def _paired_arrays(x, y):
    d = np.asarray(x) - np.asarray(y)
    m = float(d.mean())
    se = float(d.std(ddof=1) / math.sqrt(len(d)))
    return {"mbb": m, "se": se, "lcb90": m - PE.Z90 * se, "deals": int(len(d))}


def load_arm(path):
    path = Path(path)
    b = json.loads((path / "best3.json").read_text())
    sel = b["selection"]
    arm = {"dir": str(path), "panels": sel["panels"], "confirm_seed": sel["confirm_seed"],
           "confirm_deals": sel["confirm_deals"], "wall_s": b.get("wall_s"), "panel_s": b.get("panel_s"),
           "table_hands": b.get("table_hands"), "league": b.get("league_best", []), "final": b.get("final_confirm") or {}}
    arm["ref"] = dict(np.load(path / "panel/ref_confirm.npz"))
    arm["arrays"] = {}
    for f in sorted((path / "panel").glob("confirm_e*_net*_h*.npz")):
        _e, net, hands = f.stem.split("_")[1:4]
        arm["arrays"][(int(net[3:]), int(hands[1:]))] = dict(np.load(f))
    return arm


def best_arrays(arm):
    if not arm["league"]:
        return None, None
    top = arm["league"][0]
    return top, arm["arrays"][(int(top["net"]), int(top["hands"]))]


def final_mean_arrays(arm):
    rows = [arm["arrays"].get((int(r["net"]), int(r["hands"]))) for r in arm["final"].values()]
    rows = [r for r in rows if r is not None]
    if not rows:
        return None
    return {p: np.mean([r[p] for r in rows], axis=0) for p in rows[0]}


def composite_vs(x, y, panels):
    per = {p: _paired_arrays(x[p], y[p]) for p in panels}
    return per, PE.composite([per[p] for p in panels])


def drop_v10x5_decision(n, spearman_v10, panels):
    """B3: do not remove v10x5 from the composite on a fresh Spearman.

    n=4 / Spearman 0.40 is not a drop. A later INTENT would have to name a
    larger set that is still under 0.5, with esc5x5 and mixed5 staying in C.
    The inputs are recorded by the caller and are not acted on.
    """
    _ = (n, spearman_v10, tuple(panels))
    return False


def fresh_rescore(arms, seed, deals, workers):
    panels = arms[0]["panels"]
    runner = PE.PanelRunner(
        {"v8": HERE / "frozen/net1_h1440000_mbb+40.pt", "discrete_v1": HERE / "frozen/net4_h14000_mbb+232.pt",
         PE.REF_ID: HERE / "frozen/v10_live_net3_h505000.pt"},
        panels, workers, "/tmp/pilot_compare_panel",
    )
    specs = {p: (seed + j, deals) for j, p in enumerate(panels)}
    cands, confirm = {}, {}
    for k, arm in enumerate(arms):
        for row in arm["league"]:
            raw = Path(row["path"])
            tries = [raw, HERE / raw, Path(arm["dir"]) / "snapshots" / raw.name]
            path = next((t for t in tries if t.exists()), None)
            if path is None:
                raise SystemExit(f"snapshot {raw} not found (tried {[str(t) for t in tries]})")
            name = f"A{k}_net{row['net']}_h{row['hands']}"
            cands[name] = torch.load(path, map_location="cpu", weights_only=False)["state_dict"]
            confirm[name] = row
    ref_sd = torch.load(HERE / "frozen/v10_live_net3_h505000.pt", map_location="cpu", weights_only=False)["state_dict"]
    scored = runner.score(dict(cands, ref=ref_sd), specs)
    ref = scored.pop("ref")
    out = {"seed": seed, "deals": deals, "candidates": {}}
    conf_comp, fresh_comp, drops = [], [], []
    per_panel = {p: ([], []) for p in panels}
    for name, hands in scored.items():
        per = {p: PE.paired(hands[p], ref[p]) for p in panels}
        comp = PE.composite([per[p] for p in panels])
        row = confirm[name]
        out["candidates"][name] = {"confirm": row["composite"], "fresh": comp, "fresh_panels": per}
        conf_comp.append(row["composite"]["mbb"])
        fresh_comp.append(comp["mbb"])
        se = math.hypot(row["composite"]["se"], comp["se"])
        drops.append((row["composite"]["mbb"] - comp["mbb"]) / se if se > 0 else 0.0)
        for p in panels:
            per_panel[p][0].append(row["panels"][p]["mbb"])
            per_panel[p][1].append(per[p]["mbb"])
    out["spearman_composite"] = spearman(conf_comp, fresh_comp)
    out["mean_drop_in_se"] = float(np.mean(drops)) if drops else float("nan")
    out["spearman_per_panel"] = {p: spearman(*per_panel[p]) for p in panels}
    out["overfit"] = bool(out["spearman_composite"] < 0.5 or out["mean_drop_in_se"] > 2.0)
    # Report the correlation. Do not drop v10x5 from `panels` (Amendment B3).
    out["drop_v10x5"] = drop_v10x5_decision(
        len(conf_comp), out["spearman_per_panel"].get("v10x5", float("nan")), panels,
    )
    out["v10x5_kept"] = "v10x5" in list(panels)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("arms", nargs="+", help="run dirs; the first is A0")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--fresh-seed", type=int, default=91129001)
    ap.add_argument("--fresh-deals", type=int, default=3000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    arms = [load_arm(p) for p in a.arms]
    base = arms[0]
    for arm in arms[1:]:
        if arm["confirm_seed"] != base["confirm_seed"] or arm["confirm_deals"] != base["confirm_deals"]:
            raise SystemExit(f"{arm['dir']} used a different confirm seed set; arms are not paired")
        for p in base["panels"]:
            if not np.array_equal(arm["ref"][p], base["ref"][p]):
                raise SystemExit(f"{arm['dir']} MAIN v10 reference differs on {p}; not the same deals")
    panels = base["panels"]
    report = {"baseline": base["dir"], "panels": panels, "arms": []}
    b_top, b_arr = best_arrays(base)
    b_fin = final_mean_arrays(base)
    for k, arm in enumerate(arms):
        top, arr = best_arrays(arm)
        fin = final_mean_arrays(arm)
        row = {"arm": f"A{k}", "dir": arm["dir"], "table_hands": arm["table_hands"],
               "wall_s": arm["wall_s"], "panel_s": arm["panel_s"],
               "best": None if top is None else {"net": top["net"], "hands": top["hands"],
                                                 "composite_vs_v10": top["composite"]}}
        if fin is not None:
            row["final6_vs_v10"] = composite_vs(fin, arm["ref"], panels)[1]
        if k > 0 and arr is not None and b_arr is not None:
            per, comp = composite_vs(arr, b_arr, panels)
            row["best_vs_A0"] = {"composite": comp, "panels": per}
        if k > 0 and fin is not None and b_fin is not None:
            row["final6_vs_A0"] = composite_vs(fin, b_fin, panels)[1]
        report["arms"].append(row)
    contenders = [r for r in report["arms"][1:] if r.get("best_vs_A0") and r["arm"] != "A3"]
    pick = "A0"
    if contenders:
        top = max(contenders, key=lambda r: r["best"]["composite_vs_v10"]["mbb"])
        base_comp = report["arms"][0]["best"]["composite_vs_v10"]["mbb"] if report["arms"][0]["best"] else -math.inf
        if top["best"]["composite_vs_v10"]["mbb"] > base_comp and top["best_vs_A0"]["composite"]["lcb90"] > 0:
            pick = top["arm"]
    report["decision"] = {
        "adopt": pick,
        "rule": "highest best-net composite among A1/A2, adopted only if paired LCB90 vs A0 > 0; else A0",
        "a2_retry_lr_x2": bool(pick != "A2" and any(r["arm"] == "A2" for r in contenders)),
    }
    a3 = next((r for r in report["arms"] if r["arm"] == "A3"), None)
    if a3 and a3.get("best_vs_A0"):
        c = a3["best_vs_A0"]["composite"]
        report["o1"] = {"init_matters": bool(abs(c["mbb"]) > c["se"]), "best_vs_A0": c,
                        "rule": "within 1 SE of A0 = initialisation does not matter; prefer Gaussian"}
    if a.fresh:
        report["fresh"] = fresh_rescore(arms, a.fresh_seed, a.fresh_deals, a.workers)
    text = json.dumps(report, indent=1, default=float)
    if a.out:
        Path(a.out).write_text(text)
    for r in report["arms"]:
        best = r["best"]["composite_vs_v10"] if r["best"] else None
        vs = r.get("best_vs_A0", {}).get("composite")
        print(f"{r['arm']} wall={r['wall_s']}s panel={r['panel_s']}s best_vs_v10="
              + ("n/a" if not best else f"{best['mbb']:+.0f}+-{best['se']:.0f}")
              + ("" if not vs else f" best_vs_A0={vs['mbb']:+.0f}+-{vs['se']:.0f} lcb90={vs['lcb90']:+.0f}"))
    print("decision:", report["decision"])
    if "o1" in report:
        print("o1:", report["o1"])
    if "fresh" in report:
        f = report["fresh"]
        print(f"fresh: spearman={f['spearman_composite']:.2f} mean_drop={f['mean_drop_in_se']:.2f}SE "
              f"overfit={f['overfit']} per_panel={ {p: round(v, 2) for p, v in f['spearman_per_panel'].items()} }")


if __name__ == "__main__":
    main()
