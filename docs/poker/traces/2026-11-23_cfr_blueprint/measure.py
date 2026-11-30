"""Train-split measurement for the locked CFR blueprint.

Parses the 29 train projections. Inner and holdout files are hashed and not
parsed. Does not recount the raise menu. Does not start a GPU job.

The construction probe deals a few local hands. That is not the farm run.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import random
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TRACE = Path(__file__).resolve().parent
DATA = ROOT / "poker" / "caiduo_hbc" / "data"
PROTOCOL = ROOT / "docs" / "poker" / "traces" / "2026-11-14_caiduo_hbc_line.json"
PRIOR = ROOT / "docs" / "poker" / "traces" / "2026-11-23_engine_label_correction" / "measurement.json"
LABELS = ROOT / "docs" / "poker" / "traces" / "2026-11-23_engine_label_correction" / "measure.py"


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def load_prior_measure():
    spec = importlib.util.spec_from_file_location("label_measure_238", LABELS)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    import sys

    sys.path.insert(0, str(ROOT))
    from poker.cfr_blueprint.abstraction import decode_request, legal_names, request_is_legal
    from poker.cfr_blueprint.engine import engine_hashes, load_engine
    from poker.cfr_blueprint.export_js import render
    from poker.cfr_blueprint.locked import ACT_SOURCE_MAX_BYTES, N_SEATS, PARADIGM_ID, SEED
    from poker.cfr_blueprint.mccfr import Blueprint, one_traversal
    from poker.cfr_blueprint.net import init_weights

    prior_mod = load_prior_measure()
    observation_labels, hashes = prior_mod.load_labels()
    engine, loaded = load_engine()
    if hashes != loaded or len(set(hashes.values())) != 1:
        raise SystemExit(f"poker.py hashes disagree: {hashes} {loaded}")
    protocol = json.loads(PROTOCOL.read_text())
    jobs = protocol["jobs"]
    by_role: dict[str, list] = {}
    for job in jobs:
        by_role.setdefault(job["role"], []).append(job)
    if [len(by_role[name]) for name in ("train", "inner", "holdout")] != [29, 8, 17]:
        raise SystemExit("protocol split is not 29/8/17")

    hashed = []
    for role in ("train", "inner", "holdout"):
        for job in by_role[role]:
            path = DATA / f"{job['job_id']}_seat{job['seat']}.jsonl"
            raw = path.read_bytes()
            digest = sha256_bytes(raw)
            if digest != job["sha256"]:
                raise SystemExit(f"sha256 mismatch {path.name}")
            if role != "train":
                hashed.append(
                    {
                        "job_id": job["job_id"],
                        "role": role,
                        "rows": int(job["rows"]),
                        "sha256": digest,
                        "decisions_parsed": False,
                    }
                )
                continue
            lines = raw.splitlines()
            if len(lines) - 3 != int(job["rows"]):
                raise SystemExit(f"line count mismatch {path.name}")
            hashed.append(
                {
                    "job_id": job["job_id"],
                    "role": role,
                    "rows": int(job["rows"]),
                    "sha256": digest,
                    "decisions_parsed": True,
                }
            )

    train_rows = []
    outcome_sums = []
    rules_obs = Counter()
    rules_meta = Counter()
    for job in by_role["train"]:
        path = DATA / f"{job['job_id']}_seat{job['seat']}.jsonl"
        lines = path.read_bytes().splitlines()
        meta = json.loads(lines[0])
        outcome = json.loads(lines[-2])
        rules_meta[meta.get("rules_version")] += 1
        if outcome.get("type") != "outcome":
            raise SystemExit(f"outcome missing {path.name}")
        nets = outcome.get("net")
        outcome_sums.append(sum(nets) if isinstance(nets, list) else None)
        for line in lines[1:-2]:
            row = json.loads(line)
            obs = row["observation"]
            obs["_requested"] = row.get("action")
            obs["_applied"] = row.get("applied_action")
            obs["_job_id"] = job["job_id"]
            rules_obs[obs.get("rules")] += 1
            train_rows.append(obs)
    if len(train_rows) != 13658:
        raise SystemExit(f"train decisions {len(train_rows)} != 13658")
    if any(item["decisions_parsed"] for item in hashed if item["role"] != "train"):
        raise SystemExit("inner or holdout decisions were parsed")

    reasons = Counter()
    chips = Counter()
    labels = Counter()
    legal_bet = 0
    noreopen_stack = 0
    abstract_illegal = 0
    abstract_checked = 0
    abstract_bet = 0
    menu_counts = Counter()
    for obs in train_rows:
        if "bet" in (obs.get("legal") or []):
            legal_bet += 1
        view, reason = prior_mod.replay(obs, observation_labels)
        reasons[reason] += 1
        if view is None:
            continue
        for name in prior_mod.chip_faults(obs, view):
            chips[name] += 1
        for name in prior_mod.label_faults(obs, view["new"]):
            labels[name] += 1
        if view["stack"] > view["to_call"] and obs.get("canRaise") is False:
            noreopen_stack += 1
        names = legal_names(obs)
        menu_counts[len(names)] += 1
        for name in names:
            action = decode_request(name, obs)
            abstract_checked += 1
            if action.get("type") == "bet":
                abstract_bet += 1
            if not request_is_legal(action, obs):
                abstract_illegal += 1

    groups: dict[tuple, list] = {}
    for obs in train_rows:
        key = (obs["_job_id"], obs.get("rotation"), obs.get("hand"))
        groups.setdefault(key, []).append(obs)
    log_types = Counter()
    bet_raise_agree = 0
    bet_raise_disagree = 0
    shipped = Counter()
    hero_allin = Counter()
    for group in groups.values():
        group.sort(key=lambda item: len(item.get("actions") or []))
        longest = group[-1]
        button = longest["button"]
        street = None
        curbet = 0
        bet = [0] * 6
        stack = [10000] * 6
        for act in longest.get("actions") or []:
            if act.get("street") != street:
                street = act.get("street")
                bet = [0] * 6
                if street == "preflop":
                    bet[(button + 1) % 6] = 50
                    bet[(button + 2) % 6] = 100
                    curbet = 100
                else:
                    curbet = 0
            typ = act.get("type")
            log_types[typ] += 1
            seat = act.get("seat")
            if typ in ("bet", "raise"):
                pred = "bet" if curbet == 0 else "raise"
                if typ == pred:
                    bet_raise_agree += 1
                else:
                    bet_raise_disagree += 1
            if typ in ("call", "bet", "raise", "allin") and isinstance(seat, int) and isinstance(act.get("to"), int):
                to = int(act["to"])
                ships = stack[seat] > 0 and to - bet[seat] == stack[seat]
                if ships and typ != "call":
                    shipped[typ] += 1
                if typ != "call" and to > curbet:
                    curbet = to
                stack[seat] -= to - bet[seat]
                bet[seat] = to
        for obs in group:
            req = (obs.get("_requested") or {}).get("type")
            applied = (obs.get("_applied") or {}).get("type")
            if req == "allin":
                hero_allin[(applied, obs.get("minRaiseTo") == obs.get("maxRaiseTo"))] += 1

    # Recent-hand chops. A decision row does not carry the previous hand's
    # actions, so a layered side pot cannot be rebuilt. An odd chip can.
    # The button is taken from the hero decision whose hand id equals
    # recent.hand in the same train file.
    chop_rows = 0
    unique = {}
    missing_prev = 0
    last_of = {}
    for obs in train_rows:
        last_of[(obs["_job_id"], obs.get("hand"))] = obs
    for obs in train_rows:
        recent = obs.get("recent") or []
        if not recent:
            continue
        last = recent[-1]
        winners = last.get("winners") or []
        if len(winners) < 2:
            continue
        chop_rows += 1
        prev = last_of.get((obs["_job_id"], last.get("hand")))
        if prev is None:
            missing_prev += 1
            continue
        key = (obs["_job_id"], last.get("hand"))
        unique.setdefault(
            key,
            {
                "button": prev.get("button"),
                "winners": winners,
            },
        )
    equal = 0
    odd = 0
    odd_match = 0
    layered = 0
    winner_counts = Counter()
    for item in unique.values():
        winners = item["winners"]
        winner_counts[len(winners)] += 1
        amounts = [int(w["amount"]) for w in winners]
        spread = max(amounts) - min(amounts)
        if spread == 0:
            equal += 1
            continue
        if spread > 1:
            layered += 1
            continue
        odd += 1
        button = item["button"]
        if not isinstance(button, int):
            continue
        ordered = sorted(winners, key=lambda w: (int(w["seat"]) - button - 1) % 6)
        share = min(amounts)
        extra = {int(w["seat"]) for w in winners if int(w["amount"]) != share}
        predicted = {int(ordered[i]["seat"]) for i in range(len(extra))}
        if extra == predicted:
            odd_match += 1

    rng = random.Random(SEED)
    blueprint = Blueprint()
    started = time.time()
    for t in range(1, N_SEATS * N_SEATS + 1):
        one_traversal(engine, blueprint, t, rng)
    probe_seconds = time.time() - started
    source = render(init_weights(SEED))
    prior = json.loads(PRIOR.read_text())
    runscript = (ROOT / "poker/runscript.js").read_bytes()
    measurement = {
        "measured_on": "2026-11-23",
        "paradigm_id": PARADIGM_ID,
        "parent_tip": "d0de055d30d641450b05fae1ebb2156ad9026458",
        "parent_measurement": "docs/poker/traces/2026-11-23_engine_label_correction/measurement.json",
        "protocol": "docs/poker/traces/2026-11-14_caiduo_hbc_line.json",
        "train_decisions_parsed": len(train_rows),
        "inner_decisions_parsed": 0,
        "holdout_decisions_parsed": 0,
        "files_hashed": len(hashed),
        "poker_py_sha256": hashes,
        "v8_v9_v10_identical": True,
        "prior_poker_py_sha256": prior["poker_py_sha256"]["poker/v8/poker.py"],
        "runscript_sha256": sha256_bytes(runscript),
        "runscript_bytes": len(runscript),
        "menu_not_remeasured": prior["menu_not_remeasured"],
        "replay": {
            "ok": reasons.get("ok", 0),
            "reasons": dict(reasons),
            "chip_faults": dict(chips),
            "label_faults": dict(labels),
            "legal_contains_bet": legal_bet,
            "canraise_false_and_stack_above_call": noreopen_stack,
        },
        "abstract_menu": {
            "decodes_checked": abstract_checked,
            "illegal": abstract_illegal,
            "returned_bet": abstract_bet,
            "menu_width_counts": {str(k): v for k, v in sorted(menu_counts.items())},
            "note": (
                "Each abstract action offered on a train decision decodes to a "
                "request that is on that decision's legal list. Sized requests "
                "are raise, never bet. This is not a count of how often the "
                "seat's requested integer equals half-pot or one-pot."
            ),
        },
        "action_log": {
            "allin_token": log_types.get("allin", 0),
            "type_counts": dict(log_types),
            "bet_raise_matching_curbet_rule": bet_raise_agree,
            "bet_raise_disagreeing_with_curbet_rule": bet_raise_disagree,
            "shipped_remaining_stack_by_type": dict(shipped),
            "hero_allin_applied": {str(key): value for key, value in hero_allin.items()},
            "engine_log": (
                "An aggressive all-in is now written with the bet/raise rule. "
                "The request class stays allin. The sealed log already had zero "
                "allin tokens; this measurement re-reads that log and does not "
                "rewrite it."
            ),
        },
        "rules": {
            "observation": dict(rules_obs),
            "metadata": dict(rules_meta),
            "train_outcome_net_sums": outcome_sums,
            "train_outcome_nets_all_zero": all(value == 0 for value in outcome_sums),
        },
        "side_pots": {
            "multi_winner_decision_rows": chop_rows,
            "unique_recent_hands_with_previous_button": len(unique),
            "missing_previous_observation": missing_prev,
            "winner_counts": {str(k): v for k, v in sorted(winner_counts.items())},
            "equal_splits": equal,
            "odd_chip_spreads": odd,
            "odd_chip_matches_engine_seat": odd_match,
            "layered_spreads_above_one_chip": layered,
            "note": (
                "The button is the hero decision in the same train file whose "
                "hand id equals recent.hand. A spread above one chip would be "
                "a layered side pot. Those recent records do not carry that "
                "hand's actions, so layered side-pot identity with the platform "
                "stays unchecked. The engine's own side-pot and odd-chip payout "
                "is what the blueprint trains against."
            ),
        },
        "construction_probe": {
            "cycles": 1,
            "traversals": N_SEATS * N_SEATS,
            "infosets": len(blueprint),
            "visits": blueprint.visits,
            "expansions": blueprint.expansions,
            "seconds": round(probe_seconds, 3),
            "act_bytes_at_init": len(source.encode()),
            "act_byte_cap": ACT_SOURCE_MAX_BYTES,
            "optimizer_on_this_vm": "not run in this measurement; the unit probe uses numpy SGD",
            "torch_adamw_on_this_vm": False,
            "farm_run": False,
            "note": "One cycle proves the traversal updates. It is not the locked 2000-cycle farm run.",
        },
        "cfr_farm_iterations_run": 0,
        "hands_dealt_for_farm_training": 0,
        "nash_claim": False,
        "g1_g2_g3_claimed": False,
        "bars_unchanged": prior["bars_unchanged"],
        "search_inside_act": False,
    }
    (TRACE / "measurement.json").write_text(json.dumps(measurement, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "replay_ok": reasons.get("ok", 0),
                "chips": dict(chips),
                "labels": dict(labels),
                "abstract_illegal": abstract_illegal,
                "abstract_checked": abstract_checked,
                "abstract_bet": abstract_bet,
                "allin_token": log_types.get("allin", 0),
                "shipped": dict(shipped),
                "hero_allin": {str(k): v for k, v in hero_allin.items()},
                "bet_raise_agree": bet_raise_agree,
                "noreopen_stack": noreopen_stack,
                "legal_bet": legal_bet,
                "odd": odd,
                "odd_match": odd_match,
                "layered": layered,
                "equal": equal,
                "unique_chops": len(unique),
                "outcome_zero": measurement["rules"]["train_outcome_nets_all_zero"],
                "probe_infosets": len(blueprint),
                "probe_seconds": round(probe_seconds, 3),
                "sha": next(iter(set(hashes.values()))),
            },
            indent=2,
        )
    )
    if reasons.get("ok", 0) != 13658 or chips or labels or abstract_illegal or abstract_bet:
        raise SystemExit("train measurement failed a label or decode check")
    if log_types.get("allin", 0) != 0:
        raise SystemExit("sealed log contains allin")


if __name__ == "__main__":
    main()
