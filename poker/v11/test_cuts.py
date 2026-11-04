"""Train-only cuts: clamp, heat gate, escalators, aux, resume feat-bump, illegal abort.

Also the foldbot retrain cuts: fold-dist abort, heat-bias anneal, explore floors.
"""
import ast
import random
import subprocess
import sys
from pathlib import Path

import torch

import bootstrap  # noqa: F401
from actors import Population, RuleActor
from escalators import (
    ESC3_3BET,
    ESC3_CALL,
    ESC4_CALL,
    ESC4_JAM,
    ESC4_SIZE,
    ESC5_JAM,
    act_esc3,
    act_esc4,
    act_esc5,
    adjust_escalator_weights,
)
from features import feat_dim
from gae import heat_fold_loss, size_shortfall_loss
from h1v7 import mix_unit
from league import checkpoint_feat_mismatch, pfsp_weights
from model import PokerNet, trunk_param_count
from poker import play_hand
from reward_xform import spr_of, train_chip_delta
import schedule
from schedule import (
    ENT1,
    EPS1,
    HEAT0,
    HEAT1,
    TEMP1,
    aux_coef,
    checkpoint_blocks_resume,
    explore_schedule,
    fold_abort_message,
    heat_fold_bias,
    observe_fold_window,
)
from sizing import latent_to_chips, pot_fraction
from spots import (
    calldown_spot,
    checkback_spot,
    context_from_view,
    facing_heat,
    is_qq_plus,
    pf_raise_n,
    pot_commit,
    st_raise_n,
)
from tables import learnable_returns, play_tables


POS = ["BTN", "SB", "BB", "UTG", "HJ", "CO"]
RANKS = "23456789TJQKA"
SUITS = "shdc"


def base_view(seat, cards, **kw):
    players = [
        {"seat": i, "position": POS[i], "state": "in", "stack": 10000, "bet": 0, "invested": 0}
        for i in range(6)
    ]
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
            "position": POS[seat], "invested": 0,
        },
    }
    view.update(kw)
    return view


def _open_actions(to=250):
    return [{"seat": 3, "street": "preflop", "type": "raise", "to": to, "player": 3}]


def _threebet_actions():
    return _open_actions(250) + [
        {"seat": 4, "street": "preflop", "type": "raise", "to": 800, "player": 4},
    ]


def _fourbet_actions():
    return _threebet_actions() + [
        {"seat": 5, "street": "preflop", "type": "raise", "to": 2400, "player": 5},
    ]


def test_clamp_is_gae_only_and_spares_premiums():
    # 100bb win. Outer cap 80bb. Deep jam tightens to 40bb. Premiums stay raw.
    raw, hit = train_chip_delta(10000, spr=2.0, ended_allin=False, reward_cap_bb=80, spr_jam_cap_bb=40, spr_jam_thr=6, premium=False)
    assert raw == 8000 and hit
    deep, hit = train_chip_delta(10000, spr=10.0, ended_allin=True, reward_cap_bb=80, spr_jam_cap_bb=40, spr_jam_thr=6, premium=False)
    assert deep == 4000 and hit
    # SPR under the threshold does not take the jam cap.
    shallow, _ = train_chip_delta(10000, spr=3.0, ended_allin=True, reward_cap_bb=80, spr_jam_cap_bb=40, spr_jam_thr=6, premium=False)
    assert shallow == 8000
    # No all-in: jam cap stays off even if SPR is deep.
    no_jam, _ = train_chip_delta(10000, spr=20.0, ended_allin=False, reward_cap_bb=80, spr_jam_cap_bb=40, spr_jam_thr=6, premium=False)
    assert no_jam == 8000
    prem, hit = train_chip_delta(10000, spr=40.0, ended_allin=True, reward_cap_bb=80, spr_jam_cap_bb=40, spr_jam_thr=6, premium=True)
    assert prem == 10000 and hit is False
    off, hit = train_chip_delta(10000, spr=40.0, ended_allin=True, reward_cap_bb=0, spr_jam_cap_bb=0, spr_jam_thr=6, premium=False)
    assert off == 10000 and hit is False
    neg, _ = train_chip_delta(-9000, spr=None, ended_allin=False, reward_cap_bb=80, spr_jam_cap_bb=40, spr_jam_thr=6, premium=False)
    assert neg == -8000


