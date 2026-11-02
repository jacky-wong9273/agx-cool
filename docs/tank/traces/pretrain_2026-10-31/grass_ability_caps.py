"""Size the v8.12 grass / ability-idle per-tick floors from the v8.11 train log.

Per-seat match totals come from the `seat-reward` table in
train/tank-v8.11-261026-results a96d9d82 tank/v8/exports/logs/train_20261023_102655Z.txt
(the `grass` and `idle_a` columns). The per-tick functions are imported from
train/tank-v8.12 e510bbb9 tank/v8/reward.py.

A seat-match total above S(T*) cannot contain a streak longer than T*, where
S(T) is the uncapped sum of a single T-tick streak and T* is the first tick a
floor binds. So the share of rows above S(T*) is a lower bound on the share a
floor at that tick leaves unchanged.

    python3 grass_ability_caps.py /tmp/t811r/tank/v8/exports/logs/train_20261023_102655Z.txt /tmp/t812 grass_ability_caps.json
"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

ROUND = re.compile(r"^round (\d+)/\d+ start .*block=(\w+)")


def parse(log):
    rows, rnd, block, header = [], 0, "?", None
    for line in Path(log).read_text().splitlines():
        m = ROUND.match(line)
        if m:
            rnd, block = int(m.group(1)), m.group(2)
            continue
        s = line.strip()
        if not s.startswith("seat-reward"):
            continue
        parts = s.split()
        if parts[1] == "bot":
            header = parts
            continue
        if header is None:
            continue
        # "seat-reward <i> <bot> <who...> <mXsY> P<n> <values...>": values align with the header tail.
        vals = [p for p in parts if re.fullmatch(r"[+-]\d+(\.\d+)?(e[+-]?\d+)?", p)]
        names = header[header.index("P") + 1:]
        if len(vals) != len(names):
            continue
        rec = dict(zip(names, (float(v) for v in vals)))
        rec["round"], rec["block"], rec["bot"] = rnd, block, parts[2]
        rows.append(rec)
    return rows


def streak_sum(f, T, floor=None):
    return sum(max(f(t), floor) if floor is not None else f(t) for t in range(1, T + 1))


def first_binding_tick(f, floor):
    t = 1
    while f(t) >= floor:
        t += 1
    return t


def main():
    log, t812, out_path = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    sys.path.insert(0, t812)
    from tank.v8.reward import grass_idle_pay, v811_ability_idle  # noqa: E402

    rows = [r for r in parse(log) if r["bot"] == "net"]
    out = {"source_log": "train/tank-v8.11-261026-results a96d9d82 " + Path(log).name, "net_seat_rows": len(rows), "terms": {}}
    for col, f, floors in (("grass", grass_idle_pay, (-0.10, -0.15, -0.25, -0.5)),
                           ("idle_a", v811_ability_idle, (-0.25, -0.5, -1.0))):
        x = np.array([r[col] for r in rows])
        term = {
            "rows": int(len(x)),
            "quantiles": {q: float(np.quantile(x, float(q))) for q in ("0.001", "0.01", "0.05", "0.25", "0.5", "0.75")},
            "min": float(x.min()),
            "rows_below_-50": int((x < -50).sum()),
            "per_tick_uncapped": {str(t): f(t) for t in (1, 5, 10, 21, 46, 50, 100, 200, 400, 600)},
            "floors": {},
        }
        for fl in floors:
            tb = first_binding_tick(f, fl)
            s_tb = streak_sum(f, tb - 1)
            term["floors"][str(fl)] = {
                "first_binding_tick": tb,
                "uncapped_sum_of_longest_unaffected_streak": round(s_tb, 3),
                "share_rows_provably_unaffected": round(float((x >= s_tb).mean()), 4),
                "capped_sum_100_tick_streak": round(streak_sum(f, 100, fl), 2),
                "capped_sum_1200_tick_streak": round(streak_sum(f, 1200, fl), 1),
            }
        term["uncapped_sum_100_tick_streak"] = streak_sum(f, 100)
        out["terms"][col] = term
    by_block = {}
    for r in rows:
        by_block.setdefault(r["block"], []).append(r["grass"])
    out["grass_by_block"] = {b: {"rows": len(v), "median": float(np.median(v)), "p05": float(np.quantile(v, 0.05)),
                                 "rows_below_-50": int((np.array(v) < -50).sum())} for b, v in by_block.items()}
    out_path.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
