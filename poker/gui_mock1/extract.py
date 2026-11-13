"""Player-id extractor for GUI-MOCK-1.

Official public replays label every action with both a physical table seat and a
participant id (`player`). Williams reseating (`seating_id` williams-private-relabel-v1)
rotates the physical seat of each participant every rotation, so a fixed table-seat
filter equal to the job's participant index mixes opponents into the sample.

This extractor keeps an act only when `event["player"] == gui_participant_index`.
The participant index is the roster seat of display_name "gui" on the job, not the
physical seat of the current hand. Chip state is checked against the replay frame
recorded just before the act.
"""

from __future__ import annotations

import json
import os
from collections import Counter

RANKS = "23456789TJQKA"
POS = ["BTN", "SB", "BB", "UTG", "HJ", "CO"]
SB = 50
BB = 100
AGG = ("bet", "raise")

# Manifest participant index of gui. Confirmed against job roster display_name.
# These are participant ids, not physical seats.
GUI_PLAYER = {
    "fd936ea8-229f-41e2-89d8-80abffb2ae63": 4,
    "3554472e-cdae-440b-805a-891b3c6854bc": 5,
    "6e80d2f0-1130-4809-af4a-97e90dc09eb2": 4,
    "79ae2876-4e4b-4ed0-a4b7-7b0c8cf3f349": 0,
    "c8fe5967-c377-4407-a687-74bcc5697b8c": 3,
    "5d04901e-1f67-46d1-bfd3-d40b785913be": 4,
    "67b67eb4-e94a-42a9-bd04-3d5f42520053": 2,
    "62ef15c0-0755-4dff-aaa0-1dee1de0af6d": 2,
    "480629e8-852a-4814-9a88-4a4a2e7249c0": 5,
    "47a909c3-3aa6-449e-8ab2-317ce7353df4": 0,
    "23f0a8af-eb9b-4c44-9da8-294e232ba325": 2,
    "cb1718d3-3faa-4b31-bad2-2c35f114b4ad": 2,
    "f1ad6a64-4f7b-4ecf-9416-c883e489f29f": 2,
    "2c2f89eb-574b-44da-aa92-d9a53cfad6ff": 5,
    "c0fb88c0-21ff-4f69-b698-bacd3418725d": 5,
    "c6b71527-4f49-4182-9ce6-e57b67edf39d": 0,
    "cb75661e-6cf9-4ef8-9cb2-61875a22d1b0": 5,
    "fadf517c-8832-4385-8cfd-c8ff8eeacd16": 0,
    "aa868953-9221-439a-9257-19d6e8936e3f": 5,
    "67240eaf-d10d-4dcf-b813-cb19df9d0a58": 5,
}

HOLDOUT = {
    "fadf517c-8832-4385-8cfd-c8ff8eeacd16",
    "f1ad6a64-4f7b-4ecf-9416-c883e489f29f",
    "480629e8-852a-4814-9a88-4a4a2e7249c0",
    "fd936ea8-229f-41e2-89d8-80abffb2ae63",
}

EXPECTED_HOLDOUT_N = {
    "fadf517c-8832-4385-8cfd-c8ff8eeacd16": 313,
    "f1ad6a64-4f7b-4ecf-9416-c883e489f29f": 318,
    "480629e8-852a-4814-9a88-4a4a2e7249c0": 350,
    "fd936ea8-229f-41e2-89d8-80abffb2ae63": 302,
}


def hand169(cards):
    a, b = cards
    ia, ib = RANKS.index(a[0]), RANKS.index(b[0])
    if ia < ib:
        a, b = b, a
        ia, ib = ib, ia
    if ia == ib:
        return a[0] + b[0]
    return a[0] + b[0] + ("s" if a[1] == b[1] else "o")


def hand_group(key):
    """Coarse preflop group used when a 169 cell is empty or too thin."""
    if len(key) == 2:
        r = RANKS.index(key[0])
        if r >= 10:
            return "pair_premium"  # QQ+
        if r >= 7:
            return "pair_mid"  # 99-JJ
        return "pair_low"
    hi, lo, suited = RANKS.index(key[0]), RANKS.index(key[1]), key[2] == "s"
    if hi == 12 and lo >= 10 and suited:
        return "suited_ace_high"  # ATs+
    if hi == 12 and suited:
        return "suited_ace_low"
    if hi == 12 and lo >= 9:
        return "offsuit_ace_high"  # AJo+
    if hi == 12:
        return "offsuit_ace_low"
    broad = hi >= 10 and lo >= 8
    if suited and broad:
        return "suited_broadway"
    if broad and hi - lo <= 2:
        return "offsuit_broadway"
    if suited and hi - lo == 1 and lo >= 3:
        return "suited_connector"
    if suited and hi - lo <= 3 and lo >= 4:
        return "suited_gapper"
    if suited:
        return "suited_other"
    if hi - lo == 1 and lo >= 6:
        return "offsuit_connector"
    return "trash"


