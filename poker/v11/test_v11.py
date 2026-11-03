"""v11 checks: unit fix (M4), panel selection (M2), pinned MAIN v10 (M3), premium gate (M5).

Run as `python3 test_v11.py` from this folder.
"""
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import torch

import bootstrap  # noqa: F401
import panel_eval as PE
from escalators import adjust_escalator_weights
from league import V10_LIVE_CANDIDATES, find_checkpoint, observe_table, pfsp_weights
from reward_xform import raw_mbb

HERE = Path(__file__).resolve().parent


def _v10_observe_table(stats, seating, deltas):
    """The v10 body of league.observe_table, kept here as the reference."""
    frozen_ids = {fid for kind, fid in seating if kind == "frozen"}
    for seat, (kind, _fid) in enumerate(seating):
        if kind != "learn":
            continue
        d = float(deltas[seat])
        for fid in frozen_ids:
            st = stats.setdefault(fid, {"hands": 0, "sum_mbb": 0.0, "losses": 0})
            st["hands"] += 1
            st["sum_mbb"] += d / 10.0
            st["losses"] += 1 if d < 0 else 0


def test_raw_mbb_is_platform_mbb():
    # Review §1.5: -28,866 chips over 240 hands is -1,202.75 platform mbb/hand.
    assert abs(sum(raw_mbb(d) for d in [-28866] + [0] * 239) / 240 - (-1202.75)) < 1e-9
    assert raw_mbb(100) == 1000.0  # 1 BB = 1000 mbb
    assert raw_mbb(-1) == -10.0


def test_observe_table_is_100x_v10():
    seating = [("learn", 0), ("frozen", "h1v7"), ("learn", 1), ("frozen", "esc3"), ("frozen", "h1v7"), ("learn", 2)]
    deltas = [-350, 1200, 75, -600, -25, -300]
    new, old = {}, {}
    observe_table(new, seating, deltas)
    _v10_observe_table(old, seating, deltas)
    assert set(new) == set(old) == {"h1v7", "esc3"}
    for fid in new:
        assert new[fid]["hands"] == old[fid]["hands"] == 3
        assert new[fid]["losses"] == old[fid]["losses"] == 2
        assert abs(new[fid]["sum_mbb"] - 100.0 * old[fid]["sum_mbb"]) < 1e-9


def _weights(stats, ids, floor, power, scale, esc_floor, esc_cap):
    w = pfsp_weights(stats, ids, floor, power, scale)
    return adjust_escalator_weights(ids, w, stats, esc_floor, esc_cap)


def test_pfsp_weights_identical_on_the_v10_final_table():
    fx = json.loads((HERE / "fixtures/v10_latest_pfsp.json").read_text())
    args = fx["args"]
    old_stats = fx["pfsp"]
    ids = sorted(old_stats)
    assert len(ids) == 45 and args["pfsp_mbb_scale"] == 100.0
    new_stats = {
        fid: {"hands": st["hands"], "losses": st["losses"], "sum_mbb": st["sum_mbb"] * 100.0}
        for fid, st in old_stats.items()
    }
    old = _weights(old_stats, ids, args["pfsp_floor"], args["pfsp_power"], 100.0,
                   args["escalator_floor"], args["escalator_cap"])
    new = _weights(new_stats, ids, args["pfsp_floor"], args["pfsp_power"], 10000.0,
                   args["escalator_floor"], args["escalator_cap"])
    assert max(abs(x - y) for x, y in zip(old, new)) < 1e-12
    # Same check where the max(0, -mean) term is live (v10's final table never had a negative mean).
    synth_old = {"a": {"hands": 400, "sum_mbb": -9123.4, "losses": 260}, "esc4": {"hands": 40, "sum_mbb": -20000.0, "losses": 40}}
    synth_new = {k: dict(v, sum_mbb=v["sum_mbb"] * 100.0) for k, v in synth_old.items()}
    o = _weights(synth_old, ["a", "esc4"], 0.05, 1.0, 100.0, 0.40, 1.50)
    n = _weights(synth_new, ["a", "esc4"], 0.05, 1.0, 10000.0, 0.40, 1.50)
    assert max(abs(x - y) for x, y in zip(o, n)) < 1e-12
    assert o[0] > 0.05 + 260 / 400  # the mean term contributed


def test_train_default_pfsp_scale_is_rescaled():
    src = (HERE / "train.py").read_text()
    assert 'p.add_argument("--pfsp-mbb-scale", type=float, default=10000.0' in src


FROZEN = {
    "v8": str(HERE / "frozen/net1_h1440000_mbb+40.pt"),
    "discrete_v1": str(HERE / "frozen/net4_h14000_mbb+232.pt"),
    "v10_live": str(HERE / "frozen/v10_live_net3_h505000.pt"),
}


def _live_state():
    return torch.load(FROZEN["v10_live"], map_location="cpu", weights_only=False)["state_dict"]


