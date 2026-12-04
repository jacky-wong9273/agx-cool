"""The numbers of docs/tank/V10_CONTINUATION_RESUME.md: the funded continuation's length, its jobs and its looks.

    python3 docs/tank/traces/2026-12-04_continuation_resume/budget.py

Writes budget.json next to this file. Nothing here plays a match. The inputs are the files of
docs/tank/traces/2026-12-04_continuation_check (run_reported.json, design.json) and that folder's
design.py, whose simulation of a plan's decisions is reused as it is. Each output names its source.
"""

from __future__ import annotations

import importlib.util
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "..", "2026-12-04_continuation_check")
_spec = importlib.util.spec_from_file_location("continuation_check_design", os.path.join(CHECK, "design.py"))
design = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(design)

WARMUP = 40  # continuation.critic_warmup_iterations of every continuation config so far
END = 4000
MAX_DECISIONS = 1_200_000_000
JOB_HOURS = 48  # #SBATCH --time=48:00:00, docs/TRAINING_SBATCH.md
MAX_HOURS = 36  # run.max_hours: elapsed hours of one train process
BAR_CHUNKS = 6  # 1,200 validation seeds as six 200-seed chunks, continue.sbatch
TRAIN_USABLE = 2_400_000  # tank/v10/guard.py: train-stream indices of one seed
SEEDS = {"head_to_head": {"first": 15000, "seeds": 1000}, "pool": {"first": 16000, "seeds": 400, "pool": "calibration"}}
CANDIDATES = {
    "A": {"looks": [240, 1000, 2000, 3000], "futility_from": 1000},
    "B": {"looks": [240, 1000, 2000, 3000], "futility_from": 2000},
    "C": {"looks": [240, 480, 1000, 2000, 3000], "futility_from": 1000},
    "D": {"looks": [240, 2000], "futility_from": 2000},
    "E": {"looks": [240, 1000, 2000, 3000], "futility_from": 3000},
}
CHOSEN = "B"


