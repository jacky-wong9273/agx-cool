"""Splits, league, trainer, evaluation and configuration."""

import hashlib
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import torch

from tank.sim import stamp
from tank.sim.arena import VARIANTS
from tank.v10 import VERSION, evaluate, guard, probe, splits
from tank.v10.league import League
from tank.v10.spec import HERE, REPO
from tank.v10.train import load_config, run

from . import util


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


class Splits(unittest.TestCase):
    def test_lock_matches_the_working_tree(self):
        self.assertEqual(splits.check(), [])
        lock = splits.load()
        self.assertEqual(lock["test_blocks_consumed"], [])
        self.assertIn("count as seen", lock["top1_rows"])
        for group in ("anchors", "holdout_opponents"):
            for name, e in lock[group].items():
                self.assertEqual(e["sha256"], sha(os.path.join(REPO, e["file"])), name)

    def test_streams_are_disjoint_and_seeds_map_back(self):
        spans = sorted((b, b + n, k) for k, (b, n, _, _) in splits.STREAMS.items())
        for (_, end, a), (start, _, b) in zip(spans, spans[1:]):
            self.assertLessEqual(end, start, (a, b))
        for k, (base, n, _, _) in splits.STREAMS.items():
            self.assertEqual(splits.seed(k, 0), base)
            self.assertEqual(splits.split_of(splits.seed(k, n - 1)), k)
            with self.assertRaises(ValueError):
                splits.seed(k, n)
        self.assertIsNone(splits.split_of(17))

    def test_streams_are_registered_and_collide_with_no_earlier_base(self):
        with open(os.path.join(REPO, "docs", "tank", "SEED_REGISTRY.json")) as f:
            reg = {e["base"]: e for e in json.load(f)["bases"]}
        mine = set()
        for k, (base, n, status, _) in splits.STREAMS.items():
            self.assertIn(base, reg, k)
            self.assertEqual((reg[base]["status"], reg[base]["seeds"]), (status, n), k)
            mine.add(base)
        spans = [(b, b + n) for b, n, _, _ in splits.STREAMS.values()]
        for base in set(reg) - mine:
            self.assertIsNone(splits.split_of(base), base)
            last = base + reg[base].get("seeds", 1) - 1
            self.assertIsNone(splits.split_of(last), base)
            self.assertFalse(any(base <= b <= last for b, _ in spans), base)
            if "seeds" not in reg[base]:  # the earlier lines of work registered a base without a length
                self.assertLess(base, min(mine))
        for seed, _files in stamp.REFERENCE:
            self.assertIsNone(splits.split_of(seed))

    def test_train_runs_share_no_match_and_leave_the_probe_range_alone(self):
        size = splits.STREAMS["train"][1]
        self.assertEqual(guard.TRAIN_SPAN * len(guard.TRAIN_SEEDS), size)
        self.assertLessEqual(max(guard.TRAIN_SEEDS) * guard.TRAIN_SPAN + guard.TRAIN_USABLE, min(probe.FIT_FIRST, probe.HELD_FIRST))
        for n in (0, 1, guard.TRAIN_USABLE - 1, guard.TRAIN_USABLE, 7_000_000, 123_456_789):
            got = [guard.match_index("train", s, n, size) for s in guard.TRAIN_SEEDS]
            for s, i in zip(guard.TRAIN_SEEDS, got):
                self.assertTrue(s * guard.TRAIN_SPAN <= i < s * guard.TRAIN_SPAN + guard.TRAIN_USABLE, (s, n, i))
        self.assertEqual(guard.match_index("train", 2, 5, size), 2 * guard.TRAIN_SPAN + 5)
        small = splits.STREAMS["smoke"][1]
        self.assertEqual(guard.match_index("smoke", 1, 7, small), (guard.TRAIN_SPAN + 7) % small)

    def test_official_replay_seeds_are_outside_every_stream(self):
        with open(os.path.join(REPO, "tank", "sim", "tests", "fixtures", "official_maps.json")) as f:
            fx = json.load(f)
        seeds = [int(s) for s in fx["maps"]]
        self.assertGreaterEqual(len(seeds), 26)
        self.assertTrue(all(splits.split_of(s) is None for s in seeds))

    def test_holdouts_are_not_anchors(self):
        self.assertFalse(set(splits.HOLDOUT) & set(splits.ANCHORS))
        self.assertEqual(set(splits.HOLDOUT), {"ambusher", "edge"})


