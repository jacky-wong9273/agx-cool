"""H0 harness: B6 smoke, duplicate panels, scorer, calibration. PLAN_v11_A_hybrid.md §5.1.

Engine: poker/v10/poker.py. Opponents by exact bytes (bots.py). Every actor
is deterministic, so a deal replayed with a different candidate differs
only by the candidate.

Deals (port of the retired poker/v11/panel_eval.py `make_deals`, code only):
r = Random(seed); per deal button = r.randrange(6), bits = r.getrandbits(48),
opponents = 5 copies, or r.sample(pool, 5) for mixed5. Each deal is played 6
times with the candidate inserted at seat `rot` (0..5); a hand is
play_hand(6, button, Random(bits)). Units: platform mbb/hand = chips x 10.

B6 smoke uses #104's derivation, which `calibrate` reproduces exactly with
the live v10 bytes (seed 9102: -28,866 chips, 117 zero hands, 6 <= -5,000,
2 >= +5,000, 63 raises 271..9,927): one Random(seed) stream, per hand
button = randrange(6) then bits = getrandbits(48), hero seat = hand mod 6,
5 x H1-v7 elsewhere. The reference plays the same hands; pairing is per hand.

War counters are UNVERIFIED: the soft-watch tool that defines them is not
in git. Definitions used here: abs5k = |hero chips| >= 5,000 (panel_eval
BIG_MBB), huge10 = |hero chips| >= 10,000, allin_our = hero all-in at any
point, war2 = two or more players all-in in the hand.

C1p: the Plan A policy menu has seven classes. raise_x (RX) is cur + 2*span
on both streets and has no SPR gate. C1 stays the six-class snap
(extra_2x false); C1x is the seven-class snap. G1 bars are unchanged
(VPIP and PFR in 15.8–34.2, PF-fold below 85, illegal 0, premium folds 0).
A fitted 7-class file outside weights/ is loaded as planA_file:<path>
(parse only, no manifest write, no pad). Fail G1, then do not start G2.

    python3 h0.py smoke --cand planA_js:w0_identity.json
    python3 h0.py panels --cand planA_js:w0_identity.json --deals 3000
    python3 h0.py calibrate
"""
import argparse
import json
import math
import os
import random
import statistics
import sys
import time

import bootstrap
import poker
import rules
from poker import ALLIN, CHECK_CALL, FOLD, RAISE

Z90 = 1.645
STACK = 10000
COMMIT_LEFT = 100
B6_SEEDS = (9102, 9112, 9122, 9132, 9142)
MIXED_POOL = ("h1v7", "esc3", "esc4", "esc5", "v8", "v9")
BASE_POOL = ("base_cs", "base_tag", "base_mixed")
MAIN_PANELS = ("h1v7x5", "v8x5", "v9x5", "v10x5", "esc5x5", "mixed5", "base5")
WAR_DEFS = {"abs5k": "|hero chips| >= 5000", "huge10": "|hero chips| >= 10000",
            "allin_our": "hero all-in at any point in the hand", "war2": ">= 2 players all-in in the hand",
            "status": "UNVERIFIED: the soft-watch tool defining these is not in git"}


def to_engine(view, mask, act):
    """Platform {type,to} -> (class, raise_to) or None (same rule as actors.action_to_engine)."""
    if not isinstance(act, dict):
        return None
    t = act.get("type")
    legal = view.get("legal") or []
    if t == "fold":
        if mask[FOLD] and "fold" in legal:
            return (FOLD, None)
    elif t == "check":
        if mask[CHECK_CALL] and "check" in legal and (view.get("toCall") or 0) == 0:
            return (CHECK_CALL, None)
    elif t == "call":
        if mask[CHECK_CALL] and "call" in legal:
            return (CHECK_CALL, None)
    elif t == "allin":
        if mask[ALLIN] and ("allin" in legal or int(view["me"].get("stack") or 0) > 0):
            return (ALLIN, None)
    elif t in ("raise", "bet"):
        if mask[RAISE] and t in legal:
            to = act.get("to")
            if isinstance(to, bool) or not isinstance(to, (int, float)) or to != int(to):
                return None
            to = int(to)
            if int(view["minRaiseTo"]) <= to <= int(view["maxRaiseTo"]) - 1:
                return (RAISE, to)
    return None


