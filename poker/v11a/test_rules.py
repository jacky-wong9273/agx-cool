"""Unit gates U1-U6, U9 and the size-contract boundaries (PLAN_v11_A_hybrid.md §5.3).

    python3 test_rules.py            # quick (20,000 fuzz views)
    python3 test_rules.py --full     # U1 at 10^6 fuzz views
"""
import copy
import hashlib
import itertools
import json
import os
import random
import sys
import tempfile

import bootstrap
import h1v7
import poker
import residual
import rules
import teacher
from h0 import to_engine
from policy import PlanA
from poker import ALLIN, CHECK_CALL, FOLD, RAISE
from rules import CC, FOLD as K_FOLD, JAM, RL, RM, RS, RX

PINS = {
    "poker/runscript.js": "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
    "poker/v10/poker.py": "3b7be0aadcec7909ad6e3e4a7ab906caa2576a35aa5d9d7103f580b8b1b5dde4",
    "poker/v10/h1v7.py": "e4bd73d205f8b24a01ed9b3d0bb17dcb1d99f1dc91224aa0961bcb92c470fa4b",
    "poker/v10/reward_xform.py": "ef65366c7ece48767f69c6bca9d2070f1018be6d74901cd36f4013ff820a2584",
    "poker/v10/features.py": "734e65301a40c8a3ab12555add9654c18907c3c171ec6e633852719f34e1a2a9",
    "poker/v10/escalators.py": "a7f202c9c005276462ec55658e2844537cad99006fc15c337197f2fda9eb4c60",
    "poker/v10/spots.py": "d2cd9243c2cad53a207b02ca144ab8dc7d433d9220cf20da07801ab289e0a984",
    "poker/v11a/vendor/h1v7_f8cb1d2.js": "72dbc29446d32fcdffcca97c4c1db96dc636a9c6a6901914c202ec81a213457f",
}
POS6 = ("BTN", "SB", "BB", "UTG", "HJ", "CO")


def fuzz_views(n, seed=1, stacks_mode=True):
    """Engine views from hands where every seat plays a random legal action."""
    r = random.Random(seed)
    out = []
    while len(out) < n:
        seats = r.choice((6, 6, 6, 5, 4))
        stacks = None
        if stacks_mode and r.random() < 0.5:
            stacks = [r.choice((10000, 10000, r.randint(150, 10000), r.randint(150, 1500))) for _ in range(seats)]
        g = poker.play_hand(seats, r.randrange(seats), random.Random(r.getrandbits(48)), stacks=stacks)
        try:
            req = next(g)
            while True:
                seat, view, mask = req
                out.append(copy.deepcopy(view))
                legal = [c for c in range(4) if mask[c]]
                c = r.choice(legal)
                to = None
                if c == RAISE:
                    lo, hi = int(view["minRaiseTo"]), int(view["maxRaiseTo"]) - 1
                    to = r.choice((lo, hi, r.randint(lo, hi), min(hi, max(lo, int(view["pot"])))))
                req = g.send((c, to))
        except StopIteration:
            pass
    return out[:n]


def check_action(view, act, prov=None):
    """U1/U3/U4/U2 on one decision. Returns a list of violations."""
    bad = []
    mask = [("fold" in view["legal"]), True, bool(view["canRaise"]) and int(view["minRaiseTo"]) <= int(view["maxRaiseTo"]) - 1
            and any(x in view["legal"] for x in ("raise", "bet")), "allin" in view["legal"]]
    if to_engine(view, mask, act) is None:
        bad.append("U1 illegal %r" % (act,))
    if act.get("type") in ("raise", "bet"):
        totals, _ = rules.menu(view)
        if int(act["to"]) not in totals.values():
            bad.append("U3 off-menu %r totals=%r" % (act, totals))
    if act.get("type") == "allin" and not rules.jam_allowed_by_spr(view):
        bad.append("U4 allin at SPR %.3f" % rules.spr_eff(view))
    if act.get("type") == "fold" and rules.floor_scope(view):
        bad.append("U2 premium fold %r" % (view["me"]["cards"],))
    return bad


