"""Unit tests for the trainer's building blocks.

Run: python3 -m unittest poker.train.test_components
"""

from __future__ import annotations

import itertools
import os
import random
import subprocess
import unittest
from pathlib import Path

import numpy as np
import torch

from poker.sim import CashTable, Hand
from poker.sim.cards import evaluate, parse_card
from poker.sim.holdem import settle
from poker.train import actions as act
from poker.train import bots, equity
from poker.train.config import PRESETS, TrainConfig, allocated_cpus, default_actors, preset
from poker.train.fasteval import CATEGORY_SHIFT, pack, rank_hands
from poker.train.features import Encoder
from poker.train.model import MASKED_LOGIT, ModelConfig, batch_to_tensors, build_model
from poker.train.ppo import assemble, gae, schedule
from poker.train.rewards import hand_rewards, runouts_after_last_decision
from poker.train.selfplay import pack_episodes
from poker.train.test_features import scripted_choice


class FastEvalTest(unittest.TestCase):
    def test_matches_reference_evaluator(self):
        rng = np.random.default_rng(1)
        for size in (5, 6, 7):
            hands = np.argsort(rng.random((3000, 52)), axis=1)[:, :size]
            fast = rank_hands(hands)
            for row, value in zip(hands, fast):
                self.assertEqual(int(value), pack(evaluate([int(card) for card in row])), row)

    def test_category_order(self):
        cases = [
            ("As Kd 9h 7c 3s 2d 4h", 0),
            ("As Ad 9h 7c 3s 2d 4h", 1),
            ("As Ad 9h 9c 3s 2d 4h", 2),
            ("As Ad Ah 9c 3s 2d 4h", 3),
            ("5s 4d 3h 2c As Kd Qh", 4),
            ("As Ks 9s 7s 3s 2d 4h", 5),
            ("As Ad Ah 9c 9s 2d 4h", 6),
            ("As Ad Ah Ac 9s 2d 4h", 7),
            ("5s 4s 3s 2s As Kd Qh", 8),
        ]
        for text, category in cases:
            cards = [parse_card(token) for token in text.split()]
            self.assertEqual(int(rank_hands(np.array(cards))) >> CATEGORY_SHIFT, category, text)


class EquityTest(unittest.TestCase):
    def test_preflop_table_landmarks(self):
        table = equity.preflop_table()
        self.assertEqual(table.shape, (169, 5))
        aces = equity.hand_class(parse_card("As"), parse_card("Ad"))
        seven_deuce = equity.hand_class(parse_card("7s"), parse_card("2d"))
        self.assertEqual(equity.class_label(aces), "AA")
        self.assertEqual(equity.class_label(seven_deuce), "72o")
        self.assertAlmostEqual(float(table[aces, 0]), 0.852, delta=0.01)
        self.assertAlmostEqual(float(table[seven_deuce, 0]), 0.346, delta=0.01)
        self.assertTrue(np.all(np.diff(table[aces]) < 0), "equity falls as opponents are added")
        percentile = equity.preflop_percentile()
        self.assertLess(percentile[aces], 0.01)
        self.assertGreater(percentile[seven_deuce], 0.95)

    def test_hand_classes_cover_the_grid(self):
        seen = {equity.hand_class(a, b) for a, b in itertools.combinations(range(52), 2)}
        self.assertEqual(seen, set(range(169)))
        combos = sum(equity.class_combos(index) for index in range(169))
        self.assertEqual(combos, 1326)

    def test_postflop_strength_is_a_pure_function(self):
        holes = np.array([[parse_card("Ah"), parse_card("Kh")], [parse_card("7c"), parse_card("2d")]])
        boards = np.array([[parse_card(card) for card in ("Qh", "Jh", "3s")]] * 2)
        first = equity.postflop_strength(holes, boards, np.array([1, 3]), samples=64)
        second = equity.postflop_strength(holes, boards, np.array([1, 3]), samples=64)
        self.assertTrue(np.array_equal(first, second))
        self.assertGreater(first[0, 1], 0.55)
        self.assertLess(first[1, 1], 0.35)