def _left(view, cls, to):
    me = view["me"]
    stack, bet, tc = int(me["stack"]), int(me["bet"]), int(view["toCall"])
    if cls == ALLIN:
        return 0
    if cls == RAISE:
        return stack - (int(to) - bet)
    if cls == CHECK_CALL:
        return stack - min(stack, tc)
    return stack


def premium(cards):
    return rules.premium_code({"me": {"cards": cards}}) is not None


def play(bots, button, bits, hero=None, trace=False):
    """One hand. Returns (deltas, hero decision records, faults per seat, all-in seats)."""
    g = poker.play_hand(6, button, random.Random(bits))
    faults = [0] * 6
    allin = set()
    recs = []
    try:
        req = next(g)
        while True:
            seat, view, mask = req
            bot = bots[seat]
            why = None
            if trace and seat == hero:
                a, why = bot.explain(view)
            else:
                a = bot.act(view)
            m = to_engine(view, mask, a)
            fault = m is None
            if fault:
                faults[seat] += 1
                m = (CHECK_CALL, None) if int(view["toCall"]) == 0 else (FOLD, None)
            left = _left(view, m[0], m[1])
            if left == 0:
                allin.add(seat)
            if seat == hero:
                tc, pot = int(view["toCall"]), int(view["pot"])
                cur = int(view["me"]["bet"]) + tc
                to = m[1] if m[0] == RAISE else (int(view["maxRaiseTo"]) if m[0] == ALLIN else None)
                recs.append({
                    "street": view.get("street") or "preflop", "cls": m[0], "to": to, "toCall": tc, "pot": pot,
                    "left": left, "fault": fault, "spr": rules.spr_eff(view), "cards": list(view["me"]["cards"]),
                    "pot_frac": ((to - cur) / float(pot + tc)) if to is not None and (pot + tc) > 0 else None,
                    "cap": m[0] == RAISE and m[1] == int(view["maxRaiseTo"]) - 1,
                    "floor": rules.floor_scope(view), "why": why,
                })
            req = g.send(m)
    except StopIteration as e:
        return e.value, recs, faults, allin


def hand_row(delta, recs, allin, hero, cards):
    pf = [r for r in recs if r["street"] == "preflop"]
    vol = lambda r: r["cls"] in (RAISE, ALLIN) or (r["cls"] == CHECK_CALL and r["toCall"] > 0)
    prem = premium(cards)
    code = rules.premium_code({"me": {"cards": cards}})
    return {
        "chips": int(delta), "mbb": float(delta) * 10.0,
        "vpip": any(vol(r) for r in pf), "pfr": any(r["cls"] in (RAISE, ALLIN) for r in pf),
        "pf_decision": bool(pf), "pf_first_fold": bool(pf) and pf[0]["cls"] == FOLD,
        "premium": prem, "premium_first_fold": prem and bool(pf) and pf[0]["cls"] == FOLD,
        "premium_any_pf_fold": prem and any(r["cls"] == FOLD for r in pf),
        "aakk_pf_fold": code in ("AA", "KK") and any(r["cls"] == FOLD for r in pf),
        "floor_fold": any(r["floor"] and r["cls"] == FOLD for r in recs),
        "allin_class": any(r["cls"] == ALLIN for r in recs),
        "commit": any(r["left"] <= COMMIT_LEFT for r in recs),
        "faults": sum(1 for r in recs if r["fault"]),
        "abs5k": abs(delta) >= 5000, "huge10": abs(delta) >= 10000,
        "allin_our": hero in allin, "war2": len(allin) >= 2,
        "raises": [(r["street"], r["to"], r["pot_frac"], r["spr"], r["cap"], r["cls"]) for r in recs
                   if r["cls"] in (RAISE, ALLIN)],
        "paths": [((r["why"] or {}).get("path")) for r in recs if r["why"] is not None],
    }


def make_deals(panel, n, seed):
    r = random.Random(seed)
    deals = []
    for _ in range(n):
        button = r.randrange(6)
        bits = r.getrandbits(48)
        if panel == "mixed5":
            opps = r.sample(list(MIXED_POOL), 5)
        elif panel == "base5":
            opps = [BASE_POOL[r.randrange(len(BASE_POOL))] for _ in range(5)]
        else:
            opps = [panel[:-2]] * 5
        deals.append((button, bits, opps))
    return deals