def test_spr_uses_effective_stack():
    view = base_view(0, ["As", "Kd"], pot=1000)
    view["me"]["stack"] = 8000
    view["players"][1]["stack"] = 2000
    view["players"][1]["state"] = "folded"
    view["players"][2]["stack"] = 3000
    # Folded 2000 is ignored. Eff = min(8000, 3000) once the other live stacks are smaller.
    view["players"][3]["stack"] = 1500
    view["players"][4]["state"] = "folded"
    view["players"][5]["state"] = "folded"
    assert abs(spr_of(view) - 3000 / 1000) < 1e-9
    assert spr_of(dict(view, pot=0)) is None


def test_heat_is_4bet_plus_and_not_the_3bet():
    one = base_view(0, ["Ah", "5d"], actions=_open_actions(), toCall=250, pot=400, minRaiseTo=500)
    two = base_view(0, ["Kh", "Qs"], actions=_threebet_actions(), toCall=800, pot=1200, minRaiseTo=1600)
    flop = base_view(
        0, ["Kh", "Qs"], street="flop", board=["2c", "7d", "9h"],
        actions=_threebet_actions(), toCall=0, pot=2000,
    )
    assert pf_raise_n(one) == 1 and facing_heat(one) is False
    assert pf_raise_n(two) == 2 and facing_heat(two) is True
    assert st_raise_n(two) == 2
    assert facing_heat(flop) is False
    assert is_qq_plus(base_view(0, ["Qh", "Qd"]))
    assert is_qq_plus(base_view(0, ["Kh", "Qs"])) is False
    me = one["me"]
    me["invested"] = 500
    me["stack"] = 9500
    assert abs(pot_commit(one) - 0.05) < 1e-9
    ctx = context_from_view(two, 6.0)
    assert ctx["facing_heat"] and ctx["premium"] is False
    qq = context_from_view(base_view(0, ["As", "Ad"], actions=_threebet_actions(), toCall=800, pot=1200), 6.0)
    assert qq["facing_heat"] and qq["premium"]


def test_gae_target_is_the_clamped_delta_and_premium_heat_is_off():
    heat = {
        "f": [0.0], "m": [True, True, True, True], "a": 2, "z": 0.0, "logp": 0.0,
        "temp": 1.0, "eps": 0.0, "v": 0.0, "bonus": 0.0, "post": False,
        "pot_frac": None, "facing_heat": True, "premium": False,
    }
    rows = learnable_returns([heat], delta=10000, reward_scale=1000, gamma=1, lam=1, train_delta=4000)
    assert abs(rows[0][8] - 4.0) < 1e-6
    assert rows[0][9] == 1.0
    prem = dict(heat, premium=True, bonus=0.02)
    rows = learnable_returns([prem], delta=10000, reward_scale=1000, gamma=1, lam=1, train_delta=10000)
    assert abs(rows[0][8] - 10.02) < 1e-6
    assert rows[0][9] == 0.0


