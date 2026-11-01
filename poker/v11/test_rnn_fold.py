"""HARD-BLOCK for the GRU trunk and constant-fold rewards.

Sign, trigger, and the opposite case. A printed magnitude is not a pass.
DESIGN §7 / INTENT §3. Export must also sit inside the AGX production
source cap and act() CPU budget.
"""
import json
import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

import bootstrap  # noqa: F401
from actors import LearnableActor, Population
from features import feat_dim, featurize
from gae import generalized_advantage, heat_fold_loss, legal_behavior_probs
from model import HIDDEN, PokerNet, behavior_probs, recurrent_layers, trunk_param_count
from poker import CHECK_CALL, FOLD, RAISE, play_hand, sample_action
from reward_xform import (
    CHECK_BONUS,
    FOLD_PENALTY,
    FREE_CHECK_FOLD_PENALTY,
    raw_mbb,
    shape_step_reward,
)
from schedule import heat_applied, observe_fold_window
from sequence import decision_sequence
from tables import learnable_returns, play_tables
import cont_export


def _step(action, to_call, check_legal, v=0.0):
    return {
        "f": [0.0],
        "m": [True, True, True, True],
        "a": action,
        "z": 0.0,
        "logp": 0.0,
        "temp": 1.0,
        "eps": 0.0,
        "v": v,
        "bonus": 0.0,
        "post": False,
        "pot_frac": None,
        "facing_heat": False,
        "premium": False,
        "to_call": to_call,
        "check_legal": check_legal,
    }


def _adv(steps, train_delta, lam=0.95, gamma=1.0):
    rows = learnable_returns(
        steps, train_delta, 1000.0, gamma, lam, train_delta=train_delta,
    )
    return rows


def test_locked_magnitudes():
    assert FOLD_PENALTY == -0.02
    assert FREE_CHECK_FOLD_PENALTY == -0.20
    assert CHECK_BONUS == 0.01
    assert abs(FREE_CHECK_FOLD_PENALTY / FOLD_PENALTY - 10.0) < 1e-9
    assert abs(CHECK_BONUS / abs(FOLD_PENALTY) - 0.5) < 1e-9
    # Opposite of the locked order would be a free-check fold that is milder than R1.
    assert abs(FREE_CHECK_FOLD_PENALTY) > abs(FOLD_PENALTY)
    assert 0 < CHECK_BONUS < abs(FOLD_PENALTY)


def test_ordinary_fold_is_r1_only():
    rew = shape_step_reward(FOLD, 100, False)
    assert rew == FOLD_PENALTY and rew < 0
    assert rew != FREE_CHECK_FOLD_PENALTY
    rows = _adv([_step(FOLD, 100, False)], 0)
    assert abs(rows[0][8] - FOLD_PENALTY) < 1e-9
    # toCall > 0 does not pick up R2 even if the legal list also says check.
    assert shape_step_reward(FOLD, 100, True) == FOLD_PENALTY


def test_free_check_fold_is_r2_and_larger():
    rew = shape_step_reward(FOLD, 0, True)
    assert rew == FREE_CHECK_FOLD_PENALTY
    assert abs(rew) > abs(FOLD_PENALTY)
    ordinary = _adv([_step(FOLD, 100, False)], 0)[0][8]
    free = _adv([_step(FOLD, 0, True)], 0)[0][8]
    assert abs(free) > abs(ordinary)
    # Opposite: toCall = 0 but check is not legal, so this is not R2.
    assert shape_step_reward(FOLD, 0, False) == FOLD_PENALTY


def test_check_beats_fold_on_the_same_spot():
    check = shape_step_reward(CHECK_CALL, 0, True)
    fold = shape_step_reward(FOLD, 0, True)
    assert check == CHECK_BONUS and check > 0
    assert fold < check
    # Same terminal chips. Shaping is the only difference.
    adv_c = _adv([_step(CHECK_CALL, 0, True)], 100)[0][7]
    adv_f = _adv([_step(FOLD, 0, True)], 100)[0][7]
    assert adv_c > adv_f
    # Opposite: a call (toCall > 0) is not paid the check bonus.
    assert shape_step_reward(CHECK_CALL, 50, False) == 0.0


