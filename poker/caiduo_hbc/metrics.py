"""Exact requested action, type, applied action, streets, and raise-to gaps.

The pass bits for G1, G2, and G3 are separate from the report. Type agreement
and applied agreement are never the pass bit. Rates use exact integer counts
divided by the decision count, the same comparison `measure.py` uses
(`exact_n / n >= 0.9`).
"""

from __future__ import annotations

from poker.caiduo_hbc.sealed import (
    G1_EXACT,
    G2_BOTH_RAISE,
    G2_EXACT,
    G2_POSTFLOP,
    G2_TYPE,
    G3_EXPANDED_MIN,
    G3_EXPANDED_N,
    G3_ORIGINAL_MIN,
    G3_ORIGINAL_N,
    G3_RATE,
    POSTFLOP,
    STREETS,
)


def gap_bucket(gap: int) -> str:
    if gap == 0:
        return "0"
    if gap <= 10:
        return "1_10"
    if gap <= 50:
        return "11_50"
    if gap <= 200:
        return "51_200"
    return "gt_200"


def _pair(example: dict, kind: str) -> tuple[str, int | None]:
    return example[f"{kind}_type"], example[f"{kind}_to"]


def _same(left: tuple[str, int | None], right: tuple[str, int | None]) -> bool:
    return left == right


def summarize(examples: list[dict], preds: list[dict]) -> dict:
    if len(examples) != len(preds):
        raise ValueError("prediction count does not match decisions")
    n = len(examples)
    exact = type_hit = applied_exact = applied_type = faults = 0
    by_street_n = {street: 0 for street in STREETS}
    by_street_exact = {street: 0 for street in STREETS}
    by_street_type = {street: 0 for street in STREETS}
    postflop_n = postflop_exact = 0
    both_raise = both_raise_exact = 0
    gap_sum = 0
    gaps = {"0": 0, "1_10": 0, "11_50": 0, "51_200": 0, "gt_200": 0}
    for example, pred in zip(examples, preds):
        got = (pred["type"], pred["to"] if pred["type"] in ("bet", "raise") else None)
        requested = _pair(example, "requested")
        applied = _pair(example, "applied")
        if not pred.get("legal", False):
            faults += 1
        street = example["street"]
        by_street_n[street] = by_street_n.get(street, 0) + 1
        if _same(got, requested):
            exact += 1
            by_street_exact[street] = by_street_exact.get(street, 0) + 1
            if street in POSTFLOP:
                postflop_exact += 1
        if got[0] == requested[0]:
            type_hit += 1
            by_street_type[street] = by_street_type.get(street, 0) + 1
        if _same(got, applied):
            applied_exact += 1
        if got[0] == applied[0]:
            applied_type += 1
        if street in POSTFLOP:
            postflop_n += 1
        if requested[0] == "raise" and got[0] == "raise" and requested[1] is not None and got[1] is not None:
            both_raise += 1
            gap = abs(int(got[1]) - int(requested[1]))
            gap_sum += gap
            if gap == 0:
                both_raise_exact += 1
            gaps[gap_bucket(gap)] += 1
    streets = {}
    for street in STREETS:
        sn = by_street_n.get(street, 0)
        streets[street] = {
            "n": sn,
            "exact": f"{by_street_exact.get(street, 0)}/{sn}" if sn else "0/0",
            "type": f"{by_street_type.get(street, 0)}/{sn}" if sn else "0/0",
        }
    return {
        "n": n,
        "exact_requested_n": exact,
        "exact_requested": f"{exact}/{n}" if n else "0/0",
        "exact_requested_rate": (exact / n) if n else 0.0,
        "type_requested_n": type_hit,
        "type_requested": f"{type_hit}/{n}" if n else "0/0",
        "type_requested_rate": (type_hit / n) if n else 0.0,
        "exact_applied_n": applied_exact,
        "exact_applied": f"{applied_exact}/{n}" if n else "0/0",
        "type_applied_n": applied_type,
        "type_applied": f"{applied_type}/{n}" if n else "0/0",
        "legality_faults": faults,
        "postflop_n": postflop_n,
        "postflop_exact_n": postflop_exact,
        "postflop_exact_rate": (postflop_exact / postflop_n) if postflop_n else 0.0,
        "both_raise_n": both_raise,
        "both_raise_exact_n": both_raise_exact,
        "both_raise_exact_rate": (both_raise_exact / both_raise) if both_raise else 0.0,
        "both_raise_abs_gap": (gap_sum / both_raise) if both_raise else None,
        "both_raise_size_gap": {"n": both_raise, **gaps},
        "by_street": streets,
    }


def _rate_at_least(summary: dict, key_n: str, key_d: str, minimum: float) -> bool:
    denom = int(summary[key_d])
    if denom <= 0:
        return False
    return int(summary[key_n]) / denom >= minimum


def g1_pass(summary: dict) -> bool:
    return summary["legality_faults"] == 0 and summary["exact_requested_rate"] >= G1_EXACT and summary["n"] > 0