def test_aux_gates_are_narrow():
    players = [
        {"seat": i, "position": POS[i], "state": "folded", "stack": 9000, "bet": 0, "invested": 0}
        for i in range(6)
    ]
    for i in (0, 1, 2):
        players[i]["state"] = "in"
    view = base_view(
        0, ["7s", "7d"],
        street="flop", board=["Ah", "Kd", "2c"], pot=1000, toCall=0,
        legal=["check", "bet", "allin"], canRaise=True, minRaiseTo=100, maxRaiseTo=9000,
        players=players,
    )
    view["me"]["stack"] = 9000
    view["me"]["position"] = "BTN"
    assert checkback_spot(view, 6.0)
    heads = [dict(p) for p in players]
    heads[2]["state"] = "folded"
    assert checkback_spot(dict(view, players=heads), 6.0) is False
    oop = base_view(1, ["7s", "7d"], street="flop", board=["Ah", "Kd", "2c"], pot=1000, toCall=0,
                    legal=["check", "bet", "allin"], players=players)
    oop["me"]["stack"] = 9000
    oop["me"]["position"] = "SB"
    assert checkback_spot(oop, 6.0) is False
    aa = dict(view)
    aa["me"] = dict(view["me"], cards=["As", "Ad"])
    assert checkback_spot(aa, 6.0) is False
    assert checkback_spot(dict(view, toCall=200, legal=["fold", "call", "raise", "allin"]), 6.0) is False
    short = dict(view, pot=8000)
    assert checkback_spot(short, 6.0) is False
    faced = dict(view, toCall=400, legal=["fold", "call", "raise", "allin"])
    assert calldown_spot(faced)
    air = dict(faced)
    air["me"] = dict(view["me"], cards=["5s", "4d"])
    assert calldown_spot(air) is False
    assert calldown_spot(base_view(0, ["7s", "7d"])) is False


def test_heat_and_size_losses_move_the_right_way():
    logits = torch.nn.Parameter(torch.tensor([[0.0, 0.0, 2.0, 2.0]]))
    mask = torch.tensor([[True, True, True, True]])
    apply = torch.ones(1)
    opt = torch.optim.SGD([logits], lr=0.5)
    before = logits.detach()[0, 2].item()
    for _ in range(15):
        opt.zero_grad()
        heat_fold_loss(logits, mask, 0.15, apply).backward()
        opt.step()
    assert logits.detach()[0, 2].item() < before
    assert logits.detach()[0, 0].item() > 0.0
    frozen = torch.nn.Parameter(torch.tensor([[1.0, 0.0, 3.0, 3.0]]))
    opt0 = torch.optim.SGD([frozen], lr=1.0)
    opt0.zero_grad()
    heat_fold_loss(frozen, mask, 0.15, torch.zeros(1)).backward()
    assert frozen.grad.abs().sum().item() == 0.0
    # Illegal fold is not a target: gradient on the masked logit stays 0.
    mu = torch.nn.Parameter(torch.tensor([-1.5, 0.4]))
    pot = torch.tensor([0.10, 0.80])
    small = torch.tensor([1.0, 1.0])
    optm = torch.optim.SGD([mu], lr=0.5)
    for _ in range(10):
        optm.zero_grad()
        size_shortfall_loss(mu, pot, small, 0.25, 0.03).backward()
        optm.step()
    assert mu.detach()[0].item() > -1.5
    assert abs(mu.detach()[1].item() - 0.4) < 1e-5


def test_size_map_anchor_unchanged():
    view = {
        "minRaiseTo": 200, "maxRaiseTo": 10000, "pot": 300, "toCall": 100,
        "me": {"bet": 0, "stack": 10000},
    }
    to = latent_to_chips(0.0, view)
    assert abs(pot_fraction(to, view) - 1.0) < 0.02
    assert feat_dim() == 120
    net = PokerNet(120)
    assert net.hidden == 128
    assert sum(p.numel() for p in net.parameters()) == trunk_param_count(120, 128) == 113415


def _sample_views(n, actions, seat=0, cards=None):
    rng = random.Random(7)
    deck = [r + s for r in RANKS for s in SUITS]
    out = []
    for i in range(n):
        rng.shuffle(deck)
        hole = list(cards) if cards else deck[:2]
        if cards is None and hole[0][0] == hole[1][0] and hole[0][0] in "QKA":
            continue
        pot = 400 + i
        view = base_view(
            seat, hole, actions=actions, pot=pot,
            toCall=max(a.get("to", 0) for a in actions),
            minRaiseTo=max(a.get("to", 0) for a in actions) * 2,
        )
        out.append(view)
    return out


