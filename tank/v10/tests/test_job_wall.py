"""``max_hours`` is the elapsed time of this train process.

Job 142551 resumed ``runs/main1`` and the trainer exit summary was iteration
2125, 576,595,097 decisions, ``seconds`` 172868.1. ``48 * 3600`` is 172800, so
that restored total is already past the cap. The loop used to break on
``tr.seconds``. These tests resume a checkpoint that holds that total. The
clock is ``train._monotonic``. ``Trainer.step`` is replaced so the suite stays
on CPU and plays no matches. No farm checkpoint is read.
"""

import copy
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

import torch

from tank.v10 import export, guard
from tank.v10.spec import HERE
from tank.v10.train import Trainer, load_config, run


PRIOR = 172868.1  # job 142551 trainer exit summary
FARM_DECISIONS = 576_595_097
FARM_ITERATION = 2125
DECISION_CAP = 2_000_000_000
CKPT_KEYS = {
    "version", "iteration", "decisions", "matches", "seconds", "logged_round",
    "actor", "critic", "opt_a", "opt_c", "league", "rng", "np_rng", "torch_rng",
}


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


def _main_cfg():
    """Smoke-sized net, main-stage caps: 2e9 decisions and 48 hours.

    ``decision_cap`` on smoke is 400,000, so a smoke config cannot show the
    2e9 stop. The critic stays the smoke net. This is the loop, not a main run.
    """
    cfg = load_config(os.path.join(HERE, "config.smoke.json"))
    cfg["stage"] = "main"
    cfg["seed_stream"] = "train"
    cfg["seed"] = 1
    cfg["match"] = {"map_size": 21, "max_ticks": 1200, "lives": 3}
    cfg["run"] = {
        "iterations": 7630,
        "max_decisions": DECISION_CAP,
        "max_hours": 48,
        "checkpoint_every": 10,
    }
    return cfg


def _preflight(path, cfg):
    doc = {
        "passed": True,
        "stage": cfg["stage"],
        "hashes": guard.hashes(cfg),
        "host": {"hostname": guard.hostname(), "device": "cpu"},
        "created": "2026-11-23T00:00:00Z",
        "waived": {},
        "checks": {"gates": {"files": {}}},
    }
    with open(os.path.join(path, guard.PREFLIGHT), "w") as f:
        json.dump(doc, f)


def _step(calls, clock, add_decisions, add_seconds, after=None):
    def step(self):
        calls.append({
            "seconds": self.seconds,
            "decisions": self.decisions,
            "iteration": self.iteration,
            "wall": clock.now,
        })
        self.iteration += 1
        self.decisions += add_decisions
        self.matches += 1
        self.seconds += add_seconds
        if after is not None:
            after(len(calls))
        return {"iteration": self.iteration}

    return step


class ShippedCaps(unittest.TestCase):
    def test_the_caps_the_sbatch_and_the_seat_bars_stay(self):
        main = load_config(os.path.join(HERE, "config.json"))
        probe = load_config(os.path.join(HERE, "config.probe.json"))
        self.assertEqual(main["run"]["max_decisions"], DECISION_CAP)
        self.assertEqual(main["run"]["max_hours"], 48)
        self.assertEqual(main["run"]["iterations"], 7630)
        self.assertEqual(guard.decision_cap(main), DECISION_CAP)
        self.assertEqual(probe["run"]["max_hours"], 6)
        self.assertEqual(probe["run"]["max_decisions"], 50_000_000)
        self.assertEqual(export.LIMITS["seat_cpu_s"], 5.0)
        self.assertEqual(export.LIMITS["call_ms"], 50.0)
        self.assertEqual(export.LIMITS["init_s"], 1.0)
        self.assertEqual(export.FACTOR, 4.8)
        self.assertEqual(export.CALLS, 600)
        with open(os.path.join(HERE, "train.sbatch"), newline="") as f:
            text = f.read()
        self.assertIn("#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL", text)
        self.assertIn('conda activate "${CONDA_ENV:-base}"\n', text)
        self.assertIn('cd "$REPO_ROOT"\n', text)
        self.assertNotIn("$HOME/anaconda3", text)
        self.assertNotIn("$HOME/tank", text)
        self.assertIn('EVAL="${EVAL:-1}"', text)
        self.assertIn('python3 -m tank.v10.train --config "$MAIN/config.json" --run "$MAIN" --resume', text)
        self.assertIn('python3 -m tank.v10.train --config "$MAIN/config.json" --run "$MAIN"\n', text)