def test_panel_port_reproduces_the_offline_evidence():
    # docs/poker/traces/pretrain_2026-10-31/behaviour_profile.json, LIVE net3_h505000 on
    # 5xH1-v7, review run-1 seed 91020001, 3,000 deals: mbb -580.1, se 132.1, VPIP 25.11,
    # committed/VPIP 11.19, premium folds 0.
    runner = PE.PanelRunner(FROZEN, ["h1v7x5"])
    h = runner.score({"live": _live_state()}, {"h1v7x5": (91020001, 3000)})["live"]["h1v7x5"]
    b = PE.behaviour(h)
    assert round(b["mbb"], 1) == -580.1 and round(b["se_dup"], 1) == 132.1
    assert round(b["vpip_pct"], 2) == 25.11 and round(b["committed_per_vpip_pct"], 2) == 11.19
    assert b["premium_first_action_folds"] == 0 and b["deals"] == 3000 and b["hands"] == 18000


def test_main_v10_against_itself_is_exactly_zero():
    runner = PE.PanelRunner(FROZEN, ["v10x5", "mixed5"])
    out = runner.score({"ref": _live_state()}, {"v10x5": (5, 40), "mixed5": (6, 40)})["ref"]
    assert float(np.abs(PE.per_deal(out["v10x5"])).max()) == 0.0
    pr = PE.paired(out["mixed5"], out["mixed5"])
    assert pr["mbb"] == 0.0 and pr["se"] == 0.0


def test_paired_and_composite_math():
    def fake(per_deal_mbb):
        h = np.zeros((len(per_deal_mbb) * 6, 8))
        h[:, PE.H_MBB] = np.repeat(per_deal_mbb, 6)
        return h
    cand, ref = fake(np.array([10.0, 30.0, 20.0, 40.0])), fake(np.array([0.0, 10.0, 10.0, 20.0]))
    pr = PE.paired(cand, ref)
    d = np.array([10.0, 20.0, 10.0, 20.0])
    assert abs(pr["mbb"] - 15.0) < 1e-12
    assert abs(pr["se"] - d.std(ddof=1) / 2.0) < 1e-12
    assert abs(pr["lcb90"] - (15.0 - 1.645 * pr["se"])) < 1e-12
    comp = PE.composite([{"mbb": 100.0, "se": 30.0}, {"mbb": -20.0, "se": 40.0}])
    assert abs(comp["mbb"] - 40.0) < 1e-12 and abs(comp["se"] - 25.0) < 1e-12
    assert abs(comp["lcb90"] - (40.0 - 1.645 * 25.0)) < 1e-12


def test_premium_fold_gate_counts_first_action_folds():
    h = np.zeros((12, 8))
    h[3, PE.H_PREM] = 1
    h[3, PE.H_PREM_FOLD] = 1
    h[7, PE.H_PREM] = 1
    b = PE.behaviour(h)
    assert b["premium_hands"] == 2 and b["premium_first_action_folds"] == 1
    assert PE.premium_folds({"a": b, "b": PE.behaviour(np.zeros((6, 8)))}) == 1
    assert PE.premium(("Q", "Q")) and PE.premium(("A", "K")) and PE.premium(("K", "A"))
    assert not PE.premium(("J", "J")) and not PE.premium(("A", "Q"))


def test_panel_names_and_ref():
    assert PE.panel_opponent("v10x5") == "v10_live" and PE.panel_opponent("h1v7x5") == "h1v7"
    assert PE.panel_opponent("mixed5") is None
    assert PE.MAIN_PANELS == ("h1v7x5", "v8x5", "v10x5", "mixed5")
    assert PE.panel_ids(["mixed5"]) == set(PE.MIXED_POOL)
    assert find_checkpoint("", V10_LIVE_CANDIDATES) is not None


def test_trainer_wiring_has_no_greedy_key_and_pins_v10():
    src = (HERE / "train.py").read_text()
    for gone in ("greedy_selfplay", "greedy_baseline", "spike_reason", "Random(777)", "--greedy-every", "--spike-mbb"):
        assert gone not in src, gone
    assert "base_ids.append(PE.REF_ID)" in src
    assert "raise SystemExit(\n        \"MAIN v10 (frozen/v10_live_net3_h505000.pt) not found" in src
    loop_end = src.index("panel_eval(final=True)")
    assert src.index("while st[\"hands\"] < target:") < loop_end
    assert src.index("if any(buf):\n    update(buf)") < loop_end