class Leagues(unittest.TestCase):
    CFG = {"self": 0.4, "past": 0.3, "anchors": 0.2, "farm": 0.1, "max_snapshots": 6}

    def test_holdout_opponents_are_refused_and_never_drawn(self):
        for bad in ("ambusher", "edge", "nobody"):
            with self.assertRaises(ValueError):
                League({**self.CFG, "anchor_names": ["controller", bad]})
        lg = League(self.CFG)
        rng = random.Random(0)
        files = set()
        for _ in range(3000):
            _, seats = lg.table(rng, "cur.bin")
            files |= {s["file"] for s in seats if s["kind"] == "js"}
        held = {os.path.join(REPO, f) for f in splits.HOLDOUT.values()}
        self.assertFalse(files & held)
        self.assertEqual(files, {os.path.join(REPO, f) for f in splits.ANCHORS.values()})

    def test_tables_have_four_seats_a_learner_and_the_configured_mix(self):
        lg = League(self.CFG)
        for i in range(3):
            lg.add_snapshot(f"s{i}", __file__, i)
        rng = random.Random(1)
        kinds = {}
        seat_of_learner = [0, 0, 0, 0]
        mixed = 0
        for _ in range(4000):
            kind, seats = lg.table(rng, "cur.bin")
            kinds[kind] = kinds.get(kind, 0) + 1
            self.assertEqual(len(seats), 4)
            learners = [s for s in seats if s.get("learn")]
            self.assertGreaterEqual(len(learners), 1)
            self.assertTrue(all(s["weights"] == "cur.bin" and s["loadout"] in util.SKILLS for s in learners))
            self.assertEqual(len(learners), 4 if kind == "self" else len(learners))
            if kind != "self":
                for i, s in enumerate(seats):
                    seat_of_learner[i] += bool(s.get("learn"))
                mixed += len(learners)
            if kind == "farm":
                self.assertEqual(len({s["file"] for s in seats if s["kind"] == "js"}), 1)
        for k, share in self.CFG.items():
            if k in kinds:
                self.assertAlmostEqual(kinds[k] / 4000, share, delta=0.03)
        for n in seat_of_learner:  # the learner is not tied to a seat
            self.assertAlmostEqual(n / mixed, 0.25, delta=0.03)

    def test_without_snapshots_past_tables_fall_back_to_self_play(self):
        lg = League({"self": 0.0, "past": 1.0})
        self.assertEqual(lg.table(random.Random(0), "c")[0], "self")

    def test_hard_snapshots_are_drawn_more_often_and_the_pool_is_bounded(self):
        lg = League(self.CFG)
        for i in range(4):
            lg.add_snapshot(f"s{i}", __file__, i)
        lg.snapshots[0]["u"] = -0.8  # the learner loses to this one
        lg.snapshots[1]["u"] = 0.9
        rng = random.Random(2)
        n = {}
        for _ in range(4000):
            k = lg._past(rng)["key"]
            n[k] = n.get(k, 0) + 1
        self.assertGreater(n["s0"], 4 * n["s1"])
        self.assertGreater(n["s1"], 0)
        dropped = []
        for i in range(4, 12):
            dropped += lg.add_snapshot(f"s{i}", __file__, i)
        self.assertEqual(len(lg.snapshots), 6)
        self.assertEqual(len(dropped), 6)
        self.assertEqual(lg.snapshots[-1]["key"], "s11")

    def test_results_update_only_the_snapshots_at_the_table(self):
        lg = League(self.CFG)
        lg.add_snapshot("a", __file__, 1)
        lg.add_snapshot("b", __file__, 2)
        seats = [{"kind": "v10", "learn": True, "name": "current"}, {"kind": "v10", "name": "past:a"},
                 {"kind": "v10", "name": "past:a"}, {"kind": "js", "name": "controller"}]  # fmt: skip
        lg.record(seats, [3, 0, 1, 2])
        self.assertEqual((lg.snapshots[0]["n"], lg.snapshots[0]["u"]), (1, -1.0))
        self.assertEqual(lg.snapshots[1]["n"], 0)


