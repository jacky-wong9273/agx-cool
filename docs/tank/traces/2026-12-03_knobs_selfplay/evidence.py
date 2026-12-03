"""Numbers behind the second pass of docs/tank/V10_FINETUNE_PARADIGM.md (sections 10 and 11).

Reads the three fly records, ``review.json`` and the official v11 and v12 own-seat exports.
No weights, no network, no API.

    python3 docs/tank/traces/2026-12-03_knobs_selfplay/evidence.py > evidence.json
"""

from __future__ import annotations

import json
import math
import os
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from tank.v10.clones import parse  # noqa: E402
from tank.v10.official import place_of  # noqa: E402

TRACES = os.path.join(REPO, "docs", "tank", "traces")
V11 = "f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a"
V12 = "0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe"
LIVE = {
    "v11": [("2026-12-01_08hkt", os.path.join("excluded", "v11"), V11)],
    "v12": [("2026-12-01_08hkt", "", V12), ("2026-12-03_08hkt", os.path.join("excluded", "v12"), V12)],
}
Z95 = 1.6448536269514722
Z80 = 0.8416212335729143


def _json(*parts: str) -> dict:
    with open(os.path.join(TRACES, *parts)) as f:
        return json.load(f)


def phi(z: float) -> float:
    return 0.5 * math.erfc(-z / math.sqrt(2))


def flies() -> dict:
    first = _json("2026-12-01_finetune_first", "first_run.json")
    warm = _json("2026-12-02_finetune_warm", "warm_run.json")
    adv = _json("2026-12-03_finetune_review", "adv_fly.json")
    fc, wc, ac = first["config"], warm["config"], adv["config"]
    fr, wr, ar = first["reported"], warm["reported"], adv["reported"]
    return {
        "first": {
            "objective": "NLL", "lr": fc["lr"], "warmup_epochs": 0, "lr_end": fc["lr"], "minibatch": fc["minibatch"],
            "epochs_planned": fc["epochs"], "epochs_run": fr["epochs"], "stop": fr["stop"], "steps": fr["updates"],
            "kl_after": fr["log"][-1]["minibatch_kl"], "holdout_nll": [fr["holdout_nll_before"], fr["holdout_nll_after"]],
            "holdout_nll_by_epoch": [r["holdout_nll"] for r in fr["log"]],
            "holdout_minus_train_nll_by_epoch": first["derived"]["holdout_minus_train_by_epoch"],
            "holdout_decisions_changed": None, "play": None,
        },
        "warm": {
            "objective": wc["objective"], "place_weight": wc["place_weight"], "lr": wc["lr"], "warmup_epochs": wc["warmup_epochs"],
            "lr_end": wc["lr_end"], "minibatch": wc["minibatch"], "epochs_planned": wc["epochs"], "epochs_run": wr["epochs"],
            "stop": wr["stop"], "kl_undone": wr["kl_undone"], "lr_scale_at_stop": wr["lr_scale"],
            "steps": wr["epochs"] * wr["steps_per_epoch"], "kl_after": wr["holdout_kl_after"],
            "holdout_nll": [wr["holdout_nll_before"], wr["holdout_nll_after"]],
            "holdout_decisions_changed": warm["derived"]["holdout_decisions_changed"],
            "play": {"delta": warm["play"]["validation_chunk_first_0_seeds_200"]["delta"],
                     "se": warm["play"]["validation_chunk_first_0_seeds_200"]["se"], "seeds": "validation 0-199"},
        },
        "adv": {
            "objective": ac["objective"], "lr": ac["lr"], "warmup_epochs": ac["warmup_epochs"], "lr_end": ac["lr_end"],
            "minibatch": ac["minibatch"], "epochs_planned": ac["epochs"], "epochs_run": ar["epochs"], "stop": ar["stop"],
            "best_epoch_by_holdout_gain": ar["best_epoch_by_holdout_gain"], "kl_undone": ar["kl_undone"],
            "kl_coef": [ac["kl_coef"], ar["kl_coef_end"]], "steps": ar["epochs"] * ar["steps_per_epoch"],
            "kl_after": ar["holdout_kl_after"], "holdout_nll": [ar["holdout_nll_before"], ar["holdout_nll_after"]],
            "holdout_decisions_changed": 1 - ar["holdout_agree_after"],
            "play": {str(e): {"delta": ar["screen"][str(e)]["delta"], "se": ar["screen"]["2"]["se"],
                              "se_note": None if e == 2 else "not reported for this epoch; the epoch-2 se of the same 200 dev seeds is used"}
                     for e in (1, 2, 3)},
        },
    }  # fmt: skip


