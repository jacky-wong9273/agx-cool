"""Weight-free review of official MAIN tank traces for the fine-tune review of 3 Dec 2026.

Reads only own-seat ``training.jsonl`` exports and job json. No weights, no network, no API.

    python3 docs/tank/traces/2026-12-03_finetune_review/review.py > review.json
"""

from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter, defaultdict

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from tank.v10.clones import parse  # noqa: E402
from tank.v10.official import outcome_track, place_of, split_holdout  # noqa: E402
from tank.v10.ppo import gae  # noqa: E402

V12 = "0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe"
V13 = "3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04"
LAMBDA = 0.98
CORPORA = {
    "v12_1dec": ("docs/tank/traces/2026-12-01_08hkt", "", V12),
    "v12_2dec": ("docs/tank/traces/2026-12-03_08hkt", os.path.join("excluded", "v12"), V12),
    "v13_2dec": ("docs/tank/traces/2026-12-03_08hkt", "", V13),
}
COMMANDS = ("go", "turn", "aim", "fire", "skill", "bomb")


def load(root: str, sub: str, code_hash: str) -> list[dict]:
    base = os.path.join(REPO, root, sub)
    out = []
    for name in sorted(os.listdir(os.path.join(base, "training"))):
        path = os.path.join(base, "training", name)
        with open(path, "rb") as f:
            p = parse(f.read())
        if p.get("problem") or (p.get("who") or {}).get("source_hash") != code_hash:
            continue
        job_id = p["meta"]["job_id"]
        with open(os.path.join(base, "jobs", f"{job_id}.json")) as f:
            job = json.load(f)
        names = {q["seat"]: q.get("display_name") for q in job.get("participants") or []}
        out.append({
            "job_id": job_id, "file": os.path.relpath(path, REPO), "seat": p["seat"], "place": place_of(p),
            "ranks": list(p["outcome"]["ranks"]), "rows": p["rows"], "created_at": job.get("created_at"),
            "reason": p["outcome"].get("reason"), "steps": p["outcome"].get("steps"), "names": names,
            "winner": p["outcome"].get("winner"), "max_ticks": (p["outcome"].get("config") or {}).get("max_ticks", 1200),
        })  # fmt: skip
    out.sort(key=lambda m: (m["created_at"] or "", m["job_id"]))
    return out


def mean_se(x) -> dict:
    x = np.asarray(x, float)
    n = len(x)
    sd = float(x.std(ddof=1)) if n > 1 else float("nan")
    return {"n": n, "mean": float(x.mean()), "sd": sd, "se": sd / math.sqrt(n) if n > 1 else float("nan")}