def export_check_views():
    """The 718-view set of poker/v10/cont_export.py check(): Random(5), 300 hands, keep a view with p = 0.3."""
    rng = random.Random(5)
    views = []
    for i in range(300):
        g = poker.play_hand(6, i % 6, rng)
        try:
            s, v, m = next(g)
            while True:
                if rng.random() < 0.3:
                    views.append(json.loads(json.dumps(v)))
                s, v, m = g.send(poker.sample_action(rng, v, m))
        except StopIteration:
            pass
    return views


def test_u1_export_check_set():
    views = export_check_views()
    assert len(views) == 718, len(views)
    pols = [PlanA(), PlanA(*residual.load_fixture(os.path.join(residual.WEIGHTS_DIR, "w1_draft.json")))]
    viol = []
    for v in views:
        for p in pols:
            a, prov = p.decide(v)
            if prov["path"].startswith("R6"):
                viol.append("R6 path on a valid view: %r" % prov)
            viol += check_action(v, a)
    assert not viol, viol[:5]
    return {"views": len(views), "policies": 2, "violations": 0}


def test_u1_u3_u4_fuzz(n=20000):
    pols = [PlanA(), PlanA(*residual.load_fixture(os.path.join(residual.WEIGHTS_DIR, "w1_draft.json")))]
    views = fuzz_views(n)
    viol = []
    for v in views:
        for p in pols:
            a, prov = p.decide(v)
            if prov["path"].startswith("R6"):
                viol.append("R6 path on a valid view: %r" % prov)
            viol += check_action(v, a)
    assert not viol, viol[:5]
    return {"views": len(views), "policies": 2, "violations": 0}


def base_view(seat=3, cards=("As", "Ad"), street="preflop", pot=150, to_call=100, bet=0, stack=10000,
              min_to=200, max_to=10000, can_raise=True, legal=None, actions=None, board=(), players=None,
              position=None):
    position = position or POS6[seat]
    if legal is None:
        legal = (["fold", "call"] if to_call > 0 else ["check"]) + (["raise" if street == "preflop" or to_call > 0 else "bet"]
                                                                   if can_raise else []) + ["allin"]
    if players is None:
        players = [{"seat": s, "stack": 10000, "bet": 0, "invested": 0, "state": "in", "position": POS6[s]}
                   for s in range(6)]
        players[seat].update({"stack": stack, "bet": bet})
    return {"seat": seat, "street": street, "button": 0, "pot": pot, "level": {"sb": 50, "bb": 100},
            "startingStack": 10000, "me": {"seat": seat, "cards": list(cards), "stack": stack, "bet": bet,
                                           "invested": bet, "position": position},
            "board": list(board), "players": players, "actions": list(actions or []), "toCall": to_call,
            "minRaiseTo": min_to, "maxRaiseTo": max_to, "canRaise": can_raise, "legal": legal}


def premium_combos():
    suits = "shdc"
    out = []
    for r in "AKQ":
        out += [(r + a, r + b) for a, b in itertools.combinations(suits, 2)]
    out += [("A" + a, "K" + b) for a in suits for b in suits]
    out += [("K" + b, "A" + a) for a in suits for b in suits][:4]
    return out


def facing_spots(seat):
    """(name, view kwargs, after_our_open) preflop spots for hero at `seat`."""
    pos = POS6[seat]
    blind = {"SB": 50, "BB": 100}.get(pos, 0)
    opp = (seat + 1) % 6
    spots = [("unopened", dict(pot=150, to_call=100 - blind, bet=blind, min_to=200, max_to=10000), [])]
    for to in (200, 300, 500):
        acts = [{"seat": opp, "street": "preflop", "type": "raise", "to": to}]
        spots.append(("open%d" % to, dict(pot=150 + to, to_call=to - blind, bet=blind, min_to=2 * to - 100,
                                          max_to=10000), acts))
    acts3 = [{"seat": opp, "street": "preflop", "type": "raise", "to": 300},
             {"seat": (opp + 1) % 6, "street": "preflop", "type": "raise", "to": 900}]
    spots.append(("3bet", dict(pot=1350, to_call=900 - blind, bet=blind, min_to=1500, max_to=10000), acts3))
    acts4 = acts3 + [{"seat": opp, "street": "preflop", "type": "raise", "to": 2200}]
    spots.append(("4bet", dict(pot=3550, to_call=2200 - blind, bet=blind, min_to=3500, max_to=10000), acts4))
    actsj = [{"seat": opp, "street": "preflop", "type": "allin", "to": 10000}]
    spots.append(("jam", dict(pot=10150, to_call=10000 - blind, bet=blind, min_to=10000,
                              max_to=10000, can_raise=False), actsj))
    return spots


