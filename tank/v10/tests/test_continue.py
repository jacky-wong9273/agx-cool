"""Continuation from exported weights: weights-only start, frozen seat, critic warm-up, the play check.

docs/tank/V10_FINETUNE_PARADIGM.md section 11.3 and docs/tank/V10_CONTINUATION_CHECK.md. The
integration runs are smoke-sized on CPU; they check the plumbing, not learning.
"""

import copy
import hashlib
import json
import math
import os
import random
import re
import subprocess
import tempfile
import unittest
from unittest import mock

import numpy as np
import torch

from tank.sim.arena import Arena
from tank.v10 import guard, playcheck, splits, state
from tank.v10.continuation import frozen_check, pooled
from tank.v10.league import FROZEN, League
from tank.v10.model import CRITIC_VALUE_STD, Critic, critic_std
from tank.v10.spec import HERE, REPO, Layout, load
from tank.v10.train import Trainer, load_config, log_due, run

from . import util

LEAGUE_SHA = "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4"
ANCHORS = ["controller", "rusher", "sniper", "sc45"]


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def tree(d):
    """Relative path -> (sha256, mtime_ns) of every file under ``d``."""
    out = {}
    for root, _, files in os.walk(d):
        for name in files:
            p = os.path.join(root, name)
            out[os.path.relpath(p, d)] = (sha(p), os.stat(p).st_mtime_ns)
    return out


def links(d):
    found = []
    for root, dirs, files in os.walk(d):
        found += [os.path.join(root, n) for n in dirs + files if os.path.islink(os.path.join(root, n))]
    return found


FAILED_RUN = "runs/continue_2026-12-03"
# dev indices this review played (docs/tank/traces/2026-12-04_continuation_check/measure.json); a check never reuses them
RESEARCH_DEV = range(10_000, 13_400)


DOC = os.path.join(REPO, "docs", "tank", "V10_CONTINUATION_CHECK.md")


def doc_plan() -> dict:
    """The play_check plan of V10_CONTINUATION_CHECK.md: the JSON block after ``<!-- play_check plan -->``."""
    with open(DOC, encoding="utf-8") as f:
        text = f.read()
    at = text.index("```json", text.index("<!-- play_check plan -->")) + len("```json")
    return json.loads(text[at : text.index("```", at)])