class ActionMappingTest(unittest.TestCase):
    def test_discrete_actions_are_always_legal(self):
        fractions = act.DEFAULT_RAISE_FRACTIONS
        for seats in (4, 5, 6):
            table = CashTable(seats=seats, seed=seats * 11)
            chooser = random.Random(seats)
            for _ in range(150):
                table.start_hand()
                while table.to_act is not None:
                    obs = table.observation(table.to_act)
                    mask = act.legal_mask(obs, fractions)
                    targets = act.raise_targets(obs, fractions)
                    legal_targets = [targets[i] for i in range(len(fractions)) if mask[act.RAISE0 + i]]
                    self.assertEqual(len(legal_targets), len(set(legal_targets)))
                    for target in legal_targets:
                        self.assertGreaterEqual(target, obs["minRaiseTo"])
                        self.assertLess(target, obs["maxRaiseTo"])
                    index = int(chooser.choice(np.flatnonzero(mask)))
                    table.act(table.to_act, act.decode(index, obs, fractions))

    def test_bots_only_pick_legal_actions(self):
        encoder = Encoder()
        rng = np.random.default_rng(4)
        for name in bots.BOT_NAMES:
            table = CashTable(seats=6, seed=len(name))
            for _ in range(25):
                table.start_hand()
                while table.to_act is not None:
                    obs = table.observation(table.to_act)
                    row = encoder.encode(obs)
                    index = bots.choose(name, row["aux"], row["legal"], encoder.fractions, rng)
                    self.assertTrue(row["legal"][index], name)
                    table.act(table.to_act, act.decode(index, obs, encoder.fractions))


def _brute_force_rewards(result: dict, seats: int) -> np.ndarray:
    """Average `settle` payout over every river, from public settlement facts only."""
    pay = np.zeros(seats)
    for layer in result["layers"]:
        for paid in layer["paid"]:
            pay[paid["seat"]] += paid["chips"]
    invested = (pay - np.array(result["deltas"])).astype(int).tolist()
    shown = {row["seat"]: [parse_card(card) for card in row["cards"]] for row in result["shown"]}
    state = ["allin" if seat in shown else "folded" for seat in range(seats)]
    board = [parse_card(card) for card in result["board"][:4]]
    seen = set(board) | {card for cards in shown.values() for card in cards}
    totals = np.zeros(seats)
    rivers = [card for card in range(52) if card not in seen]
    for river in rivers:
        scores = {seat: evaluate(cards + board + [river]) for seat, cards in shown.items()}
        paid, _ = settle(invested, state, scores, result["button"])
        totals += np.array(paid) - np.array(invested)
    return totals / len(rivers)


class RewardTest(unittest.TestCase):
    def test_turn_allin_matches_enumerated_settlement(self):
        rng = random.Random(9)
        for trial in range(6):
            deck = list(range(52))
            rng.shuffle(deck)
            hand = Hand(4, 0, random.Random(0), starting_stacks=[10000, 10000, 4000, 7000], deck=deck)
            hand.act(3, "call")
            hand.act(0, "call")
            hand.act(1, "fold")
            hand.act(2, "check")
            for seat in (2, 3, 0):
                hand.act(seat, "check")
            hand.act(2, "allin")
            hand.act(3, "allin")
            hand.act(0, "call")
            self.assertIsNone(hand.to_act)
            result = hand.result()
            actions = hand.observation(0)["actions"]
            self.assertEqual(runouts_after_last_decision(result, actions), 1)
            rewards = hand_rewards(result, actions, 4)
            expected = _brute_force_rewards(result, 4)
            self.assertLess(float(np.abs(rewards - expected).max()), 1.0, trial)
            self.assertAlmostEqual(float(rewards.sum()), 0.0, places=6)
            self.assertGreater(len(result["layers"]), 1)

    def test_no_adjustment_without_cards_to_come(self):
        table = CashTable(seats=6, seed=3)
        chooser = random.Random(3)
        checked = 0
        for _ in range(200):
            table.start_hand()
            while table.to_act is not None:
                obs = table.observation(table.to_act)
                table.act(table.to_act, act.decode(scripted_choice(obs, chooser), obs, act.DEFAULT_RAISE_FRACTIONS))
            result = table.result()
            actions = table.observation(0)["actions"]
            rewards = hand_rewards(result, actions, 6, rng=np.random.default_rng(0), samples=64)
            self.assertAlmostEqual(float(rewards.sum()), 0.0, places=6)
            if runouts_after_last_decision(result, actions) == 0:
                self.assertTrue(np.array_equal(rewards, np.array(result["deltas"], dtype=float)))
                checked += 1
        self.assertGreater(checked, 50)