class JobWall(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.threads = torch.get_num_threads()
        cls.rng = torch.get_rng_state().clone()
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.addClassCleanup(lambda: torch.set_num_threads(cls.threads))
        cls.addClassCleanup(lambda: torch.set_rng_state(cls.rng))
        cls.cfg = _main_cfg()
        cls.base = os.path.join(cls.tmp.name, "base")
        os.makedirs(cls.base)
        _preflight(cls.base, cls.cfg)
        tr = Trainer(cls.cfg, cls.base, torch.device("cpu"), workers=0)
        try:
            tr.save()
        finally:
            tr.close()
        with open(os.path.join(cls.base, "ckpt.pt"), "rb"):
            pass
        ck = torch.load(os.path.join(cls.base, "ckpt.pt"), map_location="cpu", weights_only=False)
        if set(ck) != CKPT_KEYS:
            raise AssertionError(sorted(set(ck) ^ CKPT_KEYS))

    def _cfg(self, max_hours=None):
        cfg = copy.deepcopy(self.cfg)
        if max_hours is not None:
            cfg["run"]["max_hours"] = max_hours
        return cfg

    def _dir(self, name, cfg, seconds, decisions, iteration):
        d = os.path.join(self.tmp.name, name)
        shutil.copytree(self.base, d)
        _preflight(d, cfg)
        path = os.path.join(d, "ckpt.pt")
        ck = torch.load(path, map_location="cpu", weights_only=False)
        self.assertEqual(set(ck), CKPT_KEYS)
        ck["seconds"] = seconds
        ck["decisions"] = decisions
        ck["iteration"] = iteration
        torch.save(ck, path)
        return d

    def _go(self, d, cfg, clock, step, iterations):
        with mock.patch("tank.v10.train._monotonic", clock), mock.patch.object(Trainer, "step", step):
            return run(cfg, d, torch.device("cpu"), workers=0, resume=True, iterations=iterations, quiet=True)

    def _ckpt(self, d):
        ck = torch.load(os.path.join(d, "ckpt.pt"), map_location="cpu", weights_only=False)
        self.assertEqual(set(ck), CKPT_KEYS)
        return ck

    def test_restored_seconds_past_48h_do_not_end_the_resume(self):
        cfg = self._cfg()
        self.assertEqual(cfg["run"]["max_hours"], 48)
        self.assertEqual(guard.decision_cap(cfg), DECISION_CAP)
        self.assertGreaterEqual(PRIOR, 48 * 3600)
        d = self._dir("budget", cfg, PRIOR, FARM_DECISIONS, FARM_ITERATION)
        clock = Clock()
        calls = []
        out = self._go(d, cfg, clock, _step(calls, clock, 1000, 10.0), FARM_ITERATION + 4)
        self.assertEqual(len(calls), 4)
        self.assertEqual(calls[0]["seconds"], PRIOR)
        self.assertEqual(calls[0]["iteration"], FARM_ITERATION)
        self.assertEqual(calls[0]["wall"], 0.0)
        self.assertTrue(all(c["wall"] == 0.0 for c in calls))
        expected = PRIOR
        for _ in range(4):
            expected += 10.0
        ck = self._ckpt(d)
        self.assertEqual(ck["seconds"], expected)
        self.assertGreater(ck["seconds"], PRIOR)
        self.assertEqual(ck["decisions"], FARM_DECISIONS + 4000)
        self.assertEqual(ck["iteration"], FARM_ITERATION + 4)
        self.assertLess(ck["decisions"], DECISION_CAP)
        self.assertEqual(out["iteration"], FARM_ITERATION + 4)
        self.assertEqual(out["seconds"], round(expected, 1))
        self.assertEqual(out["job_wall_s"], 0.0)
        with open(os.path.join(d, "run.json")) as f:
            meta = json.load(f)
        self.assertEqual(meta["train_seconds"], round(expected, 1))

    def test_this_job_wall_stops_at_max_hours(self):
        cfg = self._cfg()
        hours = cfg["run"]["max_hours"]
        self.assertEqual(hours, 48)
        limit = hours * 3600
        d = self._dir("wall", cfg, PRIOR, FARM_DECISIONS, FARM_ITERATION)
        clock = Clock()
        calls = []

        def after(n):
            clock.now = float(limit - 1 if n == 1 else limit)

        out = self._go(d, cfg, clock, _step(calls, clock, 1000, 10.0, after), 7630)
        self.assertEqual([c["wall"] for c in calls], [0.0, float(limit - 1)])
        self.assertEqual(calls[0]["seconds"], PRIOR)
        self.assertGreaterEqual(calls[0]["seconds"], limit)
        self.assertEqual(clock.now, float(limit))
        expected = PRIOR + 10.0 + 10.0
        ck = self._ckpt(d)
        self.assertEqual(ck["seconds"], expected)
        self.assertGreater(ck["seconds"], PRIOR)
        self.assertEqual(ck["iteration"], FARM_ITERATION + 2)
        self.assertEqual(ck["decisions"], FARM_DECISIONS + 2000)
        self.assertLess(ck["decisions"], DECISION_CAP)
        self.assertLess(ck["iteration"], 7630)
        self.assertEqual(out["iteration"], FARM_ITERATION + 2)
        self.assertEqual(out["seconds"], round(expected, 1))
        self.assertEqual(out["job_wall_s"], float(limit))

    def test_two_billion_decisions_stop_with_the_wall_at_zero(self):
        cfg = self._cfg()
        seconds = 12345.5
        self.assertLess(seconds, 48 * 3600)
        d = self._dir("cap", cfg, seconds, DECISION_CAP, FARM_ITERATION)
        clock = Clock()
        calls = []
        out = self._go(d, cfg, clock, _step(calls, clock, 10, 10.0), 7630)
        self.assertEqual(calls, [])
        self.assertEqual(clock.now, 0.0)
        self.assertEqual(out["decisions"], DECISION_CAP)
        self.assertEqual(out["iteration"], FARM_ITERATION)
        self.assertEqual(out["job_wall_s"], 0.0)
        ck = self._ckpt(d)
        self.assertEqual(ck["seconds"], seconds)
        self.assertEqual(ck["decisions"], DECISION_CAP)
        self.assertEqual(ck["iteration"], FARM_ITERATION)

    def test_a_resume_past_48h_stops_when_decisions_reach_two_billion(self):
        cfg = self._cfg()
        d = self._dir("cross", cfg, PRIOR, DECISION_CAP - 10, FARM_ITERATION)
        clock = Clock()
        calls = []
        out = self._go(d, cfg, clock, _step(calls, clock, 10, 10.0), FARM_ITERATION + 6)
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["seconds"], PRIOR)
        self.assertEqual(calls[0]["decisions"], DECISION_CAP - 10)
        self.assertEqual(calls[0]["wall"], 0.0)
        self.assertEqual(clock.now, 0.0)
        ck = self._ckpt(d)
        self.assertEqual(ck["decisions"], DECISION_CAP)
        self.assertEqual(ck["seconds"], PRIOR + 10.0)
        self.assertEqual(ck["iteration"], FARM_ITERATION + 1)
        self.assertEqual(out["decisions"], DECISION_CAP)
        self.assertEqual(out["seconds"], round(PRIOR + 10.0, 1))
        self.assertEqual(out["job_wall_s"], 0.0)

    def test_max_hours_comes_from_the_config(self):
        cfg = self._cfg(max_hours=6)
        self.assertEqual(cfg["run"]["max_hours"], 6)
        seconds = 6 * 3600 + 100
        self.assertGreaterEqual(seconds, 6 * 3600)
        d = self._dir("probe-go", cfg, seconds, FARM_DECISIONS, FARM_ITERATION)
        clock = Clock()
        calls = []
        out = self._go(d, cfg, clock, _step(calls, clock, 10, 10.0), FARM_ITERATION + 2)
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0]["seconds"], seconds)
        self.assertEqual(out["job_wall_s"], 0.0)
        self.assertEqual(self._ckpt(d)["seconds"], seconds + 20.0)

        d = self._dir("probe-stop", cfg, seconds, FARM_DECISIONS, FARM_ITERATION)
        clock = Clock()
        calls = []

        def hit_six(_n):
            clock.now = float(6 * 3600)

        out = self._go(d, cfg, clock, _step(calls, clock, 10, 10.0, hit_six), 7630)
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["wall"], 0.0)
        self.assertEqual(clock.now, float(6 * 3600))
        self.assertEqual(out["iteration"], FARM_ITERATION + 1)
        self.assertEqual(out["job_wall_s"], float(6 * 3600))
        self.assertEqual(self._ckpt(d)["seconds"], seconds + 10.0)
        self.assertLess(self._ckpt(d)["decisions"], DECISION_CAP)


if __name__ == "__main__":
    unittest.main()