def test_trainer_smoke_writes_panel_artifacts():
    out = tempfile.mkdtemp(prefix="v11smoke_")
    proc = subprocess.run(
        [sys.executable, "train.py", "--hands", "48", "--panel-every", "24", "--panel-screen-deals", "4",
         "--panel-confirm-deals", "4", "--panel-diag-deals", "2", "--spike-min-hands", "0",
         "--ckpt-every", "48", "--device", "cpu", "--out", out],
        capture_output=True, text=True, cwd=str(HERE),
    )
    assert proc.returncode == 0, proc.stdout[-2000:] + proc.stderr[-2000:]
    log = proc.stdout.splitlines()
    assert log[0] == "======== VERSION poker-v11 ========"
    assert any(line.startswith("  PANEL h=24 eval=0") for line in log)
    b = json.loads((Path(out) / "best3.json").read_text())
    assert b["version"] == "v11" and b["arch"] == "poker-v11" and b["panel_evals"] == 2
    assert sorted(b["final_confirm"]) == [f"net{i}" for i in range(6)]
    assert "v10_live" in b["pool"] and len(b["league_best"]) <= 3
    for row in b["league_best"]:
        assert row["behaviour"] and set(row["panels"]) == set(PE.MAIN_PANELS)
        assert sum(v["premium_first_action_folds"] for v in row["behaviour"].values()) == 0
        assert Path(HERE / row["path"]).exists() or Path(row["path"]).exists()
    scores = [r["score"] for r in b["league_best"]]
    assert scores == sorted(scores, reverse=True)
    header = (Path(out) / "panel.csv").read_text().splitlines()[0].split(",")
    assert header[:4] == ["table_hands", "eval", "stage", "net"] and "mixed5_cpv" in header
    ck = torch.load(Path(out) / "latest.pt", map_location="cpu", weights_only=False)
    assert ck["arch"] == "poker-v11" and ck["panel_state"]["evals"] == 2
    assert math.isfinite(ck["panel_state"]["panel_s"])


def test_init_from_v10mix_loads_six_distinct_nets():
    ck = torch.load(HERE / "init/v10mix.pt", map_location="cpu", weights_only=False)
    assert ck["names"][0] == "v10_live_net3_h505000" and len(ck["nets"]) == 6
    live = _live_state()
    assert all(torch.equal(ck["nets"][0][k], live[k]) for k in live)
    w = [sd["proj.weight"] for sd in ck["nets"]]
    assert all(not torch.equal(w[i], w[j]) for i in range(6) for j in range(i + 1, 6))
    src = (HERE / "train.py").read_text()
    assert 'p.add_argument("--init-from", default=""' in src  # opt-in; Gaussian stays the default start


def test_running_adv_norm_moments():
    src = (HERE / "train.py").read_text()
    i = src.index("def running_adv_moments(")
    j = src.index("\ndef ", i + 1)
    ns = {"math": math}
    exec(src[i:j], ns)
    stat = {"m1": 0.0, "m2": 0.0, "n": 0}
    x = torch.tensor([1.0, 3.0])
    mean, std = ns["running_adv_moments"](stat, x, 0.99)
    assert abs(mean - 2.0) < 1e-9 and abs(std - 1.0) < 1e-9  # bias correction makes step 1 exact
    for _ in range(2000):
        mean, std = ns["running_adv_moments"](stat, torch.tensor([10.0, 14.0]), 0.99)
    assert abs(mean - 12.0) < 1e-3 and abs(std - 2.0) < 1e-2


def test_pilot_compare_pairs_arms_on_the_confirm_deals():
    base = Path(tempfile.mkdtemp(prefix="v11pilot_"))
    env = dict(__import__("os").environ, OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    common = ["--hands", "48", "--panel-every", "1000", "--panel-screen-deals", "4", "--panel-confirm-deals", "6",
              "--panel-diag-deals", "2", "--spike-min-hands", "0", "--device", "cpu"]
    for arm, extra in (("A0", []), ("A1", ["--adv-norm", "running"])):
        proc = subprocess.run([sys.executable, "train.py", *common, *extra, "--out", str(base / arm)],
                              capture_output=True, text=True, cwd=str(HERE), env=env)
        assert proc.returncode == 0, proc.stdout[-1500:] + proc.stderr[-1500:]
    out = base / "cmp.json"
    proc = subprocess.run([sys.executable, "pilot_compare.py", str(base / "A0"), str(base / "A1"),
                           "--fresh", "--fresh-deals", "4", "--out", str(out)],
                          capture_output=True, text=True, cwd=str(HERE), env=env)
    assert proc.returncode == 0, proc.stdout[-1500:] + proc.stderr[-1500:]
    rep = json.loads(out.read_text())
    assert rep["decision"]["adopt"] in ("A0", "A1")
    a1 = rep["arms"][1]
    assert set(a1["best_vs_A0"]["panels"]) == set(PE.MAIN_PANELS)
    assert a1["best_vs_A0"]["panels"]["mixed5"]["deals"] == 6
    assert "spearman_composite" in rep["fresh"] and len(rep["fresh"]["candidates"]) >= 2


if __name__ == "__main__":
    test_raw_mbb_is_platform_mbb()
    test_observe_table_is_100x_v10()
    test_pfsp_weights_identical_on_the_v10_final_table()
    test_train_default_pfsp_scale_is_rescaled()
    test_panel_names_and_ref()
    test_paired_and_composite_math()
    test_premium_fold_gate_counts_first_action_folds()
    test_main_v10_against_itself_is_exactly_zero()
    test_panel_port_reproduces_the_offline_evidence()
    test_trainer_wiring_has_no_greedy_key_and_pins_v10()
    test_trainer_smoke_writes_panel_artifacts()
    test_init_from_v10mix_loads_six_distinct_nets()
    test_running_adv_norm_moments()
    test_pilot_compare_pairs_arms_on_the_confirm_deals()
    print("v11 ok")