def hole_cards(bits):
    deck = poker.new_deck(random.Random(bits))
    return [[poker.cs(deck.pop()), poker.cs(deck.pop())] for _ in range(6)]


def run_deals(cand, opp_bots, deals, trace=False):
    """Per-hand rows (deal-major, rotation 0..5) for `cand`."""
    rows = []
    for button, bits, opps in deals:
        hole = hole_cards(bits)
        for rot in range(6):
            seats = [opp_bots[o] for o in opps]
            seats.insert(rot, cand)
            delta, recs, faults, allin = play(seats, button, bits, hero=rot, trace=trace)
            row = hand_row(delta[rot], recs, allin, rot, hole[rot])
            row["opp_faults"] = sum(faults) - faults[rot]
            rows.append(row)
    return rows


def _se(x):
    return statistics.stdev(x) / math.sqrt(len(x)) if len(x) > 1 else float("nan")


def per_deal(rows, group=6):
    return [sum(r["mbb"] for r in rows[i:i + group]) / float(group) for i in range(0, len(rows), group)]


def _q(xs, q):
    if not xs:
        return None
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1) + 0.5))]


def behaviour(rows, group=6):
    n = len(rows)
    pd = per_deal(rows, group) if n % group == 0 else [r["mbb"] for r in rows]
    pf_dec = sum(r["pf_decision"] for r in rows)
    raises = [x for r in rows for x in r["raises"]]
    sized = [x for x in raises if x[5] == RAISE]
    pre = [x for x in sized if x[0] == "preflop"]
    post = [x for x in sized if x[0] != "preflop"]
    hi_spr = lambda x: x[3] is not None and x[3] > 3.0
    paths = {}
    for r in rows:
        for p in r.get("paths", ()):
            paths[p] = paths.get(p, 0) + 1
    vpip = sum(r["vpip"] for r in rows)
    return {
        "hands": n, "chips": sum(r["chips"] for r in rows), "mbb": sum(r["mbb"] for r in rows) / max(1, n),
        "se_deal": _se(pd), "faults": sum(r["faults"] for r in rows),
        "opp_faults": sum(r.get("opp_faults", 0) for r in rows),
        "vpip_pct": 100.0 * vpip / max(1, n), "pfr_pct": 100.0 * sum(r["pfr"] for r in rows) / max(1, n),
        "pf_fold_pct": 100.0 * sum(r["pf_first_fold"] for r in rows) / max(1, pf_dec),
        "committed_per_vpip_pct": 100.0 * sum(r["commit"] for r in rows) / max(1, vpip),
        "premium_hands": sum(r["premium"] for r in rows),
        "premium_first_action_folds": sum(r["premium_first_fold"] for r in rows),
        "premium_any_preflop_folds": sum(r["premium_any_pf_fold"] for r in rows),
        "aakk_preflop_folds": sum(r["aakk_pf_fold"] for r in rows),
        "floor_scope_folds": sum(r["floor_fold"] for r in rows),
        "zero_chip_hands": sum(1 for r in rows if r["chips"] == 0),
        "le_minus5000": sum(1 for r in rows if r["chips"] <= -5000),
        "ge_plus5000": sum(1 for r in rows if r["chips"] >= 5000),
        "war": {k: sum(r[k] for r in rows) for k in ("abs5k", "huge10", "allin_our", "war2")},
        "raises": len(sized), "allins": len(raises) - len(sized),
        "allin_spr_gt3": sum(1 for x in raises if x[5] == ALLIN and hi_spr(x)),
        "raise_to_min": min((x[1] for x in sized), default=None),
        "raise_to_max": max((x[1] for x in sized), default=None),
        "raise_pot_frac_p50": _q([x[2] for x in sized if x[2] is not None], 0.5),
        "preflop_raises_pot_frac_gt1_spr_gt3": sum(1 for x in pre if hi_spr(x) and x[2] is not None and x[2] > 1.0),
        "preflop_raises_pot_frac_gt2_spr_gt3": sum(1 for x in pre if hi_spr(x) and x[2] is not None and x[2] > 2.0),
        "postflop_raises_pot_frac_gt1_spr_gt3": sum(1 for x in post if hi_spr(x) and x[2] is not None and x[2] > 1.0),
        "cap_raises": sum(1 for x in sized if x[4]),
        "cap_raises_spr_gt3": sum(1 for x in sized if x[4] and hi_spr(x)),
        "paths": paths,
    }


