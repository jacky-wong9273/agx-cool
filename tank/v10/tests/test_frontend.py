"""agent.js: the front end shared by training and deployment."""

import base64
import json
import math
import tempfile
import unittest

import numpy as np
import torch

from tank.sim import corpus, parity
from tank.sim.arena import Arena
from tank.sim.jshost import JsHost
from tank.sim.packet import parse_packet
from tank.v10 import export, splits
from tank.v10.model import Actor
from tank.v10.rollout import Runner, concat
from tank.v10.spec import AGENT_JS, Layout, from_js, load

from . import util

SPEC = load()
L = Layout(SPEC)


class Spec(unittest.TestCase):
    def test_spec_json_is_what_agent_js_declares(self):
        self.assertEqual(load(), from_js())

    def test_parameter_count_and_record_width_follow_from_the_sizes(self):
        s = SPEC
        h, f, g = s["hidden"], s["optF"], s["optG"]
        params = (s["rows"] * h + h * s["dense"] + h + h * h + h + g * h + g + g * h + g + g * f + g * f + g + g + 2 * h + 2)
        self.assertEqual(s["params"], params)
        self.assertEqual(s["rec"], 2 + s["maxActive"] + s["dense"] + 1 + s["hullMax"] * f + 1 + s["turMax"] * f + 7)
        self.assertEqual(sum(p.numel() for p in Actor(s).parameters()), params)

    def test_blob_round_trip(self):
        a, b = Actor(SPEC, seed=3), Actor(SPEC, seed=4)
        self.assertFalse(np.array_equal(a.blob(), b.blob()))
        b.load_blob(a.blob())
        self.assertTrue(np.array_equal(a.blob(), b.blob()))
        with self.assertRaises(Exception):
            b.load_blob(a.blob()[:-1])


