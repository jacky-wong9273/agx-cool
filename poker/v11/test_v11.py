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
from league import (
    V10_LIVE_CANDIDATES,
    best_fid,
    find_checkpoint,
    league_insert,
    observe_table,
    pfsp_weights,
    resume_hands_mismatch,
)
from pilot_compare import drop_v10x5_decision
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
    assert PE.MAIN_PANELS == ("h1v7x5", "v8x5", "v10x5", "mixed5", "esc5x5")
    assert PE.DIAG_PANELS == ("discrete_v1x5", "esc3x5", "esc4x5")
    assert "esc5x5" not in PE.DIAG_PANELS and "v10x5" in PE.MAIN_PANELS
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
        assert sum(row["behaviour"][p]["premium_first_action_folds"] for p in PE.MAIN_PANELS) == 0
        assert Path(HERE / row["path"]).exists() or Path(row["path"]).exists()
    scores = [r["score"] for r in b["league_best"]]
    assert scores == sorted(scores, reverse=True)
    header = (Path(out) / "panel.csv").read_text().splitlines()[0].split(",")
    assert header[:4] == ["table_hands", "eval", "stage", "net"] and "mixed5_cpv" in header
    assert "esc5x5_pf" in header and "diag_premium_folds" in header and "discrete_v1x5_pf" in header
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


def _deduped_csv(path):
    raw = path.read_text()
    text = PE.dedupe_appended_csv(raw)
    lines = text.splitlines()
    header = lines[0].split(",")
    rows = [line.split(",") for line in lines[1:]]
    return raw, header, rows


def _confirm_row(header, rows, hands, net):
    idx = {name: i for i, name in enumerate(header)}
    hits = [
        row for row in rows
        if row[idx["stage"]] == "confirm"
        and row[idx["table_hands"]] == str(hands)
        and row[idx["net"]] == net
    ]
    assert len(hits) == 1, (hands, net, len(hits))
    return idx, hits[0]


def _paired_from_row(idx, row, names):
    return [
        {"mbb": float(row[idx[f"{name}_d"]]), "se": float(row[idx[f"{name}_se"]])}
        for name in names
    ]