def paired(cand_rows, ref_rows, group=6):
    c, r = per_deal(cand_rows, group), per_deal(ref_rows, group)
    if len(c) != len(r):
        raise ValueError("paired panels must use the same deals")
    d = [a - b for a, b in zip(c, r)]
    m, se = sum(d) / len(d), _se(d)
    return {"mbb": m, "se": se, "lcb90": m - Z90 * se, "deals": len(d),
            "abs": sum(c) / len(c), "ref_abs": sum(r) / len(r)}


def composite(rows):
    n = len(rows)
    m = sum(x["mbb"] for x in rows) / n
    se = math.sqrt(sum(x["se"] ** 2 for x in rows)) / n
    return {"mbb": m, "se": se, "lcb90": m - Z90 * se, "panels": n}


class Registry:
    """Lazily builds opponent and candidate bots; one node bridge for all JS."""

    def __init__(self):
        import bots as B
        self.B = B
        self.bridge = None
        self.cache = {}

    def _bridge(self):
        if self.bridge is None:
            self.bridge = self.B.Bridge()
        return self.bridge

    def get(self, spec):
        if spec in self.cache:
            return self.cache[spec]
        B = self.B
        if spec in B.PY_RULES:
            bot = B.py_rule_bot(spec)
        elif spec in B.BYTES:
            bot = B.js_bot(self._bridge(), spec)
        elif spec.startswith("planA_js:"):
            name = spec.split(":", 1)[1]
            import export_planA
            src, meta = export_planA.build(name)
            export_planA.check(src)
            path = export_planA.write(src, os.path.join(export_planA.EXPORTS, "planA_%s.js" % meta["stage"]))
            bot = B.planA_js_bot(self._bridge(), path, spec)
        elif spec.startswith("planA_file:"):
            import export_planA
            src, meta = export_planA.build_external(spec[len("planA_file:"):])
            export_planA.check(src)
            path = export_planA.write(src, os.path.join(os.path.dirname(os.path.realpath(spec[len("planA_file:"):])),
                                                        "planA_%s.js" % meta["stage"]))
            bot = B.planA_js_bot(self._bridge(), path, spec)
        elif spec.startswith("planA_py:"):
            bot = B.planA_py_bot(spec.split(":", 1)[1], spec)
        elif spec.startswith("C0:"):
            bot = B.c0(self.get(spec[3:]))
        elif spec.startswith("C1:"):
            bot = B.c1(self.get(spec[3:]))
        elif spec.startswith("C1x:"):
            bot = B.c1(self.get(spec[4:]), extra_2x=True)
        else:
            raise SystemExit("unknown bot spec %r" % spec)
        self.cache[spec] = bot
        return bot

    def provenance(self):
        out = {}
        for k, b in self.cache.items():
            out[k] = {"sha256": b.sha256, "what": b.what}
        return out

    def close(self):
        if self.bridge is not None:
            self.bridge.close()


def opp_bots(reg, panel):
    ids = set(MIXED_POOL) if panel == "mixed5" else set(BASE_POOL) if panel == "base5" else {panel[:-2]}
    return {i: reg.get(i) for i in ids}


def b6_hands(seed, n=240):
    """#104's derivation (reproduced exactly by `calibrate`): one Random(seed) stream,
    per hand button = randrange(6) then bits = getrandbits(48); hero seat = hand index mod 6."""
    return _seq_deals(seed, n, lambda i: i % 6)


def run_b6(cand, h, seed, trace=False):
    rows = []
    for button, bits, hero in b6_hands(seed):
        seats = [h] * 6
        seats[hero] = cand
        delta, recs, faults, allin = play(seats, button, bits, hero=hero, trace=trace)
        row = hand_row(delta[hero], recs, allin, hero, hole_cards(bits)[hero])
        row["opp_faults"] = sum(faults) - faults[hero]
        rows.append(row)
    return rows


