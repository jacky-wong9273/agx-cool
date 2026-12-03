"""Returns, the critic's state and the PPO update."""

import itertools
import random
import tempfile
import unittest

import numpy as np
import torch

from tank.sim.arena import Arena
from tank.v10 import ppo, splits, state
from tank.v10.model import Actor, Critic
from tank.v10.rollout import Runner, concat
from tank.v10.spec import Layout, load

from . import util

SPEC = load()
L = Layout(SPEC)
PPO = {"epochs": 2, "minibatch": 256, "clip": 0.2, "kl_target": 0.01, "lambda": 0.98, "max_grad_norm": 1.0,
       "aux_place": 0.1, "aux_points": 0.1, "potential": True}  # fmt: skip


class Returns(unittest.TestCase):
    def test_potential_is_zero_sum_bounded_and_ordered_by_points(self):
        rng = random.Random(1)
        for _ in range(200):
            pts = [rng.randrange(0, 40) for _ in range(4)]
            phi = [state.potential(pts, s) for s in range(4)]
            self.assertAlmostEqual(sum(phi), 0.0, places=9)
            self.assertTrue(all(-1 < p < 1 for p in phi))
            for a, b in itertools.combinations(range(4), 2):
                self.assertEqual(pts[a] > pts[b], phi[a] > phi[b] + 1e-12)
        self.assertEqual(state.potential([6, 6, 6, 6], 2), 0.0)

    def test_utility_is_the_pairwise_place_score(self):
        self.assertEqual([state.utility([0, 1, 2, 3], s) for s in range(4)], [1.0, 1 / 3, -1 / 3, -1.0])
        self.assertEqual([state.utility([0, 0, 2, 2], s) for s in range(4)], [2 / 3, 2 / 3, -2 / 3, -2 / 3])
        self.assertEqual([state.utility([0, 0, 0, 0], s) for s in range(4)], [0.0] * 4)
        for p in itertools.product(range(4), repeat=4):
            self.assertAlmostEqual(sum(state.utility(list(p), s) for s in range(4)), 0.0, places=9)

    def test_gae_with_lambda_one_is_the_final_utility_minus_the_value(self):
        rng = np.random.default_rng(0)
        U = rng.normal(size=40).astype(np.float32)
        traj = np.repeat(np.arange(4), 10)
        tick = np.tile(np.arange(1, 21, 2), 4)
        u = np.repeat(rng.normal(size=4), 10).astype(np.float32)
        adv, ret = ppo.gae(U, traj, tick, u, 1.0)
        np.testing.assert_allclose(adv, u - U, atol=1e-5)
        np.testing.assert_allclose(ret, u, atol=1e-5)

    def test_gae_with_lambda_zero_is_the_one_step_difference(self):
        U = np.array([0.1, 0.4, -0.2, 0.3, 0.0], dtype=np.float32)
        traj = np.array([0, 0, 0, 1, 1])
        tick = np.array([1, 3, 5, 1, 3])
        u = np.array([1, 1, 1, -1, -1], dtype=np.float32)
        adv, _ = ppo.gae(U, traj, tick, u, 0.0)
        np.testing.assert_allclose(adv, [0.3, -0.6, 1.2, -0.3, -1.0], atol=1e-6)

    def test_gae_decays_per_tick_not_per_decision(self):
        U = np.zeros(3, dtype=np.float32)
        traj = np.zeros(3, dtype=np.int32)
        u = np.ones(3, dtype=np.float32)
        near, _ = ppo.gae(U, traj, np.array([1, 3, 5]), u, 0.9)
        far, _ = ppo.gae(U, traj, np.array([1, 3, 45]), u, 0.9)  # a death between the last two decisions
        self.assertAlmostEqual(float(near[0]), 0.9**4, places=6)
        self.assertAlmostEqual(float(far[1]), 0.9**42, places=6)
        self.assertEqual(float(near[2]), 1.0)