class ShippedConfig(unittest.TestCase):
    """The failed run's config stays as the record of what flew. The documented 1000-iteration plan
    (V10_CONTINUATION_CHECK.md 6.6) is the shape the funded run spreads over 4000 iterations
    (config.continue_funded.json, V10_CONTINUATION_RESUME.md; test_resume.py)."""

    def setUp(self):
        self.old = load_config(os.path.join(HERE, "config.continue.json"))
        self.plan = doc_plan()
        # the failed run's recipe with the documented plan, on a seed no run has used
        cfg = copy.deepcopy(self.old)
        cfg["continuation"] = {"critic_warmup_iterations": 40}
        cfg["play_check"] = self.plan
        cfg["seed"] = 0
        cfg["run"]["iterations"] = 1000
        self.cfg = cfg

    def test_the_failed_run_started_from_the_league_weights(self):
        init = self.old["init_from"]
        self.assertEqual(self.old["stage"], "main")
        self.assertEqual((init["weights"], init["weights_sha256"]), ("runs/main1/weights/latest.bin", LEAGUE_SHA))
        self.assertEqual(init["trained_decisions"], 2000107094)
        self.assertEqual(init["critic"], {"checkpoint": "runs/main1/ckpt.pt", "actor_sha256": LEAGUE_SHA})
        self.assertNotIn("frozen", init)  # the frozen seat is the start
        lg = self.old["league"]
        self.assertEqual({k: lg[k] for k in ("self", "frozen", "past", "anchors", "farm")},
                         {"self": 0.35, "frozen": 0.15, "past": 0.25, "anchors": 0.2, "farm": 0.05})  # fmt: skip
        self.assertEqual(self.old["ppo"]["entropy"], [0.002, 0.002])
        for k in guard.LR_KEYS:
            self.assertTrue(0 < self.old["ppo"][k] < 3e-4, k)
        self.assertEqual(self.old["run"]["max_decisions"], 300_000_000)
        self.assertLessEqual(self.old["run"]["max_hours"], 36)
        self.assertEqual(self.old["critic"], load_config(os.path.join(HERE, "config.json"))["critic"])
        self.assertFalse(os.path.exists(os.path.join(HERE, "config.continue2.json")))

    def test_the_documented_plan_is_valid_and_its_seeds_are_its_own(self):
        p = self.plan
        self.assertEqual(guard.check_config(self.cfg), [])
        self.assertEqual(playcheck.check_plan(p, 1000, 40), [])
        self.assertEqual((p["split"], p["z"], p["harm_z"]), ("dev", 1.645, 2.576))
        self.assertEqual(p["looks"], [240, 480, 720])
        self.assertEqual(p["futility_from"], 720)
        self.assertEqual(p["head_to_head"], {"first": 15000, "seeds": 1000})
        self.assertEqual(p["pool"], {"first": 16000, "seeds": 400, "pool": "calibration"})
        fine = load_config(os.path.join(HERE, "config.finetune.json"))["check"]
        for name in playcheck.READINGS:
            seeds = set(range(p[name]["first"], p[name]["first"] + p[name]["seeds"]))
            self.assertFalse(seeds & set(RESEARCH_DEV), name)
            self.assertFalse(seeds & set(range(0, 200)), name)  # the fine-tune screens and the stage-1 gate
            for other in playcheck.READINGS:
                self.assertFalse(seeds & set(range(fine[other]["first"], fine[other]["first"] + fine[other]["seeds"])), (name, other))
        for name in playcheck.READINGS:
            seeds = set(range(fine[name]["first"], fine[name]["first"] + fine[name]["seeds"]))
            self.assertFalse(seeds & set(RESEARCH_DEV), name)
        # 1000 iterations at the failed run's 273,562 decisions per iteration stay under the cap, so the end is iteration 1000
        self.assertLess(1000 * 273_562, self.cfg["run"]["max_decisions"])
        for other in ("config.json", "config.probe.json", "config.continue.json"):
            self.assertNotEqual(self.cfg["seed"], load_config(os.path.join(HERE, other))["seed"], other)

    def test_the_failed_runs_config_is_kept_and_refused(self):
        old = self.old
        self.assertEqual(old["continuation"], {"critic_warmup_iterations": 40, "check": {"at_iteration": 240, "window": 100, "z": 1.645}})
        self.assertEqual(old["seed"], 3)
        errors = guard.check_config(old)
        self.assertTrue(errors)
        self.assertTrue(all("check" in e for e in errors), errors)
        self.assertTrue(any("retired" in e for e in errors), errors)

    def test_the_guard_refuses_what_the_paradigm_rules_out(self):
        def bad(change):
            cfg = copy.deepcopy(self.cfg)
            change(cfg)
            return guard.check_config(cfg)

        for key, value in (("lr_actor", 3e-4), ("lr_critic", 0.0), ("lr_max", 1e-3), ("lr_min", -1e-5)):
            self.assertTrue(bad(lambda c: c["ppo"].__setitem__(key, value)), key)
        self.assertTrue(bad(lambda c: c["league"].__setitem__("frozen", 0)))
        self.assertTrue(bad(lambda c: c.pop("continuation")))
        self.assertTrue(bad(lambda c: c.pop("play_check")))
        self.assertTrue(bad(lambda c: c["continuation"].__setitem__("check", {"at_iteration": 240, "window": 100, "z": 1.645})))
        self.assertTrue(bad(lambda c: c["play_check"].__setitem__("split", "validation")))
        self.assertTrue(bad(lambda c: c["play_check"].__setitem__("z", 1.28)))
        self.assertTrue(bad(lambda c: c["play_check"].__setitem__("looks", [20, 480])))
        self.assertTrue(bad(lambda c: c["play_check"].__setitem__("looks", [240, 1000])))
        self.assertTrue(bad(lambda c: c["continuation"].__setitem__("critic_warmup_iterations", 0)))
        self.assertTrue(bad(lambda c: c["init_from"].__setitem__("weights_sha256", "a9759ab1")))
        self.assertTrue(bad(lambda c: c["init_from"].__setitem__("critic", {"checkpoint": "runs/main1/ckpt.pt"})))
        self.assertTrue(bad(lambda c: c.__setitem__("stage", "probe")))
        self.assertTrue(bad(lambda c: c.pop("init_from")))
        main = load_config(os.path.join(HERE, "config.json"))
        self.assertEqual(guard.check_config(main), [])
        main["league"]["frozen"] = 0.1
        self.assertTrue(guard.check_config(main))
        main["league"]["frozen"] = 0
        main["play_check"] = copy.deepcopy(self.cfg["play_check"])
        self.assertTrue(guard.check_config(main))