def test_positive_ev_raise_beats_fold():
    # +50 chips = +0.05 GAE on the last step. λ = 0.95 backs 0.0475 to the raise.
    # R1 is −0.02. 0.0475 > −0.02. A fold penalty of −0.05 would fail this.
    raise_rows = _adv([
        _step(RAISE, 100, False),
        _step(CHECK_CALL, 50, False),
    ], 50)
    fold_rows = _adv([_step(FOLD, 100, False)], 0)
    adv_raise = raise_rows[0][7]
    adv_fold = fold_rows[0][7]
    print(f"acceptance +EV adv(raise)={adv_raise:.6f} adv(fold)={adv_fold:.6f}")
    assert adv_raise > adv_fold, "magnitudes FAIL: +EV raise does not beat R1 fold"
    assert adv_raise > 0 and adv_fold < 0
    # Opposite: a −5bb terminal is worse than folding under R1. Raise does not always win.
    lose_rows = _adv([
        _step(RAISE, 100, False),
        _step(CHECK_CALL, 50, False),
    ], -500)
    assert lose_rows[0][7] < fold_rows[0][7]


def test_no_counterfactual_fold_path():
    root = Path(__file__).resolve().parent
    needles = ("counterfactual", "what_if_fold", "whatif_fold", "cf_fold", "fold_cf")
    for path in root.glob("*.py"):
        if path.name.startswith("test_"):
            continue
        text = path.read_text(encoding="utf-8").lower()
        for needle in needles:
            assert needle not in text, f"{path.name} contains {needle}"
    # The taken action is the only label. A raise is not also charged a fold penalty.
    assert shape_step_reward(RAISE, 100, True) == 0.0
    rows = _adv([_step(RAISE, 100, False)], 0)
    assert abs(rows[0][8]) < 1e-12


def test_roll_mbb_stays_raw():
    delta = -250
    assert raw_mbb(delta) == delta * 10.0
    assert shape_step_reward(FOLD, 0, True) == FREE_CHECK_FOLD_PENALTY
    assert raw_mbb(delta) == -2500.0
    src = Path(__file__).with_name("train.py").read_text(encoding="utf-8")
    assert "roll[ident].append(raw_mbb(d))" in src
    assert "raw_mbb(d + " not in src
    assert "raw_mbb(train_d)" in src


def test_gae_does_not_dump_the_hand_on_t0():
    # Two decisions. Only the second carries the chip. V is nonzero so a dump
    # on t = 0 would move the advantage. λ = 0.95, γ = 1.
    rewards = [0.0, 0.4]
    values = [0.5, 0.25]
    adv, ret = generalized_advantage(rewards, values, gamma=1.0, lam=0.95)
    # t=1: δ = 0.4 - 0.25 = 0.15
    # t=0: δ = 0 + 0.25 - 0.5 = -0.25; gae = -0.25 + 0.95*0.15 = -0.1075
    assert abs(adv[1] - 0.15) < 1e-9
    assert abs(adv[0] - (-0.1075)) < 1e-9
    dumped, _ = generalized_advantage([0.4, 0.4], values, gamma=1.0, lam=0.95)
    assert abs(dumped[0] - adv[0]) > 1e-6
    rows = _adv([
        _step(RAISE, 100, False, v=0.5),
        _step(CHECK_CALL, 40, False, v=0.25),
    ], 400, lam=0.95)
    assert abs(rows[0][7] - adv[0]) < 1e-6
    assert abs(rows[1][7] - adv[1]) < 1e-6
    # γ = 1: V after the hand is 0, so the last return is the terminal reward.
    assert abs(rows[1][8] - 0.4) < 1e-6
    assert abs(ret[1] - 0.4) < 1e-9


