"""Tank review evidence (2026-10-31). Read-only; trains nothing, tips nothing.

Run from the repo root after `git fetch origin train/tank-v8.11-261026-results
train/tank-v8.12 train/tank-v8.7` and
`git lfs fetch origin origin/train/tank-v8.7 --include=data/tank/version_7_f3cc65aa0dbb_consolidated.json`.
Prints one JSON object.
"""
import collections
import json
import math
import re
import statistics as S
import subprocess
import sys
import tempfile
from pathlib import Path

LOG_REF = "origin/train/tank-v8.11-261026-results"
LOG_PATH = "tank/v8/exports/logs/train_20261023_102655Z.txt"
V812_REF = "origin/train/tank-v8.12"
V7_LFS_OID = "dda945a1fc8619b563c8a91c8b770929a2a17679d39d54eb0b3305b5e2f0efcc"


def git_show(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], check=True, capture_output=True, text=True).stdout


def v811_log():
    lines = git_show(LOG_REF, LOG_PATH).splitlines()
    seat_re = re.compile(r"(\d+)/(\w+) P(\d) (-?\d+) \(k(\d+) s(\d+) L(\d+) d(\d+)\)")
    blk = None
    rnd = None
    matches = collections.defaultdict(lambda: collections.defaultdict(list))
    terms = []
    evs = []
    held = []
    for ln in lines:
        m = re.match(r"round (\d+)/\d+ start .* block=(\w+)", ln)
        if m:
            rnd, blk = int(m.group(1)), m.group(2)
            continue
        s = ln.strip()
        if s.startswith("m1 ") and "tally" not in s:
            for sid, _skill, place, score, kills, stars, _lives, _deaths in seat_re.findall(s):
                who = "net" if int(sid) < 4 else {4: "v5", 5: "v6"}.get(int(sid), f"id{sid}")
                row = matches[(blk, who)]
                row["place"].append(int(place))
                row["score"].append(int(score))
                row["stars"].append(int(stars))
                row["kills"].append(int(kills))
        elif "reward-terms net-seat mean" in s:
            get = lambda k: float(re.search(k + r"=([-+0-9.e]+)", s).group(1))  # noqa: E731
            terms.append({"round": rnd, "grass_move": get("grass_move"), "idle_ability": get("idle_ability"),
                          "move_star": get("move_star"), "move_path": get("move_path")})
        elif "ppo-diag" in s:
            e = re.search(r"ev=([-+0-9.e]+)/", s)
            vl = re.search(r"v_loss=([-+0-9.e]+)/", s)
            evs.append({"round": rnd, "ev_mean": float(e.group(1)), "v_loss_mean": float(vl.group(1))})
        elif s.startswith("held round") and "checkpoint=" in s:
            kv = dict(re.findall(r"(\w+)=([-+0-9.]+)", s))
            held.append({"round": int(re.search(r"held round (\d+)", s).group(1)),
                         "observe": "observe" in s, "checkpoint": float(kv["checkpoint"]),
                         "mean_place0": float(kv["mean_place"])})
    out = {"log": f"{LOG_REF}:{LOG_PATH}", "first_line": lines[0], "match_lines": {}}
    for (b, who), row in sorted(matches.items()):
        n = len(row["place"])
        pc = collections.Counter(row["place"])
        out["match_lines"][f"{b}/{who}"] = {
            "n_seat_matches": n,
            "mean_place_1idx": round(S.mean(row["place"]), 3),
            "first_pct": round(100 * pc[1] / n, 1),
            "fourth_pct": round(100 * pc[4] / n, 1),
            "stars_per_match": round(S.mean(row["stars"]), 3),
            "kills_per_match": round(S.mean(row["kills"]), 2),
            "score_per_match": round(S.mean(row["score"]), 2),
        }
    bad = [t for t in terms if t["grass_move"] < -50]
    out["grass_idle"] = {
        "reward_term_rows": len(terms),
        "rows_below_minus50": len(bad),
        "rows_below_minus50_in_21000_31800": sum(21000 <= t["round"] <= 31800 for t in bad),
        "min": min(t["grass_move"] for t in terms),
        "min_round": min(terms, key=lambda t: t["grass_move"])["round"],
        "median_all": S.median(t["grass_move"] for t in terms),
    }
    worst_ev = min(evs, key=lambda e: e["ev_mean"])
    out["ppo_worst"] = worst_ev
    out["ppo_ev_median"] = S.median(e["ev_mean"] for e in evs)
    out["ppo_rows_ev_below_minus1"] = sum(e["ev_mean"] < -1 for e in evs)
    out["idle_ability_min_row"] = min(t["idle_ability"] for t in terms)
    out["move_star_nonzero_frac"] = round(sum(t["move_star"] != 0 for t in terms) / len(terms), 3)
    blocks = {"nets_observe": [h for h in held if h["observe"]], "late_tippable": [h for h in held if not h["observe"]]}
    out["held"] = {}
    for k, v in blocks.items():
        c = [h["checkpoint"] for h in v]
        p = [h["mean_place0"] for h in v]
        out["held"][k] = {
            "n": len(v), "rounds": [v[0]["round"], v[-1]["round"]],
            "checkpoint_mean": round(S.mean(c), 3), "checkpoint_sd": round(S.stdev(c), 3),
            "checkpoint_best": min(c), "best_round": min(v, key=lambda h: h["checkpoint"])["round"],
            "mean_place0_mean": round(S.mean(p), 3), "mean_place0_best": min(p),
        }
    win = {}
    for a in range(10000, 80001, 10000):
        c = [h["checkpoint"] for h in held if a - 10000 < h["round"] <= a]
        if c:
            win[f"{a - 10000}-{a}"] = {"n": len(c), "checkpoint_mean": round(S.mean(c), 3)}
    out["held"]["by_10k"] = win
    return out


