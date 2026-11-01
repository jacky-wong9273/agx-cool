"""v11 checks: unit fix (V11-M4). Run as `python3 test_v11.py`."""
import json
from pathlib import Path

import bootstrap  # noqa: F401
from escalators import adjust_escalator_weights
from league import observe_table, pfsp_weights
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


if __name__ == "__main__":
    test_raw_mbb_is_platform_mbb()
    test_observe_table_is_100x_v10()
    test_pfsp_weights_identical_on_the_v10_final_table()
    test_train_default_pfsp_scale_is_rescaled()
    print("v11 ok")