def smoke(reg, cand_spec, ref_spec="v10", seeds=B6_SEEDS, trace=False):
    """G1 B6: 240 hands per seed vs 5 x H1-v7, one rotating seat (#104 derivation).
    The reference plays the same hands in the same seats; pairing is per hand."""
    cand, ref = reg.get(cand_spec), (reg.get(ref_spec) if ref_spec else None)
    h = reg.get("h1v7")
    out = {"cand": cand_spec, "ref": ref_spec, "seeds": {}, "war_defs": WAR_DEFS,
           "deals": "seq_mod6 (#104): Random(seed); per hand randrange(6), getrandbits(48); hero = i % 6"}
    allc, allr = [], []
    for s in seeds:
        rc = run_b6(cand, h, s, trace=trace)
        allc += rc
        out["seeds"][str(s)] = {"cand": behaviour(rc, group=1)}
        if ref is not None:
            rr = run_b6(ref, h, s)
            allr += rr
            out["seeds"][str(s)]["ref"] = behaviour(rr, group=1)
            out["seeds"][str(s)]["paired"] = paired(rc, rr, group=1)
    out["all"] = {"cand": behaviour(allc, group=1)}
    if allr:
        out["all"]["ref"] = behaviour(allr, group=1)
        out["all"]["paired"] = paired(allc, allr, group=1)
    return out


def g1_verdict(sm, c2=None):
    """G1 B6 PASS rules (§5.4). `c2` is the C2 (W0) smoke on the same deals for the paired mirror check."""
    b = sm["all"]["cand"]
    checks = {
        "illegal_0": b["faults"] == 0,
        "premium_folds_0": b["premium_first_action_folds"] == 0 and b["floor_scope_folds"] == 0,
        "vpip_in_15.8_34.2": 15.8 <= b["vpip_pct"] <= 34.2,
        "pfr_in_15.8_34.2": 15.8 <= b["pfr_pct"] <= 34.2,
        "pf_fold_below_85": b["pf_fold_pct"] < 85.0,
    }
    if c2 is not None:
        checks["paired_vs_C2_ge_minus_1se"] = c2["mbb"] >= -c2["se"]
    return {"checks": checks, "pass": all(checks.values())}


def panels(reg, cand_spec, ref_spec="v10", n_deals=3000, seed=7700, names=MAIN_PANELS, trace=False):
    cand, ref = reg.get(cand_spec), reg.get(ref_spec)
    out = {"cand": cand_spec, "ref": ref_spec, "n_deals": n_deals, "seed": seed, "panels": {}, "war_defs": WAR_DEFS}
    rows = []
    for i, p in enumerate(names):
        deals = make_deals(p, n_deals, seed + 1000 * i)
        opps = opp_bots(reg, p)
        rc = run_deals(cand, opps, deals, trace=trace)
        rr = run_deals(ref, opps, deals)
        pr = paired(rc, rr)
        rows.append(pr)
        out["panels"][p] = {"seed": seed + 1000 * i, "cand": behaviour(rc), "ref": behaviour(rr), "paired": pr}
    out["composite"] = composite(rows)
    return out


def panel_rows(reg, spec, n_deals, seed, names=MAIN_PANELS):
    """Per-hand rows for one bot on every panel (same deals for every bot given the same seed)."""
    bot = reg.get(spec)
    out = {"bot": spec, "n_deals": n_deals, "seed": seed, "panels": {}}
    for i, p in enumerate(names):
        s = seed + 1000 * i
        rows = run_deals(bot, opp_bots(reg, p), make_deals(p, n_deals, s))
        for r in rows:
            r.pop("paths", None)
        out["panels"][p] = {"seed": s, "rows": rows}
    return out


def merge(cand, ref):
    if (cand["n_deals"], cand["seed"]) != (ref["n_deals"], ref["seed"]):
        raise SystemExit("candidate and reference rows use different deals")
    out = {"cand": cand["bot"], "ref": ref["bot"], "n_deals": cand["n_deals"], "seed": cand["seed"], "panels": {},
           "war_defs": WAR_DEFS}
    rows = []
    for p, c in cand["panels"].items():
        r = ref["panels"][p]
        pr = paired(c["rows"], r["rows"])
        rows.append(pr)
        out["panels"][p] = {"seed": c["seed"], "cand": behaviour(c["rows"]), "ref": behaviour(r["rows"]), "paired": pr}
    out["composite"] = composite(rows)
    out["g2"] = g2_verdict(out)
    return out


