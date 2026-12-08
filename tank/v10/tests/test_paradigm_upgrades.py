"""Tests for the upgraded v10 continuation and official-trace fine-tune paradigms."""

from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import random
import subprocess
import tempfile
import unittest

import numpy as np
import torch

from tank.v10 import evaluate, finetune, guard, official, playcheck, ppo, splits, status
from tank.v10.league import SKILLS, League, parse_weights
from tank.v10.model import CRITIC_VALUE_STD, Actor, Critic, Layout, TraceCritic, critic_std
from tank.v10.spec import load
from tank.v10.train import load_config, run

from .test_resume import ckpt as load_ckpt, job, same_state

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(HERE))
RESEARCH_DEV = range(10000, 13400)


def _sha_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _read_json(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _synthetic_records(spec: dict, n: int, seed: int = 0) -> np.ndarray:
    """Valid [n, REC] float32 trace records with legal active indices, option counts, and action tails."""
    rng = np.random.default_rng(seed)
    L = Layout(spec)
    rec = np.zeros((n, spec["rec"]), dtype=np.float32)
    rec[:, L.active] = -1.0
    for i in range(n):
        k = int(rng.integers(1, min(8, spec["maxActive"]) + 1))
        rec[i, L.active.start : L.active.start + k] = rng.choice(spec["rows"], size=k, replace=False)
    rec[:, L.dense] = rng.normal(0.0, 0.5, size=(n, spec["dense"])).astype(np.float32)
    nh = rng.integers(3, min(8, spec["hullMax"]) + 1, size=n)
    nt = rng.integers(3, min(8, spec["turMax"]) + 1, size=n)
    rec[:, L.n_hull] = nh
    rec[:, L.n_tur] = nt
    rec[:, L.hull] = rng.normal(0.0, 0.5, size=(n, spec["hullMax"] * spec["optF"])).astype(np.float32)
    rec[:, L.tur] = rng.normal(0.0, 0.5, size=(n, spec["turMax"] * spec["optF"])).astype(np.float32)
    for i in range(n):
        a_h = int(rng.integers(0, int(nh[i])))
        a_t = int(rng.integers(0, int(nt[i])))
        s_leg = float(rng.integers(0, 2))
        s_ch = float(rng.integers(0, 2)) if s_leg else 0.0
        b_leg = float(rng.integers(0, 2))
        b_ch = float(rng.integers(0, 2)) if b_leg else 0.0
        rec[i, L.tail : L.tail + 6] = [a_h, a_t, s_leg, s_ch, b_leg, b_ch]
    return rec


class LeagueCurriculumTests(unittest.TestCase):
    def test_parse_weights_validates_keys_and_values(self):
        self.assertIsNone(parse_weights(SKILLS, None, "league.learner_loadouts"))
        names, weights = parse_weights(SKILLS, {"boost": 3.0, "shield": 1.0}, "league.learner_loadouts")
        self.assertEqual(names, ["boost", "shield"])
        self.assertEqual(weights, [3.0, 1.0])
        for bad in (
            [],
            {},
            {"unknown": 1.0},
            {"boost": -0.1},
            {"boost": 0.0, "shield": 0.0},
            {"boost": True},
            {"boost": float("nan")},
            {"boost": float("inf")},
        ):
            with self.assertRaises(ValueError):
                parse_weights(SKILLS, bad, "league.learner_loadouts")

    def test_boost_aligned_curriculum_pins_learners_and_weights_opponents(self):
        cfg = {
            "self": 0.25,
            "frozen": 0.25,
            "past": 0.25,
            "anchors": 0.25,
            "max_snapshots": 10,
            "learner_loadouts": {"boost": 1.0},
            "past_loadouts": {"boost": 0.8, "shield": 0.2},
            "anchor_weights": {"sc45": 9.0, "controller": 1.0},
            "anchor_names": ["sc45", "controller"],
        }
        lg = League(cfg, frozen="frozen.bin")
        lg.add_snapshot("s1", "snap1.bin", 10)
        rng = random.Random(42)
        past_skills = []
        anchor_picks = []
        for _ in range(800):
            kind, seats = lg.table(rng, "cur.bin")
            for s in seats:
                if s.get("learn"):
                    self.assertEqual(s["loadout"], "boost")
                elif kind == "past" and s.get("weights") == "snap1.bin":
                    past_skills.append(s["loadout"])
                elif kind == "anchors" and s.get("kind") == "js":
                    anchor_picks.append(s["name"])
                    self.assertNotIn(s["name"], splits.HOLDOUT)
        self.assertGreater(len(past_skills), 100)
        self.assertAlmostEqual(past_skills.count("boost") / len(past_skills), 0.80, delta=0.08)
        self.assertGreater(len(anchor_picks), 100)
        self.assertAlmostEqual(anchor_picks.count("sc45") / len(anchor_picks), 0.90, delta=0.06)

    def test_default_omitted_weights_preserve_legacy_rng_draws(self):
        anchors = ["controller", "hunter", "sc45"]
        lg = League({"self": 0.5, "anchors": 0.5, "anchor_names": anchors})
        r1, r2 = random.Random(7), random.Random(7)
        for _ in range(50):
            kind, seats = lg.table(r1, "cur.bin")
            want_kind = r2.choices(["self", "anchors"], weights=[0.5, 0.5])[0]
            self.assertEqual(kind, want_kind)
            if want_kind == "self":
                want = [{"kind": "v10", "weights": "cur.bin", "loadout": r2.choice(SKILLS), "learn": True, "name": "current"} for _ in range(4)]
            else:
                n = r2.choice((1, 2))
                want = [{"kind": "v10", "weights": "cur.bin", "loadout": r2.choice(SKILLS), "learn": True, "name": "current"} for _ in range(n)]
                for _ in range(4 - n):
                    a = r2.choice(anchors)
                    want.append({"kind": "js", "file": lg.anchors[a], "name": a})
            r2.shuffle(want)
            self.assertEqual(seats, want)
        self.assertEqual(r1.random(), r2.random())


class PpoStabilityTests(unittest.TestCase):
    def _dummy_rollout(self, spec: dict, n: int = 64, u_scale: float = 1.0) -> dict:
        rec = _synthetic_records(spec, n, seed=11)
        traj = np.arange(n, dtype=np.int32) // 4
        tick = np.tile(np.array([0, 4, 8, 12], dtype=np.int32), n // 4)
        u = np.where((traj % 2) == 0, u_scale, -u_scale).astype(np.float32)
        return {
            "rec": rec,
            "tick": tick,
            "traj": traj,
            "u": u,
            "phi": np.zeros(n, dtype=np.float32),
            "place": np.zeros(n, dtype=np.int64),
            "points": np.zeros(n, dtype=np.float32),
            "grid": np.zeros((n, 441), dtype=np.uint8),
            "cells": np.full((n, 16), -1, dtype=np.int16),
            "planes": np.zeros((n, 16), dtype=np.uint8),
            "vals": np.zeros((n, 16), dtype=np.float32),
            "vec": np.zeros((n, 112), dtype=np.float32),
            "own": np.zeros(n, dtype=np.int16),
        }

    def test_lr_scale_scales_step_without_inflating_base_lr_during_warmup(self):
        spec = load()
        torch.manual_seed(3)
        actor = Actor(spec, seed=3)
        critic = Critic(21, channels=8, blocks=1, hidden=16)
        base_lr = 1e-4
        opt_a = torch.optim.Adam(actor.parameters(), lr=base_lr, eps=1e-5)
        opt_c = torch.optim.Adam(critic.parameters(), lr=2e-4, eps=1e-5)
        cfg = {
            "epochs": 1,
            "minibatch": 64,
            "lr_actor": base_lr,
            "lr_critic": 2e-4,
            "lr_min": 1e-5,
            "lr_max": 2.5e-4,
            "clip": 0.2,
            "kl_target": 0.5,  # large target so kl < kl_target / 2
            "lambda": 0.98,
            "max_grad_norm": 1.0,
            "aux_place": 0.1,
            "aux_points": 0.1,
            "potential": True,
        }
        data = self._dummy_rollout(spec, n=64, u_scale=0.1)
        stats = ppo.update(
            actor, critic, opt_a, opt_c, data, cfg,
            torch.device("cpu"), np.random.default_rng(0), 0.002,
            train_actor=True, lr_scale=0.1,
        )
        self.assertAlmostEqual(opt_a.param_groups[0]["lr"], base_lr, places=10)
        self.assertAlmostEqual(stats["lr_actor"], base_lr * 0.1, places=10)

    def test_undo_kl_breach_rolls_back_overshooting_first_minibatch(self):
        spec = load()
        torch.manual_seed(9)
        actor = Actor(spec, seed=9)
        before = {k: v.detach().clone() for k, v in actor.state_dict().items()}
        critic = Critic(21, channels=8, blocks=1, hidden=16)
        opt_a = torch.optim.Adam(actor.parameters(), lr=0.05, eps=1e-5)
        opt_c = torch.optim.Adam(critic.parameters(), lr=2e-4, eps=1e-5)
        cfg = {
            "epochs": 1,
            "minibatch": 64,
            "lr_actor": 0.05,
            "lr_critic": 2e-4,
            "lr_min": 1e-5,
            "lr_max": 0.05,
            "clip": 0.2,
            "kl_target": 0.0001,
            "lambda": 0.98,
            "undo_kl_breach": True,
            "max_grad_norm": 10.0,
            "aux_place": 0.1,
            "aux_points": 0.1,
            "potential": True,
        }
        data = self._dummy_rollout(spec, n=64, u_scale=1.0)
        stats = ppo.update(
            actor, critic, opt_a, opt_c, data, cfg,
            torch.device("cpu"), np.random.default_rng(1), 0.0,
            train_actor=True,
        )
        self.assertEqual(stats["actor_kl_undone"], 1)
        self.assertEqual(stats["actor_steps"], 0)
        self.assertTrue(stats["actor_stopped_on_kl"])
        self.assertGreater(stats["kl"], 1.5 * cfg["kl_target"])
        for k, v in actor.state_dict().items():
            self.assertTrue(torch.equal(v, before[k]), k)
        self.assertEqual(len(opt_a.state), 0)
        self.assertAlmostEqual(opt_a.param_groups[0]["lr"], 0.05 / 1.5, places=8)


class StrongPoolPlaycheckTests(unittest.TestCase):
    def test_strong_anchors_pool_includes_sc45_and_sc51_without_holdout(self):
        pool = evaluate.POOLS["strong_anchors"]
        self.assertIn("sc45", pool)
        self.assertIn("sc51", pool)
        self.assertFalse(set(pool) & set(splits.HOLDOUT))

    def test_check_plan_and_decide_enforce_strong_pool_non_inferiority(self):
        plan = {
            "split": "dev",
            "z": 1.645,
            "harm_z": 2.576,
            "looks": [240, 1000],
            "futility_from": 1000,
            "head_to_head": {"first": 5000, "seeds": 100},
            "pool": {"first": 5100, "seeds": 100, "pool": "calibration"},
            "strong_pool": {"first": 5200, "seeds": 100, "pool": "strong_anchors"},
        }
        self.assertEqual(playcheck.check_plan(plan, iterations=2000, warmup=40), [])
        overlap = copy.deepcopy(plan)
        overlap["strong_pool"]["first"] = 5150
        self.assertTrue(any("share seeds" in b for b in playcheck.check_plan(overlap, 2000, 40)))

        good_h = {"clean": True, "delta": -0.15, "se": 0.04}
        good_p = {"clean": True, "delta": -0.02, "se": 0.05}
        good_s = {"clean": True, "delta": 0.01, "se": 0.05}
        bad_s = {"clean": True, "delta": 0.20, "se": 0.04}

        dec, reason = playcheck.decide(plan, {"head_to_head": good_h, "pool": good_p, "strong_pool": good_s}, final=True)
        self.assertEqual(dec, "pass", reason)
        self.assertIn("strong_pool", reason)

        dec_interim, _ = playcheck.decide(plan, {"head_to_head": good_h, "pool": good_p, "strong_pool": bad_s}, final=False)
        self.assertEqual(dec_interim, "stop")

        dec_final, _ = playcheck.decide(plan, {"head_to_head": good_h, "pool": good_p, "strong_pool": bad_s}, final=True)
        self.assertEqual(dec_final, "fail")


class SnapshotSeedAndResumeTests(unittest.TestCase):
    def test_seeded_snapshots_and_upgraded_ppo_resume_deterministically(self):
        prev_threads = torch.get_num_threads()
        torch.set_num_threads(1)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                base = load_config(os.path.join(HERE, "config.smoke.json"))
                base["rollout"]["decisions_per_iteration"] = 256
                base["match"]["max_ticks"] = 300
                base["ppo"]["minibatch"] = 64
                src = os.path.join(tmp, "src")
                run(base, src, torch.device("cpu"), workers=0, iterations=1, quiet=True)
                start_w = os.path.join(src, "weights", "latest.bin")
                start_sha = _sha_file(start_w)
                ckpt_path = os.path.join(src, "ckpt.pt")

                cfg = copy.deepcopy(base)
                cfg["init_from"] = {
                    "weights": start_w,
                    "weights_sha256": start_sha,
                    "trained_decisions": 1000,
                    "critic": {"checkpoint": ckpt_path, "actor_sha256": start_sha},
                    "snapshots": [{"weights": start_w, "weights_sha256": start_sha, "iteration": 0}],
                }
                cfg["continuation"] = {"critic_warmup_iterations": 1, "actor_warmup_iterations": 2}
                cfg["play_check"] = {
                    "split": "smoke",
                    "z": 1.645,
                    "looks": [2],
                    "head_to_head": {"first": 9200, "seeds": 2},
                    "pool": {"first": 9210, "seeds": 2, "pool": "calibration"},
                    "strong_pool": {"first": 9220, "seeds": 2, "pool": "strong_anchors"},
                }
                cfg["league"] = {
                    "self": 0.4,
                    "frozen": 0.2,
                    "past": 0.4,
                    "snapshot_every": 1,
                    "max_snapshots": 4,
                    "learner_loadouts": {"boost": 1.0},
                    "past_loadouts": {"boost": 0.7, "shield": 0.3},
                }
                cfg["ppo"].update(
                    lr_actor=1e-4, lr_critic=2e-4, lr_min=1e-5, lr_max=2e-4,
                    entropy=[0.002, 0.002], undo_kl_breach=True,
                )
                cfg["run"] = {"iterations": 3, "max_hours": 1.0, "checkpoint_every": 1}
                self.assertEqual(guard.check_config(cfg), [])

                # Bad snapshot hash is refused by check_start before touching out_dir
                bad_cfg = copy.deepcopy(cfg)
                bad_cfg["init_from"]["snapshots"][0]["weights_sha256"] = "0" * 64
                with self.assertRaises(guard.Refused):
                    guard.check_start(bad_cfg, os.path.join(tmp, "bad"))

                # Uninterrupted 3-iteration run vs 2-iter max_hours stop + 1-iter --resume
                full_dir = os.path.join(tmp, "full")
                split_dir = os.path.join(tmp, "split")

                def _mock_decide(plan, readings, final, futility=False):
                    self.assertIn("strong_pool", readings)
                    return ("pass" if final else "continue"), "ok"

                job(cfg, full_dir, decide=_mock_decide)
                job(cfg, split_dir, steps=2, decide=_mock_decide)
                st = status.inspect(split_dir)
                self.assertEqual(st["phase"], "train", st)
                job(cfg, split_dir, resume=True, decide=_mock_decide)
                self.assertEqual(status.inspect(split_dir)["phase"], "evaluate")

                seed_snap = os.path.join(full_dir, "weights", "seed_snap_000.bin")
                self.assertTrue(os.path.isfile(seed_snap))
                self.assertFalse(os.path.islink(seed_snap))
                self.assertEqual(_sha_file(seed_snap), start_sha)
                same_state(self, load_ckpt(full_dir), load_ckpt(split_dir))
                self.assertEqual(
                    _sha_file(os.path.join(full_dir, "weights", "latest.bin")),
                    _sha_file(os.path.join(split_dir, "weights", "latest.bin")),
                )
        finally:
            torch.set_num_threads(prev_threads)


class MarginalAndTraceCriticTests(unittest.TestCase):
    def test_marginal_imitate_and_policy_kl_match_exact_enumeration(self):
        spec = load()
        actor = Actor(spec, seed=17)
        base = Actor(spec, seed=23)
        actor.eval()
        base.eval()

        rec_np = _synthetic_records(spec, 4, seed=5)
        rec = torch.from_numpy(rec_np)
        hm_mask = (1 << 0) | (1 << 1) | (1 << 2)
        tm_mask = (1 << 0) | (1 << 2)
        lab = torch.tensor([[hm_mask, tm_mask, 0]] * 4, dtype=torch.float32)
        temp = 0.7

        with torch.no_grad():
            marg = actor.imitate(rec, lab, marginal=True, temperature=temp)
            single = actor.imitate(rec, lab, marginal=False, temperature=temp)
            h1, gh, lh = actor._trunk(rec, temperature=temp)
            lt_all = actor._turret_all(rec, h1, gh, temperature=temp)
            u = (h1 @ actor.Wu.t() + actor.bu) / temp
            tail = rec[:, actor.layout.tail :]
            legal, chosen = tail[:, [2, 4]], tail[:, [3, 5]]
            lu = (legal * (chosen * torch.nn.functional.logsigmoid(u) + (1 - chosen) * torch.nn.functional.logsigmoid(-u))).sum(1)

            diffs = []
            for b in range(4):
                prob_ht = 0.0
                for hi in (0, 1, 2):
                    for tj in (0, 2):
                        prob_ht += math.exp(float(lh[b, hi]) + float(lt_all[b, hi, tj]))
                exact_ll = math.log(prob_ht) + float(lu[b])
                self.assertAlmostEqual(float(marg["ll"][b]), exact_ll, places=5)
                diffs.append(abs(float(marg["ll"][b]) - float(single["ll"][b])))
            self.assertGreater(max(diffs), 1e-5)

            kl_self = finetune.policy_kl(actor, actor, rec, marginal=True, temperature=temp)
            kl_diff = finetune.policy_kl(actor, base, rec, marginal=True, temperature=temp)
            self.assertLess(float(kl_self.abs().max()), 1e-6)
            self.assertTrue(bool((kl_diff > 0).all()))

    def test_trace_critic_has_strict_gaussian_init_and_reduces_return_variance(self):
        spec = load()
        torch.manual_seed(0)
        tc = TraceCritic(spec, hidden=64)
        for name, w in (
            ("emb", tc.emb.weight),
            ("dense", tc.dense.weight),
            ("fc", tc.fc.weight),
            ("value", tc.value.weight),
        ):
            flat = w.detach().reshape(-1)
            self.assertGreater(float(flat.abs().min()), 0.0, name)
            want = (
                critic_std(spec["maxActive"]) if name == "emb"
                else CRITIC_VALUE_STD if name == "value"
                else critic_std(w[0].numel())
            )
            if flat.numel() >= 1000:
                self.assertAlmostEqual(float(flat.std()), want, delta=0.06 * want, msg=name)
            else:
                self.assertAlmostEqual(float(flat.std()), want, delta=0.35 * want, msg=name)
        for m in (tc.dense, tc.fc, tc.value):
            self.assertEqual(float(m.bias.detach().abs().max()), 0.0)

        # Synthetic matches where terminal return u depends predictably on dense[:, 0]
        L = Layout(spec)
        train_lab, hold_lab = [], []
        for i in range(16):
            rec = _synthetic_records(spec, 32, seed=100 + i)
            signal = 0.8 if (i % 2 == 0) else -0.8
            rec[:, L.dense.start] = signal
            phi = np.zeros(32, dtype=np.float32)
            u = float(signal)
            track = {"tick": np.arange(32), "phi": phi, "u": u, "place": 1 if u > 0 else 4}
            entry = {
                "job_id": f"job-{i}",
                "place": track["place"],
                "rec": rec,
                "lab": np.tile(np.array([[1, 1, 0]], dtype=np.float32), (32, 1)),
                "track": track,
                "adv": finetune.advantages(track, 0.98),
            }
            (hold_lab if i >= 12 else train_lab).append(entry)

        meta = finetune.fit_trace_critic(
            spec, train_lab, hold_lab, lam=0.98, epochs=8, lr=2.5e-4,
            hidden=32, minibatch=64, seed=1, device=torch.device("cpu"),
        )
        self.assertGreater(meta["holdout_r2_after"], meta["holdout_r2_before"])
        self.assertGreater(meta["train_r2_after"], meta["train_r2_before"])

    def test_gain_z_blocks_noisy_candidates_with_large_between_match_se(self):
        spec = load()
        base = Actor(spec, seed=31)
        actor = copy.deepcopy(base)

        rec = _synthetic_records(spec, 24, seed=77)
        lab = np.zeros((24, 3), dtype=np.float32)
        tail = rec[:, Layout(spec).tail :]
        for i in range(24):
            lab[i, 0] = 1 << int(tail[i, 0])
            lab[i, 1] = 1 << int(tail[i, 1])
        mids = np.repeat(np.arange(6, dtype=np.int32), 4)
        tr_rows = {
            "rec": rec.copy(),
            "lab": lab.copy(),
            "w": np.ones(24, dtype=np.float32),
            "match_id": mids.copy(),
            "a": np.ones(24, dtype=np.float32),
        }
        ho_a = np.tile(np.array([2.0, -1.9, 2.0, -1.9, 2.0, -1.9], dtype=np.float32), (4, 1)).T.reshape(-1)
        ho_rows = {
            "rec": rec.copy(),
            "lab": lab.copy(),
            "w": np.ones(24, dtype=np.float32),
            "match_id": mids.copy(),
            "a": ho_a,
        }
        tr_rows["ll0"] = finetune.base_ll(base, tr_rows, torch.device("cpu"), marginal=True)
        ho_rows["ll0"] = finetune.base_ll(base, ho_rows, torch.device("cpu"), marginal=True)

        update = {
            "epochs": 2, "minibatch": 12, "lr": 1e-4, "warmup_epochs": 0, "lr_end": 1e-4,
            "kl_coef": 0.8, "kl_target": 0.01, "kl_stop": 2.0, "max_grad_norm": 1.0,
        }
        res_strict = finetune.train_loop(
            copy.deepcopy(actor), base, tr_rows, ho_rows, update, torch.device("cpu"),
            seed=0, rise=0.5, objective="advantage", clip=0.2, keep=1, marginal=True, gain_z=1.645,
        )
        self.assertEqual(res_strict["score"], "holdout_trunc_gain_lb")
        self.assertEqual(res_strict["candidates"], [])
        self.assertIsNotNone(res_strict["log"][0]["holdout_gain_se"])


class MultiWindowRealTracesAndConfigsTests(unittest.TestCase):
    def test_multi_window_official_corpora_and_job_deduplication(self):
        v13_cfg = _read_json(os.path.join(HERE, "config.finetune_v13_all.json"))
        v12_cfg = _read_json(os.path.join(HERE, "config.finetune_v12_all.json"))

        v13_matches, v13_rej = official.load_matches(v13_cfg["data"], v13_cfg["code_hash"], v13_cfg["loadout"])
        self.assertEqual(len(v13_matches), 459)
        self.assertEqual(sum(len(m["rows"]) for m in v13_matches), 222461)
        self.assertFalse(any(r.get("why") == "duplicate_job_id" for r in v13_rej))

        tr_m, ho_m = official.split_holdout(v13_matches, 0.2, mode="job_hash")
        self.assertGreater(len(ho_m), 60)
        self.assertLess(len(ho_m), 125)
        self.assertEqual(len(tr_m) + len(ho_m), 459)

        v12_matches, _ = official.load_matches(v12_cfg["data"], v12_cfg["code_hash"], v12_cfg["loadout"])
        self.assertEqual(len(v12_matches), 587)
        self.assertEqual(sum(len(m["rows"]) for m in v12_matches), 281862)

        dedup_dirs = [
            os.path.join(REPO, "docs/tank/traces/2026-11-30_oneshot_official_main"),
            os.path.join(REPO, "docs/tank/traces/2026-12-01_08hkt"),
        ]
        dedup_m, dedup_rej = official.load_matches(dedup_dirs, official.MAIN_CODE_HASH, "boost")
        self.assertEqual(len(dedup_m), 231)
        self.assertEqual(sum(1 for r in dedup_rej if r["why"] == "duplicate_job_id"), 77)

    def test_all_new_paradigm_configs_pass_guards_and_use_disjoint_dev_seeds(self):
        boost = load_config(os.path.join(HERE, "config.continue_boost.json"))
        self.assertEqual(guard.check_config(boost), [])
        for k in guard.LR_KEYS:
            self.assertTrue(0 < boost["ppo"][k] < guard.LR_CAP, k)
        self.assertTrue(boost["ppo"]["undo_kl_breach"])
        self.assertEqual(boost["continuation"], {"critic_warmup_iterations": 40, "actor_warmup_iterations": 20})
        self.assertEqual(boost["league"]["learner_loadouts"], {"boost": 1.0})

        ft_v13 = _read_json(os.path.join(HERE, "config.finetune_v13_all.json"))
        ft_v12 = _read_json(os.path.join(HERE, "config.finetune_v12_all.json"))
        for cfg, ver in ((ft_v13, 13), (ft_v12, 12)):
            finetune.check_update(cfg["update"])
            obj = finetune.check_objective(cfg)
            self.assertEqual(obj["gain_z"], 1.645)
            self.assertEqual(obj["value_warmup_epochs"], 4)
            self.assertLess(cfg["update"]["lr"], 3e-4)
            self.assertEqual(finetune.live_actor(cfg)["version"], ver)
            finetune.check_plan(cfg)

        used: list[tuple[str, set[int]]] = [
            ("gates_0_199", set(range(0, 200))),
            ("research_dev", set(RESEARCH_DEV)),
        ]
        funded = load_config(os.path.join(HERE, "config.continue_funded.json"))["play_check"]
        ft_base = _read_json(os.path.join(HERE, "config.finetune.json"))["check"]
        for tag, plan in (
            ("continue_funded", funded),
            ("finetune_base", ft_base),
            ("continue_boost", boost["play_check"]),
            ("finetune_v13_all", ft_v13["check"]),
            ("finetune_v12_all", ft_v12["check"]),
        ):
            for name in playcheck.plan_readings(plan):
                r = plan[name]
                used.append((f"{tag}.{name}", set(range(r["first"], r["first"] + r["seeds"]))))

        for i, (n1, s1) in enumerate(used):
            for n2, s2 in used[i + 1 :]:
                self.assertFalse(s1 & s2, f"dev seed overlap between {n1} and {n2}")

    def test_all_sbatch_and_shell_scripts_pass_bash_syntax_check(self):
        scripts = sorted(
            os.path.join(HERE, n)
            for n in os.listdir(HERE)
            if n.endswith((".sbatch", ".sh"))
        )
        self.assertGreaterEqual(len(scripts), 5)
        for path in scripts:
            proc = subprocess.run(["bash", "-n", path], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, f"{path}: {proc.stderr}")


if __name__ == "__main__":
    unittest.main()