def g2_pass(summary: dict) -> bool:
    if summary["legality_faults"] != 0:
        return False
    if summary["exact_requested_rate"] < G2_EXACT:
        return False
    if summary["type_requested_rate"] < G2_TYPE:
        return False
    if not _rate_at_least(summary, "postflop_exact_n", "postflop_n", G2_POSTFLOP):
        return False
    if not _rate_at_least(summary, "both_raise_exact_n", "both_raise_n", G2_BOTH_RAISE):
        return False
    return True


def g3_pass(expanded: dict, original4: dict) -> bool:
    """Jacky's bar. 7054/7838 and 1631/1813 fail. The rate is not rounded."""
    if expanded["n"] != G3_EXPANDED_N or original4["n"] != G3_ORIGINAL_N:
        return False
    if expanded["legality_faults"] != 0 or original4["legality_faults"] != 0:
        return False
    if expanded["exact_requested_n"] < G3_EXPANDED_MIN:
        return False
    if original4["exact_requested_n"] < G3_ORIGINAL_MIN:
        return False
    if expanded["exact_requested_n"] / expanded["n"] < G3_RATE:
        return False
    if original4["exact_requested_n"] / original4["n"] < G3_RATE:
        return False
    return True


def better_epoch(candidate: dict, incumbent: dict | None) -> bool:
    """Higher inner exact, then type, then lower both-raise mean abs gap, then earlier epoch."""
    if incumbent is None:
        return True
    if candidate["exact_requested_rate"] != incumbent["exact_requested_rate"]:
        return candidate["exact_requested_rate"] > incumbent["exact_requested_rate"]
    if candidate["type_requested_rate"] != incumbent["type_requested_rate"]:
        return candidate["type_requested_rate"] > incumbent["type_requested_rate"]
    cand_gap = candidate["both_raise_abs_gap"]
    inc_gap = incumbent["both_raise_abs_gap"]
    cand_gap = float("inf") if cand_gap is None else float(cand_gap)
    inc_gap = float("inf") if inc_gap is None else float(inc_gap)
    if cand_gap != inc_gap:
        return cand_gap < inc_gap
    return int(candidate["epoch"]) < int(incumbent["epoch"])


def patience_improved(exact_rate: float, best_rate: float | None) -> bool:
    if best_rate is None:
        return True
    return exact_rate >= best_rate + 0.005


def _count_pair(metrics: dict, num_key: str, den_key: str) -> str | None:
    num = metrics.get(num_key)
    den = metrics.get(den_key)
    if num is None or den is None:
        return None
    return f"{int(num)}/{int(den)}"


def epoch_log(
    epoch: int,
    trained: dict,
    train_metrics: dict,
    inner_metrics: dict,
    stall: int,
    best_epoch: int | None,
) -> tuple[dict, str]:
    """Stdout and history fields for one epoch.

    v1 printed inner exact and legality only. Type, postflop exact, and
    both-raise exact were written under the run directory and were not in
    the epoch line, so a copied log could not say which G2 clause failed.
    """
    record = {
        "epoch": epoch,
        "steps": trained.get("steps"),
        "loss_mean": trained.get("loss_mean"),
        "loss_type_mean": trained.get("loss_type_mean"),
        "loss_size_mean": trained.get("loss_size_mean"),
        "learning_rate": trained.get("learning_rate"),
        "train_exact": train_metrics.get("exact_requested_rate"),
        "train_exact_n": train_metrics.get("exact_requested"),
        "train_type": train_metrics.get("type_requested_rate"),
        "train_type_n": train_metrics.get("type_requested"),
        "inner_exact": inner_metrics.get("exact_requested_rate"),
        "inner_exact_n": inner_metrics.get("exact_requested"),
        "inner_type": inner_metrics.get("type_requested_rate"),
        "inner_type_n": inner_metrics.get("type_requested"),
        "inner_postflop_exact": inner_metrics.get("postflop_exact_rate"),
        "inner_postflop_n": _count_pair(inner_metrics, "postflop_exact_n", "postflop_n"),
        "inner_both_raise_exact": inner_metrics.get("both_raise_exact_rate"),
        "inner_both_raise_n": _count_pair(inner_metrics, "both_raise_exact_n", "both_raise_n"),
        "inner_legality": inner_metrics.get("legality_faults"),
        "stall": stall,
        "best_epoch": best_epoch,
    }
    text = (
        f"epoch {epoch} "
        f"loss_type {record['loss_type_mean']} loss_size {record['loss_size_mean']} "
        f"train {record['train_exact_n']} inner {record['inner_exact_n']} "
        f"type {record['inner_type_n']} postflop {record['inner_postflop_n']} "
        f"both_raise {record['inner_both_raise_n']} "
        f"legality {record['inner_legality']} stall {stall}"
    )
    return record, text


def filter_original4(examples: list[dict], preds: list[dict]) -> tuple[list[dict], list[dict]]:
    kept_e = []
    kept_p = []
    for example, pred in zip(examples, preds):
        if example["original4"]:
            kept_e.append(example)
            kept_p.append(pred)
    return kept_e, kept_p