def diff(a, b) -> dict:
    """Difference of means a - b with an unpaired se (matches are the units)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    se = math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    d = float(a.mean() - b.mean())
    return {"diff": d, "se": se, "z": d / se if se else None}


def summary(ms: list[dict]) -> dict:
    places = [m["place"] for m in ms]
    rows = [len(m["rows"]) for m in ms]
    last = []
    for m in ms:
        me = m["rows"][-1]["observation"]["me"]
        last.append({"points": me["score"], "kills": me["kills"], "deaths": me["deaths"], "stars": me["stars"], "lives": me["lives"]})
    return {
        "matches": len(ms), "decision_rows": int(sum(rows)), "first_created_at": ms[0]["created_at"], "last_created_at": ms[-1]["created_at"],
        "places": {str(k): places.count(k) for k in (1, 2, 3, 4)}, "place": mean_se(places),
        "win_rate": mean_se([p == 1 for p in places]), "decisions_per_match": mean_se(rows),
        "ticks": mean_se([m["steps"] for m in ms]), "reasons": dict(Counter(m["reason"] for m in ms)),
        "at_last_decision": {k: mean_se([x[k] for x in last]) for k in ("points", "kills", "deaths", "stars", "lives")},
    }  # fmt: skip


def events(row: dict, kind: str) -> list:
    return [e for e in row["observation"].get("events") or [] if isinstance(e, list) and e and e[0] == kind]


def field(ms: list[dict], min_matches: int = 15) -> dict:
    """Per opponent: how often we finish ahead, and their own place, in the matches they shared with us."""
    per = defaultdict(lambda: {"matches": 0, "ahead": 0, "behind": 0, "their_place": [], "killed_us": 0})
    winners = Counter()
    for m in ms:
        r = m["ranks"]
        mine = r[m["seat"]]
        killers = Counter(e[1] for row in m["rows"] for e in events(row, "died"))
        for seat, name in m["names"].items():
            if seat == m["seat"]:
                continue
            p = per[name]
            p["matches"] += 1
            p["ahead"] += mine < r[seat]
            p["behind"] += mine > r[seat]
            p["their_place"].append(r[seat] + 1)
            p["killed_us"] += killers.get(seat, 0)
        if m["place"] != 1:
            winners[m["names"][r.index(0)]] += 1
    out = {}
    for name, p in sorted(per.items(), key=lambda kv: -kv[1]["matches"]):
        if p["matches"] < min_matches:
            continue
        out[name] = {"matches": p["matches"], "we_ahead_share": p["ahead"] / p["matches"], "we_behind_share": p["behind"] / p["matches"],
                     "their_mean_place": float(np.mean(p["their_place"])), "their_win_share": p["their_place"].count(1) / p["matches"],
                     "deaths_they_caused": p["killed_us"], "deaths_they_caused_per_shared_match": p["killed_us"] / p["matches"]}  # fmt: skip
    opponents = Counter(n for m in ms for s, n in m["names"].items() if s != m["seat"])
    return {"distinct_opponents": len(opponents), "opponent_seats": sum(opponents.values()), "min_matches": min_matches,
            "by_opponent": out, "winner_when_we_did_not_win": dict(winners.most_common(12))}  # fmt: skip


def deaths(ms: list[dict]) -> dict:
    first, per_match, early = [], [], 0
    for m in ms:
        ticks = [row["observation"]["tick"] for row in m["rows"] if events(row, "died")]
        per_match.append(len(ticks))
        if ticks:
            first.append(ticks[0])
            early += ticks[0] < 300
    by_place = defaultdict(list)
    for m, d in zip(ms, per_match):
        by_place[m["place"]].append(d)
    return {"seen_deaths_per_match": mean_se(per_match), "first_death_tick": mean_se(first) if first else None,
            "matches_with_a_seen_death": len(first), "first_death_before_tick_300": early,
            "seen_deaths_per_match_by_place": {str(k): mean_se(v) for k, v in sorted(by_place.items())},
            "note": "a death is seen when a later observation carries ['died', killer]; a final death after our last decision is not seen"}  # fmt: skip


def eliminated(m: dict) -> bool:
    """Our tank ran out of lives before the match ended.

    A ``last_standing`` match ends when one tank is left, so every other seat is out. In a
    ``time_limit`` match a seat that is still alive is called until the end; a last decision more
    than 40 ticks before the end with at most one life left means the seat was out."""
    if m["reason"] == "last_standing":
        return m["winner"] != m["seat"]
    last = m["rows"][-1]["observation"]
    return m["steps"] - last["tick"] > 40 and last["me"]["lives"] <= 1


def elimination(ms: list[dict]) -> dict:
    by_place = {}
    for place in (1, 2, 3, 4):
        group = [m for m in ms if m["place"] == place]
        out = [m for m in group if eliminated(m)]
        by_place[str(place)] = {"matches": len(group), "eliminated": len(out),
                                "share": len(out) / len(group) if group else None}  # fmt: skip
    out = [m for m in ms if eliminated(m)]
    last_ticks = [m["rows"][-1]["observation"]["tick"] for m in out]
    example = None
    for m in ms:
        if m["place"] == 4 and m["reason"] == "time_limit" and eliminated(m):
            last = m["rows"][-1]
            example = {"job_id": m["job_id"], "file": m["file"], "jsonl_line": len(m["rows"]) + 1, "step": last["step"],
                       "tick": last["observation"]["tick"], "match_steps": m["steps"], "lives": last["observation"]["me"]["lives"],
                       "hp": last["observation"]["me"]["hp"]}  # fmt: skip
            break
    return {"matches": len(ms), "eliminated": len(out), "share": len(out) / len(ms), "by_place": by_place,
            "last_decision_tick_when_eliminated": mean_se(last_ticks) if last_ticks else None,
            "example_place_4_time_limit": example,
            "rule": "last_standing: every seat but the winner; time_limit: last decision > 40 ticks before the end with lives <= 1"}  # fmt: skip


def action_rates(ms: list[dict]) -> dict:
    """Per match: share of our decisions whose command list holds each command type; rejected commands per decision."""
    per = {c: [] for c in COMMANDS}
    rejected = []
    for m in ms:
        n = len(m["rows"])
        cnt = Counter()
        rej = 0
        for row in m["rows"]:
            kinds = {c.get("type") for c in row["action"].get("commands") or []}
            for c in COMMANDS:
                cnt[c] += c in kinds
            rej += len(events(row, "rejected"))
        for c in COMMANDS:
            per[c].append(cnt[c] / n)
        rejected.append(rej / n)
    return {"per_decision_share": {c: per[c] for c in COMMANDS}, "rejected_per_decision": rejected}


def track(m: dict) -> dict:
    t = outcome_track(m)
    n = len(t["tick"])
    adv, _ = gae(t["phi"], np.zeros(n, np.int32), t["tick"], np.full(n, t["u"], np.float32), LAMBDA)
    t["adv"] = adv
    return t


def state_features(row: dict) -> dict:
    obs = row["observation"]
    me = obs["me"]
    pts = {e[0]: e[1] for e in obs.get("board") or []}
    mine = pts.get(me["seat"], 0)
    ahead = sum(1 for s, p in pts.items() if s != me["seat"] and p > mine)
    rivals = obs.get("rivals") or []
    near = 99.0
    for r in rivals:
        if isinstance(r, dict) and "x" in r and "y" in r:
            near = min(near, abs(r["x"] - me["x"]) + abs(r["y"] - me["y"]))
    return {
        "hp": me.get("hp", 0), "lives": me.get("lives", 0), "ammo": me.get("ammo", 0), "tick": obs["tick"],
        "rivals_seen": len(rivals), "nearest_rival_l1": near, "seats_ahead_on_points": ahead,
        "hit_taken_now": int(bool(events(row, "hit_taken"))), "shells": len(obs.get("shells") or []),
    }  # fmt: skip


def bins(name: str, v) -> str:
    if name == "tick":
        return f"{(v // 300) * 300}-{(v // 300) * 300 + 299}"
    if name == "nearest_rival_l1":
        return "none" if v >= 99 else ("<=3" if v <= 3 else ("4-7" if v <= 7 else ">=8"))
    if name in ("rivals_seen", "shells"):
        return str(min(v, 3)) + ("+" if v >= 3 else "")
    return str(v)


def autocorr(series: list[np.ndarray], lags=(1, 2, 5, 10, 20, 50, 100)) -> dict:
    out = {}
    for lag in lags:
        num = den = 0.0
        for a in series:
            if len(a) > lag:
                num += float((a[:-lag] * a[lag:]).sum())
                den += float((a[:-lag] ** 2).sum())
        out[str(lag)] = num / den if den else None
    return out


def ols_r2(xtr, ytr, xte, yte) -> float:
    xtr1 = np.c_[np.ones(len(xtr)), xtr]
    xte1 = np.c_[np.ones(len(xte)), xte]
    beta, *_ = np.linalg.lstsq(xtr1, ytr, rcond=None)
    res = yte - xte1 @ beta
    return float(1.0 - (res**2).sum() / ((yte - ytr.mean()) ** 2).sum())


def design(rows_f: list[dict], keys: list[str]) -> np.ndarray:
    cols = []
    for k in keys:
        v = np.array([f[k] for f in rows_f], float)
        if k == "nearest_rival_l1":
            seen = (v < 99).astype(float)
            cols += [seen, np.where(v < 99, np.minimum(v, 20.0), 0.0) / 20.0]
        elif k == "tick":
            cols += [v / 1200.0, (v / 1200.0) ** 2]
        else:
            levels = sorted(set(v.tolist()))
            cols += [(v == lv).astype(float) for lv in levels[1:]]
    return np.stack(cols, 1)


def advantage(ms: list[dict]) -> dict:
    train, hold = split_holdout(ms, 0.2)
    held = {m["job_id"] for m in hold}
    tr = [(m, track(m)) for m in ms]
    a_train = np.concatenate([t["adv"] for m, t in tr if m["job_id"] not in held])
    mu, sd = float(a_train.mean()), float(a_train.std())
    norm = {m["job_id"]: (t["adv"] - mu) / (sd + 1e-8) for m, t in tr}
    means = np.concatenate([np.full(len(a), a.mean()) for a in norm.values()])
    everything = np.concatenate(list(norm.values()))
    by_place = {}
    for place in (1, 2, 3, 4):
        v = np.concatenate([norm[m["job_id"]] for m in ms if m["place"] == place])
        by_place[str(place)] = {"rows": int(len(v)), "mean": float(v.mean()), "share_above_0": float((v > 0).mean())}
    phi_change = float(np.mean(np.concatenate([np.diff(t["phi"]) != 0 for _, t in tr])))
    ac = autocorr([norm[m["job_id"]] - norm[m["job_id"]].mean() for m in ms])
    # integrated autocorrelation time over lags 1..200 (Geyer-style truncation at the first non-positive pair)
    series = [norm[m["job_id"]] - norm[m["job_id"]].mean() for m in ms]
    rho = []
    for lag in range(1, 201):
        num = den = 0.0
        for a in series:
            if len(a) > lag:
                num += float((a[:-lag] * a[lag:]).sum())
                den += float((a[:-lag] ** 2).sum())
        rho.append(num / den if den else 0.0)
    tau = 1.0
    for k in range(0, len(rho) - 1, 2):
        pair = rho[k] + rho[k + 1]
        if pair <= 0:
            break
        tau += 2 * pair
    hold_rows = sum(len(norm[j]) for j in held)
    # E[a | state]: binned means of the normalised advantage on state-only features (no action)
    feats, avals, match_of = [], [], []
    for m in ms:
        a = norm[m["job_id"]]
        for i, row in enumerate(m["rows"]):
            feats.append(state_features(row))
            avals.append(float(a[i]))
            match_of.append(m["job_id"])
    avals = np.array(avals)
    binned = {}
    for k in ("hp", "lives", "ammo", "hit_taken_now", "rivals_seen", "nearest_rival_l1", "seats_ahead_on_points", "tick"):
        groups = defaultdict(list)
        for f, a in zip(feats, avals):
            groups[bins(k, f[k])].append(a)
        binned[k] = {b: {"rows": len(v), "mean_a": float(np.mean(v))} for b, v in sorted(groups.items())}
    is_hold = np.array([j in held for j in match_of])
    keys = ["hp", "lives", "ammo", "hit_taken_now", "rivals_seen", "nearest_rival_l1", "seats_ahead_on_points", "tick", "shells"]
    x = design(feats, keys)
    r2 = ols_r2(x[~is_hold], avals[~is_hold], x[is_hold], avals[is_hold])
    # exemplar: the most negative held-out advantage
    worst = None
    for m in hold:
        a = norm[m["job_id"]]
        i = int(np.argmin(a))
        if worst is None or a[i] < worst["a"]:
            row = m["rows"][i]
            j = i + 1
            nxt = [(r["observation"]["tick"], [e for e in r["observation"].get("events") or [] if e[0] in ("hit_taken", "died")])
                   for r in m["rows"][j : j + 6]]  # fmt: skip
            worst = {"job_id": m["job_id"], "file": m["file"], "jsonl_line": i + 2, "step": row["step"], "tick": row["observation"]["tick"],
                     "a": float(a[i]), "hp": row["observation"]["me"]["hp"], "lives": row["observation"]["me"]["lives"],
                     "commands": [c.get("type") for c in row["action"].get("commands") or []], "next_rows_hit_or_died": nxt,
                     "place": m["place"]}  # fmt: skip
    # exemplar: the earliest decision, in a match that ended 3rd or 4th, where we led by 6 points or more and a < -0.5
    leading = None
    for m in ms:
        if m["place"] < 3:
            continue
        a = norm[m["job_id"]]
        phi = outcome_track(m)["phi"]
        for i, row in enumerate(m["rows"]):
            obs = row["observation"]
            pts = {b[0]: b[1] for b in obs["board"]}
            me = obs["me"]["seat"]
            lead = pts[me] - max(p for s, p in pts.items() if s != me)
            if lead >= 6 and a[i] < -0.5:
                if leading is None or obs["tick"] < leading["tick"]:
                    leading = {"job_id": m["job_id"], "file": m["file"], "jsonl_line": i + 2, "step": row["step"], "tick": obs["tick"],
                               "board": obs["board"], "phi": float(phi[i]), "a": float(a[i]), "hp": obs["me"]["hp"],
                               "lives": obs["me"]["lives"], "place": m["place"]}  # fmt: skip
                break
    return {
        "lambda": LAMBDA, "raw_train_mean": mu, "raw_train_std": sd, "train_matches": len(train), "holdout_matches": len(hold),
        "holdout_rows": hold_rows, "rows": int(len(everything)), "decisions_followed_by_a_phi_change": phi_change,
        "between_match_var": float(np.var(means)), "within_match_var": float(np.mean((everything - means) ** 2)),
        "by_place": by_place, "autocorrelation_by_lag": ac, "integrated_autocorrelation_decisions": tau,
        "holdout_effective_rows": hold_rows / tau, "state_binned_mean_a": binned,
        "state_only_r2_on_holdout": r2, "state_only_features": keys, "most_negative_holdout_decision": worst,
        "earliest_lead_of_6_with_a_below_minus_half_in_a_3rd_or_4th": leading,
    }  # fmt: skip


def _read(path: str) -> dict:
    with open(os.path.join(REPO, path)) as f:
        return json.load(f)


def _norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def flies() -> dict:
    """Arithmetic on the reported figures of the three flies; nothing here is measured on the farm."""
    first = _read("docs/tank/traces/2026-12-01_finetune_first/first_run.json")
    warm = _read("docs/tank/traces/2026-12-02_finetune_warm/warm_run.json")
    adv = _read("docs/tank/traces/2026-12-03_finetune_review/adv_fly.json")
    league = _read("tank/v10/config.json")
    rep = adv["reported"]
    se = rep["screen"]["2"]["se"]
    chosen = rep["screen"]["2"]["delta"]
    e_min3 = -3.0 / (2.0 * math.sqrt(math.pi))
    p_one = _norm_cdf(chosen / se)
    readings = {
        "warm_validation_first_0_seeds_200": warm["play"]["validation_chunk_first_0_seeds_200"]["delta"],
        "adv_dev_epoch_1": rep["screen"]["1"]["delta"],
        "adv_dev_epoch_2": rep["screen"]["2"]["delta"],
        "adv_dev_epoch_3": rep["screen"]["3"]["delta"],
    }
    per_iter = league["rollout"]["decisions_per_iteration"]
    return {
        "note": "arithmetic on docs/tank/traces/2026-12-01_finetune_first/first_run.json, 2026-12-02_finetune_warm/warm_run.json, "
                "2026-12-03_finetune_review/adv_fly.json and tank/v10/config.json",
        "holdout_nll": {
            "first": [first["reported"]["holdout_nll_before"], first["reported"]["holdout_nll_after"]],
            "warm": [warm["reported"]["holdout_nll_before"], warm["reported"]["holdout_nll_after"]],
            "adv": [rep["holdout_nll_before"], rep["holdout_nll_after"]],
        },
        "base_argmax_agreement_before": {"warm_holdout": warm["reported"]["holdout_agree_before"], "warm_train": warm["reported"]["train_agree_before"],
                                         "adv_holdout": rep["holdout_agree_before"]},  # fmt: skip
        "holdout_decisions_changed": {"warm": 1 - warm["reported"]["holdout_agree_after"], "adv": 1 - rep["holdout_agree_after"]},
        "holdout_kl_after": {"warm": warm["reported"]["holdout_kl_after"], "adv": rep["holdout_kl_after"]},
        "league_ppo_kl_target_per_iteration": league["ppo"]["kl_target"],
        "league_decisions_per_iteration_at_least": per_iter,
        "adv_finetune_rows": rep["finetune_rows"],
        "adv_finetune_rows_over_one_league_iteration": rep["finetune_rows"] / per_iter,
        "play_readings_delta": readings,
        "play_readings_mean": sum(readings.values()) / len(readings),
        "play_readings_below_0": sum(v < 0 for v in readings.values()),
        "adv_selection": {
            "holdout_gain_best_epoch": rep["best_epoch_by_holdout_gain"],
            "screen_order_best_to_worst": sorted(("1", "2", "3"), key=lambda e: rep["screen"][e]["delta"]),
            "expected_min_of_3_null_screens": e_min3 * se,
            "p_min_of_3_independent_null_screens_at_or_below_chosen": 1.0 - (1.0 - p_one) ** 3,
            "se_used": se,
            "chosen_delta": chosen,
            "note": "null: no epoch differs from the league; three independent draws with the epoch-2 se. The three screens share "
                    "seeds and the reference arm, so they are positively correlated and the true chance is somewhat lower.",
        },
        "bar_1200": warm["derived"]["detectable"]["seeds_1200"],
    }


def main() -> None:
    data = {k: load(*v) for k, v in CORPORA.items()}
    out = {"kind": "tank v10 official trace review, weight-free", "lambda": LAMBDA, "corpora": {}}
    for k, ms in data.items():
        out["corpora"][k] = {"source": os.path.join(CORPORA[k][0], CORPORA[k][1]), "code_hash": CORPORA[k][2], **summary(ms),
                             "deaths": deaths(ms), "elimination": elimination(ms), "field": field(ms)}  # fmt: skip
    v12_all = data["v12_1dec"] + data["v12_2dec"]
    out["place_differences"] = {
        "v12_2dec_minus_v12_1dec": diff([m["place"] for m in data["v12_2dec"]], [m["place"] for m in data["v12_1dec"]]),
        "v13_minus_v12_2dec": diff([m["place"] for m in data["v13_2dec"]], [m["place"] for m in data["v12_2dec"]]),
        "v13_minus_v12_both": diff([m["place"] for m in data["v13_2dec"]], [m["place"] for m in v12_all]),
        "note": "unpaired, matches as units, different windows and fields; descriptive only",
    }
    rates = {k: action_rates(ms) for k, ms in data.items()}
    out["action_rates"] = {}
    for k, r in rates.items():
        out["action_rates"][k] = {c: mean_se(v)["mean"] for c, v in r["per_decision_share"].items()}
        out["action_rates"][k]["rejected_per_decision"] = mean_se(r["rejected_per_decision"])["mean"]
    out["action_rates"]["v13_minus_v12_both"] = {}
    for c in COMMANDS:
        out["action_rates"]["v13_minus_v12_both"][c] = diff(rates["v13_2dec"]["per_decision_share"][c],
                                                             rates["v12_1dec"]["per_decision_share"][c] + rates["v12_2dec"]["per_decision_share"][c])  # fmt: skip
    out["action_rates"]["v13_minus_v12_both"]["rejected_per_decision"] = diff(
        rates["v13_2dec"]["rejected_per_decision"], rates["v12_1dec"]["rejected_per_decision"] + rates["v12_2dec"]["rejected_per_decision"])
    out["advantage"] = {"v13_2dec": advantage(data["v13_2dec"]), "v12_1dec": advantage(data["v12_1dec"])}
    sd = mean_se([m["place"] for m in data["v13_2dec"]])["sd"]
    z = 1.645 + 0.8416
    out["live_power"] = {
        "per_match_place_sd_v13": sd, "matches_per_day": 288,
        "matches_per_arm_for_80pct_power": {str(d): math.ceil(2 * (z * sd / d) ** 2) for d in (0.2, 0.1, 0.05, 0.025)},
        "note": "two independent arms of live matches, one-sided 5%, 80% power: n = 2 (z sd / delta)^2 per arm",
    }
    out["flies"] = flies()
    json.dump(out, sys.stdout, indent=1)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