def test_u2_premium_grid():
    """AA/KK/QQ x 6 + AK x 16 (+4 reversed order) x 6 positions x 7 facing levels x {first, after our open}."""
    pols = [PlanA(), PlanA(*residual.load_fixture(os.path.join(residual.WEIGHTS_DIR, "w1_draft.json")))]
    n = 0
    folds = []
    for cards in premium_combos():
        for seat in range(6):
            for name, kw, acts in facing_spots(seat):
                for after_open in (False, True):
                    a = list(acts)
                    if after_open:
                        if name in ("unopened", "jam"):
                            continue
                        a = [{"seat": seat, "street": "preflop", "type": "raise", "to": 300}] + a
                    kwv = dict(kw)
                    stack = 10000 - kwv["bet"]
                    legal = ["fold", "call"] + (["raise"] if kwv.get("can_raise", True) else []) + ["allin"]
                    if kwv["to_call"] == 0:
                        legal = ["check", "raise", "allin"]
                    v = base_view(seat=seat, cards=cards, stack=stack, legal=legal, actions=a, **kwv)
                    code = rules.premium_code(v)
                    in_scope = code in ("AA", "KK") or not after_open
                    assert rules.floor_scope(v) == in_scope, (cards, name, after_open)
                    for p in pols:
                        act = p.act(v)
                        n += 1
                        if in_scope and act["type"] == "fold":
                            folds.append((cards, POS6[seat], name, after_open, act))
                        folds += [x for x in check_action(v, act) if not x.startswith("U2")]
    assert not folds, folds[:5]
    return {"decisions": n, "folds_in_scope": 0}


def test_u2_named_spots():
    """TEST v3 BB QQ vs open to 220; cb15c2bc hand 94 AdAh (toCall 100, pot 150); postflop has no floor."""
    v = base_view(seat=2, cards=("Qs", "Qh"), pot=370, to_call=120, bet=100, stack=9900, min_to=340, max_to=10000,
                  actions=[{"seat": 5, "street": "preflop", "type": "raise", "to": 220}])
    assert rules.floor_scope(v) and PlanA().act(v)["type"] != "fold"
    v2 = base_view(seat=3, cards=("Ad", "Ah"), pot=150, to_call=100, min_to=200, max_to=10000)
    a2 = PlanA().act(v2)
    assert a2 == {"type": "raise", "to": 300}, a2
    v3 = base_view(seat=3, cards=("Qd", "Qh"), street="flop", pot=2000, to_call=1500, min_to=3000, max_to=9700,
                   stack=9700, board=("Ks", "Kd", "Ac"), legal=["fold", "call", "raise", "allin"])
    assert not rules.floor_scope(v3)
    assert K_FOLD in rules.allowed(v3)[0]
    vq = base_view(seat=3, cards=("Qd", "Qh"), pot=3550, to_call=2200, min_to=3500, max_to=10000,
                   actions=[{"seat": 3, "street": "preflop", "type": "raise", "to": 300},
                            {"seat": 4, "street": "preflop", "type": "raise", "to": 2200}])
    assert not rules.floor_scope(vq) and K_FOLD in rules.allowed(vq)[0]
    vk = dict(vq, me=dict(vq["me"], cards=["Kd", "Kh"]))
    assert rules.floor_scope(vk) and K_FOLD not in rules.allowed(vk)[0]
    for c in (["Ks", "As"], ["As", "Ks"], ["Kh", "Ad"], ["10s", "10d"]):
        vv = dict(v2, me=dict(v2["me"], cards=c))
        exp = "AK" if "A" in "".join(c) else None
        assert rules.premium_code(vv) == exp, c
    return {"ok": 5}