class FrozenTables(unittest.TestCase):
    def test_three_learners_and_the_start_played_as_main_plays_it(self):
        lg = League({"self": 0.5, "frozen": 0.5}, frozen="start.bin")
        rng = random.Random(0)
        seen = 0
        for _ in range(400):
            kind, seats = lg.table(rng, "cur.bin")
            learners = [s for s in seats if s.get("learn")]
            if kind != "frozen":
                self.assertEqual(len(learners), 4)
                continue
            seen += 1
            self.assertEqual(len(learners), 3)
            (fz,) = [s for s in seats if not s.get("learn")]
            self.assertEqual(fz, {"kind": "v10", "weights": "start.bin", "loadout": "boost", "mode": "argmax", "name": FROZEN})
        self.assertAlmostEqual(seen / 400, 0.5, delta=0.08)

    def test_a_frozen_share_needs_the_start_and_eviction_never_reaches_it(self):
        with self.assertRaises(ValueError):
            League({"self": 0.5, "frozen": 0.5})
        lg = League({"self": 0.5, "frozen": 0.5, "max_snapshots": 2}, frozen="start.bin")
        dropped = []
        for i in range(6):
            dropped += lg.add_snapshot(f"s{i}", f"snap_{i}.bin", i)
        self.assertNotIn("start.bin", dropped)
        self.assertNotIn("start.bin", [s["path"] for s in lg.snapshots])


class Check(unittest.TestCase):
    def test_pooled_mean_and_variance(self):
        log = [[1, 2, 0.5, 0.25], [2, 2, -1.0, 1.0], [3, 1, 1.0, 1.0]]
        p = pooled(log, 1, 2)
        self.assertEqual(p["tables"], 4)
        self.assertAlmostEqual(p["mean"], -0.125)
        self.assertAlmostEqual(p["var"], (1.25 - 4 * 0.125**2) / 3)

    def test_the_run_continues_only_when_the_frozen_seat_falls_by_z_se(self):
        rng = np.random.default_rng(0)

        def log(shift):
            rows = []
            for it in range(1, 241):
                u = rng.choice([1.0, 1 / 3, -1 / 3, -1.0], size=32) + (0.15 if it <= 40 else (shift if it > 140 else 0.0))
                rows.append([it, len(u), float(u.sum()), float((u * u).sum())])
            return rows

        check = {"at_iteration": 240, "window": 100, "z": 1.645}
        down = frozen_check(log(0.0), 40, check)  # baseline +0.15 above the window
        self.assertTrue(down["passed"])
        self.assertLess(down["diff"], -1.645 * down["se"])
        self.assertEqual(down["baseline"]["iterations"], [1, 40])
        self.assertEqual(down["window"]["iterations"], [141, 240])
        self.assertAlmostEqual(down["se"], 0.0247, delta=0.003)  # evidence.json continuation_check.se_of_difference
        flat = frozen_check(log(0.15), 40, check)
        self.assertFalse(flat["passed"])
        few = frozen_check([[1, 1, 1.0, 1.0], [5, 30, -9.0, 30.0]], 1, {"at_iteration": 5, "window": 2, "z": 1.645})
        self.assertFalse(few["passed"])
        self.assertIn("fewer than two", few["reason"])


class Cadence(unittest.TestCase):
    def test_at_most_one_line_per_100_rounds_to_1000_then_per_1000(self):
        for per_iteration in (1, 37, 99, 100, 212, 1500):
            logged, matches, lines = 0, 0, []
            while matches < 30_000:
                matches += per_iteration
                due = log_due(logged, matches)
                if due is not None:
                    self.assertGreater(due, logged)
                    logged = due
                    lines.append(due)
            first = [r for r in lines if r <= 1000]
            later = [r for r in lines if r > 1000]
            self.assertLessEqual(len(first), 10, per_iteration)
            for a, b in zip(lines, lines[1:]):
                self.assertGreaterEqual(b - a, 100 if a < 1000 else 1000, (per_iteration, a, b))
            self.assertLessEqual(len(later), 30, per_iteration)