def readings(f: dict) -> dict:
    rows = [("warm", f["warm"]["play"]["delta"], f["warm"]["play"]["se"])]
    rows += [(f"adv_epoch_{e}", f["adv"]["play"][e]["delta"], f["adv"]["play"][e]["se"]) for e in ("1", "2", "3")]
    each = {n: {"delta": d, "se": s, "z": d / s, "one_sided_p_worse": 1 - phi(d / s), "lb_above_0": d - Z95 * s > 0} for n, d, s in rows}
    k = len(rows)
    mean = sum(d for _, d, _ in rows) / k
    se = math.sqrt(sum(s * s for _, _, s in rows)) / k
    p = 0.05
    at_least_two = 1 - (1 - p) ** k - k * p * (1 - p) ** (k - 1)
    return {
        "each": each, "mean": mean, "se_if_independent": se, "lb95_one_sided": mean - Z95 * se, "ub95_one_sided": mean + Z95 * se,
        "significantly_worse": sum(v["lb_above_0"] for v in each.values()), "significantly_better": sum(d + Z95 * s < 0 for _, d, s in rows),
        "chance_two_or_more_significantly_worse_if_no_effect_and_independent": at_least_two,
        "note": "delta = candidate - reference mean place on 200 seeds (lower is better). The three adv screens share seeds and the reference arm, so they are not independent; the se and the chance above treat them as if they were.",
    }  # fmt: skip


def information(f: dict, review: dict) -> dict:
    tau = review["advantage"]["v12_1dec"]["integrated_autocorrelation_decisions"]
    adv_rows = review["flies"]["adv_finetune_rows"]
    warm_rows = 71050
    eff_adv, eff_warm = adv_rows / tau, warm_rows / tau
    mb = f["adv"]["minibatch"]
    per_match_v12 = review["corpora"]["v12_1dec"]["decisions_per_match"]["mean"]
    per_match_v13 = review["corpora"]["v13_2dec"]["decisions_per_match"]["mean"]
    target = review["flies"]["league_ppo_kl_target_per_iteration"]
    return {
        "integrated_autocorrelation_decisions_v12": tau,
        "train_rows": {"first_and_warm": warm_rows, "adv": adv_rows},
        "train_effective_rows": {"first_and_warm": eff_warm, "adv": eff_adv},
        "minibatch": mb, "minibatch_over_adv_effective_rows": mb / eff_adv,
        "passes_over_each_independent_row_per_epoch": tau,
        "kl_after_over_league_kl_target": {k: f[k]["kl_after"] / target for k in ("first", "warm", "adv")},
        "decisions_changed_per_match": {"warm_v12": f["warm"]["holdout_decisions_changed"] * per_match_v12,
                                        "adv_v13": f["adv"]["holdout_decisions_changed"] * per_match_v13},
        "note": "effective rows = rows / integrated autocorrelation time of the advantage target (review.json advantage.v12_1dec)",
    }  # fmt: skip


