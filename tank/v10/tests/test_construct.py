"""Label mode, imitation, the capacity probe, sparring clones, and the guards around a training run."""

import argparse
import copy
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np
import torch

from tank.sim import stamp
from tank.sim.jshost import JsHost
from tank.v10 import VERSION, clones, evaluate, export, guard, preflight, probe, splits
from tank.v10.fit import FLAGS, coverage, fit
from tank.v10.league import League
from tank.v10.model import Actor
from tank.v10.rollout import LAB, Runner
from tank.v10.spec import AGENT_JS, HERE, REPO, Layout, load
from tank.v10.train import load_config, run

from . import util

SPEC = load()
L = Layout(SPEC)
SC45 = os.path.join(REPO, splits.ANCHORS["sc45"])
CONTROLLER = os.path.join(REPO, splits.ANCHORS["controller"])


def label_rows(weights, pairs, opts=None):
    """(rec, lab, flags) of a fresh agent in label mode fed (observation, packet) pairs."""
    with JsHost() as host:
        host.put("w", weights)
        host.load("lab", file=AGENT_JS, shared={"V10_WEIGHTS": "w"})
        host.call("lab", "v10_reset", {"trace": True, **(opts or {})})
        flags = [host.call("lab", "v10_label", o, p) for o, p in pairs]
        rec = np.frombuffer(host.call("lab", "v10_take"), dtype="<f4").reshape(-1, SPEC["rec"]).copy()
        lab = np.frombuffer(host.call("lab", "v10_take_labels"), dtype="<f4").reshape(-1, LAB).copy()
    return rec, lab, flags