def test_one_gru_and_gelu():
    net = PokerNet(feat_dim())
    layers = recurrent_layers(net)
    assert len(layers) == 1
    assert isinstance(layers[0], nn.GRU)
    assert layers[0].num_layers == 1
    assert not any(isinstance(m, nn.LSTM) for m in net.modules())
    assert any(isinstance(m, nn.GELU) for m in net.modules())
    assert not any(isinstance(m, nn.ReLU) for m in net.modules())
    body = Path(__file__).with_name("model.py").read_text(encoding="utf-8")
    forward = body.split("def forward", 1)[1].split("class ContinuousMLP", 1)[0]
    assert "relu" not in forward.lower()
    assert "gelu" in forward.lower()
    assert net.hidden == HIDDEN == 128
    assert sum(p.numel() for p in net.parameters()) == trunk_param_count(120, 128)


def test_hand_hidden_resets_between_hands():
    torch.manual_seed(0)
    net = PokerNet(feat_dim(), 32).eval()
    pop = Population()
    for i in range(6):
        pop.put("learn", i, LearnableActor(net))
    carried = fresh = None
    for seed in range(8):
        seating = [("learn", i) for i in range(6)]
        rng = random.Random(seed)
        first = play_tables(pop, [seating], rng, 1.0, 0.0, False, True)
        long = None
        for seat_traj in first["traj"][0]:
            if len(seat_traj) >= 2:
                long = seat_traj
                break
        if long is None:
            continue
        feats = np.stack([step["f"] for step in long])
        with torch.no_grad():
            _lg, _sz, seq_v, h_end = net(torch.from_numpy(feats).unsqueeze(0))
            _lg1, _sz1, alone, _ = net(torch.from_numpy(feats[1:2]))
        values = [step["v"] for step in long]
        if max(abs(float(seq_v[0, t]) - values[t]) for t in range(len(long))) > 1e-4:
            raise AssertionError("stored values are not the h=0 sequence")
        if abs(float(alone[0]) - values[1]) < 1e-3:
            continue
        second = play_tables(pop, [seating], random.Random(seed + 100), 1.0, 0.0, False, True)
        nxt = None
        for seat_traj in second["traj"][0]:
            if seat_traj:
                nxt = seat_traj[0]
                break
        assert nxt is not None
        with torch.no_grad():
            _lg2, _sz2, v_fresh, _ = net(torch.from_numpy(np.asarray(nxt["f"])).unsqueeze(0))
            _lg3, _sz3, v_carry, _ = net(torch.from_numpy(np.asarray(nxt["f"])).unsqueeze(0), h_end)
        fresh = abs(float(v_fresh[0]) - nxt["v"])
        carried = abs(float(v_carry[0]) - float(v_fresh[0]))
        assert fresh < 1e-4
        if carried > 1e-3:
            return
    raise AssertionError("did not observe a hand where reset and carry disagree")


def test_legal_mask_zeros_illegal_classes():
    logits = torch.tensor([[5.0, 0.0, 3.0, 1.0]])
    mask = torch.tensor([[False, True, True, False]])
    probs = legal_behavior_probs(logits, mask, 1.0, 0.0)
    assert float(probs[0, 0]) == 0.0
    assert float(probs[0, 3]) == 0.0
    assert float(probs[0, 1]) > 0.0 and float(probs[0, 2]) > 0.0
    # Opposite: with the mask open, fold is allowed to carry probability.
    open_mask = torch.tensor([[True, True, True, True]])
    opened = behavior_probs(logits, open_mask, 1.0, 0.0)
    assert float(opened[0, 0]) > 0.0