def live_scaling() -> dict:
    out = {}
    for name, corpora in LIVE.items():
        places = []
        for root, sub, code_hash in corpora:
            base = os.path.join(TRACES, root, sub, "training")
            for fname in sorted(os.listdir(base)):
                with open(os.path.join(base, fname), "rb") as fh:
                    p = parse(fh.read())
                if p.get("problem") or (p.get("who") or {}).get("source_hash") != code_hash:
                    continue
                places.append(place_of(p))
        n = len(places)
        m = sum(places) / n
        sd = math.sqrt(sum((x - m) ** 2 for x in places) / (n - 1))
        out[name] = {"matches": n, "mean_place": m, "sd": sd, "se": sd / math.sqrt(n),
                     "places": {str(k): places.count(k) for k in (1, 2, 3, 4)}, "corpora": [os.path.join(r, s) for r, s, _ in corpora]}  # fmt: skip
    d = out["v12"]["mean_place"] - out["v11"]["mean_place"]
    se = math.sqrt(out["v12"]["se"] ** 2 + out["v11"]["se"] ** 2)
    out["v12_minus_v11"] = {"diff": d, "se": se, "ci95": [d - 1.96 * se, d + 1.96 * se],
                            "diff_detectable_at_80pct_power_one_sided_5pct": (Z95 + Z80) * se}  # fmt: skip
    out["actors"] = {
        "v11": {"iteration": 2123, "trained_decisions": 576038551, "weights_sha256": "786d222c945927ebb19e209f52bb9058275ed3314955d879dd98d6bac675fdbe",
                "source": "origin/cursor/tank-v10-wall-2123-main-tip-4b88 (commit b6ba4e5), docs/tank/traces/tank-v10-wall-2123-2026-11-20-main/why.md"},
        "v12": {"iteration": 7340, "trained_decisions": 2000107094, "weights_sha256": "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4",
                "source": "docs/tank/FLY_v10_official_finetune.md"},
    }  # fmt: skip
    out["note"] = ("v11 is the same Stage 2 league at iteration 2123, live 30 Nov 08:00-11:20 HKT only; v12 is all-day 30 Nov-2 Dec. "
                   "Different hours and days of the field, so the difference also carries field drift.")  # fmt: skip
    return out


def continuation_check(review: dict) -> dict:
    """Arithmetic for the in-run frozen-seat check of the continuation (section 11). Assumptions are named."""
    rows_per_seat = 480
    shares = {"self": 0.35, "frozen": 0.15, "past": 0.25, "anchors": 0.2, "farm": 0.05}
    learners = {"self": 4, "frozen": 3, "past": 1.5, "anchors": 1.5, "farm": 1}
    per_iteration = 262144
    rows_per_table = sum(shares[k] * learners[k] * rows_per_seat for k in shares)
    tables = per_iteration / rows_per_table
    frozen_tables = shares["frozen"] * tables
    sd_u = math.sqrt((1 + 1 / 9 + 1 / 9 + 1) / 4)
    baseline, window = 40, 100
    se = sd_u * math.sqrt(1 / (baseline * frozen_tables) + 1 / (window * frozen_tables))
    threshold_u = -Z95 * se
    return {
        "assumed_rows_per_learner_seat_per_match": rows_per_seat,
        "assumption_source": "official v12/v13 decisions per match, review.json corpora.*.decisions_per_match (475-486); simulator matches are assumed similar",
        "shares": shares, "learner_seats_per_table": learners, "decisions_per_iteration": per_iteration,
        "rows_per_table": rows_per_table, "tables_per_iteration": tables, "frozen_tables_per_iteration": frozen_tables,
        "frozen_utility_sd_per_table": sd_u, "sd_note": "u is in {+1, +1/3, -1/3, -1} for places 1-4 without ties; sd at uniform places",
        "baseline_iterations": baseline, "window_iterations": window, "se_of_difference": se,
        "threshold_frozen_utility_change": threshold_u,
        "threshold_as_frozen_place_change": -1.5 * threshold_u,
        "threshold_as_learner_place_change_per_seat": 1.5 * threshold_u / 3,
        "seconds_per_iteration_at_farm_rate": per_iteration / 3330,
    }  # fmt: skip


def main() -> None:
    review = _json("2026-12-03_finetune_review", "review.json")
    f = flies()
    out = {"kind": "tank v10 second-pass evidence: fine-tune knobs and self-play", "flies": f, "readings": readings(f),
           "information": information(f, review), "live_scaling": live_scaling(), "continuation_check": continuation_check(review)}  # fmt: skip
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
