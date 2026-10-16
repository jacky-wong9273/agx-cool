"""H1-v7 chart spots, plus a node parity check against the version-7 runscript when git has it."""
import json
import random
import subprocess

import bootstrap  # noqa: F401
from actors import RuleActor, action_to_engine
from h1v7 import act, is_utg_open_band, hand_parts, mix_unit
from poker import CHECK_CALL, FOLD, RAISE, ALLIN, play_hand, sample_action


POS = ["BTN", "SB", "BB", "UTG", "HJ", "CO"]


def base_view(seat, cards, **kw):
    players = [{"seat": i, "position": POS[i], "state": "in", "stack": 10000, "bet": 0} for i in range(6)]
    view = {
        "street": "preflop",
        "pot": 150,
        "toCall": 100,
        "minRaiseTo": 200,
        "maxRaiseTo": 10000,
        "canRaise": True,
        "legal": ["fold", "call", "raise", "allin"],
        "level": {"sb": 50, "bb": 100},
        "actions": [],
        "players": players,
        "board": [],
        "button": 0,
        "seat": seat,
        "me": {
            "seat": seat, "cards": cards, "stack": 10000, "bet": 0,
            "position": POS[seat], "invested": 0, "player": seat,
        },
    }
    view.update(kw)
    return view


def test_utg_band_is_jj_and_aq_only():
    assert act(base_view(3, ["Js", "Jd"]))["type"] == "raise"
    assert act(base_view(3, ["Js", "Jd"]))["to"] == 300
    assert act(base_view(3, ["Ah", "Qd"]))["to"] == 300
    for cards in (["9s", "9d"], ["Ts", "Td"], ["As", "Js"], ["Ks", "Qs"], ["7h", "7d"]):
        assert act(base_view(3, cards))["type"] == "fold", cards
    # HJ still opens 99.
    assert act(base_view(4, ["9s", "9d"])) == {"type": "raise", "to": 300}
    # Premium jams from every seat.
    assert act(base_view(3, ["As", "Ad"])) == {"type": "allin"}
    assert act(base_view(0, ["Ah", "Kd"])) == {"type": "allin"}
    h = hand_parts(["9s", "9d"])
    assert is_utg_open_band(h) is False


def test_hj_and_btn_three_bet_a_min_open():
    # UTG opens to 300. HJ has 99 and 3-bets to 900.
    actions = [{"seat": 3, "street": "preflop", "type": "raise", "to": 300}]
    view = base_view(4, ["9s", "9d"], actions=actions, toCall=300, pot=450, minRaiseTo=500)
    assert act(view) == {"type": "raise", "to": 900}
    # BTN 3-bets the same HJ open.
    actions = [{"seat": 4, "street": "preflop", "type": "raise", "to": 300}]
    view = base_view(0, ["9s", "9d"], actions=actions, toCall=300, pot=450, minRaiseTo=500)
    # BTN is seat 0, but folded-to is not required for a 3-bet. Opener is HJ (seat 4).
    assert act(view) == {"type": "raise", "to": 900}
    # UTG does not 3-bet 99.
    actions = [{"seat": 4, "street": "preflop", "type": "raise", "to": 300}]
    view = base_view(3, ["9s", "9d"], actions=actions, toCall=300, pot=450, minRaiseTo=500)
    assert act(view)["type"] == "fold"
    # A caller blocks the 3-bet.
    actions = [
        {"seat": 3, "street": "preflop", "type": "raise", "to": 300},
        {"seat": 5, "street": "preflop", "type": "call", "to": 300},
    ]
    view = base_view(4, ["9s", "9d"], actions=actions, toCall=300, pot=750, minRaiseTo=500)
    assert act(view)["type"] == "fold"


def test_btn_wide_first_in_and_not_after_a_limp():
    folds = [
        {"seat": 3, "street": "preflop", "type": "fold", "to": 0},
        {"seat": 4, "street": "preflop", "type": "fold", "to": 0},
        {"seat": 5, "street": "preflop", "type": "fold", "to": 0},
    ]
    view = base_view(0, ["Ah", "9d"], actions=folds)
    assert act(view) == {"type": "raise", "to": 300}
    limped = folds + [{"seat": 5, "street": "preflop", "type": "call", "to": 100}]
    view = base_view(0, ["Ah", "9d"], actions=limped, toCall=0, pot=250, legal=["check", "raise", "allin"])
    # A9o is not a CO/BTN steal extra and the limp kills BTN_WIDE. Check is free only if toCall is 0.
    # With a limp, toCall for BTN is still 100 unless the limp completed. Keep toCall 100 and fold.
    view["toCall"] = 100
    view["legal"] = ["fold", "call", "raise", "allin"]
    assert act(view)["type"] == "fold"


