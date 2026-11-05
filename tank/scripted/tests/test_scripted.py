"""Tests for the scripted line. Fast by default; ``TANK_V812_TREE`` adds the trainer freeze check.

    python3 -m unittest tank.scripted.tests.test_scripted -v
"""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path

import numpy as np

from tank.scripted.build import DEFAULTS_SPEECH, render_sc
from tank.scripted.checks import callcheck, quickjs_budget, record
from tank.scripted.cmaes import CMA
from tank.scripted.harness import HERE, Bridge, play
from tank.scripted.params import DEFAULTS, SPACE, decode, encode
from tank.scripted.pool import ROSTER, SC, sc


class Frozen(unittest.TestCase):
    def test_engine_and_bots_unchanged(self):
        doc = json.loads((HERE / "engine" / "FROZEN.json").read_text())
        for name, row in doc["files"].items():
            got = hashlib.sha256((HERE / "engine" / name).read_bytes()).hexdigest()
            self.assertEqual(got, row["sha256"], name)
        for name, digest in doc["bots"].items():
            got = hashlib.sha256((HERE / "bots" / name).read_bytes()).hexdigest()
            self.assertEqual(got, digest, name)
        self.assertTrue(doc["bots"]["v7.js"].startswith("f3cc65aa"))

    @unittest.skipUnless(os.environ.get("TANK_V812_TREE"), "set TANK_V812_TREE to a train/tank-v8.12 checkout")
    def test_harness_matches_trainer(self):
        from tank.scripted.freeze_check import main

        self.assertEqual(main(["--seeds", "1"]), 0)


class Candidates(unittest.TestCase):
    def test_files_match_manifest_and_params(self):
        out = HERE / "candidates"
        manifest = json.loads((out / "manifest.json").read_text())
        for name, row in manifest["candidates"].items():
            got = hashlib.sha256((out / f"{name}.js").read_bytes()).hexdigest()
            self.assertEqual(got, row["sha256"], name)
            self.assertTrue(row["ok"], name)
        params = json.loads((HERE.parents[1] / "docs/tank/traces/sc1_params.json").read_text())["params"]
        self.assertEqual(render_sc(params, "sc1"), (out / "sc1.js").read_text())


class Params(unittest.TestCase):
    def test_defaults_round_trip(self):
        self.assertEqual(decode(encode(DEFAULTS)), DEFAULTS)

    def test_space_matches_sc_js(self):
        src = SC.read_text()
        for k in SPACE:
            self.assertIn(f"  {k.name}: ", src, k.name)

    def test_decode_clips(self):
        p = decode(np.full(len(SPACE), 5.0))
        self.assertEqual(p["starSteps"], 999)
        self.assertEqual(p["fireRange"], 12)
        p = decode(np.full(len(SPACE), -5.0))
        self.assertEqual(p["fireRange"], 2)
        self.assertEqual(p["dodge"], 0)


class Cma(unittest.TestCase):
    def test_sphere(self):
        es = CMA(np.full(6, 0.9), 0.3, seed=3)
        for _ in range(80):
            xs = es.ask()
            es.tell(xs, [float(np.sum((x - 0.2) ** 2)) for x in xs])
        self.assertLess(float(np.max(np.abs(es.mean - 0.2))), 0.02)

    def test_state_round_trip(self):
        es = CMA(np.zeros(4), 0.2, seed=1)
        xs = es.ask()
        es.tell(xs, [float(np.sum(x**2)) for x in xs])
        again = CMA.from_state(json.loads(json.dumps(es.state())))
        np.testing.assert_allclose(again.ask(), es.ask())


class Modules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.ctrl_calls = Path(cls.tmp.name) / "ctrl.jsonl"
        cls.v7_calls = Path(cls.tmp.name) / "v7.jsonl"
        record(ROSTER["controller"], 6, cls.ctrl_calls, seed_base=92_000_000)
        record(ROSTER["v7"], 3, cls.v7_calls, seed_base=92_100_000)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_sc_defaults_are_controller(self):
        for calls in (self.ctrl_calls, self.v7_calls):
            res = callcheck(calls, Path(ROSTER["controller"].file), SC)
            self.assertGreater(res["calls"], 300)
            self.assertEqual(res["mismatches"], 0, res["first_mismatches"])
            self.assertEqual(res["throws_a"] + res["throws_b"], 0)

    def test_render_keeps_behaviour(self):
        params = {"fireRange": 9.5, "turnAware": 1, "holdR": 3.25, "starSteps": 999, "lineStep": 3}
        with tempfile.TemporaryDirectory() as tmp:
            built = Path(tmp) / "built.js"
            built.write_text(render_sc(params, DEFAULTS_SPEECH))
            res = callcheck(self.ctrl_calls, SC, built)
            self.assertGreater(res["mismatches"], 0)  # sc.js at its defaults is not the tuned file
            src_with = callcheck(self.ctrl_calls, built, SC, params)
            self.assertEqual(src_with["mismatches"], 0, src_with["first_mismatches"])

    def test_budget(self):
        res = quickjs_budget(SC.read_text(), self.ctrl_calls, {"turnAware": 1, "coverWait": 1, "lowRetreatHp": 1})
        self.assertTrue(res["ok"], res["checks"])


class Harness(unittest.TestCase):
    def test_seeded_random_bots_replay(self):
        b = Bridge()
        try:
            bots = [ROSTER["rusher"], ROSTER["sniper"], ROSTER["ambusher"], sc("sc")]
            a = play(b, bots, 12345)
            c = play(b, bots, 12345)
        finally:
            b.close()
        self.assertEqual(a["seats"], c["seats"])
        self.assertEqual([s["loadout"] for s in a["seats"]], ["boost", "pierce", "cloak", "shield"])

    def test_same_module_twice_has_two_states(self):
        b = Bridge()
        try:
            m = play(b, [ROSTER["v7"], ROSTER["v7"], ROSTER["v7"], ROSTER["controller"]], 61_000_000, ticks=200)
        finally:
            b.close()
        self.assertEqual(len({b2 for b2 in b.slots.values()}), 4)
        self.assertEqual(sum(s["errors"] for s in m["seats"]), 0)


if __name__ == "__main__":
    unittest.main()
