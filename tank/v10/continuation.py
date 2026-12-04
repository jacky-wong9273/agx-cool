"""The frozen seat's utility of a continuation: a diagnostic, no longer a decision.

At every ``frozen`` table the seat that plays the start weights (boost, argmax) has a pairwise
utility. ``Trainer`` keeps, per iteration, ``[iteration, tables, sum, sum of squares]`` of it.
``frozen_check`` compares the mean over a window with the critic warm-up, when the actor is not
updated. Until 2026-12-04 that comparison at iteration 240 decided whether a continuation went
on (docs/tank/V10_FINETUNE_PARADIGM.md section 11.4, runs/continue_2026-12-03). It reads the
learners sampling with random loadouts, four in five of them not the exported boost, against an
in-run baseline on other seeds, so it is retired as a decision
(docs/tank/V10_CONTINUATION_CHECK.md). ``Trainer.look`` still records it next to the play check,
with ``"decides": false``.
"""

from __future__ import annotations

import math


def pooled(log: list[list[float]], first: int, last: int) -> dict:
    """Tables, mean and sample variance of the frozen seat's utility over iterations ``first``..``last``."""
    n = s = ss = 0.0
    for it, k, a, b in log:
        if first <= it <= last:
            n, s, ss = n + k, s + a, ss + b
    mean = s / n if n else None
    var = max(0.0, (ss - n * mean * mean) / (n - 1)) if n > 1 else None
    return {"iterations": [first, last], "tables": int(n), "mean": mean, "var": var}


def frozen_check(log: list[list[float]], warmup: int, check: dict) -> dict:
    at, window, z = check["at_iteration"], check["window"], check["z"]
    base, win = pooled(log, 1, warmup), pooled(log, at - window + 1, at)
    out = {"at_iteration": at, "baseline": base, "window": win, "z_required": z, "rule": "window - baseline < -z * se"}
    if base["tables"] < 2 or win["tables"] < 2:
        return {**out, "passed": False, "reason": "fewer than two frozen tables in the baseline or in the window"}
    diff = win["mean"] - base["mean"]
    se = math.sqrt(base["var"] / base["tables"] + win["var"] / win["tables"])
    passed = diff < -z * se if se > 0 else diff < 0
    return {**out, "diff": diff, "se": se, "z": diff / se if se > 0 else None, "passed": bool(passed)}