def test_escalator_mix_is_not_a_jam_cartoon():
    opens = _sample_views(1200, _open_actions())
    kinds = [act_esc3(v)["type"] for v in opens]
    three = sum(k in ("raise", "bet") for k in kinds) / len(kinds)
    calls = sum(k == "call" for k in kinds) / len(kinds)
    assert abs(three - ESC3_3BET) < 0.07, three
    assert abs(calls - ESC3_CALL) < 0.07, calls
    assert sum(k == "allin" for k in kinds) / len(kinds) < 0.02

    heats = _sample_views(1200, _threebet_actions())
    hk = [act_esc4(v)["type"] for v in heats]
    jams = sum(k == "allin" for k in hk) / len(hk)
    sized = sum(k in ("raise", "bet") for k in hk) / len(hk)
    called = sum(k == "call" for k in hk) / len(hk)
    assert abs(jams - ESC4_JAM) < 0.06, jams
    assert abs(sized - ESC4_SIZE) < 0.06, sized
    assert abs(called - ESC4_CALL) < 0.05, called
    assert jams + sized < 0.40
    assert sized > 0.04 and jams > 0.03

    fives = _sample_views(800, _fourbet_actions())
    fk = [act_esc5(v)["type"] for v in fives]
    assert all(k != "call" for k in fk)
    jam5 = sum(k == "allin" for k in fk) / len(fk)
    assert abs(jam5 - ESC5_JAM) < 0.08, jam5
    assert sum(k == "fold" for k in fk) / len(fk) > 0.40

    qq = base_view(0, ["Qd", "Qs"], actions=_fourbet_actions(), toCall=2400, pot=4000, minRaiseTo=4800)
    assert act_esc5(qq)["type"] == "allin"
    assert act_esc4(base_view(
        0, ["Ah", "Ad"], actions=_threebet_actions(), toCall=800, pot=1200, minRaiseTo=1600,
    ))["type"] in ("raise", "bet", "allin")
    # KQs is not premium: a high mix_unit folds the 4bet spot.
    found_fold = False
    for pot in range(300, 6000):
        v = base_view(0, ["Kd", "Qh"], actions=_threebet_actions(), toCall=800, pot=pot, minRaiseTo=1600)
        if mix_unit(v) > ESC4_JAM + ESC4_SIZE + ESC4_CALL:
            assert act_esc4(v)["type"] == "fold"
            found_fold = True
            break
    assert found_fold


def test_escalator_pfsp_floor_and_cap():
    # Amendment B4: floor 0.20, cap 1.50, power 1, mbb scale 10000.
    # The floor is not a pin when the raw escalator weight is already above 0.20.
    ids = ["h1v7", "esc3", "esc4", "esc5"]
    stats = {
        "h1v7": {"hands": 100, "sum_mbb": 0.0, "losses": 0},
        "esc4": {"hands": 40, "sum_mbb": -800_000.0, "losses": 40},
        # mean mbb -114, loss rate 0.327 → raw ≈ 0.388 at scale 10000 (power 1).
        "esc5": {"hands": 1000, "sum_mbb": -114_000.0, "losses": 327},
    }
    raw = pfsp_weights(stats, ids, 0.05, 1.0, 10000.0)
    adj = adjust_escalator_weights(ids, raw, stats, 0.20, 1.50)
    assert abs(raw[0] - 0.05) < 1e-12
    assert abs(adj[0] - raw[0]) < 1e-9  # non-esc is not lifted to the esc floor
    assert abs(adj[1] - 0.20) < 1e-9  # unseen esc3
    assert raw[2] > 1.50 and abs(adj[2] - 1.50) < 1e-9
    expect = 0.05 + (327 / 1000) + (114 / 10000)
    assert abs(raw[3] - expect) < 1e-12
    assert raw[3] > 0.20
    assert abs(adj[3] - raw[3]) < 1e-9
    assert abs(adj[3] - 0.20) > 1e-3
    old = adjust_escalator_weights(ids, raw, stats, 0.40, 1.50)
    assert abs(old[3] - 0.40) < 1e-9  # the retired 0.40 floor would have pinned this raw
    squared = pfsp_weights(stats, ["esc5"], 0.05, 2.0, 10000.0)[0]
    assert squared < raw[3]
    assert abs(_train_arg_default("--escalator-floor") - 0.20) < 1e-12
    assert abs(_train_arg_default("--escalator-cap") - 1.50) < 1e-12
    assert abs(_train_arg_default("--pfsp-power") - 1.0) < 1e-12
    assert abs(_train_arg_default("--pfsp-mbb-scale") - 10000.0) < 1e-12
    assert _train_arg_default("--pfsp-mbb-scale") != 2500.0
    assert _train_arg_default("--pfsp-power") != 2.0


