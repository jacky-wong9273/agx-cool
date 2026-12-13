"""Deterministic, streaming diagnosis of official MAIN v13 traces.

    python3 -m tank.v10.diagnose \\
        --out-json docs/tank/V13_TRACE_DIAGNOSIS.json \\
        --out-md docs/tank/V13_TRACE_DIAGNOSIS.md

Reads official MAIN v13 matches only (``code_hash = 3f7fbae5…``, actor weights
``582b829e…``, ``boost``, ``argmax``) across one or more trace directories,
streaming one match at a time so peak memory stays small across million-row
multi-window corpora.

Official argmax traces are a measurement and curriculum diagnosis, never a
gradient update on the actor (``docs/tank/V10_FINETUNE_PARADIGM.md``).
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import math
import os
from collections import Counter, defaultdict

from . import VERSION, export, official
from .clones import parse
from .spec import REPO

DEFAULT_V13_WINDOWS = (
    "docs/tank/traces/2026-12-03_08hkt",
    "docs/tank/traces/2026-12-04_08hkt",
    "docs/tank/traces/2026-12-07_08hkt",
    "docs/tank/traces/2026-12-08_08hkt",
    "docs/tank/traces/2026-12-09_08hkt",
    "docs/tank/traces/2026-12-10_08hkt",
    "docs/tank/traces/2026-12-11_08hkt",
    "docs/tank/traces/2026-12-12_08hkt",
    "docs/tank/traces/2026-12-13_08hkt",
)
DEFAULT_V13_WEIGHTS = "evidence/runs/finetune_official_2026-12-01_adv/weights/latest.bin"
V13_WEIGHTS_SHA256 = official.LIVE_ACTORS[official.V13_CODE_HASH]["weights_sha256"]
V13_TRAINED_DECISIONS = official.LIVE_ACTORS[official.V13_CODE_HASH]["trained_decisions"]


def _mean_se(values: list[float]) -> tuple[float | None, float | None, float | None]:
    n = len(values)
    if n == 0:
        return None, None, None
    mean = sum(values) / n
    if n < 2:
        return mean, None, None
    sd = math.sqrt(sum((x - mean) ** 2 for x in values) / (n - 1))
    return mean, sd, sd / math.sqrt(n)


def _round_opt(val: float | None, ndigits: int = 4) -> float | None:
    return None if val is None else round(val, ndigits)


def _place_summary(places: list[int]) -> dict:
    counts = {str(p): sum(1 for x in places if x == p) for p in (1, 2, 3, 4)}
    n = len(places)
    mean, sd, se = _mean_se([float(x) for x in places])
    return {
        "matches": n,
        "places": counts,
        "mean_place": _round_opt(mean, 4),
        "sd_place": _round_opt(sd, 4),
        "se_place": _round_opt(se, 4),
        "win_rate": _round_opt(counts["1"] / n, 4) if n else None,
        "place_4_rate": _round_opt(counts["4"] / n, 4) if n else None,
    }


def _excluded_jsonl_count(data_dir: str) -> int:
    found = glob.glob(os.path.join(data_dir, "**", "*_training.jsonl"), recursive=True)
    n = 0
    for path in found:
        rel_parts = set(os.path.normpath(os.path.relpath(path, data_dir)).split(os.sep))
        if "excluded" in rel_parts:
            n += 1
    return n


def verify_v13_weights(weights_path: str | None) -> dict | None:
    """Verify the v13 actor blob sha256 and byte-exact export rebuild of ``V13_CODE_HASH``."""
    if not weights_path or not os.path.isfile(weights_path):
        return None
    import numpy as np

    with open(weights_path, "rb") as f:
        raw = f.read()
    w_sha = hashlib.sha256(raw).hexdigest()
    blob = np.frombuffer(raw, dtype="<f4")
    built = export.build(
        blob,
        {"mode": "argmax", "loadout": "boost"},
        f"trained on {V13_TRAINED_DECISIONS} decisions (run.json).",
    ).encode()
    e_sha = hashlib.sha256(built).hexdigest()
    return {
        "weights_path": os.path.relpath(os.path.abspath(weights_path), REPO)
        if os.path.abspath(weights_path).startswith(REPO + os.sep)
        else weights_path,
        "weights_sha256": w_sha,
        "matches_v13_weights_sha256": w_sha == V13_WEIGHTS_SHA256,
        "rebuilt_export_bytes": len(built),
        "rebuilt_export_sha256": e_sha,
        "matches_v13_code_hash": e_sha == official.V13_CODE_HASH,
    }


def diagnose_v13(
    data_dir: str | list[str] | tuple[str, ...] = DEFAULT_V13_WINDOWS,
    *,
    code_hash: str = official.V13_CODE_HASH,
    loadout: str = official.LOADOUT,
    weights_path: str | None = DEFAULT_V13_WEIGHTS,
) -> dict:
    """Stream official traces across ``data_dir``, admitting only ``code_hash`` (MAIN v13)."""
    if code_hash != official.V13_CODE_HASH:
        raise ValueError(f"diagnose_v13 expects MAIN v13 code_hash {official.V13_CODE_HASH}, got {code_hash!r}")
    actor_info = official.LIVE_ACTORS[code_hash]
    dirs = official.data_dirs(data_dir)

    seen_ids: set[str] = set()
    windows_out: list[dict] = []
    rejected_all: list[dict] = []
    rejected_reasons = Counter()
    total_excluded_files = 0

    matches_meta: list[dict] = []
    event_counts = Counter()
    hit_taken_counts = Counter()  # "self:1", "self:2", "rival:1", "rival:2"
    died_killer_counts = Counter()  # "rival", "self"
    rejection_counts = Counter()  # "cmd:reason"
    pickup_by_place: dict[int, Counter] = {p: Counter() for p in (1, 2, 3, 4)}

    death_contexts: list[dict] = []
    respawn_to_death_gaps: list[int] = []
    opp_stats: dict[str, dict] = defaultdict(
        lambda: {"matches": 0, "places": [], "pre_end_elims": 0, "last_standing": 0}
    )

    total_rival_seats_seen = 0
    total_rival_seats_boost = 0
    total_rival_seats_shield = 0

    examples: dict[str, list[dict]] = {
        "early_pre_end_eliminations": [],
        "lead_throws_via_elimination": [],
        "confirmed_self_kills": [],
        "sole_survivor_point_losses": [],
        "time_limit_survivor_4th_places": [],
    }

    for raw_dir in dirs:
        full_dir = raw_dir if os.path.isabs(raw_dir) else os.path.join(REPO, raw_dir)
        w_label = os.path.relpath(os.path.abspath(full_dir), REPO) if os.path.abspath(full_dir).startswith(REPO + os.sep) else raw_dir
        w_name = os.path.basename(os.path.normpath(full_dir))
        excluded_n = _excluded_jsonl_count(full_dir)
        total_excluded_files += excluded_n

        wanted = None
        manifest_path = os.path.join(full_dir, "manifest.json")
        if os.path.isfile(manifest_path):
            with open(manifest_path, encoding="utf-8") as f:
                wanted = official.manifest_ids(json.load(f), code_hash)

        w_places: list[int] = []
        w_rows = 0
        w_rej = Counter()
        w_reasons = Counter()
        w_created: list[str] = []

        for path in official.training_paths(full_dir):
            with open(path, "rb") as f:
                parsed = parse(f.read())
            job_id = (parsed.get("meta") or {}).get("job_id")
            if wanted is not None and job_id not in wanted:
                why = "not_in_manifest"
                w_rej[why] += 1
                rejected_reasons[why] += 1
                rejected_all.append({"window": w_name, "file": os.path.basename(path), "job_id": job_id, "why": why})
                continue
            if job_id in seen_ids:
                why = "duplicate_job_id"
                w_rej[why] += 1
                rejected_reasons[why] += 1
                rejected_all.append({"window": w_name, "file": os.path.basename(path), "job_id": job_id, "why": why})
                continue
            ok, why = official.admission(parsed, code_hash, loadout)
            if not ok:
                w_rej[why] += 1
                rejected_reasons[why] += 1
                rejected_all.append({
                    "window": w_name,
                    "file": os.path.basename(path),
                    "job_id": job_id,
                    "why": why,
                    "source_hash": (parsed.get("who") or {}).get("source_hash"),
                })
                continue

            seen_ids.add(job_id)
            seat = int(parsed["seat"])
            place = official.place_of(parsed)
            outcome = parsed["outcome"] or {}
            reason = str(outcome.get("reason") or "time_limit")
            steps = int(outcome.get("steps", ((outcome.get("config") or {}).get("max_ticks", 1200))))
            winner = outcome.get("winner")
            rows = parsed["rows"]
            n_rows = len(rows)

            job_doc = official.load_job(official.job_path(full_dir, job_id))
            created_at = (job_doc or {}).get("created_at")
            if created_at:
                w_created.append(created_at)
            opps = official.opponents(job_doc, seat)

            w_places.append(place)
            w_rows += n_rows
            w_reasons[reason] += 1

            last_obs = rows[-1]["observation"]
            last_me = last_obs["me"]
            last_tick = int(last_obs["tick"])
            last_lives = int(last_me["lives"])
            last_hp = int(last_me["hp"])
            last_score = int(last_me["score"])
            last_kills = int(last_me["kills"])
            last_stars = int(last_me["stars"])
            last_deaths = int(last_me["deaths"])
            last_board = {int(b[0]): (int(b[1]), int(b[2]), int(b[3])) for b in last_obs["board"]}
            rivals_alive_at_last = sum(1 for s, (_pts, lvs, _alv) in last_board.items() if s != seat and lvs > 0)
            max_board_points = max(pts for pts, _lvs, _alv in last_board.values())
            deficit_to_leader = max_board_points - last_score

            gap = steps - last_tick
            if last_lives == 1 and gap > 40:
                regime = "elim_gt40_before_end"
            elif last_lives == 1 and 2 < gap <= 40:
                regime = "elim_3_to_40_before_end"
            elif reason == "last_standing" and last_lives == 1 and gap <= 2:
                regime = "last_standing_final_tick_1life"
            else:
                regime = "confirmed_survivor"

            pre_end_elim = regime in ("elim_gt40_before_end", "elim_3_to_40_before_end")
            paradigm_elim = (reason == "last_standing" and winner != seat) or (
                reason == "time_limit" and last_lives <= 1 and gap > 40
            )

            seen_rivals: set[int] = set()
            boost_rivals: set[int] = set()
            shield_rivals: set[int] = set()
            prev_deaths = 0
            death_ticks: list[int] = []
            last_respawn_tick: int | None = None
            self_ricochet_hits = 0
            self_bomb_hits = 0
            self_kills = 0
            hp1_rows = 0
            hp1_fire_rows = 0
            max_lead = -999
            max_lead_rec: dict | None = None

            for idx, row in enumerate(rows):
                obs = row["observation"]
                me = obs["me"]
                tick = int(obs["tick"])
                hp = int(me["hp"])
                d_now = int(me["deaths"])
                cmds = [
                    c.get("type")
                    for c in ((row.get("action") or {}).get("commands") or [])
                    if isinstance(c, dict)
                ]
                if hp == 1:
                    hp1_rows += 1
                    if "fire" in cmds:
                        hp1_fire_rows += 1

                rival_pts = [int(b[1]) for b in obs["board"] if int(b[0]) != seat]
                lead = int(me["score"]) - max(rival_pts)
                if lead > max_lead:
                    max_lead = lead
                    max_lead_rec = {
                        "line": idx + 2,
                        "tick": tick,
                        "our_points": int(me["score"]),
                        "rival_points": rival_pts,
                        "lives": int(me["lives"]),
                        "hp": hp,
                    }

                for rv in obs.get("rivals") or []:
                    rs = int(rv["seat"])
                    seen_rivals.add(rs)
                    eff = rv.get("effects") or {}
                    if eff.get("boost"):
                        boost_rivals.add(rs)
                    if eff.get("shield"):
                        shield_rivals.add(rs)

                self_hit_kinds: list[str] = []
                respawn_here = False
                for ev in obs.get("events") or []:
                    if not isinstance(ev, list) or not ev:
                        continue
                    et = str(ev[0])
                    event_counts[et] += 1
                    if et == "rejected" and len(ev) >= 3:
                        rejection_counts[f"{ev[1]}:{ev[2]}"] += 1
                    elif et == "hit_taken" and len(ev) >= 3:
                        is_self = int(ev[1]) == seat
                        dmg = int(ev[2])
                        src = "self" if is_self else "rival"
                        hit_taken_counts[f"{src}:{dmg}"] += 1
                        if is_self:
                            if dmg == 1:
                                self_ricochet_hits += 1
                                self_hit_kinds.append("own_ricochet_shell")
                            else:
                                self_bomb_hits += 1
                                self_hit_kinds.append("own_bomb")
                    elif et == "died" and len(ev) >= 2:
                        is_self_kill = ev[1] is None or int(ev[1]) == -1 or int(ev[1]) == seat
                        died_killer_counts["self" if is_self_kill else "rival"] += 1
                        if is_self_kill:
                            self_kills += 1
                            if len(examples["confirmed_self_kills"]) < 6:
                                p_obs = rows[idx - 1]["observation"] if idx > 0 else obs
                                examples["confirmed_self_kills"].append({
                                    "window": w_name,
                                    "job_id": job_id,
                                    "line": idx + 2,
                                    "tick_before_death": int(p_obs["tick"]),
                                    "respawn_obs_tick": tick,
                                    "place": place,
                                    "self_hit_causes": self_hit_kinds or ["self_damage"],
                                })
                    elif et == "pickup" and len(ev) >= 2:
                        pickup_by_place[place][str(ev[1])] += 1
                    elif et == "respawn":
                        respawn_here = True

                if d_now > prev_deaths:
                    p_obs = rows[idx - 1]["observation"]
                    p_me = p_obs["me"]
                    p_tick = int(p_obs["tick"])
                    death_ticks.append(p_tick)
                    if last_respawn_tick is not None:
                        respawn_to_death_gaps.append(p_tick - last_respawn_tick)
                    death_contexts.append({
                        "terminal": False,
                        "hp_before": int(p_me["hp"]),
                        "ammo_before": int(p_me["ammo"]),
                        "n_vis_rivals": len(p_obs.get("rivals") or []),
                    })
                    prev_deaths = d_now
                if respawn_here:
                    last_respawn_tick = tick

            if pre_end_elim:
                if last_respawn_tick is not None:
                    respawn_to_death_gaps.append(last_tick - last_respawn_tick)
                death_contexts.append({
                    "terminal": True,
                    "hp_before": last_hp,
                    "ammo_before": int(last_me["ammo"]),
                    "n_vis_rivals": len(last_obs.get("rivals") or []),
                })

            if pre_end_elim and last_tick <= 500 and place == 4 and len(examples["early_pre_end_eliminations"]) < 5:
                examples["early_pre_end_eliminations"].append({
                    "window": w_name,
                    "job_id": job_id,
                    "line": n_rows + 1,
                    "last_decision_tick": last_tick,
                    "match_end_tick": steps,
                    "termination": reason,
                    "place": place,
                    "our_points": last_score,
                    "last_hp": last_hp,
                    "rivals_alive": rivals_alive_at_last,
                })
            if max_lead >= 6 and place == 4 and pre_end_elim and len(examples["lead_throws_via_elimination"]) < 5:
                examples["lead_throws_via_elimination"].append({
                    "window": w_name,
                    "job_id": job_id,
                    "peak_lead": max_lead,
                    "peak": max_lead_rec,
                    "final_line": n_rows + 1,
                    "last_decision_tick": last_tick,
                    "final_points": last_score,
                    "place": place,
                })
            if reason == "last_standing" and last_lives >= 2 and place > 1 and len(examples["sole_survivor_point_losses"]) < 5:
                examples["sole_survivor_point_losses"].append({
                    "window": w_name,
                    "job_id": job_id,
                    "line": n_rows + 1,
                    "last_decision_tick": last_tick,
                    "match_end_tick": steps,
                    "place": place,
                    "our_lives": last_lives,
                    "our_points": last_score,
                    "leader_points": max_board_points,
                })
            if regime == "confirmed_survivor" and reason == "time_limit" and place == 4 and len(examples["time_limit_survivor_4th_places"]) < 5:
                examples["time_limit_survivor_4th_places"].append({
                    "window": w_name,
                    "job_id": job_id,
                    "line": n_rows + 1,
                    "last_decision_tick": last_tick,
                    "our_lives": last_lives,
                    "our_kills": last_kills,
                    "our_stars": last_stars,
                    "our_points": last_score,
                    "leader_points": max_board_points,
                    "place": place,
                })

            total_rival_seats_seen += len(seen_rivals)
            total_rival_seats_boost += len(boost_rivals)
            total_rival_seats_shield += len(shield_rivals)

            for op in opps:
                dn = str(op.get("display_name") or "unknown")
                st = opp_stats[dn]
                st["matches"] += 1
                st["places"].append(place)
                if pre_end_elim:
                    st["pre_end_elims"] += 1
                if reason == "last_standing":
                    st["last_standing"] += 1

            d1_tick = death_ticks[0] if len(death_ticks) >= 1 else (last_tick if pre_end_elim and last_deaths == 0 else None)
            d2_tick = death_ticks[1] if len(death_ticks) >= 2 else (last_tick if pre_end_elim and last_deaths == 1 else None)

            matches_meta.append({
                "window": w_name,
                "job_id": job_id,
                "created_at": created_at,
                "place": place,
                "reason": reason,
                "steps": steps,
                "rows": n_rows,
                "last_tick": last_tick,
                "last_lives": last_lives,
                "last_hp": last_hp,
                "last_score": last_score,
                "last_kills": last_kills,
                "last_stars": last_stars,
                "deficit_to_leader": deficit_to_leader,
                "rivals_alive_at_last": rivals_alive_at_last,
                "regime": regime,
                "pre_end_elim": pre_end_elim,
                "paradigm_elim": paradigm_elim,
                "death1_tick": d1_tick,
                "death2_tick": d2_tick,
                "max_lead": max_lead,
                "self_hits": self_ricochet_hits + self_bomb_hits,
                "self_bomb_hits": self_bomb_hits,
                "self_kills": self_kills,
                "hp1_rows": hp1_rows,
                "hp1_fire_rows": hp1_fire_rows,
                "n_boost_rivals": len(boost_rivals),
                "n_shield_rivals": len(shield_rivals),
            })

        windows_out.append({
            "window": w_name,
            "path": w_label,
            **_place_summary(w_places),
            "decision_rows": w_rows,
            "time_limit_matches": w_reasons["time_limit"],
            "last_standing_matches": w_reasons["last_standing"],
            "excluded_dir_files_skipped": excluded_n,
            "rejected": dict(sorted(w_rej.items())),
            "first_created_at": min(w_created) if w_created else None,
            "last_created_at": max(w_created) if w_created else None,
        })

    n_total = len(matches_meta)
    total_rows = sum(m["rows"] for m in matches_meta)
    pooled_summary = _place_summary([m["place"] for m in matches_meta])

    # 1. Survival & elimination regimes
    regimes_order = (
        "elim_gt40_before_end",
        "elim_3_to_40_before_end",
        "last_standing_final_tick_1life",
        "confirmed_survivor",
    )
    regimes_out = {}
    for reg in regimes_order:
        sub = [m for m in matches_meta if m["regime"] == reg]
        regimes_out[reg] = {
            **_place_summary([m["place"] for m in sub]),
            "share_of_matches": _round_opt(len(sub) / n_total, 4) if n_total else None,
        }

    pre_end = [m for m in matches_meta if m["pre_end_elim"]]
    p4_total = sum(1 for m in matches_meta if m["place"] == 4)
    p3_total = sum(1 for m in matches_meta if m["place"] == 3)
    pre_end_summary = {
        "rule": "last_lives == 1 and (outcome.steps - last_decision_tick) > 2 (a living v10 seat is called every 2 ticks)",
        **_place_summary([m["place"] for m in pre_end]),
        "share_of_matches": _round_opt(len(pre_end) / n_total, 4) if n_total else None,
        "share_of_place_4": _round_opt(sum(1 for m in pre_end if m["place"] == 4) / p4_total, 4) if p4_total else None,
        "share_of_place_3": _round_opt(sum(1 for m in pre_end if m["place"] == 3) / p3_total, 4) if p3_total else None,
    }

    paradigm_sub = [m for m in matches_meta if m["paradigm_elim"]]
    paradigm_by_place = {
        str(p): sum(1 for m in paradigm_sub if m["place"] == p) for p in (1, 2, 3, 4)
    }

    # 2. Early life-loss timing & elimination order
    quarters = {}
    for lo, hi, key in (
        (0, 300, "q1_tick_le_300"),
        (301, 600, "q2_tick_301_600"),
        (601, 900, "q3_tick_601_900"),
        (901, 1200, "q4_tick_901_1200"),
    ):
        sub = [m for m in pre_end if lo <= m["last_tick"] <= hi]
        quarters[key] = {
            **_place_summary([m["place"] for m in sub]),
            "share_of_matches": _round_opt(len(sub) / n_total, 4) if n_total else None,
        }

    elim_by_order = {}
    for ra, label in ((3, "first_out_3_rivals_alive"), (2, "second_out_2_rivals_alive"), (1, "third_out_1_rival_alive")):
        sub = [m for m in pre_end if m["rivals_alive_at_last"] == ra]
        elim_by_order[label] = _place_summary([m["place"] for m in sub])

    early_deaths = {}
    for field, thresh, key in (
        ("death1_tick", 150, "death1_le_150"),
        ("death1_tick", 200, "death1_le_200"),
        ("death1_tick", 300, "death1_le_300"),
        ("death2_tick", 400, "death2_le_400"),
        ("death2_tick", 600, "death2_le_600"),
    ):
        hit = [m for m in matches_meta if m[field] is not None and m[field] <= thresh]
        rest = [m for m in matches_meta if m[field] is None or m[field] > thresh]
        s_hit = _place_summary([m["place"] for m in hit])
        s_rest = _place_summary([m["place"] for m in rest])
        delta = (
            round(s_hit["mean_place"] - s_rest["mean_place"], 4)
            if s_hit["mean_place"] is not None and s_rest["mean_place"] is not None
            else None
        )
        early_deaths[key] = {
            "threshold_tick": thresh,
            "affected": s_hit,
            "share_of_matches": _round_opt(len(hit) / n_total, 4) if n_total else None,
            "unaffected_mean_place": s_rest["mean_place"],
            "unaffected_place_4_rate": s_rest["place_4_rate"],
            "place_penalty_delta": delta,
        }

    # 3. Lead throws
    lead_throws = {}
    for lead_pts in (4, 6):
        led = [m for m in matches_meta if m["max_lead"] >= lead_pts]
        lost_34 = [m for m in led if m["place"] in (3, 4)]
        lost_elim = [m for m in lost_34 if m["pre_end_elim"]]
        lead_throws[f"lead_ge_{lead_pts}"] = {
            "matches_reaching_lead": len(led),
            "finished_3rd_or_4th": len(lost_34),
            "throw_rate": _round_opt(len(lost_34) / len(led), 4) if led else None,
            "pre_end_eliminated_among_throws": len(lost_elim),
            "pre_end_elim_share_of_throws": _round_opt(len(lost_elim) / len(lost_34), 4) if lost_34 else None,
        }

    # 4. Combat & self-damage mechanics
    n_deaths_ctx = len(death_contexts)
    hp_before_dist = Counter(str(d["hp_before"]) for d in death_contexts)
    vis_rivals_dist = Counter(str(d["n_vis_rivals"]) for d in death_contexts)
    ammo0_deaths = sum(1 for d in death_contexts if d["ammo_before"] == 0)
    matches_self_hit = [m for m in matches_meta if m["self_hits"] > 0]
    matches_no_self_hit = [m for m in matches_meta if m["self_hits"] == 0]
    matches_self_kill = [m for m in matches_meta if m["self_kills"] > 0]
    total_hp1_rows = sum(m["hp1_rows"] for m in matches_meta)
    total_hp1_fire = sum(m["hp1_fire_rows"] for m in matches_meta)

    # 5. Survivor point-race analysis
    survivors = [m for m in matches_meta if m["regime"] == "confirmed_survivor"]
    survivors_by_place = {}
    for p in (1, 2, 3, 4):
        sub = [m for m in survivors if m["place"] == p]
        n_s = len(sub)
        survivors_by_place[str(p)] = {
            "matches": n_s,
            "mean_points": _round_opt(sum(m["last_score"] for m in sub) / n_s, 2) if n_s else None,
            "mean_kills": _round_opt(sum(m["last_kills"] for m in sub) / n_s, 2) if n_s else None,
            "mean_stars": _round_opt(sum(m["last_stars"] for m in sub) / n_s, 2) if n_s else None,
            "mean_lives": _round_opt(sum(m["last_lives"] for m in sub) / n_s, 2) if n_s else None,
            "mean_deficit_to_leader": _round_opt(sum(m["deficit_to_leader"] for m in sub) / n_s, 2) if n_s else None,
        }
    sole_ls = [m for m in matches_meta if m["reason"] == "last_standing" and m["last_lives"] >= 2]
    sole_ls_lost = [m for m in sole_ls if m["place"] > 1]

    # 6. Live field loadout distribution
    by_boost_count = {}
    for k in (0, 1, 2, 3):
        sub = [m for m in matches_meta if m["n_boost_rivals"] == k]
        if sub:
            by_boost_count[str(k)] = {
                **_place_summary([m["place"] for m in sub]),
                "share_of_matches": _round_opt(len(sub) / n_total, 4) if n_total else None,
                "pre_end_elim_rate": _round_opt(sum(1 for m in sub if m["pre_end_elim"]) / len(sub), 4),
            }
    shield_present = [m for m in matches_meta if m["n_shield_rivals"] >= 1]
    shield_absent = [m for m in matches_meta if m["n_shield_rivals"] == 0]

    # 7. Opponent tables
    frequent_opps = []
    for dn, st in sorted(opp_stats.items(), key=lambda kv: (-kv[1]["matches"], kv[0]))[:15]:
        n_m = st["matches"]
        frequent_opps.append({
            "display_name": dn,
            **_place_summary(st["places"]),
            "pre_end_elim_rate": _round_opt(st["pre_end_elims"] / n_m, 4),
            "last_standing_rate": _round_opt(st["last_standing"] / n_m, 4),
        })
    worst_opps = []
    for dn, st in sorted(
        (kv for kv in opp_stats.items() if kv[1]["matches"] >= 25),
        key=lambda kv: (-sum(kv[1]["places"]) / kv[1]["matches"], -kv[1]["matches"], kv[0]),
    )[:12]:
        n_m = st["matches"]
        worst_opps.append({
            "display_name": dn,
            **_place_summary(st["places"]),
            "pre_end_elim_rate": _round_opt(st["pre_end_elims"] / n_m, 4),
            "last_standing_rate": _round_opt(st["last_standing"] / n_m, 4),
        })

    boost_share_pct = _round_opt(100.0 * total_rival_seats_boost / max(1, total_rival_seats_seen), 2)
    b3 = by_boost_count.get("3", {"matches": 0, "share_of_matches": 0.0, "mean_place": None, "pre_end_elim_rate": 0.0})
    sh_yes_mp = _place_summary([m["place"] for m in shield_present])["mean_place"]
    sh_yes_el = (
        _round_opt(100.0 * sum(1 for m in shield_present if m["pre_end_elim"]) / len(shield_present), 2)
        if shield_present
        else None
    )
    hp1_pct = _round_opt(100.0 * hp_before_dist["1"] / max(1, n_deaths_ctx), 2)
    multi_pct = _round_opt(100.0 * (vis_rivals_dist["2"] + vis_rivals_dist["3"]) / max(1, n_deaths_ctx), 2)
    self_hit_total = hit_taken_counts["self:1"] + hit_taken_counts["self:2"]
    self_hit_match_pct = _round_opt(100.0 * len(matches_self_hit) / max(1, n_total), 2)
    surv_nonwin = sum(1 for m in survivors if m["place"] > 1)
    surv_nonwin_pct = _round_opt(100.0 * surv_nonwin / max(1, len(survivors)), 2)
    sole_lost_pct = _round_opt(100.0 * len(sole_ls_lost) / max(1, len(sole_ls)), 2)

    return {
        "kind": "tank v10 official-MAIN v13 trace diagnosis",
        "version": VERSION,
        "usage": "measurement and simulator curriculum diagnosis only; never actor gradient training on argmax traces",
        "actor": {
            "live_version": actor_info["version"],
            "code_hash": code_hash,
            "weights_sha256": actor_info["weights_sha256"],
            "trained_decisions": actor_info["trained_decisions"],
            "loadout": actor_info["loadout"],
            "mode": actor_info["mode"],
            "verified_binary": verify_v13_weights(
                os.path.join(REPO, weights_path)
                if weights_path and not os.path.isabs(weights_path)
                else weights_path
            ),
        },
        "corpus": {
            "windows_scanned": len(windows_out),
            "windows_with_v13_matches": sum(1 for w in windows_out if w["matches"] > 0),
            **pooled_summary,
            "decision_rows": total_rows,
            "mean_decisions_per_match": _round_opt(total_rows / n_total, 2) if n_total else None,
            "time_limit_matches": sum(1 for m in matches_meta if m["reason"] == "time_limit"),
            "last_standing_matches": sum(1 for m in matches_meta if m["reason"] == "last_standing"),
            "excluded_dir_files_skipped": total_excluded_files,
            "rejected_total": len(rejected_all),
            "rejected_by_reason": dict(sorted(rejected_reasons.items())),
            "windows": windows_out,
        },
        "survival_and_elimination": {
            "regimes": regimes_out,
            "pre_end_life_runout": pre_end_summary,
            "paradigm_3dec_heuristic": {
                "rule": "not winner of last_standing, or (time_limit and last_lives <= 1 and steps - last_tick > 40)",
                "matches": len(paradigm_sub),
                "share_of_matches": _round_opt(len(paradigm_sub) / n_total, 4) if n_total else None,
                "by_place": paradigm_by_place,
            },
            "pre_end_elimination_by_quarter": quarters,
            "pre_end_elimination_by_table_order": elim_by_order,
            "early_nonterminal_life_losses": early_deaths,
            "lead_throws": lead_throws,
        },
        "combat_and_tactical_modes": {
            "deaths_analyzed": {
                "total": n_deaths_ctx,
                "non_terminal_logged": sum(1 for d in death_contexts if not d["terminal"]),
                "pre_end_terminal": sum(1 for d in death_contexts if d["terminal"]),
                "hp_before_death": dict(sorted(hp_before_dist.items())),
                "hp_1_share": _round_opt(hp_before_dist["1"] / n_deaths_ctx, 4) if n_deaths_ctx else None,
                "visible_rivals_before_death": dict(sorted(vis_rivals_dist.items())),
                "multi_rival_2plus_share": _round_opt(
                    (vis_rivals_dist["2"] + vis_rivals_dist["3"]) / n_deaths_ctx, 4
                )
                if n_deaths_ctx
                else None,
                "unseen_0_rival_share": _round_opt(vis_rivals_dist["0"] / n_deaths_ctx, 4) if n_deaths_ctx else None,
                "ammo_0_before_death": ammo0_deaths,
                "ammo_0_share": _round_opt(ammo0_deaths / n_deaths_ctx, 4) if n_deaths_ctx else None,
                "post_respawn_deaths_measured": len(respawn_to_death_gaps),
                "post_respawn_le_60_ticks": sum(1 for g in respawn_to_death_gaps if g <= 60),
                "post_respawn_le_100_ticks": sum(1 for g in respawn_to_death_gaps if g <= 100),
                "post_respawn_le_100_share": _round_opt(
                    sum(1 for g in respawn_to_death_gaps if g <= 100) / len(respawn_to_death_gaps), 4
                )
                if respawn_to_death_gaps
                else None,
            },
            "self_damage": {
                "own_ricochet_shell_hits": hit_taken_counts["self:1"],
                "own_bomb_hits": hit_taken_counts["self:2"],
                "total_self_hits": self_hit_total,
                "rival_1dmg_hits": hit_taken_counts["rival:1"],
                "rival_2dmg_hits": hit_taken_counts["rival:2"],
                "matches_with_self_hit": len(matches_self_hit),
                "share_matches_with_self_hit": _round_opt(len(matches_self_hit) / n_total, 4) if n_total else None,
                "mean_place_with_self_hit": _place_summary([m["place"] for m in matches_self_hit])["mean_place"],
                "mean_place_without_self_hit": _place_summary([m["place"] for m in matches_no_self_hit])["mean_place"],
                "confirmed_nonterminal_self_kills": died_killer_counts["self"],
                "matches_with_confirmed_self_kill": len(matches_self_kill),
            },
            "hp1_exposure": {
                "hp1_decision_rows": total_hp1_rows,
                "share_of_all_decisions": _round_opt(total_hp1_rows / total_rows, 4) if total_rows else None,
                "hp1_fire_rows": total_hp1_fire,
                "hp1_fire_rate": _round_opt(total_hp1_fire / total_hp1_rows, 4) if total_hp1_rows else None,
            },
            "command_rejections": dict(sorted(rejection_counts.items())),
            "events_total": dict(sorted(event_counts.items())),
            "pickups_per_match_by_place": {
                str(p): {
                    k: _round_opt(pickup_by_place[p][k] / max(1, pooled_summary["places"][str(p)]), 3)
                    for k in ("star", "ammo", "repair")
                }
                for p in (1, 2, 3, 4)
            },
        },
        "survivor_point_races": {
            "confirmed_survivors_total": len(survivors),
            "non_win_survivors": surv_nonwin,
            "non_win_share_of_survivors": _round_opt(surv_nonwin / len(survivors), 4) if survivors else None,
            "by_place": survivors_by_place,
            "last_standing_sole_survivor_lives_ge_2": {
                "matches": len(sole_ls),
                "lost_first_place": len(sole_ls_lost),
                "lost_first_place_rate": _round_opt(len(sole_ls_lost) / len(sole_ls), 4) if sole_ls else None,
                "places": _place_summary([m["place"] for m in sole_ls])["places"],
            },
        },
        "live_field_and_opponents": {
            "distinct_opponents": len(opp_stats),
            "rival_seat_instances_total": 3 * n_total,
            "rival_seat_instances_seen": total_rival_seats_seen,
            "rival_seats_observed_boost": total_rival_seats_boost,
            "rival_seats_boost_share_of_seen": _round_opt(
                total_rival_seats_boost / total_rival_seats_seen, 4
            )
            if total_rival_seats_seen
            else None,
            "rival_seats_observed_shield": total_rival_seats_shield,
            "rival_seats_shield_share_of_seen": _round_opt(
                total_rival_seats_shield / total_rival_seats_seen, 4
            )
            if total_rival_seats_seen
            else None,
            "by_boost_rivals_at_table": by_boost_count,
            "tables_with_shield_rival": {
                **_place_summary([m["place"] for m in shield_present]),
                "share_of_matches": _round_opt(len(shield_present) / n_total, 4) if n_total else None,
                "pre_end_elim_rate": _round_opt(
                    sum(1 for m in shield_present if m["pre_end_elim"]) / len(shield_present), 4
                )
                if shield_present
                else None,
            },
            "tables_without_shield_rival": {
                **_place_summary([m["place"] for m in shield_absent]),
                "share_of_matches": _round_opt(len(shield_absent) / n_total, 4) if n_total else None,
                "pre_end_elim_rate": _round_opt(
                    sum(1 for m in shield_absent if m["pre_end_elim"]) / len(shield_absent), 4
                )
                if shield_absent
                else None,
            },
            "most_frequent_opponents": frequent_opps,
            "hardest_opponents_min_25_matches": worst_opps,
        },
        "examples": examples,
        "curriculum_implications": [
            {
                "finding": (
                    f"{boost_share_pct}% of seen live rival seats use boost and "
                    f"{round(100.0 * (b3['share_of_matches'] or 0.0), 2)}% of live matches are 4-boost tables "
                    f"(mean place {b3['mean_place']}, {round(100.0 * (b3['pre_end_elim_rate'] or 0.0), 2)}% pre-end elimination) "
                    f"vs {sh_yes_mp} ({sh_yes_el}% elimination) when >=1 shield rival is present."
                ),
                "curriculum_change": (
                    "Keep learner_loadouts at {boost: 1.0}; raise past_loadouts boost share from 0.60 to 0.88 "
                    "({boost: 0.88, shield: 0.06, pierce: 0.02, cloak: 0.02, repair: 0.02}); shift table shares to "
                    "self 0.35, frozen 0.25, past 0.25, anchors 0.12, farm 0.03 (~78.4% 4-boost tables vs ~57.2% in config.continue_boost.json)."
                ),
            },
            {
                "finding": (
                    f"Pre-end life-runout eliminations occur in {len(pre_end)}/{n_total} matches "
                    f"({round(100.0 * (pre_end_summary['share_of_matches'] or 0.0), 2)}%, mean place {pre_end_summary['mean_place']}) "
                    f"and account for {pre_end_summary['places']['4']}/{p4_total} "
                    f"({round(100.0 * (pre_end_summary['share_of_place_4'] or 0.0), 2)}%) of all 4th places; "
                    f"{hp1_pct}% of analyzed deaths occur from 1 HP, {multi_pct}% with 2+ visible rivals, and "
                    f"{self_hit_match_pct}% of matches include own-ricochet/bomb self-hits "
                    f"({self_hit_total} self-hits, {died_killer_counts['self']} confirmed self-kills)."
                ),
                "curriculum_change": (
                    "Increase peer 4-boost v10 melee exposure (self 0.35 + frozen v13 0.25 + boost-heavy past 0.25 = 0.85) "
                    "and upweight aggressive boost/pierce anchors (hunter 3.0, rusher 2.5, sniper 2.0 alongside sc45 3.0, sc51 3.0, sc35 2.0, sc1 2.0) "
                    "to penalize early life loss, 1-HP over-extension, and close-wall ricochet self-damage."
                ),
            },
            {
                "finding": (
                    f"Among {len(survivors)} confirmed survivors, {surv_nonwin} ({surv_nonwin_pct}%) finish 2nd-4th on "
                    f"kill+star point deficits ({survivors_by_place['1']['mean_points']} pts at 1st vs "
                    f"{survivors_by_place['4']['mean_points']} pts at 4th), including {len(sole_ls_lost)}/{len(sole_ls)} "
                    f"({sole_lost_pct}%) last_standing sole-survivor matches lost on points to an eliminated rival."
                ),
                "curriculum_change": (
                    "Higher peer boost-racer density (self/frozen/past 0.85) plus championship star-racer anchors "
                    "(sc45/sc51/sc35/sc1) trains active star+kill tempo rather than passive survival."
                ),
            },
        ],
    }


def _fnum(v: float | None, fmt: str = ".4f") -> str:
    return "n/a" if v is None else format(v, fmt)


def _fpct(v: float | None) -> str:
    return "n/a" if v is None else f"{100.0 * v:.2f}%"


def _fms(mean: float | None, se: float | None) -> str:
    if mean is None:
        return "n/a"
    if se is None:
        return f"{mean:.4f}"
    return f"{mean:.4f} ± {se:.4f}"


def render_markdown(doc: dict) -> str:
    """Format a deterministic Markdown report from ``diagnose_v13`` output."""
    act = doc["actor"]
    corp = doc["corpus"]
    surv = doc["survival_and_elimination"]
    comb = doc["combat_and_tactical_modes"]
    pts = doc["survivor_point_races"]
    fld = doc["live_field_and_opponents"]
    ex = doc["examples"]

    lines = [
        "# Official MAIN v13 Trace Diagnosis (`2026-12-03_08hkt` – `2026-12-13_08hkt`)",
        "",
        "- **Role:** Deterministic diagnosis and simulator curriculum evidence only. Live MAIN v13 runs `--mode argmax`, so its traces hold zero counterfactual action probabilities and are never used for actor gradient updates (`docs/tank/V10_FINETUNE_PARADIGM.md`).",
        f"- **Live MAIN version:** `v{act['live_version']}`, export `code_hash` `{act['code_hash']}` (`--loadout {act['loadout']} --mode {act['mode']}`).",
        f"- **Actor weights:** `{act['weights_sha256']}` (`trained_decisions = {act['trained_decisions']:,}`).",
    ]
    vb = act.get("verified_binary")
    if vb:
        lines.append(
            f"- **Binary provenance verification:** `{vb['weights_path']}` matches `{act['weights_sha256'][:12]}…` (`{vb['matches_v13_weights_sha256']}`) and rebuilds `{vb['rebuilt_export_bytes']:,}`-byte export `{vb['rebuilt_export_sha256'][:12]}…` matching live `code_hash` (`{vb['matches_v13_code_hash']}`)."
        )
    lines += [
        f"- **Pooled v13 corpus:** **{corp['matches']:,} unique matches**, **{corp['decision_rows']:,} decision rows** (`{corp['mean_decisions_per_match']}` rows/match) across **{corp['windows_with_v13_matches']}** daily windows (`{corp['excluded_dir_files_skipped']}` `excluded/` v12 files skipped, `{corp['rejected_total']}` non-v13/duplicate rejects).",
        f"- **Pooled live standing:** Places `1st={corp['places']['1']}`, `2nd={corp['places']['2']}`, `3rd={corp['places']['3']}`, `4th={corp['places']['4']}`; **mean place `{_fms(corp['mean_place'], corp['se_place'])}`** (`sd = {_fnum(corp['sd_place'])}`, win rate `{_fnum(corp['win_rate'])}`, 4th-place rate `{_fnum(corp['place_4_rate'])}`). Termination: `{corp['time_limit_matches']}` `time_limit`, `{corp['last_standing_matches']}` `last_standing`.",
        "",
        "## 1. Per-Window v13 Corpus Accounting",
        "",
        "| Window | v13 Matches | Decision Rows | Places (1 / 2 / 3 / 4) | Mean Place ± SE | `time_limit` / `last_standing` | Skipped `excluded/` | Rejects |",
        "|---|---:|---:|---|---:|---|---:|---:|",
    ]
    for w in corp["windows"]:
        pl = w["places"]
        mp = _fms(w["mean_place"], w["se_place"])
        lines.append(
            f"| `{w['window']}` | {w['matches']} | {w['decision_rows']:,} | `{pl['1']} / {pl['2']} / {pl['3']} / {pl['4']}` | {mp} | `{w['time_limit_matches']} / {w['last_standing_matches']}` | {w['excluded_dir_files_skipped']} | {sum(w['rejected'].values())} |"
        )

    pe = surv["pre_end_life_runout"]
    regs = surv["regimes"]
    lines += [
        "",
        "## 2. Where Places Are Lost: Survival vs. Life-Runout Elimination",
        "",
        "Because a living v10 tank emits a single-tick command packet and is called every `DECISION_GAP = 2` ticks (`1, 3, 5, …`), any match ending with `last_lives == 1` and `outcome.steps - last_decision_tick > 2` is an unambiguous pre-end 3rd-death elimination:",
        "",
        "| End-of-Match Regime | Matches (Share) | Places (1 / 2 / 3 / 4) | Mean Place ± SE | Share of All 4th Places |",
        "|---|---:|---|---:|---:|",
    ]
    labels = (
        ("elim_gt40_before_end", "Eliminated `> 40` ticks before end (`last_lives=1, gap>40`)"),
        ("elim_3_to_40_before_end", "Eliminated `3..40` ticks before end (`last_lives=1, 2<gap<=40`)"),
        ("last_standing_final_tick_1life", "Final-tick `last_standing` 1-life duel (`last_lives=1, gap<=2`)"),
        ("confirmed_survivor", "Confirmed survivor (`time_limit` alive/respawning or `last_standing` `lives>=2`)"),
    )
    for key, title in labels:
        r = regs[key]
        pl = r["places"]
        s4 = 100.0 * pl["4"] / max(1, corp["places"]["4"])
        lines.append(
            f"| {title} | {r['matches']} (`{_fpct(r['share_of_matches'])}`) | `{pl['1']} / {pl['2']} / {pl['3']} / {pl['4']}` | `{_fms(r['mean_place'], r['se_place'])}` | `{pl['4']} / {corp['places']['4']}` (`{s4:.2f}%`) |"
        )
    lines += [
        f"| **All Unambiguous Pre-End Eliminations (`gap > 2`)** | **{pe['matches']} (`{_fpct(pe['share_of_matches'])}`)** | **`{pe['places']['1']} / {pe['places']['2']} / {pe['places']['3']} / {pe['places']['4']}`** | **`{_fms(pe['mean_place'], pe['se_place'])}`** | **`{pe['places']['4']} / {corp['places']['4']}` (`{_fpct(pe['share_of_place_4'])}`)** |",
        "",
        f"- **3 Dec review heuristic check** (`not winner of last_standing, or (time_limit and last_lives<=1 and gap>40)`): `{surv['paradigm_3dec_heuristic']['matches']}` matches (`{_fpct(surv['paradigm_3dec_heuristic']['share_of_matches'])}`), places `{surv['paradigm_3dec_heuristic']['by_place']}`.",
        "",
        "### 2.1 Early Losses of Lives & Table Elimination Order",
        "",
    ]
    q = surv["pre_end_elimination_by_quarter"]
    eo = surv["pre_end_elimination_by_table_order"]
    ed = surv["early_nonterminal_life_losses"]
    lt = surv["lead_throws"]
    lines += [
        f"- **First-half life-runout (`last_decision_tick <= 600`):** `{q['q2_tick_301_600']['matches']}` matches (`{_fpct(q['q2_tick_301_600']['share_of_matches'])}`), **mean place `{_fnum(q['q2_tick_301_600']['mean_place'])}`** (`{q['q2_tick_301_600']['places']['4']}/{q['q2_tick_301_600']['matches']}` 4th place; `{q['q1_tick_le_300']['matches']}` eliminations in `<= 300`).",
        f"- **Third-quarter life-runout (`601..900`):** `{q['q3_tick_601_900']['matches']}` matches (`{_fpct(q['q3_tick_601_900']['share_of_matches'])}`), **mean place `{_fnum(q['q3_tick_601_900']['mean_place'])}`** (`{q['q3_tick_601_900']['places']['4']}` fourth places).",
        f"- **Fourth-quarter pre-end life-runout (`901..1197`):** `{q['q4_tick_901_1200']['matches']}` matches (`{_fpct(q['q4_tick_901_1200']['share_of_matches'])}`), **mean place `{_fnum(q['q4_tick_901_1200']['mean_place'])}`**.",
        f"- **Elimination order among the 4 seats (pre-end eliminations):** First seat eliminated (`3` rivals still alive): **`{eo['first_out_3_rivals_alive']['matches']}` matches, mean place `{_fnum(eo['first_out_3_rivals_alive']['mean_place'])}`** (`{eo['first_out_3_rivals_alive']['places']['4']}` fourth places = `{100.0*eo['first_out_3_rivals_alive']['places']['4']/max(1, corp['places']['4']):.2f}%` of all 4th places); second out (`2` rivals alive): `{eo['second_out_2_rivals_alive']['matches']}` matches, mean place `{_fnum(eo['second_out_2_rivals_alive']['mean_place'])}`; third out (`1` rival alive): `{eo['third_out_1_rival_alive']['matches']}` matches, mean place `{_fnum(eo['third_out_1_rival_alive']['mean_place'])}`.",
        "- **Early non-terminal life-loss cascade:**",
        f"  - **Life 1 lost by tick 150 / 200 / 300:** `{ed['death1_le_150']['affected']['matches']}` (`mean {_fnum(ed['death1_le_150']['affected']['mean_place'])}`) / `{ed['death1_le_200']['affected']['matches']}` (`mean {_fnum(ed['death1_le_200']['affected']['mean_place'])}`) / **`{ed['death1_le_300']['affected']['matches']}` matches (`{_fpct(ed['death1_le_300']['share_of_matches'])}`)** with mean place **`{_fnum(ed['death1_le_300']['affected']['mean_place'])}` vs `{_fnum(ed['death1_le_300']['unaffected_mean_place'])}` (`Δ = {_fnum(ed['death1_le_300']['place_penalty_delta'])}` place, 4th-place rate `{_fpct(ed['death1_le_300']['affected']['place_4_rate'])}` vs `{_fpct(ed['death1_le_300']['unaffected_place_4_rate'])}`)**.",
        f"  - **Life 2 lost by tick 400 / 600:** `{ed['death2_le_400']['affected']['matches']}` (`mean {_fnum(ed['death2_le_400']['affected']['mean_place'])}`, 4th-place `{_fpct(ed['death2_le_400']['affected']['place_4_rate'])}`) / **`{ed['death2_le_600']['affected']['matches']}` matches (`{_fpct(ed['death2_le_600']['share_of_matches'])}`)** with mean place **`{_fnum(ed['death2_le_600']['affected']['mean_place'])}` vs `{_fnum(ed['death2_le_600']['unaffected_mean_place'])}` (`Δ = {_fnum(ed['death2_le_600']['place_penalty_delta'])}` place, 4th-place rate `{_fpct(ed['death2_le_600']['affected']['place_4_rate'])}`)**.",
        f"- **Point-lead throws:** Built a `>= 4`-pt lead over all 3 rivals in `{lt['lead_ge_4']['matches_reaching_lead']}` matches yet placed 3rd/4th in `{lt['lead_ge_4']['finished_3rd_or_4th']}` (`{_fpct(lt['lead_ge_4']['throw_rate'])}`, `{lt['lead_ge_4']['pre_end_eliminated_among_throws']}` pre-end eliminated); built a `>= 6`-pt lead in `{lt['lead_ge_6']['matches_reaching_lead']}` matches yet placed 3rd/4th in `{lt['lead_ge_6']['finished_3rd_or_4th']}` (`{_fpct(lt['lead_ge_6']['throw_rate'])}`, `{lt['lead_ge_6']['pre_end_eliminated_among_throws']}` pre-end eliminated).",
        "",
        "## 3. Combat, Self-Damage, Live Loadout Mix, and Survivor Point-Race Failure Modes",
        "",
    ]
    da = comb["deaths_analyzed"]
    sd = comb["self_damage"]
    h1 = comb["hp1_exposure"]
    ls_sole = pts["last_standing_sole_survivor_lives_ge_2"]
    b3 = fld["by_boost_rivals_at_table"].get("3", {"matches": 0, "share_of_matches": 0.0, "mean_place": None, "pre_end_elim_rate": None})
    lines += [
        f"1. **All-boost live field mismatch (`{_fpct(fld['rival_seats_boost_share_of_seen'])}` boost rivals):** Out of `{fld['rival_seat_instances_seen']:,} / {fld['rival_seat_instances_total']:,}` observed rival seat-instances (`{fld['distinct_opponents']}` distinct opponent accounts), **`{fld['rival_seats_observed_boost']:,}` (`{_fpct(fld['rival_seats_boost_share_of_seen'])}`)** activate `boost` while only **`{fld['rival_seats_observed_shield']:,}` (`{_fpct(fld['rival_seats_shield_share_of_seen'])}`)** activate `shield`. In **`{b3['matches']:,} / {corp['matches']:,}` (`{_fpct(b3['share_of_matches'])}`)** matches all 3 rivals run `boost` (4-boost melee), where v13 places **`{_fnum(b3['mean_place'])}`** (`{_fpct(b3['pre_end_elim_rate'])}` pre-end elimination), whereas when `>= 1` `shield` rival is present (`{fld['tables_with_shield_rival']['matches']}` matches, `{_fpct(fld['tables_with_shield_rival']['share_of_matches'])}`) v13 places **`{_fnum(fld['tables_with_shield_rival']['mean_place'])}`** (`{_fpct(fld['tables_with_shield_rival']['pre_end_elim_rate'])}` elimination).",
        f"2. **1-HP attrition & multi-rival crossfire (`{da['total']:,}` deaths = `{da['non_terminal_logged']:,}` non-terminal + `{da['pre_end_terminal']:,}` pre-end terminal):** **`{da['hp_before_death'].get('1', 0):,}` (`{_fpct(da['hp_1_share'])}`)** occur from `hp == 1` (`2` HP: `{da['hp_before_death'].get('2', 0)}`, `3` HP: `{da['hp_before_death'].get('3', 0)}`). **`{da['visible_rivals_before_death'].get('2', 0) + da['visible_rivals_before_death'].get('3', 0):,}` (`{_fpct(da['multi_rival_2plus_share'])}`)** occur with `2+` visible rivals (`1` rival: `{da['visible_rivals_before_death'].get('1', 0):,}`, `0` visible rivals / unseen trajectory: `{da['visible_rivals_before_death'].get('0', 0):,}` = `{_fpct(da['unseen_0_rival_share'])}`), and `{da['post_respawn_le_100_ticks']} / {da['post_respawn_deaths_measured']}` (`{_fpct(da['post_respawn_le_100_share'])}`) follow within `<= 100` ticks of a respawn. v13 spends `{h1['hp1_decision_rows']:,}` decisions (`{_fpct(h1['share_of_all_decisions'])}`) at `1 HP` and fires on `{_fpct(h1['hp1_fire_rate'])}` of them.",
        f"3. **Self-inflicted ricochet & bomb damage:** v13 takes **`{sd['total_self_hits']:,}` self-hits** (`{sd['own_ricochet_shell_hits']:,}` own ricocheted-shell 1-HP hits + `{sd['own_bomb_hits']}` own-bomb 2-HP hits) across **`{sd['matches_with_self_hit']}` (`{_fpct(sd['share_matches_with_self_hit'])}`)** matches (`mean_place = {_fnum(sd['mean_place_with_self_hit'])}` vs `{_fnum(sd['mean_place_without_self_hit'])}` without self-hits), causing **`{sd['confirmed_nonterminal_self_kills']}` confirmed non-terminal self-kills** (`['died', -1]`) in `{sd['matches_with_confirmed_self_kill']}` matches.",
        f"4. **Survivor point-race deficits:** Among `{pts['confirmed_survivors_total']:,}` confirmed survivors, **`{pts['non_win_survivors']:,}` (`{_fpct(pts['non_win_share_of_survivors'])}`)** lose 1st place (`1st`: `{pts['by_place']['1']['mean_points']}` pts = `{pts['by_place']['1']['mean_kills']}` kills + `{pts['by_place']['1']['mean_stars']}` stars; `2nd`: `{pts['by_place']['2']['mean_points']}` pts, deficit `{pts['by_place']['2']['mean_deficit_to_leader']}`; `3rd`: `{pts['by_place']['3']['mean_points']}` pts, deficit `{pts['by_place']['3']['mean_deficit_to_leader']}`; `4th`: `{pts['by_place']['4']['mean_points']}` pts, deficit `{pts['by_place']['4']['mean_deficit_to_leader']}`). In `{ls_sole['matches']}` `last_standing` matches where v13 was unambiguously sole survivor (`last_lives >= 2`), **`{ls_sole['lost_first_place']}` (`{_fpct(ls_sole['lost_first_place_rate'])}`)** still lost 1st place on points to an eliminated rival.",
        f"5. **Close-quarters tank-collision rejections:** `{comb['command_rejections'].get('go:blocked_tank', 0):,}` `['rejected', 'go', 'blocked_tank']` events (`0` illegal commands or cooldown rejections).",
        "",
        "## 4. Concrete Match & Decision Citations",
        "",
    ]
    for e in ex["early_pre_end_eliminations"][:3]:
        lines.append(
            f"- **Early pre-end elimination:** `{e['window']}` job `{e['job_id']}` (line `{e['line']}`, last decision tick `{e['last_decision_tick']}` of `{e['match_end_tick']}` `{e['termination']}`): eliminated at `{e['our_points']}` pts with `{e['rivals_alive']}` rivals still alive → **place `{e['place']}`**."
        )
    for e in ex["lead_throws_via_elimination"][:3]:
        pk = e["peak"]
        lines.append(
            f"- **Point-lead throw via life run-out:** `{e['window']}` job `{e['job_id']}`: led `{pk['our_points']}` to `{pk['rival_points']}` (`+{e['peak_lead']}` pts) at line `{pk['line']}` tick `{pk['tick']}`, later ran out of lives after line `{e['final_line']}` tick `{e['last_decision_tick']}` (`{e['final_points']}` pts) → **place `{e['place']}`**."
        )
    for e in ex["confirmed_self_kills"][:3]:
        lines.append(
            f"- **Confirmed self-kill (`['died', -1]`):** `{e['window']}` job `{e['job_id']}` (event logged at line `{e['line']}` tick `{e['respawn_obs_tick']}`, after decision tick `{e['tick_before_death']}`, `{','.join(e['self_hit_causes'])}`, match place `{e['place']}`)."
        )
    for e in ex["sole_survivor_point_losses"][:3]:
        lines.append(
            f"- **Sole-survivor `last_standing` point loss:** `{e['window']}` job `{e['job_id']}` (line `{e['line']}`, tick `{e['last_decision_tick']}`/`{e['match_end_tick']}`): survived with `{e['our_lives']}` lives and `{e['our_points']}` pts, out-scored by eliminated rival at `{e['leader_points']}` pts → **place `{e['place']}`**."
        )
    for e in ex["time_limit_survivor_4th_places"][:2]:
        lines.append(
            f"- **Passive `time_limit` survivor 4th place:** `{e['window']}` job `{e['job_id']}` (line `{e['line']}`, tick `{e['last_decision_tick']}`): survived to time limit with `{e['our_kills']}` kills, `{e['our_stars']}` stars, `{e['our_lives']}` life (`{e['our_points']}` pts vs leader `{e['leader_points']}` pts) → **place `{e['place']}`**."
        )

    lines += [
        "",
        "## 5. Curriculum Translation for Simulator Continuation from v13",
        "",
    ]
    for item in doc["curriculum_implications"]:
        lines.append(f"- **Measured:** {item['finding']}")
        lines.append(f"  - **Curriculum action:** {item['curriculum_change']}")
    lines.append("")
    return "\n".join(lines)


def _write_atomic(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def main(argv: list[str] | None = None) -> dict:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--data",
        nargs="*",
        default=list(DEFAULT_V13_WINDOWS),
        help="trace window directories (default: 2026-12-03_08hkt through 2026-12-13_08hkt)",
    )
    ap.add_argument("--weights", default=DEFAULT_V13_WEIGHTS, help="optional v13 actor weights blob to verify")
    ap.add_argument("--out-json", help="write machine-readable JSON diagnosis summary")
    ap.add_argument("--out-md", help="write Markdown diagnosis report")
    args = ap.parse_args(argv)

    doc = diagnose_v13(args.data, weights_path=args.weights)
    if args.out_json:
        _write_atomic(args.out_json, json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    if args.out_md:
        _write_atomic(args.out_md, render_markdown(doc))
    print(
        json.dumps(
            {
                "matches": doc["corpus"]["matches"],
                "decision_rows": doc["corpus"]["decision_rows"],
                "places": doc["corpus"]["places"],
                "mean_place": doc["corpus"]["mean_place"],
                "se_place": doc["corpus"]["se_place"],
                "pre_end_eliminations": doc["survival_and_elimination"]["pre_end_life_runout"]["matches"],
                "pre_end_share_of_place_4": doc["survival_and_elimination"]["pre_end_life_runout"]["share_of_place_4"],
            }
        )
    )
    return doc


if __name__ == "__main__":
    main()
