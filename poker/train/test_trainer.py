"""Trainer smokes: it starts, learns on a short run, writes checkpoints, and resumes.

Run: python3 -m unittest poker.train.test_trainer   (about three minutes on 4 CPU cores)
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import torch

from poker.train import actions as act
from poker.train.checkpoint import load, load_weights
from poker.train.config import preset
from poker.train.features import Encoder
from poker.train.model import batch_to_tensors, build_model
from poker.train.ppo import PPOLearner, assemble
from poker.train.selfplay import SelfPlayWorker, probe_observations
from poker.train.train import BANNER, main, make_model_config


def fold_probability(model, encoder: Encoder, observations: list[dict]) -> float:
    batch = encoder.encode_batch(observations)
    facing = batch["legal"][:, act.FOLD]
    with torch.no_grad():
        logits, _ = model(**batch_to_tensors(batch))
    probs = torch.softmax(logits, dim=-1).numpy()
    return float(probs[facing, act.FOLD].mean())


class LearningSmokeTest(unittest.TestCase):
    def test_learner_stops_folding_against_folders(self):
        """Against bots that fold to any bet, folding is never better than checking, calling, or raising."""
        torch.manual_seed(0)
        torch.set_num_threads(2)
        cfg = preset("smoke").with_overrides(
            self_play_start=0.0, self_play_end=0.0, bots_start=1.0, bots_end=1.0,
            bot_weights=(("folder", 1.0),), batch_decisions=2048, minibatch=512, epochs=2, lr=1e-3,
        )
        model_config = make_model_config(cfg)
        worker = SelfPlayWorker(cfg, model_config, 0, seed=11)
        learner = PPOLearner(cfg, model_config, torch.device("cpu"))
        worker.set_weights(learner.model.state_dict(), 0)
        probes = probe_observations(6, 300, seed=5)
        encoder = Encoder(cfg.raise_fractions, cfg.mc_samples)
        before = fold_probability(learner.model, encoder, probes)
        rewards = []
        for version in range(1, 11):
            chunks, steps = [], 0
            while steps < cfg.batch_decisions:
                worker.step(0.5)
                chunk = worker.pop_chunk(256)
                if chunk is not None:
                    chunks.append(chunk)
                    steps += int(chunk["action"].shape[0])
            data, _ = assemble(chunks, version - 1, cfg.max_policy_lag)
            stats = learner.update(data, 0.5)
            rewards.append(stats["reward_mean_stack"])
            worker.set_weights(learner.model.state_dict(), version)
        after = fold_probability(learner.model, encoder, probes)
        self.assertLess(after, 0.25 * before, (before, after))
        self.assertGreater(np.mean(rewards[-3:]), np.mean(rewards[:2]))


class TrainerEndToEndTest(unittest.TestCase):
    def test_short_run_writes_checkpoints_and_resumes(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp) / "run"
            common = ["--run-dir", str(run_dir), "--final-eval-reserve-minutes", "0.25", "--actors", "2"]
            summary = main(["--preset", "smoke", "--budget-minutes", "1.0", *common])
            self.assertGreaterEqual(summary["updates"], 3)
            for name in ("latest.pt", "final.pt", "best.pt", "config.json", "train.jsonl", "hands.jsonl",
                         "eval.jsonl", "league.json", "final_report.json"):
                self.assertTrue((run_dir / name).exists(), name)
            snapshots = sorted((run_dir / "snapshots").glob("s*.pt"))
            self.assertGreaterEqual(len(snapshots), 2)

            latest = load(run_dir / "latest.pt")
            self.assertEqual(latest["meta"]["banner"], BANNER)
            self.assertEqual(latest["meta"]["state"]["updates"], summary["updates"])
            config = make_model_config(preset("smoke"))
            model = build_model(config)
            for path in (run_dir / "final.pt", run_dir / "best.pt", *snapshots):
                model.load_state_dict(load_weights(path))

            train_lines = (run_dir / "train.jsonl").read_text(encoding="utf-8").splitlines()
            hands_lines = (run_dir / "hands.jsonl").read_text(encoding="utf-8").splitlines()
            self.assertEqual(json.loads(train_lines[0])["banner"], BANNER)
            self.assertEqual(json.loads(hands_lines[0])["banner"], BANNER)
            blocks = [json.loads(line) for line in hands_lines[1:]]
            self.assertTrue(blocks)
            self.assertTrue(all(block["hands"] == 1000 for block in blocks))

            report = json.loads((run_dir / "final_report.json").read_text(encoding="utf-8"))
            self.assertNotIn("error", report["final_eval"])
            self.assertTrue(np.isfinite(report["final_eval"]["score"]))

            with self.assertRaises(SystemExit):
                main(["--preset", "smoke", *common])

            resumed = main(["--resume", "--budget-minutes", "1.5", *common])
            self.assertGreater(resumed["updates"], summary["updates"])
            self.assertGreater(resumed["elapsed_hours"], summary["elapsed_hours"])
            again = load(run_dir / "latest.pt")["meta"]
            self.assertEqual(again["config"]["budget_hours"], 1.5 / 60.0)
            self.assertGreaterEqual(len(again["state"]["snapshots"]), len(snapshots))


if __name__ == "__main__":
    unittest.main()
