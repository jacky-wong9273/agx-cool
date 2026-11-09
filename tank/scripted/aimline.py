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


def screen(arm_file: str, arm: str, ref_file: str, ref_rows_path: str, ref_side: str, seeds: int, seed_base: int,
           workers: int, check_seeds: int = 2) -> dict:
    """Arm vs stored reference rows on the same tables. Re-plays the reference on ``check_seeds`` seeds first."""
    from tank.scripted.evaluate import _compact, _delta_summary, mean, se
    from tank.scripted.harness import Bot, Pool
    from tank.scripted.pool import ROSTER, draw_table, rotate

    stored = json.loads(Path(ref_rows_path).read_text())
    if int(stored["seed_base"]) != int(seed_base):
        raise SystemExit("stored rows come from another stream")
    ref = {(r["seed"], r["rot"]): r for r in stored["rows"] if r["side"] == ref_side}
    cand = Bot("sc39" + arm.lower(), str(Path(arm_file).resolve()))
    refbot = Bot("ref", str(Path(ref_file).resolve()))
    tables, tasks = [], []
    for s in range(seeds):
        rng = random.Random(seed_base + s)
        kind, opps = draw_table(rng, holdout=True)
        tables.append((kind, opps))
        bots = [ROSTER[o] for o in opps]
        for r in range(4):
            tasks.append((("A", s, r), rotate([cand] + bots, r), seed_base + s))
            if s < check_seeds:
                tasks.append((("B", s, r), rotate([refbot] + bots, r), seed_base + s))
    with Pool(workers) as pool:
        res = pool.run(tasks, label=f"screen {arm}")
    for s in range(check_seeds):
        for r in range(4):
            again = _compact(ref_side, s, r, res[("B", s, r)]["seats"][r])
            if again != ref[(s, r)]:
                raise SystemExit(f"stored reference row seed {s} rot {r} does not replay")
    rows, per_seed, by_kind = [], [], defaultdict(list)
    for s, (kind, _) in enumerate(tables):
        ds = []
        for r in range(4):
            c = _compact("cand", s, r, res[("A", s, r)]["seats"][r])
            b = dict(ref[(s, r)], side="ref")
            rows += [c, b]
            ds.append(c["place"] - b["place"])
        per_seed.append(mean(ds))
        by_kind[kind].append(per_seed[-1])
    out = _delta_summary(per_seed, 1.645, 1)
    cand_rows = [r for r in rows if r["side"] == "cand"]
    ref_only = [r for r in rows if r["side"] == "ref"]
    tc, tr = totals(cand_rows), totals(ref_only)
    out.update({
        "arm": arm,
        "arm_file": arm_file,
        "ref_file": ref_file,
        "seed_base": seed_base,
        "ref_rows": ref_rows_path,
        "ref_replayed_seeds": check_seeds,
        "lb_delta": out["mean_delta"] - 1.645 * out["se_delta"],
        "by_kind": {k: {"n": len(v), "mean_delta": mean(v), "se_delta": se(v)} for k, v in sorted(by_kind.items())},
        "errors": sum(r["errors"] for r in cand_rows),
        "fallbacks": sum(int(r["fallbacks"] or 0) for r in cand_rows),
        "place_rows_differ": sum(1 for c, b in zip(rows[::2], rows[1::2]) if c["place"] != b["place"]),
        "cmd_rows_differ": sum(1 for c, b in zip(rows[::2], rows[1::2]) if c["cmd_hash"] != b["cmd_hash"]),
        "mechanism": {"p_aimed_arm": ratios(tc)["p_aimed"], "p_aimed_ref": ratios(tr)["p_aimed"],
                      "hp_losses_arm": tc["hp_losses"], "hp_losses_ref": tr["hp_losses"],
                      "aimed_arm": tc["aim_aimed"], "aimed_ref": tr["aim_aimed"]},
        "guardrails": {k: {"arm": mean([float(r[k]) for r in cand_rows]), "ref": mean([float(r[k]) for r in ref_only])}
                       for k in ("stars", "kills", "deaths")},
        "localization": localize(rows, arm),
        "rows": rows,
    })
    out["mechanism"]["improves"] = (out["mechanism"]["p_aimed_arm"] or 1) < (out["mechanism"]["p_aimed_ref"] or 0)
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("stage2a", "localize", "screen"))
    p.add_argument("--paired")
    p.add_argument("--trigger", choices=sorted(TRIGGERS))
    p.add_argument("--arm-file")
    p.add_argument("--ref-file")
    p.add_argument("--ref-side", default="cand")
    p.add_argument("--seeds", type=int, default=400)
    p.add_argument("--seed-base", type=int, default=74_000_000)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--out")
    a = p.parse_args(argv)
    if a.mode == "screen":
        from tank.scripted.evaluate import check_stream

        check_stream(a.seed_base, a.arm_file, a.ref_file, None, False)
        out = screen(a.arm_file, a.trigger, a.ref_file, a.paired, a.ref_side, a.seeds, a.seed_base, a.workers)
        print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
        if a.out:
            Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
        return 0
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
