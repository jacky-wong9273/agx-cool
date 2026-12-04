"""The pre-registered play check (tank/v10/playcheck.py, docs/tank/V10_CONTINUATION_CHECK.md)."""

import copy
import json
import os
import tempfile
import unittest

from tank.v10 import playcheck
from tank.v10.playcheck import arm, check_plan, decide, look, reading

from .util import weights_file

PLAN = {"split": "smoke", "z": 1.645, "looks": [3], "head_to_head": {"first": 9000, "seeds": 2},
        "pool": {"first": 9100, "seeds": 2, "pool": "calibration"}}  # fmt: skip
SHORT = {"map_size": 21, "max_ticks": 300, "lives": 3}


def plan(**change):
    p = copy.deepcopy(PLAN)
    p.update(change)
    return p


def res(delta, se, clean=True):
    return {"delta": delta, "se": se, "clean": clean}


class Plan(unittest.TestCase):
    def test_the_shipped_shape_passes(self):
        self.assertEqual(check_plan(PLAN, iterations=5, warmup=1), [])
        self.assertEqual(check_plan(plan(looks=[], split="dev"), interim=False), [])

    def test_what_the_check_rules_out(self):
        def bad(p, **kw):
            return check_plan(p, **{"iterations": 5, "warmup": 1, **kw})

        for split in ("validation", "test", "train", None):
            self.assertTrue(bad(plan(split=split)), split)
        for z in (1.0, 1.64, True, None):
            self.assertTrue(bad(plan(z=z)), z)
        self.assertTrue(bad(plan(pool={"first": 9001, "seeds": 2, "pool": "calibration"})))  # shares a seed with head_to_head
        self.assertTrue(bad(plan(pool={"first": 9100, "seeds": 2, "pool": "nope"})))
        self.assertTrue(bad(plan(head_to_head={"first": 9000, "seeds": 1})))
        self.assertTrue(bad(plan(head_to_head={"first": 99_999, "seeds": 2})))  # past the end of the smoke stream
        self.assertTrue(bad({k: v for k, v in PLAN.items() if k != "pool"}))
        self.assertTrue(bad(plan(looks=[1])))  # inside the critic warm-up
        self.assertTrue(bad(plan(looks=[5])))  # the end of the run is the final look
        self.assertTrue(bad(plan(looks=[4, 3])))
        self.assertTrue(bad(plan(futility_from=4)))
        self.assertEqual(bad(plan(futility_from=3)), [])
        self.assertTrue(check_plan(PLAN, interim=False))  # a fine-tune is read once
        self.assertTrue(check_plan(None))
        self.assertEqual(bad(plan(harm_z=2.576)), [])
        for hz in (1.0, True, None):
            self.assertTrue(bad(plan(harm_z=hz)), hz)
        self.assertTrue(check_plan(plan(looks=[], split="dev", harm_z=2.576), interim=False))  # no interim look uses it