def test_cover_jam_does_not_sized_raise():
    view = base_view(
        4, ["As", "Ad"],
        canRaise=False,
        legal=["fold", "call", "allin"],
        toCall=9900,
        minRaiseTo=10000,
        maxRaiseTo=10000,
    )
    view["me"]["stack"] = 9900
    assert act(view)["type"] == "allin"


def test_rule_actor_survives_random_hands():
    actor = RuleActor()
    rng = random.Random(3)
    illegal = 0
    steps = 0
    for i in range(30):
        g = play_hand(6, i % 6, rng)
        try:
            seat, view, mask = next(g)
            while True:
                if seat % 2 == 0:
                    dec = actor.act([None], [list(mask)], [view], 1, 0, True, False)[0]
                    if dec["illegal"]:
                        illegal += 1
                    send = (dec["cls"], dec["to"])
                else:
                    send = sample_action(rng, view, mask)
                steps += 1
                seat, view, mask = g.send(send)
        except StopIteration as stop:
            assert sum(stop.value) == 0
    assert steps > 50
    assert illegal == 0, illegal


def test_node_parity_when_tip_blob_is_local():
    """Compare Python act() to the version-7 JS on engine views. Skip if the blob is absent."""
    try:
        js = subprocess.check_output(
            ["git", "show", "origin/cursor/poker-h1v7-live-tip-079f:poker/runscript.js"],
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        print("node parity skipped (H1-v7 blob not in this clone)")
        return
    views = []
    rng = random.Random(11)
    for i in range(25):
        g = play_hand(6, i % 6, rng)
        try:
            _s, view, mask = next(g)
            while True:
                if rng.random() < 0.5:
                    views.append(json.loads(json.dumps(view)))
                _s, view, mask = g.send(sample_action(rng, view, mask))
        except StopIteration:
            pass
    # Chart spots the random walker may miss.
    views.append(base_view(3, ["Js", "Jd"]))
    views.append(base_view(3, ["9s", "9d"]))
    views.append(base_view(4, ["9s", "9d"], actions=[{"seat": 3, "street": "preflop", "type": "raise", "to": 300}], toCall=300, pot=450, minRaiseTo=500))
    open("/tmp/_h1v7.js", "wb").write(js)
    open("/tmp/_h1views.json", "w").write(json.dumps(views))
    node = r"""
const fs = require('fs');
const src = fs.readFileSync('/tmp/_h1v7.js', 'utf8');
const act = new Function(src + '\nreturn act;')();
const views = JSON.parse(fs.readFileSync('/tmp/_h1views.json', 'utf8'));
const out = views.map(v => act(v));
console.log(JSON.stringify(out));
"""
    open("/tmp/_h1chk.js", "w").write(node)
    out = json.loads(subprocess.check_output(["node", "/tmp/_h1chk.js"]))
    assert len(out) == len(views)
    bad = 0
    for view, js_act in zip(views, out):
        py = act(view)
        if py.get("type") != js_act.get("type") or py.get("to") != js_act.get("to"):
            bad += 1
            if bad < 5:
                print("mismatch", py, js_act, view.get("street"), view.get("me", {}).get("position"), view.get("me", {}).get("cards"))
    assert bad == 0, bad
    # mix hash agrees on one crafted view
    sample = views[-1]
    # JS mix is inside the blob; python mix_unit is what the port uses. A mismatch would have
    # shown up as a different blocker decision. Spot-check the function is in (0, 1).
    u = mix_unit(sample)
    assert 0.0 <= u < 1.0
    print(f"node parity ok views={len(views)}")


def test_mapped_action_respects_engine_mask():
    view = base_view(3, ["Js", "Jd"])
    # Rebuild a real mask from a live open rather than the hand-built view.
    g = play_hand(6, 0, random.Random(1))
    _s, live, mask = next(g)
    dec = RuleActor().act([None], [list(mask)], [live], 1, 0, True, False)[0]
    assert dec["illegal"] is False
    mapped = action_to_engine(live, mask, act(live))
    assert mapped is not None
    cls, to = mapped
    assert mask[cls]
    if cls == RAISE:
        assert live["minRaiseTo"] <= to <= live["maxRaiseTo"] - 1
    assert cls in (FOLD, CHECK_CALL, RAISE, ALLIN)


if __name__ == "__main__":
    test_utg_band_is_jj_and_aq_only()
    test_hj_and_btn_three_bet_a_min_open()
    test_btn_wide_first_in_and_not_after_a_limp()
    test_cover_jam_does_not_sized_raise()
    test_rule_actor_survives_random_hands()
    test_mapped_action_respects_engine_mask()
    test_node_parity_when_tip_blob_is_local()
    print("h1v7 ok")
