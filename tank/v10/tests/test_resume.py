"""A continuation across jobs: what the next job inspects, restores and plays.

docs/tank/V10_CONTINUATION_RESUME.md. The runs are smoke-sized on CPU with one torch thread and
in-process rollouts, so a run cut into jobs gives the same bytes as one that was not. A job ends
at ``max_hours`` through ``train._monotonic``, advanced by a wrapped ``Trainer.step`` that still
trains; a killed job is an exception raised in the trainer. No GPU and no farm file.
"""

import contextlib
import copy
import io
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

import torch

from tank.v10 import export, guard, playcheck, status
from tank.v10.spec import HERE, REPO
from tank.v10.train import Trainer, load_config, run

from .test_continue import ANCHORS, FAILED_RUN, LEAGUE_SHA, RESEARCH_DEV, sha

DOC = os.path.join(REPO, "docs", "tank", "V10_CONTINUATION_RESUME.md")
BUDGET = os.path.join(REPO, "docs", "tank", "traces", "2026-12-04_continuation_resume", "budget.json")
TIMING = ("rollout_s", "learn_s", "decisions_per_s", "rollout_decisions_per_s")


def funded_doc_plan() -> dict:
    with open(DOC, encoding="utf-8") as f:
        text = f.read()
    at = text.index("```json", text.index("<!-- funded play_check plan -->")) + len("```json")
    return json.loads(text[at : text.index("```", at)])


def rule(plan, readings, final, futility=False):
    return ("pass", "made to pass") if final else ("continue", "made to continue")


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


def job(cfg, d, steps=None, resume=False, decide=rule, **kw):
    """One job of a run. With ``steps`` its train process reaches ``max_hours`` after that many iterations.

    A first job writes the run-local config.json, as ``job apply-workers`` does in continue.sbatch.
    """
    if not resume:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "config.json"), "w") as f:
            json.dump(cfg, f)
    with contextlib.ExitStack() as s:
        s.enter_context(mock.patch("tank.v10.playcheck.decide", side_effect=decide))
        if steps:
            clock, real = Clock(), Trainer.step

            def step(self):
                row = real(self)
                clock.now += 3600.0 * cfg["run"]["max_hours"] / steps
                return row

            s.enter_context(mock.patch("tank.v10.train._monotonic", clock))
            s.enter_context(mock.patch.object(Trainer, "step", step))
        return run(cfg, d, torch.device("cpu"), workers=0, resume=resume, quiet=True, **kw)


def quiet():
    s = contextlib.ExitStack()
    s.enter_context(contextlib.redirect_stdout(io.StringIO()))
    s.enter_context(contextlib.redirect_stderr(io.StringIO()))
    return s


def rows(d):
    with open(os.path.join(d, "log.jsonl")) as f:
        return [{k: v for k, v in json.loads(x).items() if k not in TIMING} for x in f]


def meta(d):
    with open(os.path.join(d, "run.json")) as f:
        return json.load(f)


def ckpt(d):
    return torch.load(os.path.join(d, "ckpt.pt"), map_location="cpu", weights_only=False)


def weights(d):
    w = os.path.join(d, "weights")
    return {n: sha(os.path.join(w, n)) for n in sorted(os.listdir(w))}


def looks(d):
    return [{k: x[k] for k in ("iteration", "final", "decision", "weights_sha256")} |
            {name: x["readings"][name]["delta"] for name in playcheck.READINGS} for x in meta(d)["play_check"]["looks"]]  # fmt: skip


def same_state(test, a, b):
    """Two checkpoints hold the same trainer: weights, optimizers, league, RNGs, counts, frozen log and check."""
    for key in ("actor", "critic"):
        test.assertEqual(set(a[key]), set(b[key]))
        test.assertTrue(all(torch.equal(a[key][k], b[key][k]) for k in a[key]), key)
    for key in ("opt_a", "opt_c"):
        sa, sb = a[key]["state"], b[key]["state"]
        test.assertEqual(set(sa), set(sb), key)
        for i in sa:
            test.assertTrue(all(torch.equal(sa[i][k], sb[i][k]) if torch.is_tensor(sa[i][k]) else sa[i][k] == sb[i][k] for k in sa[i]), key)
    test.assertTrue(torch.equal(a["torch_rng"], b["torch_rng"]))
    for key in ("iteration", "decisions", "matches", "rng", "np_rng", "logged_round"):
        test.assertEqual(a[key], b[key], key)
    # snapshot paths name each run's own directory
    snaps = lambda c: [{**s, "path": os.path.basename(s["path"])} for s in c["league"]["snapshots"]]  # noqa: E731
    test.assertEqual(snaps(a), snaps(b))
    test.assertEqual(a["continuation"]["frozen"], b["continuation"]["frozen"])


