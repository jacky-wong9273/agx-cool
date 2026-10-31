"""Proposed potential-based path term for v8.12 vs the shipped α(d)/β(d) term.

Reference implementation for the DESIGN doc (not trainer code). Imports the
shipped term from train/tank-v8.12 e510bbb9 tank/v8/reward.py and compares:

  shipped   v812_path_shaping: +α(d') per cell closed, −β(d') per cell opened,
            idle −0.05 whenever the path pay is <= 0 (sim.py L2752)
  proposed  F = Φ(d') − Φ(d) with Φ(d) = −∫0^d α(x) dx (same slope as α near the
            target), the mark re-baselined without pay when the target key
            (open_version, target set) changes, and idle −0.05 unless d' is a new
            best distance for the current key

Invariants checked: a step-away-and-back cycle pays exactly 0 path, and with
the proposed idle rule costs the same as standing still.

    python3 potential_path.py /tmp/t812 potential_path.json
"""
import json
import math
import sys
from pathlib import Path


def phi(d, a0, gamma, d_max):
    """Φ(d) = −∫0^d a0·e^{γ(1−x/d_max)} dx, continued with slope a0 past d_max."""
    d = max(0.0, float(d))
    k = a0 * math.exp(gamma) * d_max / gamma
    if d <= d_max:
        return -k * (1.0 - math.exp(-gamma * d / d_max))
    return -k * (1.0 - math.exp(-gamma)) - a0 * (d - d_max)


def main():
    sys.path.insert(0, sys.argv[1])
    out_path = Path(sys.argv[2])
    from tank.v8 import constants as C  # noqa: E402
    from tank.v8.reward import v812_path_alpha_beta, v812_path_shaping  # noqa: E402

    idle = float(C.V811_TICK_IDLE)
    g, dmax = float(C.V812_PATH_GAMMA), float(C.V812_PATH_D_MAX)
    blocks = {"nets": (C.V812_PATH_ALPHA0, C.V812_PATH_BETA0), "warm": (C.V812_PATH_ALPHA0_WARM, C.V812_PATH_BETA0_WARM)}

    def shipped_tick(d0, d1, a0, b0):
        p = v812_path_shaping(d0, d1, a0, b0)
        return p + (idle if p <= 0.0 else 0.0)

    def proposed_tick(d0, d1, a0, best, rule):
        p = phi(d1, a0, g, dmax) - phi(d0, a0, g, dmax)
        if rule == "shipped":
            pay_idle = p <= 0.0
        else:
            pay_idle = not d1 < best
        return p + (idle if pay_idle else 0.0), min(best, d1)

    out = {"constants": {"V811_TICK_IDLE": idle, "V812_PATH_GAMMA": g, "V812_PATH_D_MAX": dmax,
                         "nets_alpha0_beta0": blocks["nets"], "warm_alpha0_beta0": blocks["warm"]},
           "phi_values_nets": {str(d): round(phi(d, blocks["nets"][0], g, dmax), 4) for d in (0, 1, 5, 10, 20, 40, 42)},
           "dither_cycle_d_to_d+1_to_d": {}, "approach_D_to_0": {}, "last_star_switch_D": {}, "per_cell_pay": {}}

    for d in (1, 2, 5, 11, 20, 30, 40):
        row = {"stand_still_2_ticks": round(2 * idle, 4), "v811_flat": round(-0.06 + idle + 0.04, 4)}
        for b, (a0, b0) in blocks.items():
            row[f"shipped_{b}"] = round(shipped_tick(d, d + 1, a0, b0) + shipped_tick(d + 1, d, a0, b0), 4)
            for rule in ("shipped", "progress"):
                t1, best = proposed_tick(d, d + 1, a0, d, rule)
                t2, _ = proposed_tick(d + 1, d, a0, best, rule)
                row[f"proposed_{b}_idle_{rule}"] = round(t1 + t2, 4)
            row[f"proposed_{b}_path_only"] = round(
                (phi(d + 1, a0, g, dmax) - phi(d, a0, g, dmax)) + (phi(d, a0, g, dmax) - phi(d + 1, a0, g, dmax)), 12)
        out["dither_cycle_d_to_d+1_to_d"][str(d)] = row

    for D in (5, 10, 20, 40):
        row = {}
        for b, (a0, b0) in blocks.items():
            row[f"shipped_{b}"] = round(sum(v812_path_shaping(x, x - 1, a0, b0) for x in range(D, 0, -1)), 3)
            row[f"proposed_{b}"] = round(phi(0, a0, g, dmax) - phi(D, a0, g, dmax), 3)
        out["approach_D_to_0"][str(D)] = row

    for D in (10, 15, 20):
        row = {}
        for b, (a0, b0) in blocks.items():
            row[f"shipped_{b}"] = round(v812_path_shaping(0, D, a0, b0), 3)
            row[f"proposed_{b}"] = 0.0
        out["last_star_switch_D"][str(D)] = row

    for d in (0, 1, 5, 10, 20, 39):
        a0, b0 = blocks["nets"]
        al, be = v812_path_alpha_beta(d, a0, b0)
        out["per_cell_pay"][str(d)] = {
            "shipped_close_alpha": round(al, 4), "shipped_open_beta": round(be, 4),
            "proposed_close_d+1_to_d": round(phi(d, a0, g, dmax) - phi(d + 1, a0, g, dmax), 4),
        }

    out["checks"] = {
        "proposed_cycle_path_sum_zero": all(abs(v["proposed_nets_path_only"]) < 1e-12 and abs(v["proposed_warm_path_only"]) < 1e-12
                                            for v in out["dither_cycle_d_to_d+1_to_d"].values()),
        "proposed_progress_rule_cycle_equals_stand_still": all(
            abs(v["proposed_nets_idle_progress"] - v["stand_still_2_ticks"]) < 1e-9 and
            abs(v["proposed_warm_idle_progress"] - v["stand_still_2_ticks"]) < 1e-9
            for v in out["dither_cycle_d_to_d+1_to_d"].values()),
        "shipped_warm_cycle_positive_at": [d for d, v in out["dither_cycle_d_to_d+1_to_d"].items() if v["shipped_warm"] > 0],
    }
    out_path.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