def _hand_class(r):
    if r["allin_class"]:
        return "allin"
    if any(st == "preflop" and pf is not None and pf > 1.0 and (spr is None or spr > rules.JAM_SPR_MAX)
           for st, _to, pf, spr, _cap, _c in r["raises"]):
        return "preflop_gt_pot_spr_gt3"
    if any(pf is not None and pf > 1.0 and (spr is None or spr > rules.JAM_SPR_MAX)
           for _st, _to, pf, spr, _cap, _c in r["raises"]):
        return "postflop_gt_pot_spr_gt3"
    if r["raises"]:
        return "other_raise"
    return "no_raise"


def attribute(cand, ref):
    """Split each panel's paired mbb/hand by what the REFERENCE did in that hand (same deal, same seat).

    Contributions are sum(cand - ref) / hands, so per panel they add up to the paired mean.
    """
    if (cand["n_deals"], cand["seed"]) != (ref["n_deals"], ref["seed"]):
        raise SystemExit("candidate and reference rows use different deals")
    out = {"cand": cand["bot"], "ref": ref["bot"], "n_deals": cand["n_deals"], "seed": cand["seed"],
           "by": "reference hand class", "panels": {}}
    for p, c in cand["panels"].items():
        rr, cr = ref["panels"][p]["rows"], c["rows"]
        n = len(rr)
        cls = {}
        for a, b in zip(cr, rr):
            k = _hand_class(b)
            e = cls.setdefault(k, {"hands": 0, "contrib_mbb": 0.0, "cand_allin": 0})
            e["hands"] += 1
            e["contrib_mbb"] += (a["mbb"] - b["mbb"]) / n
            e["cand_allin"] += int(a["allin_class"])
        tot = sum(e["contrib_mbb"] for e in cls.values())
        assert abs(tot - paired(cr, rr)["mbb"]) < 1e-6
        out["panels"][p] = {"paired_mbb": tot, "classes": cls}
    return out


def g2_verdict(pn):
    p = pn["panels"]
    checks = {
        "composite_lcb90_gt_0": pn["composite"]["lcb90"] > 0,
        "no_panel_below_minus_2se": all(v["paired"]["mbb"] >= -2 * v["paired"]["se"] for v in p.values()),
        "esc5x5_ge_minus_1se": ("esc5x5" in p) and p["esc5x5"]["paired"]["mbb"] >= -p["esc5x5"]["paired"]["se"],
        "premium_folds_0": all(v["cand"]["premium_first_action_folds"] == 0 for v in p.values()),
        "all_main_panels_present": all(k in p for k in MAIN_PANELS),
    }
    return {"checks": checks, "pass": all(checks.values()),
            "note": "fat_dom (core-job mean positive) needs live jobs; not computable offline"}


TARGET_104 = {"chips": -28866, "mbb": -1202.75, "zero_chip_hands": 117, "le_minus5000": 6, "ge_plus5000": 2,
              "raises": 63, "raise_to_min": 271, "raise_to_max": 9927}


def _seq_deals(seed, n, hero_of):
    r = random.Random(seed)
    out = []
    for h in range(n):
        out.append((r.randrange(6), r.getrandbits(48), hero_of(h)))
    return out