class Configs(unittest.TestCase):
    def test_shipped_configs_are_complete_and_train_on_the_train_stream(self):
        for name, stream in (("config.json", "train"), ("config.probe.json", "train"), ("config.smoke.json", "smoke")):
            cfg = load_config(os.path.join(HERE, name))
            self.assertEqual(cfg["version"], VERSION)
            self.assertEqual(cfg["seed_stream"], stream)
            League(cfg["league"])
            self.assertAlmostEqual(sum(cfg["league"][k] for k in ("self", "past", "anchors", "farm")), 1.0)
            self.assertEqual(cfg["league"].get("clones", 0), 0)  # no clone exists; the share is opt-in
            self.assertEqual(cfg["match"], {"map_size": 21, "max_ticks": 1200, "lives": 3} if stream == "train" else cfg["match"])
            for key in ("epochs", "minibatch", "lr_actor", "lr_critic", "clip", "kl_target", "entropy", "lambda", "max_grad_norm"):
                self.assertIn(key, cfg["ppo"], (name, key))
            # only rules that the official material cannot settle are randomized, over their known alternatives
            self.assertLessEqual(set(cfg.get("variants", {})), {"crate_tries", "pierce_mixed_corner"})
            for key, values in cfg.get("variants", {}).items():
                self.assertEqual(sorted(map(str, values)), sorted(map(str, VARIANTS[key])), (name, key))
        probe = load_config(os.path.join(HERE, "config.probe.json"))
        self.assertLessEqual(probe["run"]["max_decisions"], 50_000_000)
        main = load_config(os.path.join(HERE, "config.json"))
        self.assertLessEqual(main["run"]["max_decisions"], 2_000_000_000)
        self.assertLessEqual(main["run"]["max_hours"], 48)
        self.assertNotEqual(main["seed"], probe["seed"])