def _straight_high(present):
    for hi in range(12, 3, -1):
        if all(present[r] for r in range(hi - 4, hi + 1)):
            return hi
    if present[12] and present[0] and present[1] and present[2] and present[3]:
        return 3
    return -1


def _eval_cards(cards):
    """Return (category 0-8, rank multiset). Larger category is better."""
    rc = [0] * 13
    sc = [[] for _ in range(4)]
    suit_of = "shdc"
    for c in cards:
        r = RANKS.index(c[0])
        rc[r] += 1
        sc[suit_of.index(c[1])].append(r)
    present = [x > 0 for x in rc]
    for s in sc:
        if len(s) >= 5:
            p = [False] * 13
            for r in s:
                p[r] = True
            if _straight_high(p) >= 0:
                return 8
    quads = [r for r in range(12, -1, -1) if rc[r] == 4]
    trips = [r for r in range(12, -1, -1) if rc[r] == 3]
    pairs = [r for r in range(12, -1, -1) if rc[r] == 2]
    if quads:
        return 7
    if trips and (len(trips) > 1 or pairs):
        return 6
    for s in sc:
        if len(s) >= 5:
            return 5
    if _straight_high(present) >= 0:
        return 4
    if trips:
        return 3
    if len(pairs) >= 2:
        return 2
    if pairs:
        return 1
    return 0


def made_features(hole, board):
    """Postflop category plus draw flags. Draws require a hole card."""
    cat = _eval_cards(hole + board) if board else 0
    hole_ranks = [RANKS.index(c[0]) for c in hole]
    board_ranks = [RANKS.index(c[0]) for c in board]
    pocket = hole_ranks[0] == hole_ranks[1]
    paired_board = any(board_ranks.count(r) >= 2 for r in set(board_ranks))
    hole_hits = [r for r in hole_ranks if r in board_ranks]
    board_top = max(board_ranks) if board_ranks else -1
    board_sorted = sorted(set(board_ranks), reverse=True)
    pair_kind = "none"
    if cat == 1:
        if pocket and hole_ranks[0] > board_top:
            pair_kind = "overpair"
        elif pocket and (not hole_hits):
            pair_kind = "underpair"
        elif hole_hits and max(hole_hits) == board_top:
            pair_kind = "top"
        elif hole_hits and len(board_sorted) > 1 and max(hole_hits) == board_sorted[1]:
            pair_kind = "second"
        elif hole_hits:
            pair_kind = "low"
        elif paired_board:
            pair_kind = "board"
        else:
            pair_kind = "low"
    elif cat == 0 and paired_board:
        pair_kind = "board"
    # Flush draw: exactly 4 to a suit, at least one hole card in that suit, not a made flush.
    suit_counts = {}
    hole_suits = {c[1] for c in hole}
    for c in hole + board:
        suit_counts[c[1]] = suit_counts.get(c[1], 0) + 1
    flush_draw = cat < 5 and any(n == 4 and s in hole_suits for s, n in suit_counts.items())
    # Straight draw: some 5-rank window has 4 cards and is not already a straight,
    # and at least one of those cards is a hole card.
    present = set(RANKS.index(c[0]) for c in hole + board)
    if 12 in present:
        present.add(-1)  # wheel ace
    hole_set = set(hole_ranks)
    if 12 in hole_set:
        hole_set.add(-1)
    straight_draw = False
    if cat not in (4, 8):
        for start in range(-1, 9):
            window = list(range(start, start + 5))
            hits = [r for r in window if r in present]
            if len(hits) == 4 and any(r in hole_set for r in hits):
                straight_draw = True
                break
    if cat >= 4:
        group = "strong"
    elif cat == 1:
        group = "pair"
    elif cat in (2, 3):
        group = "strong"
    else:
        group = "air"
    # trips/two pair/straight+ are strong. One pair is pair. High card is air.
    if cat >= 2:
        group = "strong"
    elif cat == 1 and pair_kind != "board":
        group = "pair"
    else:
        group = "air"
    draw = "fd_sd" if flush_draw and straight_draw else "fd" if flush_draw else "sd" if straight_draw else "none"
    return {
        "cat": cat,
        "pair_kind": pair_kind,
        "group": group,
        "draw": draw,
        "flush_draw": flush_draw,
        "straight_draw": straight_draw,
    }