def test_fold_dist_abort_and_heat_default_off():
    streak, decision = observe_fold_window(6_000_000, [0.90, 0.04, 0.04, 0.02], 2)
    assert decision is not None
    assert decision["stop_reason"] == "fold_dist_abort"
    assert decision["tippable"] is False and decision["write_export"] is False
    assert decision["exit_code"] != 0
    # Opposite: a healthy window clears the streak and does not stop.
    streak, decision = observe_fold_window(6_000_000, [0.50, 0.20, 0.20, 0.10], 2)
    assert streak == 0 and decision is None
    # Under 5M even a hot window does not stop on the third hit... K=3 at 4M:
    streak, decision = observe_fold_window(4_000_000, [0.90, 0.04, 0.04, 0.02], 2)
    assert decision is None
    assert heat_applied(0.0) is False
    assert heat_applied(None) is False
    # Opposite: a positive bias is visible, but it is not the default.
    assert heat_applied(0.15) is True
    logits = torch.zeros(2, 4, requires_grad=True)
    mask = torch.ones(2, 4, dtype=torch.bool)
    loss = heat_fold_loss(logits, mask, 0.0, torch.ones(2))
    assert float(loss.detach()) == 0.0
    src = Path(__file__).with_name("train.py").read_text(encoding="utf-8")
    assert "default=0.0" in src
    assert "if heat_applied(heat_b):" in src


def test_resume_refuses_mlp_checkpoint():
    out = tempfile.mkdtemp(prefix="v11mlp_")
    latest = Path(out) / "latest.pt"
    torch.save({
        "arch": "poker-v11",
        "version": "v11",
        "d_in": 120,
        "feat_bump": 0,
        "nets": [{
            "pi.weight": torch.zeros(4, HIDDEN),
            "size.weight": torch.zeros(2, HIDDEN),
            "fc1.weight": torch.zeros(256, 120),
            "fc2.weight": torch.zeros(256, 256),
        }],
    }, latest)
    proc = subprocess.run(
        [sys.executable, "train.py", "--resume", "--hands", "2", "--out", out,
         "--no-v8", "--no-discrete"],
        capture_output=True, text=True, cwd=str(Path(__file__).resolve().parent),
    )
    text = proc.stdout + proc.stderr
    assert proc.returncode != 0
    assert "GRU" in text or "MLP" in text


def _node(js, expr):
    script = (
        "const m=require(" + json.dumps(js) + ");"
        "const out=(" + expr + ");"
        "console.log(JSON.stringify(out));"
    )
    path = "/tmp/_rnn_node.js"
    open(path, "w").write(script)
    return json.loads(subprocess.check_output(["node", path], text=True))