def v812_path():
    root = Path(tempfile.mkdtemp())
    tar = subprocess.run(["git", "archive", V812_REF, "tank/v8/reward.py", "tank/v8/constants.py", "tank/v8/__init__.py"],
                         check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", str(root)], input=tar, check=True)
    (root / "tank" / "__init__.py").touch()
    sys.path.insert(0, str(root))
    from tank.v8.constants import V811_TICK_IDLE  # noqa: E402
    from tank.v8.reward import grass_idle_pay, v811_ability_idle, v811_path_shaping, v812_path_shaping  # noqa: E402

    idle = float(V811_TICK_IDLE)
    rows = []
    for d in (0, 1, 2, 3, 5, 8, 10, 11, 12, 15, 20, 30):
        rows.append({
            "d": d,
            "v812_nets_formula_cycle": round(v812_path_shaping(d, d + 1) + v812_path_shaping(d + 1, d), 4),
            "v812_nets_with_tick_idle": round(v812_path_shaping(d, d + 1) + idle + v812_path_shaping(d + 1, d), 4),
            "v812_warm_with_tick_idle": round(v812_path_shaping(d, d + 1, 0.16, 0.24) + idle
                                              + v812_path_shaping(d + 1, d, 0.16, 0.24), 4),
            "v811_with_tick_idle": round(v811_path_shaping(d, d + 1) + idle + v811_path_shaping(d + 1, d), 4),
            "stand_still_two_ticks": round(2 * idle, 4),
        })
    after_pickup = [{"D": D, "v812_nets": round(v812_path_shaping(0, D), 3),
                     "v812_warm": round(v812_path_shaping(0, D, 0.16, 0.24), 3),
                     "v811": round(v811_path_shaping(0, D), 3)} for D in (5, 10, 15, 20)]
    return {
        "ref": V812_REF,
        "two_tick_dither": rows,
        "first_tick_after_last_star_jump_0_to_D": after_pickup,
        "grass_idle_pay_per_tick": {t: grass_idle_pay(t) for t in (1, 50, 200, 600, 1150)},
        "ability_idle_per_tick": {t: v811_ability_idle(t) for t in (50, 200, 600)},
    }


def v7_live():
    path = Path(".git/lfs/objects") / V7_LFS_OID[:2] / V7_LFS_OID[2:4] / V7_LFS_OID
    data = json.loads(path.read_text())
    ranks, scores, stars, kills, deaths = [], [], [], [], []
    names = collections.Counter()
    hashes = collections.Counter()
    for e in data:
        j = e["job"]
        r = j.get("result") or {}
        me = [p["seat"] for p in j["participants"] if p.get("is_mine")]
        if j.get("status") != "succeeded" or not r or len(me) != 1:
            continue
        s = me[0]
        names[j["participants"][s]["display_name"]] += 1
        ranks.append(r["ranks"][s])
        scores.append(r["scores"][s])
        meta = e["training"][0]
        for p in meta.get("participants", []):
            hashes[p.get("source_hash", "")[:12]] += 1
        obs = [x for x in e["training"] if x.get("observation")]
        if obs:
            m = obs[-1]["observation"]["me"]
            stars.append(m.get("stars", 0))
            kills.append(m.get("kills", 0))
            deaths.append(m.get("deaths", 0))
    n = len(ranks)
    return {
        "file": "origin/train/tank-v8.7:data/tank/version_7_f3cc65aa0dbb_consolidated.json (LFS oid " + V7_LFS_OID[:12] + ")",
        "n_jobs": n, "accounts": dict(names), "source_hash12": dict(hashes),
        "mean_rank0": round(S.mean(ranks), 3), "se_rank0": round(S.stdev(ranks) / math.sqrt(n), 3),
        "rank0_counts": dict(sorted(collections.Counter(ranks).items())),
        "mean_platform_score": round(S.mean(scores), 3),
        "stars_per_match_last_obs": round(S.mean(stars), 2),
        "frac_matches_with_star": round(sum(x > 0 for x in stars) / len(stars), 3),
        "kills_per_match_last_obs": round(S.mean(kills), 2),
        "deaths_per_match_last_obs": round(S.mean(deaths), 2),
    }


if __name__ == "__main__":
    print(json.dumps({"v811_train_log": v811_log(), "v812_path": v812_path(), "main_v7_live": v7_live()}, indent=1, default=str))
