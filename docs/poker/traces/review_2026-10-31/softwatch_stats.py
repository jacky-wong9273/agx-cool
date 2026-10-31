"""Recompute the review's soft-watch numbers from docs/poker/traces/softwatch_n435_summary.json.

    python3 docs/poker/traces/review_2026-10-31/softwatch_stats.py
"""
import collections
import json
import math
import statistics as S
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
d = json.loads((ROOT / "docs/poker/traces/softwatch_n435_summary.json").read_text())
jobs = sorted(d["per_job"], key=lambda j: j["created_at"])
m = [j["mbb"] for j in jobs]
n = len(m)
mu, se = S.mean(m), S.stdev(m) / math.sqrt(n)
out = {"n": n, "mean": round(mu, 1), "se": round(se, 1), "ci95": [round(mu - 1.96 * se), round(mu + 1.96 * se)],
       "median": S.median(m), "green": sum(x > 0 for x in m)}
by_day = collections.defaultdict(list)
for j in jobs:
    by_day[j["created_at"][:10]].append(j["mbb"])
out["by_day"] = {k: {"n": len(v), "mean": round(S.mean(v), 1), "se": round(S.stdev(v) / math.sqrt(len(v)), 1)}
                 for k, v in sorted(by_day.items())}
out["rank0_counts"] = dict(sorted(collections.Counter(j["rank"] for j in jobs).items()))
out["tranches"] = {}
for a, b in ((0, 100), (100, 200), (200, 315), (315, 435)):
    part = jobs[a:b]
    core = [j["mbb"] for j in part if j["abs10k"] < 15]
    out["tranches"][f"{a}-{b}"] = {"mean": round(S.mean(j["mbb"] for j in part), 1),
                                   "core_n": len(core), "core_mean": round(S.mean(core), 1)}
core = [j["mbb"] for j in jobs if j["abs10k"] < 15]
tail = [j["mbb"] for j in jobs if j["abs10k"] >= 15]
out["core_abs10k_lt15"] = {"n": len(core), "mean": round(S.mean(core), 1), "se": round(S.stdev(core) / math.sqrt(len(core)), 1)}
out["tail_abs10k_ge15"] = {"n": len(tail), "mean": round(S.mean(tail), 1), "se": round(S.stdev(tail) / math.sqrt(len(tail)), 1),
                           "share_of_total_profit": round(sum(tail) / sum(m), 3)}
buckets = collections.defaultdict(list)
for j in jobs:
    a = j["abs10k"]
    key = "0-4" if a < 5 else "5-9" if a < 10 else "10-14" if a < 15 else "15-19" if a < 20 else "20-29" if a < 30 else "30+"
    buckets[key].append(j["mbb"])
out["abs10k_buckets"] = {k: {"n": len(v), "mean": round(S.mean(v), 1), "median": round(S.median(v), 1),
                             "share_of_total_profit": round(sum(v) / sum(m), 3)}
                         for k, v in ((k, buckets[k]) for k in ("0-4", "5-9", "10-14", "15-19", "20-29", "30+"))}
pf = sum(j["pf_hands"] for j in jobs)
vp = sum(j["vpip"] for j in jobs)
out["vpip_pct"] = round(100 * vp / pf, 2)
out["pfr_pct"] = round(100 * sum(j["pfr"] for j in jobs) / pf, 2)
out["premium"] = [sum(j["premium_fold_n"] for j in jobs), sum(j["premium_n"] for j in jobs)]
out["allin_our_per_vpip_hand"] = round(sum(j["allin_our"] for j in jobs) / vp, 3)
out["faults"] = sum(j["faults"] for j in jobs)
print(json.dumps(out, indent=1))