def main() -> None:
    with open(os.path.join(CHECK, "run_reported.json")) as f:
        rep = json.load(f)
    with open(os.path.join(CHECK, "design.json")) as f:
        d = json.load(f)
    thr = rep["derived"]["throughput"]
    bar = d["revised_check_and_bar"]["bar"]
    oc = d["plan_operating_characteristics"]
    cost = d["farm_cost"]
    rates = oc["rates_per_1000_iterations"]
    se_h, se_p = oc["head_to_head"]["se"], oc["pool"]["se"]
    share_h, share_p = oc["shared_share"]["head_to_head"], oc["shared_share"]["pool"]
    out: dict = {"kind": "tank v10 funded continuation: budget, jobs and looks",
                 "script": os.path.relpath(__file__, os.path.join(HERE, "..", "..", "..", "..")),
                 "inputs": ["../2026-12-04_continuation_check/run_reported.json", "../2026-12-04_continuation_check/design.json",
                            "../2026-12-04_continuation_check/design.py (operating)"]}  # fmt: skip

    # 1. how long: the bar's power at the late pool rate, by length
    by_len = {}
    for end in (1000, 1200, 2000, 3000, 3983, 4000, 4500, 5000):
        effect = rates["p"] * (end - WARMUP) / 1000
        by_len[str(end)] = {"actor_updates": end - WARMUP, "pool_effect_at_late_rate": effect, "bar_power": design.power(effect, bar["se"])}
    out["bar_power_by_length"] = {
        "from": "design.json revised_check_and_bar.bar (se at 1,200 seeds) and plan_operating_characteristics.rates_per_1000_iterations.p",
        "warmup": WARMUP, "bar_se": bar["se"], "effect_for_80pct": bar["effect_for_80pct"],
        "updates_for_80pct": bar["late_league_iterations_for_80pct_at_the_late_rate"],
        "by_iterations": by_len,
        "note": "the rate is the 2123-to-7340 average; design.json says the rate after 7340 is likely lower, so 80% is the most this length buys",
    }  # fmt: skip

    # 2. the budget at that length
    train_h = END * thr["seconds_per_iteration"] / 3600
    decisions = END * thr["decisions_per_iteration"]
    matches = END * thr["matches_per_iteration"]
    out["budget"] = {
        "from": "run_reported.json derived.throughput (the failed run, 240 iterations on gpu-4080-401, 4 workers)",
        "iterations": END, "warmup": WARMUP, "actor_updates": END - WARMUP,
        "seconds_per_iteration": thr["seconds_per_iteration"], "training_hours": train_h,
        "decisions_per_iteration": thr["decisions_per_iteration"], "decisions_at_the_end": decisions,
        "max_decisions": MAX_DECISIONS, "max_decisions_per_iteration_before_it_binds": MAX_DECISIONS / END,
        "max_decisions_headroom": MAX_DECISIONS / decisions - 1,
        "overshoot_per_iteration_measured": thr["decisions_per_iteration"] - 262144,
        "matches_at_the_end": matches, "train_stream_indices_of_a_seed": TRAIN_USABLE,
        "train_stream_share_used": matches / TRAIN_USABLE,
    }  # fmt: skip

    # 3. the looks: candidates and the chosen plan
    scenarios = {
        "no_change": (0.0, 0.0),
        "late_league_rates": (rates["h"], rates["p"]),
        "half_the_late_rates": (rates["h"] / 2, rates["p"] / 2),
        "late_head_to_head_rate_pool_flat": (rates["h"], 0.0),
        "worse_at_the_late_rates": (-rates["h"], -rates["p"]),
    }
    cands = {}
    for name, c in CANDIDATES.items():
        table = {}
        for sc, (h, p) in scenarios.items():
            r = design.operating(c["looks"], END, WARMUP, c["futility_from"], h, p, se_h, se_p, design.Z, design.HARM_Z, share_h, share_p)
            r["bar_power"] = design.power(p * (END - WARMUP) / 1000, bar["se"])
            r["export"] = r["pass"] * r["bar_power"]
            table[sc] = r
        n_looks = len(c["looks"]) + 1
        cands[name] = {**c, "end": END, "look_matches_hours": (n_looks + 1) * cost["look_hours"], "scenarios": table}
    out["plans"] = {
        "from": "design.py operating() with design.json plan_operating_characteristics (se, shared_share, rates) and harm z 2.576",
        "scenarios_per_1000_iterations": {k: {"head_to_head": v[0], "pool": v[1]} for k, v in scenarios.items()},
        "candidates": cands,
        "export_is": "P(the play check passes) x P(the bar passes); the bar reads 1,200 validation seeds, disjoint from the dev seeds of the check",
        "draws": design.DRAWS, "rng_seed": 0,
    }  # fmt: skip
    chosen = CANDIDATES[CHOSEN]
    plan = {"split": "dev", "z": design.Z, "harm_z": design.HARM_Z, "looks": chosen["looks"], "futility_from": chosen["futility_from"], **SEEDS}
    out["chosen"] = {"name": CHOSEN, "play_check": plan,
                     "why": ("B passes as often as E (futility only from 3000) under the late and the half rates; A, futility "
                             "from 1000, loses about a tenth of the half-rate runs, which the bar still passes a third of the "
                             "time; B still ends a run that has not moved head to head by 2000, and its harm looks at 240 and "
                             "1000 fall in the first 48-hour job")}  # fmt: skip

    # 4. the jobs: 36 hours of a train process, 12 for a look in flight, the final look and the bar
    look_h, start_h = cost["look_hours"], cost["start_arm_hours"]
    pool_rate = cost["pool_matches_per_s_at_4_workers"]
    field_rate = cost["training_matches_per_s"]
    bar_h = (1200 * 2 * 4 / pool_rate + 1200 * 2 * 4 / field_rate) / 3600
    s_it = thr["seconds_per_iteration"]
    jobs, it, played_start = [], 0, False
    looks = chosen["looks"]
    while it < END:
        clock, first, done_looks = 0.0, it, []
        while it < END and clock < MAX_HOURS * 3600:
            clock += s_it
            it += 1
            if it in looks:
                clock += (0 if played_start else start_h * 3600) + look_h * 3600
                played_start = True
                done_looks.append(it)
        job = {"first_iteration": first, "last_iteration": it, "looks": done_looks, "train_process_hours": clock / 3600}
        if it >= END:
            job["final_look_hours"] = look_h
            job["bar_hours"] = bar_h
            job["hours"] = clock / 3600 + look_h + bar_h
        else:
            job["hours"] = clock / 3600
        jobs.append(job)
    worst = MAX_HOURS + s_it / 3600 + max(look_h, 0) + start_h
    out["jobs"] = {
        "from": ("budget, design.json farm_cost (look_hours, start_arm_hours: 4,000 head-to-head matches at the training rate and "
                 "1,600 pool matches at 1.45/s), the bar as 9,600 pool and 9,600 field matches at the same rates"),
        "job_hours": JOB_HOURS, "max_hours": MAX_HOURS, "reserve_hours": JOB_HOURS - MAX_HOURS,
        "plan": jobs, "count": len(jobs),
        "bar_hours_at_4_workers": bar_h,
        "worst_train_process_hours": worst,
        "worst_train_process_note": "max_hours is read at the top of the loop: one more iteration, then a look in flight (the start's arm too at the first)",
        "worst_last_job_hours": MAX_HOURS + s_it / 3600 + look_h + bar_h,
        "slack_in_the_last_job_hours": JOB_HOURS - (MAX_HOURS + s_it / 3600 + look_h + bar_h),
        "speed_that_still_fits": (JOB_HOURS - MAX_HOURS) / (s_it / 3600 + look_h + bar_h),
        "speed_note": "the reserve holds a look in flight, the final look and the bar when they run this many times slower than measured",
    }  # fmt: skip
    path = os.path.join(HERE, "budget.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(json.dumps({k: out[k] for k in ("budget", "chosen", "jobs")}, indent=1))
    for name, c in cands.items():
        print(name, c["looks"], c["futility_from"], {k: (round(v["pass"], 3), round(v["export"], 3), round(v["mean_iterations"])) for k, v in c["scenarios"].items()})


if __name__ == "__main__":
    main()
