"""Seating, PFSP weights, the confirmed league, and a short mixed table with 0 illegal actions."""
import random

import bootstrap  # noqa: F401
from actors import (
    FrozenContinuousActor,
    FrozenDiscreteActor,
    LearnableActor,
    Population,
    RuleActor,
    load_continuous,
    load_discrete,
)
from league import (
    DISCRETE_CANDIDATES,
    V8_CANDIDATES,
    counter_semantics,
    find_checkpoint,
    league_insert,
    pair_tables,
    pfsp_weights,
)
from model import PokerNet
from features import feat_dim
from tables import play_tables


def test_pair_seats_each_learner_once():
    rng = random.Random(0)
    for _ in range(50):
        a, b = pair_tables(rng, ["h1v7", "v8"], [1.0, 3.0])
        assert len(a) == 6 and len(b) == 6
        learns = [i for kind, i in a + b if kind == "learn"]
        frozen = [i for kind, i in a + b if kind == "frozen"]
        assert sorted(learns) == [0, 1, 2, 3, 4, 5]
        assert len(frozen) == 6
        assert set(frozen) <= {"h1v7", "v8"}


def test_pfsp_prefers_the_opponent_that_beats_us():
    stats = {
        "easy": {"hands": 100, "sum_mbb": 5000.0, "losses": 10},
        "hard": {"hands": 100, "sum_mbb": -8000.0, "losses": 90},
        "new": {"hands": 0, "sum_mbb": 0.0, "losses": 0},
    }
    w = pfsp_weights(stats, ["easy", "hard", "new"], floor=0.05, power=1.0, mbb_scale=100.0)
    assert w[1] > w[0] * 5
    assert abs(w[2] - 1.0) < 1e-9


def test_counters_match_the_10m_budget():
    c = counter_semantics(20_000_000)
    assert c["seat_hands_per_bot"] == 10_000_000
    assert c["learnable_seat_hands"] == 60_000_000
    assert c["frozen_seat_hands"] == 60_000_000
    assert c["table_hands"] == 20_000_000


def test_discrete_buckets_are_the_old_pot_fractions():
    from actors import discrete_mask_and_targets
    view = {
        "toCall": 100, "pot": 150, "minRaiseTo": 200, "maxRaiseTo": 10000,
        "canRaise": True, "me": {"bet": 0, "stack": 10000},
        "legal": ["fold", "call", "raise", "allin"],
    }
    mask, targets = discrete_mask_and_targets(view)
    assert targets[2] == 225 and targets[3] == 350 and targets[4] == 600
    assert mask[0] and mask[1] and mask[2] and mask[5]
    # A cover jam has no sized bucket. All-in stays on.
    jam = dict(view, canRaise=False, toCall=10000, minRaiseTo=10000, maxRaiseTo=10000)
    jam["me"] = {"bet": 0, "stack": 10000}
    mask, targets = discrete_mask_and_targets(jam)
    assert targets == {} and mask[5] and mask[2] is False


def test_smoke_export_is_marked_not_a_tip():
    text = open("export/smoke_gaussian_net0.js", encoding="utf-8").read(600)
    assert "poker-v10" in text and "NOT A TIP" in text


def test_league_keeps_global_top_k_by_confirm_lcb():
    league = []
    rows = [
        {"score": 10.0, "hands": 100, "net": 0, "path": "a"},
        {"score": 30.0, "hands": 200, "net": 1, "path": "b"},
        {"score": 20.0, "hands": 300, "net": 1, "path": "c"},
    ]
    for row in rows:
        assert league_insert(league, row, 3) == (True, [])
    assert [r["path"] for r in league] == ["b", "c", "a"]
    kept, evicted = league_insert(league, {"score": 15.0, "hands": 400, "net": 2, "path": "d"}, 3)
    assert kept and [r["path"] for r in evicted] == ["a"]
    assert league_insert(league, {"score": 15.0, "hands": 500, "net": 3, "path": "e"}, 3) == (False, [])
    assert [r["path"] for r in league] == ["b", "c", "d"]


def test_mixed_table_zero_illegal():
    pop = Population()
    for i in range(6):
        pop.put("learn", i, LearnableActor(PokerNet(feat_dim(), 256).eval()))
    pop.put("frozen", "h1v7", RuleActor())
    v8 = find_checkpoint("", V8_CANDIDATES)
    disc = find_checkpoint("", DISCRETE_CANDIDATES)
    frozen_ids = ["h1v7"]
    if v8 and str(v8).endswith(".pt"):
        net, _ = load_continuous(v8)
        pop.put("frozen", "v8", FrozenContinuousActor(net, "v8"))
        frozen_ids.append("v8")
    if disc:
        net, _ = load_discrete(disc)
        pop.put("frozen", "discrete_v1", FrozenDiscreteActor(net, "discrete_v1"))
        frozen_ids.append("discrete_v1")
    rng = random.Random(1)
    seatings = []
    for _ in range(6):  # 6 pairs = 12 table-hands
        t0, t1 = pair_tables(rng, frozen_ids, [1.0] * len(frozen_ids))
        seatings += [t0, t1]
    result = play_tables(pop, seatings, rng, temp=1.2, eps=0.1, greedy=False, collect=True)
    assert result["decisions"] > 20
    assert result["learn_decisions"] > 0
    for delta in result["deltas"]:
        assert sum(delta) == 0
    print(
        f"mixed tables ok decisions={result['decisions']} "
        f"learn={result['learn_decisions']} frozen_pool={frozen_ids}"
    )


if __name__ == "__main__":
    test_pair_seats_each_learner_once()
    test_pfsp_prefers_the_opponent_that_beats_us()
    test_counters_match_the_10m_budget()
    test_discrete_buckets_are_the_old_pot_fractions()
    test_smoke_export_is_marked_not_a_tip()
    test_league_keeps_global_top_k_by_confirm_lcb()
    test_mixed_table_zero_illegal()
    print("league ok")