class Play(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.w = util.weights_file(cls.tmp.name, 7)
        cls.runner = Runner()
        cls.outs = [cls.runner.play(splits.seed("smoke", 1000 + i), util.self_play(cls.w, shift=i)) for i in range(3)]
        cls.data = concat([p for o in cls.outs for p in o["data"]])

    @classmethod
    def tearDownClass(cls):
        cls.runner.close()
        cls.tmp.cleanup()

    def test_matches_finish_without_exceptions_or_packet_faults(self):
        for o in self.outs:
            self.assertEqual(o["errors"], [])
            self.assertEqual(o["faults"], [0, 0, 0, 0])
            self.assertEqual(o["left"], [False] * 4)
            self.assertEqual(o["rows"], sum(o["calls"]))

    def test_the_masks_leave_only_rejections_no_seat_can_foresee(self):
        # A seat cannot see a hull that enters the same cell on the same tick or sits hidden in grass.
        allowed = {"go.blocked_tank"}
        seen = set()
        for o in self.outs:
            seen |= set(o["rejected"])
        self.assertLessEqual(seen, allowed, seen)

    def test_records_are_well_formed(self):
        rec = self.data["rec"]
        self.assertEqual(rec.shape[1], SPEC["rec"])
        self.assertTrue(np.isfinite(rec).all())
        n_active = rec[:, 1].astype(int)
        act = rec[:, L.active].astype(int)
        self.assertTrue((n_active >= 81).all() and (n_active <= SPEC["maxActive"]).all())
        for i in range(0, len(rec), 37):
            row = act[i]
            used = row[: n_active[i]]
            self.assertTrue((used >= 0).all() and (used < SPEC["rows"]).all())
            self.assertEqual(len(set(used.tolist())), len(used))
            self.assertTrue((row[n_active[i]:] == -1).all())
        n_h, n_t = rec[:, L.n_hull].astype(int), rec[:, L.n_tur].astype(int)
        a_h, a_t, s_legal, s_use, b_legal, b_use, logp = (rec[:, L.tail + i] for i in range(7))
        self.assertTrue((n_h >= 1).all() and (n_h <= SPEC["hullMax"]).all())
        self.assertTrue((n_t >= 1).all() and (n_t <= SPEC["turMax"]).all())
        self.assertTrue((a_h < n_h).all() and (a_t < n_t).all() and (a_h >= 0).all() and (a_t >= 0).all())
        self.assertTrue((s_use <= s_legal).all() and (b_use <= b_legal).all())
        self.assertTrue((logp <= 1e-6).all())
        # every head is exercised
        self.assertGreater(len(set(a_h.tolist())), 3)
        self.assertGreater(len(set(a_t.tolist())), 3)
        self.assertGreater(s_use.sum(), 0)
        self.assertGreater(b_use.sum(), 0)

    def test_features_stay_in_a_bounded_range(self):
        rec = self.data["rec"]
        dense = rec[:, L.dense]
        self.assertLess(np.abs(dense).max(), 8.0)
        self.assertLess(np.abs(rec[:, L.hull]).max(), 8.0)
        self.assertLess(np.abs(rec[:, L.tur]).max(), 8.0)

    def test_torch_reproduces_the_log_probability_computed_in_javascript(self):
        actor = Actor(SPEC, seed=0)
        actor.load_blob(np.fromfile(self.w, dtype="<f4"))
        with torch.no_grad():
            out = actor(torch.from_numpy(self.data["rec"]))
        diff = (out["logp"].numpy() - self.data["rec"][:, -1]).__abs__().max()
        self.assertLess(diff, 2e-4, diff)
        self.assertTrue((out["entropy"].numpy() > 0).all())

    def test_the_canonical_frame_makes_the_four_spawns_look_alike(self):
        # The engine starts every tank facing along the same rotated direction, so the hull and
        # turret rows of the first record must be equal for all four seats.
        cat = SPEC["rows"] - 46
        first = {}
        for traj in range(4):
            row = self.data["rec"][self.data["traj"] == traj][0]
            ids = row[L.active].astype(int)[: int(row[1])]
            first[traj] = sorted(i - cat for i in ids if cat <= i < cat + 12)
        self.assertEqual(len({tuple(v) for v in first.values()}), 1, first)
        self.assertEqual(len(first[0]), 2)

    def test_sampling_follows_the_recorded_probabilities(self):
        seed = splits.seed("smoke", 1000)
        obs = Arena(seed).begin()[0]
        n = 3000
        with JsHost() as host:
            host.put("w", self.w)
            host.load("a", file=AGENT_JS, shared={"V10_WEIGHTS": "w"})
            ops = []
            for i in range(n):
                ops.append({"op": "call", "slot": "a", "fn": "v10_reset", "args": [{"mode": "sample", "seed": i, "trace": True, "strict": True}]})
                ops.append({"op": "act", "slot": "a", "obs": obs})
                ops.append({"op": "call", "slot": "a", "fn": "v10_take", "args": []})
            res = host.multi(ops)
        rec = np.stack([np.frombuffer(base64.b64decode(r["b64"]), dtype="<f4") for r in res[2::3]])
        self.assertEqual(rec.shape, (n, SPEC["rec"]))
        keys = [tuple(r[L.tail: L.tail + 6].astype(int).tolist()) for r in rec]
        prob = {}
        count = {}
        for k, r in zip(keys, rec):
            prob[k] = math.exp(float(r[-1]))
            count[k] = count.get(k, 0) + 1
        self.assertGreater(len(prob), 20)
        self.assertLessEqual(sum(prob.values()), 1.0 + 1e-3)
        self.assertGreater(sum(prob.values()), 0.9)
        for k, p in prob.items():
            self.assertLess(abs(count[k] - n * p), 5.0 * math.sqrt(n * p * (1 - p)) + 1.0, (k, count[k], n * p))

    def test_a_seeded_agent_is_reproducible_and_seeds_matter(self):
        a = self.runner.play(splits.seed("smoke", 1000), util.self_play(self.w))
        self.assertEqual(a["placement"], self.outs[0]["placement"])
        self.assertTrue(np.array_equal(concat(a["data"])["rec"], concat(self.outs[0]["data"])["rec"]))
        self.assertFalse(np.array_equal(self.outs[0]["data"][0]["rec"][:50], self.outs[1]["data"][0]["rec"][:50]))


class Frame(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.w = util.weights_file(cls.tmp.name, 5)
        cls.obs, cls.packets, cls.res = util.record(cls.w, splits.seed("smoke", 777), seat=1)
        # a sampling agent with its own seeded stream uses every command; it is still a function of its inputs
        cls.sample = {"mode": "sample", "seed": 11}
        cls.s_obs, cls.s_packets, _ = util.record(cls.w, splits.seed("smoke", 778), seat=2, loadout="shield", opts=cls.sample)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_argmax_play_is_a_function_of_the_observations(self):
        self.assertGreater(len(self.obs), 150)
        self.assertEqual(self.res["faults"][1], 0)
        self.assertEqual(util.replay(self.w, self.obs), self.packets)

    def test_turning_the_arena_turns_the_answer(self):
        kinds = {c["type"] for p in self.s_packets for c in p["commands"]}
        self.assertEqual(kinds, {"aim", "fire", "go", "turn", "skill", "bomb"})
        self.assertTrue(any(o["shells"] for o in self.s_obs) and any(o["bombs"] for o in self.s_obs))
        self.assertTrue(any(o["rivals"] for o in self.s_obs) and any(o["pickups"] for o in self.s_obs))
        self.assertTrue(any("map" in o for o in self.s_obs[1:]))
        for turns in (1, 2, 3):
            got = util.replay(self.w, [util.rotate(o, turns) for o in self.obs])
            self.assertEqual(got, [util.rotate_packet(p, turns) for p in self.packets], turns)
            got = util.replay(self.w, [util.rotate(o, turns) for o in self.s_obs], loadout="shield", opts=self.sample)
            self.assertEqual(got, [util.rotate_packet(p, turns) for p in self.s_packets], turns)

    def test_first_packet_carries_the_loadout_and_later_ones_do_not(self):
        self.assertEqual(self.packets[0].get("loadout"), "boost")
        self.assertTrue(all("loadout" not in p for p in self.packets[1:]))

    def test_one_crew_and_one_hull_command_alternate(self):
        crew = {"aim", "fire", "skill", "bomb"}
        for o, p in zip(self.obs, self.packets):
            kinds = [c["type"] in crew for c in p["commands"]]
            self.assertLessEqual(len(kinds), 8)
            if not o["me"]["moving"] and len(kinds) > 1 and kinds[0] and not all(kinds):
                self.assertFalse(kinds[1], p)  # hull command directly after the first crew command

    def test_exported_file_matches_the_training_front_end_and_survives_malformed_input(self):
        w = np.fromfile(self.w, dtype="<f4")
        opts = {"mode": "argmax", "loadout": "pierce"}
        src = export.build(w, opts, "test")
        self.assertLess(len(src.encode()), export.LIMITS["source_bytes_project"])
        runs = export.record(src, 2)
        self.assertEqual(sum(r["faults"] + r["caught"] + len(r["errors"]) for r in runs), 0)
        same = export.check_training_front_end(w, opts, runs, self.tmp.name)
        self.assertTrue(same["passed"], same)
        faults = export.check_faults(src, runs[:1])
        self.assertTrue(faults["passed"], faults)
        self.assertGreater(faults["cases"], 300)
        q = export.check_quickjs(src, runs[:1])
        if not q["ran"]:
            self.skipTest(q["why"])
        self.assertEqual((q["equal"], q["throws"]), (q["observations"], 0))

    def test_wrong_weight_count_is_refused(self):
        with self.assertRaises(ValueError):
            export.build(np.zeros(10, dtype="<f4"), {}, "x")


class OfficialObservations(unittest.TestCase):
    """The front end on the observations the platform actually sent (26 seats, 5,973 calls)."""

    def test_every_official_observation_gets_a_legal_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = corpus.extract(tmp)
            if d is None:
                c = corpus.CONSTRUCTION
                self.skipTest(f"corpus commit {c.commit[:8]} not in this clone; git fetch origin {c.fetch}")
            w = util.weights_file(tmp, 9)
            total = seats = 0
            for _, exp in parity.corpus_files(d):
                if exp is None:
                    continue
                rows = parity.load_export(exp)["rows"]
                obs = [r["observation"] for r in rows]
                seats += 1
                for skill in ("shield", "pierce"):
                    for o, p in zip(obs, util.replay(w, obs, loadout=skill)):
                        self.assertIsInstance(p, dict, p)
                        parse_packet(json.loads(json.dumps(p)), first=bool(o["first"]))
                        total += 1
            self.assertEqual((seats, total), (26, 2 * 5973))


if __name__ == "__main__":
    unittest.main()
