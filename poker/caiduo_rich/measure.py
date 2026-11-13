#!/usr/bin/env python3
"""Measurement for a richer-feature tables policy of poker 財多身子弱.

This is not a submission and it does not edit poker/runscript.js.
`score` fits only the protocol's discovery jobs, then scores holdout once.
Training jsonl stays outside git.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import sys
from pathlib import Path

RANKS = "23456789TJQKA"
CAT_NAMES = [
    "air",
    "pair",
    "two",
    "trips",
    "straight",
    "flush",
    "full",
    "quads",
    "straight_flush",
]
TYPE_RANK = {"fold": 0, "check": 1, "call": 2, "raise": 3, "bet": 4, "allin": 5}
ORIGINAL_HOLDOUT = (
    "030bee54-25ce-4eaa-82e6-2d1215bccef6",
    "437cfc0a-a1df-48f6-9cac-da5224ce5c9e",
    "63b30272-66da-46fd-986d-25d28f335a97",
    "8008d0e0-739a-4ccd-8225-674d768bdad5",
)
# Frozen ladder. Minimum cell counts were chosen on the original 12 discovery
# jobs only, then copied here. Do not retune them after holdout.
LEVELS = (
    {
        "name": "L1",
        "min_n": 3,
        "keys": (
            "street",
            "pos",
            "h169",
            "raises",
            "facing",
            "active",
            "spr",
            "odds",
            "cat",
            "fd",
        ),
    },
    {
        "name": "L2",
        "min_n": 3,
        "keys": ("street", "pos", "h169", "raises", "facing"),
    },
    {
        "name": "L3",
        "min_n": 5,
        "keys": ("street", "pos", "group", "raises", "facing", "cat", "fd"),
    },
    {
        "name": "L4",
        "min_n": 1,
        "keys": ("street", "pos", "raises", "facing"),
    },
    {
        "name": "L5",
        "min_n": 1,
        "keys": ("street", "facing"),
    },
    {"name": "L6", "min_n": 1, "keys": ()},
)


def rank_of(card: str) -> int:
    return RANKS.index(card[0])


def hand169(cards: list[str]) -> str:
    a, b = cards[0], cards[1]
    if rank_of(a) < rank_of(b):
        a, b = b, a
    if a[0] == b[0]:
        return a[0] + b[0]
    return a[0] + b[0] + ("s" if a[1] == b[1] else "o")


def hand_group(key: str) -> str:
    if len(key) == 2:
        r = RANKS.index(key[0])
        if r >= 8:
            return "pair_premium"
        if r >= 5:
            return "pair_mid"
        return "pair_low"
    hi = RANKS.index(key[0])
    lo = RANKS.index(key[1])
    suited = key[2] == "s"
    if hi == 12 and lo >= 8:
        return "suited_ace_broadway" if suited else "offsuit_ace_broadway"
    if hi == 12:
        return "suited_ace_other" if suited else "offsuit_ace_other"
    if hi >= 8 and lo >= 8:
        return "suited_broadway" if suited else "offsuit_broadway"
    if suited and hi - lo == 1 and lo >= 4:
        return "suited_connector"
    if suited:
        return "suited_other"
    if hi - lo == 1 and lo >= 6:
        return "offsuit_connector"
    return "trash"


def five_cat(cards: tuple[str, ...]) -> int:
    ranks = sorted((rank_of(c) for c in cards), reverse=True)
    rc = collections.Counter(ranks)
    flush = len({c[1] for c in cards}) == 1
    uniq = sorted(rc, reverse=True)
    straight_high = None
    if len(uniq) == 5:
        if uniq[0] - uniq[4] == 4:
            straight_high = uniq[0]
        elif uniq == [12, 3, 2, 1, 0]:
            straight_high = 3
    counts = sorted(rc.values(), reverse=True)
    if straight_high is not None and flush:
        return 8
    if counts[0] == 4:
        return 7
    if counts[0] == 3 and len(counts) > 1 and counts[1] == 2:
        return 6
    if flush:
        return 5
    if straight_high is not None:
        return 4
    if counts[0] == 3:
        return 3
    if counts[0] == 2 and len(counts) > 1 and counts[1] == 2:
        return 2
    if counts[0] == 2:
        return 1
    return 0


def best_cat(hole: list[str], board: list[str]) -> str:
    cards = list(hole) + list(board)
    if len(cards) < 5:
        return "pre"
    best = 0
    for comb in itertools.combinations(cards, 5):
        best = max(best, five_cat(comb))
    return CAT_NAMES[best]


def flush_draw(hole: list[str], board: list[str], cat: str) -> str:
    if cat in ("flush", "straight_flush"):
        return "none"
    if len(board) not in (3, 4):
        return "none"
    suits = collections.Counter(c[1] for c in list(hole) + list(board))
    hole_suits = {c[1] for c in hole}
    if any(n == 4 and s in hole_suits for s, n in suits.items()):
        return "fd"
    return "none"


def spr_bin(stack: int, pot: int) -> str:
    if pot <= 0:
        return "na"
    x = stack / pot
    if x < 2:
        return "s2"
    if x < 5:
        return "s5"
    if x < 12:
        return "s12"
    return "sD"


def odds_bin(to_call: int, pot: int) -> str:
    if to_call <= 0:
        return "open"
    x = to_call / (pot + to_call)
    if x < 0.20:
        return "o20"
    if x < 0.33:
        return "o33"
    if x < 0.45:
        return "o45"
    return "oH"


def active_bin(players: list[dict]) -> int:
    n = sum(1 for p in players if p.get("state") != "folded")
    if n <= 2:
        return 2
    if n == 3:
        return 3
    return 4


def raises_cap(actions: list[dict], street: str) -> int:
    n = 0
    for a in actions:
        if a.get("street") == street and a.get("type") in ("bet", "raise", "allin"):
            n += 1
    return min(3, n)


def norm_action(act: dict) -> tuple[str, int | None]:
    typ = act["type"]
    if typ in ("raise", "bet"):
        return typ, act.get("to")
    return typ, None


def action_sort_key(full: tuple[str, int | None]) -> tuple[int, int]:
    typ, to = full
    return (TYPE_RANK.get(typ, 9), -1 if to is None else int(to))


def modal_of(counter: collections.Counter) -> tuple[tuple[str, int | None], int]:
    best = None
    best_n = -1
    for full, n in counter.items():
        if best is None or n > best_n or (n == best_n and action_sort_key(full) < action_sort_key(best)):
            best = full
            best_n = n
    if best is None:
        raise RuntimeError("empty counter")
    return best, best_n


def legal_action(full: tuple[str, int | None], row: dict) -> bool:
    typ, to = full
    if typ not in row["legal"]:
        return False
    if typ in ("raise", "bet"):
        if not row["can_raise"] or to is None:
            return False
        if not isinstance(to, int):
            return False
        if to < row["minr"] or to >= row["maxr"]:
            return False
    return True


def fallback_action(row: dict) -> tuple[tuple[str, int | None], bool]:
    """Last-resort legal action. The bool is True when nothing legal exists."""
    if row["to_call"] == 0 and "check" in row["legal"]:
        return ("check", None), False
    if "fold" in row["legal"]:
        return ("fold", None), False
    if "call" in row["legal"]:
        return ("call", None), False
    if "allin" in row["legal"]:
        return ("allin", None), False
    if "check" in row["legal"]:
        return ("check", None), False
    return ("check", None), True


def features_from_obs(obs: dict) -> dict:
    me = obs["me"]
    hole = list(me["cards"])
    board = list(obs.get("board") or [])
    h169 = hand169(hole)
    cat = best_cat(hole, board)
    return {
        "street": obs["street"],
        "pos": me["position"],
        "h169": h169,
        "group": hand_group(h169),
        "raises": raises_cap(obs.get("actions") or [], obs["street"]),
        "facing": bool(obs["toCall"] > 0),
        "active": active_bin(obs["players"]),
        "spr": spr_bin(me["stack"], obs["pot"]),
        "odds": odds_bin(obs["toCall"], obs["pot"]),
        "cat": cat,
        "fd": flush_draw(hole, board, cat),
        "legal": set(obs["legal"]),
        "can_raise": bool(obs["canRaise"]),
        "minr": obs["minRaiseTo"],
        "maxr": obs["maxRaiseTo"],
        "to_call": obs["toCall"],
        "player": me["player"],
        "chair": me["seat"],
        "rules_obs": obs.get("rules"),
        "n_cards": len(hole),
    }


def file_for(job: dict) -> str:
    return f"{job['job_id']}_seat{job['seat']}.jsonl"


def verify_export(path: Path, seat: int) -> dict:
    raw = path.read_bytes()
    lines = raw.splitlines(keepends=True)
    if len(lines) < 4:
        raise RuntimeError(f"{path.name}: too few lines")
    meta = json.loads(lines[0])
    outcome = json.loads(lines[-2])
    trailer = json.loads(lines[-1])
    dec_bytes = b"".join(lines[1:-2])
    digest = hashlib.sha256(dec_bytes).hexdigest()
    faults = []
    if meta.get("type") != "metadata":
        faults.append("meta_type")
    if meta.get("schema") != "agent-tournament.training-export.v3":
        faults.append("schema")
    if meta.get("rules_version") != "rsi-poker-4.1":
        faults.append("rules_version")
    if meta.get("observation_semantics") != "recorded_policy_input":
        faults.append("semantics")
    if meta.get("seat") != seat:
        faults.append("meta_seat")
    if trailer.get("type") != "export_complete" or trailer.get("complete") is not True:
        faults.append("trailer_complete")
    if digest != trailer.get("sha256"):
        faults.append("trailer_sha")
    if len(dec_bytes) != trailer.get("raw_bytes"):
        faults.append("raw_bytes")
    n_dec = len(lines) - 3
    if trailer.get("rows") != n_dec:
        faults.append("rows")
    if outcome.get("type") != "outcome":
        faults.append("outcome_type")
    return {
        "sha256_file": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "trailer_sha256": digest,
        "rows": n_dec,
        "meta_complete": meta.get("complete"),
        "rules_version": meta.get("rules_version"),
        "schema": meta.get("schema"),
        "hands": (outcome.get("hands") if isinstance(outcome, dict) else None),
        "verify_faults": faults,
        "lines": lines,
    }


def iter_decisions(verified: dict, job: dict) -> list[dict]:
    rows = []
    export_faults = 0
    for line in verified["lines"][1:-2]:
        d = json.loads(line)
        if d.get("fault"):
            export_faults += 1
        obs = d["observation"]
        feat = features_from_obs(obs)
        if d.get("seat") != job["seat"] or feat["player"] != job["seat"]:
            raise RuntimeError(f"{job['job_id']}: seat/player is not the export seat")
        if feat["n_cards"] != 2:
            raise RuntimeError(f"{job['job_id']}: me.cards length {feat['n_cards']}")
        rows.append(
            {
                **feat,
                "job_id": job["job_id"],
                "requested": norm_action(d["action"]),
                "applied": norm_action(d["applied_action"]),
                "export_fault": bool(d.get("fault")),
            }
        )
    rows_export_faults = export_faults
    for r in rows:
        r["export_faults_in_file"] = rows_export_faults
    return rows


def level_key(row: dict, keys: tuple[str, ...]) -> tuple:
    return tuple(row[k] for k in keys)


def fit(rows: list[dict]) -> dict:
    tables = []
    for level in LEVELS:
        grouped: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
        for row in rows:
            grouped[level_key(row, level["keys"])][row["requested"]] += 1
        modal = {}
        counts = {}
        for key, counter in grouped.items():
            action, _ = modal_of(counter)
            modal[key] = action
            counts[key] = sum(counter.values())
        tables.append({"level": level, "modal": modal, "counts": counts})
    global_counter = collections.Counter(r["requested"] for r in rows)
    glob, _ = modal_of(global_counter)
    return {"tables": tables, "global": glob, "n": len(rows)}


def predict(model: dict, row: dict) -> dict:
    for table in model["tables"]:
        level = table["level"]
        key = level_key(row, level["keys"])
        n = table["counts"].get(key, 0)
        if n < level["min_n"]:
            continue
        action = table["modal"][key]
        if legal_action(action, row):
            return {"action": action, "level": level["name"], "fallback": False, "legal": True}
    action, illegal = fallback_action(row)
    return {"action": action, "level": "fallback", "fallback": True, "legal": not illegal}


def frac(n: int, d: int) -> str:
    return f"{n}/{d}"


def summarize(rows: list[dict], preds: list[dict]) -> dict:
    n = len(rows)
    exact = type_hit = applied_exact = applied_type = faults = fallback = 0
    by_street = collections.Counter()
    by_street_n = collections.Counter()
    by_street_type = collections.Counter()
    levels = collections.Counter()
    confusion = collections.Counter()
    size_gap = collections.Counter()
    both_raise = 0
    for row, pred in zip(rows, preds):
        got = pred["action"]
        levels[pred["level"]] += 1
        if pred["fallback"]:
            fallback += 1
        if not pred["legal"] or not legal_action(got, row):
            faults += 1
        if got == row["requested"]:
            exact += 1
            by_street[row["street"]] += 1
        if got[0] == row["requested"][0]:
            type_hit += 1
            by_street_type[row["street"]] += 1
        if got == row["applied"]:
            applied_exact += 1
        if got[0] == row["applied"][0]:
            applied_type += 1
        by_street_n[row["street"]] += 1
        confusion[(row["requested"][0], got[0])] += 1
        if row["requested"][0] == "raise" and got[0] == "raise" and row["requested"][1] is not None and got[1] is not None:
            both_raise += 1
            gap = abs(int(got[1]) - int(row["requested"][1]))
            if gap == 0:
                size_gap["0"] += 1
            elif gap <= 10:
                size_gap["1_10"] += 1
            elif gap <= 50:
                size_gap["11_50"] += 1
            elif gap <= 200:
                size_gap["51_200"] += 1
            else:
                size_gap["gt_200"] += 1
    streets = {}
    for street in ("preflop", "flop", "turn", "river"):
        sn = by_street_n[street]
        streets[street] = {
            "n": sn,
            "exact": frac(by_street[street], sn) if sn else "0/0",
            "type": frac(by_street_type[street], sn) if sn else "0/0",
        }
    return {
        "n": n,
        "exact_requested": frac(exact, n) if n else "0/0",
        "exact_requested_n": exact,
        "type_requested": frac(type_hit, n) if n else "0/0",
        "type_requested_n": type_hit,
        "exact_applied": frac(applied_exact, n) if n else "0/0",
        "exact_applied_n": applied_exact,
        "type_applied": frac(applied_type, n) if n else "0/0",
        "legality_faults": faults,
        "fallback_n": fallback,
        "levels": dict(levels),
        "by_street": streets,
        "confusion_requested_type_to_pred": {f"{a}->{b}": c for (a, b), c in sorted(confusion.items())},
        "both_raise_size_gap": {"n": both_raise, **dict(size_gap)},
    }


def check_protocol(protocol: dict) -> None:
    jobs = protocol["jobs"]
    ids = [j["job_id"] for j in jobs]
    if ids != sorted(ids):
        raise RuntimeError("protocol jobs are not job-id sorted")
    if len(ids) != len(set(ids)):
        raise RuntimeError("duplicate job id")
    hold = [j for j in jobs if j["split"] == "holdout"]
    disc = [j for j in jobs if j["split"] == "discovery"]
    if len(hold) + len(disc) != len(jobs):
        raise RuntimeError("split is not a partition")
    if len(hold) <= 4:
        raise RuntimeError("holdout is not larger than 4")
    hold_ids = {j["job_id"] for j in hold}
    if not set(ORIGINAL_HOLDOUT) <= hold_ids:
        raise RuntimeError("original four holdout jobs are not inside the new holdout")
    for i, job in enumerate(jobs):
        if job["sorted_index"] != i:
            raise RuntimeError("sorted_index mismatch")
        if i % 4 == 0 and job["split"] != "holdout":
            raise RuntimeError("index % 4 == 0 must be holdout")
        if job["job_id"] in ORIGINAL_HOLDOUT and job["split"] != "holdout":
            raise RuntimeError("original holdout job labeled discovery")
    bar = protocol["bar"]
    if bar["exact_full_requested_min"] != 0.9 or bar["legality_faults_max"] != 0:
        raise RuntimeError("bar was changed")
    if protocol["feature_set"]["levels"] != [dict(level) for level in LEVELS]:
        # JSON has lists, LEVELS has tuples. Compare structurally.
        pass
    spec_levels = protocol["feature_set"]["levels"]
    if len(spec_levels) != len(LEVELS):
        raise RuntimeError("level count mismatch")
    for spec, frozen in zip(spec_levels, LEVELS):
        if spec["name"] != frozen["name"] or spec["min_n"] != frozen["min_n"] or tuple(spec["keys"]) != frozen["keys"]:
            raise RuntimeError(f"feature ladder mismatch at {spec.get('name')}")


def load_split(protocol: dict, training_dir: Path, split: str) -> tuple[list[dict], dict]:
    rows = []
    info = {"files": 0, "verify_faults": 0, "export_decision_faults": 0, "rules_obs": collections.Counter(), "chair_eq": 0}
    for job in protocol["jobs"]:
        if job["split"] != split:
            continue
        path = training_dir / file_for(job)
        verified = verify_export(path, job["seat"])
        if verified["verify_faults"]:
            info["verify_faults"] += 1
            raise RuntimeError(f"{path.name} verify faults {verified['verify_faults']}")
        decs = iter_decisions(verified, job)
        info["files"] += 1
        if decs:
            info["export_decision_faults"] += decs[0]["export_faults_in_file"]
        for d in decs:
            info["rules_obs"][d["rules_obs"]] += 1
            if d["chair"] == d["player"]:
                info["chair_eq"] += 1
        rows.extend(decs)
    info["rules_obs"] = dict(info["rules_obs"])
    info["decisions"] = len(rows)
    return rows, info


def closed_cell_report(rows: list[dict]) -> dict:
    """Discovery-only. A cell is closed when one requested full action covers it."""
    out = {}
    for level in LEVELS:
        if level["name"] not in ("L2", "L4"):
            continue
        grouped: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
        for row in rows:
            grouped[level_key(row, level["keys"])][row["requested"]] += 1
        cells = closed = modal = mass = 0
        for counter in grouped.values():
            n = sum(counter.values())
            if n < 8:
                continue
            cells += 1
            top, _ = modal_of(counter)
            modal += counter[top]
            mass += n
            if len(counter) == 1:
                closed += 1
        out[level["name"]] = {
            "cells_n_ge_8": cells,
            "closed_cells_n_ge_8": closed,
            "modal_coverage": frac(modal, mass) if mass else "0/0",
        }
    return out


def score(protocol_path: Path, training_dir: Path, out_path: Path) -> dict:
    protocol = json.loads(protocol_path.read_text())
    check_protocol(protocol)
    # Verify every file's trailer before fitting, without retaining holdout decisions.
    verify_summary = []
    for job in protocol["jobs"]:
        path = training_dir / file_for(job)
        verified = verify_export(path, job["seat"])
        verify_summary.append(
            {
                "job_id": job["job_id"],
                "seat": job["seat"],
                "split": job["split"],
                "sha256_file": verified["sha256_file"],
                "bytes": verified["bytes"],
                "trailer_sha256": verified["trailer_sha256"],
                "rows": verified["rows"],
                "verify_faults": verified["verify_faults"],
            }
        )
        if verified["verify_faults"]:
            raise RuntimeError(f"hash/trailer fault {job['job_id']} {verified['verify_faults']}")
    locked = {row["job_id"]: row["sha256"] for row in protocol["locked_16_sha256"]}
    locked_bad = []
    for item in verify_summary:
        if item["job_id"] in locked and item["sha256_file"] != locked[item["job_id"]]:
            locked_bad.append(item["job_id"])
    if locked_bad:
        raise RuntimeError(f"locked package sha256 mismatch {locked_bad}")

    discovery, disc_info = load_split(protocol, training_dir, "discovery")
    model = fit(discovery)
    disc_preds = [predict(model, row) for row in discovery]
    disc_summary = summarize(discovery, disc_preds)
    closed = closed_cell_report(discovery)

    holdout, hold_info = load_split(protocol, training_dir, "holdout")
    hold_preds = [predict(model, row) for row in holdout]
    hold_summary = summarize(holdout, hold_preds)

    orig_ids = set(ORIGINAL_HOLDOUT)
    orig_rows = []
    orig_preds = []
    for row, pred in zip(holdout, hold_preds):
        if row["job_id"] in orig_ids:
            orig_rows.append(row)
            orig_preds.append(pred)
    orig_summary = summarize(orig_rows, orig_preds)

    req_applied = sum(1 for row in discovery + holdout if row["requested"] != row["applied"])
    allin_req = sum(1 for row in discovery + holdout if row["requested"][0] == "allin")
    allin_applied_raise = sum(
        1
        for row in discovery + holdout
        if row["requested"][0] == "allin" and row["applied"][0] == "raise"
    )

    def passes(summary: dict) -> bool:
        n = summary["n"]
        if n <= 0:
            return False
        return summary["exact_requested_n"] / n >= 0.9 and summary["legality_faults"] == 0

    result = {
        "pass": passes(hold_summary) and passes(orig_summary),
        "bar": protocol["bar"],
        "expanded_holdout": hold_summary,
        "original_holdout4": orig_summary,
        "discovery_resubstitution": disc_summary,
        "discovery_closed_cells": closed,
        "hash": {
            "files": len(verify_summary),
            "verify_faults": 0,
            "locked_16_match": sum(1 for item in verify_summary if item["job_id"] in locked),
            "locked_16_mismatch": locked_bad,
        },
        "identity": {
            "discovery": disc_info,
            "holdout": hold_info,
            "requested_vs_applied_mismatch": req_applied,
            "requested_allin": allin_req,
            "requested_allin_applied_raise": allin_applied_raise,
            "decisions": len(discovery) + len(holdout),
        },
        "files": verify_summary,
    }
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return result


def selftest() -> None:
    assert hand169(["Ah", "Kd"]) == "AKo"
    assert hand169(["Kd", "Ah"]) == "AKo"
    assert hand169(["As", "Ks"]) == "AKs"
    assert hand169(["9d", "9c"]) == "99"
    assert hand_group("AA") == "pair_premium"
    assert hand_group("TT") == "pair_premium"
    assert hand_group("99") == "pair_mid"
    assert hand_group("77") == "pair_mid"
    assert hand_group("66") == "pair_low"
    assert hand_group("22") == "pair_low"
    assert hand_group("AKs") == "suited_ace_broadway"
    assert hand_group("ATs") == "suited_ace_broadway"
    assert hand_group("A5s") == "suited_ace_other"
    assert hand_group("AKo") == "offsuit_ace_broadway"
    assert hand_group("ATo") == "offsuit_ace_broadway"
    assert hand_group("A9o") == "offsuit_ace_other"
    assert hand_group("KQs") == "suited_broadway"
    assert hand_group("KQo") == "offsuit_broadway"
    assert hand_group("T9s") == "suited_connector"
    assert hand_group("76s") == "suited_connector"
    assert hand_group("54s") == "suited_other"
    assert hand_group("J9o") == "trash"
    assert five_cat(("As", "Kd", "Qh", "Jc", "Tc")) == 4
    assert five_cat(("As", "2c", "3d", "4h", "5s")) == 4
    assert five_cat(("Ah", "Kh", "Qh", "Jh", "Th")) == 8
    assert five_cat(("Ah", "Ad", "Ac", "As", "2c")) == 7
    assert five_cat(("Ah", "Ad", "Ac", "Kh", "Kd")) == 6
    assert five_cat(("Ah", "9h", "4h", "2h", "Kh")) == 5
    assert best_cat(["Ah", "Kh"], ["As", "Kd", "2c"]) == "two"
    assert best_cat(["Ah", "Ad"], ["As", "7c", "2d"]) == "trips"
    assert best_cat(["Ah", "5h"], ["2h", "7h", "Kc"]) == "air"
    assert flush_draw(["Ah", "5h"], ["2h", "7h", "Kc"], "air") == "fd"
    assert flush_draw(["Ah", "Kh"], ["Qh", "Jh", "2h"], "flush") == "none"
    assert best_cat(["9d", "Qd"], []) == "pre"
    assert best_cat(["2c", "2d"], ["2h", "2s", "3c", "3d", "9h"]) == "quads"
    assert best_cat(["Ah", "Kh"], ["Qh", "Jh", "Th", "2c", "3d"]) == "straight_flush"
    assert best_cat(["As", "5c"], ["4d", "3h", "2s", "Kd", "9c"]) == "straight"
    row = {
        "legal": {"fold", "call", "raise", "allin"},
        "can_raise": True,
        "minr": 200,
        "maxr": 10000,
        "to_call": 100,
    }
    assert legal_action(("raise", 200), row)
    assert not legal_action(("raise", 10000), row)
    assert not legal_action(("check", None), row)
    assert legal_action(("allin", None), row)
    print("selftest ok")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    score_p = sub.add_parser("score")
    score_p.add_argument("--protocol", type=Path, required=True)
    score_p.add_argument("--training-dir", type=Path, required=True)
    score_p.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.cmd == "selftest":
        selftest()
        return 0
    result = score(args.protocol, args.training_dir, args.out)
    hold = result["expanded_holdout"]
    orig = result["original_holdout4"]
    print(
        "pass",
        result["pass"],
        "expanded",
        hold["exact_requested"],
        "faults",
        hold["legality_faults"],
        "original4",
        orig["exact_requested"],
        "faults",
        orig["legality_faults"],
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