class CriticInit(unittest.TestCase):
    def test_every_weight_is_gaussian_with_the_documented_std_and_none_is_zero(self):
        torch.manual_seed(0)
        c = Critic(21, channels=32, blocks=4, hidden=128)
        layers = [m for m in c.modules() if isinstance(m, (torch.nn.Conv2d, torch.nn.Linear))]
        self.assertEqual(len(layers), 1 + 2 * 4 + 1 + 1 + 3)
        for m in layers:
            w = m.weight.detach().reshape(-1)
            self.assertGreater(float(w.abs().min()), 0.0)
            self.assertEqual(float(m.bias.detach().abs().max()), 0.0)
            want = CRITIC_VALUE_STD if m is c.value else critic_std(m.weight[0].numel())
            if w.numel() >= 1000:
                self.assertAlmostEqual(float(w.std()), want, delta=0.06 * want)
                self.assertLess(abs(float(w.mean())), 4 * want / math.sqrt(w.numel()))
                # a Gaussian, not the old uniform: about 4.6% of draws lie beyond 2 std, none of a uniform of that std
                self.assertAlmostEqual(float((w.abs() > 2 * want).float().mean()), 0.0455, delta=0.015)
            else:
                self.assertAlmostEqual(float(w.std()), want, delta=0.35 * want)
        self.assertEqual(c.value.weight.numel(), 128)
        self.assertEqual(critic_std(32 * 9), 1 / math.sqrt(3 * 32 * 9))

    def test_the_same_seed_gives_the_same_critic(self):
        torch.manual_seed(5)
        a = Critic(21, channels=8, blocks=1, hidden=32)
        torch.manual_seed(5)
        b = Critic(21, channels=8, blocks=1, hidden=32)
        for x, y in zip(a.parameters(), b.parameters()):
            self.assertTrue(torch.equal(x, y))


def index_tables(text):
    """(first, last, group) rows of every markdown table whose first column is an index or a range."""
    out, rows = [], []
    for line in text.splitlines() + [""]:
        if not line.startswith("|"):
            if rows:
                out.append(rows)
            rows = []
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.fullmatch(r"(\d+)(?:–(\d+))?", cells[0])
        if m:
            rows.append((int(m[1]), int(m[2] or m[1]), cells[1]))
    return out


