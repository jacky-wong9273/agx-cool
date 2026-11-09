"""Decision labels for offline paired tests. Protocol: docs/tank/EVALUATION.md.

    python3 -m tank.scripted.labels history            # relabel sc2-sc38 and the sc35 confirm
    python3 -m tank.scripted.labels history --markdown # the table in EVALUATION.md

Place delta is cand - ref mean place per seed (1 best .. 4 worst, four rotations
averaged), so negative is better. SE is seed-clustered: sd of seed means / sqrt(n).

Labels (one primary label per result):
  II  implementation-invalid or null: commands never differ from the reference,
      or the bytes do not do what the dig says. No place statistic can rescue it.
  S+  supported helpful: a prespecified confirmatory test on an unused stream with
      UB = delta + z*SE < 0 (strict).
  H   supported harmful: LB = delta - z*SE > 0. 'fw' when it also holds at the
      Bonferroni z for every test run on that stream, else 'nominal'.
  I   inconclusive: neither. 'nominal_better' marks UB < 0 on an exploration
      stream; it needs a confirmatory test and cannot promote.
Test-invalid (TI) is attached to a historical decision whose deciding test could
not answer its question. It does not replace the result's primary label.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

REPO = Path(__file__).resolve().parents[2]
HISTORY = REPO / "docs" / "tank" / "eval" / "history_sc2_sc38.json"
Z = 1.645
ALPHA = 0.05
EARLY_MARGIN = 0.01


def bonferroni_z(m: int, alpha: float = ALPHA) -> float:
    return NormalDist().inv_cdf(1 - alpha / max(1, m))


def one_sided_p(mean: float, se: float) -> float:
    """p for H0: delta >= 0 against delta < 0 (improvement)."""
    if se == 0:
        return 0.0 if mean < 0 else 1.0
    return NormalDist().cdf(mean / se)


def holm(pvals: dict, alpha: float = ALPHA) -> dict:
    """Holm step-down. Returns {name: rejected}."""
    order = sorted(pvals, key=lambda k: pvals[k])
    out, m, stop = {}, len(order), False
    for i, k in enumerate(order):
        stop = stop or pvals[k] > alpha / (m - i)
        out[k] = not stop
    return out


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p on discordant counts b (cand only) and c (ref only)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def place_verdict(mean: float, se: float, z: float = Z) -> str:
    if se == 0 and mean == 0:
        return "no_difference"
    if mean + z * se < 0:
        return "better"
    if mean - z * se > 0:
        return "worse"
    return "inconclusive"


def early_noninferiority(b: int, c: int, n: int, seed_means: list[float] | None = None,
                         margin: float = EARLY_MARGIN, z: float = Z) -> dict:
    """Paired early-naked rate difference (cand - ref), a flag and never a kill.

    ``seed_means`` are per-seed means of (cand flag - ref flag); when given, the SE
    is seed-clustered. Otherwise it is the unclustered paired SE from discordant counts.
    """
    diff = (b - c) / n
    if seed_means:
        k = len(seed_means)
        mu = sum(seed_means) / k
        se = math.sqrt(sum((x - mu) ** 2 for x in seed_means) / (k - 1) / k) if k > 1 else 0.0
    else:
        se = math.sqrt(max(0.0, (b + c) / n - diff ** 2) / n)
    ub = diff + z * se
    return {"diff": diff, "se": se, "ub": ub, "margin": margin, "flag": ub >= margin,
            "mcnemar_p": mcnemar_exact(b, c), "discordant": [b, c]}


def decide(mean: float, se: float, *, confirmatory: bool, n_tests: int = 1, cmd_identical: bool | None = None,
           z: float = Z) -> dict:
    """Primary label for one paired place result."""
    out = {"mean": mean, "se": se, "ub": mean + z * se, "lb": mean - z * se, "z": z,
           "confirmatory": confirmatory, "n_tests": n_tests}
    if cmd_identical:
        out.update(label="II", place="no_difference", promotable=False,
                   why="commands identical to the reference on every row")
        return out
    v = place_verdict(mean, se, z)
    out["place"] = v
    zfw = bonferroni_z(n_tests)
    out["bonferroni_z"] = zfw
    if v == "better" and confirmatory:
        out.update(label="S+", promotable=True, why="prespecified confirmatory UB < 0")
    elif v == "worse":
        fw = mean - zfw * se > 0
        out.update(label="H", strength="fw" if fw else "nominal", promotable=False,
                   why="LB > 0" + (" at the Bonferroni z" if fw else " nominally only"))
    elif v == "no_difference":
        out.update(label="I", promotable=False,
                   why="no outcome row differs; run the command-hash check before calling it null")
    else:
        out.update(label="I", promotable=False, why="LB <= 0 <= UB" if v == "inconclusive" else
                   "UB < 0 on an exploration stream; needs a fresh confirmatory test")
        if v == "better":
            out["nominal_better"] = True
            out["ub_at_bonferroni_z"] = mean + zfw * se
    out["closes_family"] = False
    out["retire_setting"] = out["label"] == "H" and out.get("strength") == "fw"
    return out


def relabel(entry: dict, *, confirmatory: bool, n_tests: int) -> dict:
    """New label for a historical result, keeping the historical decision verbatim."""
    d = decide(entry["mean"], entry["se"], confirmatory=confirmatory, n_tests=n_tests,
               cmd_identical=entry.get("cmd_identical"))
    ti = []
    hist = entry.get("historical_decision", "")
    if hist.startswith("PASS") and d["label"] != "S+":
        ti.append("a tie or null was read as a pass" if d["label"] == "II" else "pass without a confirmatory test")
    if hist == "FAIL" and d.get("nominal_better"):
        ti.append("place improved but a proxy kill decided the FAIL")
    if entry.get("early_c") is not None and entry.get("early_only_c") is not None:
        n = 4 * (entry.get("n_seeds") or 0)
        e = early_noninferiority(entry["early_only_c"], entry["early_only_r"], n) if n else None
        d["early"] = e
        if e and entry.get("deciding_test") == "early_naked_raw_count" and e["mcnemar_p"] > ALPHA:
            ti.append(f"early-naked kill on {e['discordant'][0]} vs {e['discordant'][1]} discordant matches, "
                      f"McNemar p {e['mcnemar_p']:.2f}")
        if e and entry.get("claimed_early_better") and e["mcnemar_p"] > ALPHA:
            ti.append(f"early-naked 'improvement' on {e['discordant'][0]} vs {e['discordant'][1]} discordant "
                      f"matches, McNemar p {e['mcnemar_p']:.2f}")
    if entry.get("early_forced"):
        d["early_test"] = "not applicable: " + entry["early_forced"]
        ti.append("early-naked bar forced identical by design")
    if entry.get("confounded"):
        d["confounded"] = entry["confounded"]
    if entry.get("rows_missing"):
        d["rows_missing"] = True
    d.update(sc=entry["sc"], setting=entry.get("setting"), seed_base=entry.get("seed_base"),
             historical_decision=hist, historical_reason=entry.get("historical_reason"), test_invalid=ti)
    return d


def history(path: Path = HISTORY) -> dict:
    doc = json.loads(path.read_text())
    m = doc["n_tests_on_stream"]
    rows = [relabel(e, confirmatory=False, n_tests=m) for e in doc["candidates"]]
    conf = [relabel(e, confirmatory=True, n_tests=1) for e in doc["confirmatory"]]
    return {"exploration_65m": rows, "confirmatory": conf}


def _fmt(x, nd=4):
    return "n/a" if x is None else f"{x:+.{nd}f}"


def markdown(h: dict) -> str:
    lines = ["| sc | setting | historical decision | new label | place Δ [LB, UB] | test-invalid parts |",
             "|---|---|---|---|---|---|"]
    for d in h["exploration_65m"] + h["confirmatory"]:
        lab = d["label"] + (f" ({d['strength']})" if d.get("strength") else "")
        if d.get("nominal_better"):
            lab += " (nominal better, exploration)"
        if d.get("rows_missing"):
            lab += ", rows missing"
        where = "73M confirm" if d["confirmatory"] else "65M"
        lines.append(
            f"| sc{d['sc']} ({where}) | {d['setting'] or ''} | {d['historical_decision']} | {lab} | "
            f"{_fmt(d['mean'])} [{_fmt(d['lb'])}, {_fmt(d['ub'])}] | {'; '.join(d['test_invalid']) or 'none'} |"
        )
    return "\n".join(lines)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("history",))
    p.add_argument("--markdown", action="store_true")
    p.add_argument("--out")
    a = p.parse_args(argv)
    h = history()
    text = markdown(h) if a.markdown else json.dumps(h, indent=1)
    print(text)
    if a.out:
        Path(a.out).write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
