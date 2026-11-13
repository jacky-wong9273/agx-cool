"""Fit GUI-MOCK-1 frequency tables on the 16 train jobs only.

Reads decisions.jsonl produced by extract.py. Holdout rows are ignored.
Writes tables.js (var GUI_TABLES) next to this file.
"""

from __future__ import annotations

import json
import os
from collections import Counter, defaultdict

OUT_JS = os.path.join(os.path.dirname(__file__), "tables.js")

POSITIONS = ["UTG", "HJ", "CO", "BTN", "SB", "BB"]
# Tie-break target when a seat has no unique modal 3-bet size.
# SB is the 10bb size the traces concentrate on. Other seats concentrate near 8.5bb.
THREEBET_TARGET = {"UTG": 850, "HJ": 850, "CO": 850, "BTN": 850, "SB": 1000, "BB": 1000}


def blank():
    return {"n": 0, "fold": 0, "check": 0, "call": 0, "bet": 0, "raise": 0}


def add(bucket, key, action):
    cell = bucket.get(key)
    if cell is None:
        cell = blank()
        bucket[key] = cell
    cell["n"] += 1
    if action not in cell:
        raise SystemExit(f"unexpected action {action}")
    cell[action] += 1
    return cell


def spot_of(d):
    if d["street"] != "preflop":
        return d["facing"]
    if d["n_raises"] == 0 and d["position"] == "BB":
        return "bb_option"
    if d["n_raises"] == 0 and d["n_limps"] == 0:
        return "open"
    if d["n_raises"] == 0:
        return "vs_limp"
    if d["n_raises"] == 1:
        return "vs1"
    if d["n_raises"] == 2:
        return "vs3"
    return "vs4"


def modal_to(sizes, target):
    """Repeated size at this seat. A pile of one-off sizes is not a mode."""
    if not sizes:
        return target
    counts = Counter(sizes)
    top = max(counts.values())
    if top < 2:
        return int(target)
    best = None
    best_key = None
    for size, n in counts.items():
        if n != top:
            continue
        key = (n, -abs(size - target), -size)
        if best_key is None or key > best_key:
            best_key = key
            best = size
    return int(best)


def prune(bucket, min_n):
    return {k: v for k, v in bucket.items() if v["n"] >= min_n}


def main():
    path = os.path.expanduser(os.environ.get(
        "GUI_DECISIONS", "~/v11a_out/gui_mock1_manual/decisions.jsonl"))
    rows = []
    held = 0
    with open(path) as f:
        for line in f:
            d = json.loads(line)
            if d["split"] != "train":
                held += 1
                continue
            rows.append(d)
    if held == 0:
        raise SystemExit("refusing to fit: no holdout rows were skipped (file may be train-only or mislabeled)")

    open_h = defaultdict(dict)
    open_g = defaultdict(dict)
    open_s = {}
    rare_to = defaultdict(list)
    vs1_h = defaultdict(dict)
    vs1_g = defaultdict(dict)
    vs1_s = {}
    vs3_h = defaultdict(dict)
    vs3_g = defaultdict(dict)
    vs3_s = {}
    vs4_g = {}
    vs4_s = {}
    limp_h = defaultdict(dict)
    limp_g = defaultdict(dict)
    limp_s = {}
    bb = {}
    threebets = defaultdict(list)

    # Postflop aggregates. Keys are pipe-joined.
    post = {}

    def post_add(key, action):
        add(post, key, action)

    for d in rows:
        sp = spot_of(d)
        pos = d["position"]
        hand = d["hand169"]
        group = d["group169"]
        action = d["action"]
        if sp == "open":
            add(open_h[pos], hand, action)
            add(open_g[pos], group, action)
            add(open_s, pos, action)
            if action == "raise" and d["to"] not in (250, 300):
                rare_to[pos].append(int(d["to"]))
        elif sp == "vs_limp":
            add(limp_h[pos], hand, action)
            add(limp_g[pos], group, action)
            add(limp_s, pos, action)
        elif sp == "bb_option":
            add(bb, pos, action)
        elif sp == "vs1":
            add(vs1_h[pos], hand, action)
            add(vs1_g[pos], group, action)
            add(vs1_s, pos, action)
            if action == "raise":
                threebets[pos].append(int(d["to"]))
        elif sp == "vs3":
            add(vs3_h[pos], hand, action)
            add(vs3_g[pos], group, action)
            add(vs3_s, pos, action)
        elif sp == "vs4":
            add(vs4_g, group, action)
            add(vs4_s, pos, action)
        else:
            hu = "hu" if d["hu"] else "mw"
            facing = d["facing"]
            pg = d["pgroup"]
            draw = d["draw"]
            street = d["street"]
            post_add("|".join([street, hu, facing, pos, pg, draw]), action)
            post_add("|".join([street, hu, facing, pos, pg]), action)
            post_add("|".join([street, hu, facing, pg, draw]), action)
            post_add("|".join([street, hu, facing, pg]), action)
            post_add("|".join([street, hu, facing, pos]), action)
            post_add("|".join([street, hu, facing]), action)

    # SB flats are masked. Keep the raw count out of the shipped cell so the
    # table itself cannot sample a flat. Train count is zero; this is the lock.
    for hand, cell in vs1_h["SB"].items():
        cell["call"] = 0
    if "SB" in vs1_g:
        for cell in vs1_g["SB"].values():
            cell["call"] = 0
    if "SB" in vs1_s:
        vs1_s["SB"]["call"] = 0

    threebet_to = {}
    for pos in POSITIONS:
        threebet_to[pos] = modal_to(threebets[pos], THREEBET_TARGET[pos])

    tables = {
        "name": "GUI-MOCK-1",
        "train_decisions": len(rows),
        "holdout_rows_skipped": held,
        "threebet_to": threebet_to,
        "threebet_n": {pos: len(threebets[pos]) for pos in POSITIONS},
        "rare_open_to": {pos: sorted(set(rare_to[pos])) for pos in rare_to},
        "open": open_h,
        "open_group": open_g,
        "open_seat": open_s,
        "vs_limp": limp_h,
        "vs_limp_group": limp_g,
        "vs_limp_seat": limp_s,
        "bb_option": bb,
        "vs1": vs1_h,
        "vs1_group": vs1_g,
        "vs1_seat": vs1_s,
        "vs3": vs3_h,
        "vs3_group": vs3_g,
        "vs3_seat": vs3_s,
        "vs4_group": vs4_g,
        "vs4_seat": vs4_s,
        "post": post,
    }

    payload = json.dumps(tables, separators=(",", ":"), sort_keys=True)
    with open(OUT_JS, "w") as f:
        f.write("/* GUI-MOCK-1 frequency tables. Fit on the 16 train jobs only.\n")
        f.write("   Holdout jobs were not read. rare_open_to is documentation, not a size.\n")
        f.write("   SB vs-one-raise call counts are forced to 0. */\n")
        f.write("var GUI_TABLES = ")
        f.write(payload)
        f.write(";\n")
    print(f"train {len(rows)} skipped_holdout {held}")
    print("threebet_to", threebet_to)
    print("threebet_n", {p: len(threebets[p]) for p in POSITIONS})
    print("rare_open_to", {p: rare_to[p] for p in rare_to})
    print("post cells", len(post))
    print("wrote", OUT_JS, "bytes", os.path.getsize(OUT_JS))


if __name__ == "__main__":
    main()
