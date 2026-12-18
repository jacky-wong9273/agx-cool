"""cash-rnn component tests: official views, the v2 encoder, the recurrent net, street
rewards, GAE across street cuts, teacher plumbing, the exporter, and the CLI guards.

Nothing here trains: there is no learner update and no trainer run.

Run: python3 -m unittest poker.train.test_rnn
"""

from __future__ import annotations

import contextlib
import io
import random
import shutil
import tempfile
import unittest
from pathlib import Path

import numpy as np
import torch

from poker.sim import CashTable, Hand
from poker.train import actions as act
from poker.train import equity
from poker.train.checkpoint import atomic_save, cpu_state, weights_sha256
from poker.train.config import PRESETS, TrainConfig, preset
from poker.train.features import SCALAR_DIM, Encoder
from poker.train.features_rnn import (
    EXTRA_DIM,
    MAX_TOKENS_V2,
    MIN_RAISE_COLUMNS,
    SCALAR_DIM_V2,
    TOKEN_DIM_V2,
    EncoderRNN,
    quantize_v2,
)
from poker.train.model import build_model
from poker.train.model_rnn import batch_to_tensors_rnn
from poker.train.official import (
    PhaseContext,
    load_schema,
    official_view,
    schema_errors,
)
from poker.train.ppo import RNN_DATA_KEYS, TEACHER_KEYS, PPOLearner, assemble, gae
from poker.train.rewards import STEP_CHECK, STEP_FOLD, STEP_OTHER, chips_added, hand_invested, street_rewards
from poker.train.selfplay_rnn import LEARNER, RecurrentSelfPlayWorker, load_teacher, reward_unit
from poker.train.test_features import hidden_variant, scripted_choice
from poker.train.train import main as train_main
from poker.train.train import make_model_config

NODE = shutil.which("node")


def official_hand_views(seats: int, button: int, deck: list[int], viewer: int, script_seed: int, ctx_seed: int):
    hand = Hand(seats, button, random.Random(0), deck=deck, blinds=(50, 100))
    ctx = PhaseContext(seats, np.random.default_rng(ctx_seed))
    ctx.start_hand()
    chooser = random.Random(script_seed)
    views = []
    while hand.to_act is not None:
        seat = hand.to_act
        obs = hand.observation(seat)
        if seat == viewer:
            views.append(official_view(obs, ctx))
        hand.act(seat, act.decode(scripted_choice(obs, chooser), obs, act.DEFAULT_RAISE_FRACTIONS))
    return views


def match_views(seed: int, hands: int) -> list[dict]:
    from poker.train.export_rnn import official_match

    return [view for hand in official_match(seed, hands=hands) for view in hand]


def write_v1_teacher(path: Path, seed: int = 0) -> str:
    cfg = preset("smoke")
    model_config = make_model_config(cfg)
    torch.manual_seed(seed)
    weights = cpu_state(build_model(model_config))
    atomic_save({"learner": {"model": weights},
                 "meta": {"config": cfg.to_dict(), "model_config": model_config.to_dict(), "encoding_version": 1,
                          "state": {"updates": 1, "hands": 10}}}, path)
    return weights_sha256(weights)