def test_resume_refuses_feat_bump():
    assert checkpoint_feat_mismatch({"arch": "poker-v11"}, 120) is None
    assert checkpoint_feat_mismatch({"feat_bump": 0, "d_in": 120}, 120) is None
    why = checkpoint_feat_mismatch({"feat_bump": 1, "d_in": 120}, 120)
    assert why and "feat_bump" in why
    wide = {"nets": [{"fc1.weight": torch.zeros(256, 128)}]}
    assert "128" in checkpoint_feat_mismatch(wide, 120)


def test_illegal_action_still_aborts():
    class Bad:
        def act(self, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
            return [{
                "cls": 2, "to": 1, "z": 0.0, "logp": 0.0, "value": 0.0,
                "illegal": True, "pot_frac": None,
            } for _ in views]

    pop = Population()
    for i in range(6):
        pop.put("learn", i, Bad())
    seating = [("learn", i) for i in range(6)]
    try:
        play_tables(pop, [seating], random.Random(0), 1.0, 0.0, False, False)
    except RuntimeError as err:
        assert "illegal" in str(err).lower()
    else:
        raise AssertionError("illegal action did not abort")


def test_escalators_finish_hands_with_zero_illegal():
    pop = Population()
    for i in range(6):
        pop.put("learn", i, RuleActor("h1v7"))
    pop.put("frozen", "esc3", RuleActor("esc3", act_esc3))
    pop.put("frozen", "esc4", RuleActor("esc4", act_esc4))
    pop.put("frozen", "esc5", RuleActor("esc5", act_esc5))
    rng = random.Random(4)
    illegal = 0
    for i in range(24):
        g = play_hand(6, i % 6, rng)
        try:
            seat, view, mask = next(g)
            while True:
                actor = [act_esc3, act_esc4, act_esc5, None][seat % 4]
                if actor is None:
                    from poker import sample_action
                    send = sample_action(rng, view, mask)
                else:
                    dec = RuleActor("e", actor).act([None], [list(mask)], [view], 1, 0, True, False)[0]
                    if dec["illegal"]:
                        illegal += 1
                    send = (dec["cls"], dec["to"])
                seat, view, mask = g.send(send)
        except StopIteration as stop:
            assert sum(stop.value) == 0
    assert illegal == 0


def test_feat_bump_flag_refuses():
    proc = subprocess.run(
        [sys.executable, "train.py", "--feat-bump", "1", "--hands", "2", "--out", "runs/no_feat_bump"],
        capture_output=True, text=True,
    )
    text = proc.stderr + proc.stdout
    assert proc.returncode != 0
    assert "feat-bump" in text.lower()


HOT_DIST = [0.90, 0.02, 0.05, 0.03]


def _fold_windows(hands, dist, n):
    streak = 0
    decision = None
    for _ in range(n):
        streak, decision = observe_fold_window(hands, dist, streak)
        if decision is not None:
            return streak, decision
    return streak, decision


def test_fold_dist_abort_fires_at_6m_for_k3():
    # (1) dist f=0.90 for K=3 at 6M → fail-closed stop.
    streak, decision = _fold_windows(6_000_000, HOT_DIST, 3)
    assert streak == 3
    assert decision is not None
    assert decision["stop_reason"] == "fold_dist_abort"
    assert decision["exit_code"] != 0
    assert decision["tippable"] is False
    assert decision["promote_latest"] is False
    assert decision["write_export"] is False
    msg = fold_abort_message(decision)
    assert msg.startswith("stop_reason=fold_dist_abort")
    assert "tippable=0" in msg
    try:
        raise SystemExit(msg)
    except SystemExit as err:
        assert err.code != 0
        assert "stop_reason=fold_dist_abort" in str(err.code)
    assert checkpoint_blocks_resume({
        "stop_reason": decision["stop_reason"],
        "tippable": decision["tippable"],
    })
    # Two hot windows are not enough.
    _, early = _fold_windows(6_000_000, HOT_DIST, 2)
    assert early is None
    # The floor itself is included.
    _, at_floor = _fold_windows(5_000_000, HOT_DIST, 3)
    assert at_floor["stop_reason"] == "fold_dist_abort"
    # Exactly 0.85 counts. A dip clears the streak.
    streak, decision = observe_fold_window(8_000_000, [0.85, 0.05, 0.05, 0.05], 0)
    streak, decision = observe_fold_window(8_000_000, [0.85, 0.05, 0.05, 0.05], streak)
    streak, decision = observe_fold_window(8_000_000, [0.50, 0.20, 0.20, 0.10], streak)
    assert decision is None and streak == 0
    streak, decision = observe_fold_window(8_000_000, HOT_DIST, streak)
    streak, decision = observe_fold_window(8_000_000, HOT_DIST, streak)
    streak, decision = observe_fold_window(8_000_000, HOT_DIST, streak)
    assert decision["stop_reason"] == "fold_dist_abort" and streak == 3


def test_fold_dist_abort_does_not_fire_at_4m():
    # (2) same dist under the 5M floor → continue.
    _, decision = _fold_windows(4_000_000, HOT_DIST, 3)
    assert decision is None
    _, just_under = _fold_windows(4_999_999, HOT_DIST, 5)
    assert just_under is None


def test_fold_dist_abort_does_not_fire_at_0_84():
    # (3) dist[f]=0.84 at 10M → no abort.
    _, decision = _fold_windows(10_000_000, [0.84, 0.06, 0.05, 0.05], 3)
    assert decision is None
    _, longer = _fold_windows(10_000_000, 0.84, 6)
    assert longer is None


def test_fold_dist_continues_when_fold_mass_is_half():
    # (4) opposite: dist[f]=0.50 at 10M → continue.
    streak, decision = _fold_windows(10_000_000, [0.50, 0.20, 0.20, 0.10], 5)
    assert decision is None
    assert streak == 0
    assert checkpoint_blocks_resume({"arch": "poker-v11", "version": "v11"}) is False


def test_heat_fold_bias_anneals_to_residual():
    # frac=0 ≈ 0.15, frac=1 ≈ 0.03, and the end stays below the start.
    assert abs(heat_fold_bias(0.0) - 0.15) < 1e-12
    assert abs(heat_fold_bias(1.0) - 0.03) < 1e-12
    assert abs(heat_fold_bias(0.5) - 0.09) < 1e-12
    assert HEAT1 < HEAT0
    prev = heat_fold_bias(0.0)
    for frac in (0.25, 0.5, 0.75, 1.0):
        cur = heat_fold_bias(frac)
        assert cur < prev
        prev = cur
    # Opposite: a constant 0.15 for every frac fails this term.
    assert heat_fold_bias(1.0) != heat_fold_bias(0.0)
    assert abs(heat_fold_bias(1.0) - 0.15) > 1e-9
    # Opposite: heat1=0.0 fails the locked pick.
    assert HEAT1 == 0.03
    assert HEAT1 != 0.0
    assert abs(heat_fold_bias(1.0) - 0.0) > 1e-9
    # Own lin. aux_coef(0.10) ends at 0.02; heat still ends at the residual 0.03.
    assert abs(heat_fold_bias(1.0, heat0=0.10) - 0.03) < 1e-12
    assert abs(aux_coef(0.10, 1.0) - 0.02) < 1e-12
    assert abs(heat_fold_bias(1.0, heat0=0.10) - aux_coef(0.10, 1.0)) > 1e-9
    # 0 disables the nudge. It does not climb up to the residual.
    assert heat_fold_bias(0.0, heat0=0.0) == 0.0
    assert heat_fold_bias(1.0, heat0=0.0) == 0.0


def test_explore_floors_at_end_of_schedule():
    end = explore_schedule(1.0)
    assert abs(end["ent_c"] - 0.008) < 1e-12
    assert abs(end["eps"] - 0.05) < 1e-12
    assert abs(end["temp"] - 1.0) < 1e-12
    assert ENT1 == 0.008 and EPS1 == 0.05 and TEMP1 == 1.0
    # Opposite: the old 0.002 / 0.01 ends must not remain.
    assert end["ent_c"] != 0.002
    assert end["eps"] != 0.01
    assert end["ent_c"] > 0.002
    assert end["eps"] > 0.01
    start = explore_schedule(0.0)
    assert abs(start["ent_c"] - 0.02) < 1e-12
    assert abs(start["eps"] - 0.15) < 1e-12
    assert abs(start["temp"] - 1.3) < 1e-12
    # The clock still honors an explicit end, so the locked floors are the defaults.
    old = explore_schedule(1.0, ent1=0.002, eps1=0.01, temp1=1.0)
    assert abs(old["ent_c"] - 0.002) < 1e-12
    assert abs(old["eps"] - 0.01) < 1e-12
    assert abs(explore_schedule(1.0)["ent_c"] - old["ent_c"]) > 1e-9
    # No fold-mass argument: a high fold share cannot raise the entropy coef.
    assert explore_schedule.__code__.co_varnames[:explore_schedule.__code__.co_argcount] == (
        "frac", "ent0", "ent1", "eps0", "eps1", "temp0", "temp1",
    )


def _train_arg_default(flag):
    src = Path(__file__).with_name("train.py").read_text()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if not isinstance(func, ast.Attribute) or func.attr != "add_argument":
            continue
        if not node.args or not isinstance(node.args[0], ast.Constant):
            continue
        if node.args[0].value != flag:
            continue
        for kw in node.keywords:
            if kw.arg != "default":
                continue
            if isinstance(kw.value, ast.Constant):
                return kw.value.value
            if isinstance(kw.value, ast.UnaryOp) and isinstance(kw.value.op, ast.USub):
                if isinstance(kw.value.operand, ast.Constant):
                    return -kw.value.operand.value
            if isinstance(kw.value, ast.Name):
                return getattr(schedule, kw.value.id)
    raise AssertionError(f"no default for {flag}")


def test_train_defaults_and_wiring_match_the_locked_cuts():
    assert _train_arg_default("--ent1") == 0.008
    assert _train_arg_default("--eps1") == 0.05
    assert _train_arg_default("--temp1") == 1.0
    assert _train_arg_default("--heat-fold-bias") == 0.0
    assert _train_arg_default("--heat-fold-bias-end") == 0.03
    assert _train_arg_default("--reward-cap-bb") == 0.0
    assert _train_arg_default("--spr-jam-cap-bb") == 0.0
    assert _train_arg_default("--fold-penalty") == -0.02
    assert _train_arg_default("--free-check-fold-penalty") == -0.20
    assert _train_arg_default("--check-bonus") == 0.01
    assert _train_arg_default("--ent1") != 0.002
    assert _train_arg_default("--eps1") != 0.01
    src = Path(__file__).with_name("train.py").read_text()
    assert "explore_schedule(" in src
    assert "heat_fold_bias(" in src
    assert "if heat_applied(heat_b):" in src
    assert "heat_fold_loss(" in src
    assert "heat_fold_loss(lg, msk[idx], a.heat_fold_bias," not in src
    call = src.index("observe_fold_window(")
    fail_call = src.index("_fail_closed_fold_abort(decision)", call)
    export = src.index('a.out + "/export_net0.pt"')
    assert call < fail_call < export
    start = src.index("def _fail_closed_fold_abort")
    handler = src[start:src.index("\ndef ", start + 1)]
    assert "raise SystemExit(msg)" in handler
    assert "save_latest()" in handler
    assert "export_net0" not in handler
    assert 'payload["tippable"] = False' in src
    assert "checkpoint_blocks_resume" in src
    design = Path(__file__).with_name("DESIGN.md").read_text().lower()
    assert "does not anneal" not in design
    assert "0.03" in design
    assert "fold_dist_abort" in design or "fold-dist" in design


def test_b5_deferred_rails_stay_off():
    # B5 is deferred. Caps and heat stay off. The existing narrow size aux
    # stays at 0.03 and is not flipped into a soft size/SPR rail.
    assert _train_arg_default("--reward-cap-bb") == 0.0
    assert _train_arg_default("--spr-jam-cap-bb") == 0.0
    assert _train_arg_default("--heat-fold-bias") == 0.0
    assert _train_arg_default("--size-aux-coef") == 0.03
    assert _train_arg_default("--fold-penalty") == -0.02
    assert _train_arg_default("--free-check-fold-penalty") == -0.20
    assert _train_arg_default("--check-bonus") == 0.01
    src = Path(__file__).with_name("train.py").read_text()
    for banned in ("--soft-size", "--spr-soft", "soft_size_rail", "--heat-fold-bias\", type=float, default=0.15"):
        assert banned not in src
    assert 'default=0.0, help="GAE winsorize' in src or "--reward-cap-bb" in src
    assert "size_shortfall_loss" in src


def test_heat_end_zero_is_refused():
    proc = subprocess.run(
        [sys.executable, "train.py", "--heat-fold-bias", "0.15", "--heat-fold-bias-end", "0",
         "--hands", "2", "--out", "runs/no_heat_zero"],
        capture_output=True, text=True,
    )
    text = proc.stderr + proc.stdout
    assert proc.returncode != 0
    assert "heat-fold-bias-end" in text
    proc_up = subprocess.run(
        [sys.executable, "train.py", "--heat-fold-bias", "0.15", "--heat-fold-bias-end", "0.20",
         "--hands", "2", "--out", "runs/no_heat_up"],
        capture_output=True, text=True,
    )
    text_up = proc_up.stderr + proc_up.stdout
    assert proc_up.returncode != 0
    assert "never increases" in text_up


if __name__ == "__main__":
    test_clamp_is_gae_only_and_spares_premiums()
    test_spr_uses_effective_stack()
    test_heat_is_4bet_plus_and_not_the_3bet()
    test_gae_target_is_the_clamped_delta_and_premium_heat_is_off()
    test_aux_gates_are_narrow()
    test_heat_and_size_losses_move_the_right_way()
    test_size_map_anchor_unchanged()
    test_escalator_mix_is_not_a_jam_cartoon()
    test_escalator_pfsp_floor_and_cap()
    test_resume_refuses_feat_bump()
    test_illegal_action_still_aborts()
    test_escalators_finish_hands_with_zero_illegal()
    test_feat_bump_flag_refuses()
    test_fold_dist_abort_fires_at_6m_for_k3()
    test_fold_dist_abort_does_not_fire_at_4m()
    test_fold_dist_abort_does_not_fire_at_0_84()
    test_fold_dist_continues_when_fold_mass_is_half()
    test_heat_fold_bias_anneals_to_residual()
    test_explore_floors_at_end_of_schedule()
    test_train_defaults_and_wiring_match_the_locked_cuts()
    test_b5_deferred_rails_stay_off()
    test_heat_end_zero_is_refused()
    print("cuts ok")