class NetworkDoc(unittest.TestCase):
    """The README's input groups and initialisation are the code's."""

    def setUp(self):
        with open(os.path.join(HERE, "README.md"), encoding="utf-8") as f:
            text = f.read()
        start = text.index("## Networks: inputs and initialisation")
        self.text = text[start : text.index("\n## ", start + 1)]
        self.planes, self.vec, self.seat, self.rec = index_tables(self.text)

    def tiles(self, rows, n):
        self.assertEqual(rows[0][0], 0)
        for (_, last, _), (first, _, _) in zip(rows, rows[1:]):
            self.assertEqual(first, last + 1)
        self.assertEqual(rows[-1][1], n - 1)

    def test_every_table_covers_its_input_once(self):
        self.tiles(self.planes, state.TERRAIN + state.PLANES)
        self.tiles(self.vec, state.VEC)
        self.tiles(self.seat, state.TANK_V)
        self.tiles(self.rec, load()["rec"])

    def test_plane_groups_are_the_state_constants(self):
        T = state.TERRAIN
        self.assertEqual(self.planes, [
            (0, T - 1, "terrain"),
            (T + state.P_OWN, T + state.P_OWN_DEST, "own tank"),
            (T + state.P_RIVAL, T + state.P_RIVAL + 2, "rival tanks"),
            (T + state.P_RIVAL_DEST, T + state.P_RIVAL_DEST, "rival destinations"),
            (T + state.P_STAR, T + state.P_REPAIR, "pickups"),
            (T + state.P_OWN_BOMB, T + state.P_BOMB, "bombs"),
            (T + state.P_OWN_SHELL, T + state.P_SHELL_DY, "shells"),
        ])  # fmt: skip

    def test_vector_groups_are_where_the_encoder_writes(self):
        V = state.TANK_V
        names = ["own seat", "rival 1", "rival 2", "rival 3"]
        self.assertEqual(self.vec, [(i * V, (i + 1) * V - 1, names[i]) for i in range(4)] + [(4 * V, state.VEC - 1, "clocks")])
        group = {name: (first, last) for first, last, name in self.seat}
        self.assertEqual(list(group), ["status", "skill", "cooldowns", "effects", "score", "lifecycle"])
        self.assertEqual(group["skill"][1] - group["skill"][0] + 1, len(state.SKILL_INDEX))
        a = Arena(splits.seed("smoke", 2002))
        skills = ["cloak", "pierce", "shield", "repair"]
        while a.tick < 30:
            due = a.begin()
            a.finish({s: {"commands": [], "loadout": skills[s]} if o["first"] else {"commands": []} for s, o in due.items()})
        a.begin()
        self.assertEqual([t.skill for t in a.tanks], skills)
        enc = state.Encoder(a)
        for seat in range(4):
            vec = enc.encode(seat)[4]
            for rel in range(4):
                t = a.tanks[(seat + rel) & 3]
                block = vec[rel * V : (rel + 1) * V]
                self.assertEqual(block[group["status"][0]], float(t.alive))
                self.assertAlmostEqual(float(block[group["status"][0] + 2]), t.lives / 3, places=6)
                skill = block[group["skill"][0] : group["skill"][1] + 1]
                self.assertEqual(float(skill.sum()), float(t.skill in state.SKILL_INDEX))
                if t.skill in state.SKILL_INDEX:
                    self.assertEqual(skill[state.SKILL_INDEX[t.skill]], 1.0)
                self.assertAlmostEqual(float(block[group["score"][1]]), t.points() / 30, places=6)
            clocks = self.vec[-1][0]
            self.assertAlmostEqual(float(vec[clocks]), a.tick / a.max_ticks, places=6)
            self.assertAlmostEqual(float(vec[clocks + 1]), (a.max_ticks - a.tick) / a.max_ticks, places=6)

    def test_record_groups_are_the_layout(self):
        sp = load()
        L = Layout(sp)
        self.assertEqual(self.rec, [
            (0, 1, "bookkeeping"),
            (L.active.start, L.active.stop - 1, "active features"),
            (L.dense.start, L.dense.stop - 1, "dense"),
            (L.n_hull, L.n_hull, "hull count"),
            (L.hull.start, L.hull.stop - 1, "hull options"),
            (L.n_tur, L.n_tur, "turret count"),
            (L.tur.start, L.tur.stop - 1, "turret options"),
            (L.tail, sp["rec"] - 1, "taken"),
        ])  # fmt: skip
        self.assertEqual(L.active.stop - L.active.start, sp["maxActive"])
        self.assertEqual(L.dense.stop - L.dense.start, sp["dense"])
        self.assertEqual(L.hull.stop - L.hull.start, sp["hullMax"] * sp["optF"])
        self.assertEqual(L.tur.stop - L.tur.start, sp["turMax"] * sp["optF"])
        self.assertIn(f"{sp['rows']:,} rows", self.text)
        self.assertIn(f"{sp['hullMax']} options × {sp['optF']} features", self.text)

    def test_the_documented_initialisation_is_the_code(self):
        self.assertIn(f"`model.CRITIC_VALUE_STD` = {CRITIC_VALUE_STD}", self.text)
        self.assertIn("1/√(3·fan_in)", self.text)
        self.assertAlmostEqual(critic_std(12), 1 / 6)


class NoSymlinks(unittest.TestCase):
    def test_the_train_tree_holds_no_symlink(self):
        self.assertEqual(links(HERE), [])
        out = subprocess.run(["git", "ls-files", "-s", "tank/v10"], cwd=REPO, capture_output=True, text=True)
        if out.returncode == 0:
            self.assertFalse([ln for ln in out.stdout.splitlines() if ln.startswith("120000")])


class Sbatch(unittest.TestCase):
    def test_the_site_format_and_the_unchanged_bar(self):
        with open(os.path.join(HERE, "continue.sbatch"), newline="") as f:
            text = f.read()
        with open(os.path.join(HERE, "train.sbatch"), newline="") as f:
            main = f.read()
        head = "#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL"
        self.assertIn(head, text)
        self.assertIn(head, main)
        self.assertIn(". $HOME/anaconda3/etc/profile.d/conda.sh\nconda activate base\n", text)
        self.assertIn('cd "$HOME/tank"\nmkdir -p runs/slurm\n', text)
        self.assertIn('CONFIG="${CONFIG:-}"', text)  # job 1 names it; later jobs read the run's own config.json
        self.assertIn(f"LEAGUE_SHA={LEAGUE_SHA}", text)
        self.assertIn('--reference "v10:$REF:boost:argmax"', text)
        self.assertIn("--split validation --allow-validation --first $first --seeds 200", text)
        self.assertIn("for first in 0 200 400 600 800 1000; do", text)
        self.assertIn("--pool calibration", text)
        self.assertIn('--field "v10:$REF:boost:argmax"', text)
        self.assertIn('r["ub"] < 0 and clean', text)
        self.assertLess(text.index('if [[ "$CHECK" != "passed" ]]'), text.index("tank.v10.evaluate"))
        # the bar reads only a run whose final look passed on the bytes of latest.bin
        self.assertIn('c = d.get("play_check")', text)
        self.assertIn('final["final"] and hashlib.sha256(open(latest, "rb").read()).hexdigest() == final["weights_sha256"]', text)
        self.assertIn(f'CONT="${{CONT:-{FAILED_RUN}}}"', text)
        self.assertLess(text.index('.get("check_failed")'), text.index(". tank/v10/deps.sh"))
        self.assertNotIn("runscript", text.replace("Does not edit tank/runscript.js or poker/runscript.js.", ""))
        self.assertNotIn("agx.cool", text)