class OfficialViewTest(unittest.TestCase):
    def test_views_match_the_published_schema(self):
        from poker.train.export_rnn import PUBLISHED_OPENING_VIEW

        schema = load_schema()
        self.assertEqual(schema_errors(PUBLISHED_OPENING_VIEW, schema), [])
        views = match_views(11, 50)
        self.assertGreater(sum(bool(view["recent"]) for view in views), 100)
        self.assertGreater(sum(view["rotation"] == 1 for view in views), 20)
        for view in views[::3]:
            self.assertEqual(schema_errors(view, schema), [], f"hand {view['hand']}")
        types = {action["type"] for view in views for action in view["actions"]}
        self.assertLessEqual(types, {"fold", "check", "call", "bet", "raise"})

    def test_phase_boundaries_clear_recent_and_redraw_players(self):
        table = CashTable(seats=6, seed=3, blinds=(50, 100))
        ctx = PhaseContext(6, np.random.default_rng(3), hands_per_rotation=4)
        chooser = random.Random(3)
        seen = []
        for _ in range(9):
            opened = ctx.start_hand()
            table.start_hand()
            seen.append((ctx.hand, ctx.rotation, ctx.rotation_hand, opened, len(ctx.recent), tuple(ctx.players)))
            while table.to_act is not None:
                obs = table.observation(table.to_act)
                table.act(table.to_act, act.decode(scripted_choice(obs, chooser), obs, act.DEFAULT_RAISE_FRACTIONS))
            ctx.finish_hand(table.result())
        self.assertEqual([row[0] for row in seen], list(range(1, 10)))
        self.assertEqual([row[1] for row in seen], [0] * 4 + [1] * 4 + [2])
        self.assertEqual([row[3] for row in seen], [True, False, False, False] * 2 + [True])
        self.assertEqual([row[4] for row in seen], [0, 1, 2, 3, 0, 1, 2, 3, 0])
        for row in seen:
            self.assertEqual(sorted(row[5]), list(range(6)))
        self.assertEqual(len({row[5] for row in seen[:4]}), 1)

    def test_hidden_cards_never_change_the_v2_encoding(self):
        rng = random.Random(20261202)
        encoder = EncoderRNN()
        checked = 0
        for trial in range(18):
            button, viewer = rng.randrange(6), rng.randrange(6)
            deck = list(range(52))
            rng.shuffle(deck)
            variant = hidden_variant(deck, 6, viewer, rng)
            script, ctx_seed = rng.randrange(10**9), rng.randrange(10**9)
            first = official_hand_views(6, button, deck, viewer, script, ctx_seed)
            second = official_hand_views(6, button, variant, viewer, script, ctx_seed)
            self.assertEqual(first, second)
            if first:
                left, right = encoder.encode_batch(first), encoder.encode_batch(second)
                for key in ("scalars", "hand_class", "street", "tokens", "token_mask", "legal"):
                    self.assertTrue(np.array_equal(left[key], right[key]), f"{key} differs in trial {trial}")
                checked += len(first)
        self.assertGreater(checked, 25)


class EncoderV2Test(unittest.TestCase):
    def setUp(self):
        self.views = match_views(23, 30)

    def test_shapes_finite_and_batch_matches_single(self):
        encoder = EncoderRNN()
        batch = encoder.encode_batch(self.views[:80])
        self.assertEqual(batch["scalars"].shape, (80, SCALAR_DIM_V2))
        self.assertEqual(SCALAR_DIM_V2, SCALAR_DIM + EXTRA_DIM)
        self.assertEqual(batch["tokens"].shape, (80, MAX_TOKENS_V2, TOKEN_DIM_V2))
        self.assertTrue(np.isfinite(batch["scalars"]).all())
        fresh = EncoderRNN()
        for index in (0, 17, 41, 79):
            single = fresh.encode_batch([self.views[index]])
            for key in ("scalars", "hand_class", "street", "tokens", "token_mask", "legal"):
                self.assertTrue(np.array_equal(single[key][0], batch[key][index]), key)

    def test_free_check_fold_is_banned_and_min_raise_closed(self):
        batch = EncoderRNN().encode_batch(self.views)
        unbanned = EncoderRNN(ban_free_fold=False).encode_batch(self.views)
        free = closed = 0
        for index, view in enumerate(self.views):
            if view["toCall"] == 0 and "check" in view["legal"]:
                free += 1
                self.assertFalse(batch["legal"][index][act.FOLD])
            else:
                self.assertTrue(np.array_equal(batch["legal"][index], unbanned["legal"][index]))
            if not view["canRaise"]:
                closed += 1
                self.assertTrue((batch["scalars"][index][list(MIN_RAISE_COLUMNS)] == 0).all())
        self.assertGreater(free, 20)
        self.assertGreater(closed, 0)

    def test_long_history_keeps_the_last_tokens(self):
        table = CashTable(seats=6, seed=9, blinds=(50, 100))
        ctx = PhaseContext(6, np.random.default_rng(9))
        ctx.start_hand()
        table.start_hand()
        view = None
        while table.to_act is not None:
            obs = table.observation(table.to_act)
            if len(obs["actions"]) > MAX_TOKENS_V2 + 4:
                view = official_view(obs, ctx)
                break
            if obs["canRaise"] and obs["minRaiseTo"] < obs["maxRaiseTo"]:
                table.act(table.to_act, {"type": "raise" if "raise" in obs["legal"] else "bet", "to": obs["minRaiseTo"]})
            else:
                table.act(table.to_act, {"type": "call"})
        self.assertIsNotNone(view)
        batch = EncoderRNN().encode_batch([view])
        self.assertEqual(int(batch["token_mask"][0].sum()), MAX_TOKENS_V2)
        self.assertTrue(np.isfinite(batch["tokens"]).all())

    def test_sampled_strength_shares_the_equity_draws(self):
        rng = np.random.default_rng(5)
        for board_len in (3, 4, 5):
            cards = np.stack([rng.permutation(52)[:2 + board_len] for _ in range(40)])
            holes, boards = cards[:, :2], cards[:, 2:]
            opponents = rng.integers(1, 6, size=40)
            exact = equity.postflop_strength(holes, boards, opponents)
            sampled = equity.postflop_strength_mc(holes, boards, opponents)
            self.assertTrue(np.array_equal(exact[:, 1:], sampled[:, 1:]))
            self.assertLess(float(np.sqrt(np.mean((exact[:, 0] - sampled[:, 0]) ** 2))), 0.05)