class LabelMode(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.w = util.weights_file(cls.tmp.name, seed=3)
        cls.obs, cls.packets, _ = util.record(cls.w, splits.seed("smoke", 800), seat=1)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_agents_own_packets_are_on_offer_and_the_features_are_those_of_play(self):
        opts = {"mode": "argmax", "loadout": "boost", "strict": True}
        with JsHost() as host:
            host.put("w", self.w)
            host.load("a", file=AGENT_JS, shared={"V10_WEIGHTS": "w"}, seed=1)
            host.call("a", "v10_reset", {**opts, "trace": True})
            again = [host.act("a", o)["packet"] for o in self.obs]
            played = np.frombuffer(host.call("a", "v10_take"), dtype="<f4").reshape(-1, SPEC["rec"]).copy()
        self.assertEqual(again, self.packets)
        rec, lab, flags = label_rows(self.w, list(zip(self.obs, self.packets)))
        self.assertEqual(len(rec), len(self.obs))
        self.assertGreater(len(rec), 100)
        # the label mode sees what the playing agent saw
        np.testing.assert_array_equal(rec[:, : L.tail], played[:, : L.tail])
        self.assertEqual(set(flags), {0})
        a_h, a_t = played[:, L.tail].astype(int), played[:, L.tail + 1].astype(int)
        self.assertTrue(((lab[:, 0].astype(int) >> a_h) & 1).all())
        self.assertTrue(((lab[:, 1].astype(int) >> a_t) & 1).all())
        np.testing.assert_array_equal(rec[:, L.tail + 3], played[:, L.tail + 3])  # skill
        np.testing.assert_array_equal(rec[:, L.tail + 5], played[:, L.tail + 5])  # bomb

    def test_labels_do_not_depend_on_the_corner_the_seat_starts_in(self):
        pairs = list(zip(self.obs, self.packets))[:150]
        _, base, _ = label_rows(self.w, pairs)
        for turns in (1, 2, 3):
            turned = [(util.rotate(o, turns), util.rotate_packet(p, turns)) for o, p in pairs]
            _, lab, _ = label_rows(self.w, turned)
            np.testing.assert_array_equal(lab, base, err_msg=f"{turns} quarter turns")

    def test_what_a_packet_says_beyond_one_step_is_flagged_not_guessed(self):
        o = copy.deepcopy(next(x for x in self.obs if x["me"]["ammo"] > 0))
        o["me"]["skillCd"] = 5
        cases = {
            "two steps": ({"commands": [{"type": "go"}, {"type": "go"}]}, FLAGS["beyond"]),
            "skill on cooldown": ({"commands": [{"type": "skill"}]}, FLAGS["unavailable"]),
            "turn without a step": ({"commands": [{"type": "turn", "side": "left"}]}, FLAGS["turnOnly"]),
            "nothing": ({"commands": []}, 0),
        }  # fmt: skip
        for name, (packet, flag) in cases.items():
            _, lab, flags = label_rows(self.w, [(o, packet)])
            self.assertEqual(flags[0] & (FLAGS["beyond"] | FLAGS["unavailable"] | FLAGS["turnOnly"]), flag, name)
            self.assertEqual(int(lab[0, 2]), flags[0], name)
            self.assertGreater(lab[0, 0], 0, name)
            self.assertGreater(lab[0, 1], 0, name)
        dry = next((x for x in self.obs if x["me"]["ammo"] == 0), None)
        if dry is not None:
            _, _, flags = label_rows(self.w, [(dry, {"commands": [{"type": "fire"}]})])
            self.assertTrue(flags[0] & FLAGS["fireUnavailable"])
        # a step into a wall is not on offer; a step into an open cell is
        seen = set()
        for o in self.obs[:200]:
            _, _, flags = label_rows(self.w, [(o, {"commands": [{"type": "go"}]})])
            seen.add(flags[0] & FLAGS["hull"])
        self.assertEqual(seen, {0, FLAGS["hull"]})

    def test_label_needs_trace_and_malformed_packets_do_not_throw(self):
        with JsHost() as host:
            host.put("w", self.w)
            host.load("lab", file=AGENT_JS, shared={"V10_WEIGHTS": "w"})
            host.call("lab", "v10_reset", {})
            with self.assertRaises(Exception):
                host.call("lab", "v10_label", self.obs[0], self.packets[0])
        for packet in (None, {}, {"commands": None}, {"commands": [None, {"type": "aim"}, {"type": "warp"}]}):
            _, lab, _ = label_rows(self.w, [(self.obs[5], packet)])
            self.assertEqual(lab.shape, (1, LAB))


class Imitation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.w = util.weights_file(cls.tmp.name, seed=5)
        r = Runner({"max_ticks": 300})
        try:
            cls.own = r.play(splits.seed("smoke", 810), util.self_play(cls.w))
            seats = [{"kind": "shadow", "file": SC45, "name": "sc45"}, {"kind": "js", "file": CONTROLLER, "name": "controller"},
                     {"kind": "shadow", "file": CONTROLLER, "name": "controller"}, {"kind": "js", "file": SC45, "name": "sc45"}]  # fmt: skip
            cls.shadow = r.play(splits.seed("smoke", 811), seats)
            plain = [{"kind": "js", "file": s["file"], "name": s["name"]} for s in seats]
            cls.plain = r.play(splits.seed("smoke", 811), plain, collect=False)
        finally:
            r.close()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_likelihood_of_the_actors_own_choice_is_its_log_probability(self):
        rec = torch.from_numpy(np.concatenate([p["rec"] for p in self.own["data"]]))
        actor = Actor(SPEC, seed=5)
        tail = rec[:, L.tail :]
        lab = torch.stack([2.0 ** tail[:, 0], 2.0 ** tail[:, 1], torch.zeros(len(rec))], dim=1)
        with torch.no_grad():
            out = actor.imitate(rec, lab)
            logp = actor(rec)["logp"]
            everything = torch.stack([torch.full((len(rec),), 2.0 ** SPEC["hullMax"] - 1), torch.full((len(rec),), 2.0 ** SPEC["turMax"] - 1),
                                      torch.zeros(len(rec))], dim=1)  # fmt: skip
            free = actor.imitate(rec, everything)
        np.testing.assert_allclose(out["ll"].numpy(), logp.numpy(), atol=2e-5)
        # a mask that allows every option carries no information about hull or turret
        np.testing.assert_allclose(free["ll_parts"][:, :2].numpy(), 0.0, atol=2e-5)
        self.assertTrue(bool(free["agree_hull"].all()) and bool(free["agree_turret"].all()))

    def test_a_shadowed_strategy_plays_exactly_as_it_does_alone(self):
        for key in ("placement", "points", "ticks", "kills", "deaths", "stars"):
            self.assertEqual(self.shadow[key], self.plain[key], key)
        self.assertEqual(self.shadow["errors"], [])
        self.assertEqual(self.shadow.get("label_errors", 0), 0)
        self.assertEqual([(p["seat"], p["name"]) for p in self.shadow["labels"]], [(0, "sc45"), (2, "controller")])
        for p in self.shadow["labels"]:
            self.assertEqual(len(p["rec"]), len(p["lab"]))
            self.assertGreater(len(p["rec"]), 100)
            self.assertEqual(p["lab"].shape[1], LAB)
            self.assertTrue((p["lab"][:, :2] >= 1).all())
        self.assertNotIn("labels", self.plain)

    def test_fitting_raises_the_likelihood_of_held_out_decisions(self):
        parts = self.shadow["labels"]
        data = {"rec": np.concatenate([p["rec"] for p in parts]), "lab": np.concatenate([p["lab"] for p in parts])}
        n = len(data["rec"]) * 3 // 4
        train = {k: v[:n] for k, v in data.items()}
        held = {k: v[n:] for k, v in data.items()}
        actor, rep = fit(SPEC, train, held, seed=0, epochs=6, batch=64)
        self.assertLess(rep["held_out_after"]["nll"], rep["held_out_before"]["nll"])
        self.assertEqual(rep["initialization"][:6], "random")
        self.assertEqual(actor.blob().size, SPEC["params"])
        cov = coverage(data["lab"])
        self.assertEqual(cov["decisions"], len(data["rec"]))
        self.assertGreater(cov["one_step_exact"], 0.5)


class CapacityProbe(unittest.TestCase):
    def test_a_smoke_probe_runs_end_to_end_and_never_passes_the_gate(self):
        with tempfile.TemporaryDirectory() as d:
            rep = probe.run(d, matches=4, held_matches=2, epochs=2, play_seeds=2, smoke=True, log=lambda r: None)
            self.assertEqual(rep["gate"]["name"], "stage1_capacity")
            self.assertFalse(rep["gate"]["passed"])
            self.assertIn("smoke", rep["gate"]["note"])
            self.assertEqual(rep["seeds"]["stream"], "smoke")
            self.assertEqual(rep["agent_js_sha256"], guard.file_sha(AGENT_JS))
            self.assertEqual(rep["sim_sha256"], stamp.engine_sha())
            self.assertGreater(rep["coverage"]["fit"]["decisions"], 1000)
            self.assertEqual(rep["play"]["errors"], {"cand": 0, "ref": 0})
            self.assertTrue(os.path.exists(os.path.join(d, "probe_actor.bin")))
            with open(os.path.join(d, "probe.json")) as f:
                self.assertEqual(json.load(f)["gate"], rep["gate"])

    def test_the_gate_needs_the_full_number_of_dev_seeds_and_a_training_anchor(self):
        self.assertGreaterEqual(probe.GATE_SEEDS, 200)
        with self.assertRaises(ValueError):
            probe.run("/tmp/unused", teacher="edge")
        # recording seeds sit at the end of the train stream, away from every training run
        for seed in guard.TRAIN_SEEDS:
            self.assertLess(seed * 2_500_000 + 2_000_000, probe.FIT_FIRST)
        self.assertLess(probe.HELD_FIRST + 10_000, splits.STREAMS["train"][1])


class Clones(unittest.TestCase):
    """Exports written by the simulator in the official format stand in for exports of another player."""

    AGENT = "11111111-2222-4333-8444-555555555555"

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = os.path.join(cls.tmp.name, "exports")
        os.makedirs(cls.dir)
        files = [SC45, CONTROLLER, os.path.join(REPO, splits.ANCHORS["rusher"]), os.path.join(REPO, splits.ANCHORS["sniper"])]
        cls.jobs = []
        for i in range(6):
            seed = splits.seed("smoke", 820 + i)
            path = os.path.join(cls.dir, f"pending_{i}.jsonl")
            job = clones.sim_export(path, seed, 0, files, cls.AGENT)
            os.rename(path, os.path.join(cls.dir, f"{job}_training.jsonl"))
            cls.jobs.append(job)
        cls.files = clones.dir_files(cls.dir)
        cls.man = clones.manifest(cls.files)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_identity_comes_from_the_metadata_and_broken_files_are_left_out(self):
        self.assertEqual(len(self.man["jobs"]), 6)
        self.assertEqual(self.man["rejected"], [])
        self.assertEqual({j["agent_id"] for j in self.man["jobs"]}, {self.AGENT})
        self.assertEqual({j["source_hash"] for j in self.man["jobs"]}, {guard.file_sha(SC45)})
        name, blob = self.files[0]
        lines = blob.decode().splitlines()
        meta = json.loads(lines[0])
        other = dict(meta, participants=[dict(meta["participants"][0], seat=3)])
        two = lines[:]
        two[1] = json.dumps(dict(json.loads(lines[1]), seat=2))
        cases = {
            "no identity for the seat": "\n".join([json.dumps(other)] + lines[1:]),
            "no participants": "\n".join([json.dumps({k: v for k, v in meta.items() if k != "participants"})] + lines[1:]),
            "cut short": "\n".join(lines[:-1]),
            "rows of two seats": "\n".join(two),
            "another game": "\n".join([json.dumps(dict(meta, game_id="poker"))] + lines[1:]),
            "other rules": "\n".join([json.dumps(dict(meta, rules_version="rsi-tank-9.9"))] + lines[1:]),
            "not json": "{",
        }  # fmt: skip
        for why, text in cases.items():
            man = clones.manifest([(name, text.encode())])
            self.assertEqual((len(man["jobs"]), len(man["rejected"])), (0, 1), why)
        wrong_name = clones.manifest([("00000000-0000-4000-8000-000000000000_training.jsonl", blob)])
        self.assertIn("file name says", wrong_name["rejected"][0]["why"])
        twice = clones.manifest([(name, blob), ("copy_training.jsonl", blob)])
        self.assertEqual((len(twice["jobs"]), twice["rejected"][0]["why"]), (1, "job already listed"))

    def test_the_split_keeps_matches_whole_and_a_lock_fixes_it(self):
        jobs = [{"job_id": f"j{i}", "seed": 1000 + i // 2, "created_at": None} for i in range(40)]
        side = clones.split(jobs)
        for i in range(0, 40, 2):
            self.assertEqual(side[f"j{i}"], side[f"j{i + 1}"])
        self.assertEqual(set(side.values()), {"fit", "held_out"})
        self.assertEqual(side, clones.split(list(reversed(jobs))))
        timed = [dict(j, created_at=f"2026-11-{14 + i // 4:02d}T00:00:00Z") for i, j in enumerate(jobs)]
        side = clones.split(timed)
        held = [j for j in timed if side[j["job_id"]] == "held_out"]
        self.assertEqual(len(held), 8)
        self.assertGreater(min(j["created_at"] for j in held), max(j["created_at"] for j in timed if side[j["job_id"]] == "fit"))

    def test_top1_rows_need_a_creation_time_after_the_cutoff(self):
        with self.assertRaisesRegex(ValueError, "creation time"):
            clones.make_lock(self.man, "top", self.AGENT, top1=True)
        early = copy.deepcopy(self.man)
        for j in early["jobs"]:
            j["created_at"] = "2026-11-12T23:59:59Z"
        with self.assertRaisesRegex(ValueError, "creation time"):
            clones.make_lock(early, "top", self.AGENT, top1=True)
        late = copy.deepcopy(self.man)
        for i, j in enumerate(late["jobs"]):
            j["created_at"] = f"2026-11-{14 + i}T00:00:00Z"
        lock = clones.make_lock(late, "top", self.AGENT, top1=True)
        self.assertEqual(lock["top1_cutoff"], clones.TOP1_CUTOFF)
        self.assertEqual(lock["split_lock_sha256"], guard.file_sha(splits.LOCK))
        self.assertIn("count as seen", splits.load()["top1_rows"])
        with self.assertRaises(ValueError):
            clones.make_lock(self.man, "nobody", "no-such-agent")
        with self.assertRaises(ValueError):
            clones.make_lock(self.man, "Bad Name", self.AGENT)

    def test_lock_fit_check_and_a_league_table_with_the_clone(self):
        lock_path = os.path.join(self.tmp.name, "rival.lock.json")
        base = [sys.executable, "-m", "tank.v10.clones"]
        man_path = os.path.join(self.tmp.name, "manifest.json")
        p = subprocess.run(base + ["manifest", "--dir", self.dir, "--out", man_path], cwd=REPO, capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        args = ["lock", "--manifest", man_path, "--name", "rival", "--agent-id", self.AGENT, "--out", lock_path]
        p = subprocess.run(base + args, cwd=REPO, capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        p = subprocess.run(base + args, cwd=REPO, capture_output=True, text=True)
        self.assertIn("never rewritten", p.stderr)
        with open(lock_path) as f:
            lock = json.load(f)
        self.assertEqual({j["side"] for j in lock["jobs"]}, {"fit", "held_out"})
        by_sha = {clones.sha256(b): b for _, b in self.files}
        out = os.path.join(self.tmp.name, "clone")
        doc = clones.fit_clone(lock_path, lambda j: by_sha[j["sha256"]], out, epochs=2)
        self.assertEqual(doc["jobs"]["fit"] + doc["jobs"]["held_out"], 6)
        self.assertIn("not an initialisation", doc["use"])
        self.assertLess(doc["fit"]["held_out_after"]["nll"], doc["fit"]["held_out_before"]["nll"])
        self.assertEqual(clones.check_clone(out)[1], [])
        # a file that is not the locked one is refused
        with self.assertRaisesRegex(ValueError, "not the file that was locked"):
            clones.fit_clone(lock_path, lambda j: by_sha[j["sha256"]] + b"\n", os.path.join(self.tmp.name, "x"), epochs=1)
        # the league seats it, plays it, and refuses it after the front end changed
        cfg = {"self": 0.0, "clones": 1.0, "clone_dirs": [out], "anchor_names": ["controller"]}
        lg = League(cfg)
        kind, seats = lg.table(random.Random(0), os.path.join(out, "weights.bin"))
        self.assertEqual(kind, "clones")
        self.assertTrue(any(s["name"] == "clone:rival" for s in seats))
        self.assertTrue(1 <= sum(1 for s in seats if s.get("learn")) <= 2)
        r = Runner({"max_ticks": 300})
        try:
            res = r.play(splits.seed("smoke", 830), seats)
        finally:
            r.close()
        self.assertEqual(res["errors"], [])
        with open(os.path.join(out, "clone.json")) as f:
            stale = json.load(f)
        stale["agent_js_sha256"] = "0" * 64
        with open(os.path.join(out, "clone.json"), "w") as f:
            json.dump(stale, f)
        self.assertIn("another agent.js", clones.check_clone(out)[1][0])
        with self.assertRaises(ValueError):
            League(cfg)
        with self.assertRaisesRegex(ValueError, "clone_dirs"):
            League({"self": 0.5, "clones": 0.5})

    def test_own_official_exports_carry_the_identity_the_manifest_needs(self):
        try:
            files = clones.own_official()
        except Exception as e:  # the history that holds them is not in this checkout
            self.skipTest(f"official exports not available: {e}")
        if len(files) < 285:
            self.skipTest(f"{len(files)} official exports available")
        man = clones.manifest(files)
        self.assertEqual((len(man["jobs"]), man["rejected"]), (285, []))
        self.assertEqual({j["agent_id"] for j in man["jobs"]},
                         {"a17b3d83-12be-4896-8bbb-685bc3bb939c", "eed181e7-9db0-4940-add3-786d7ecb2501"})  # fmt: skip
        self.assertTrue(all(j["source_hash"] and j["version_id"] for j in man["jobs"]))


class ColdStart(unittest.TestCase):
    def test_a_context_that_starts_in_the_middle_of_a_match_answers_and_a_loop_is_caught(self):
        from tank.v10 import export

        src = export.build(Actor(SPEC, seed=0).blob(), {"mode": "argmax", "loadout": "shield"}, "test")
        runs = export.record(src, 1)
        with tempfile.TemporaryDirectory() as d:
            out = export.check_cold(src, runs, d)
            self.assertTrue(out["passed"], out)
            self.assertGreater(out["with_rivals_in_view"], 0)
            looping = src.replace("function act(o) {", "function act(o) { for (;;) {}", 1)
            self.assertNotEqual(looping, src)
            bad = export.check_cold(looping, runs, d, limit_ms=100)
            self.assertFalse(bad["passed"])
            self.assertEqual(bad["timeouts_or_throws"], bad["cases"])


def smoke_cfg():
    cfg = load_config(os.path.join(HERE, "config.smoke.json"))
    cfg["rollout"]["decisions_per_iteration"] = 400
    cfg["ppo"]["minibatch"] = 128
    return cfg


class Config(unittest.TestCase):
    def test_shipped_configs_pass_and_name_their_stage(self):
        for name, stage in (("config.json", "main"), ("config.probe.json", "probe"), ("config.smoke.json", "smoke")):
            cfg = load_config(os.path.join(HERE, name))
            self.assertEqual(guard.check_config(cfg), [], name)
            self.assertEqual(cfg["stage"], stage)
            self.assertEqual(set(cfg.get("variants", {})), set() if stage == "smoke" else stamp.open_variants())
        self.assertEqual(stamp.open_variants(), {"crate_tries", "pierce_mixed_corner"})

    def test_what_a_config_must_not_say(self):
        main = load_config(os.path.join(HERE, "config.json"))
        smoke = load_config(os.path.join(HERE, "config.smoke.json"))

        def bad(cfg, **change):
            cfg = copy.deepcopy(cfg)
            for path, value in change.items():
                node = cfg
                keys = path.split("__")
                for k in keys[:-1]:
                    node = node[k]
                if value is None:
                    node.pop(keys[-1], None)
                else:
                    node[keys[-1]] = value
            return " | ".join(guard.check_config(cfg))

        self.assertIn("names its stage", bad(main, stage=None))
        self.assertIn("torch_threads", bad(main, torch_threads=0))
        self.assertEqual(smoke["torch_threads"], 1)  # the smoke run repeats bit for bit
        self.assertIn("plays on the train stream", bad(main, seed_stream="smoke"))
        self.assertIn("plays on the smoke stream", bad(smoke, seed_stream="train"))
        self.assertIn("official settings", bad(main, match__max_ticks=600))
        self.assertIn("not training anchors", bad(main, league__anchor_names=["controller", "edge"]))
        self.assertIn("settled by official material", bad(main, variants={"respawn_order": ["xy", "yx"]}))
        self.assertIn("not a switch", bad(main, variants={"shell_cell": ["floor"]}))
        self.assertIn("non-empty list out of", bad(main, variants={"crate_tries": [3]}))
        self.assertIn("capped", bad(smoke, run__max_decisions=10**9))
        self.assertIn("capped", bad(load_config(os.path.join(HERE, "config.probe.json")), run__max_decisions=10**9))
        self.assertIn("clone_dirs", bad(main, league__clones=0.1))
        self.assertIn("seed", bad(main, seed=7))
        self.assertIn("self-play", bad(main, league__self=0))
        self.assertIn("minibatch", bad(main, ppo__minibatch=10**7))
        self.assertIn("version", bad(main, version="tank-v9"))
        self.assertEqual(guard.decision_cap(smoke), guard.SMOKE_MAX_DECISIONS)
        self.assertEqual(guard.decision_cap(main), main["run"]["max_decisions"])

    def test_the_learning_gate_is_read_only_under_its_own_conditions(self):
        with tempfile.TemporaryDirectory() as d:
            w = util.weights_file(d, seed=1, name="latest.bin")
            cand = evaluate.player(f"v10:{w}:boost")
            res = {"n_seeds": 200, "place": {"cand": 2.1, "ref": 2.5}, "errors": {"cand": 0, "ref": 0}, "forfeits": {"cand": 0, "ref": 0}}
            args = argparse.Namespace(run=d, split="dev", first=0, pool="controller", variant=[])

            def meta(**kw):
                with open(os.path.join(d, "run.json"), "w") as f:
                    json.dump({"stage": "probe", "trained_decisions": 5, "latest_weights_sha256": guard.file_sha(w), "config": {"seed": 2}, **kw}, f)

            meta()
            self.assertTrue(evaluate.learning_gate(args, cand, res)["passed"])
            self.assertFalse(evaluate.learning_gate(args, cand, dict(res, place={"cand": 2.3, "ref": 2.5}))["passed"])
            self.assertFalse(evaluate.learning_gate(args, cand, dict(res, n_seeds=199))["passed"])
            self.assertFalse(evaluate.learning_gate(argparse.Namespace(**{**vars(args), "pool": "anchors"}), cand, res)["passed"])
            self.assertFalse(evaluate.learning_gate(argparse.Namespace(**{**vars(args), "split": "smoke"}), cand, res)["passed"])
            meta(stage="smoke")
            self.assertIn("probe run", evaluate.learning_gate(args, cand, res)["note"])
            meta(latest_weights_sha256="0" * 64)
            self.assertIn("latest weights", evaluate.learning_gate(args, cand, res)["note"])


class Guards(unittest.TestCase):
    """Starting and resuming. The runs are a few hundred decisions: plumbing, not learning."""

    @classmethod
    def setUpClass(cls):
        cls.threads = torch.get_num_threads()
        torch.set_num_threads(1)
        cls.tmp = tempfile.TemporaryDirectory()
        cls.cpu = torch.device("cpu")
        cls.probe_cfg = load_config(os.path.join(HERE, "config.probe.json"))
        cls.probe_cfg["rollout"] = {"workers": 0, "decisions_per_iteration": 400}
        cls.probe_cfg["ppo"]["minibatch"] = 128
        cls.probe_cfg["critic"] = {"channels": 8, "blocks": 1, "hidden": 32}
        cls.probe_cfg["league"]["anchor_names"] = ["controller", "rusher"]
        cls.probe_dir = os.path.join(cls.tmp.name, "probe")
        cls.report = preflight.run(cls.probe_cfg, cls.probe_dir, cls.cpu, waive={
            "environment": "unit test on a CPU host", "bench": "unit test", "gates": "unit test"})  # fmt: skip

    @classmethod
    def tearDownClass(cls):
        torch.set_num_threads(cls.threads)
        cls.tmp.cleanup()

    def test_preflight_passes_only_with_recorded_waivers_on_a_host_without_gpu_bench_and_gates(self):
        rep = self.report
        self.assertTrue(rep["passed"], rep["problems"])
        for name in ("config", "split_lock", "simulator", "front_end", "export"):
            self.assertTrue(rep["checks"][name]["passed"], (name, rep["checks"][name].get("problems")))
        self.assertEqual(set(rep["waived"]), {"environment", "bench", "gates"})
        self.assertLess(rep["checks"]["front_end"]["logp_js_torch_max_abs"], preflight.LOGP_TOLERANCE)
        self.assertEqual(rep["checks"]["simulator"]["reference_games"], len(stamp.REFERENCE))
        self.assertEqual(rep["checks"]["gates"]["needed"], ["stage1_capacity"])
        self.assertEqual(rep["hashes"], guard.hashes(self.probe_cfg))
        d = os.path.join(self.tmp.name, "strict")
        with mock.patch.object(preflight, "check_simulator", return_value=rep["checks"]["simulator"]), \
             mock.patch.object(preflight, "check_front_end", return_value=rep["checks"]["front_end"]), \
             mock.patch.object(preflight, "check_export", return_value=rep["checks"]["export"]):  # fmt: skip
            strict = preflight.run(self.probe_cfg, d, self.cpu)
        self.assertFalse(strict["passed"])
        text = " ".join(strict["problems"])
        for part in ("no CUDA device", "no bench.json", "gate stage1_capacity is missing"):
            self.assertIn(part, text)
        with self.assertRaises(ValueError):
            preflight.run(self.probe_cfg, d, self.cpu, waive={"simulator": "no"})

    def test_a_changed_engine_fails_the_preflight_and_cannot_be_waived(self):
        with mock.patch.object(stamp, "engine_sha", return_value="f" * 64):
            out = preflight.check_simulator()
        self.assertFalse(out["passed"])
        self.assertIn("changed after the last validation", out["problems"][0])
        self.assertNotIn("simulator", guard.WAIVABLE)
        self.assertNotIn("front_end", guard.WAIVABLE)
        self.assertNotIn("config", guard.WAIVABLE)

    def test_gate_files_must_pass_and_belong_to_this_front_end_and_engine(self):
        d = self.tmp.name
        good = {"gate": {"name": "stage1_capacity", "passed": True}, "agent_js_sha256": guard.file_sha(AGENT_JS), "sim_sha256": stamp.engine_sha()}
        learning = dict(good, gate={"name": "stage1_learning", "passed": True})

        def write(name, doc):
            with open(os.path.join(d, name), "w") as f:
                json.dump(doc, f)
            return os.path.join(d, name)

        main = load_config(os.path.join(HERE, "config.json"))
        self.assertTrue(preflight.check_gates(self.probe_cfg, [write("g1.json", good)])["passed"])
        self.assertIn("stage1_learning is missing", " ".join(preflight.check_gates(main, [write("g1.json", good)])["problems"]))
        self.assertTrue(preflight.check_gates(main, [write("g1.json", good), write("g2.json", learning)])["passed"])
        failed = dict(good, gate={"name": "stage1_capacity", "passed": False, "note": "indication only: 40 dev seeds, the gate needs 200"})
        self.assertIn("did not pass (indication only", " ".join(preflight.check_gates(self.probe_cfg, [write("g3.json", failed)])["problems"]))
        self.assertIn("another agent.js", " ".join(preflight.check_gates(self.probe_cfg, [write("g4.json", dict(good, agent_js_sha256="0"))])["problems"]))
        self.assertIn("another engine", " ".join(preflight.check_gates(self.probe_cfg, [write("g5.json", dict(good, sim_sha256="0"))])["problems"]))

    def test_a_probe_run_starts_only_with_the_preflight_of_exactly_this_run(self):
        with self.assertRaisesRegex(guard.Refused, "needs a passing preflight"):
            run(self.probe_cfg, os.path.join(self.tmp.name, "nowhere"), self.cpu, iterations=1, quiet=True)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "nowhere")))
        other = copy.deepcopy(self.probe_cfg)
        other["ppo"]["clip"] = 0.3
        with self.assertRaisesRegex(guard.Refused, "config changed since"):
            run(other, self.probe_dir, self.cpu, iterations=1, quiet=True)
        with mock.patch.object(guard, "hostname", return_value="another-host"):
            with self.assertRaisesRegex(guard.Refused, "another-host"):
                run(self.probe_cfg, self.probe_dir, self.cpu, iterations=1, quiet=True)
        with open(os.path.join(self.probe_dir, guard.PREFLIGHT)) as f:
            pf = json.load(f)
        failed = os.path.join(self.tmp.name, "failed")
        os.makedirs(failed)
        with open(os.path.join(failed, guard.PREFLIGHT), "w") as f:
            json.dump(dict(pf, passed=False, problems=["gates: gate stage1_capacity is missing"]), f)
        with self.assertRaisesRegex(guard.Refused, "did not pass"):
            run(self.probe_cfg, failed, self.cpu, iterations=1, quiet=True)
        res = run(self.probe_cfg, self.probe_dir, self.cpu, iterations=1, quiet=True)
        self.assertEqual(res["iteration"], 1)
        with open(os.path.join(self.probe_dir, "run.json")) as f:
            meta = json.load(f)
        self.assertEqual(meta["stage"], "probe")
        self.assertEqual(set(meta["admitted"]["preflight"]["waived"]), {"environment", "bench", "gates"})
        self.assertEqual(meta["admitted"]["preflight"]["sha256"], guard.file_sha(os.path.join(self.probe_dir, guard.PREFLIGHT)))
        self.assertEqual(meta["sim_sha256"], stamp.engine_sha())
        self.assertEqual(splits.split_of(splits.seed("train", self.probe_cfg["seed"] * 2_500_000)), "train")

    def test_a_smoke_run_is_capped_and_an_invalid_config_never_starts(self):
        cfg = smoke_cfg()
        cfg["run"] = {"iterations": 50, "checkpoint_every": 50}
        d = os.path.join(self.tmp.name, "capped")
        with mock.patch.object(guard, "SMOKE_MAX_DECISIONS", 500):
            res = run(cfg, d, self.cpu, quiet=True)
        self.assertLess(res["iteration"], 5)
        self.assertGreaterEqual(res["decisions"], 500)
        bad = smoke_cfg()
        bad["variants"] = {"respawn_order": ["yx"]}
        with self.assertRaisesRegex(guard.Refused, "settled by official material"):
            run(bad, os.path.join(self.tmp.name, "bad"), self.cpu, quiet=True)
        p = subprocess.run([sys.executable, "-m", "tank.v10.train", "--config", os.path.join(HERE, "config.json"), "--run",
                            os.path.join(self.tmp.name, "main"), "--device", "cpu"], cwd=REPO, capture_output=True, text=True)  # fmt: skip
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("refused: stage main needs a passing preflight", p.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "main")))

    def test_resume_is_pinned_to_what_the_run_was_started_with(self):
        cfg = smoke_cfg()
        d = os.path.join(self.tmp.name, "pinned")
        run(cfg, d, self.cpu, workers=0, iterations=2, quiet=True)
        with self.assertRaisesRegex(guard.Refused, "pass --resume"):
            run(cfg, d, self.cpu, workers=0, iterations=3, quiet=True)
        with self.assertRaisesRegex(guard.Refused, "workers"):
            run(cfg, d, self.cpu, workers=2, resume=True, iterations=3, quiet=True)
        changed = copy.deepcopy(cfg)
        changed["ppo"]["clip"] = 0.3
        with self.assertRaisesRegex(guard.Refused, r"config \(\['ppo'\]"):
            run(changed, d, self.cpu, workers=0, resume=True, iterations=3, quiet=True)
        with mock.patch.object(stamp, "engine_sha", return_value="e" * 64):
            with self.assertRaisesRegex(guard.Refused, "simulator"):
                run(cfg, d, self.cpu, workers=0, resume=True, iterations=3, quiet=True)
        with mock.patch.object(guard, "file_sha", side_effect=lambda p: "a" * 64 if p == AGENT_JS else clones.file_sha(p)):
            with self.assertRaisesRegex(guard.Refused, "agent.js is not the one"):
                run(cfg, d, self.cpu, workers=0, resume=True, iterations=3, quiet=True, accept_change="does not help")
        with self.assertRaisesRegex(guard.Refused, "nothing to resume"):
            run(cfg, os.path.join(self.tmp.name, "empty"), self.cpu, resume=True, quiet=True)
        # a line of an iteration after the checkpoint (a run that died before its next save) is dropped on resume
        with open(os.path.join(d, "log.jsonl"), "a") as f:
            f.write(json.dumps({"iteration": 3, "note": "lost"}) + "\n")
        longer = copy.deepcopy(cfg)
        longer["run"]["iterations"] = 3  # run limits are not pinned
        res = run(longer, d, self.cpu, workers=0, resume=True, quiet=True)
        self.assertEqual(res["iteration"], 3)
        with open(os.path.join(d, "log.jsonl")) as f:
            rows = [json.loads(x) for x in f]
        self.assertEqual([r["iteration"] for r in rows], [1, 2, 3])
        self.assertNotIn("note", rows[2])
        res = run(changed, d, self.cpu, workers=0, resume=True, iterations=4, quiet=True, accept_change="unit test: clip 0.2 -> 0.3")
        self.assertEqual(res["iteration"], 4)
        with open(os.path.join(d, "run.json")) as f:
            meta = json.load(f)
        self.assertEqual([(c["what"], c["reason"], c["at_iteration"]) for c in meta["changes"]],
                         [("config", "unit test: clip 0.2 -> 0.3", 3)])  # fmt: skip
        self.assertEqual(meta["version"], VERSION)