def _pos(seat, button):
    return POS[(seat - button) % 6]


def _put(stacks, bets, invested, state, seat, to):
    amt = int(to) - bets[seat]
    if amt < 0 or amt > stacks[seat]:
        raise RuntimeError(f"chip put seat={seat} to={to} bet={bets[seat]} stack={stacks[seat]}")
    stacks[seat] -= amt
    bets[seat] = int(to)
    invested[seat] += amt
    if stacks[seat] == 0:
        state[seat] = "allin"


def extract_job(path, job_id):
    with open(path) as f:
        replay = json.load(f)
    gui = GUI_PLAYER[job_id]
    events = replay["streams"]["public_events"]
    frame_state = {}
    for fr in replay["streams"]["public_frames"]:
        frame_state[fr["state"]["event_index"]] = fr["state"]

    stacks = [0] * 6
    bets = [0] * 6
    invested = [0] * 6
    state = ["in"] * 6
    board = []
    street = "preflop"
    button = 0
    holes = [None] * 6
    last_raise = BB
    raise_ok = [True] * 6
    actions = []
    decisions = []
    stats = Counter()
    hands = 0
    hole_ok = 0
    start_not_100 = 0

    def chip_snapshot(tag):
        return (list(stacks), list(bets), list(invested), list(state), list(board), street)

    for ev in events:
        kind = ev["event"]
        if kind == "hand_start":
            hands += 1
            button = ev["button"]
            mapping = ev["A"]
            holes = ev["holes"]
            if ev["start_stacks"] != [10000] * 6:
                start_not_100 += 1
            stacks = [10000] * 6
            bets = [0] * 6
            invested = [0] * 6
            state = ["in"] * 6
            board = []
            street = "preflop"
            last_raise = BB
            raise_ok = [True] * 6
            actions = []
            gui_seat = mapping.index(gui)
            if holes[gui_seat] and len(holes[gui_seat]) == 2:
                hole_ok += 1
            continue
        if kind == "blind":
            seat = ev["seat"]
            _put(stacks, bets, invested, state, seat, bets[seat] + ev["amount"])
            continue
        if kind == "deal":
            street = "preflop"
            last_raise = BB
            raise_ok = [True] * 6
            continue
        if kind == "street":
            street = ev["street"]
            board = list(ev["board"])
            bets = [0] * 6
            last_raise = BB
            raise_ok = [True] * 6
            continue
        if kind == "uncalled":
            seat = ev["seat"]
            amt = ev["amount"]
            stacks[seat] += amt
            invested[seat] -= amt
            if bets[seat] >= amt:
                bets[seat] -= amt
            continue
        if kind != "act":
            continue

        seat = ev["seat"]
        pre = frame_state[ev["i"] - 1]
        # Frame is ground truth for chips. Simulator must match it.
        sim_ok = (
            pre["stacks"] == stacks
            and pre["bets"] == bets
            and pre["invested"] == invested
            and pre["state"] == state
            and pre["board"] == board
            and pre["street"] == street
            and pre["to_act"] == seat
        )
        if not sim_ok:
            stats["frame_mismatch"] += 1
            if stats["frame_mismatch"] <= 3:
                stats["mismatch_example"] = {
                    "hand": ev["hand"],
                    "i": ev["i"],
                    "frame_bets": pre["bets"],
                    "sim_bets": list(bets),
                    "frame_inv": pre["invested"],
                    "sim_inv": list(invested),
                    "frame_stacks": pre["stacks"],
                    "sim_stacks": list(stacks),
                    "frame_state": pre["state"],
                    "sim_state": list(state),
                    "frame_street": pre["street"],
                    "sim_street": street,
                    "to_act": pre["to_act"],
                    "seat": seat,
                }
        else:
            stats["frame_match"] += 1

        curbet = max(bets)
        to_call = min(max(0, curbet - bets[seat]), stacks[seat])
        max_to = bets[seat] + stacks[seat]
        others_in = sum(1 for q in range(6) if q != seat and state[q] == "in")
        full_min = curbet + last_raise
        can_raise = raise_ok[seat] and others_in >= 1 and stacks[seat] > to_call and max_to >= full_min
        min_to = min(full_min, max_to)
        sized_ok = can_raise and min_to <= max_to - 1
        legal = ["fold", "call"] if to_call > 0 else ["check"]
        if sized_ok:
            legal.append("raise" if curbet > 0 else "bet")
        if stacks[seat] > 0:
            legal.append("allin")
        action = ev["action"]
        all_in = bool(ev["all_in"])
        legal_ok = False
        if action == "fold":
            legal_ok = "fold" in legal
        elif action == "check":
            legal_ok = "check" in legal
        elif action == "call":
            legal_ok = "call" in legal
        elif action in ("bet", "raise"):
            if all_in and ev["to"] == max_to and "allin" in legal:
                legal_ok = True
            elif action in legal and min_to <= ev["to"] <= max_to - 1:
                legal_ok = True
        if legal_ok:
            stats["legal_label"] += 1
        else:
            stats["illegal_label"] += 1

        player = ev["player"]
        if player == gui:
            if ev.get("auto"):
                stats["gui_auto"] += 1
            n_active = sum(1 for q in range(6) if state[q] != "folded")
            pf = [a for a in actions if a["street"] == "preflop"]
            n_raises = 0
            n_limps = 0
            for a in pf:
                if a["type"] in AGG:
                    n_raises += 1
                elif a["type"] == "call" and n_raises == 0:
                    n_limps += 1
            st_acts = [a for a in actions if a["street"] == street]
            n_street_bets = sum(1 for a in st_acts if a["type"] in AGG)
            last_agg = None
            for a in actions:
                if a["street"] == street:
                    break
                if a["type"] in AGG:
                    last_agg = a["seat"]
            has_initiative = last_agg == seat
            position = _pos(seat, button)
            if street != "preflop":
                if to_call > 0 and n_street_bets >= 2:
                    facing = "vs_raise"
                elif to_call > 0 and n_street_bets == 1:
                    facing = "vs_bet"
                elif to_call == 0 and not st_acts:
                    facing = "initiative_first" if has_initiative else "donk_first"
                elif to_call == 0:
                    facing = "checked_to"
                else:
                    facing = "other"
            else:
                facing = "preflop"
            cards = list(holes[seat])
            feat = made_features(cards, board) if street != "preflop" else {
                "cat": None, "pair_kind": "none", "group": "preflop", "draw": "none",
                "flush_draw": False, "straight_draw": False,
            }
            players = []
            for q in range(6):
                players.append({
                    "seat": q,
                    "stack": stacks[q],
                    "bet": bets[q],
                    "invested": invested[q],
                    "state": state[q],
                    "position": _pos(q, button),
                })
            view_actions = [
                {"seat": a["seat"], "street": a["street"], "type": a["type"], "to": a["to"]}
                for a in actions
            ]
            decisions.append({
                "job": job_id,
                "split": "holdout" if job_id in HOLDOUT else "train",
                "hand": ev["hand"],
                "gui_player": gui,
                "player": player,
                "seat": seat,
                "seat_eq_player": seat == player,
                "position": position,
                "street": street,
                "cards": cards,
                "board": list(board),
                "pot": sum(invested),
                "toCall": to_call,
                "minRaiseTo": min_to,
                "maxRaiseTo": max_to,
                "canRaise": bool(sized_ok),
                "legal": legal,
                "action": action,
                "to": ev["to"],
                "amount": ev["amount"],
                "all_in": all_in,
                "n_active": n_active,
                "hu": n_active == 2,
                "n_raises": n_raises,
                "n_limps": n_limps,
                "n_street_bets": n_street_bets,
                "has_initiative": has_initiative,
                "facing": facing,
                "hand169": hand169(cards),
                "group169": hand_group(hand169(cards)),
                "cat": feat["cat"],
                "pair_kind": feat["pair_kind"],
                "pgroup": feat["group"],
                "draw": feat["draw"],
                "me": {
                    "seat": seat,
                    "cards": cards,
                    "stack": stacks[seat],
                    "bet": bets[seat],
                    "invested": invested[seat],
                    "position": position,
                },
                "players": players,
                "actions": view_actions,
                "button": button,
                "level": {"sb": SB, "bb": BB},
                "startingStack": 10000,
            })

        # Apply the action to the simulator.
        if action == "fold":
            state[seat] = "folded"
        elif action == "check":
            pass
        elif action == "call":
            _put(stacks, bets, invested, state, seat, bets[seat] + to_call)
        elif action in AGG:
            if ev["to"] <= curbet:
                _put(stacks, bets, invested, state, seat, bets[seat] + to_call)
            else:
                size = ev["to"] - curbet
                _put(stacks, bets, invested, state, seat, ev["to"])
                if size >= last_raise:
                    last_raise = size
                    for o in range(6):
                        if o != seat:
                            raise_ok[o] = True
        else:
            stats["unknown_action"] += 1
        raise_ok[seat] = False
        actions.append({
            "seat": seat,
            "street": street,
            "type": action,
            "to": ev["to"] if action in AGG or action == "call" else bets[seat],
            "amount": ev["amount"],
        })
        if ev.get("auto"):
            stats["auto_any"] += 1
        if player == gui:
            stats["gui_acts"] += 1
        else:
            stats["other_acts"] += 1
        # Misattribution diagnostic: fixed physical seat == participant index.
        if seat == gui and player != gui:
            stats["seat_filter_false_positive"] += 1
        if player == gui and seat != gui:
            stats["seat_filter_false_negative"] += 1

    stats["hands"] = hands
    stats["hole_ok"] = hole_ok
    stats["start_not_100"] = start_not_100
    stats["decisions"] = len(decisions)
    return decisions, stats