class RecurrentNetTest(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(0)
        self.cfg = preset("rnn-distill")
        self.model = build_model(make_model_config(self.cfg)).eval()
        with torch.no_grad():
            for parameter in self.model.parameters():
                parameter.add_(torch.randn_like(parameter) * 0.05)
        self.batch = quantize_v2(EncoderRNN().encode_batch(match_views(31, 12)[:64]))

    def test_parameter_counts(self):
        state = self.model.state_dict()
        self.assertEqual(sum(t.numel() for t in state.values()), 207_240)
        self.assertEqual(sum(t.numel() for n, t in state.items() if not n.startswith("value_heads.")), 173_956)

    def test_padding_slots_never_change_the_output(self):
        tensors = batch_to_tensors_rnn(self.batch)
        noisy = dict(tensors)
        donor = tensors["tokens"].flip(0).roll(7, dims=1)
        self.assertTrue(bool((~tensors["token_mask"] & (donor.abs().sum(-1) > 0)).any()))
        noisy["tokens"] = torch.where(tensors["token_mask"][..., None], tensors["tokens"], donor)
        with torch.no_grad():
            left, right = self.model(**tensors), self.model(**noisy)
        self.assertTrue(torch.equal(left[0], right[0]))
        self.assertTrue(torch.equal(left[1], right[1]))

    def test_batch_matches_single_and_street_heads_route(self):
        tensors = batch_to_tensors_rnn(self.batch)
        with torch.no_grad():
            logits, value = self.model(**tensors)
            for index in (0, 9, 33, 63):
                one = {key: tensor[index:index + 1] for key, tensor in tensors.items()}
                single_logits, single_value = self.model(**one)
                self.assertTrue(torch.allclose(single_logits, logits[index:index + 1], atol=1e-5))
                self.assertTrue(torch.allclose(single_value, value[index:index + 1], atol=1e-5))
                street = int(one["street"][0])
                z = self.model.trunk(one["scalars"], one["hand_class"], one["tokens"], one["token_mask"], one["street"])
                head = self.model.policy_heads[street](z)
                legal = one["legal"][0]
                self.assertTrue(torch.allclose(head[0][legal], single_logits[0][legal], atol=1e-5))
        self.assertGreater(len(set(self.batch["street"].tolist())), 1)


class StreetRewardTest(unittest.TestCase):
    def test_chips_added(self):
        obs = {"toCall": 300, "me": {"stack": 1000, "bet": 100}}
        self.assertEqual(chips_added(obs, {"type": "fold"}), (0, STEP_FOLD))
        self.assertEqual(chips_added(obs, {"type": "check"}), (0, STEP_CHECK))
        self.assertEqual(chips_added(obs, {"type": "call"}), (300, STEP_OTHER))
        self.assertEqual(chips_added(obs, {"type": "raise", "to": 900}), (800, STEP_OTHER))
        self.assertEqual(chips_added(obs, {"type": "allin"}), (1000, STEP_OTHER))
        self.assertEqual(chips_added({"toCall": 3000, "me": {"stack": 1000, "bet": 0}}, {"type": "call"})[0], 1000)

    def test_rewards_sum_to_the_result_plus_the_posted_blind(self):
        unit = 1000.0
        rng = random.Random(4)
        for trial in range(40):
            table = CashTable(seats=6, seed=100 + trial, blinds=(50, 100))
            table.start_hand()
            posted = {seat: table.observation(seat)["me"]["invested"] for seat in range(6)}
            added, kinds = {s: [] for s in range(6)}, {s: [] for s in range(6)}
            while table.to_act is not None:
                seat = table.to_act
                obs = table.observation(seat)
                action = act.decode(scripted_choice(obs, rng), obs, act.DEFAULT_RAISE_FRACTIONS)
                chips, kind = chips_added(obs, action)
                added[seat].append(chips)
                kinds[seat].append(kind)
                table.act(seat, action)
            result = table.result()
            invested = hand_invested(result)
            for seat in range(6):
                self.assertEqual(invested[seat], posted[seat] + sum(added[seat]))
                if not added[seat]:
                    continue
                rewards = street_rewards(added[seat], kinds[seat], result["deltas"][seat] + invested[seat], unit,
                                         fold_reward=-0.02)
                folds = sum(kind == STEP_FOLD for kind in kinds[seat])
                expected = (result["deltas"][seat] + posted[seat]) / unit - 0.02 * folds
                self.assertAlmostEqual(float(rewards.sum()), expected, places=9)
                self.assertTrue(all(r <= 0 for r in rewards[:-1]))

    def test_fold_reward_is_small_but_not_negligible(self):
        cfg = preset("rnn-distill")
        bb = reward_unit(cfg, cfg.blinds[1])
        self.assertEqual(bb, 1000.0)
        one_bb = cfg.blinds[1] / bb
        self.assertTrue(-0.05 <= cfg.fold_reward <= -0.01)
        self.assertLess(abs(cfg.fold_reward), one_bb)  # winning even a one-big-blind pot outweighs it
        self.assertGreater(abs(cfg.fold_reward), one_bb / 20)  # but it is a fifth of a big blind, not noise
        self.assertTrue(cfg.ban_free_fold)
        self.assertEqual(cfg.reward_mode, "street")
        self.assertEqual(reward_unit(cfg, cfg.teacher_blinds[1]) / cfg.teacher_blinds[1], bb / cfg.blinds[1])


class GaeCutTest(unittest.TestCase):
    def test_street_cut_bootstraps_instead_of_carrying(self):
        values = np.array([0.1, 0.4, -0.2, 0.3, 0.0], dtype=np.float32)
        rewards = np.array([-0.1, -0.2, 0.0, -0.3, 1.5], dtype=np.float32)
        last = np.array([False, False, False, False, True])
        cut = np.array([False, True, False, False, False])
        lam = np.where(cut, 0.0, 0.9)
        advantages, _ = gae(values, rewards, last, lam)
        self.assertAlmostEqual(float(advantages[1]), float(rewards[1] + values[2] - values[1]), places=6)
        self.assertAlmostEqual(float(advantages[4]), float(rewards[4] - values[4]), places=6)
        delta0 = rewards[0] + values[1] - values[0]
        self.assertAlmostEqual(float(advantages[0]), float(delta0 + 0.9 * advantages[1]), places=6)

    def test_scalar_lambda_is_unchanged(self):
        rng = np.random.default_rng(2)
        values = rng.normal(size=200).astype(np.float32)
        rewards = rng.normal(size=200).astype(np.float32)
        last = rng.random(200) < 0.3
        last[-1] = True
        left = gae(values, rewards, last, 0.95)
        right = gae(values, rewards, last, np.full(200, 0.95))
        self.assertTrue(np.array_equal(left[0], right[0]) and np.array_equal(left[1], right[1]))


class TeacherPlumbingTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.teacher_path = self.tmp / "teacher.pt"
        self.sha = write_v1_teacher(self.teacher_path)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def worker_chunk(self, share: float, tables: int = 12, steps: int = 300) -> tuple[TrainConfig, dict]:
        cfg = preset("rnn-smoke").with_overrides(
            teacher=str(self.teacher_path), teacher_sha256=self.sha, teacher_share_start=share,
            teacher_share_end=share, tables_per_actor=tables,
        )
        teacher = load_teacher(cfg.teacher, cfg.teacher_sha256)[0] if share > 0 else None
        worker = RecurrentSelfPlayWorker(cfg, make_model_config(cfg), 0, seed=5, teacher=teacher)
        chunk = None
        while chunk is None:
            worker.step(0.2)
            chunk = worker.pop_chunk(steps)
        return cfg, chunk

    def test_teacher_pin(self):
        with self.assertRaises(ValueError):
            load_teacher(str(self.teacher_path), "0" * 64)
        self.assertEqual(load_teacher(str(self.teacher_path), self.sha)[1]["weights_sha256"], self.sha)

    def test_worker_chunk_structure(self):
        cfg, chunk = self.worker_chunk(0.5)
        total = chunk["action"].shape[0]
        self.assertEqual(chunk["t_legal"].shape[0], int(chunk["teacher"].sum()))
        self.assertGreater(int(chunk["teacher"].sum()), 0)
        self.assertLess(int(chunk["teacher"].sum()), total)
        self.assertFalse((chunk["cut"] & chunk["last"]).any())
        for episode in np.unique(chunk["episode"]):
            rows = np.flatnonzero(chunk["episode"] == episode)
            streets = chunk["street"][rows].astype(int)
            self.assertTrue((np.diff(streets) >= 0).all())
            self.assertTrue(np.array_equal(chunk["cut"][rows][:-1], np.diff(streets) > 0))
            self.assertEqual(len(set(chunk["teacher"][rows].tolist())), 1)
        legal = chunk["legal"][np.arange(total), chunk["action"].astype(int)]
        self.assertTrue(legal.all())
        self.assertTrue(np.isfinite(chunk["reward"]).all())
        self.assertTrue((chunk["invested"] >= 0).all())
        for key in TEACHER_KEYS:
            self.assertIn(key, chunk)

    def test_assemble_keeps_teacher_rows_aligned(self):
        _, taught = self.worker_chunk(1.0, steps=150)
        _, plain = self.worker_chunk(0.0, steps=150)
        self.assertIsNone(plain["t_legal"])
        taught["version"][:] = 0
        plain["version"][:] = 3
        first_episode = taught["episode"] == 0
        taught["version"][first_episode] = -5
        data, info = assemble([taught, plain], current_version=3, max_lag=4, keys=RNN_DATA_KEYS)
        kept_taught = ~first_episode
        self.assertEqual(info["teacher_steps"], int(kept_taught.sum()))
        self.assertEqual(data["t_legal"].shape[0], int(data["teacher"].sum()))
        self.assertTrue(np.array_equal(data["t_scalars"], taught["t_scalars"][kept_taught[taught["teacher"]]]))

    def test_teacher_prepass_uses_the_learner_mask_and_units(self):
        cfg, chunk = self.worker_chunk(1.0, steps=150)
        data, _ = assemble([chunk], current_version=0, max_lag=4, keys=RNN_DATA_KEYS)
        teacher = load_teacher(cfg.teacher, cfg.teacher_sha256)[0]
        learner = PPOLearner(cfg, make_model_config(cfg), torch.device("cpu"), teacher=teacher)
        position, logp, target = learner._teacher_prepass(data)
        rows = np.flatnonzero(data["teacher"])
        self.assertTrue(np.array_equal(position.numpy()[rows], np.arange(rows.size)))
        probs = logp.exp().numpy()
        legal = data["legal"][rows]
        self.assertTrue(np.allclose(probs.sum(axis=1), 1.0, atol=1e-5))
        self.assertTrue((probs[~legal] < 1e-12).all())
        with torch.no_grad():
            tensors = {
                "scalars": torch.as_tensor(data["t_scalars"]).float(), "hand_class": torch.as_tensor(data["t_hand_class"]).long(),
                "tokens": torch.as_tensor(data["t_tokens"]).float(), "token_mask": torch.as_tensor(data["t_token_mask"]).bool(),
                "legal": torch.as_tensor(data["t_legal"]).bool(),
            }
            _, value = teacher(**tensors)
        unit = reward_unit(cfg, cfg.teacher_blinds[1])
        expected = value.numpy() * 10000.0 / unit + data["invested"][rows]
        self.assertTrue(np.allclose(target.numpy(), expected, atol=1e-5))


class WorkerPhaseTest(unittest.TestCase):
    def test_seat_policies_hold_for_a_phase(self):
        cfg = preset("rnn-smoke").with_overrides(tables_per_actor=4, teacher="")
        worker = RecurrentSelfPlayWorker(cfg, make_model_config(cfg), 0, seed=8)
        history = {index: [] for index in range(4)}
        for _ in range(600):
            for index, slot in enumerate(worker.slots):
                if slot.assign:
                    history[index].append((slot.ctx.rotation, tuple(slot.assign)))
            worker.step(0.0)
        for rows in history.values():
            phases = []
            for rotation, assign in rows:
                self.assertIn(LEARNER, assign)
                if not phases or phases[-1][0] != rotation:
                    phases.append((rotation, set()))
                phases[-1][1].add(assign)
            self.assertTrue(all(len(assigns) == 1 for _, assigns in phases))
            self.assertGreater(len(phases), 2)


class ExportRnnTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_exporters_refuse_each_others_checkpoints(self):
        from poker.train import export_js, export_rnn

        cfg = preset("rnn-smoke")
        model_config = make_model_config(cfg)
        weights = cpu_state(build_model(model_config))
        rnn_path = self.tmp / "rnn.pt"
        atomic_save({"learner": {"model": weights}, "meta": {"config": cfg.to_dict(), "model_config": model_config.to_dict(),
                                                            "encoding_version": 2}}, rnn_path)
        with self.assertRaisesRegex(export_js.ExportError, "export_rnn"):
            export_js.load_source(rnn_path)
        self.assertEqual(export_rnn.load_source(rnn_path).provenance["exported_parameters"], 173_956)
        v1_path = self.tmp / "v1.pt"
        write_v1_teacher(v1_path)
        with self.assertRaisesRegex(export_js.ExportError, "export_js"):
            export_rnn.load_source(v1_path)

    @unittest.skipUnless(NODE, "node not installed")
    def test_js_matches_pytorch_on_official_views(self):
        from poker.train import export_rnn

        source = export_rnn.random_source(3)
        with torch.no_grad():
            for name, tensor in source.weights.items():
                if name.startswith("policy_heads.") and name.endswith(".2.weight"):
                    tensor.add_(torch.randn_like(tensor))
        for weights in ("f32", "int8"):
            rendered = export_rnn.render(source, "sample", weights)
            path = self.tmp / f"cashrnn_{weights}.js"
            path.write_text(rendered.text, encoding="utf-8")
            report = export_rnn.check_js(path, source, rendered, count=120)
            self.assertTrue(report["pass"], report["failures"])
            self.assertEqual(report["free_folds"], 0)
            self.assertGreater(report["with_recent"], 60)
            self.assertGreaterEqual(report["long_histories"], 8)
        self.assertLessEqual(len(rendered.text.encode("utf-8")), 0.5 * export_rnn.ADMITTED_BYTES)
        self.assertIn("Not a tip", rendered.text.splitlines()[1])

    def test_skip_margins_writes_only_when_v10_gate_and_hard_caps_pass(self):
        from unittest import mock
        from poker.train import export_rnn

        fake_init = {
            "pass": True,
            "bytes": 443_741,
            "reference_bytes": 1_184_992,
            "init_s_median": 0.0293,
            "reference_init_s_median": 0.0534,
            "init_ratio": 0.549,
            "seats": 6,
            "seat_time_limit_s": 0.625,
            "seats_loaded": 6,
            "reference_seats_loaded": 6,
            "memory_used_bytes": 1_430_000,
            "act": [
                {"view": "published opening view", "s": 0.0054, "reference_s": 0.0060},
                {"view": "river, 33 actions", "s": 0.0194, "reference_s": 0.0350},
                {"view": "river, 130 actions (min-raise war)", "s": 0.0243, "reference_s": 0.1265},
            ],
            "act_s_max": 0.0243,
            "act_max_ratio": 0.192,
            "act_sample": 100,
            "act_s_mean": 0.0107,
            "reference_act_s_mean": 0.0135,
            "act_mean_ratio": 0.796,
            "failures": [],
        }
        fake_seat = {
            "decisions": 791,
            "total_s": 9.63,
            "reference_total_s": 12.84,
            "ratio": 0.750,
            "act_max_s": 0.039,
            "reference_act_max_s": 0.045,
            "illegal": 0,
            "free_folds": 0,
        }
        out_path = self.tmp / "cashrnn_int8.js"
        with (
            mock.patch.object(export_rnn, "find_quickjs", return_value=None),
            mock.patch.object(export_rnn, "admitted_reference", return_value="ref"),
            mock.patch.object(export_rnn, "timing_views", return_value=[]),
            mock.patch.object(export_rnn, "collect_views", return_value=[]),
            mock.patch.object(export_rnn, "seat_phases", return_value=[]),
            mock.patch.object(export_rnn, "init_check", return_value=fake_init),
            mock.patch.object(export_rnn, "seat_budget", return_value=fake_seat),
        ):
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit):
                export_rnn.main(["--random-weights", "3", "--weights", "int8", "--check", "0", "--out", str(out_path)])
            self.assertFalse(out_path.exists())
            with contextlib.redirect_stdout(io.StringIO()):
                summary = export_rnn.main(
                    ["--random-weights", "3", "--weights", "int8", "--check", "0", "--skip-margins", "--out", str(out_path)]
                )
            self.assertTrue(out_path.exists())
            self.assertTrue(summary["skip_margins"])
            self.assertTrue(summary["margins_waived"])
            self.assertEqual(out_path.read_text(encoding="utf-8"), export_rnn.render(export_rnn.random_source(3), "sample", "int8").text)

            bad_gate = {**fake_init, "pass": False, "failures": ["load > 1.05x"]}
            out_bad = self.tmp / "bad_gate.js"
            with mock.patch.object(export_rnn, "init_check", return_value=bad_gate):
                with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit):
                    export_rnn.main(
                        ["--random-weights", "3", "--weights", "int8", "--check", "0", "--skip-margins", "--out", str(out_bad)]
                    )
            self.assertFalse(out_bad.exists())