def test_amendment_b_split_gate_and_five_panel_mean():
    """B1/B2/B6 on the logged A2 net2@2M confirm and the A1 net5@2M confirm.

    Reads panel.csv after the f111a25 double-append is deduped. Does not
    write a snapshot and does not treat composite LCB as a tip.
    """
    import inspect

    comp_names = PE.MAIN_PANELS
    diag_names = PE.DIAG_PANELS
    assert comp_names == ("h1v7x5", "v8x5", "v10x5", "mixed5", "esc5x5")
    assert "weight" not in inspect.signature(PE.composite).parameters
    synthetic = [
        {"mbb": 100.0, "se": 10.0},
        {"mbb": 50.0, "se": 10.0},
        {"mbb": 0.0, "se": 10.0},
        {"mbb": -20.0, "se": 10.0},
        {"mbb": -80.0, "se": 20.0},
    ]
    five = PE.composite(synthetic)
    four = PE.composite(synthetic[:4])
    assert abs(five["mbb"] - (sum(r["mbb"] for r in synthetic) / 5.0)) < 1e-12
    assert abs(five["mbb"] - four["mbb"]) > 1.0
    assert abs(five["se"] - (math.sqrt(sum(r["se"] ** 2 for r in synthetic)) / 5.0)) < 1e-12

    raw_a2, header, rows = _deduped_csv(HERE / "runs/pilot_m7_A2/panel.csv")
    assert len(PE.dedupe_appended_csv(raw_a2).splitlines()) < len(raw_a2.splitlines())
    assert len(PE.dedupe_appended_csv(raw_a2).splitlines()) == len(set(PE.dedupe_appended_csv(raw_a2).splitlines()))
    assert PE.dedupe_appended_csv("h\na\nb\nh\na\nb\n") == "h\na\nb\n"
    eval_raw = (HERE / "runs/pilot_m7_A2/eval.csv").read_text()
    eval_deduped = PE.dedupe_appended_csv(eval_raw).splitlines()
    assert eval_raw.splitlines().count(eval_raw.splitlines()[0]) == 2
    assert eval_deduped.count(eval_deduped[0]) == 1

    idx, net2 = _confirm_row(header, rows, 2_000_000, "net2")
    beh, missing = PE.premium_folds_from_panel_csv_row(header, net2, tuple(comp_names) + tuple(diag_names))
    assert missing == ()
    gates = PE.split_fold_gates(beh, comp_names, diag_names)
    assert gates["composite_premium_folds"] == 0
    assert gates["diag_premium_folds"] == 4
    assert int(net2[idx["premium_folds"]]) == 4 and net2[idx["gate"]] == "0"
    assert PE.premium_folds(beh) == 4
    assert gates["pool_admit"] is True
    assert gates["tip_fold_hard_ok"] is True
    assert PE.TIP_EXPORT is False
    logged = _paired_from_row(idx, net2, comp_names)
    logged_five = PE.composite(logged)
    logged_four = PE.composite(logged[:4])
    assert abs(logged_four["mbb"] - 829.7) < 0.1
    assert abs(logged_four["lcb90"] - 669.6) < 0.15
    assert abs(logged_five["lcb90"] - (-18.2)) < 0.15
    assert abs(logged_five["mbb"] - logged_four["mbb"]) > 100.0
    # The old summed gate kept this confirm out, so no snapshot file exists.
    assert list((HERE / "runs/pilot_m7_A2/snapshots").glob("net2_h2000000*")) == []
    league = []
    kept, _evicted = league_insert(
        league, {"score": logged_five["lcb90"], "hands": 2_000_000, "net": 2, "path": None}, 3,
    )
    assert kept and league == [{
        "score": logged_five["lcb90"], "hands": 2_000_000, "net": 2, "path": None,
    }]
    assert league[0]["path"] is None
    assert best_fid("snap.pt") == "best:snap.pt"

    _raw_a1, header_a1, rows_a1 = _deduped_csv(HERE / "runs/pilot_m7_A1/panel.csv")
    idx1, net5 = _confirm_row(header_a1, rows_a1, 2_000_000, "net5")
    beh5, missing5 = PE.premium_folds_from_panel_csv_row(
        header_a1, net5, tuple(comp_names) + tuple(diag_names),
    )
    assert missing5 == ()
    blocked = PE.split_fold_gates(beh5, comp_names, diag_names)
    assert int(net5[idx1["v10x5_pf"]]) == 1
    assert blocked["composite_premium_folds"] == 1
    assert blocked["pool_admit"] is False
    assert blocked["tip_fold_hard_ok"] is False
    rejected = []
    if blocked["pool_admit"]:
        league_insert(rejected, {"score": 761.4, "hands": 2_000_000, "net": 5, "path": None}, 3)
    assert rejected == []

    partial = {p: {"premium_first_action_folds": 0} for p in comp_names if p != "esc5x5"}
    closed = PE.split_fold_gates(partial, comp_names, diag_names)
    assert closed["pool_admit"] is False and "esc5x5" in closed["missing_composite"]

    src = (HERE / "train.py").read_text()
    assert "PE.split_fold_gates" in src
    assert "gate = premium_fold_count(beh) == 0" not in src
    assert "tip.json" not in src
    assert 'payload["tippable"] = True' not in src
    assert "if PE.TIP_EXPORT:" in src


def test_b3_spearman_does_not_drop_v10x5():
    panels = list(PE.MAIN_PANELS)
    assert drop_v10x5_decision(4, 0.40, panels) is False
    assert panels == list(PE.MAIN_PANELS)
    assert "v10x5" in panels and "esc5x5" in panels and "mixed5" in panels
    assert drop_v10x5_decision(40, 0.10, panels) is False
    src = (HERE / "pilot_compare.py").read_text()
    assert 'remove("v10x5")' not in src
    assert "drop_v10x5_decision" in src


def test_b7_resume_does_not_extend_pilot_budget():
    why = resume_hands_mismatch(2_000_000, 20_000_000)
    assert why and "2000000" in why and "20000000" in why
    assert resume_hands_mismatch(20_000_000, 20_000_000) is None
    assert resume_hands_mismatch(None, 20_000_000) is None
    src = (HERE / "train.py").read_text()
    assert "resume_hands_mismatch" in src


if __name__ == "__main__":
    test_raw_mbb_is_platform_mbb()
    test_observe_table_is_100x_v10()
    test_pfsp_weights_identical_on_the_v10_final_table()
    test_train_default_pfsp_scale_is_rescaled()
    test_panel_names_and_ref()
    test_paired_and_composite_math()
    test_premium_fold_gate_counts_first_action_folds()
    test_amendment_b_split_gate_and_five_panel_mean()
    test_b3_spearman_does_not_drop_v10x5()
    test_b7_resume_does_not_extend_pilot_budget()
    test_main_v10_against_itself_is_exactly_zero()
    test_panel_port_reproduces_the_offline_evidence()
    test_trainer_wiring_has_no_greedy_key_and_pins_v10()
    test_trainer_smoke_writes_panel_artifacts()
    test_init_from_v10mix_loads_six_distinct_nets()
    test_running_adv_norm_moments()
    test_pilot_compare_pairs_arms_on_the_confirm_deals()
    print("v11 ok")
