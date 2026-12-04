"""The failed continuation's in-run check, as reported, and what follows from it by arithmetic alone.

Writes run_reported.json next to this script. No match is played. The inputs are the
figures of runs/continue_2026-12-03/run.json as reported in the 4 Dec 2026 brief from the
Windows snapshot (see SOURCE); the run directory itself is not in the repository.

    python3 docs/tank/traces/2026-12-04_continuation_check/reported.py
"""

from __future__ import annotations

import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

SOURCE = {
    "run_dir": "runs/continue_2026-12-03/",
    "snapshot": "C:\\Users\\jackywong\\Projects\\~\\tank-v10-seat\\runs\\continue_2026-12-03\\ (Windows copy of the farm tree), inspected 2026-12-04 09:36 HKT",
    "reported_in": "4 Dec 2026 brief to this review (Jacky via Tank Game Expert)",
    "files_not_in_repo": ["run.json", "log.jsonl", "train.log", "preflight.json", "weights/*.bin", "ckpt.pt"],
}
RUN = {
    "config": "tank/v10/config.continue.json at a7547537f42d05f51e22346f78e53325229cd082",
    "preflight": {"passed": True, "at": "2026-12-03T07:43:29Z", "waivers": []},
    "host": {"hostname": "gpu-4080-401", "python": "3.13.7", "gpu": "RTX 4080 SUPER", "gpu_memory_gb": 15.6, "cpus": 16, "workers": 4},
    "initialization": {
        "actor_sha256": "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4",
        "critic_sha256": "10b973fe78b12eed88dc726df4c130018dcf9d1fd61cd1754efb3339723a9e0c",
        "critic_checkpoint_iteration": 7340,
    },
    "iteration": 240, "train_seconds": 18200.1, "run_decisions": 65654851, "trained_decisions": 2065761945, "matches": 49664,
    "check": {
        "at_iteration": 240, "z_required": 1.645, "rule": "window - baseline < -z * se", "passed": False,
        "baseline": {"iterations": [1, 40], "tables": 1055, "mean": 0.3721958925750395},
        "window": {"iterations": [141, 240], "tables": 3262, "mean": 0.3339464541181279},
        "diff": -0.03824943845691159, "se": 0.02401117072535834, "z": -1.5929851523864318,
    },
    "check_failed": True,
    "weights": {
        "frozen.bin": "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4",
        "latest.bin": "9938f7bf3fbb9818981601974e066674a7498ce5dc34b1485a5629dd58b92c20",
        "snap_000240.bin": "c4bc41ad7670e04d86e82d05f2451a86fabd021f55c76769a6cb892003f834fd",
        "snapshots": "every 10 iterations from 50 to 240",
    },
    "absent": ["val_vs_league*.json", "field_vs_league*.json", "tank_v10_export.js"],
}
WARMUP = 40


def phi(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def main() -> None:
    c = RUN["check"]
    nb, nw, se, diff, zr = c["baseline"]["tables"], c["window"]["tables"], c["se"], c["diff"], c["z_required"]
    inv = 1 / nb + 1 / nw
    var = se * se / inv
    z80 = 1.6448536269514722 + 0.8416212335729143
    learn_iters = RUN["iteration"] - WARMUP
    # rollouts of iteration i use the weights after max(0, i - 1 - WARMUP) actor updates
    updates_in_window = [i - 1 - WARMUP for i in range(c["window"]["iterations"][0], c["window"]["iterations"][1] + 1)]
    derived = {
        "recomputed": {
            "diff": c["window"]["mean"] - c["baseline"]["mean"],
            "z": diff / se,
            "threshold_diff": -zr * se,
            "p_one_sided_under_no_change": phi(diff / se),
            "margin_to_threshold": diff + zr * se,
        },
        "variance": {
            "per_table_var_if_equal_in_both_periods": var,
            "per_table_sd": math.sqrt(var),
            "uniform_places_var": 5 / 9,
            "share_of_se2_from_baseline": (1 / nb) / inv,
            "share_of_se2_from_window": (1 / nw) / inv,
        },
        "tables_per_iteration": {"baseline": nb / 40, "window": nw / 100, "pre_registered_estimate": 32},
        "throughput": {
            "decisions_per_iteration": RUN["run_decisions"] / RUN["iteration"],
            "matches_per_iteration": RUN["matches"] / RUN["iteration"],
            "seconds_per_iteration": RUN["train_seconds"] / RUN["iteration"],
            "decisions_per_second": RUN["run_decisions"] / RUN["train_seconds"],
            "actor_updates": learn_iters,
        },
        "scales": {
            "rule": "with no ties a seat's place is (5 - 3u) / 2, so a change of u by d is a change of place by -1.5 d; "
                    "u is the mean over the three rivals of +1 (ahead) or -1 (behind), so d is twice the change of the "
                    "probability of finishing ahead of one rival",
            "diff_as_frozen_place": -1.5 * diff,
            "threshold_as_frozen_place": 1.5 * zr * se,
            "diff_as_pairwise_probability": diff / 2,
            "threshold_as_pairwise_probability": -zr * se / 2,
            "baseline_frozen_place_if_no_ties": (5 - 3 * c["baseline"]["mean"]) / 2,
            "baseline_frozen_ahead_of_a_sampling_copy": (1 + c["baseline"]["mean"]) / 2,
        },
        "power": {
            "rule": "P(pass) = Phi(|delta| / se - z_required) for a true change delta of the window mean, at this se",
            "delta_for_50pct": -zr * se,
            "delta_for_80pct": -z80 * se,
            "at_delta": {f"{d:.2f}": phi(d / se - zr) for d in (0.0, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.10)},
            "repeat_pass_probability_if_true_delta_equals_observed": phi(-diff / se - zr),
            "likelihood_ratio_observed_vs_zero": math.exp((diff / se) ** 2 / 2),
        },
        "window_reads_drifting_weights": {
            "rule": "rollouts of iteration i are played by the weights after i - 41 actor updates (train.py step: the "
                    "rollout uses current_<i-1>, the actor trains from iteration 41)",
            "actor_updates_behind_window_rollouts": [updates_in_window[0], updates_in_window[-1]],
            "latest_bin_actor_updates": learn_iters,
            "window_mean_over_final_if_linear_growth": (sum(updates_in_window) / len(updates_in_window)) / learn_iters,
        },
        "snap_000240_is_not_latest": "snap_000240.bin is the file that played iteration 240 (train.py copies current, the "
                                     "pre-update weights, into the snapshot); latest.bin is saved after that iteration's "
                                     "update, so the two differ by one PPO update by construction",
    }  # fmt: skip
    doc = {"kind": "tank v10 continuation check, as reported", "script": "docs/tank/traces/2026-12-04_continuation_check/reported.py",
           "source": SOURCE, "run": RUN, "derived": derived}  # fmt: skip
    out = os.path.join(HERE, "run_reported.json")
    with open(out, "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    print(json.dumps(derived, indent=1))


if __name__ == "__main__":
    main()