class Continuation(unittest.TestCase):
    """A smoke run is the source; continuations start from its exported files."""

    @classmethod
    def setUpClass(cls):
        cls.threads = torch.get_num_threads()
        torch.set_num_threads(1)
        cls.tmp = tempfile.TemporaryDirectory()
        base = load_config(os.path.join(HERE, "config.smoke.json"))
        base["rollout"]["decisions_per_iteration"] = 500
        base["match"]["max_ticks"] = 300
        base["ppo"]["minibatch"] = 128
        cls.src = os.path.join(cls.tmp.name, "src")
        run(base, cls.src, torch.device("cpu"), workers=0, iterations=1, quiet=True)
        cls.start = os.path.join(cls.src, "weights", "latest.bin")
        cls.ckpt = os.path.join(cls.src, "ckpt.pt")
        cls.start_sha = sha(cls.start)
        cls.src_before = tree(cls.src)
        cfg = copy.deepcopy(base)
        cfg["init_from"] = {"weights": cls.start, "weights_sha256": cls.start_sha, "trained_decisions": 12345,
                            "critic": {"checkpoint": cls.ckpt, "actor_sha256": cls.start_sha}}  # fmt: skip
        cfg["continuation"] = {"critic_warmup_iterations": 1}
        cfg["play_check"] = {"split": "smoke", "z": 1.645, "looks": [2], "head_to_head": {"first": 9000, "seeds": 2},
                             "pool": {"first": 9100, "seeds": 2, "pool": "calibration"}}  # fmt: skip
        cfg["league"] = {"frozen": 1.0, "snapshot_every": 1, "max_snapshots": 4, "anchor_names": ANCHORS}
        cfg["ppo"].update(lr_actor=1e-4, lr_critic=2e-4, lr_min=1e-5, lr_max=2e-4, entropy=[0.002, 0.002])
        cfg["run"] = {"iterations": 3, "checkpoint_every": 1}
        cls.cfg = cfg
        # the readings are real; the decision at the interim look is made to stop the run
        cls.failed = os.path.join(cls.tmp.name, "failed")
        with mock.patch("tank.v10.playcheck.decide", return_value=("stop", "made to stop")):
            cls.res = run(cfg, cls.failed, torch.device("cpu"), workers=0, quiet=True)

    @classmethod
    def tearDownClass(cls):
        torch.set_num_threads(cls.threads)
        cls.tmp.cleanup()

    def read(self, d, name):
        with open(os.path.join(d, name)) as f:
            return f.read()

    def test_the_run_records_a_weights_only_start_and_counts_from_the_start(self):
        meta = json.loads(self.read(self.failed, "run.json"))
        init = meta["initialization"]
        self.assertEqual(init["from"], "weights-only")
        self.assertEqual(init["weights"]["sha256"], self.start_sha)
        self.assertEqual(init["critic"]["actor_sha256"], self.start_sha)
        self.assertEqual(init["critic"]["sha256"], sha(self.ckpt))
        self.assertIn("no optimizer, iteration, league, snapshot or RNG state", init["carried"])
        self.assertEqual(meta["trained_decisions"], 12345 + meta["run_decisions"])
        self.assertEqual(meta["run_decisions"], self.res["decisions"])
        self.assertEqual(self.res["trained_decisions"], meta["trained_decisions"])
        self.assertIn("init_from=" + self.start_sha[:12], self.read(self.failed, "train.log").splitlines()[0])

    def test_the_frozen_copy_is_a_real_file_with_the_start_bytes(self):
        frozen = os.path.join(self.failed, "weights", guard.FROZEN_FILE)
        self.assertTrue(os.path.isfile(frozen))
        self.assertFalse(os.path.islink(frozen))
        self.assertEqual(sha(frozen), self.start_sha)
        self.assertEqual(links(self.failed), [])

    def test_the_source_run_is_read_and_never_written(self):
        self.assertEqual(tree(self.src), self.src_before)

    def test_a_stopped_check_ends_the_run_and_it_is_not_resumed(self):
        self.assertEqual(self.res["iteration"], 2)
        self.assertEqual(self.res["stopped"], "check_failed")
        meta = json.loads(self.read(self.failed, "run.json"))
        self.assertTrue(meta["check_failed"])
        pc = meta["play_check"]
        self.assertEqual(pc["status"], "stopped")
        (look,) = pc["looks"]
        self.assertEqual((look["iteration"], look["final"], look["decision"], look["reason"]), (2, False, "stop", "made to stop"))
        self.assertEqual(look["start_sha256"], self.start_sha)
        self.assertEqual((look["loadout"], look["mode"]), ("boost", "argmax"))
        weights = os.path.join(self.failed, "weights", "look_000002.bin")
        self.assertEqual(sha(weights), look["weights_sha256"])
        self.assertNotEqual(look["weights_sha256"], self.start_sha)  # one actor update after the warm-up
        self.assertEqual(sha(os.path.join(self.failed, "weights", "latest.bin")), look["weights_sha256"])
        for name in playcheck.READINGS:
            r = look["readings"][name]
            self.assertEqual((r["split"], r["n_seeds"]), ("smoke", 2), name)
            self.assertTrue(r["clean"], name)
        diag = look["frozen_seat_diagnostic"]
        self.assertFalse(diag["decides"])
        self.assertEqual((diag["baseline"]["iterations"], diag["window"]["iterations"]), ([1, 1], [2, 2]))
        self.assertEqual(sorted(os.listdir(os.path.join(self.failed, "check"))),
                         ["head_to_head_000002.rows.jsonl", "head_to_head_start.rows.jsonl", "look_000002.json",
                          "pool_000002.rows.jsonl", "pool_start.rows.jsonl"])  # fmt: skip
        self.assertIn("look iteration 2 head_to_head", self.read(self.failed, "train.log"))
        rows = [json.loads(x) for x in self.read(self.failed, "log.jsonl").splitlines()]
        self.assertEqual([r["phase"] for r in rows], ["critic_warmup", "learn"])
        self.assertEqual(rows[0]["actor_steps"], 0)
        self.assertGreater(rows[1]["actor_steps"], 0)
        tables = sum(r["frozen_utility"][1] for r in rows)
        self.assertEqual(tables, sum(r["iteration_matches"] for r in rows))  # every table here is a frozen table
        with self.assertRaises(guard.Refused):
            run(self.cfg, self.failed, torch.device("cpu"), workers=0, resume=True, quiet=True)

    def test_the_warm_up_trains_the_critic_only_and_takes_no_snapshot(self):
        d = os.path.join(self.tmp.name, "warm")
        run(self.cfg, d, torch.device("cpu"), workers=0, iterations=1, quiet=True)
        self.assertEqual(sha(os.path.join(d, "weights", "latest.bin")), self.start_sha)
        self.assertFalse([n for n in os.listdir(os.path.join(d, "weights")) if n.startswith("snap_")])
        mine = torch.load(os.path.join(d, "ckpt.pt"), map_location="cpu", weights_only=False)
        src = torch.load(self.ckpt, map_location="cpu", weights_only=False)
        self.assertTrue(any(not torch.equal(mine["critic"][k], src["critic"][k]) for k in src["critic"]))
        self.assertEqual(mine["opt_a"]["state"], {})  # the actor's optimizer has not stepped
        self.assertEqual(mine["continuation"]["play_check"], {"status": "running", "looks": []})
        self.assertEqual(len(mine["continuation"]["frozen"]), 1)
        self.assertFalse(os.path.exists(os.path.join(d, "check")))  # --iterations 1 is not the end of the run
        self.assertEqual(sorted(n for n in os.listdir(os.path.join(self.failed, "weights")) if n.startswith("snap_")),
                         ["snap_000002.bin"])  # fmt: skip

    def test_only_the_final_look_passes_the_run(self):
        d = os.path.join(self.tmp.name, "passed")

        def rule(plan, readings, final, futility=False):
            return ("pass", "made to pass") if final else ("continue", "made to continue")

        with mock.patch("tank.v10.playcheck.decide", side_effect=rule):
            res = run(self.cfg, d, torch.device("cpu"), workers=0, quiet=True)
        self.assertEqual((res["iteration"], res["stopped"], res["check"]["status"]), (3, None, "passed"))
        self.assertEqual([(x["iteration"], x["final"]) for x in res["check"]["looks"]], [(2, False), (3, True)])
        meta = json.loads(self.read(d, "run.json"))
        self.assertFalse(meta["check_failed"])
        final = meta["play_check"]["looks"][-1]
        self.assertEqual(final["weights_sha256"], meta["latest_weights_sha256"])
        self.assertEqual(sha(os.path.join(d, "weights", "look_000003.bin")), final["weights_sha256"])
        # the start's arm was played at the first look only
        self.assertEqual(final["readings"]["head_to_head"]["resumed_records"], 2)
        # a finished run resumed again plays nothing more
        again = run(self.cfg, d, torch.device("cpu"), workers=0, resume=True, quiet=True)
        self.assertEqual((again["iteration"], again["check"]["status"], len(again["check"]["looks"])), (3, "passed", 2))

    def test_a_job_that_dies_in_a_look_plays_the_rest_of_it_on_resume(self):
        d = os.path.join(self.tmp.name, "died")
        real = playcheck.reading
        calls = []

        def dies(plan, name, *a, **kw):
            calls.append(name)
            if len(calls) == 2:
                raise KeyboardInterrupt("the job ended")
            return real(plan, name, *a, **kw)

        with mock.patch("tank.v10.playcheck.reading", side_effect=dies), self.assertRaises(KeyboardInterrupt):
            run(self.cfg, d, torch.device("cpu"), workers=0, quiet=True)
        meta = json.loads(self.read(d, "run.json"))
        self.assertEqual((meta["iteration"], meta["play_check"]["looks"]), (2, []))

        def rule(plan, readings, final, futility=False):
            return ("fail", "made to fail") if final else ("continue", "made to continue")

        with mock.patch("tank.v10.playcheck.decide", side_effect=rule):
            res = run(self.cfg, d, torch.device("cpu"), workers=0, resume=True, quiet=True)
        looks = json.loads(self.read(d, "run.json"))["play_check"]["looks"]
        self.assertEqual([x["iteration"] for x in looks], [2, 3])
        self.assertEqual(looks[0]["readings"]["head_to_head"]["resumed_records"], 4)  # the head-to-head reading finished before
        self.assertEqual((res["iteration"], res["stopped"], res["check"]["status"]), (3, "check_failed", "failed"))
        with self.assertRaises(guard.Refused):
            run(self.cfg, d, torch.device("cpu"), workers=0, resume=True, quiet=True)

    def test_a_fresh_critic_is_gaussian_and_the_actor_is_the_start(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["init_from"]["critic"] = "fresh"
        d = os.path.join(self.tmp.name, "fresh")
        tr = Trainer(cfg, d, torch.device("cpu"), workers=0)
        try:
            self.assertEqual(hashlib.sha256(tr.actor.blob().tobytes()).hexdigest(), self.start_sha)
            self.assertIn("Gaussian", tr.meta["initialization"]["critic"]["fresh"])
            self.assertGreater(float(tr.critic.value.weight.detach().abs().min()), 0.0)
        finally:
            tr.close()

    def test_refusals_come_before_anything_is_written(self):
        def refused(change, name):
            cfg = copy.deepcopy(self.cfg)
            change(cfg)
            d = os.path.join(self.tmp.name, name)
            with self.assertRaises(guard.Refused):
                Trainer(cfg, d, torch.device("cpu"), workers=0)
            return d

        d = refused(lambda c: c["init_from"].__setitem__("weights_sha256", "0" * 64), "wrong_sha")
        self.assertFalse(os.path.exists(d))
        d = refused(lambda c: c["init_from"]["critic"].__setitem__("actor_sha256", "f" * 64), "wrong_critic")
        self.assertFalse(os.path.exists(os.path.join(d, "ckpt.pt")))
        inside = os.path.join(self.src, "cont")
        with self.assertRaises(guard.Refused):
            Trainer(self.cfg, inside, torch.device("cpu"), workers=0)
        self.assertFalse(os.path.exists(inside))
        real = os.path.join(self.tmp.name, "real")
        os.makedirs(real)
        link = os.path.join(self.tmp.name, "link")
        os.symlink(real, link)
        with self.assertRaises(guard.Refused):
            Trainer(self.cfg, link, torch.device("cpu"), workers=0)
        self.assertEqual(os.listdir(real), [])
        self.assertEqual(tree(self.src), self.src_before)


if __name__ == "__main__":
    unittest.main()