class CriticState(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.w = util.weights_file(cls.tmp.name, 2)
        cls.runner = Runner()
        cls.out = cls.runner.play(splits.seed("smoke", 2000), util.self_play(cls.w))
        cls.data = concat(cls.out["data"])

    @classmethod
    def tearDownClass(cls):
        cls.runner.close()
        cls.tmp.cleanup()

    def test_rows_carry_the_final_result_of_their_seat(self):
        d = self.data
        for traj in range(4):
            m = d["traj"] == traj
            self.assertEqual(set(d["place"][m].tolist()), {self.out["placement"][traj]})
            self.assertEqual(set(d["u"][m].tolist()), {np.float32(state.utility(self.out["placement"], traj))})
            self.assertTrue((np.diff(d["tick"][m]) > 0).all())
        self.assertAlmostEqual(float(sum(d["u"][d["traj"] == t][0] for t in range(4))), 0.0, places=6)
        self.assertTrue((np.abs(d["phi"]) < 1).all())

    def test_critic_and_actor_use_the_same_frame(self):
        # The 9x9 terrain window that agent.js wrote into the record must equal the window around
        # the same cell in the critic's rotated terrain (the two are implemented separately).
        # agent.js centres on the observation's own ``cell`` (the destination while moving).
        d, n = self.data, 21
        js_to_py = {1: {0}, 2: {1}, 3: {2}, 4: {3, 4}, 5: {5}, 6: {6}}
        checked = moving = 0
        for i in range(0, len(d["tick"]), 7):
            rec = d["rec"][i]
            dense = rec[L.dense]
            ox, oy = round(float(dense[4]) * (n - 1)), round(float(dense[5]) * (n - 1))
            items = {int(p): int(c) for c, p in zip(d["cells"][i], d["planes"][i]) if c >= 0 and p in (state.P_OWN, state.P_OWN_DEST)}
            if dense[77]:
                moving += 1
                self.assertEqual(items[state.P_OWN_DEST], oy * n + ox)
            else:
                self.assertEqual(int(d["own"][i]), oy * n + ox)
                self.assertEqual(items, {state.P_OWN: oy * n + ox})
            ids = rec[L.active].astype(int)[:81]
            grid = d["grid"][i].reshape(n, n)
            for j, a in enumerate(ids):
                self.assertEqual(a // 7, j)
                gx, gy = ox - 4 + j % 9, oy - 4 + j // 9
                if 0 <= gx < n and 0 <= gy < n:
                    self.assertIn(int(grid[gy, gx]), js_to_py[a % 7], (i, j))
                    checked += 1
                else:
                    self.assertEqual(a % 7, 0)
        self.assertGreater(checked, 4000)
        self.assertGreater(moving, 20)

    def test_every_seat_starts_in_the_same_canonical_cell(self):
        a = Arena(splits.seed("smoke", 2001))
        a.begin()
        enc = state.Encoder(a)
        own = {enc.encode(s)[5] for s in range(4)}
        self.assertEqual(own, {2 * 21 + 2})
        for s in range(4):
            grid, cells, planes, vals, vec, _ = enc.encode(s)
            self.assertEqual(vec[0], 1.0)  # own tank first, alive
            self.assertEqual((planes[cells >= 0] == state.P_OWN).sum(), 1)
            self.assertEqual(sorted(planes[cells >= 0].tolist())[:4], [0, 2, 3, 4])  # own, then the rivals by relative seat

    def test_critic_starts_at_the_potential_and_learns_a_target(self):
        torch.manual_seed(0)
        d = self.data
        critic = Critic(21, channels=8, blocks=1, hidden=32)
        idx = np.arange(0, len(d["tick"]), 3)
        args = ppo.to_device(d, ppo.CRITIC_KEYS, idx, torch.device("cpu"))
        v, place, points = critic(*args)
        self.assertEqual(tuple(v.shape), (len(idx),))
        self.assertEqual(tuple(place.shape), (len(idx), 4))
        self.assertLess(float(v.detach().abs().max()), 0.05)  # U is close to Phi at initialization (model.CRITIC_VALUE_STD)
        target = torch.from_numpy(d["u"][idx] - d["phi"][idx])
        opt = torch.optim.Adam(critic.parameters(), lr=3e-3)
        first = None
        for _ in range(40):
            loss = (critic(*args)[0] - target).pow(2).mean()
            first = first if first is not None else loss.item()
            opt.zero_grad()
            loss.backward()
            opt.step()
        self.assertLess(loss.item(), 0.5 * first)

    def test_one_update_moves_both_networks_and_reports_finite_numbers(self):
        torch.manual_seed(0)
        actor = Actor(SPEC, seed=2)
        actor.load_blob(np.fromfile(self.w, dtype="<f4"))
        critic = Critic(21, channels=8, blocks=1, hidden=32)
        before_a = actor.blob().copy()
        before_c = [p.detach().clone() for p in critic.parameters()]
        opt_a = torch.optim.Adam(actor.parameters(), lr=3e-4)
        opt_c = torch.optim.Adam(critic.parameters(), lr=3e-4)
        stats = ppo.update(actor, critic, opt_a, opt_c, self.data, PPO, torch.device("cpu"), np.random.default_rng(0), 0.01)
        self.assertEqual(stats["rows"], len(self.data["tick"]))
        self.assertLess(stats["logp_js_torch_max_abs"], 2e-4)
        self.assertTrue(all(np.isfinite(v) for v in stats.values() if isinstance(v, float)))
        self.assertGreater(stats["actor_steps"], 0)
        self.assertGreater(stats["ent"], 0.5)
        self.assertLess(abs(stats["kl"]), 0.05)
        self.assertFalse(np.array_equal(before_a, actor.blob()))
        self.assertTrue(any(not torch.equal(b, p) for b, p in zip(before_c, critic.parameters())))
        # the change is a small step, not a blow-up
        self.assertLess(np.abs(actor.blob() - before_a).max(), 0.05)

    def test_the_policy_gradient_raises_the_probability_of_rewarded_actions(self):
        actor = Actor(SPEC, seed=2)
        rec = torch.from_numpy(self.data["rec"][:512])
        good = torch.zeros(512)
        good[::2] = 1.0
        before = actor(rec)["logp"].detach()
        opt = torch.optim.SGD(actor.parameters(), lr=0.05)
        for _ in range(5):
            loss = -(actor(rec)["logp"] * (good - 0.5)).mean()
            opt.zero_grad()
            loss.backward()
            opt.step()
        after = actor(rec)["logp"].detach()
        self.assertGreater(float((after - before)[::2].mean()), 0.0)
        self.assertLess(float((after - before)[1::2].mean()), 0.0)


if __name__ == "__main__":
    unittest.main()
