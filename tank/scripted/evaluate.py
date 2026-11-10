"""Offline gates for the scripted line. CPU only; every number is simulated place (1 best, 4 worst).

    python3 -m tank.scripted.evaluate gate  --cand controller --seeds 200        # vs frozen MAIN v7
    python3 -m tank.scripted.evaluate paired --cand params:tuned.json --ref controller --seeds 200
    python3 -m tank.scripted.evaluate rr --bots controller,v5,v6,v7,rusher,sniper,ambusher --seeds 6

``gate`` is ``tank.v8.gate_v7`` on the frozen engine: for seed s and
rotation r, A = rotate([cand, v7, v5, v6], r) and B = rotate([v7', v7, v5,
v6], r) share a match seed; delta = place_A(cand) - place_B(v7'). The unit
of the SE is the seed (mean of its four rotations). Pass: at least
``--min-seeds`` seeds and mean + z SE < 0. The [cand, v7, v7', v7''] table
is reported.

``paired`` is the same design against any reference bot on tables drawn from
the tuning mixture (``tank.scripted.pool``): for each seed one table type and
three opponents, four rotations, A = [cand, opps], B = [ref, opps]. It reports
the overall delta, the delta per table type, and the delta on tables that
seat each opponent, including the leave-out bots the tuner never saw.
``--force-holdout`` puts one leave-out bot in the first opponent seat of
every table, for the overfitting check.

``rr`` plays every 4-of-N table of ``--bots`` for ``--seeds`` seeds x 4
rotations on native loadouts.

A candidate is a roster name, a path to a .js module, ``sc:{json params}``,
or ``params:<file>`` (a JSON object of sc params, or a tuning summary with a
``params`` field).
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

from tank.scripted.engine.constants import V812A_PICK_Z
from tank.scripted.harness import Bot, Pool
from tank.scripted.pool import HOLDOUT, ROSTER, draw_table, rotate, sc

GATE_SEED_BASE = 61_000_000  # tank.v8.gate_v7's stream: reproduces the 2026-11-05 opinion numbers
HELDOUT_GATE_SEED_BASE = 63_000_000  # final gate of a tuned candidate; never used by the tuner
VALIDATION_SEED_BASE = 64_000_000  # picks among tuned candidates; the final gates never reuse it
PAIRED_SEED_BASE = 65_000_000
LEAVE_OUT_SEED_BASE = 66_000_000
RR_SEED_BASE = 71_000_000
AIM_FIELDS = (
    "aim_decisions", "aim_aimed_any", "aim_lined_any", "aim_exposed_near",
    "aim_naked_cd", "aim_naked_clear", "aim_lined_only", "aim_aimed",
    "aim_loss_clear", "aim_loss_lined_only", "aim_loss_aimed",
    "hp_losses", "hp_losses_preshot", "hp_losses_aimed_window", "first_hp_loss_tick",
)


SEED_REGISTRY = Path(__file__).resolve().parents[2] / "docs" / "tank" / "SEED_REGISTRY.json"


def _sha256(path: str) -> str | None:
    p = Path(path)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def _locked_references(doc: dict) -> list[str]:
    """Primary ``reference_sha256`` plus any extra hashes under ``comparisons``.

    An extra comparison cannot become the primary. It can only be named in the
    preregistration before the stream is opened.
    """
    refs = []
    if doc.get("reference_sha256"):
        refs.append(doc["reference_sha256"])
    for comp in doc.get("comparisons") or []:
        sha = comp.get("reference_sha256")
        if sha:
            refs.append(sha)
    return refs


def check_stream(base: int, cand: str | None, ref: str | None, prereg: str | None, allow_consumed: bool,
                 seeds: int | None = None, registry: Path = SEED_REGISTRY) -> str:
    """Refuse reserved or consumed streams without the matching flag. Returns the registered status.

    A confirmatory file may lock one reference, or the primary reference plus
    other references under ``comparisons``. When ``seeds`` is passed it must
    equal the locked seed count. This does not apply the sc39 arm-selection rule.
    """
    entries = {e["base"]: e for e in json.loads(registry.read_text())["bases"]} if registry.is_file() else {}
    entry = entries.get(int(base))
    if entry is None:
        print(f"warning: seed base {base} is not in {registry.name}; register it before relying on the result",
              file=sys.stderr)
        return "unregistered"
    status = entry["status"]
    if status == "confirmatory_consumed" and not allow_consumed:
        raise SystemExit(f"seed base {base} is confirmatory_consumed ({entry['use']}); replay needs --allow-consumed")
    if status in ("reserved", "reserved_confirmatory"):
        if not prereg:
            raise SystemExit(f"seed base {base} is {status}; pass --prereg naming this base")
        doc = json.loads(Path(prereg).read_text())
        if int(doc.get("seed_base", -1)) != int(base):
            raise SystemExit(f"--prereg {prereg} does not name seed base {base}")
        if status == "reserved_confirmatory":
            got = _sha256(cand) if cand else None
            if not got or got != doc.get("candidate_sha256"):
                raise SystemExit(f"--prereg candidate_sha256 does not match the candidate bytes ({got})")
            if seeds is not None and int(doc.get("seeds", -1)) != int(seeds):
                raise SystemExit(f"--seeds {seeds} does not match prereg seeds {doc.get('seeds')}")
            refs = _locked_references(doc)
            got_ref = _sha256(ref) if ref else None
            if not got_ref or got_ref not in refs:
                raise SystemExit(f"--prereg comparisons do not lock the reference bytes ({got_ref})")
    return status


def resolve(spec: str, name: str | None = None) -> Bot:
    if spec in ROSTER:
        return ROSTER[spec]
    if spec.startswith("sc:"):
        return sc(name or "sc", json.loads(spec[3:]))
    if spec.startswith("params:"):
        doc = json.loads(Path(spec[7:]).read_text())
        return sc(name or Path(spec[7:]).stem, doc.get("params", doc))
    path = Path(spec)
    if path.suffix == ".js" and path.is_file():
        return Bot(name or path.stem, str(path.resolve()))
    raise SystemExit(f"unknown candidate {spec!r}")


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def median(xs):
    xs = sorted(x for x in xs if x is not None)
    n = len(xs)
    if not n:
        return None
    if n % 2:
        return xs[n // 2]
    return (xs[n // 2 - 1] + xs[n // 2]) / 2


def se(xs):
    if len(xs) < 2:
        return None
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1) / len(xs))


def _first_death_stars(rows: list[dict]) -> list:
    return [r["stars_at_first_death"] for r in rows if r.get("stars_at_first_death") is not None]


def _stat(rows: list[dict]) -> dict:
    place4 = [r for r in rows if r["place"] == 4]
    early_n = sum(1 for r in rows if r.get("early_naked"))
    sad = _first_death_stars(rows)
    approach_fires = sum(int(r.get("approach_fires") or 0) for r in rows)
    approach_decisions = sum(int(r.get("approach_decisions") or 0) for r in rows)
    bank_close = sum(int(r.get("bank_close") or 0) for r in rows)
    bank_star2 = sum(int(r.get("bank_star2") or 0) for r in rows)
    bank_close3 = sum(int(r.get("bank_close3") or 0) for r in rows)
    bank_star3 = sum(int(r.get("bank_star3") or 0) for r in rows)
    bank_decisions = sum(int(r.get("bank_decisions") or 0) for r in rows)
    post_death_idle = sum(int(r.get("post_death_idle") or 0) for r in rows)
    long_star_takes = sum(int(r.get("long_star_takes") or 0) for r in rows)
    early_window_returns = sum(int(r.get("early_window_returns") or 0) for r in rows)
    early_window_suppressed = sum(int(r.get("early_window_suppressed") or 0) for r in rows)
    early_window_mismatch = sum(int(r.get("early_window_mismatch") or 0) for r in rows)
    banked_floor_loosen = sum(int(r.get("banked_floor_loosen") or 0) for r in rows)
    banked_shoot_returns = sum(int(r.get("banked_shoot_returns") or 0) for r in rows)
    low_retreat_entries = sum(int(r.get("low_retreat_entries") or 0) for r in rows)
    low_retreat_kit = sum(int(r.get("low_retreat_kit") or 0) for r in rows)
    low_retreat_aim = sum(int(r.get("low_retreat_aim") or 0) for r in rows)
    low_retreat_flee = sum(int(r.get("low_retreat_flee") or 0) for r in rows)
    low_retreat_fall = sum(int(r.get("low_retreat_fall") or 0) for r in rows)
    shield_lined_skipped = sum(int(r.get("shield_lined_skipped") or 0) for r in rows)
    shield_lined_fired = sum(int(r.get("shield_lined_fired") or 0) for r in rows)
    shield_lined_best = sum(int(r.get("shield_lined_best") or 0) for r in rows)
    cover_seek_attempts = sum(int(r.get("cover_seek_attempts") or 0) for r in rows)
    cover_seek_steps = sum(int(r.get("cover_seek_steps") or 0) for r in rows)
    lined_in_hold_decisions = sum(int(r.get("lined_in_hold_decisions") or 0) for r in rows)
    lined_in_hold_move_decisions = sum(int(r.get("lined_in_hold_move_decisions") or 0) for r in rows)
    lined_in_hold_go_ticks = sum(int(r.get("lined_in_hold_go_ticks") or 0) for r in rows)
    skill_hp2_gates = sum(int(r.get("skill_hp2_gates") or 0) for r in rows)
    skill_hp2_casts = sum(int(r.get("skill_hp2_casts") or 0) for r in rows)
    skill_rival_mid_fired = sum(int(r.get("skill_rival_mid_fired") or 0) for r in rows)
    skill_rival_mid_refused = sum(int(r.get("skill_rival_mid_refused") or 0) for r in rows)
    skill_rival_mid_swallowed = sum(int(r.get("skill_rival_mid_swallowed") or 0) for r in rows)
    early_cd = [
        r["skill_cd_at_first_death"]
        for r in rows
        if r.get("early_naked") and r.get("skill_cd_at_first_death") is not None
    ]
    first_cd = [r["skill_cd_at_first_death"] for r in rows if r.get("skill_cd_at_first_death") is not None]
    skill_cd_death_n = sum(int(r.get("skill_cd_at_death_n") or 0) for r in rows)
    skill_cd_death_sum = sum(int(r.get("skill_cd_at_death_sum") or 0) for r in rows)
    skill_line_mid_gates = sum(int(r.get("skill_line_mid_gates") or 0) for r in rows)
    skill_line_mid_casts = sum(int(r.get("skill_line_mid_casts") or 0) for r in rows)
    go_for_issues = sum(int(r.get("go_for_issues") or 0) for r in rows)
    go_for_steps = sum(int(r.get("go_for_steps") or 0) for r in rows)
    go_for_double = sum(int(r.get("go_for_double") or 0) for r in rows)
    step_issues = sum(int(r.get("step_issues") or 0) for r in rows)
    step_steps = sum(int(r.get("step_steps") or 0) for r in rows)
    step_double = sum(int(r.get("step_double") or 0) for r in rows)
    fire_band_gates = sum(int(r.get("fire_band_gates") or 0) for r in rows)
    fire_band_fired = sum(int(r.get("fire_band_fired") or 0) for r in rows)
    fire_band_refused = sum(int(r.get("fire_band_refused") or 0) for r in rows)
    fire_band_mismatch = sum(int(r.get("fire_band_mismatch") or 0) for r in rows)
    threat_look_seen = sum(int(r.get("threat_look_seen") or 0) for r in rows)
    threat_look_casts = sum(int(r.get("threat_look_casts") or 0) for r in rows)
    threat_look_dodges = sum(int(r.get("threat_look_dodges") or 0) for r in rows)
    threat_r_wide = sum(int(r.get("threat_r_wide") or 0) for r in rows)
    threat_r_seen = sum(int(r.get("threat_r_seen") or 0) for r in rows)
    threat_r_casts = sum(int(r.get("threat_r_casts") or 0) for r in rows)
    threat_r_dodges = sum(int(r.get("threat_r_dodges") or 0) for r in rows)
    threat_r_refused = sum(int(r.get("threat_r_refused") or 0) for r in rows)
    threat_r_mismatch = sum(int(r.get("threat_r_mismatch") or 0) for r in rows)
    dodge_shield_would = sum(int(r.get("dodge_shield_would") or 0) for r in rows)
    dodge_shield_returns = sum(int(r.get("dodge_shield_returns") or 0) for r in rows)
    dodge_shield_refused = sum(int(r.get("dodge_shield_refused") or 0) for r in rows)
    dodge_shield_mismatch = sum(int(r.get("dodge_shield_mismatch") or 0) for r in rows)
    dodge_returns = sum(int(r.get("dodge_returns") or 0) for r in rows)
    skill_threat_fired = sum(int(r.get("skill_threat_fired") or 0) for r in rows)
    skill_threat_refused = sum(int(r.get("skill_threat_refused") or 0) for r in rows)
    skill_threat_swallowed = sum(int(r.get("skill_threat_swallowed") or 0) for r in rows)
    guard_lined_skipped = sum(int(r.get("guard_lined_skipped") or 0) for r in rows)
    guard_lined_best = sum(int(r.get("guard_lined_best") or 0) for r in rows)
    guard_lined_refused = sum(int(r.get("guard_lined_refused") or 0) for r in rows)
    guard_lined_fired = sum(int(r.get("guard_lined_fired") or 0) for r in rows)
    guard_lined_blank = sum(int(r.get("guard_lined_blank") or 0) for r in rows)
    guard_lined_redirect = sum(int(r.get("guard_lined_redirect") or 0) for r in rows)
    guard_lined_mismatch = sum(int(r.get("guard_lined_mismatch") or 0) for r in rows)
    fire_cd2_early = sum(int(r.get("fire_cd2_early") or 0) for r in rows)
    fire_cd2_would = sum(int(r.get("fire_cd2_would") or 0) for r in rows)
    fire_cd2_blank = sum(int(r.get("fire_cd2_blank") or 0) for r in rows)
    fire_cd2_fired = sum(int(r.get("fire_cd2_fired") or 0) for r in rows)
    fire_cd2_mismatch = sum(int(r.get("fire_cd2_mismatch") or 0) for r in rows)
    ammo1_early = sum(int(r.get("ammo1_early") or 0) for r in rows)
    ammo1_would = sum(int(r.get("ammo1_would") or 0) for r in rows)
    ammo1_blank = sum(int(r.get("ammo1_blank") or 0) for r in rows)
    ammo1_fired = sum(int(r.get("ammo1_fired") or 0) for r in rows)
    ammo1_mismatch = sum(int(r.get("ammo1_mismatch") or 0) for r in rows)
    aim_wait_1 = sum(int(r.get("aim_wait_1") or 0) for r in rows)
    aim_wait_2 = sum(int(r.get("aim_wait_2") or 0) for r in rows)
    aim_wait_other = sum(int(r.get("aim_wait_other") or 0) for r in rows)
    aim_wait_cmds = sum(int(r.get("aim_wait_cmds") or 0) for r in rows)
    pre_star_kit = sum(int(r.get("pre_star_kit") or 0) for r in rows)
    ammo_chase_1 = sum(int(r.get("ammo_chase_1") or 0) for r in rows)
    ammo_long_take = sum(int(r.get("ammo_long_take") or 0) for r in rows)
    ammo_long_refuse = sum(int(r.get("ammo_long_refuse") or 0) for r in rows)
    post_star_kit_hp2 = sum(int(r.get("post_star_kit_hp2") or 0) for r in rows)
    star_ticks = [r.get("first_star_tick") for r in rows if r.get("first_star_tick") is not None]
    cheb6_ticks = [r.get("first_cheb6_tick") for r in rows if r.get("first_cheb6_tick") is not None]
    center_le5_ticks = sum(int(r.get("center_le5_ticks") or 0) for r in rows)
    center_alive_ticks = sum(int(r.get("center_alive_ticks") or 0) for r in rows)
    ammo_first = [r["ammo_at_first_death"] for r in rows if r.get("ammo_at_first_death") is not None]
    ammo_death_n = sum(int(r.get("ammo_at_death_n") or 0) for r in rows)
    ammo_death_sum = sum(int(r.get("ammo_at_death_sum") or 0) for r in rows)
    star2 = [r for r in rows if r["stars"] >= 2]
    by_place = {}
    for place in (1, 2, 3, 4):
        group = [r for r in rows if r["place"] == place]
        died = _first_death_stars(group)
        by_place[str(place)] = {
            "n": len(group),
            "n_died": len(died),
            "stars_at_first_death": mean(died),
        }
    return {
        "n": len(rows),
        "place": mean([r["place"] for r in rows]),
        "se_place": se([r["place"] for r in rows]),
        "stars": mean([r["stars"] for r in rows]),
        "stars_median": median([r["stars"] for r in rows]),
        "kills": mean([r["kills"] for r in rows]),
        "deaths": mean([r["deaths"] for r in rows]),
        "lives": mean([r["lives"] for r in rows]),
        "score": mean([r["score"] for r in rows]),
        "errors": sum(r["errors"] for r in rows),
        "fallbacks": sum(r.get("fallbacks") or 0 for r in rows),
        "early_naked_n": early_n,
        "early_naked_rate": (early_n / len(rows)) if rows else None,
        "place4_n": len(place4),
        "place4_stars": mean([r["stars"] for r in place4]),
        "stars_ge2_n": len(star2),
        "stars_ge2_place": mean([r["place"] for r in star2]) if star2 else None,
        "stars_at_first_death_n": len(sad),
        "stars_at_first_death": mean(sad),
        "stars_at_first_death_by_place": by_place,
        "approach_fires": approach_fires,
        "approach_decisions": approach_decisions,
        "approach_share": (approach_fires / approach_decisions) if approach_decisions else None,
        "bank_close": bank_close,
        "bank_star2": bank_star2,
        "bank_decisions": bank_decisions,
        "bank_close_given_star2": (bank_close / bank_star2) if bank_star2 else None,
        "bank_close3": bank_close3,
        "bank_star3": bank_star3,
        "bank_close_given_star3": (bank_close3 / bank_star3) if bank_star3 else None,
        "post_death_idle": post_death_idle,
        "long_star_takes": long_star_takes,
        "long_star_share": (long_star_takes / post_death_idle) if post_death_idle else None,
        "early_window_returns": early_window_returns,
        "early_window_suppressed": early_window_suppressed,
        "early_window_mismatch": early_window_mismatch,
        "banked_floor_loosen": banked_floor_loosen,
        "banked_shoot_returns": banked_shoot_returns,
        "low_retreat_entries": low_retreat_entries,
        "low_retreat_kit": low_retreat_kit,
        "low_retreat_aim": low_retreat_aim,
        "low_retreat_flee": low_retreat_flee,
        "low_retreat_fall": low_retreat_fall,
        "shield_lined_skipped": shield_lined_skipped,
        "shield_lined_fired": shield_lined_fired,
        "shield_lined_best": shield_lined_best,
        "cover_seek_attempts": cover_seek_attempts,
        "cover_seek_steps": cover_seek_steps,
        "lined_in_hold_decisions": lined_in_hold_decisions,
        "lined_in_hold_move_decisions": lined_in_hold_move_decisions,
        "lined_in_hold_go_ticks": lined_in_hold_go_ticks,
        "skill_hp2_gates": skill_hp2_gates,
        "skill_hp2_casts": skill_hp2_casts,
        "skill_rival_mid_fired": skill_rival_mid_fired,
        "skill_rival_mid_refused": skill_rival_mid_refused,
        "skill_rival_mid_swallowed": skill_rival_mid_swallowed,
        "skill_cd_early_n": len(early_cd),
        "skill_cd_early": mean(early_cd),
        "skill_cd_early_min": min(early_cd) if early_cd else None,
        "skill_cd_early_max": max(early_cd) if early_cd else None,
        "skill_cd_at_first_death_n": len(first_cd),
        "skill_cd_at_first_death": mean(first_cd),
        "skill_cd_at_death_n": skill_cd_death_n,
        "skill_cd_at_death": (skill_cd_death_sum / skill_cd_death_n) if skill_cd_death_n else None,
        "skill_line_mid_gates": skill_line_mid_gates,
        "skill_line_mid_casts": skill_line_mid_casts,
        "go_for_issues": go_for_issues,
        "go_for_steps": go_for_steps,
        "go_for_double": go_for_double,
        "go_for_steps_per_issue": (go_for_steps / go_for_issues) if go_for_issues else None,
        "step_issues": step_issues,
        "step_steps": step_steps,
        "step_double": step_double,
        "step_steps_per_issue": (step_steps / step_issues) if step_issues else None,
        "fire_band_gates": fire_band_gates,
        "fire_band_fired": fire_band_fired,
        "fire_band_refused": fire_band_refused,
        "fire_band_mismatch": fire_band_mismatch,
        "threat_look_seen": threat_look_seen,
        "threat_look_casts": threat_look_casts,
        "threat_look_dodges": threat_look_dodges,
        "threat_r_wide": threat_r_wide,
        "threat_r_seen": threat_r_seen,
        "threat_r_casts": threat_r_casts,
        "threat_r_dodges": threat_r_dodges,
        "threat_r_refused": threat_r_refused,
        "threat_r_mismatch": threat_r_mismatch,
        "dodge_shield_would": dodge_shield_would,
        "dodge_shield_returns": dodge_shield_returns,
        "dodge_shield_refused": dodge_shield_refused,
        "dodge_shield_mismatch": dodge_shield_mismatch,
        "dodge_returns": dodge_returns,
        "skill_threat_fired": skill_threat_fired,
        "skill_threat_refused": skill_threat_refused,
        "skill_threat_swallowed": skill_threat_swallowed,
        "guard_lined_skipped": guard_lined_skipped,
        "guard_lined_best": guard_lined_best,
        "guard_lined_refused": guard_lined_refused,
        "guard_lined_fired": guard_lined_fired,
        "guard_lined_blank": guard_lined_blank,
        "guard_lined_redirect": guard_lined_redirect,
        "guard_lined_mismatch": guard_lined_mismatch,
        "fire_cd2_early": fire_cd2_early,
        "fire_cd2_would": fire_cd2_would,
        "fire_cd2_blank": fire_cd2_blank,
        "fire_cd2_fired": fire_cd2_fired,
        "fire_cd2_mismatch": fire_cd2_mismatch,
        "ammo1_early": ammo1_early,
        "ammo1_would": ammo1_would,
        "ammo1_blank": ammo1_blank,
        "ammo1_fired": ammo1_fired,
        "ammo1_mismatch": ammo1_mismatch,
        "aim_wait_1": aim_wait_1,
        "aim_wait_2": aim_wait_2,
        "aim_wait_other": aim_wait_other,
        "aim_wait_cmds": aim_wait_cmds,
        "pre_star_kit": pre_star_kit,
        "ammo_chase_1": ammo_chase_1,
        "ammo_long_take": ammo_long_take,
        "ammo_long_refuse": ammo_long_refuse,
        "post_star_kit_hp2": post_star_kit_hp2,
        "first_star_tick_n": len(star_ticks),
        "first_star_tick": mean(star_ticks),
        "first_star_tick_median": median(star_ticks),
        "first_cheb6_tick_n": len(cheb6_ticks),
        "first_cheb6_tick": mean(cheb6_ticks),
        "first_cheb6_tick_median": median(cheb6_ticks),
        "center_le5_ticks": center_le5_ticks,
        "center_alive_ticks": center_alive_ticks,
        "center_le5_share": (center_le5_ticks / center_alive_ticks) if center_alive_ticks else None,
        "ammo_at_first_death_n": len(ammo_first),
        "ammo_at_first_death": mean(ammo_first),
        "ammo_at_death_n": ammo_death_n,
        "ammo_at_death": (ammo_death_sum / ammo_death_n) if ammo_death_n else None,
    }


def _compact(side: str, seed: int, rot: int, row: dict) -> dict:
    return {
        "side": side,
        "seed": seed,
        "rot": rot,
        "place": row["place"],
        "stars": row["stars"],
        "kills": row["kills"],
        "deaths": row["deaths"],
        "errors": row["errors"],
        "fallbacks": row.get("fallbacks"),
        "early_naked": bool(row.get("early_naked")),
        "stars_at_first_death": row.get("stars_at_first_death"),
        "approach_fires": int(row.get("approach_fires") or 0),
        "approach_decisions": int(row.get("approach_decisions") or 0),
        "bank_decisions": int(row.get("bank_decisions") or 0),
        "bank_star2": int(row.get("bank_star2") or 0),
        "bank_close": int(row.get("bank_close") or 0),
        "bank_star3": int(row.get("bank_star3") or 0),
        "bank_close3": int(row.get("bank_close3") or 0),
        "post_death_idle": int(row.get("post_death_idle") or 0),
        "long_star_takes": int(row.get("long_star_takes") or 0),
        "early_window_returns": int(row.get("early_window_returns") or 0),
        "early_window_suppressed": int(row.get("early_window_suppressed") or 0),
        "early_window_mismatch": int(row.get("early_window_mismatch") or 0),
        "banked_floor_loosen": int(row.get("banked_floor_loosen") or 0),
        "banked_shoot_returns": int(row.get("banked_shoot_returns") or 0),
        "low_retreat_entries": int(row.get("low_retreat_entries") or 0),
        "low_retreat_kit": int(row.get("low_retreat_kit") or 0),
        "low_retreat_aim": int(row.get("low_retreat_aim") or 0),
        "low_retreat_flee": int(row.get("low_retreat_flee") or 0),
        "low_retreat_fall": int(row.get("low_retreat_fall") or 0),
        "shield_lined_skipped": int(row.get("shield_lined_skipped") or 0),
        "shield_lined_fired": int(row.get("shield_lined_fired") or 0),
        "shield_lined_best": int(row.get("shield_lined_best") or 0),
        "cover_seek_attempts": int(row.get("cover_seek_attempts") or 0),
        "cover_seek_steps": int(row.get("cover_seek_steps") or 0),
        "lined_in_hold_decisions": int(row.get("lined_in_hold_decisions") or 0),
        "lined_in_hold_move_decisions": int(row.get("lined_in_hold_move_decisions") or 0),
        "lined_in_hold_go_ticks": int(row.get("lined_in_hold_go_ticks") or 0),
        "skill_hp2_gates": int(row.get("skill_hp2_gates") or 0),
        "skill_hp2_casts": int(row.get("skill_hp2_casts") or 0),
        "skill_rival_mid_fired": int(row.get("skill_rival_mid_fired") or 0),
        "skill_rival_mid_refused": int(row.get("skill_rival_mid_refused") or 0),
        "skill_rival_mid_swallowed": int(row.get("skill_rival_mid_swallowed") or 0),
        "skill_cd_at_first_death": row.get("skill_cd_at_first_death"),
        "skill_cd_at_death_sum": int(row.get("skill_cd_at_death_sum") or 0),
        "skill_cd_at_death_n": int(row.get("skill_cd_at_death_n") or 0),
        "skill_line_mid_gates": int(row.get("skill_line_mid_gates") or 0),
        "skill_line_mid_casts": int(row.get("skill_line_mid_casts") or 0),
        "go_for_issues": int(row.get("go_for_issues") or 0),
        "go_for_steps": int(row.get("go_for_steps") or 0),
        "go_for_double": int(row.get("go_for_double") or 0),
        "step_issues": int(row.get("step_issues") or 0),
        "step_steps": int(row.get("step_steps") or 0),
        "step_double": int(row.get("step_double") or 0),
        "fire_band_gates": int(row.get("fire_band_gates") or 0),
        "fire_band_fired": int(row.get("fire_band_fired") or 0),
        "fire_band_refused": int(row.get("fire_band_refused") or 0),
        "fire_band_mismatch": int(row.get("fire_band_mismatch") or 0),
        "threat_look_seen": int(row.get("threat_look_seen") or 0),
        "threat_look_casts": int(row.get("threat_look_casts") or 0),
        "threat_look_dodges": int(row.get("threat_look_dodges") or 0),
        "threat_r_wide": int(row.get("threat_r_wide") or 0),
        "threat_r_seen": int(row.get("threat_r_seen") or 0),
        "threat_r_casts": int(row.get("threat_r_casts") or 0),
        "threat_r_dodges": int(row.get("threat_r_dodges") or 0),
        "threat_r_refused": int(row.get("threat_r_refused") or 0),
        "threat_r_mismatch": int(row.get("threat_r_mismatch") or 0),
        "dodge_shield_would": int(row.get("dodge_shield_would") or 0),
        "dodge_shield_returns": int(row.get("dodge_shield_returns") or 0),
        "dodge_shield_refused": int(row.get("dodge_shield_refused") or 0),
        "dodge_shield_mismatch": int(row.get("dodge_shield_mismatch") or 0),
        "dodge_returns": int(row.get("dodge_returns") or 0),
        "incoming_calls": int(row.get("incoming_calls") or 0),
        "dodge_would": int(row.get("dodge_would") or 0),
        "dodge_refused": int(row.get("dodge_refused") or 0),
        "dodge_naked_would": int(row.get("dodge_naked_would") or 0),
        "dodge_naked_refused": int(row.get("dodge_naked_refused") or 0),
        "dodge_mismatch": int(row.get("dodge_mismatch") or 0),
        "incoming_cmd_hash": row.get("incoming_cmd_hash"),
        "leave_cmd_hash": row.get("leave_cmd_hash"),
        "nofire_cmd_hash": row.get("nofire_cmd_hash"),
        "nofire_calls": int(row.get("nofire_calls") or 0),
        "lineavoid_cmd_hash": row.get("lineavoid_cmd_hash"),
        "lineavoid_calls": int(row.get("lineavoid_calls") or 0),
        "skill_threat_fired": int(row.get("skill_threat_fired") or 0),
        "skill_threat_refused": int(row.get("skill_threat_refused") or 0),
        "skill_threat_swallowed": int(row.get("skill_threat_swallowed") or 0),
        "guard_lined_skipped": int(row.get("guard_lined_skipped") or 0),
        "guard_lined_best": int(row.get("guard_lined_best") or 0),
        "guard_lined_refused": int(row.get("guard_lined_refused") or 0),
        "guard_lined_fired": int(row.get("guard_lined_fired") or 0),
        "guard_lined_blank": int(row.get("guard_lined_blank") or 0),
        "guard_lined_redirect": int(row.get("guard_lined_redirect") or 0),
        "guard_lined_mismatch": int(row.get("guard_lined_mismatch") or 0),
        "fire_cd2_early": int(row.get("fire_cd2_early") or 0),
        "fire_cd2_would": int(row.get("fire_cd2_would") or 0),
        "fire_cd2_blank": int(row.get("fire_cd2_blank") or 0),
        "fire_cd2_fired": int(row.get("fire_cd2_fired") or 0),
        "fire_cd2_mismatch": int(row.get("fire_cd2_mismatch") or 0),
        "ammo1_early": int(row.get("ammo1_early") or 0),
        "ammo1_would": int(row.get("ammo1_would") or 0),
        "ammo1_blank": int(row.get("ammo1_blank") or 0),
        "ammo1_fired": int(row.get("ammo1_fired") or 0),
        "ammo1_mismatch": int(row.get("ammo1_mismatch") or 0),
        "aim_wait_1": int(row.get("aim_wait_1") or 0),
        "aim_wait_2": int(row.get("aim_wait_2") or 0),
        "aim_wait_other": int(row.get("aim_wait_other") or 0),
        "aim_wait_cmds": int(row.get("aim_wait_cmds") or 0),
        "pre_star_kit": int(row.get("pre_star_kit") or 0),
        "ammo_chase_1": int(row.get("ammo_chase_1") or 0),
        "ammo_long_take": int(row.get("ammo_long_take") or 0),
        "ammo_long_refuse": int(row.get("ammo_long_refuse") or 0),
        "post_star_kit_hp2": int(row.get("post_star_kit_hp2") or 0),
        "kit_long_take": int(row.get("kit_long_take") or 0),
        "kit_long_refuse": int(row.get("kit_long_refuse") or 0),
        "kit_short_take": int(row.get("kit_short_take") or 0),
        "kit_band_mismatch": int(row.get("kit_band_mismatch") or 0),
        "sc41_exit": int(row.get("sc41_exit") or 0),
        "sc41_star_hold": int(row.get("sc41_star_hold") or 0),
        "sc42_exit": int(row.get("sc42_exit") or 0),
        "sc42_banked_suppress": int(row.get("sc42_banked_suppress") or 0),
        "sc42_star_hold": int(row.get("sc42_star_hold") or 0),
        "sc47_predicate": int(row.get("sc47_predicate") or 0),
        "sc47_star_skip": int(row.get("sc47_star_skip") or 0),
        "sc47_hold_skip": int(row.get("sc47_hold_skip") or 0),
        "sc47_cover_skip": int(row.get("sc47_cover_skip") or 0),
        "sc47_leave_take": int(row.get("sc47_leave_take") or 0),
        "sc49_predicate": int(row.get("sc49_predicate") or 0),
        "sc49_fire_tail": int(row.get("sc49_fire_tail") or 0),
        "sc49_leave_take": int(row.get("sc49_leave_take") or 0),
        "sc49_hold_take": int(row.get("sc49_hold_take") or 0),
        "sc50_predicate": int(row.get("sc50_predicate") or 0),
        "sc50_reroute": int(row.get("sc50_reroute") or 0),
        "sc50_dead_end": int(row.get("sc50_dead_end") or 0),
        "sc50_leave_take": int(row.get("sc50_leave_take") or 0),
        "sc50_hold_take": int(row.get("sc50_hold_take") or 0),
        "sc50_fire_skip": int(row.get("sc50_fire_skip") or 0),
        "route_calls": int(row.get("route_calls") or 0),
        "route_bfs": int(row.get("route_bfs") or 0),
        "route_dijkstra": int(row.get("route_dijkstra") or 0),
        "route_split": int(row.get("route_split") or 0),
        "route_dir_split": int(row.get("route_dir_split") or 0),
        "skill_gates": int(row.get("skill_gates") or 0),
        "skill_queued": int(row.get("skill_queued") or 0),
        "skill_swallowed": int(row.get("skill_swallowed") or 0),
        "skill_multi": int(row.get("skill_multi") or 0),
        "skill_multi_queued": int(row.get("skill_multi_queued") or 0),
        "skill_multi_swallowed": int(row.get("skill_multi_swallowed") or 0),
        "skill_cast_mismatch": int(row.get("skill_cast_mismatch") or 0),
        "skill_multi_cmd_hash": row.get("skill_multi_cmd_hash"),
        "early_hold_take": int(row.get("early_hold_take") or 0),
        "early_hold_star_skip": int(row.get("early_hold_star_skip") or 0),
        "early_hold_kit_skip": int(row.get("early_hold_kit_skip") or 0),
        "early_hold_line_skip": int(row.get("early_hold_line_skip") or 0),
        "early_hold_cover_skip": int(row.get("early_hold_cover_skip") or 0),
        "early_hold_leave": int(row.get("early_hold_leave") or 0),
        "hold_calls": int(row.get("hold_calls") or 0),
        "hold_cmd_hash": row.get("hold_cmd_hash"),
        "first_star_tick": row.get("first_star_tick"),
        "first_cheb6_tick": row.get("first_cheb6_tick"),
        "center_le5_ticks": int(row.get("center_le5_ticks") or 0),
        "center_alive_ticks": int(row.get("center_alive_ticks") or 0),
        "ammo_at_first_death": row.get("ammo_at_first_death"),
        "ammo_at_death_sum": int(row.get("ammo_at_death_sum") or 0),
        "ammo_at_death_n": int(row.get("ammo_at_death_n") or 0),
        "cmd_hash": row.get("cmd_hash"),
        **{k: row.get(k) for k in AIM_FIELDS},
    }


def _delta_summary(per_seed: list[float], z: float, min_seeds: int) -> dict:
    m, s = mean(per_seed), se(per_seed)
    ucb = None if m is None or s is None else m + z * s
    return {
        "n_seeds": len(per_seed),
        "mean_delta": m,
        "se_delta": s,
        "ucb_delta": ucb,
        "z": z,
        "min_seeds": min_seeds,
        "pass": bool(len(per_seed) >= min_seeds and ucb is not None and ucb < 0.0),
    }


def gate(pool: Pool, cand: Bot, seeds: int, seed_base: int = GATE_SEED_BASE, one_v_three: int = 50,
         z: float = V812A_PICK_Z, min_seeds: int = 200) -> dict:
    v7 = ROSTER["v7"]
    v7b = Bot("v7'", v7.file)  # same module; the harness gives every seat its own slot
    tasks = []
    for s in range(seeds):
        src = seed_base + s
        for r in range(4):
            tasks.append((("A", s, r), rotate([cand, v7, ROSTER["v5"], ROSTER["v6"]], r), src))
            tasks.append((("B", s, r), rotate([v7b, v7, ROSTER["v5"], ROSTER["v6"]], r), src))
            if s < one_v_three:
                tasks.append((("T", s, r), rotate([cand, v7, v7b, Bot("v7''", v7.file)], r), src))
    res = pool.run(tasks, label=f"gate {cand.name}")
    per_seed, rows_a, rows_b, trio = [], [], [], []
    compact = []
    by_rot = defaultdict(list)
    for s in range(seeds):
        ds = []
        for r in range(4):
            a, b = res[("A", s, r)], res[("B", s, r)]
            if a["match_seed"] != b["match_seed"]:
                raise RuntimeError("A and B drew different match seeds")
            ca, cb = a["seats"][r], b["seats"][r]
            ds.append(ca["place"] - cb["place"])
            by_rot[r].append(ca["place"] - cb["place"])
            rows_a.append(ca)
            rows_b.append(cb)
            compact.append(_compact("cand", s, r, ca))
            compact.append(_compact("v7", s, r, cb))
            if ("T", s, r) in res:
                trio.append(res[("T", s, r)]["seats"][r])
        per_seed.append(mean(ds))
    out = _delta_summary(per_seed, z, min_seeds)
    out.update(
        {
            "design": "A = rotate([cand, v7, v5, v6], r), B = rotate([v7', v7, v5, v6], r), same match seed",
            "seed_base": seed_base,
            "delta_by_rotation": [mean(by_rot[r]) for r in range(4)],
            "cand": _stat(rows_a),
            "v7_same_seat": _stat(rows_b),
            "one_v_three": _stat(trio) if trio else None,
            "rows": compact,
        }
    )
    return out


def paired(pool: Pool, cand: Bot, ref: Bot, seeds: int, seed_base: int = PAIRED_SEED_BASE,
           holdout: bool = True, z: float = V812A_PICK_Z, min_seeds: int = 200, force_holdout: bool = False) -> dict:
    tables = []
    tasks = []
    for s in range(seeds):
        rng = random.Random(seed_base + s)
        kind, opps = draw_table(rng, holdout=holdout)
        if force_holdout:
            opps[0] = rng.choice(HOLDOUT)
        tables.append((kind, opps))
        bots = [ROSTER[o] for o in opps]
        for r in range(4):
            tasks.append((("A", s, r), rotate([cand] + bots, r), seed_base + s))
            tasks.append((("B", s, r), rotate([ref] + bots, r), seed_base + s))
    res = pool.run(tasks, label=f"paired {cand.name} vs {ref.name}")
    per_seed, rows_a, rows_b = [], [], []
    compact = []
    by_kind, by_opp = defaultdict(list), defaultdict(list)
    for s, (kind, opps) in enumerate(tables):
        ds = []
        for r in range(4):
            if res[("A", s, r)]["match_seed"] != res[("B", s, r)]["match_seed"]:
                raise RuntimeError("A and B drew different match seeds")
            ca, cb = res[("A", s, r)]["seats"][r], res[("B", s, r)]["seats"][r]
            ds.append(ca["place"] - cb["place"])
            rows_a.append(ca)
            rows_b.append(cb)
            compact.append(_compact("cand", s, r, ca))
            compact.append(_compact("ref", s, r, cb))
        d = mean(ds)
        per_seed.append(d)
        by_kind[kind].append(d)
        for o in set(opps):
            by_opp[o].append(d)
    out = _delta_summary(per_seed, z, min_seeds)
    out.update(
        {
            "design": "per seed: one mixture table [cand|ref, o1, o2, o3], 4 rotations, same match seed",
            "ref": ref.name,
            "seed_base": seed_base,
            "holdout_bots_in_tables": bool(holdout),
            "holdout_bot_every_table": bool(force_holdout),
            "holdout_bots": list(HOLDOUT),
            "by_kind": {k: {"n": len(v), "mean_delta": mean(v), "se_delta": se(v)} for k, v in sorted(by_kind.items())},
            "by_opponent": {k: {"n": len(v), "mean_delta": mean(v), "se_delta": se(v)} for k, v in sorted(by_opp.items())},
            "cand": _stat(rows_a),
            "ref_same_seat": _stat(rows_b),
            "rows": compact,
        }
    )
    return out


def round_robin(pool: Pool, bots: dict[str, Bot], seeds: int, seed_base: int = RR_SEED_BASE) -> dict:
    names = list(bots)
    tasks = []
    for ti, combo in enumerate(itertools.combinations(names, 4)):
        for s in range(seeds):
            src = seed_base + ti * 100 + s
            for r in range(4):
                tasks.append(((ti, s, r), rotate([bots[n] for n in combo], r), src))
    res = pool.run(tasks, label="rr")
    rows = defaultdict(list)
    names_of = {b.name: n for n, b in bots.items()}
    for m in res.values():
        for seat in m["seats"]:
            rows[names_of.get(seat["bot"], seat["bot"])].append(seat)
    table = {n: _stat(rows[n]) for n in names}
    order = sorted(names, key=lambda n: table[n]["place"])
    return {"design": "every 4-of-N table, seeds x 4 rotations, native loadouts", "matches": len(res),
            "seed_base": seed_base, "seeds_per_table": seeds, "order": order, "bots": table}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("gate", "paired", "rr"))
    p.add_argument("--cand", default="controller")
    p.add_argument("--cand-name", default=None)
    p.add_argument("--ref", default="controller")
    p.add_argument("--bots", default="controller,v5,v6,v7,rusher,sniper,ambusher")
    p.add_argument("--seeds", type=int, default=200)
    p.add_argument("--min-seeds", type=int, default=200)
    p.add_argument("--one-v-three", type=int, default=50)
    p.add_argument("--seed-base", type=int, default=None)
    p.add_argument("--no-holdout", action="store_true", help="paired: keep leave-out bots off the tables")
    p.add_argument("--force-holdout", action="store_true", help="paired: seat one leave-out bot at every table")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--out", default=None)
    p.add_argument("--prereg", default=None, help="preregistration JSON required by reserved streams")
    p.add_argument("--allow-consumed", action="store_true", help="replay a consumed confirmatory stream")
    args = p.parse_args(argv)
    default_base = {"gate": GATE_SEED_BASE, "paired": PAIRED_SEED_BASE, "rr": RR_SEED_BASE}[args.mode]
    stream = check_stream(args.seed_base or default_base, args.cand, args.ref if args.mode == "paired" else None,
                          args.prereg, args.allow_consumed, seeds=args.seeds)
    with Pool(args.workers) as pool:
        if args.mode == "gate":
            cand = resolve(args.cand, args.cand_name)
            rep = gate(pool, cand, args.seeds, args.seed_base or GATE_SEED_BASE, args.one_v_three, min_seeds=args.min_seeds)
            rep["cand_spec"] = args.cand
            ok = rep["pass"]
        elif args.mode == "paired":
            cand = resolve(args.cand, args.cand_name)
            ref = resolve(args.ref, "ref_" + args.ref if args.ref in ROSTER else None)
            ref = Bot("ref:" + ref.name, ref.file, ref.params)
            rep = paired(pool, cand, ref, args.seeds, args.seed_base or PAIRED_SEED_BASE, not args.no_holdout,
                         min_seeds=args.min_seeds, force_holdout=args.force_holdout)
            rep["cand_spec"], rep["ref_spec"] = args.cand, args.ref
            ok = rep["pass"]
        else:
            bots = {}
            for spec in args.bots.split(","):
                name, _, s = spec.partition("=")
                bots[name] = resolve(s or name, name)
            rep = round_robin(pool, bots, args.seeds, args.seed_base or RR_SEED_BASE)
            ok = True
    rep["stream_status"] = stream
    if args.prereg:
        raw = Path(args.prereg).read_bytes()
        rep["prereg"] = args.prereg
        rep["prereg_sha256"] = hashlib.sha256(raw).hexdigest()
    print(json.dumps({k: v for k, v in rep.items() if k != "rows"}, indent=1))
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(rep, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