def test_size_contract():
    # Preflop multiples of cur = me.bet + toCall stay 250/300/350. RX is cur + 2*span = 600.
    v = base_view(seat=3, pot=150, to_call=100, min_to=200)
    assert rules.menu(v)[0] == {RS: 250, RM: 300, RL: 350, RX: 600}, rules.menu(v)
    six = rules.menu(v, extra_2x=False)[0]
    assert six == {RS: 250, RM: 300, RL: 350} and RX not in six
    v = base_view(seat=3, pot=450, to_call=300, min_to=500, actions=[{"seat": 0, "street": "preflop", "type": "raise", "to": 300}])
    assert rules.menu(v)[0] == {RS: 750, RM: 900, RL: 1050, RX: 1800}, rules.menu(v)
    # Preflop pot fraction (to - cur) / (pot + toCall): RL exactly 1.0, RX exactly 2.0, RM 0.8 unopened.
    tot = rules.menu(base_view(seat=3, pot=150, to_call=100, min_to=200))[0]
    assert (tot[RL] - 100) / 250 == 1.0 and (tot[RX] - 100) / 250 == 2.0 and (tot[RM] - 100) / 250 == 0.8
    # Postflop pot fractions cur + f * (pot + toCall). RX uses the same cur + 2*span on this street.
    v = base_view(seat=3, street="flop", pot=600, to_call=0, min_to=100, max_to=9700, stack=9700, board=("2s", "7d", "Kc"))
    assert rules.menu(v)[0] == {RS: 200, RM: 300, RL: 600, RX: 1200}, rules.menu(v)
    v = base_view(seat=3, street="turn", pot=1000, to_call=200, bet=0, min_to=400, max_to=9000, stack=9000,
                  board=("2s", "7d", "Kc", "9h"))
    assert rules.menu(v)[0] == {RS: 600, RM: 800, RL: 1400, RX: 2600}, rules.menu(v)
    # minRaiseTo clamp and dedupe: limped flop, pot 200. RS = 66 clamps to the 100 min bet = RM.
    v = base_view(seat=3, street="flop", pot=200, to_call=0, min_to=100, max_to=9900, stack=9900,
                  board=("2s", "7d", "Kc"), legal=["check", "bet", "allin"])
    tot, alias = rules.menu(v)
    assert tot == {RS: 100, RL: 200, RX: 400} and alias == {RM: RS}, (tot, alias)
    # Every raw total clamps to the min bet, so RX collapses into the smaller class. It does not become a jam.
    v = base_view(seat=3, street="flop", pot=10, to_call=0, min_to=100, max_to=5000, stack=5000,
                  board=("2s", "7d", "Kc"), legal=["check", "bet", "allin"])
    tot, alias = rules.menu(v)
    assert tot == {RS: 100} and alias[RX] == RS and alias[RL] == RS and alias[RM] == RS, (tot, alias)
    # Preflop clamp: facing an open to 300 with min-raise 950 lifts RS (750) and RM (900) to 950; RM collapses.
    v = base_view(seat=3, pot=450, to_call=300, min_to=950,
                  actions=[{"seat": 0, "street": "preflop", "type": "raise", "to": 300}])
    tot, alias = rules.menu(v)
    assert tot == {RS: 950, RL: 1050, RX: 1800} and alias == {RM: RS}, (tot, alias)
    # A bucket that would reach maxRaiseTo is illegal (not a jam). maxRaiseTo - 1 is still legal.
    # RX = 600, so a cap of 351 leaves RS/RM/RL and drops RX.
    v = base_view(seat=3, pot=150, to_call=100, min_to=200, max_to=351, stack=351)
    assert rules.menu(v)[0] == {RS: 250, RM: 300, RL: 350}
    v = base_view(seat=3, pot=150, to_call=100, min_to=200, max_to=350, stack=350)
    assert rules.menu(v)[0] == {RS: 250, RM: 300}
    v = base_view(seat=3, pot=150, to_call=100, min_to=200, max_to=300, stack=300)
    assert rules.menu(v)[0] == {RS: 250}
    v = base_view(seat=3, pot=150, to_call=100, min_to=200, max_to=200, stack=200, can_raise=False,
                  legal=["fold", "call", "allin"])
    assert rules.menu(v) == ({}, {})
    # RX above the cap is absent, and the jam floor does not turn that total into an all-in.
    v = base_view(seat=3, pot=150, to_call=100, min_to=200, max_to=500, stack=10000)
    A, totals, _, facts = rules.allowed(v)
    assert RX not in A and JAM not in A and RL in A and facts["jam_floor"] and 600 not in totals.values()
    # |log| tie between RL and RX keeps the smaller class.
    import math
    to = math.sqrt(350 * 600)
    A = {RS, RM, RL, RX}
    totals = {RS: 250, RM: 300, RL: 350, RX: 600}
    assert teacher.nearest_bucket(to, A, totals) == RL
    assert teacher.nearest_bucket(600, A, totals) == RX
    assert teacher.nearest_bucket(350, A, totals) == RL
    return {"ok": 14}