class MultiJob(unittest.TestCase):
    """A 5-iteration continuation with looks at 2 and 4, cut into jobs in each way the farm can cut it."""

    @classmethod
    def setUpClass(cls):
        cls.threads = torch.get_num_threads()
        torch.set_num_threads(1)
        cls.tmp = tempfile.TemporaryDirectory()
        base = load_config(os.path.join(HERE, "config.smoke.json"))
        base["rollout"]["decisions_per_iteration"] = 500
        base["match"]["max_ticks"] = 300
        base["ppo"]["minibatch"] = 128
        src = os.path.join(cls.tmp.name, "src")
        run(base, src, torch.device("cpu"), workers=0, iterations=1, quiet=True)
        start = os.path.join(src, "weights", "latest.bin")
        cfg = copy.deepcopy(base)
        cfg["init_from"] = {"weights": start, "weights_sha256": sha(start), "trained_decisions": 12345,
                            "critic": {"checkpoint": os.path.join(src, "ckpt.pt"), "actor_sha256": sha(start)}}  # fmt: skip
        cfg["continuation"] = {"critic_warmup_iterations": 1}
        cfg["play_check"] = {"split": "smoke", "z": 1.645, "looks": [2, 4], "head_to_head": {"first": 9000, "seeds": 2},
                             "pool": {"first": 9100, "seeds": 2, "pool": "calibration"}}  # fmt: skip
        # past tables draw snapshots, and two at most makes the league evict one from iteration 4 on
        cfg["league"] = {"self": 0.3, "frozen": 0.4, "past": 0.3, "snapshot_every": 1, "max_snapshots": 2, "anchor_names": ANCHORS}
        cfg["ppo"].update(lr_actor=1e-4, lr_critic=2e-4, lr_min=1e-5, lr_max=2e-4, entropy=[0.002, 0.002])
        cfg["run"] = {"iterations": 5, "max_hours": 1, "checkpoint_every": 2}
        cfg["rollout"]["workers"] = 0
        cls.cfg = cfg
        cls.one = os.path.join(cls.tmp.name, "one")
        cls.res = job(cfg, cls.one)
        cls.mid = os.path.join(cls.tmp.name, "mid")
        job(cfg, cls.mid, steps=3)

    @classmethod
    def tearDownClass(cls):
        torch.set_num_threads(cls.threads)
        cls.tmp.cleanup()

    def copy(self, name, of=None):
        d = os.path.join(self.tmp.name, name)
        shutil.copytree(of or self.mid, d)
        return d

    def assert_as_one_job(self, d):
        self.assertEqual(rows(d), rows(self.one))
        self.assertEqual(looks(d), looks(self.one))
        self.assertEqual(weights(d), weights(self.one))
        same_state(self, ckpt(d), ckpt(self.one))
        self.assertEqual(meta(d)["latest_weights_sha256"], meta(self.one)["latest_weights_sha256"])
        self.assertEqual(meta(d)["trained_decisions"], meta(self.one)["trained_decisions"])

    def test_one_job_runs_to_its_end_with_a_final_look(self):
        self.assertEqual((self.res["iteration"], self.res["check"]["status"]), (5, "passed"))
        self.assertEqual([(x["iteration"], x["final"]) for x in self.res["check"]["looks"]], [(2, False), (4, False), (5, True)])
        self.assertEqual(len([n for n in weights(self.one) if n.startswith("snap_")]), 2)  # four taken, two evicted
        self.assertEqual([j["from_iteration"] for j in meta(self.one)["jobs"]], [0])

    def test_a_second_job_picks_up_a_checkpoint_mid_run(self):
        st = status.inspect(self.mid)
        self.assertEqual((st["phase"], st["iteration"], st["play_check"]["next_look"]), ("train", 3, 4), st)
        self.assertEqual([x["iteration"] for x in st["play_check"]["looks"]], [2])
        self.assertNotIn("look_in_flight", st)
        self.assertEqual(st["problems"], [])
        d = self.copy("two_jobs")
        res = job(self.cfg, d, resume=True)
        self.assertEqual((res["iteration"], res["check"]["status"]), (5, "passed"))
        self.assert_as_one_job(d)
        jobs = meta(d)["jobs"]
        self.assertEqual([j["from_iteration"] for j in jobs], [0, 3])
        self.assertEqual(jobs[0]["code_sha256"], guard.code_files())
        self.assertEqual(status.inspect(d)["phase"], "evaluate")
        # the run read its snapshots from its own directory: the one it was copied from kept its files
        self.assertEqual(sorted(n for n in os.listdir(os.path.join(self.mid, "weights")) if n.startswith("snap_")),
                         ["snap_000002.bin", "snap_000003.bin"])  # fmt: skip

    def test_a_job_killed_between_saves_replays_the_lost_iterations_the_same_way(self):
        d = os.path.join(self.tmp.name, "killed")
        real = Trainer.save

        def save(self):
            if self.iteration == 5:
                raise KeyboardInterrupt("the job ended")  # after step 5, before any save at 5
            real(self)

        with mock.patch.object(Trainer, "save", save), self.assertRaises(KeyboardInterrupt):
            job(self.cfg, d)
        self.assertEqual(ckpt(d)["iteration"], 4)
        # step 5 evicted a snapshot the checkpoint at 4 still lists; its file goes only once a checkpoint no longer does
        self.assertIn("snap_000002", [s["key"] for s in ckpt(d)["league"]["snapshots"]])
        self.assertNotIn("snap_000002.bin", weights(self.one))
        self.assertIn("snap_000002.bin", weights(d))
        st = status.inspect(d)
        self.assertEqual((st["phase"], st["iteration"], st["snapshots"]), ("train", 4, 2), st)
        job(self.cfg, d, resume=True)
        self.assert_as_one_job(d)

    def test_a_job_that_dies_inside_a_look_resumes_that_look(self):
        d = os.path.join(self.tmp.name, "in_look")
        real = playcheck.reading
        calls = []

        def dies(plan, name, start, cand, out, tag, *a, **kw):
            calls.append((tag, name))
            if (tag, name) == ("000004", "pool"):
                raise KeyboardInterrupt("the wall")
            return real(plan, name, start, cand, out, tag, *a, **kw)

        with mock.patch("tank.v10.playcheck.reading", side_effect=dies), self.assertRaises(KeyboardInterrupt):
            job(self.cfg, d)
        st = status.inspect(d)
        self.assertEqual((st["phase"], st["iteration"]), ("train", 4), st)
        flight = st["look_in_flight"]
        self.assertEqual((flight["iteration"], flight["final"]), (4, False))
        self.assertEqual(flight["records"]["head_to_head"], {"start": 2, "run": 2})  # 2 seeds, both arms, on disk
        self.assertEqual(flight["records"]["pool"]["run"], 0)
        with mock.patch("tank.v10.playcheck.reading", side_effect=real) as r:
            job(self.cfg, d, resume=True)
        self.assertEqual([(c.args[5], c.args[1]) for c in r.call_args_list],
                         [("000004", "head_to_head"), ("000004", "pool"), ("000005", "head_to_head"), ("000005", "pool")])  # fmt: skip
        look4 = meta(d)["play_check"]["looks"][1]
        self.assertEqual(look4["readings"]["head_to_head"]["resumed_records"], 4)  # nothing of it is played again
        self.assertEqual(look4["readings"]["pool"]["resumed_records"], 2)  # the start's arm, cached since the look at 2
        self.assert_as_one_job(d)

    def test_a_clean_look_is_not_played_again_by_the_next_job(self):
        d = os.path.join(self.tmp.name, "after_look")
        job(self.cfg, d, steps=2)  # max_hours is read after the look at 2
        first = meta(d)["play_check"]["looks"]
        self.assertEqual([x["iteration"] for x in first], [2])
        st = status.inspect(d)
        self.assertEqual((st["phase"], st["iteration"], st["play_check"]["next_look"]), ("train", 2, 4), st)
        self.assertNotIn("look_in_flight", st)
        real = playcheck.look
        with mock.patch("tank.v10.playcheck.look", side_effect=real) as lk:
            job(self.cfg, d, resume=True)
        self.assertEqual([c.args[4] for c in lk.call_args_list], ["000004", "000005"])
        self.assertEqual(meta(d)["play_check"]["looks"][0], first[0])
        self.assert_as_one_job(d)

    def test_a_failed_check_is_not_resumed(self):
        d = os.path.join(self.tmp.name, "failed")

        def stop(plan, readings, final, futility=False):
            return "stop", "made to stop"

        res = job(self.cfg, d, decide=stop)
        self.assertEqual((res["iteration"], res["stopped"]), (2, "check_failed"))
        self.assertTrue(meta(d)["check_failed"])
        st = status.inspect(d)
        self.assertEqual(st["phase"], "failed")
        self.assertEqual(st["play_check"]["status"], "stopped")
        with quiet():
            status.main(["--run", d, "--out", os.path.join(self.tmp.name, "failed_status.json")])  # exit status 0
        with self.assertRaisesRegex(guard.Refused, "in-run check failed"):
            job(self.cfg, d, resume=True)
        with self.assertRaisesRegex(guard.Refused, "in-run check failed"):
            job(self.cfg, d, resume=True, accept_change="does not help")
        # the checkpoint says stopped even when run.json is one write behind
        m = meta(d)
        m["check_failed"] = False
        m["play_check"] = {"status": "running", "looks": []}
        with open(os.path.join(d, "run.json"), "w") as f:
            json.dump(m, f)
        self.assertEqual(status.inspect(d)["phase"], "failed")

    def test_the_end_and_the_plan_of_a_run_cannot_change_on_resume(self):
        for name, change in (("iterations", lambda c: c["run"].__setitem__("iterations", 6)),
                             ("max_decisions", lambda c: c["run"].__setitem__("max_decisions", 300_000)),
                             ("plan", lambda c: c["play_check"].__setitem__("looks", [2, 3]))):  # fmt: skip
            cfg = copy.deepcopy(self.cfg)
            change(cfg)
            d = self.copy(f"changed_{name}")
            with self.assertRaisesRegex(guard.Refused, "pre-registered"):
                job(cfg, d, resume=True, accept_change="a reason does not help")
            with open(os.path.join(d, "config.json"), "w") as f:
                json.dump(cfg, f)
            st = status.inspect(d)
            self.assertEqual(st["phase"], "refused", name)
        # max_hours and checkpoint_every are this job's, not the run's end
        cfg = copy.deepcopy(self.cfg)
        cfg["run"].update(max_hours=2, checkpoint_every=1)
        d = self.copy("longer_job")
        self.assertEqual(job(cfg, d, resume=True)["iteration"], 5)

    def test_status_compares_config_with_the_run(self):
        d = self.copy("configs")
        local = os.path.join(d, "config.json")
        with open(local, "w") as f:
            json.dump({**self.cfg, "rollout": {**self.cfg["rollout"], "workers": 0}}, f)
        given = os.path.join(self.tmp.name, "given.json")
        with open(given, "w") as f:
            json.dump({**self.cfg, "rollout": {**self.cfg["rollout"], "workers": 12}}, f)  # the shipped file, before apply-workers
        self.assertEqual(status.inspect(d, given)["phase"], "train")
        self.assertEqual(status.inspect(d)["phase"], "train")
        other = os.path.join(self.tmp.name, "other.json")
        with open(other, "w") as f:
            json.dump({**self.cfg, "run": {**self.cfg["run"], "iterations": 9}}, f)
        st = status.inspect(d, other)
        self.assertEqual(st["phase"], "refused")
        self.assertIn("is not the config this run started with", st["problems"][0])
        with open(local, "w") as f:
            json.dump({**self.cfg, "seed": 2}, f)
        self.assertIn("is not the config run.json records", status.inspect(d)["problems"][0])

    def test_status_refuses_a_run_directory_that_does_not_hold_together(self):
        def broken(name, change):
            d = self.copy(name)
            change(d)
            st = status.inspect(d)
            self.assertEqual(st["phase"], "refused", name)
            return st["problems"][0]

        def older(d):
            m = meta(d)
            m["iteration"] = 9
            with open(os.path.join(d, "run.json"), "w") as f:
                json.dump(m, f)

        def retired(d):
            m = meta(d)
            m["config"]["continuation"]["check"] = {"at_iteration": 2, "window": 1, "z": 1.645}
            with open(os.path.join(d, "run.json"), "w") as f:
                json.dump(m, f)

        def frozen(d):
            with open(os.path.join(d, "weights", "frozen.bin"), "ab") as f:
                f.write(b"\0\0\0\0")

        self.assertIn("older than run.json", broken("older", older))
        self.assertIn("retired", broken("retired", retired))
        self.assertIn("frozen", broken("frozen", frozen))
        self.assertIn("without run.json", broken("no_run_json", lambda d: os.remove(os.path.join(d, "run.json"))))
        self.assertIn("without ckpt.pt", broken("no_ckpt", lambda d: os.remove(os.path.join(d, "ckpt.pt"))))
        self.assertIn("beside ckpt.pt", broken("no_config", lambda d: os.remove(os.path.join(d, "config.json"))))
        self.assertIn("league snapshots", broken("no_snap", lambda d: os.remove(os.path.join(d, "weights", "snap_000003.bin"))))
        link = os.path.join(self.tmp.name, "link")
        os.symlink(self.mid, link)
        self.assertIn("symlinks", status.inspect(link)["problems"][0])
        with quiet(), self.assertRaises(SystemExit):
            status.main(["--run", link])

    def test_status_of_a_new_run(self):
        cfg_path = os.path.join(self.tmp.name, "new.json")
        with open(cfg_path, "w") as f:
            json.dump(self.cfg, f)
        d = os.path.join(self.tmp.name, "fresh")
        st = status.inspect(d, cfg_path)
        self.assertEqual((st["phase"], st["end"]), ("new", {"iterations": 5, "max_decisions": None}), st)
        self.assertIn("job 1 names CONFIG", status.inspect(d)["problems"][0])
        for name, change in (("retired", lambda c: c["continuation"].__setitem__("check", {"at_iteration": 2, "window": 1, "z": 1.645})),
                             ("no_plan", lambda c: c.pop("play_check"))):  # fmt: skip
            cfg = copy.deepcopy(self.cfg)
            change(cfg)
            path = os.path.join(self.tmp.name, f"{name}.json")
            with open(path, "w") as f:
                json.dump(cfg, f)
            self.assertEqual(status.inspect(d, path)["phase"], "refused", name)
        # a job 1 that died before its first checkpoint left rows that a new start would append to
        os.makedirs(os.path.join(d, "weights"))
        for n in ("config.json", "preflight.json", "train.log", "job.lock", os.path.join("weights", "frozen.bin")):
            open(os.path.join(d, n), "w").close()
        self.assertEqual(status.inspect(d, cfg_path)["phase"], "new")
        open(os.path.join(d, "log.jsonl"), "w").close()
        self.assertIn("before its first checkpoint", status.inspect(d, cfg_path)["problems"][0])

    def test_a_passed_run_goes_to_the_bar_and_is_done_after_it(self):
        d = self.copy("bar", self.one)
        st = status.inspect(d)
        self.assertEqual(st["phase"], "evaluate", st)
        self.assertEqual(st["bar"]["bar"], {"chunks": [], "merged": False})

        def report(name, ub, faults=0):
            with open(os.path.join(d, name), "w") as f:
                json.dump({"delta": ub - 0.02, "lb": ub - 0.04, "ub": ub, "errors": {"cand": 0}, "faults": {"cand": faults},
                           "forfeits": {"cand": 0}}, f)  # fmt: skip

        report("val_vs_league.json", 0.01)
        self.assertEqual(status.inspect(d)["phase"], "evaluate")  # the field reading is not merged yet
        report("field_vs_league.json", 0.02)
        st = status.inspect(d)
        self.assertEqual((st["phase"], st["bar"]["bar"]["passed"]), ("done", False))
        report("val_vs_league.json", -0.001, faults=1)
        self.assertEqual(status.inspect(d)["phase"], "done")  # not clean, so not passed
        report("val_vs_league.json", -0.001)
        st = status.inspect(d)
        self.assertEqual((st["phase"], st["bar"]["bar"]["passed"], st["bar"]["export"]), ("evaluate", True, False))
        open(os.path.join(d, status.EXPORT), "w").close()
        self.assertEqual(status.inspect(d)["phase"], "done")
        with open(os.path.join(d, "weights", "latest.bin"), "ab") as f:
            f.write(b"\0\0\0\0")
        self.assertIn("not the weights of the final look", status.inspect(d)["problems"][0])

    def test_a_decision_cap_at_a_look_iteration_reads_the_final_look_there(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["run"]["max_decisions"] = rows(self.one)[0]["decisions"] + 1  # reached by iteration 2, the first look
        d = os.path.join(self.tmp.name, "cap")
        res = job(cfg, d)
        self.assertEqual([(x["iteration"], x["final"]) for x in res["check"]["looks"]], [(2, True)])
        self.assertEqual((res["iteration"], res["check"]["status"]), (2, "passed"))
        self.assertEqual(status.inspect(d)["phase"], "evaluate")

    def test_status_names_the_modules_that_changed_since_the_last_job(self):
        d = self.copy("code")
        now = guard.code_files()
        with mock.patch.object(guard, "code_files", return_value={**now, "playcheck.py": "0" * 64}):
            st = status.inspect(d)
        self.assertEqual(st["phase"], "train")
        self.assertTrue(any("playcheck.py" in n for n in st["notes"]), st["notes"])
        self.assertFalse(any("modules changed" in n for n in status.inspect(d)["notes"]))


class FundedConfig(unittest.TestCase):
    """config.continue_funded.json is the flown recipe on a new seed, 4000 iterations, and the documented plan."""

    def setUp(self):
        self.cfg = load_config(os.path.join(HERE, "config.continue_funded.json"))
        self.old = load_config(os.path.join(HERE, "config.continue.json"))
        with open(BUDGET) as f:
            self.budget = json.load(f)

    def test_it_is_the_flown_recipe_on_seed_0_with_the_retired_check_gone(self):
        cfg, old = self.cfg, self.old
        self.assertEqual(guard.check_config(cfg), [])
        self.assertEqual(sorted(k for k in set(cfg) | set(old) if cfg.get(k) != old.get(k)), ["about", "continuation", "play_check", "run", "seed"])
        self.assertEqual(cfg["continuation"], {"critic_warmup_iterations": 40})
        self.assertEqual(cfg["init_from"]["weights_sha256"], LEAGUE_SHA)
        self.assertEqual(cfg["seed"], 0)
        for other in ("config.json", "config.probe.json", "config.continue.json"):
            self.assertNotEqual(cfg["seed"], load_config(os.path.join(HERE, other))["seed"], other)
        for k in guard.LR_KEYS:
            self.assertTrue(0 < cfg["ppo"][k] < 3e-4, k)
        self.assertEqual((export.LIMITS["seat_cpu_s"], export.LIMITS["call_ms"], export.LIMITS["init_s"]), (5.0, 50.0, 1.0))

    def test_its_plan_is_the_documented_one_and_keeps_the_rules(self):
        p = self.cfg["play_check"]
        self.assertEqual(p, funded_doc_plan())
        self.assertEqual(p, self.budget["chosen"]["play_check"])
        self.assertEqual(playcheck.check_plan(p, 4000, 40), [])
        self.assertEqual((p["z"], p["harm_z"], p["split"]), (1.645, 2.576, "dev"))
        self.assertEqual((p["looks"], p["futility_from"]), ([240, 1000, 2000, 3000], 2000))
        # the readings and seeds of the 1000-iteration plan (V10_CONTINUATION_CHECK.md 6.6), which no run has played
        from .test_continue import doc_plan

        short = doc_plan()
        self.assertEqual({k: p[k] for k in ("head_to_head", "pool", "z", "harm_z", "split")},
                         {k: short[k] for k in ("head_to_head", "pool", "z", "harm_z", "split")})  # fmt: skip
        fine = load_config(os.path.join(HERE, "config.finetune.json"))["check"]
        for name in playcheck.READINGS:
            seeds = set(range(p[name]["first"], p[name]["first"] + p[name]["seeds"]))
            self.assertFalse(seeds & set(RESEARCH_DEV), name)
            self.assertFalse(seeds & set(range(0, 200)), name)
            for other in playcheck.READINGS:
                self.assertFalse(seeds & set(range(fine[other]["first"], fine[other]["first"] + fine[other]["seeds"])), (name, other))
        oc = self.budget["plans"]["candidates"]["B"]["scenarios"]
        self.assertLessEqual(oc["no_change"]["pass"], 0.05)
        self.assertGreater(oc["late_league_rates"]["export"], 0.79)

    def test_its_budget_is_the_one_the_numbers_give(self):
        run, b = self.cfg["run"], self.budget["budget"]
        self.assertEqual(run, {"iterations": 4000, "max_decisions": 1_200_000_000, "max_hours": 36, "checkpoint_every": 10})
        self.assertGreaterEqual(run["iterations"] - 40, self.budget["bar_power_by_length"]["updates_for_80pct"])
        self.assertGreater(self.budget["bar_power_by_length"]["by_iterations"]["4000"]["bar_power"], 0.80)
        # the iterations end the run: 4000 at the measured decisions per iteration stay 9.7% under the cap
        self.assertLess(run["iterations"] * b["decisions_per_iteration"] * 1.09, run["max_decisions"])
        self.assertLess(b["matches_at_the_end"], guard.TRAIN_USABLE)
        jobs = self.budget["jobs"]
        self.assertEqual((jobs["count"], jobs["job_hours"], jobs["max_hours"]), (3, 48, run["max_hours"]))
        self.assertLess(jobs["worst_last_job_hours"], 48)
        self.assertLess(jobs["worst_train_process_hours"], 48)
        self.assertEqual(guard.decision_cap(self.cfg), 1_200_000_000)


class Sbatch(unittest.TestCase):
    """continue.sbatch reads the run directory before preflight and does only what is left."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "continue.sbatch"), newline="") as f:
            cls.text = f.read()

    def at(self, s):
        self.assertIn(s, self.text)
        return self.text.index(s)

    def test_the_order_of_a_job(self):
        t = self
        failed = t.at('.get("check_failed")')
        runcfg = t.at('RUNCFG="$CONT/config.json"')
        lock = t.at('flock -n 9')
        deps = t.at(". tank/v10/deps.sh")
        st = t.at('python3 -m tank.v10.status --run "$CONT" ${CONFIG:+--config "$CONFIG"} --out "$CONT/status.json"')
        workers = t.at('if [[ "$PHASE" == "new" ]]; then\n  python3 -m tank.v10.job apply-workers')
        pre = t.at("python3 -m tank.v10.preflight")
        train = t.at('python3 -m tank.v10.train --config "$CONT/config.json" --run "$CONT" --resume')
        again = t.at('python3 -m tank.v10.status --run "$CONT" --out "$CONT/status.json"\n  PHASE=')
        check = t.at('if [[ "$CHECK" != "passed" ]]')
        done = t.at('if [[ "$PHASE" == "done" ]]; then')
        bar = t.at("tank.v10.evaluate")
        order = [failed, runcfg, lock, deps, st, workers, pre, train, again, check, done, bar]
        self.assertEqual(sorted(order), order)
        self.assertIn('if [[ "$PHASE" == "new" || "$PHASE" == "train" ]]; then', self.text)
        self.assertIn("job 1 names CONFIG", self.text)
        self.assertIn('if [[ "$CHECK" == "running" || "$PHASE" == "train" ]]; then', self.text)
        self.assertIn(f'CONT="${{CONT:-{FAILED_RUN}}}"', self.text)

    def test_the_commands_in_the_docs_are_the_ones_the_file_takes(self):
        job1 = "cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_funded.json CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch"
        job2 = "cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch"
        for path in ("docs/tank/V10_CONTINUATION_RESUME.md", "docs/tank/FLY_v10_official_finetune.md", "docs/TRAINING_SBATCH.md"):
            with open(os.path.join(REPO, path), encoding="utf-8") as f:
                text = f.read()
            self.assertIn(job1, text, path)
            self.assertIn(job2, text, path)
        self.assertIn(job1.replace("cd ~/tank && mkdir -p runs/slurm && ", ""), self.text)
        self.assertIn(job2.replace("cd ~/tank && mkdir -p runs/slurm && ", ""), self.text)
        self.assertNotIn("continue_2026-12-03 sbatch", open(os.path.join(REPO, "docs/tank/FLY_v10_official_finetune.md")).read())


if __name__ == "__main__":
    unittest.main()