class BenchHost(unittest.TestCase):
    """A bench may come from another RTX 4080 SUPER node. It may not come from other GPU hardware."""

    SUPER = "NVIDIA GeForce RTX 4080 SUPER"

    def host(self, hostname, gpu=None, memory=15.6, cpus=32):
        return {"hostname": hostname, "gpu": self.SUPER if gpu is None else gpu, "gpu_memory_gb": memory, "cpus": cpus}

    def test_the_product_name_drops_the_vendor_and_keeps_super(self):
        self.assertEqual(preflight.gpu_product(self.SUPER), "RTX 4080 SUPER")
        self.assertEqual(preflight.gpu_product("GeForce RTX 4080 SUPER"), "RTX 4080 SUPER")
        self.assertEqual(preflight.gpu_product("NVIDIA GeForce RTX 4080"), "RTX 4080")
        self.assertEqual(preflight.gpu_product("NVIDIA GeForce RTX 4090"), "RTX 4090")
        self.assertIsNone(preflight.gpu_product(None))
        self.assertIsNone(preflight.gpu_product(""))

    def test_another_rtx_4080_super_node_is_accepted(self):
        problems, notes = preflight.bench_host_problems(self.host("gpu-4080-401"), self.host("gpu-4080-403"))
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("gpu-4080-401", notes[0])
        self.assertIn("gpu-4080-403", notes[0])
        self.assertIn("RTX 4080 SUPER", notes[0])
        self.assertTrue(preflight.equivalent_4080_super(self.host("gpu-4080-401"), self.host("gpu-4080-403")))

    def test_the_same_node_adds_no_hostname_note(self):
        problems, notes = preflight.bench_host_problems(self.host("gpu-4080-403"), self.host("gpu-4080-403"))
        self.assertEqual(problems, [])
        self.assertEqual(notes, [])

    def test_a_different_gpu_is_refused(self):
        problems, notes = preflight.bench_host_problems(
            self.host("gpu-4080-401"), self.host("gpu-4080-403", gpu="NVIDIA GeForce RTX 4090", memory=24.0))
        text = " ".join(problems)
        self.assertIn("NVIDIA GeForce RTX 4090", text)
        self.assertIn(self.SUPER, text)
        self.assertTrue(any(p.startswith("bench.json is from another host (gpu:") for p in problems))
        self.assertTrue(any("gpu_memory_gb" in p for p in problems))
        self.assertEqual(notes, [])
        self.assertFalse(preflight.equivalent_4080_super(
            self.host("gpu-4080-401"), self.host("gpu-4080-403", gpu="NVIDIA GeForce RTX 4090", memory=24.0)))

    def test_a_plain_4080_on_another_host_is_not_a_super(self):
        plain = "NVIDIA GeForce RTX 4080"
        problems, notes = preflight.bench_host_problems(
            self.host("gpu-4080-401", gpu=plain), self.host("gpu-4080-403", gpu=plain))
        self.assertTrue(any("hostname" in p for p in problems))
        self.assertIn("only for an RTX 4080 SUPER", " ".join(problems))
        self.assertEqual(notes, [])

    def test_two_matching_4090s_on_different_hosts_are_refused(self):
        gpu = "NVIDIA GeForce RTX 4090"
        problems, notes = preflight.bench_host_problems(
            self.host("gpu-4090-1", gpu=gpu, memory=24.0), self.host("gpu-4090-2", gpu=gpu, memory=24.0))
        self.assertTrue(any("hostname" in p for p in problems))
        self.assertFalse(any(p.startswith("bench.json is from another host (gpu:") for p in problems))
        self.assertEqual(notes, [])

    def test_the_same_hostname_still_refuses_a_different_card(self):
        problems, notes = preflight.bench_host_problems(
            self.host("gpu-4080-403", gpu="NVIDIA GeForce RTX 4090", memory=24.0), self.host("gpu-4080-403"))
        self.assertTrue(any(p.startswith("bench.json is from another host (gpu:") for p in problems))
        self.assertFalse(any("hostname" in p for p in problems))
        self.assertEqual(notes, [])

    def test_memory_and_cpu_count_must_match_on_an_rtx_4080_super(self):
        problems, _ = preflight.bench_host_problems(
            self.host("gpu-4080-401", memory=16.0), self.host("gpu-4080-403", memory=15.6))
        self.assertTrue(any("gpu_memory_gb" in p for p in problems))
        self.assertTrue(any("hostname" in p for p in problems))
        problems, notes = preflight.bench_host_problems(
            self.host("gpu-4080-401", cpus=64), self.host("gpu-4080-403", cpus=32))
        self.assertTrue(any("cpus" in p for p in problems))
        self.assertEqual(notes, [])
        same = self.host("gpu-4080-403", memory=16.0)
        problems, notes = preflight.bench_host_problems(dict(same, gpu_memory_gb=15.6), same)
        self.assertTrue(any("gpu_memory_gb" in p for p in problems))
        self.assertFalse(any("hostname" in p for p in problems))
        self.assertEqual(notes, [])
        bare = self.host("gpu-4080-401")
        del bare["cpus"]
        problems, notes = preflight.bench_host_problems(bare, self.host("gpu-4080-403"))
        self.assertTrue(any(p.startswith("bench.json is from another host (cpus:") for p in problems))
        self.assertTrue(any("hostname" in p for p in problems))
        self.assertEqual(notes, [])

    def test_a_bench_without_recorded_memory_does_not_move_to_another_node(self):
        bench = self.host("gpu-4080-401")
        del bench["gpu_memory_gb"]
        problems, notes = preflight.bench_host_problems(bench, self.host("gpu-4080-403"))
        self.assertTrue(any("gpu_memory_gb" in p for p in problems))
        self.assertTrue(any("hostname" in p for p in problems))
        self.assertEqual(notes, [])

    def test_a_cosmetic_4080_super_name_matches(self):
        problems, notes = preflight.bench_host_problems(
            self.host("gpu-4080-401"), self.host("gpu-4080-403", gpu="GeForce RTX 4080 SUPER"))
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1)

    def test_a_missing_host_record_is_refused(self):
        problems, notes = preflight.bench_host_problems(None, self.host("gpu-4080-403"))
        self.assertEqual(len(problems), 1)
        self.assertIn("no host record", problems[0])
        self.assertEqual(notes, [])

    def test_check_bench_accepts_401_on_403_and_still_pins_the_front_end(self):
        cfg = load_config(os.path.join(HERE, "config.json"))
        here = self.host("gpu-4080-403")
        here.update(cuda=True, device="cuda:0")
        doc = {
            "kind": "tank v10 host benchmark", "quick": False, "host": self.host("gpu-4080-401"),
            "agent_js_sha256": guard.file_sha(AGENT_JS), "sim_sha256": stamp.engine_sha(), "critic": cfg["critic"],
            "iteration": {"decisions_per_s": 1000.0, "learner_share": 0.2},
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "bench.json")
            with open(path, "w") as f:
                json.dump(doc, f)
            with mock.patch.object(preflight, "host_info", return_value=here):
                out = preflight.check_bench(cfg, path, torch.device("cpu"))
            self.assertTrue(out["passed"], out["problems"])
            self.assertEqual(out["host_compare"]["bench_hostname"], "gpu-4080-401")
            self.assertEqual(out["host_compare"]["here_hostname"], "gpu-4080-403")
            self.assertTrue(out["host_compare"]["equivalent_rtx_4080_super"])
            self.assertEqual(out["estimate"]["decisions_per_s"], 1000.0)
            self.assertTrue(any("gpu-4080-401" in n for n in out["notes"]))
            doc["quick"] = True
            with open(path, "w") as f:
                json.dump(doc, f)
            with mock.patch.object(preflight, "host_info", return_value=here):
                quick = preflight.check_bench(cfg, path, torch.device("cpu"))
            self.assertFalse(quick["passed"])
            self.assertTrue(any("not a full benchmark" in p for p in quick["problems"]))
            doc["quick"] = False
            doc["agent_js_sha256"] = "0" * 64
            with open(path, "w") as f:
                json.dump(doc, f)
            with mock.patch.object(preflight, "host_info", return_value=here):
                other = preflight.check_bench(cfg, path, torch.device("cpu"))
            self.assertFalse(other["passed"])
            self.assertTrue(any("another agent.js" in p for p in other["problems"]))
            doc["agent_js_sha256"] = guard.file_sha(AGENT_JS)
            doc["host"] = self.host("gpu-4080-401", gpu="NVIDIA GeForce RTX 4090", memory=24.0)
            with open(path, "w") as f:
                json.dump(doc, f)
            with mock.patch.object(preflight, "host_info", return_value=here):
                wrong = preflight.check_bench(cfg, path, torch.device("cpu"))
        self.assertFalse(wrong["passed"])
        self.assertFalse(wrong["host_compare"]["equivalent_rtx_4080_super"])
        self.assertTrue(any("RTX 4090" in p for p in wrong["problems"]))

    def test_the_seat_bars_and_the_waive_list_are_unchanged(self):
        self.assertEqual(export.LIMITS["seat_cpu_s"], 5.0)
        self.assertEqual(export.LIMITS["call_ms"], 50.0)
        self.assertEqual(export.LIMITS["init_s"], 1.0)
        self.assertEqual(export.FACTOR, 4.8)
        self.assertEqual(export.CALLS, 600)
        self.assertEqual(guard.WAIVABLE, ("environment", "bench", "gates"))
        with open(os.path.join(REPO, "tank/v10/train.sbatch"), newline="") as f:
            text = f.read()
        self.assertIn("#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL", text)
        self.assertIn('conda activate "${CONDA_ENV:-base}"\n', text)
        self.assertIn('cd "$REPO_ROOT"\n', text)
        self.assertNotIn("$HOME/anaconda3", text)
        self.assertNotIn("$HOME/tank", text)
        with open(os.path.join(REPO, "tank/v10/probe.sbatch"), newline="") as f:
            probe = f.read()
        self.assertIn("#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=10:00:00 --mail-type=ALL", probe)
        self.assertIn('conda activate "${CONDA_ENV:-base}"\n', probe)
        self.assertIn('cd "$REPO_ROOT"\n', probe)
        self.assertNotIn("$HOME/anaconda3", probe)
        self.assertNotIn("$HOME/tank", probe)


if __name__ == "__main__":
    unittest.main()