def test_spr_boundary():
    # SPR_eff = min(hero, max live opp) / pot. Exactly 3.0 allows the jam; just above does not.
    pl = lambda hero, opp: [{"seat": s, "stack": (hero if s == 3 else opp if s == 4 else 0), "bet": 0, "invested": 0,
                             "state": ("in" if s in (3, 4) else "folded"), "position": POS6[s]} for s in range(6)]
    v = base_view(seat=3, street="flop", pot=1000, to_call=0, stack=3000, min_to=100, max_to=3000,
                  board=("2s", "7d", "Kc"), players=pl(3000, 5000), legal=["check", "bet", "allin"])
    assert rules.spr_eff(v) == 3.0 and JAM in rules.allowed(v)[0] and RX in rules.allowed(v)[0]
    v = base_view(seat=3, street="flop", pot=1000, to_call=0, stack=3001, min_to=100, max_to=3001,
                  board=("2s", "7d", "Kc"), players=pl(3001, 5000), legal=["check", "bet", "allin"])
    assert rules.spr_eff(v) > 3.0 and JAM not in rules.allowed(v)[0] and RX in rules.allowed(v)[0]
    v = base_view(seat=3, street="flop", pot=1000, to_call=0, stack=9000, min_to=100, max_to=9000,
                  board=("2s", "7d", "Kc"), players=pl(9000, 2500), legal=["check", "bet", "allin"])
    assert rules.spr_eff(v) == 2.5 and JAM in rules.allowed(v)[0] and RX in rules.allowed(v)[0]
    return {"ok": 3}


def test_teacher_projection():
    p = PlanA()
    # Premium unopened, SPR > 3: H1-v7 jams; H1-v7' raises to R_M (300).
    v = base_view(seat=3, cards=("Ks", "Kd"))
    assert h1v7.act(v)["type"] == "allin"
    a, prov = p.decide(v)
    assert a == {"type": "raise", "to": 300} and prov["teacher_rule"] == "premium_unopened_spr_gt3"
    # Premium facing a raise: R_L (pot-raise).
    v = base_view(seat=3, cards=("Ks", "Kd"), pot=450, to_call=300, min_to=500,
                  actions=[{"seat": 0, "street": "preflop", "type": "raise", "to": 300}])
    a, prov = p.decide(v)
    assert a == {"type": "raise", "to": 1050} and prov["teacher_rule"] == "premium_facing_spr_gt3", (a, prov)
    # Premium facing a raise with SPR_eff <= 3 (short stack): the teacher's jam is allowed.
    v = base_view(seat=3, cards=("Ks", "Kd"), pot=450, to_call=300, min_to=500, max_to=1000, stack=1000,
                  actions=[{"seat": 0, "street": "preflop", "type": "raise", "to": 300}])
    a, prov = p.decide(v)
    assert rules.spr_eff(v) <= 3 and a == {"type": "allin"} and prov["teacher_rule"] == "jam", (a, prov)
    # H1-v7 open to 300 -> R_M exactly (no snap error).
    for seat, cards in ((3, ("Jh", "Jd")), (5, ("Ah", "Qd"))):
        v = base_view(seat=seat, cards=cards)
        h = h1v7.act(v)
        a, prov = p.decide(v)
        if h.get("type") == "raise":
            assert prov["snap"] == [h["to"], a["to"]] and h["to"] == a["to"], (h, a, prov)
    # Postflop c-bet pot/3 -> R_S exactly.
    acts = [{"seat": 3, "street": "preflop", "type": "raise", "to": 300}, {"seat": 2, "street": "preflop", "type": "call", "to": 300}]
    pl = [{"seat": s, "stack": 9700 if s in (2, 3) else 10000, "bet": 0, "invested": 300 if s in (2, 3) else 0,
           "state": "in" if s in (2, 3) else "folded", "position": POS6[s]} for s in range(6)]
    pl[1]["invested"] = 50
    v = base_view(seat=3, cards=("Ah", "Kd"), street="flop", pot=650, to_call=0, stack=9700, min_to=100, max_to=9700,
                  board=("2s", "7d", "Tc"), actions=acts, players=pl, legal=["check", "bet", "allin"])
    h = h1v7.act(v)
    a, prov = p.decide(v)
    if h.get("type") == "bet":
        assert h["to"] == a["to"] and prov["k_teacher"] == "raise_s", (h, a, prov)
    return {"ok": 6}


