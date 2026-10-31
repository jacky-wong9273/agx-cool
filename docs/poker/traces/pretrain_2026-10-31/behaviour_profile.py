"""Preflop/all-in profile of v10 candidates on the duplicate panels, with an EV split.

Replays the first N deals of the same duplicate panels as
../review_2026-10-31/offline_rescore.py (same seeds) and records, per
candidate hand:
  VPIP      any voluntary preflop chips (call facing a bet, raise, all-in)
  PFR       any preflop raise or all-in
  all-in    candidate shipped all-in on any street
  prem_fold QQ+ or AK folding on its first preflop decision
and splits the candidate's mbb into all-in hands and the rest.

Live reference (soft-watch n=435, MAIN v10): VPIP 24.8, PFR 24.4,
all-in per voluntary hand 24.9%, premium folds 0/2,640.

    POKER_V10=/tmp/pv10/poker/v10 python3 behaviour_profile.py 1000 behaviour_profile.json
"""
import json
import math
import random
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "review_2026-10-31"))
import offline_rescore as R  # noqa: E402
from actors import FrozenContinuousActor  # noqa: E402
from poker import ALLIN, CHECK_CALL, FOLD, RAISE, cs, new_deck  # noqa: E402
from tables import play_tables  # noqa: E402

KEEP = (
    "net3_h505000_mbb+96",
    "net3_h770000_mbb+92",
    "net2_h7755000_mbb+48",
    "latest_net0_h20000000",
    "latest_net1_h20000000",
    "latest_net2_h20000000",
    "latest_net3_h20000000",
    "latest_net4_h20000000",
    "latest_net5_h20000000",
)
COMMIT_LEFT = 100  # 1 BB or less behind after our action counts as committed
LIVE_REF = {"vpip": 24.8, "pfr": 24.4, "allin_per_vpip": 24.9, "premium_fold": 0.0}


def premium(cards):
    a, b = cards[0][0], cards[1][0]
    if a == b:
        return a in "QKA"
    return {a, b} == {"A", "K"}


def hole_cards(bits, n=6):
    deck = new_deck(random.Random(bits))
    return [(cs(deck.pop()), cs(deck.pop())) for _ in range(n)]