class Decide(unittest.TestCase):
    def test_only_the_final_look_passes_and_only_on_a_head_to_head_gain(self):
        p = plan()
        gain = {"head_to_head": res(-0.06, 0.02), "pool": res(0.0, 0.01)}
        self.assertEqual(decide(p, gain, final=False)[0], "continue")
        self.assertEqual(decide(p, gain, final=True)[0], "pass")
        flat = {"head_to_head": res(-0.03, 0.02), "pool": res(-0.05, 0.01)}  # a pool gain alone does not pass
        self.assertEqual(decide(p, flat, final=True)[0], "fail")
        zero = {"head_to_head": res(0.0, 0.0), "pool": res(0.0, 0.0)}  # the start itself
        self.assertEqual(decide(p, zero, final=True)[0], "fail")
        self.assertEqual(decide(p, zero, final=False)[0], "continue")

    def test_harm_and_unclean_matches_stop_at_any_look(self):
        p = plan()
        worse_pool = {"head_to_head": res(-0.2, 0.02), "pool": res(0.04, 0.01)}
        self.assertEqual(decide(p, worse_pool, final=False)[0], "stop")
        self.assertEqual(decide(p, worse_pool, final=True)[0], "fail")
        worse_h2h = {"head_to_head": res(0.05, 0.02), "pool": res(0.0, 0.01)}
        self.assertEqual(decide(p, worse_h2h, final=False)[0], "stop")
        dirty = {"head_to_head": res(-0.2, 0.02, clean=False), "pool": res(0.0, 0.01)}
        self.assertEqual(decide(p, dirty, final=True)[0], "fail")
        self.assertIn("errors", decide(p, dirty, final=False)[1])

    def test_harm_z_sets_the_interim_stop_and_the_end_keeps_z(self):
        p = plan(harm_z=2.576)
        mild = {"head_to_head": res(-0.2, 0.02), "pool": res(0.02, 0.01)}  # 2 se worse on the pool
        self.assertEqual(decide(p, mild, final=False)[0], "continue")
        self.assertEqual(decide(plan(), mild, final=False)[0], "stop")
        self.assertEqual(decide(p, mild, final=True)[0], "fail")
        clear = {"head_to_head": res(-0.2, 0.02), "pool": res(0.03, 0.01)}
        self.assertEqual(decide(p, clear, final=False)[0], "stop")

    def test_futility_stops_only_where_the_plan_says(self):
        p = plan(futility_from=3)
        none = {"head_to_head": res(0.01, 0.02), "pool": res(0.0, 0.01)}
        self.assertEqual(decide(p, none, final=False, futility=False)[0], "continue")
        self.assertEqual(decide(p, none, final=False, futility=True)[0], "stop")
        some = {"head_to_head": res(-0.01, 0.02), "pool": res(0.0, 0.01)}
        self.assertEqual(decide(p, some, final=False, futility=True)[0], "continue")


class Play(unittest.TestCase):
    """Real matches, smoke seeds, 300 ticks."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.start = weights_file(cls.tmp.name, 3, "start.bin")
        cls.other = weights_file(cls.tmp.name, 4, "other.bin")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_start_against_itself_reads_zero_exactly_and_does_not_pass(self):
        out = os.path.join(self.tmp.name, "same")
        rec = look(PLAN, arm(self.start, name="start"), arm(self.start, name="run"), out, "000003", final=True, match=SHORT)
        for name in playcheck.READINGS:
            r = rec["readings"][name]
            self.assertEqual((r["delta"], r["sd"], r["n_seeds"]), (0.0, 0.0, 2), name)
            self.assertTrue(r["clean"])
        self.assertEqual(rec["readings"]["head_to_head"]["opponents"], "start")
        self.assertEqual(rec["readings"]["pool"]["opponents"], "calibration")
        self.assertEqual(rec["decision"], "fail")
        self.assertEqual(rec["weights_sha256"], rec["start_sha256"])
        with open(os.path.join(out, "look_000003.json")) as f:
            self.assertEqual(json.load(f), rec)

    def test_the_start_arm_is_played_once_and_a_look_resumes(self):
        out = os.path.join(self.tmp.name, "two")
        first = reading(PLAN, "head_to_head", arm(self.start, name="start"), arm(self.other), out, "a", match=SHORT)
        self.assertEqual(first["resumed_records"], 0)
        second = reading(PLAN, "head_to_head", arm(self.start, name="start"), arm(self.other), out, "b", match=SHORT)
        self.assertEqual(second["resumed_records"], 2)  # the start's two seeds, from head_to_head_start.rows.jsonl
        self.assertEqual(second["delta"], first["delta"])
        again = reading(PLAN, "head_to_head", arm(self.start, name="start"), arm(self.other), out, "b", match=SHORT)
        self.assertEqual(again["resumed_records"], 4)
        self.assertEqual(sorted(os.listdir(out)), ["head_to_head_a.rows.jsonl", "head_to_head_b.rows.jsonl",
                                                   "head_to_head_start.rows.jsonl"])  # fmt: skip
        with self.assertRaises(SystemExit):  # other weights under a tag already played are refused, not mixed
            reading(PLAN, "head_to_head", arm(self.start, name="start"), arm(self.start), out, "b", match=SHORT)


if __name__ == "__main__":
    unittest.main()