def main():
    replay_dir = os.path.expanduser(os.environ.get(
        "GUI_REPLAY_DIR", "~/v11a_out/gui_mock1_manual/replays"))
    out_dir = os.path.expanduser(os.environ.get(
        "GUI_OUT_DIR", "~/v11a_out/gui_mock1_manual"))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "decisions.jsonl")
    summary = {}
    total = Counter()
    with open(out_path, "w") as out:
        for job_id in GUI_PLAYER:
            path = os.path.join(replay_dir, f"{job_id}.json")
            decisions, stats = extract_job(path, job_id)
            for d in decisions:
                out.write(json.dumps(d, separators=(",", ":")) + "\n")
            summary[job_id] = {
                "split": "holdout" if job_id in HOLDOUT else "train",
                "gui_player": GUI_PLAYER[job_id],
                "decisions": stats["decisions"],
                "hands": stats["hands"],
                "hole_ok": stats["hole_ok"],
                "frame_match": stats["frame_match"],
                "frame_mismatch": stats["frame_mismatch"],
                "legal_label": stats["legal_label"],
                "illegal_label": stats["illegal_label"],
                "gui_auto": stats["gui_auto"],
                "auto_any": stats["auto_any"],
                "start_not_100": stats["start_not_100"],
                "seat_filter_false_positive": stats["seat_filter_false_positive"],
                "seat_filter_false_negative": stats["seat_filter_false_negative"],
                "expected_holdout": EXPECTED_HOLDOUT_N.get(job_id),
            }
            if stats["mismatch_example"]:
                summary[job_id]["mismatch_example"] = stats["mismatch_example"]
            total.update({
                "decisions": stats["decisions"],
                "frame_match": stats["frame_match"],
                "frame_mismatch": stats["frame_mismatch"],
                "legal_label": stats["legal_label"],
                "illegal_label": stats["illegal_label"],
                "hands": stats["hands"],
                "hole_ok": stats["hole_ok"],
                "seat_fp": stats["seat_filter_false_positive"],
                "seat_fn": stats["seat_filter_false_negative"],
                "auto_any": stats["auto_any"],
                "start_not_100": stats["start_not_100"],
            })
            print(
                f"{job_id[:8]} {summary[job_id]['split']:7} n={stats['decisions']:4} "
                f"frame {stats['frame_match']}/{stats['frame_match']+stats['frame_mismatch']} "
                f"legal {stats['legal_label']}/{stats['legal_label']+stats['illegal_label']} "
                f"seatFP={stats['seat_filter_false_positive']} seatFN={stats['seat_filter_false_negative']}"
            )
    streets = Counter()
    with open(out_path) as f:
        for line in f:
            d = json.loads(line)
            streets[d["street"]] += 1
            streets["split:" + d["split"]] += 1
    summary["total"] = dict(total)
    summary["streets"] = dict(streets)
    sum_path = os.path.join(out_dir, "extract_summary.json")
    with open(sum_path, "w") as f:
        json.dump(summary, f, indent=2)
    print("TOTAL", dict(total))
    print("STREETS", dict(streets))
    print("wrote", out_path)


if __name__ == "__main__":
    main()
