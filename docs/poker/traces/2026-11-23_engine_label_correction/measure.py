"""Remeasure sealed-train legal labels after the canRaise / raise correction.

Parses the 29 train projections. Inner and holdout files are hashed and not
parsed. Deals no hands. Imports observation_labels from the local engine.
The legacy predicate is the pre-correction rule, inlined so this run reports
before and after together. Does not recount the raise menu.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TRACE = Path(__file__).resolve().parent
DATA = ROOT / "poker" / "caiduo_hbc" / "data"
PROTOCOL = ROOT / "docs" / "poker" / "traces" / "2026-11-14_caiduo_hbc_line.json"
PRIOR = ROOT / "docs" / "poker" / "traces" / "2026-11-23_menu_engine_reads" / "measurement.json"
BB = 100
SB = 50
STACK = 10000
STREETS = ["preflop", "flop", "turn", "river"]
SIX = ("fold", "check", "call", "bet", "raise", "allin")
ENGINE_PATHS = ("poker/v8/poker.py", "poker/v9/poker.py", "poker/v10/poker.py")


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def load_labels():
    hashes = {rel: sha256_file(ROOT / rel) for rel in ENGINE_PATHS}
    if len(set(hashes.values())) != 1:
        raise SystemExit(f"poker.py copies diverged: {hashes}")
    spec = importlib.util.spec_from_file_location("poker_v8_labels", ROOT / ENGINE_PATHS[0])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.observation_labels, hashes


def legacy_labels(stack_s, bet_s, to_call, curbet, last_raise, raise_ok_s, others_in):
    """Pre-correction rule from poker.py sha 3b7be0aadcec7909.

    canRaise required max_to >= full min-raise. An unopened street was `bet`.
    """
    max_to = bet_s + stack_s
    full_min = curbet + last_raise
    can_raise = bool(raise_ok_s and others_in >= 1 and stack_s > to_call and max_to >= full_min)
    min_to = min(full_min, max_to)
    legal = ["fold", "call"] if to_call > 0 else ["check"]
    if can_raise:
        legal.append("raise" if curbet > 0 else "bet")
    if stack_s > 0:
        legal.append("allin")
    return {
        "canRaise": can_raise,
        "minRaiseTo": min_to,
        "maxRaiseTo": max_to,
        "legal": legal,
    }


def put(stack, bet, inv, state, seat: int, to: int) -> bool:
    amt = int(to) - bet[seat]
    if amt < 0 or amt > stack[seat]:
        return False
    stack[seat] -= amt
    bet[seat] = int(to)
    inv[seat] += amt
    if stack[seat] == 0:
        state[seat] = "allin"
    if stack[seat] + inv[seat] != STACK:
        return False
    return True


def replay(obs: dict, observation_labels):
    """Replay recorded actions from a 100bb reset. Returns (state, reason)."""
    button = obs.get("button")
    if not isinstance(button, int) or isinstance(button, bool) or not 0 <= button < 6:
        return None, "button"
    hero = obs["me"].get("seat")
    if not isinstance(hero, int) or isinstance(hero, bool) or not 0 <= hero < 6:
        return None, "hero_seat"
    stack = [STACK] * 6
    bet = [0] * 6
    inv = [0] * 6
    state = ["in"] * 6
    sbs = (button + 1) % 6
    bbs = (button + 2) % 6
    if not put(stack, bet, inv, state, sbs, SB) or not put(stack, bet, inv, state, bbs, BB):
        return None, "blind_post"
    actions = obs.get("actions")
    if not isinstance(actions, list):
        return None, "actions"
    index = 0
    target = obs.get("street")
    for street_i, street in enumerate(STREETS):
        if street_i:
            bet = [0] * 6
            curbet, last_raise = 0, BB
            ptr = (button + 1) % 6
        else:
            curbet, last_raise = BB, BB
            ptr = (bbs + 1) % 6
        raise_ok = [True] * 6
        pending = {s for s in range(6) if state[s] == "in"}
        guard = 0
        while pending:
            guard += 1
            if guard > 80:
                return None, "loop"
            live = [s for s in range(6) if state[s] != "folded"]
            if len(live) <= 1:
                break
            ins = [s for s in range(6) if state[s] == "in"]
            if len(ins) == 1 and curbet - bet[ins[0]] <= 0:
                break
            if ptr not in pending:
                ptr = (ptr + 1) % 6
                continue
            seat = ptr
            if index >= len(actions) or actions[index].get("street") != street:
                if street != target:
                    return None, "street_ended_early"
                to_call = min(curbet - bet[seat], stack[seat])
                others = len(ins) - (1 if state[seat] == "in" else 0)
                old = legacy_labels(
                    stack[seat], bet[seat], to_call, curbet, last_raise, raise_ok[seat], others
                )
                new = observation_labels(
                    stack[seat], bet[seat], to_call, curbet, last_raise, raise_ok[seat], others
                )
                return {
                    "actor": seat,
                    "curbet": curbet,
                    "last_raise": last_raise,
                    "to_call": to_call,
                    "stack": stack[seat],
                    "bet": bet[seat],
                    "pot": sum(inv),
                    "old": old,
                    "new": new,
                    "stacks": list(stack),
                    "bets": list(bet),
                    "invested": list(inv),
                    "state": list(state),
                }, "ok"
            act = actions[index]
            if act.get("seat") != seat or act.get("street") != street:
                return None, "actor_order"
            typ = act.get("type")
            index += 1
            if typ == "fold":
                state[seat] = "folded"
            elif typ == "check":
                pass
            elif typ in ("call", "bet", "raise", "allin"):
                raw_to = act.get("to")
                if not isinstance(raw_to, int) or isinstance(raw_to, bool):
                    return None, "action_to"
                to = int(raw_to)
                increases = typ != "call" and to > curbet
                if not put(stack, bet, inv, state, seat, to):
                    return None, "chip_put"
                if increases:
                    size = to - curbet
                    if size >= last_raise:
                        last_raise = size
                        for other in range(6):
                            if other != seat:
                                raise_ok[other] = True
                    curbet = to
                    for other in range(6):
                        if other != seat and state[other] == "in":
                            pending.add(other)
            else:
                return None, "action_type"
            pending.discard(seat)
            raise_ok[seat] = False
            ptr = (ptr + 1) % 6
        if street == target:
            return None, "street_closed"
    return None, "no_decision"


def chip_faults(obs: dict, view: dict) -> list[str]:
    faults = []
    if view["actor"] != obs["me"]["seat"]:
        faults.append("actor")
    if obs.get("toCall") != view["to_call"]:
        faults.append("toCall")
    if obs.get("pot") != view["pot"]:
        faults.append("pot")
    # min/max do not depend on the label flag. Old and new must agree with each other
    # and with the observation, or the arithmetic moved.
    if view["old"]["minRaiseTo"] != view["new"]["minRaiseTo"] or view["old"]["maxRaiseTo"] != view["new"]["maxRaiseTo"]:
        faults.append("label_fn_moved_chips")
    if obs.get("minRaiseTo") != view["new"]["minRaiseTo"]:
        faults.append("minRaiseTo")
    if obs.get("maxRaiseTo") != view["new"]["maxRaiseTo"]:
        faults.append("maxRaiseTo")
    me = obs["me"]
    if me.get("stack") != view["stack"] or me.get("bet") != view["bet"]:
        faults.append("me_chips")
    if me.get("invested") != view["invested"][view["actor"]]:
        faults.append("me_invested")
    for seat, player in enumerate(obs["players"]):
        if player.get("stack") != view["stacks"][seat] or player.get("bet") != view["bets"][seat]:
            faults.append("player_chips")
        if player.get("invested") != view["invested"][seat]:
            faults.append("player_invested")
        if player.get("state") != view["state"][seat]:
            faults.append("player_state")
    return list(dict.fromkeys(faults))


def label_faults(obs: dict, labels: dict) -> list[str]:
    faults = []
    if obs.get("canRaise") != labels["canRaise"]:
        faults.append("canRaise")
    if set(obs.get("legal") or []) != set(labels["legal"]):
        faults.append("legal_set")
    return faults


def main() -> None:
    observation_labels, engine_hashes = load_labels()
    protocol = json.loads(PROTOCOL.read_text())
    jobs = protocol["jobs"]
    by_role: dict[str, list[dict]] = {}
    for job in jobs:
        by_role.setdefault(job["role"], []).append(job)
    if [len(by_role[name]) for name in ("train", "inner", "holdout")] != [29, 8, 17]:
        raise SystemExit("protocol split is not 29/8/17")
    files = sorted(DATA.glob("*.jsonl"))
    if len(files) != 54:
        raise SystemExit(f"expected 54 jsonl files, found {len(files)}")
    hashed = []
    for job in jobs:
        path = DATA / f"{job['job_id']}_seat{job['seat']}.jsonl"
        raw = path.read_bytes()
        digest = sha256_bytes(raw)
        if digest != job["sha256"]:
            raise SystemExit(f"sha256 mismatch {path.name}")
        lines = raw.splitlines()
        if len(lines) - 3 != int(job["rows"]):
            raise SystemExit(f"line count mismatch {path.name}")
        hashed.append(
            {
                "job_id": job["job_id"],
                "role": job["role"],
                "rows": int(job["rows"]),
                "sha256": digest,
                "decisions_parsed": job["role"] == "train",
            }
        )

    train_obs = []
    for job in by_role["train"]:
        path = DATA / f"{job['job_id']}_seat{job['seat']}.jsonl"
        lines = path.read_bytes().splitlines()
        for line in lines[1:-2]:
            row = json.loads(line)
            obs = row["observation"]
            obs["_requested"] = row.get("action")
            obs["_applied"] = row.get("applied_action")
            obs["_job_id"] = job["job_id"]
            train_obs.append(obs)
    if len(train_obs) != 13658:
        raise SystemExit(f"train decisions {len(train_obs)} != 13658")
    if sum(1 for row in hashed if row["role"] != "train" and row["decisions_parsed"]):
        raise SystemExit("inner or holdout decisions were parsed")

    before_faults = Counter()
    after_faults = Counter()
    chips = Counter()
    reasons = Counter()
    before_unopened = 0
    before_empty = 0
    before_other = 0
    after_unopened = 0
    after_empty = 0
    after_other = 0
    unopened_street = Counter()
    empty_street = Counter()
    cover_agree = 0
    short_before = 0
    legal_bet = 0
    for obs in train_obs:
        if "bet" in (obs.get("legal") or []):
            legal_bet += 1
        view, reason = replay(obs, observation_labels)
        reasons[reason] += 1
        if view is None:
            continue
        for name in chip_faults(obs, view):
            chips[name] += 1
        old_f = label_faults(obs, view["old"])
        new_f = label_faults(obs, view["new"])
        for name in old_f:
            before_faults[name] += 1
        for name in new_f:
            after_faults[name] += 1
        obs_set = set(obs.get("legal") or [])
        old_set = set(view["old"]["legal"])
        new_set = set(view["new"]["legal"])
        label_swap = (
            obs.get("canRaise") == view["old"]["canRaise"]
            and obs_set.symmetric_difference(old_set) <= {"bet", "raise"}
            and "legal_set" in old_f
        )
        empty = (
            int(obs["minRaiseTo"]) == int(obs["maxRaiseTo"]) == view["old"]["minRaiseTo"] == view["old"]["maxRaiseTo"]
        )
        empty_flag = empty and obs.get("canRaise") != view["old"]["canRaise"] and "canRaise" in old_f
        if label_swap:
            before_unopened += 1
            unopened_street[obs.get("street")] += 1
        elif empty_flag:
            before_empty += 1
            empty_street[obs.get("street")] += 1
        elif old_f:
            before_other += 1
        # after classification, same predicates against the corrected labels
        label_swap_after = (
            obs.get("canRaise") == view["new"]["canRaise"]
            and obs_set.symmetric_difference(new_set) <= {"bet", "raise"}
            and "legal_set" in new_f
        )
        empty_after = empty and obs.get("canRaise") != view["new"]["canRaise"] and "canRaise" in new_f
        if label_swap_after:
            after_unopened += 1
        elif empty_after:
            after_empty += 1
        elif new_f:
            after_other += 1
        stack_gt = view["stack"] > view["to_call"]
        if empty and not stack_gt and not old_f and not new_f:
            cover_agree += 1
        if empty and stack_gt:
            short_before += 1

    # Deduped action log: longest prefix per hand. Bet/raise vs the curbet rule.
    groups = defaultdict(list)
    for obs in train_obs:
        groups[(obs["_job_id"], obs.get("rotation"), obs.get("hand"))].append(obs)
    log_types = Counter()
    bet_raise_agree = 0
    bet_raise_disagree = 0
    shipped = Counter()
    hero_open = Counter()
    hero_allin = Counter()
    open_rewritten_to_bet = 0
    open_rewrite_other = 0
    open_not_in_later_log = 0
    for group in groups.values():
        group.sort(key=lambda item: len(item.get("actions") or []))
        longest = group[-1]
        button = longest["button"]
        acts = longest.get("actions") or []
        street = None
        curbet = 0
        bet = [0] * 6
        stack = [STACK] * 6
        for act in acts:
            if act.get("street") != street:
                street = act.get("street")
                bet = [0] * 6
                if street == "preflop":
                    bet[(button + 1) % 6] = SB
                    bet[(button + 2) % 6] = BB
                    curbet = BB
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
        # Hero decision-time type versus a later history row.
        for obs in group:
            req = (obs.get("_requested") or {}).get("type")
            applied = (obs.get("_applied") or {}).get("type")
            bets = [player["bet"] for player in obs["players"]]
            cur = max(bets) if bets else 0
            if obs.get("toCall") == 0 and cur == 0 and req in ("raise", "bet", "allin"):
                hero_open[(req, applied, "bet" in (obs.get("legal") or []), "raise" in (obs.get("legal") or []))] += 1
                later = None
                for nxt in group:
                    if len(nxt.get("actions") or []) <= len(obs.get("actions") or []):
                        continue
                    hits = [
                        item
                        for item in nxt["actions"]
                        if item.get("seat") == obs["me"]["seat"]
                        and item.get("street") == obs.get("street")
                        and item.get("to") == (obs.get("_applied") or {}).get("to")
                    ]
                    if hits:
                        later = hits[-1].get("type")
                        break
                if later is None:
                    open_not_in_later_log += 1
                elif later == "bet":
                    open_rewritten_to_bet += 1
                else:
                    open_rewrite_other += 1
            if req == "allin":
                hero_allin[(applied, obs["minRaiseTo"] == obs["maxRaiseTo"])] += 1

    prior = json.loads(PRIOR.read_text())
    prior_engine = prior["engine_diff"]
    measurement = {
        "measured_on": "2026-11-23",
        "parent_tip": "ef7785419270cc4b3852c3b98bc4aa136bc2f5c4",
        "parent_measurement": "docs/poker/traces/2026-11-23_menu_engine_reads/measurement.json",
        "protocol": "docs/poker/traces/2026-11-14_caiduo_hbc_line.json",
        "train_decisions_parsed": len(train_obs),
        "inner_decisions_parsed": 0,
        "holdout_decisions_parsed": 0,
        "files": hashed,
        "poker_py_sha256": engine_hashes,
        "v8_v9_v10_identical": True,
        "prior_poker_py_sha256": "3b7be0aadcec7909ad6e3e4a7ab906caa2576a35aa5d9d7103f580b8b1b5dde4",
        "menu_not_remeasured": {
            "on_menu": prior["menu_count"]["on_menu"],
            "off_menu": prior["menu_count"]["off_menu"],
            "bet_raise_rows": prior["menu_count"]["bet_raise_rows"],
            "note": "The size-menu path stays closed. This script does not recount it and does not add a grid.",
        },
        "observation_legal_contains_bet": legal_bet,
        "before": {
            "rule": "canRaise requires max_to >= curbet + last_raise; unopened legal token is bet",
            "replay_ok": reasons.get("ok", 0),
            "chip_faults": dict(chips),
            "label_faults": dict(before_faults),
            "unopened_street_engine_says_bet_observation_says_raise": before_unopened,
            "unopened_by_street": dict(unopened_street),
            "canraise_true_with_empty_interval": before_empty,
            "empty_interval_by_street": dict(empty_street),
            "unclassified_legal_or_canraise_mismatches": before_other,
            "matches_prior_measurement": (
                before_unopened == prior_engine["unopened_street_engine_says_bet_observation_says_raise"]
                and before_empty == prior_engine["canraise_true_with_empty_interval"]
                and before_other == prior_engine["unclassified_legal_or_canraise_mismatches"]
            ),
        },
        "after": {
            "rule": "observation_labels: canRaise when stack > toCall, reopened, and someone remains; legal token is raise",
            "replay_ok": reasons.get("ok", 0),
            "chip_faults": dict(chips),
            "label_faults": dict(after_faults),
            "unopened_street_engine_says_bet_observation_says_raise": after_unopened,
            "canraise_disagree_on_empty_interval": after_empty,
            "unclassified_legal_or_canraise_mismatches": after_other,
            "legal_set_mismatches": after_faults.get("legal_set", 0),
            "canraise_mismatches": after_faults.get("canRaise", 0),
            "cover_jam_both_canraise_false": cover_agree,
            "empty_interval_stack_above_call": short_before,
        },
        "action_log": {
            "hands": len(groups),
            "deduped_actions": sum(log_types.values()),
            "type_counts": dict(log_types),
            "bet_raise_matching_curbet_rule": bet_raise_agree,
            "bet_raise_disagreeing_with_curbet_rule": bet_raise_disagree,
            "allin_token": log_types.get("allin", 0),
            "shipped_remaining_stack_by_type": dict(shipped),
            "hero_unopened_requested_applied_legal": {
                str(key): value for key, value in hero_open.items()
            },
            "hero_open_later_history_bet": open_rewritten_to_bet,
            "hero_open_later_history_other": open_rewrite_other,
            "hero_open_absent_from_later_history": open_not_in_later_log,
            "hero_allin_applied": {str(key): value for key, value in hero_allin.items()},
            "note": (
                "The legal list and the action log use different words. "
                "An unopened street lists raise. The log records that open as bet. "
                "The all-in class is still named allin in the engine log. "
                "Deduped trace actions contain that token zero times; a shove is bet or raise."
            ),
        },
        "remaining": {
            "legal_set_and_canraise": "agree" if not after_faults and reasons.get("ok") == len(train_obs) else "disagree",
            "chip_arithmetic": "unchanged; minRaiseTo and maxRaiseTo still match",
            "action_log_bet_raise": "left as the curbet rule; it already matches the deduped log",
            "action_log_allin": (
                "real vocabulary gap, not corrected here. "
                "legal lists allin on both sides. The engine log names the all-in class allin. "
                "The sealed action log does not."
            ),
            "side_pot_payout": "not checked; a decision row stops at this seat's turn",
            "rules_string": "observation rsi-poker-4.0, metadata rsi-poker-4.1, unchanged and not treated as a betting-rule edit",
            "menu_path": "closed, not reopened",
            "training_paradigm": "none locked",
        },
        "cfr_iterations_run": 0,
        "hands_dealt_for_training": 0,
        "nash_claim": False,
        "bars_unchanged": prior["bars_unchanged"],
        "replay_reason": dict(reasons),
    }
    out = TRACE / "measurement.json"
    out.write_text(json.dumps(measurement, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "before_unopened": before_unopened,
                "before_empty": before_empty,
                "before_other": before_other,
                "after_unopened": after_unopened,
                "after_empty": after_empty,
                "after_other": after_other,
                "after_faults": dict(after_faults),
                "chips": dict(chips),
                "reasons": dict(reasons),
                "cover_agree": cover_agree,
                "short": short_before,
                "unopened_street": dict(unopened_street),
                "empty_street": dict(empty_street),
                "log_types": dict(log_types),
                "bet_raise_agree": bet_raise_agree,
                "bet_raise_disagree": bet_raise_disagree,
                "shipped": dict(shipped),
                "hero_open": {str(k): v for k, v in hero_open.items()},
                "open_rewritten_to_bet": open_rewritten_to_bet,
                "open_rewrite_other": open_rewrite_other,
                "open_not_in_later_log": open_not_in_later_log,
                "hero_allin": {str(k): v for k, v in hero_allin.items()},
                "matches_prior": measurement["before"]["matches_prior_measurement"],
                "legal_bet": legal_bet,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