def test_r6_failsafe():
    w = residual.zeros()
    w["b3"][:] = float("nan")
    p = PlanA(w, {"stage": "nan"})
    v = base_view(seat=3, cards=("7s", "2d"))
    a, prov = p.decide(v)
    assert prov["path"] == "R6_nonfinite_teacher" and a == {"type": "fold"}, (a, prov)
    v = base_view(seat=3, cards=("As", "Ad"))
    a, prov = p.decide(v)
    assert prov["path"] == "R6_nonfinite_teacher" and a["type"] == "raise"
    bad = base_view(seat=3, cards=("Xx", "Ad"))
    a, prov = PlanA().decide(bad)
    assert prov["path"] == "R6_exception" and a == {"type": "call"}, (a, prov)
    bad2 = base_view(seat=3, cards=("As", "Ad"))
    del bad2["players"]
    a, prov = PlanA().decide(bad2)
    assert a["type"] != "fold", (a, prov)
    free = base_view(seat=2, cards=("Xx", "2d"), to_call=0, bet=100, legal=["check", "raise", "allin"])
    assert PlanA().decide(free)[0] == {"type": "check"}
    junk = base_view(seat=3, cards=("7s", "2d"), to_call=100)
    junk["me"]["position"] = None
    junk["players"] = None
    a, prov = PlanA().decide(junk)
    assert a["type"] in ("fold", "call"), a
    return {"ok": 6}


def test_phi_teacher_guard():
    """k_teacher == RX must not write feature 48. The one-hot stays six wide."""
    import h1v7
    from phi import D, TEACHER_ONEHOT, phi
    assert D == 49 and TEACHER_ONEHOT == 6 and TEACHER_ONEHOT < rules.NC
    v = base_view(seat=3, cards=("Jh", "Td"))
    u = h1v7.mix_unit(v)
    x6 = phi(v, RX)
    assert x6.shape == (49,) and float(x6[42:48].sum()) == 0.0 and float(x6[48]) == u
    x5 = phi(v, JAM)
    assert float(x5[47]) == 1.0 and float(x5[48]) == u and float(x5[42:47].sum()) == 0.0
    return {"teacher_slots": TEACHER_ONEHOT, "u_kept": True}


def test_u5_budget():
    assert residual.N_PARAMS == 7815 <= 10000
    assert residual.DIMS == (49, 64, 64, 7)
    for name in ("w0_identity.json", "w1_draft.json"):
        path = os.path.join(residual.WEIGHTS_DIR, name)
        try:
            residual.load_weights(path)
            raise AssertionError("6-class fixture parsed as 7-class dims")
        except residual.WeightRefused:
            pass
        w, meta = residual.load_fixture(path)
        assert residual.count_params(w) == 7815 and meta["padded_rx"] is True and meta["trained"] is False
        assert w["w3"].shape == (7, 64) and not w["w3"][6].any() and w["b3"][6] == 0.0
    v = base_view(seat=3, cards=("Jh", "Td"))
    p = PlanA()
    s = json.dumps(v, sort_keys=True)
    outs = {json.dumps(p.decide(copy.deepcopy(v))[0]) for _ in range(5)}
    assert len(outs) == 1 and json.dumps(v, sort_keys=True) == s, "act must be pure and not mutate the view"
    return {"params": residual.N_PARAMS, "features": residual.DIMS[0], "outputs": residual.DIMS[-1]}


