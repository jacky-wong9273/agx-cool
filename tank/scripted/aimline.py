"""Aimed-line statistics over ``evaluate paired`` rows (docs/tank/traces/sc39_aimline_2026-11-09/).

    python3 -m tank.scripted.aimline stage2a --paired stage2a_paired.json --out stage2a_verdict.json
    python3 -m tank.scripted.aimline localize --paired screen_A.json --trigger A

Rows come from ``harness.AimedLine`` via ``evaluate._compact``. Clustering is by
seed: the four rotations of a seed share one table and one opponent draw.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

BOOT = 2000
BOOT_SEED = 20261109
LB_Q = 0.10

GATES = {
    "S1_reach": 0.02,
    "S2_hazard": 2.0,
    "S4_preventable_share": 0.20,
    "S5_strata": 1.5,
}

TRIGGERS = {
    "A": ("aim_aimed",),
    "B": ("aim_exposed_near",),
    "C": ("aim_aimed",),
    "D": ("aim_lined_only", "aim_aimed"),
    "E": ("aim_aimed_any",),
}

KEYS = (
    "aim_decisions", "aim_aimed", "aim_lined_only", "aim_naked_clear",
    "aim_loss_aimed", "aim_loss_lined_only", "aim_loss_clear", "hp_losses", "hp_losses_preshot",
)


def _ratio(num_a, den_a, num_b, den_b):
    if not den_a or not den_b or not num_b:
        return None
    pa, pb = num_a / den_a, num_b / den_b
    return pa / pb if pa > 0 else 0.0


def ratios(t: dict) -> dict:
    not_aimed = t["aim_lined_only"] + t["aim_naked_clear"]
    loss_not_aimed = t["aim_loss_lined_only"] + t["aim_loss_clear"]
    return {
        "aimed_share": t["aim_aimed"] / t["aim_decisions"] if t["aim_decisions"] else None,
        "p_aimed": t["aim_loss_aimed"] / t["aim_aimed"] if t["aim_aimed"] else None,
        "p_lined_only": t["aim_loss_lined_only"] / t["aim_lined_only"] if t["aim_lined_only"] else None,
        "p_not_aimed": loss_not_aimed / not_aimed if not_aimed else None,
        "hr_aimed": _ratio(t["aim_loss_aimed"], t["aim_aimed"], loss_not_aimed, not_aimed),
        "hr_turret": _ratio(t["aim_loss_aimed"], t["aim_aimed"], t["aim_loss_lined_only"], t["aim_lined_only"]),
        "preshot_share": t["hp_losses_preshot"] / t["hp_losses"] if t["hp_losses"] else None,
    }


def totals(rows) -> dict:
    t = dict.fromkeys(KEYS, 0)
    for r in rows:
        for k in KEYS:
            t[k] += int(r.get(k) or 0)
    return t


def _log(x):
    if x is None:
        return None
    return math.log(x) if x > 0 else -math.inf


def boot_lb(by_seed: dict, key: str, n: int = BOOT, seed: int = BOOT_SEED, q: float = LB_Q):
    """One-sided lower bound of log(ratio ``key``) by seed-cluster percentile bootstrap."""
    seeds = sorted(by_seed)
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        t = dict.fromkeys(KEYS, 0)
        for _ in seeds:
            s = by_seed[seeds[rng.randrange(len(seeds))]]
            for k in KEYS:
                t[k] += s[k]
        v = _log(ratios(t)[key])
        vals.append(-math.inf if v is None else v)
    vals.sort()
    return vals[int(q * n)]


def stage2a(rows: list[dict], side: str = "cand") -> dict:
    mine = [r for r in rows if r["side"] == side]
    by_seed = defaultdict(list)
    for r in mine:
        by_seed[r["seed"]].append(r)
    seed_tot = {s: totals(v) for s, v in by_seed.items()}
    t = totals(mine)
    point = ratios(t)
    lb_aimed = boot_lb(seed_tot, "hr_aimed")
    lb_turret = boot_lb(seed_tot, "hr_turret")
    won = ratios(totals(r for r in mine if r["place"] == 1))
    lost = ratios(totals(r for r in mine if r["place"] != 1))
    gates = {
        "S1_reach": point["aimed_share"] is not None and point["aimed_share"] >= GATES["S1_reach"],
        "S2_hazard": point["hr_aimed"] is not None and point["hr_aimed"] >= GATES["S2_hazard"] and lb_aimed > 0,
        "S3_turret_information": lb_turret > 0,
        "S4_preventable_share": point["preshot_share"] is not None
        and point["preshot_share"] >= GATES["S4_preventable_share"],
        "S5_not_only_bad_matches": all(
            x["hr_aimed"] is not None and x["hr_aimed"] >= GATES["S5_strata"] for x in (won, lost)
        ),
    }
    return {
        "side": side,
        "rows": len(mine),
        "seeds": len(by_seed),
        "totals": t,
        "point": point,
        "log_hr_aimed_lb90": lb_aimed,
        "log_hr_turret_lb90": lb_turret,
        "hr_aimed_lb90": math.exp(lb_aimed) if lb_aimed > -math.inf else 0.0,
        "hr_turret_lb90": math.exp(lb_turret) if lb_turret > -math.inf else 0.0,
        "strata": {"place_1": won, "place_gt_1": lost, "rows_place_1": sum(r["place"] == 1 for r in mine)},
        "bootstrap": {"resamples": BOOT, "rng": f"random.Random({BOOT_SEED})", "quantile": LB_Q, "cluster": "seed"},
        "gates": gates,
        "pass": all(gates.values()),
    }


def localize(rows: list[dict], arm: str) -> dict:
    """Rows whose arm-side trigger count is 0 must have the reference row's command hash."""
    keys = TRIGGERS[arm]
    cand = {(r["seed"], r["rot"]): r for r in rows if r["side"] == "cand"}
    ref = {(r["seed"], r["rot"]): r for r in rows if r["side"] == "ref"}
    quiet = moved = violations = 0
    for k, c in cand.items():
        if sum(int(c.get(f) or 0) for f in keys):
            moved += c["cmd_hash"] != ref[k]["cmd_hash"]
            continue
        quiet += 1
        violations += c["cmd_hash"] != ref[k]["cmd_hash"]
    return {"arm": arm, "trigger": list(keys), "quiet_rows": quiet, "quiet_violations": violations,
            "triggered_rows_changed": moved, "ok": violations == 0}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("stage2a", "localize"))
    p.add_argument("--paired", required=True)
    p.add_argument("--trigger", choices=sorted(TRIGGERS))
    p.add_argument("--out")
    a = p.parse_args(argv)
    rows = json.loads(Path(a.paired).read_text())["rows"]
    if a.mode == "stage2a":
        out = {"cand": stage2a(rows, "cand"), "ref_report_only": stage2a(rows, "ref")}
        out["pass"] = out["cand"]["pass"]
    else:
        out = localize(rows, a.trigger)
    print(json.dumps(out, indent=1))
    if a.out:
        Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
