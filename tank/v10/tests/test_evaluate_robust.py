"""Long paired evaluations: host restarts, recycled hosts, per-seed rows, resume and merge."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from tank.sim import stamp
from tank.sim.jshost import HostError
from tank.v10 import evaluate
from tank.v10.rollout import Host, Runner
from tank.v10.spec import REPO
from tank.v10.tests.util import weights_file

POOL = evaluate.POOLS["calibration"]
ENGINE_SHA = "0eee3c6f63aa11058b41a49bca674da87d2859e49676ee12543c7791e3f841a2"


def _strip(out: dict) -> dict:
    return {k: v for k, v in out.items() if k != "host_restarts"}


class Hosts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.w = weights_file(cls.tmp.name, 3)
        cls.cand = evaluate.player(f"v10:{cls.w}:boost:argmax")
        cls.tables = list(evaluate.tables("smoke", 910, 2, POOL))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def seats(self, i, rot=1):
        seed, opp = self.tables[i]
        seats = [evaluate.opponent(o) for o in opp]
        seats.insert(rot, dict(self.cand))
        return seed, seats

    def test_the_engine_files_are_unchanged(self):
        # the wrapper lives in tank/v10 so the simulator hash every evaluation records stays the same
        self.assertEqual(stamp.engine_sha(), ENGINE_SHA)

    def test_a_host_that_dies_mid_match_is_restarted_and_the_match_is_the_same(self):
        seed, seats = self.seats(0)
        clean = Runner({})
        try:
            want = clean.play(seed, seats, collect=False)
        finally:
            clean.close()
        r = Runner({}, retries=1)
        calls = {"n": 0}
        host = r.host
        real = host.multi

        def dying(ops):
            calls["n"] += 1
            if calls["n"] == 40:
                host.proc.kill()
                host.proc.wait()
            return real(ops)

        host.multi = dying
        try:
            got = r.play(seed, seats, collect=False)
        finally:
            r.close()
        self.assertEqual(len(got["host_restarts"]), 1)
        self.assertTrue(got["host_restarts"][0].startswith("host.js exited (code -9)"), got["host_restarts"][0])
        self.assertEqual(_strip(got), want)

    def test_retries_are_bounded(self):
        seed, seats = self.seats(0)
        r = Runner({}, retries=0, recycle=5)
        r.host.proc.kill()
        r.host.proc.wait()
        try:
            with self.assertRaisesRegex(HostError, "host.js exited"):
                r.play(seed, seats, collect=False)
        finally:
            r.close()

    def test_node_stderr_and_the_exit_code_are_in_the_error(self):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write('process.stderr.write("FATAL ERROR: heap limit\\n"); process.exit(134);\n')
        try:
            h = Host(script=f.name)
            with self.assertRaises(HostError) as ctx:
                h.rpc({"op": "put", "key": "k", "file": self.w})
            h.close()
        finally:
            os.remove(f.name)
        text = str(ctx.exception)
        self.assertTrue(text.startswith("host.js exited (code 134)"), text)
        self.assertIn("FATAL ERROR: heap limit", text)

    def test_an_error_reply_of_a_live_host_is_not_a_restart(self):
        r = Runner({}, retries=2)
        try:
            with self.assertRaises(HostError) as ctx:
                r.host.rpc({"op": "no-such-op"})
            self.assertFalse(str(ctx.exception).startswith("host.js exited"))
            self.assertIsNone(r.host.proc.poll())
        finally:
            r.close()

    def test_a_recycled_host_plays_the_same_matches(self):
        plain, fresh = Runner({}), Runner({}, recycle=1)
        try:
            for i in range(2):
                seed, seats = self.seats(i, rot=i)
                self.assertEqual(fresh.play(seed, seats, collect=False), plain.play(seed, seats, collect=False))
            self.assertEqual(fresh.recycled, 1)
            self.assertEqual(plain.recycled, 0)
        finally:
            plain.close()
            fresh.close()


class Rows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.a = evaluate.player(f"v10:{weights_file(cls.tmp.name, 1)}:boost:argmax")
        cls.b = evaluate.player(f"v10:{weights_file(cls.tmp.name, 2)}:boost:argmax")
        cls.whole = evaluate.paired(cls.a, cls.b, "smoke", 700, 4, POOL)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def report(self, res: dict, first: int, **extra) -> dict:
        return {"kind": "tank v10 paired evaluation", "version": "v", "split": "smoke", "pool": "calibration", "first": first,
                "sha256": {"candidate": "c", "reference": "r"}, "sim_sha256": ENGINE_SHA, "agent_js_sha256": "j",
                "variants": {}, "prereg": None, "block": None, **res, **extra}  # fmt: skip

    def test_rows_resume_after_a_torn_write_and_give_the_same_report(self):
        rows = os.path.join(self.tmp.name, "torn.rows.jsonl")
        first = evaluate.paired(self.a, self.b, "smoke", 700, 4, POOL, rows=rows)
        with open(rows) as f:
            lines = f.read().splitlines()
        self.assertEqual(json.loads(lines[0])["kind"], evaluate.ROWS_KIND)
        self.assertEqual(len(lines), 1 + 4 * 2)
        # the run died while writing its last record
        with open(rows, "w") as f:
            f.write("\n".join(lines[:-1]) + "\n" + lines[-1][: len(lines[-1]) // 2])
        again = evaluate.paired(self.a, self.b, "smoke", 700, 4, POOL, rows=rows)
        self.assertEqual(again["resumed_records"], 7)
        for k in ("delta", "sd", "se", "ub", "lb", "place", "errors", "faults", "forfeits", "place_by_opponent_present"):
            self.assertEqual(again[k], first[k], k)
            self.assertEqual(again[k], self.whole[k], k)
        with open(rows) as f:
            self.assertEqual(len(f.read().splitlines()), 1 + 4 * 2)

    def test_rows_of_another_comparison_are_refused(self):
        rows = os.path.join(self.tmp.name, "other.rows.jsonl")
        evaluate.paired(self.a, self.b, "smoke", 700, 2, POOL, rows=rows)
        with self.assertRaisesRegex(SystemExit, "another evaluation"):
            evaluate.paired(self.b, self.a, "smoke", 700, 2, POOL, rows=rows)
        with self.assertRaisesRegex(SystemExit, "another evaluation"):
            evaluate.paired(self.a, self.b, "smoke", 700, 3, POOL, rows=rows)

    def test_one_reference_arm_serves_several_candidates(self):
        played = evaluate.play_arms({"ref": self.b, "x": self.a, "y": self.b}, "smoke", 700, 4, POOL)
        x = evaluate.summarize(played["records"], "x", "ref")
        for k in ("delta", "sd", "ub", "place"):
            self.assertEqual(x[k], self.whole[k], k)
        y = evaluate.summarize(played["records"], "y", "ref")
        self.assertEqual((y["delta"], y["sd"]), (0.0, 0.0))

    def test_merged_chunks_are_the_single_run(self):
        lo = evaluate.paired(self.a, self.b, "smoke", 700, 2, POOL)
        hi = evaluate.paired(self.a, self.b, "smoke", 702, 2, POOL)
        m = evaluate.merge([self.report(hi, 702), self.report(lo, 700)])
        self.assertEqual((m["n_seeds"], m["matches_per_arm"], m["first"], m["contiguous"]), (4, 16, 700, True))
        for k in ("delta", "sd", "se", "ub", "lb"):
            self.assertAlmostEqual(m[k], self.whole[k], places=12, msg=k)
        for k in ("place", "win_rate", "mean_points"):
            for arm in ("cand", "ref"):
                self.assertAlmostEqual(m[k][arm], self.whole[k][arm], places=12, msg=k)
        self.assertEqual(m["errors"], self.whole["errors"])
        for arm, table in self.whole["place_by_opponent_present"].items():
            self.assertEqual(sorted(m["place_by_opponent_present"][arm]), sorted(table))
            for o, (mean, k) in table.items():
                self.assertEqual(m["place_by_opponent_present"][arm][o][1], k)
                # pooled from 4-decimal chunk means
                self.assertAlmostEqual(m["place_by_opponent_present"][arm][o][0], mean, delta=1e-4)

    def test_merge_refuses_overlaps_and_other_comparisons(self):
        lo = evaluate.paired(self.a, self.b, "smoke", 700, 2, POOL)
        with self.assertRaisesRegex(ValueError, "overlap"):
            evaluate.merge([self.report(lo, 700), self.report(lo, 701)])
        with self.assertRaisesRegex(ValueError, "sha256"):
            evaluate.merge([self.report(lo, 700), self.report(lo, 702, sha256={"candidate": "other", "reference": "r"})])
        with self.assertRaisesRegex(ValueError, "sim_sha256"):
            evaluate.merge([self.report(lo, 700), self.report(lo, 702, sim_sha256="0")])
        with self.assertRaisesRegex(ValueError, "test-split"):
            evaluate.merge([self.report(lo, 700, split="test"), self.report(lo, 702, split="test")])

    def test_the_merge_command_writes_the_pooled_report(self):
        docs = []
        for first, delta, sd in ((0, 0.03, 0.245), (200, -0.01, 0.25)):
            doc = self.report({"n_seeds": 200, "matches_per_arm": 800, "delta": delta, "sd": sd, "se": sd / 200 ** 0.5,
                               "ub": 0, "lb": 0, "place": {"cand": 1.1, "ref": 1.1}, "win_rate": {"cand": 0.9, "ref": 0.9},
                               "mean_points": {"cand": 36.0, "ref": 37.0}, "errors": {"cand": 0, "ref": 0},
                               "faults": {"cand": 0, "ref": 0}, "forfeits": {"cand": 0, "ref": 0},
                               "place_by_opponent_present": {"cand": {}, "ref": {}}, "seconds": 2209.0}, first)  # fmt: skip
            path = os.path.join(self.tmp.name, f"chunk{first}.json")
            with open(path, "w") as f:
                json.dump(doc, f)
            docs.append(path)
        out = os.path.join(self.tmp.name, "merged.json")
        p = subprocess.run([sys.executable, "-m", "tank.v10.evaluate", "--merge", *docs, "--out", out], cwd=REPO,
                           capture_output=True, text=True)  # fmt: skip
        self.assertEqual(p.returncode, 0, p.stderr)
        with open(out) as f:
            m = json.load(f)
        self.assertEqual(m["n_seeds"], 400)
        self.assertAlmostEqual(m["delta"], 0.01)
        ss = 199 * 0.245**2 + 200 * 0.02**2 + 199 * 0.25**2 + 200 * 0.02**2
        self.assertAlmostEqual(m["sd"], (ss / 399) ** 0.5)
        self.assertAlmostEqual(m["ub"], 0.01 + 1.645 * (ss / 399) ** 0.5 / 20)
        self.assertEqual([x["file"] for x in m["merged_files"]], ["chunk0.json", "chunk200.json"])


class _Tables:
    """A stand-in ``Pool`` that records the tables it is given and ranks seat order as the result."""

    tasks: list = []

    def __init__(self, *args, **kwargs):
        pass

    def run(self, tasks):
        _Tables.tasks = list(tasks)
        for t in tasks:
            yield {"tag": t["tag"], "seed": t["seed"], "placement": [0, 1, 2, 3], "errors": [], "faults": [0] * 4,
                   "left": [False] * 4, "points": [0] * 4}  # fmt: skip

    def close(self):
        pass


class Field(unittest.TestCase):
    """``--field``: the opponents are given players, and their bytes belong to the comparison."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.a = evaluate.player(f"v10:{weights_file(cls.tmp.name, 1)}:boost:argmax")
        cls.b = evaluate.player(f"v10:{weights_file(cls.tmp.name, 2)}:boost:argmax")
        cls.mirror = evaluate.field_roster([f"v10:{cls.b['weights']}:boost:argmax"])

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_one_player_fills_every_opponent_seat(self):
        self.assertEqual(self.mirror, {"f0": self.b})
        with mock.patch.object(evaluate, "Pool", _Tables):
            res = evaluate.paired(self.a, self.b, "smoke", 700, 3, ["f0"], field=self.mirror)
        self.assertEqual(len(_Tables.tasks), 3 * 2 * 4)
        for t in _Tables.tasks:
            arm, rot, opp = t["tag"]
            self.assertEqual(opp, ["f0"] * 3)
            self.assertEqual(t["seats"][rot], self.a if arm == "cand" else self.b)
            self.assertEqual([s for i, s in enumerate(t["seats"]) if i != rot], [self.b] * 3)
        self.assertEqual(res["place_by_opponent_present"]["cand"], {"f0": [2.5, 12]})

    def test_two_players_are_drawn_like_a_pool(self):
        two = evaluate.field_roster([f"v10:{self.a['weights']}:boost:argmax", f"v10:{self.b['weights']}:boost:argmax"])
        with mock.patch.object(evaluate, "Pool", _Tables):
            evaluate.play_arms({"cand": self.a}, "smoke", 700, 4, list(two), field=two)
        for (seed, opp), t in zip(evaluate.tables("smoke", 700, 4, ["f0", "f1"]), _Tables.tasks[::4]):
            self.assertEqual(t["tag"][2], opp)
            self.assertEqual([s["weights"] for i, s in enumerate(t["seats"]) if i != 0], [two[o]["weights"] for o in opp])
        with self.assertRaisesRegex(ValueError, "not in the field"):
            evaluate.play_arms({"cand": self.a}, "smoke", 700, 1, ["controller"], field=two)

    def test_rows_of_another_field_or_a_pool_are_refused(self):
        rows = os.path.join(self.tmp.name, "field.rows.jsonl")
        with mock.patch.object(evaluate, "Pool", _Tables):
            evaluate.paired(self.a, self.b, "smoke", 700, 2, ["f0"], rows=rows, field=self.mirror)
            again = evaluate.paired(self.a, self.b, "smoke", 700, 2, ["f0"], rows=rows, field=self.mirror)
            self.assertEqual(again["resumed_records"], 4)
            other = evaluate.field_roster([f"v10:{self.a['weights']}:boost:argmax"])
            with self.assertRaisesRegex(SystemExit, "another evaluation"):
                evaluate.paired(self.a, self.b, "smoke", 700, 2, ["f0"], rows=rows, field=other)
            argmax_b_as_sample = evaluate.field_roster([f"v10:{self.b['weights']}:boost:sample"])
            with self.assertRaisesRegex(SystemExit, "another evaluation"):
                evaluate.paired(self.a, self.b, "smoke", 700, 2, ["f0"], rows=rows, field=argmax_b_as_sample)
        pool_rows = os.path.join(self.tmp.name, "pool.rows.jsonl")
        with mock.patch.object(evaluate, "Pool", _Tables):
            evaluate.paired(self.a, self.b, "smoke", 700, 2, POOL, rows=pool_rows)
        with open(pool_rows) as f:
            self.assertNotIn("field", json.loads(f.readline())["identity"])

    def test_a_mirror_of_one_actor_against_itself_is_zero(self):
        res = evaluate.paired(self.b, self.b, "smoke", 700, 2, ["f0"], field=self.mirror)
        self.assertEqual((res["delta"], res["sd"]), (0.0, 0.0))
        self.assertEqual(res["place"]["cand"], res["place"]["ref"])
        # four copies of one argmax actor: every rotation is the same match, so a seed's value is its mean place
        self.assertLessEqual(res["place"]["ref"], 2.5)
        self.assertEqual(res["errors"], {"cand": 0, "ref": 0})

    def test_merge_refuses_another_field_and_keeps_the_field(self):
        res = {"n_seeds": 2, "matches_per_arm": 8, "delta": 0.0, "sd": 0.1, "se": 0.07, "ub": 0.1, "lb": -0.1,
               "place": {"cand": 2.5, "ref": 2.5}, "win_rate": {"cand": 0.25, "ref": 0.25}, "mean_points": {"cand": 1, "ref": 1},
               "errors": {"cand": 0, "ref": 0}, "faults": {"cand": 0, "ref": 0}, "forfeits": {"cand": 0, "ref": 0},
               "place_by_opponent_present": {"cand": {}, "ref": {}}}  # fmt: skip
        head = {"kind": "tank v10 paired evaluation", "version": "v", "split": "validation", "pool": "field",
                "field": ["v10:league.bin:boost:argmax"], "sha256": {"candidate": "c", "reference": "r", "field": ["r"]},
                "sim_sha256": ENGINE_SHA, "agent_js_sha256": "j", "variants": {}, "prereg": None, "block": None, **res}  # fmt: skip
        merged = evaluate.merge([{**head, "first": 0}, {**head, "first": 2}])
        self.assertEqual(merged["field"], head["field"])
        with self.assertRaisesRegex(ValueError, "field"):
            evaluate.merge([{**head, "first": 0}, {**head, "first": 2, "field": ["v10:snap.bin:boost:argmax"]}])
        with self.assertRaisesRegex(ValueError, "sha256"):
            evaluate.merge([{**head, "first": 0}, {**head, "first": 2, "sha256": {**head["sha256"], "field": ["s"]}}])
        with self.assertRaisesRegex(ValueError, "pool"):
            evaluate.merge([{**head, "first": 0}, {**head, "first": 2, "pool": "calibration", "field": None}])

    def test_the_command_refuses_a_field_and_a_pool_together(self):
        p = subprocess.run([sys.executable, "-m", "tank.v10.evaluate", "--candidate", "js:a.js", "--reference", "js:b.js",
                            "--field", "js:c.js", "--pool", "anchors"], cwd=REPO, capture_output=True, text=True)  # fmt: skip
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("--field replaces --pool", p.stderr)


if __name__ == "__main__":
    unittest.main()