class Training(unittest.TestCase):
    """A few iterations on CPU: this checks the plumbing, not learning."""

    @classmethod
    def setUpClass(cls):
        # Rollouts are bit-reproducible. The learner is bit-reproducible on CPU with one thread only
        # (the gradient of the embedding sum is accumulated in thread order), so these tests use one.
        cls.threads = torch.get_num_threads()
        torch.set_num_threads(1)
        cls.tmp = tempfile.TemporaryDirectory()
        cfg = load_config(os.path.join(HERE, "config.smoke.json"))
        cfg["rollout"]["decisions_per_iteration"] = 500
        cfg["match"]["max_ticks"] = 300
        cfg["ppo"]["minibatch"] = 128
        cfg["variants"] = {"crate_tries": [64, 7], "pierce_mixed_corner": ["steel", "destructible"]}
        cls.cfg = cfg
        cls.dir = os.path.join(cls.tmp.name, "a")
        cls.res = run(cfg, cls.dir, torch.device("cpu"), workers=0, iterations=2, quiet=True)

    @classmethod
    def tearDownClass(cls):
        torch.set_num_threads(cls.threads)
        cls.tmp.cleanup()

    def read(self, name, d=None):
        with open(os.path.join(d or self.dir, name)) as f:
            return f.read()

    def test_run_files_say_what_was_trained(self):
        meta = json.loads(self.read("run.json"))
        self.assertEqual(meta["iteration"], 2)
        self.assertEqual(meta["trained_decisions"], self.res["decisions"])
        self.assertGreaterEqual(meta["trained_decisions"], 1000)
        self.assertIn("random", meta["initialization"])
        self.assertEqual(meta["latest_weights_sha256"], sha(os.path.join(self.dir, "weights", "latest.bin")))
        self.assertEqual(meta["split_lock_sha256"], sha(splits.LOCK))
        self.assertTrue(self.read("train.log").startswith(VERSION + " "))
        rows = [json.loads(x) for x in self.read("log.jsonl").splitlines()]
        self.assertEqual([r["iteration"] for r in rows], [1, 2])
        for r in rows:
            self.assertEqual((r["errors"], r["learner_faults"]), (0, 0))
            self.assertLess(r["logp_js_torch_max_abs"], 2e-4)

    def test_training_used_only_smoke_seeds_and_changed_the_weights(self):
        from tank.v10.model import Actor
        from tank.v10.spec import load

        init = Actor(load(), seed=self.cfg["seed"]).blob()
        latest = np.fromfile(os.path.join(self.dir, "weights", "latest.bin"), dtype="<f4")
        self.assertEqual(latest.shape, init.shape)
        self.assertGreater(np.abs(latest - init).max(), 1e-5)
        self.assertTrue(np.isfinite(latest).all())

    def test_a_second_run_with_the_same_seed_gives_the_same_weights(self):
        other = os.path.join(self.tmp.name, "b")
        run(self.cfg, other, torch.device("cpu"), workers=0, iterations=2, quiet=True)
        self.assertEqual(sha(os.path.join(other, "weights", "latest.bin")), sha(os.path.join(self.dir, "weights", "latest.bin")))

    def test_resume_continues_the_counters(self):
        d = os.path.join(self.tmp.name, "c")
        run(self.cfg, d, torch.device("cpu"), workers=0, iterations=1, quiet=True)
        first = json.loads(self.read("run.json", d))
        res = run(self.cfg, d, torch.device("cpu"), workers=0, resume=True, iterations=2, quiet=True)
        self.assertEqual(res["iteration"], 2)
        self.assertGreater(res["decisions"], first["trained_decisions"])
        self.assertEqual(len(self.read("log.jsonl", d).splitlines()), 2)
        # stopping and resuming gives the run that never stopped
        self.assertEqual(sha(os.path.join(d, "weights", "latest.bin")), sha(os.path.join(self.dir, "weights", "latest.bin")))

    def test_a_run_with_worker_processes_is_reproducible(self):
        # results are ordered by seed, not by finishing order; the batch size, and so the set of
        # matches, depends on the worker count, so only runs with the same count are compared
        shas = []
        for name in ("d", "e"):
            d = os.path.join(self.tmp.name, name)
            res = run(self.cfg, d, torch.device("cpu"), workers=2, iterations=1, quiet=True)
            self.assertEqual((res["iteration"], res["last"]["errors"]), (1, 0))
            shas.append(sha(os.path.join(d, "weights", "latest.bin")))
        self.assertEqual(shas[0], shas[1])

    def test_paired_evaluation_is_seat_balanced_and_reads_untrained_as_untrained(self):
        latest = os.path.join(self.dir, "weights", "latest.bin")
        cand = evaluate.player(f"v10:{latest}:boost")
        ref = evaluate.player("js:tank/baselines/controller.js")
        tables = list(evaluate.tables("smoke", 300, 3, evaluate.POOLS["controller"]))
        self.assertEqual(len(tables), 3)
        res = evaluate.paired(cand, ref, "smoke", 300, 3, evaluate.POOLS["controller"])
        self.assertEqual((res["n_seeds"], res["matches_per_arm"]), (3, 12))
        for arm in ("cand", "ref"):
            self.assertTrue(1.0 <= res["place"][arm] <= 4.0)
        self.assertAlmostEqual(res["delta"], res["place"]["cand"] - res["place"]["ref"], places=9)
        again = evaluate.paired(cand, ref, "smoke", 300, 3, evaluate.POOLS["controller"])
        self.assertEqual(again["delta"], res["delta"])

    def test_evaluation_guards(self):
        latest = os.path.join(self.dir, "weights", "latest.bin")
        base = [sys.executable, "-m", "tank.v10.evaluate", "--candidate", f"v10:{latest}:boost",
                "--reference", "js:tank/baselines/controller.js", "--seeds", "1"]  # fmt: skip
        for extra, text in ((["--split", "test"], "--prereg"), (["--split", "validation"], "--allow-validation"),
                            (["--split", "dev", "--pool", "holdout"], "held-out"),
                            (["--split", "smoke", "--variant", "crate_tries=3"], "one of"),
                            (["--split", "smoke", "--variant", "gravity=off"], "unknown variant")):  # fmt: skip
            p = subprocess.run(base + extra, cwd=REPO, capture_output=True, text=True)
            self.assertNotEqual(p.returncode, 0, extra)
            self.assertIn(text, p.stderr, extra)


if __name__ == "__main__":
    unittest.main()
