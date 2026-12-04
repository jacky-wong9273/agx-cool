"""The numbers of docs/tank/V10_CONTINUATION_CHECK.md, derived from run_reported.json and measure.json.

    python3 docs/tank/traces/2026-12-04_continuation_check/design.py

Writes design.json next to this file. Nothing here plays a match; every input is a key of the
two files, named in the output next to the number it gives.
"""

from __future__ import annotations

import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
Z = 1.645
Z80 = Z + 0.8416  # one-sided 5% test with 80% power
LEAGUE_GAP = 7340 - 2123  # league iterations between the wall export (it2123) and the league weights
EARLY_GAP = 2123 - 1100
CONT_UPDATES = 960  # 1000 iterations with a 40-iteration critic warm-up, the failed recipe's cap shape
OLD_UPDATES = 200  # actor updates behind latest.bin at the failed check
BAR_SEEDS = 1200
PLAN_LOOKS, PLAN_END, PLAN_WARMUP, PLAN_FUTILITY = [240, 480, 720], 1000, 40, 720
HARM_Z = 2.576  # one-sided 0.5% per interim look
DRAWS = 400_000


def phi(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def power(effect: float, se: float, z: float = Z) -> float:
    """P(delta < -z se) for a true delta of ``effect`` (negative is better)."""
    return phi(-effect / se - z) if se > 0 else float(effect < 0)


def operating(looks: list[int], end: int, warmup: int, futility_from: int, rate_h: float, rate_p: float, se_h: float,
              se_p: float, z: float, harm_z: float, share_h: float, share_p: float) -> dict:  # fmt: skip
    """The plan's outcome frequencies by simulation, for true rates per 1,000 actor updates (negative is better).

    ``share_*`` is the part of a look's noise variance that every look of that reading shares (the start's arm).
    """
    rng = np.random.default_rng(0)
    its = np.array(looks + [end])
    updates = its - warmup
    k = len(its)

    def deltas(rate: float, se: float, share: float) -> np.ndarray:
        shared = rng.standard_normal((DRAWS, 1))
        own = rng.standard_normal((DRAWS, k))
        return rate * updates / 1000 + se * (math.sqrt(share) * shared + math.sqrt(1 - share) * own)

    dh, dp = deltas(rate_h, se_h, share_h), deltas(rate_p, se_p, share_p)
    alive = np.ones(DRAWS, bool)
    harm_stop = np.zeros(DRAWS, bool)
    fut_stop = np.zeros(DRAWS, bool)
    ended = np.full(DRAWS, end)
    for j in range(k - 1):
        harm = (dh[:, j] - harm_z * se_h > 0) | (dp[:, j] - harm_z * se_p > 0)
        fut = (its[j] >= futility_from) & ~(dh[:, j] < 0)
        hs, fs = alive & harm, alive & ~harm & fut
        harm_stop |= hs
        fut_stop |= fs
        ended[hs | fs] = its[j]
        alive &= ~(hs | fs)
    worse = (dh[:, -1] - z * se_h > 0) | (dp[:, -1] - z * se_p > 0)
    passed = alive & ~worse & (dh[:, -1] + z * se_h < 0)
    return {"rate_h": rate_h, "rate_p": rate_p, "pass": float(passed.mean()), "stopped_for_harm": float(harm_stop.mean()),
            "stopped_for_futility": float(fut_stop.mean()), "failed_at_the_end": float((alive & ~passed).mean()),
            "mean_iterations": float(ended.mean())}  # fmt: skip


def main() -> None:
    with open(os.path.join(HERE, "run_reported.json")) as f:
        rep = json.load(f)
    with open(os.path.join(HERE, "measure.json")) as f:
        m = json.load(f)
    run, e1, c1, e2 = rep["run"], m["E1_frozen_tables"], m["E1_contrasts"], m["E2_paired"]
    var_table = rep["derived"]["variance"]["per_table_var_if_equal_in_both_periods"]
    base, win = run["check"]["baseline"], run["check"]["window"]
    null = e1["start_sample_random"]
    out: dict = {"kind": "tank v10 continuation check review: derived numbers", "script": os.path.relpath(__file__, os.path.join(HERE, "..", "..", "..", "..")),
                 "inputs": ["run_reported.json", "measure.json"]}  # fmt: skip

    # 1. the old statistic at the start, measured on other seeds
    se_b = math.sqrt(var_table / base["tables"])
    se_w = math.sqrt(var_table / win["tables"])
    pooled_n = base["tables"] + null["tables"]
    pooled_mean = (base["mean"] * base["tables"] + null["u_frozen_mean"] * null["tables"]) / pooled_n
    se_pooled = math.sqrt(var_table / pooled_n)
    out["old_statistic_at_the_start"] = {
        "from": "measure.json E1_frozen_tables.start_sample_random (dev 10000-11999) and run_reported.json run.check",
        "dev_mean": null["u_frozen_mean"], "dev_se": null["u_frozen_se"],
        "run_baseline_mean": base["mean"], "run_baseline_se": se_b,
        "baseline_minus_dev": base["mean"] - null["u_frozen_mean"],
        "baseline_minus_dev_z": (base["mean"] - null["u_frozen_mean"]) / math.hypot(se_b, null["u_frozen_se"]),
        "run_window_mean": win["mean"], "run_window_se": se_w,
        "window_minus_dev": win["mean"] - null["u_frozen_mean"],
        "window_minus_dev_z": (win["mean"] - null["u_frozen_mean"]) / math.hypot(se_w, null["u_frozen_se"]),
        "window_minus_pooled_start": win["mean"] - pooled_mean,
        "window_minus_pooled_start_z": (win["mean"] - pooled_mean) / math.hypot(se_w, se_pooled),
        "dev_per_table_var": null["u_frozen_var"], "run_per_table_var": var_table,
        "note": "a diagnostic of the design only; it is not applied to the failed run, which stays failed and is not exported",
    }  # fmt: skip

    # 2. what the old statistic is made of, at the start weights
    out["old_statistic_decomposition"] = {
        "from": "measure.json E1_contrasts",
        "loadout": {k: c1["loadout_boost"][k] for k in ("diff", "se_paired", "z_paired")},
        "sampling": {k: c1["sampling_off"][k] for k in ("diff", "se_paired", "z_paired")},
        "sharpening_t0.9": {k: c1["sharpening_t0.9"][k] for k in ("diff", "se_paired", "z_paired", "entropy_change")},
        "sharpening_t0.8": {k: c1["sharpening_t0.8"][k] for k in ("diff", "se_paired", "z_paired", "entropy_change")},
        "boost_learners_sample_vs_argmax": e1["start_sample_boost"]["u_frozen_mean"] - e1["start_argmax_boost"]["u_frozen_mean"],
        "learner_seats_on_the_exported_loadout": 1 / 5,
        "skills": "tank/v10/league.py SKILLS = spec skills ['shield', 'boost', 'cloak', 'repair', 'pierce'], one drawn per learner seat",
    }  # fmt: skip

    # 3. how fast the league moved, on each statistic
    def rate(diff: float, gap: int) -> float:
        return diff / gap * 1000

    hist = {
        "old_statistic": {"1100_to_2123": c1["league_1100_to_2123"]["diff"], "2123_to_7340": c1["league_2123_to_7340"]["diff"],
                          "se": [c1["league_1100_to_2123"]["se_paired"], c1["league_2123_to_7340"]["se_paired"]]},
        "head_to_head": {"1100_to_2123": e2["it2123_vs_it1100_field"]["delta"], "2123_to_7340": e2["league_vs_it2123_field"]["delta"],
                         "se": [e2["it2123_vs_it1100_field"]["se"], e2["league_vs_it2123_field"]["se"]]},
        "calibration_pool": {"1100_to_2123": e2["it2123_vs_it1100_calibration"]["delta"], "2123_to_7340": e2["league_vs_it2123_calibration"]["delta"],
                             "se": [e2["it2123_vs_it1100_calibration"]["se"], e2["league_vs_it2123_calibration"]["se"]]},
    }  # fmt: skip
    for v in hist.values():
        v["per_1000_iterations"] = {"1100_to_2123": rate(v["1100_to_2123"], EARLY_GAP), "2123_to_7340": rate(v["2123_to_7340"], LEAGUE_GAP)}
    out["league_history"] = {
        "from": "measure.json E1_contrasts.league_* (old statistic, utility) and E2_paired.*_vs_* (place); iterations 1100, 2123, 7340",
        "iterations": {"1100_to_2123": EARLY_GAP, "2123_to_7340": LEAGUE_GAP}, **hist,
        "per_seed_sd": {"head_to_head": [e2[k]["sd"] for k in ("v13_vs_league_field", "league_vs_it2123_field", "it2123_vs_it1100_field")],
                        "calibration_pool": [e2[k]["sd"] for k in ("v13_vs_league_calibration", "league_vs_it2123_calibration",
                                                                   "it2123_vs_it1100_calibration")]},  # fmt: skip
        "sensitivity_2123_to_7340_in_sd_per_seed": {"head_to_head": -e2["league_vs_it2123_field"]["delta"] / e2["league_vs_it2123_field"]["sd"],
                                                    "calibration_pool": -e2["league_vs_it2123_calibration"]["delta"] / e2["league_vs_it2123_calibration"]["sd"]},
    }  # fmt: skip

    # 4. the old check against the league's own late rate
    old_rate = hist["old_statistic"]["per_1000_iterations"]["2123_to_7340"]
    old_effect_end = old_rate * OLD_UPDATES / 1000
    old_effect_window = old_effect_end * rep["derived"]["window_reads_drifting_weights"]["window_mean_over_final_if_linear_growth"]
    se_old = run["check"]["se"]
    out["old_check_power_at_the_late_league_rate"] = {
        "effect_at_latest_bin": old_effect_end, "effect_window_mean": old_effect_window, "se": se_old,
        "threshold": rep["derived"]["recomputed"]["threshold_diff"], "power": power(old_effect_window, se_old),
        "late_league_iterations_for_the_threshold": rep["derived"]["recomputed"]["threshold_diff"] / old_rate * 1000,
    }  # fmt: skip

    # 5. the revised check and the bar, at the league's late rates
    sd_h = e2["league_vs_it2123_field"]["sd"]
    sd_p = max(e2["v13_vs_league_calibration"]["sd"], e2["league_vs_it2123_calibration"]["sd"])
    h_eff = hist["head_to_head"]["per_1000_iterations"]["2123_to_7340"] * CONT_UPDATES / 1000
    p_eff = hist["calibration_pool"]["per_1000_iterations"]["2123_to_7340"] * CONT_UPDATES / 1000
    plan = {}
    for n in (400, 600, 1000, 1500):
        se = sd_h / math.sqrt(n)
        # P(head-to-head delta >= 0 at iteration 720, 680 of the 960 updates) when the gain grows linearly to h_eff
        plan[str(n)] = {"se": se, "power_at_late_rate": power(h_eff, se), "effect_for_80pct": -Z80 * se,
                        "futility_loss_at_720_if_linear": phi((h_eff * 680 / CONT_UPDATES) / se)}  # fmt: skip
    se_bar = sd_p / math.sqrt(BAR_SEEDS)
    out["revised_check_and_bar"] = {
        "continuation_actor_updates": CONT_UPDATES,
        "head_to_head_sd": sd_h, "head_to_head_effect_at_late_rate": h_eff, "head_to_head_by_seeds": plan,
        "pool_sd": sd_p, "pool_effect_at_late_rate": p_eff,
        "pool_dev_400": {"se": sd_p / 20, "lb_above_0_if_no_change": 0.05},
        "bar": {"seeds": BAR_SEEDS, "se": se_bar, "effect_for_80pct": -Z80 * se_bar, "power_at_late_rate": power(p_eff, se_bar),
                "late_league_iterations_for_80pct_at_the_late_rate": -Z80 * se_bar / hist["calibration_pool"]["per_1000_iterations"]["2123_to_7340"] * 1000},
        "rates_are_averages": "each late rate averages iterations 2123-7340; the pool rate fell from the earlier span to this one, so the rate after 7340 is likely lower",
    }  # fmt: skip

    # 6. farm cost of the plan (training figures of the failed run; evaluate figures of the warm fly)
    thr = rep["derived"]["throughput"]
    train_rate = thr["matches_per_iteration"] / thr["seconds_per_iteration"]
    pool_rate = 1600 / 2209 * 2  # warm_run.json validation_chunk_first_0_seeds_200: 200 seeds x 2 arms x 4 rotations in 2,209 s at 2 workers
    h_matches, p_matches = 4 * 1000, 4 * 400
    out["farm_cost"] = {
        "from": ("run_reported.json derived.throughput; docs/tank/traces/2026-12-02_finetune_warm/warm_run.json "
                 "validation_chunk_first_0_seeds_200 (2,209 s per 1,600 pool matches at 2 workers, scaled to 4)"),
        "training_matches_per_s": train_rate, "pool_matches_per_s_at_4_workers": pool_rate,
        "look_hours": (h_matches / train_rate + p_matches / pool_rate) / 3600,
        "start_arm_hours": (h_matches / train_rate + p_matches / pool_rate) / 3600,
        "training_hours_1000_iterations": 1000 * thr["seconds_per_iteration"] / 3600,
        "note": "head-to-head matches are taken at the training rollout's rate (four v10 seats, plus the update), an upper bound on their time",
    }  # fmt: skip
    out["farm_cost"]["run_hours_with_4_looks_and_start_arm"] = (out["farm_cost"]["training_hours_1000_iterations"]
                                                               + 5 * out["farm_cost"]["look_hours"])  # fmt: skip

    # 7. the plan's decisions at every look together: shared start arm, harm stops, futility
    arms = {}
    for k in ("league_vs_it2123_field", "league_vs_it2123_calibration", "v13_vs_league_field", "v13_vs_league_calibration"):
        c = np.array([sum(x[2]) / 4 for x in e2[k]["per_seed"]])
        r = np.array([sum(x[3]) / 4 for x in e2[k]["per_seed"]])
        cov = np.cov(c, r)
        # two looks' candidates covary with each other as a candidate does with the start; the start's arm is the same rows
        share = (cov[1, 1] - cov[0, 1]) / (cov[0, 0] + cov[1, 1] - 2 * cov[0, 1])
        arms[k] = {"corr_cand_ref_per_seed": float(np.corrcoef(c, r)[0, 1]), "sd_cand": float(c.std(ddof=1)),
                   "sd_ref": float(r.std(ddof=1)), "shared_share_between_looks": float(share)}  # fmt: skip
    share_h = arms["league_vs_it2123_field"]["shared_share_between_looks"]
    share_p = arms["league_vs_it2123_calibration"]["shared_share_between_looks"]
    rates = {"h": hist["head_to_head"]["per_1000_iterations"]["2123_to_7340"], "p": hist["calibration_pool"]["per_1000_iterations"]["2123_to_7340"]}
    se_h, se_p = sd_h / math.sqrt(1000), sd_p / math.sqrt(400)
    scenarios = {
        "no_change": (0.0, 0.0),
        "late_league_rates": (rates["h"], rates["p"]),
        "late_head_to_head_rate_pool_flat": (rates["h"], 0.0),
        "half_the_late_head_to_head_rate_pool_flat": (rates["h"] / 2, 0.0),
        "worse_at_the_late_rates": (-rates["h"], -rates["p"]),
    }
    def table(harm_z: float, sh: float, sp: float) -> dict:
        return {name: operating(PLAN_LOOKS, PLAN_END, PLAN_WARMUP, PLAN_FUTILITY, h, p, se_h, se_p, Z, harm_z, sh, sp)
                for name, (h, p) in scenarios.items()}  # fmt: skip

    oc = {f"harm_z_{hz}": table(hz, share_h, share_p) for hz in (Z, HARM_Z)}
    oc[f"harm_z_{HARM_Z}_both_shares_0.5"] = table(HARM_Z, 0.5, 0.5)
    oc[f"harm_z_{HARM_Z}_both_shares_0.9"] = table(HARM_Z, 0.9, 0.9)
    out["plan_operating_characteristics"] = {
        "model": ("each look's delta is rate x (actor updates behind its weights) / 1000 plus noise; the start's arm is "
                  "played once and shared by every look, so part of the noise is common to the looks. That part is taken "
                  "from the 2123-to-7340 arms (candidates alike to each other as to the start); 0.5 and 0.9 are the "
                  "sensitivity for successive candidates closer to each other"),
        "shared_share": {"head_to_head": share_h, "pool": share_p},
        "looks": PLAN_LOOKS, "end": PLAN_END, "warmup": PLAN_WARMUP, "futility_from": PLAN_FUTILITY,
        "head_to_head": {"seeds": 1000, "sd": sd_h, "se": se_h}, "pool": {"seeds": 400, "sd": sd_p, "se": se_p},
        "rates_per_1000_iterations": rates, "draws": DRAWS, "rng_seed": 0,
        "arm_correlation_seen": arms, "by_harm_z": oc,
    }  # fmt: skip
    path = os.path.join(HERE, "design.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