def test_u6_identity(n=20000):
    """Delta == 0 build equals H1-v7' on fuzz views (and H1-v7 wherever the projection is a no-op)."""
    p = PlanA()
    same_raw = 0
    for v in fuzz_views(n, seed=7):
        a, prov = p.decide(v)
        assert prov["path"] == "teacher" and all(d == 0 for d in prov["delta"]), prov
        A, totals, alias, _ = rules.allowed(v)
        k, _ = teacher.project(v, A, totals, alias)
        assert a == rules.encode(k, v, totals)
        if a == h1v7.act(v):
            same_raw += 1
    return {"views": n, "teacher_path": n, "equal_to_raw_h1v7": same_raw}


def test_u9_loader():
    with tempfile.TemporaryDirectory() as td:
        runs = os.path.join(td, "poker", "v11", "runs")
        os.makedirs(runs)
        p = os.path.join(runs, "w.json")
        with open(p, "w") as fh:
            fh.write(residual.dump(residual.zeros(), "x", False, ""))
        for path in (p, os.path.join(td, "w.json")):
            try:
                residual.load_weights(path)
                raise AssertionError("loader accepted %s" % path)
            except residual.WeightRefused:
                pass
    stray = os.path.join(residual.WEIGHTS_DIR, "_unlisted_test.json")
    with open(stray, "w") as fh:
        fh.write(residual.dump(residual.zeros(), "x", False, ""))
    try:
        residual.load_weights(stray)
        raise AssertionError("loader accepted an unlisted file")
    except residual.WeightRefused:
        pass
    finally:
        os.remove(stray)
    refused_dims = 0
    for name in ("w0_identity.json", "w1_draft.json"):
        path = os.path.join(residual.WEIGHTS_DIR, name)
        with open(path) as fh:
            doc = json.load(fh)
        try:
            residual.parse(doc)
            raise AssertionError("parse accepted 6-class %s" % name)
        except residual.WeightRefused:
            refused_dims += 1
        try:
            residual.load_weights(path)
            raise AssertionError("load_weights accepted 6-class %s" % name)
        except residual.WeightRefused:
            refused_dims += 1
        w, meta = residual.load_fixture(path)
        assert meta["trained"] is False and meta["padded_rx"] is True and residual.count_params(w) == 7815
    fd, ext = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    try:
        with open(ext, "w") as fh:
            fh.write(residual.dump(residual.zeros(), "ext", False, "7-class outside weights/"))
        w, meta = residual.parse_external(ext)
        assert residual.count_params(w) == 7815 and meta["padded_rx"] is False
        try:
            residual.load_weights(ext)
            raise AssertionError("load_weights accepted a file outside weights/")
        except residual.WeightRefused:
            pass
    finally:
        os.remove(ext)
    try:
        residual.load_w3_snapshot(ext, "0" * 64)
        raise AssertionError("snapshot loader accepted a non-pinned sha")
    except residual.WeightRefused:
        pass
    return {"refused": 3 + refused_dims, "fixture_padded": 2, "external_parsed": 1}


def test_pinned_deps():
    """The v10 modules Plan A imports, the vendored teacher, and the live runscript are unchanged."""
    for rel, sha in PINS.items():
        with open(os.path.join(bootstrap.REPO, rel), "rb") as fh:
            assert hashlib.sha256(fh.read()).hexdigest() == sha, rel
    return {"pinned": len(PINS)}


TESTS = [test_size_contract, test_spr_boundary, test_teacher_projection, test_phi_teacher_guard,
         test_r6_failsafe, test_u2_named_spots, test_u2_premium_grid, test_u5_budget, test_u9_loader,
         test_pinned_deps, test_u6_identity, test_u1_export_check_set, test_u1_u3_u4_fuzz]


def main(argv):
    full = "--full" in argv
    res = {}
    for t in TESTS:
        if t is test_u1_u3_u4_fuzz and full:
            res[t.__name__] = t(1000000)
        else:
            res[t.__name__] = t()
        print("PASS", t.__name__, json.dumps(res[t.__name__]))
    return res


if __name__ == "__main__":
    main(sys.argv[1:])