def test_js_gelu_and_rnn_parity_and_export_budget():
    torch.manual_seed(7)
    net = PokerNet(feat_dim(), HIDDEN).eval()
    xs = torch.linspace(-4, 4, 41)
    with torch.no_grad():
        ref = torch.nn.functional.gelu(xs)
    ckpt = "/tmp/gru_parity.pt"
    torch.save({
        "state_dict": net.state_dict(),
        "d_in": feat_dim(),
        "hidden": HIDDEN,
        "seats": 6,
        "arch": "poker-v11",
        "version": "v11",
        "trunk": "gru",
    }, ckpt)
    js = "/tmp/gru_parity.js"
    _ck, size = cont_export.export(ckpt, js, sig=6)
    kib = size / 1024.0
    assert kib <= cont_export.AGX_SOURCE_CAP_KIB
    vec = xs.tolist()
    open("/tmp/_gelu_in.json", "w").write(json.dumps(vec))
    gelu = _node(js, "m.gelu_(require('/tmp/_gelu_in.json'))")
    err = float(np.max(np.abs(np.array(gelu) - ref.numpy())))
    assert err < 1e-5, err
    seq = torch.randn(1, 4, feat_dim())
    with torch.no_grad():
        lg, sz, _v, _h = net(seq)
        h = None
        hs = []
        for t in range(4):
            _a, _b, _c, h = net(seq[:, t], h)
            hs.append(h[0].tolist())
    open("/tmp/_seq_in.json", "w").write(json.dumps(seq[0].tolist()))
    fwd = _node(js, "m.forwardSeq_(require('/tmp/_seq_in.json'))")
    assert fwd is not None
    h_err = float(np.max(np.abs(np.array(fwd["h"]) - np.array(hs))))
    l_err = float(np.max(np.abs(np.array(fwd["l"][-1]) - lg[0, -1].numpy())))
    assert h_err < 1e-4, h_err
    assert l_err < 1e-4, l_err
    # One-step is the T=1 prefix, not a different cell.
    one = _node(js, "m.forwardSeq_([require('/tmp/_seq_in.json')[0]])")
    assert abs(one["h"][0][0] - hs[0][0]) < 1e-4
    # Recompute matches the live engine on a played hand, in JS and in Python.
    rng = random.Random(3)
    g = play_hand(6, 1, rng)
    live = {s: [] for s in range(6)}
    s, v, m = next(g)
    checked = 0
    try:
        while checked < 6:
            live[s].append(featurize(v).copy())
            seq_py = decision_sequence(v)
            assert np.allclose(seq_py, np.stack(live[s]), atol=1e-5)
            open("/tmp/_one_view.json", "w").write(json.dumps(v))
            js_seq = _node(js, "m.decisionSeq_(require('/tmp/_one_view.json'))")
            assert np.allclose(seq_py, np.array(js_seq, dtype=np.float64), atol=1e-4)
            checked += 1
            s, v, m = g.send(sample_action(rng, v, m))
    except StopIteration:
        pass
    assert checked >= 1
    view = {
        "legal": ["fold", "call", "raise", "allin"],
        "canRaise": True,
        "toCall": 100,
        "pot": 150,
        "minRaiseTo": 200,
        "maxRaiseTo": 10000,
        "me": {"bet": 0, "stack": 10000},
    }
    open("/tmp/_nan_view.json", "w").write(json.dumps(view))
    nan_act = _node(
        js,
        "({a:m.classify_([NaN,0,0,0],[0,0],require('/tmp/_nan_view.json')),"
        "p:m.passive_(require('/tmp/_nan_view.json'))})",
    )
    assert nan_act["a"]["type"] == nan_act["p"]["type"]
    assert nan_act["a"]["type"] != "raise"
    # Opposite: finite logits that prefer a legal raise are not forced passive.
    raised = _node(
        js,
        "m.classify_([-1,-1,5,-1],[0,0],require('/tmp/_nan_view.json'))",
    )
    assert raised["type"] in ("raise", "bet")
    thrown = _node(js, "m.act(null)")
    assert thrown["type"] in ("check", "fold", "call", "allin")
    # Illegal class cannot win: fold is off when it is absent from legal.
    free = dict(view, toCall=0, legal=["check", "bet", "allin"])
    open("/tmp/_free_view.json", "w").write(json.dumps(free))
    forced = _node(js, "m.classify_([9,-1,-1,-1],[0,0],require('/tmp/_free_view.json'))")
    assert forced["type"] != "fold"
    stats = cont_export.check(ckpt, js, n=40)
    assert stats["kib"] <= cont_export.AGX_SOURCE_CAP_KIB
    assert stats["ms_mean"] <= cont_export.AGX_ACT_MS_MEAN
    assert stats["ms_max"] <= cont_export.AGX_ACT_MS_WORST
    assert stats["views"] > 0
    print(
        f"AGX export {stats['kib']:.1f} KiB / {cont_export.AGX_SOURCE_CAP_KIB} KiB, "
        f"act mean {stats['ms_mean']:.3f} ms worst {stats['ms_max']:.3f} ms, "
        f"H={HIDDEN} gelu_err={err:.2e} h_err={h_err:.2e}"
    )


if __name__ == "__main__":
    test_locked_magnitudes()
    test_ordinary_fold_is_r1_only()
    test_free_check_fold_is_r2_and_larger()
    test_check_beats_fold_on_the_same_spot()
    test_positive_ev_raise_beats_fold()
    test_no_counterfactual_fold_path()
    test_roll_mbb_stays_raw()
    test_gae_does_not_dump_the_hand_on_t0()
    test_one_gru_and_gelu()
    test_hand_hidden_resets_between_hands()
    test_legal_mask_zeros_illegal_classes()
    test_fold_dist_abort_and_heat_default_off()
    test_resume_refuses_mlp_checkpoint()
    test_js_gelu_and_rnn_parity_and_export_budget()
    print("rnn fold ok")