class ConfigAndCliTest(unittest.TestCase):
    def test_v1_presets_keep_v1_behavior(self):
        for name in ("full24h", "smoke"):
            cfg = PRESETS[name]
            self.assertEqual((cfg.arch, cfg.reward_mode, cfg.reward_scale, tuple(cfg.blinds)), ("mlp", "terminal", 10000.0, (100, 200)))
            self.assertEqual((cfg.fold_reward, cfg.check_bonus, cfg.ban_free_fold, cfg.teacher), (0.0, 0.0, False, ""))
            self.assertEqual((cfg.distill_start, cfg.teacher_share_start, cfg.fold_abort_share), (0.0, 0.0, 0.0))

    def test_rnn_preset_round_trip(self):
        cfg = preset("rnn-distill")
        self.assertEqual(TrainConfig.from_dict(cfg.to_dict()), cfg)
        self.assertEqual((cfg.arch, cfg.table_seats, tuple(cfg.blinds)), ("rnn", 6, (50, 100)))
        self.assertTrue(cfg.teacher_sha256.startswith("729309bd"))

    def test_cli_guards_and_dry_run(self):
        run_dir = Path(tempfile.mkdtemp()) / "never"
        base = ["--preset", "rnn-distill", "--device", "cuda", "--run-dir", str(run_dir), "--dry-run"]
        with self.assertRaises(SystemExit):
            train_main(base + ["--seats", "6"])
        with self.assertRaises(SystemExit):
            train_main(base + ["--seats", "9", "--no-teacher"])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            plan = train_main(base + ["--seats", "6", "--no-teacher"])
        self.assertEqual(plan["parameters"], 207_240)
        self.assertEqual(plan["level"]["table_seats"], 6)
        self.assertFalse(run_dir.exists())

        wrapper = (Path(__file__).resolve().parent / "run_rnn_4080.sh").read_text(encoding="utf-8")
        self.assertIn("TEACHER_SHA256", wrapper)
        self.assertIn("--teacher-sha256", wrapper)


if __name__ == "__main__":
    unittest.main()