class Recorder:
    """Wraps the candidate actor and logs its decisions keyed by (button, hole cards)."""

    def __init__(self, inner):
        self.inner = inner
        self.log = {}

    def act(self, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
        out = self.inner.act(feats, masks, views, temp, eps, greedy, collect_logp, h)
        for v, d in zip(views, out):
            me = v.get("me") or {}
            key = (int(v["button"]), tuple(me.get("cards") or []))
            cls, to_call = int(d["cls"]), int(v.get("toCall") or 0)
            stack, bet = int(me.get("stack") or 0), int(me.get("bet") or 0)
            if cls == ALLIN:
                left = 0
            elif cls == RAISE:
                left = stack - (int(d["to"]) - bet)
            elif cls == CHECK_CALL:
                left = stack - min(stack, to_call)
            else:
                left = stack
            self.log.setdefault(key, []).append((v.get("street") or "preflop", cls, to_call, left <= COMMIT_LEFT))
        return out


def chunks(deals, max_tables=96):
    """Groups whole deals (6 rotations each) so no two tables share a recorder key."""
    cur_s, cur_m, seen = [], [], set()
    for button, bits, opps in deals:
        hole = hole_cards(bits)
        rows = []
        for rot in range(6):
            slots = [("frozen", o) for o in opps]
            slots.insert(rot, ("frozen", "CAND"))
            rows.append((slots, (button, bits, rot, (button % 6, hole[rot]))))
        keys = {m[3] for _, m in rows}
        if cur_s and (len(cur_s) + 6 > max_tables or keys & seen):
            yield cur_s, cur_m
            cur_s, cur_m, seen = [], [], set()
        cur_s += [s for s, _ in rows]
        cur_m += [m for _, m in rows]
        seen |= keys
    if cur_s:
        yield cur_s, cur_m


def run(pop, rec, deals):
    hands = []
    for sub, mt in chunks(deals):
        rec.log = {}
        res = play_tables(pop, sub, R.FixedRng([(b, g) for b, g, _, _ in mt]), 1.0, 0.0, True, False)
        keys = [k for _, _, _, k in mt]
        unknown = set(rec.log) - set(keys)
        if unknown:
            raise RuntimeError(f"recorder saw {len(unknown)} hands not in this chunk")
        for d, (_, _, rot, key) in zip(res["deltas"], mt):
            dec = rec.log.get(key, [])
            pf = [(cls, tc) for st, cls, tc, _ in dec if st == "preflop"]
            hands.append((
                float(d[rot]) * 10.0,
                any(cls in (RAISE, ALLIN) or (cls == CHECK_CALL and tc > 0) for cls, tc in pf),
                any(cls in (RAISE, ALLIN) for cls, _ in pf),
                any(cls == ALLIN for _, cls, _, _ in dec),
                any(c for _, _, _, c in dec),
                premium(key[1]),
                premium(key[1]) and bool(pf) and pf[0][0] == FOLD,
                any(c for st, _, _, c in dec if st == "preflop"),
            ))
    return np.array(hands, dtype=float)


def summarize(h):
    mbb, vpip, pfr, allin_cls, commit, prem, pfold, pf_commit = (h[:, i] for i in range(8))
    per_deal = mbb.reshape(-1, 6).mean(1)
    se = lambda x: float(x.std(ddof=1) / math.sqrt(len(x)))  # noqa: E731
    commit_mbb = (mbb * commit).reshape(-1, 6).mean(1)
    rest_mbb = (mbb * (1 - commit)).reshape(-1, 6).mean(1)
    big = np.abs(mbb) >= 50000
    return {
        "hands": int(len(mbb)),
        "mbb": round(float(per_deal.mean()), 1),
        "se_dup": round(se(per_deal), 1),
        "vpip_pct": round(100 * vpip.mean(), 2),
        "pfr_pct": round(100 * pfr.mean(), 2),
        "allin_class_hands_pct": round(100 * allin_cls.mean(), 2),
        "committed_hands_pct": round(100 * commit.mean(), 2),
        "committed_per_vpip_pct": round(100 * commit.sum() / max(1.0, vpip.sum()), 2),
        "preflop_committed_per_vpip_pct": round(100 * pf_commit.sum() / max(1.0, vpip.sum()), 2),
        "premium_hands": int(prem.sum()),
        "premium_first_action_folds": int(pfold.sum()),
        "mbb_from_committed_hands": round(float(commit_mbb.mean()), 1),
        "mbb_from_committed_hands_se": round(se(commit_mbb), 1),
        "mbb_from_other_hands": round(float(rest_mbb.mean()), 1),
        "mbb_from_other_hands_se": round(se(rest_mbb), 1),
        "mbb_per_committed_hand": round(float(mbb[commit > 0].mean()), 1) if commit.any() else None,
        "abs5k_chip_hands_pct": round(100 * big.mean(), 2),
        "mbb_from_abs5k_hands": round(float((mbb * big).reshape(-1, 6).mean(1).mean()), 1),
    }


def main():
    n_deals = int(sys.argv[1])
    out_path = Path(sys.argv[2])
    pop = R.build_pop()
    panels = {p: R.make_deals(p, 3000, seed)[:n_deals] for p, seed in (("h1v7x5", 91020001), ("mixed5", 91020002))}
    out = {"deals_per_panel": n_deals, "live_reference_softwatch_n435": LIVE_REF, "candidates": {}}
    for name, spec in R.candidates():
        if name not in KEEP:
            continue
        rec = Recorder(FrozenContinuousActor(R.load_cand(spec), name))
        pop.put("frozen", "CAND", rec)
        row = {}
        t0 = time.time()
        for panel, deals in panels.items():
            row[panel] = summarize(run(pop, rec, deals))
        out["candidates"][name] = row
        out_path.write_text(json.dumps(out, indent=1))
        m, h = row["mixed5"], row["h1v7x5"]
        print(name, f"{time.time() - t0:.0f}s", "mixed5 vpip/pfr/commit%", m["vpip_pct"], m["pfr_pct"], m["committed_per_vpip_pct"],
              "| h1v7 commit/other", h["mbb_from_committed_hands"], h["mbb_from_other_hands"],
              "| mixed5 commit/other", m["mbb_from_committed_hands"], m["mbb_from_other_hands"], flush=True)


if __name__ == "__main__":
    main()