class ModelTest(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(0)
        encoder = Encoder()
        table = CashTable(seats=6, seed=21)
        chooser = random.Random(21)
        observations = []
        for _ in range(12):
            table.start_hand()
            while table.to_act is not None:
                obs = table.observation(table.to_act)
                observations.append(obs)
                table.act(table.to_act, act.decode(scripted_choice(obs, chooser), obs, encoder.fractions))
        self.batch = encoder.encode_batch(observations)
        self.config = ModelConfig(
            scalar_dim=encoder.scalar_dim, token_dim=self.batch["tokens"].shape[2],
            max_tokens=self.batch["tokens"].shape[1], num_actions=encoder.num_actions,
            width=64, blocks=1, token_width=32, token_layers=1, token_heads=2,
        )
        self.model = build_model(self.config).eval()
        with torch.no_grad():
            for parameter in self.model.parameters():
                parameter.add_(torch.randn_like(parameter) * 0.05)

    def test_illegal_actions_are_masked(self):
        inputs = batch_to_tensors(self.batch)
        with torch.no_grad():
            logits, value = self.model(**inputs)
        self.assertEqual(tuple(logits.shape), (len(self.batch["legal"]), self.config.num_actions))
        self.assertEqual(tuple(value.shape), (len(self.batch["legal"]),))
        self.assertTrue(torch.all(logits[~inputs["legal"]] == MASKED_LOGIT))
        probs = torch.softmax(logits, dim=-1)
        self.assertTrue(torch.all(probs[~inputs["legal"]] == 0))

    def test_padding_and_batch_mates_do_not_change_outputs(self):
        inputs = batch_to_tensors(self.batch)
        with torch.no_grad():
            logits, value = self.model(**inputs)
            noisy = dict(inputs)
            tokens = inputs["tokens"].clone()
            pad = ~inputs["token_mask"]
            tokens[pad] = torch.randint(0, 4, tokens[pad].shape).float()
            noisy["tokens"] = tokens
            noisy_logits, noisy_value = self.model(**noisy)
            short = int(inputs["token_mask"].sum(dim=1).argmin())
            alone = {key: tensor[short:short + 1] for key, tensor in inputs.items()}
            alone_logits, alone_value = self.model(**alone)
        legal = inputs["legal"]
        self.assertTrue(torch.allclose(logits[legal], noisy_logits[legal], atol=1e-5))
        self.assertTrue(torch.allclose(value, noisy_value, atol=1e-5))
        self.assertTrue(torch.allclose(logits[short][legal[short]], alone_logits[0][legal[short]], atol=1e-4))
        self.assertTrue(torch.allclose(value[short], alone_value[0], atol=1e-4))


class PPOTest(unittest.TestCase):
    def test_gae_matches_reference_loop(self):
        rng = np.random.default_rng(2)
        lengths = rng.integers(1, 6, size=40)
        total = int(lengths.sum())
        values = rng.normal(size=total).astype(np.float32)
        last = np.zeros(total, dtype=bool)
        last[np.cumsum(lengths) - 1] = True
        rewards = np.where(last, rng.normal(size=total), 0.0).astype(np.float32)
        lam = 0.9
        advantages, returns = gae(values, rewards, last, lam)
        expected = np.zeros(total)
        running = 0.0
        for index in range(total - 1, -1, -1):
            next_value = 0.0 if last[index] else values[index + 1]
            if last[index]:
                running = 0.0
            delta = rewards[index] + next_value - values[index]
            running = delta + lam * running
            expected[index] = running
        self.assertTrue(np.allclose(advantages, expected, atol=1e-5))
        self.assertTrue(np.allclose(returns, expected + values, atol=1e-5))

    def test_assemble_drops_stale_episodes_whole(self):
        def episode(length, version):
            return {
                "scalars": np.zeros((length, 3), np.float16), "hand_class": np.zeros(length, np.int64),
                "tokens": np.zeros((length, 2, 2), np.float16), "token_mask": np.zeros((length, 2), bool),
                "legal": np.ones((length, 4), bool), "action": np.zeros(length), "logp": np.zeros(length),
                "version": np.full(length, version), "reward": 1.0,
            }
        chunk = pack_episodes([episode(2, 5), episode(3, 1), episode(1, 4)])
        data, info = assemble([chunk], current_version=5, max_lag=1)
        self.assertEqual(info["steps"], 6)
        self.assertEqual(info["kept_steps"], 3)
        self.assertEqual(info["dropped_episodes"], 1)
        self.assertTrue(np.array_equal(data["last"], [False, True, True]))
        self.assertTrue(np.array_equal(data["reward"], [0.0, 1.0, 1.0]))

    def test_schedule_endpoints(self):
        cfg = preset("full24h")
        self.assertLess(schedule(cfg, 0.0)["lr"], cfg.lr)
        self.assertAlmostEqual(schedule(cfg, cfg.warmup_fraction)["lr"], cfg.lr, places=9)
        self.assertAlmostEqual(schedule(cfg, 1.0)["lr"], cfg.lr_final, places=9)
        self.assertAlmostEqual(schedule(cfg, 1.0)["entropy_coef"], cfg.entropy_end)
        self.assertAlmostEqual(schedule(cfg, 1.0)["magnet_coef"], cfg.magnet_end)


class ConfigTest(unittest.TestCase):
    def test_round_trip(self):
        for cfg in PRESETS.values():
            self.assertEqual(TrainConfig.from_dict(cfg.to_dict()), cfg)

    def test_full_run_is_one_day(self):
        cfg = preset("full24h")
        self.assertEqual(cfg.budget_hours, 24.0)
        self.assertLess(cfg.train_seconds, cfg.budget_seconds)
        self.assertLessEqual(cfg.gpu_memory_limit_gb, 16.0)

    def test_slurm_request_sizes_the_actors(self):
        previous = os.environ.get("SLURM_CPUS_PER_TASK")
        try:
            os.environ["SLURM_CPUS_PER_TASK"] = "16"
            self.assertEqual(allocated_cpus(), 16)
            self.assertEqual(default_actors(), 14)
            os.environ["SLURM_CPUS_PER_TASK"] = "4"
            self.assertEqual(default_actors(), 2)
            os.environ["SLURM_CPUS_PER_TASK"] = "0"
            self.assertGreaterEqual(allocated_cpus(), 1)
            self.assertNotEqual(allocated_cpus(), 0)
        finally:
            if previous is None:
                os.environ.pop("SLURM_CPUS_PER_TASK", None)
            else:
                os.environ["SLURM_CPUS_PER_TASK"] = previous


class SbatchTest(unittest.TestCase):
    def test_locked_site_format(self):
        directory = Path(__file__).resolve().parent
        readme = (directory / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("cd ~/poker", readme)
        self.assertNotIn("$HOME/poker", readme)
        self.assertNotIn("$HOME/anaconda3", readme)
        specs = (
            (
                "train_24h_4080.sbatch",
                "#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=16 --time=26:00:00 --mail-type=ALL",
                "bash poker/train/run_24h_4080.sh runs/cash24",
            ),
            (
                "train_rnn_4080.sbatch",
                "#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL",
                "bash poker/train/run_rnn_4080.sh runs/cashrnn runs/cash24/best.pt",
            ),
        )
        for name, header, cmd in specs:
            script = (directory / name).read_text(encoding="utf-8")
            self.assertIn(header, script)
            self.assertIn('conda activate "${CONDA_ENV:-base}"', script)
            self.assertEqual(script.count("conda activate"), 1)
            self.assertNotIn("EDIT_PARTITION", script)
            self.assertNotIn("module load", script)
            self.assertNotIn("$HOME/anaconda3", script)
            self.assertNotIn("$HOME/poker", script)
            self.assertNotIn("cd ~/poker", script)
            self.assertIn('cd "$REPO_ROOT"', script)
            self.assertIn(cmd, script)
            self.assertIn("mkdir -p runs/slurm", script)
            submit = f"mkdir -p runs/slurm && sbatch poker/train/{name}"
            self.assertIn(submit, script)
            self.assertIn(submit, readme)
            subprocess.run(["bash", "-n", str(directory / name)], check=True)


if __name__ == "__main__":
    unittest.main()