def calibrate_104(reg, cand_spec="v10", seed=9102):
    """Try plausible #104 deal derivations; report the fingerprint of each."""
    cand = reg.get(cand_spec)
    h = reg.get("h1v7")
    variants = {}
    deals = make_deals("h1v7x5", 40, seed)
    variants["panel_40x6"] = run_deals(cand, {"h1v7": h}, deals)
    for name, hero_of in (("seq_mod6_b6", lambda i: i % 6), ("seq_div40", lambda i: i // 40),
                          ("seq_seat0", lambda i: 0)):
        rows = []
        for button, bits, hero in _seq_deals(seed, 240, hero_of):
            seats = [h] * 6
            seats[hero] = cand
            delta, recs, faults, allin = play(seats, button, bits, hero=hero)
            rows.append(hand_row(delta[hero], recs, allin, hero, hole_cards(bits)[hero]))
        variants[name] = rows
    out = {"target": TARGET_104, "cand": cand_spec, "seed": seed, "variants": {}}
    for k, rows in variants.items():
        b = behaviour(rows, group=6 if k == "panel_40x6" else 1)
        fp = {x: b[x] for x in ("chips", "mbb", "zero_chip_hands", "le_minus5000", "ge_plus5000", "raises",
                                "raise_to_min", "raise_to_max", "premium_first_action_folds", "faults")}
        fp["matches_target"] = all(fp[x] == TARGET_104[x] for x in TARGET_104)
        out["variants"][k] = fp
    out["any_match"] = any(v["matches_target"] for v in out["variants"].values())
    return out


def calibrate_580(reg, cand_spec="v10", n_deals=3000, seed=91020001):
    """v10 on h1v7x5, seed 91020001, 3,000 deals. Torch-era reference: -580.1 (SE 132.1), VPIP 25.11."""
    cand = reg.get(cand_spec)
    rows = run_deals(cand, opp_bots(reg, "h1v7x5"), make_deals("h1v7x5", n_deals, seed))
    b = behaviour(rows)
    return {"target": {"mbb": -580.1, "se": 132.1, "vpip_pct": 25.11, "committed_per_vpip_pct": 11.19,
                       "premium_first_action_folds": 0, "hands": 18000,
                       "source": "torch .pt v10 (net3_h505000) on the retired v11 panel; JS weights have 6 sig. digits"},
            "got": b, "n_deals": n_deals, "seed": seed}


def calibrate_self(reg, n_deals=200, seed=4242):
    """v10 against itself on v10x5: paired difference must be exactly 0."""
    v10 = reg.get("v10")
    deals = make_deals("v10x5", n_deals, seed)
    a = run_deals(v10, opp_bots(reg, "v10x5"), deals)
    b = run_deals(v10, opp_bots(reg, "v10x5"), deals)
    return {"paired": paired(a, b), "abs": behaviour(a)["mbb"], "n_deals": n_deals, "seed": seed}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("smoke", "panels", "panelrows", "merge", "attribute", "calibrate", "calibrate580",
                                    "selfzero"))
    ap.add_argument("--rows", nargs=2, default=None, help="merge: candidate rows file, reference rows file")
    ap.add_argument("--cand", default="planA_js:w0_identity.json")
    ap.add_argument("--ref", default="v10")
    ap.add_argument("--deals", type=int, default=3000)
    ap.add_argument("--seed", type=int, default=7700)
    ap.add_argument("--panels", default=",".join(MAIN_PANELS))
    ap.add_argument("--trace", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    reg = Registry()
    t0 = time.time()
    try:
        if a.cmd == "smoke":
            res = smoke(reg, a.cand, a.ref, trace=a.trace)
            res["g1"] = g1_verdict(res)
        elif a.cmd == "panels":
            res = panels(reg, a.cand, a.ref, a.deals, a.seed, tuple(a.panels.split(",")), trace=a.trace)
            res["g2"] = g2_verdict(res)
        elif a.cmd == "panelrows":
            res = panel_rows(reg, a.cand, a.deals, a.seed, tuple(a.panels.split(",")))
        elif a.cmd in ("merge", "attribute"):
            import gzip
            docs = []
            for p in a.rows:
                with (gzip.open(p, "rt") if p.endswith(".gz") else open(p)) as fh:
                    docs.append(json.load(fh))
            res = merge(*docs) if a.cmd == "merge" else attribute(*docs)
        elif a.cmd == "calibrate":
            res = calibrate_104(reg)
        elif a.cmd == "calibrate580":
            res = calibrate_580(reg, n_deals=a.deals)
        else:
            res = calibrate_self(reg)
        res["bots"] = reg.provenance()
        res["seconds"] = round(time.time() - t0, 1)
    finally:
        reg.close()
    txt = json.dumps(res, indent=None if a.cmd == "panelrows" else 1, sort_keys=True, default=str)
    if a.out:
        if a.out.endswith(".gz"):
            import gzip
            with gzip.GzipFile(a.out, "wb", mtime=0) as fh:
                fh.write((txt + "\n").encode())
        else:
            with open(a.out, "w") as fh:
                fh.write(txt + "\n")
    print(txt if not a.out else json.dumps({"out": a.out, "seconds": res["seconds"]}))
    return res


if __name__ == "__main__":
    sys.exit(0 if main() is not None else 1)
