"""Outcome-directed fine-tune: the league reward from official boards, the advantage step, the KL
controller, selection by held-out gain, and the pre-registered play check that keeps or rejects
the candidate."""

import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

import numpy as np
import torch

from tank.v10 import finetune, playcheck
from tank.v10.finetune import (
    LEAGUE_WEIGHTS,
    advantages,
    assert_fresh,
    base_ll,
    check,
    check_objective,
    check_plan,
    check_update,
    kl_control,
    measure,
    normalize,
    run,
    sha256_file,
    signal_report,
    stack,
    train_loop,
)
from tank.v10.official import LIVE_ACTORS, MAIN_CODE_HASH, load_matches, outcome_track, place_weights
from tank.v10.spec import REPO, Layout, load
from tank.v10.state import potential, utility
from tank.v10.tests.util import weights_file

SPEC = load()
HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(os.path.dirname(HERE), "config.finetune.json")
CORPUS = os.path.join(REPO, "docs", "tank", "traces", "2026-12-01_08hkt")
CPU = torch.device("cpu")
TABLE = place_weights({"1": 1.0, "2": 0.35, "3": 0.05, "4": 0.0})
UPDATE = {"epochs": 3, "minibatch": 4, "lr": 1e-2, "warmup_epochs": 1, "lr_end": 1e-3, "kl_coef": 0.8,
          "kl_target": 10.0, "kl_stop": 1.5, "kl_backoff": 1.5, "kl_backoffs": 2, "max_grad_norm": 1.0}  # fmt: skip


def _obs(tick, points, seat=0):
    return {"tick": tick, "me": {"score": points[seat]}, "board": [[s, p, 3, True] for s, p in enumerate(points)]}


def _track_match(boards, ranks, seat=0):
    return {"seat": seat, "ranks": ranks, "rows": [{"step": i, "observation": _obs(t, p, seat)} for i, (t, p) in enumerate(boards)]}


def _coin_rows(n, taken):
    """``n`` identical decisions; ``taken`` sets the skill and bomb coins the label says were thrown."""
    layout = Layout(SPEC)
    rec = np.zeros((n, SPEC["rec"]), np.float32)
    rec[:, layout.active] = -1
    rec[:, layout.n_hull] = 1
    rec[:, layout.n_tur] = 1
    rec[:, layout.tail + 2] = 1
    rec[:, layout.tail + 4] = 1
    if taken:
        rec[:, layout.tail + 3] = 1
        rec[:, layout.tail + 5] = 1
    lab = np.zeros((n, SPEC["labelCols"]), np.float32)
    lab[:, 0] = 1
    lab[:, 1] = 1
    return rec, lab


def _adv_rows(base, parts):
    """Rows from ``parts`` = [(n, taken, a), ...] with the league log-likelihood ``ll0``."""
    recs, labs, advs = [], [], []
    for n, taken, a in parts:
        rec, lab = _coin_rows(n, taken)
        recs.append(rec)
        labs.append(lab)
        advs.append(np.full(n, a, np.float32))
    rows = {"rec": np.concatenate(recs), "lab": np.concatenate(labs), "a": np.concatenate(advs)}
    rows["w"] = np.ones(len(rows["a"]), np.float32)
    rows["ll0"] = base_ll(base, rows, CPU)
    return rows


def _pair(seed):
    from tank.v10.model import Actor

    actor = Actor(SPEC, seed=seed)
    base = Actor(SPEC, seed=seed + 1)
    base.load_blob(actor.blob())
    base.eval()
    for p in base.parameters():
        p.requires_grad_(False)
    return actor, base


class Reward(unittest.TestCase):
    def test_board_gives_phi_and_ranks_give_u(self):
        boards = [(0, [0, 0, 0, 0]), (40, [3, 0, 2, 0]), (90, [5, 6, 2, 0])]
        track = outcome_track(_track_match(boards, [1, 0, 2, 3]))
        self.assertEqual(track["tick"].tolist(), [0, 40, 90])
        for got, (_, points) in zip(track["phi"], boards):
            self.assertAlmostEqual(float(got), potential(points, 0), places=6)
        self.assertAlmostEqual(track["u"], utility([1, 0, 2, 3], 0))
        self.assertAlmostEqual(track["u"], 1 / 3)

    def test_a_board_that_is_not_the_score_is_refused(self):
        bad = _track_match([(0, [0, 0, 0, 0])], [0, 1, 2, 3])
        bad["rows"][0]["observation"]["me"]["score"] = 4
        with self.assertRaises(ValueError):
            outcome_track(bad)
        short = _track_match([(0, [0, 0, 0, 0])], [0, 1, 2, 3])
        short["rows"][0]["observation"]["board"] = short["rows"][0]["observation"]["board"][:3]
        with self.assertRaises(ValueError):
            outcome_track(short)

    def test_advantage_is_the_league_gae_with_phi_as_critic(self):
        track = {"tick": np.array([0, 5], np.int32), "phi": np.array([0.1, 0.3], np.float32), "u": 1.0}
        np.testing.assert_allclose(advantages(track, 1.0), [0.9, 0.7], rtol=1e-6)
        np.testing.assert_allclose(advantages(track, 0.98), [0.2 + 0.98**5 * 0.7, 0.7], rtol=1e-6)
        lost = {"tick": np.array([0, 5, 9], np.int32), "phi": np.zeros(3, np.float32), "u": -1.0}
        self.assertTrue((advantages(lost, 0.98) < 0).all())

    def test_every_official_board_is_the_score(self):
        matches, _ = load_matches(CORPUS, MAIN_CODE_HASH)
        self.assertEqual(len(matches), 231)
        for m in matches[:12]:
            track = outcome_track(m)
            self.assertEqual(len(track["tick"]), len(m["rows"]))
            self.assertAlmostEqual(track["u"], utility(m["ranks"], m["seat"]))
            self.assertEqual(m["place"], m["ranks"][m["seat"]] + 1)


class Controller(unittest.TestCase):
    def test_proportional_step_floor_and_cap(self):
        self.assertEqual(kl_control(0.8, 0.01, 0.003, 0.0, 0.8, 16), 0.8)
        self.assertAlmostEqual(kl_control(0.8, 0.01, 0.003, 0.1, 0.8, 16), 0.8 * 1.02)
        self.assertAlmostEqual(kl_control(1.0, 0.0033, 0.003, 0.1, 0.8, 16), 1.0 * (1 + 0.1 * 0.1))
        self.assertAlmostEqual(kl_control(1.0, 0.0, 0.003, 0.1, 0.8, 16), 0.98)
        self.assertEqual(kl_control(0.8, 0.0, 0.003, 0.1, 0.8, 16), 0.8)
        self.assertEqual(kl_control(16.0, 1.0, 0.003, 0.1, 0.8, 16), 16.0)

    def test_out_of_envelope_settings_are_refused(self):
        for change in ({"kl_adapt": 1.0}, {"kl_adapt": -0.1}, {"kl_adapt": True}, {"kl_adapt": 0.1, "kl_coef_max": 0.5}):
            with self.assertRaises(SystemExit, msg=str(change)):
                check_update({**UPDATE, "lr": 1e-4, "lr_end": 1e-5, **change})
        check_update({**UPDATE, "lr": 1e-4, "lr_end": 1e-5, "kl_adapt": 0.1, "kl_coef_max": 16})
        for cfg in ({"objective": "bc"}, {"objective": "advantage", "advantage": {"lambda": 0}},
                    {"objective": "advantage", "advantage": {"lambda": 1.5}}, {"objective": "advantage", "advantage": {"clip": 0}},
                    {"objective": "advantage", "advantage": {"clip": 1.0}}):  # fmt: skip
            with self.assertRaises(SystemExit, msg=str(cfg)):
                check_objective(cfg)
        self.assertEqual(check_objective({}), {"objective": "nll", "lambda": 0.98, "clip": 0.2})

    def test_a_check_is_required_read_once_and_never_on_validation_or_test(self):
        good = {"split": "dev", "z": 1.645, "head_to_head": {"first": 17000, "seeds": 600},
                "pool": {"first": 18000, "seeds": 400, "pool": "calibration"}}  # fmt: skip
        self.assertEqual(check_plan({"check": good}), good)
        with self.assertRaises(SystemExit):
            check_plan({})
        for change in ({"split": "validation"}, {"split": "test"}, {"z": 1.0}, {"looks": [3]},
                       {"pool": {"first": 17100, "seeds": 400, "pool": "calibration"}}, {"head_to_head": {"first": 0, "seeds": 1}}):  # fmt: skip
            with self.assertRaises(SystemExit, msg=str(change)):
                check_plan({"check": {**good, **change}})
        # the best-of-three screen is retired, also next to a check
        old = {"split": "dev", "first": 0, "seeds": 200, "pool": "calibration", "max_candidates": 3, "max_delta": 0.0}
        with self.assertRaises(SystemExit) as ctx:
            check_plan({"screen": old, "check": good})
        self.assertIn("retired", str(ctx.exception))


class Selection(unittest.TestCase):
    def test_gain_is_zero_at_the_league_weights(self):
        actor, base = _pair(20)
        rows = _adv_rows(base, [(4, True, 1.0), (4, False, -1.0)])
        m = measure(actor, rows, CPU, base)
        self.assertEqual(m["gain"], 0.0)
        self.assertEqual(m["kl"], 0.0)

    def test_better_outcomes_are_taken_up_and_kept_as_candidates(self):
        actor, base = _pair(22)
        start = actor.blob().copy()
        train = _adv_rows(base, [(8, True, 1.0), (8, False, -1.0)])
        hold = _adv_rows(base, [(4, True, 1.0), (4, False, -1.0)])
        res = train_loop(actor, base, train, hold, UPDATE, CPU, seed=1, rise=0.05, objective="advantage", keep=2)
        self.assertEqual(res["score"], "holdout_gain")
        self.assertEqual(res["holdout_before"]["gain"], 0.0)
        self.assertGreater(res["best_epoch"], 0)
        self.assertFalse(np.array_equal(actor.blob(), start))
        self.assertEqual(len(res["candidates"]), 2)
        scores = [c["score"] for c in res["candidates"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertTrue(all(s > 0 for s in scores))
        self.assertEqual(res["candidates"][0]["epoch"], res["best_epoch"])
        self.assertGreater(measure(actor, hold, CPU, base)["gain"], 0)
        for row in res["log"]:
            for key in ("holdout_gain", "holdout_changed", "holdout_changed_adv", "kl_coef", "train_gain"):
                self.assertIn(key, row)

    def test_a_lower_holdout_nll_alone_is_not_a_candidate(self):
        train_parts = [(8, True, 1.0), (8, False, -1.0)]
        # held-out matches threw the coins and then did worse than Phi expected
        hold_parts = [(8, True, -1.0)]
        actor, base = _pair(24)
        start = actor.blob().copy()
        res = train_loop(actor, base, _adv_rows(base, train_parts), _adv_rows(base, hold_parts), UPDATE, CPU,
                         seed=1, rise=0.05, patience=2, objective="advantage")  # fmt: skip
        nll = [row["holdout_nll"] for row in res["log"]]
        self.assertLess(min(nll), res["holdout_before"]["nll"])
        self.assertTrue(all(row["holdout_gain"] < 0 for row in res["log"]))
        self.assertEqual(res["best_epoch"], 0)
        self.assertEqual(res["candidates"], [])
        self.assertEqual(res["stop"], "holdout_plateau")
        self.assertTrue(np.array_equal(actor.blob(), start))
        # the same rows under the likelihood objective would have chosen a later epoch
        actor2, base2 = _pair(24)
        res2 = train_loop(actor2, base2, _adv_rows(base2, train_parts), _adv_rows(base2, hold_parts), UPDATE, CPU,
                          seed=1, rise=0.05, patience=2, objective="nll")  # fmt: skip
        self.assertGreater(res2["best_epoch"], 0)

    def test_the_penalty_follows_the_kl_and_stays_in_its_band(self):
        parts = [(8, True, 1.0), (8, False, -1.0)]
        actor, base = _pair(26)
        hot = {**UPDATE, "kl_target": 1e-9, "kl_stop": 1e12, "kl_adapt": 0.1, "kl_coef_max": 2.0}
        res = train_loop(actor, base, _adv_rows(base, parts), _adv_rows(base, parts), hot, CPU, seed=1, rise=1.0, objective="advantage")
        steps = sum(row["steps"] for row in res["log"])
        self.assertEqual(res["kl_undone"], 0)
        self.assertAlmostEqual(res["kl_coef_end"], 0.8 * 1.02**steps, places=6)
        actor, base = _pair(26)
        cold = {**UPDATE, "kl_adapt": 0.1, "kl_coef_max": 2.0}
        res = train_loop(actor, base, _adv_rows(base, parts), _adv_rows(base, parts), cold, CPU, seed=1, rise=1.0, objective="advantage")
        self.assertTrue(all(row["kl_coef"] == 0.8 for row in res["log"]))
        actor, base = _pair(26)
        res = train_loop(actor, base, _adv_rows(base, parts), _adv_rows(base, parts), {**hot, "kl_adapt": 0}, CPU,
                         seed=1, rise=1.0, objective="advantage")  # fmt: skip
        self.assertEqual(res["kl_coef_end"], 0.8)

    def test_place_four_rows_stay_in_the_advantage_update(self):
        rec1, lab1 = _coin_rows(3, False)
        rec4, lab4 = _coin_rows(2, True)
        labeled = [{"job_id": "a", "place": 1, "rec": rec1, "lab": lab1, "adv": np.array([0.5, 0.1, 0.3], np.float32)},
                   {"job_id": "b", "place": 4, "rec": rec4, "lab": lab4, "adv": np.array([-0.4, -0.2], np.float32)}]  # fmt: skip
        nll_rows = stack(labeled, TABLE)
        self.assertEqual(len(nll_rows["w"]), 3)
        self.assertEqual(nll_rows["zero_weight"], 2)
        rows = stack(labeled, TABLE, keep_zero=True)
        self.assertEqual(len(rows["w"]), 5)
        self.assertEqual(rows["zero_weight_kept"], 2)
        self.assertEqual(rows["w"].tolist(), [1, 1, 1, 0, 0])
        stats = normalize(rows)
        self.assertAlmostEqual(stats["raw_mean"], 0.06, places=6)
        self.assertAlmostEqual(float(rows["a"].mean()), 0.0, places=6)
        self.assertAlmostEqual(float(rows["a"].std()), 1.0, places=4)
        self.assertTrue((rows["a"][3:] < 0).all())


def _write_json(path, doc):
    with open(path, "w") as f:
        json.dump(doc, f)


SMOKE_CHECK = {"split": "smoke", "z": 1.645, "head_to_head": {"first": 9200, "seeds": 2},
               "pool": {"first": 9300, "seeds": 2, "pool": "calibration"}}  # fmt: skip


def _fake_run(tmp, candidates, league_seed=30, plan=None, cfg=None):
    """A run directory as ``run`` leaves it: candidate files, finetune.json and run.json."""
    out = os.path.join(tmp, "run")
    os.makedirs(os.path.join(out, "weights"))
    league = weights_file(tmp, league_seed, "league.bin")
    cands = []
    for epoch, source in candidates:
        name = os.path.join("weights", f"epoch_{epoch}.bin")
        shutil.copyfile(source if source else league, os.path.join(out, name))
        cands.append({"epoch": epoch, "file": name, "sha256": sha256_file(os.path.join(out, name))})
    _write_json(os.path.join(out, "finetune.json"), {
        "verdict": "check_pending", "candidates": cands, "base_weights": league, "base_weights_sha256": sha256_file(league),
        "loadout": "boost", "mode": "argmax", "base_trained_decisions": 100, "finetune_rows": 7, "trained_decisions": 100,
    })  # fmt: skip
    _write_json(os.path.join(out, "run.json"), {"trained_decisions": 100, "latest_weights_sha256": None,
                                                "config": cfg or {"rollout": {"workers": 4}, "check": plan or SMOKE_CHECK}})  # fmt: skip
    return out, league


def _reading(delta, se=0.01, clean=True):
    zero = {"cand": 0, "ref": 0}
    return {"split": "smoke", "first": 0, "seeds": 2, "opponents": "start", "clean": clean, "n_seeds": 2, "delta": delta,
            "se": se, "sd": se * 1.41, "ub": delta + 1.645 * se, "lb": delta - 1.645 * se, "place": {"cand": 2.5 + delta, "ref": 2.5},
            "win_rate": {"cand": 0.25, "ref": 0.25}, "mean_points": {"cand": 20.0, "ref": 20.0}, "errors": zero,
            "faults": zero, "forfeits": zero, "host_restarts": zero, "seconds": 0.0, "resumed_records": 0}  # fmt: skip


class Check(unittest.TestCase):
    def test_a_candidate_equal_to_the_league_is_not_kept(self):
        with tempfile.TemporaryDirectory() as tmp:
            out, league = _fake_run(tmp, [(1, None)])
            np.zeros(4, "<f4").tofile(os.path.join(out, "weights", "latest.bin"))
            with mock.patch.object(playcheck, "reading", side_effect=_short):
                report = check(out, workers=0)
            c = report["check"]
            self.assertEqual(report["verdict"], "keep_league")
            self.assertEqual((c["decision"], c["final"], c["epoch"]), ("fail", True, 1))
            for name in playcheck.READINGS:
                self.assertEqual((c["readings"][name]["delta"], c["readings"][name]["sd"]), (0.0, 0.0), name)
                self.assertTrue(c["readings"][name]["clean"])
            self.assertEqual(c["weights_sha256"], c["start_sha256"])
            self.assertIsNone(report["selected_epoch"])
            self.assertIsNone(report["latest_weights_sha256"])
            self.assertIsNone(report["confirm"])
            self.assertEqual(report["trained_decisions"], 100)
            self.assertFalse(os.path.exists(os.path.join(out, "weights", "latest.bin")))
            with open(os.path.join(out, "run.json")) as f:
                self.assertIsNone(json.load(f)["latest_weights_sha256"])
            # the rows in check/ resume the whole check
            with mock.patch.object(playcheck, "reading", side_effect=_short):
                again = check(out, workers=0)
            self.assertEqual([again["check"]["readings"][n]["resumed_records"] for n in playcheck.READINGS], [4, 4])
            self.assertEqual(again["check"]["decision"], "fail")

    def test_a_head_to_head_gain_with_no_pool_harm_becomes_latest(self):
        with tempfile.TemporaryDirectory() as tmp:
            other = weights_file(tmp, 31, "e1.bin")
            out, league = _fake_run(tmp, [(4, other)])
            fake = {"head_to_head": _reading(-0.08, 0.02), "pool": _reading(0.005, 0.01)}
            with mock.patch.object(playcheck, "reading", side_effect=lambda plan, name, start, cand, *a, **kw: fake[name]) as rd:
                report = check(out, workers=0)
            start, cand = rd.call_args.args[2], rd.call_args.args[3]
            self.assertEqual((start["weights"], cand["weights"]), (league, os.path.join(out, "weights", "epoch_4.bin")))
            self.assertEqual((cand["loadout"], cand["mode"]), ("boost", "argmax"))
            self.assertEqual(report["verdict"], "candidate")
            self.assertEqual(report["selected_epoch"], 4)
            latest = os.path.join(out, "weights", "latest.bin")
            self.assertEqual(sha256_file(latest), sha256_file(other))
            self.assertEqual(report["latest_weights_sha256"], sha256_file(other))
            self.assertEqual(report["trained_decisions"], 107)
            self.assertIn("--split validation --allow-validation --seeds 1200", report["confirm"])
            # the stand-in start is the check's reference; the tip bar stays the league weights
            self.assertIn(f"--reference v10:{LEAGUE_WEIGHTS}:boost:argmax", report["confirm"])
            with open(os.path.join(out, "run.json")) as f:
                self.assertEqual(json.load(f)["latest_weights_sha256"], sha256_file(other))

    def test_no_head_to_head_gain_or_a_worse_pool_keeps_the_league(self):
        for fake in ({"head_to_head": _reading(-0.02, 0.02), "pool": _reading(-0.05, 0.01)},
                     {"head_to_head": _reading(-0.2, 0.02), "pool": _reading(0.03, 0.01)},
                     {"head_to_head": _reading(-0.2, 0.02, clean=False), "pool": _reading(0.0, 0.01)}):  # fmt: skip
            with tempfile.TemporaryDirectory() as tmp:
                out, _ = _fake_run(tmp, [(1, weights_file(tmp, 33, "e1.bin"))])
                with mock.patch.object(playcheck, "reading", side_effect=lambda plan, name, *a, **kw: fake[name]):
                    report = check(out, workers=0)
                self.assertEqual((report["verdict"], report["check"]["decision"]), ("keep_league", "fail"))
                self.assertFalse(os.path.exists(os.path.join(out, "weights", "latest.bin")))

    def test_a_changed_candidate_two_candidates_or_a_validation_check_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            out, _ = _fake_run(tmp, [(1, weights_file(tmp, 34, "e1.bin"))])
            with open(os.path.join(out, "weights", "epoch_1.bin"), "r+b") as f:
                f.write(b"\0\0\0\1")
            with self.assertRaises(SystemExit):
                check(out, workers=0)
        with tempfile.TemporaryDirectory() as tmp:
            out, _ = _fake_run(tmp, [(1, weights_file(tmp, 35, "e1.bin")), (2, None)])
            with self.assertRaises(SystemExit):
                check(out, workers=0)
        with tempfile.TemporaryDirectory() as tmp:
            out, _ = _fake_run(tmp, [(1, None)], plan={**SMOKE_CHECK, "split": "validation"})
            with self.assertRaises(SystemExit):
                check(out, workers=0)
        with tempfile.TemporaryDirectory() as tmp:
            screen = {"split": "dev", "first": 0, "seeds": 200, "pool": "calibration", "max_candidates": 3, "max_delta": 0.0}
            out, _ = _fake_run(tmp, [(1, None)], cfg={"rollout": {"workers": 4}, "screen": screen})
            with self.assertRaises(SystemExit):
                check(out, workers=0)


real_reading = playcheck.reading
SHORT = {"map_size": 21, "max_ticks": 300, "lives": 3}


def _short(plan, name, start, cand, out, tag, workers=0, match=None):
    return real_reading(plan, name, start, cand, out, tag, workers, SHORT)


def _small_corpus(tmp, n=6):
    """The ``n`` shortest official matches of the 08 HKT corpus, as a trace directory."""
    src = os.path.join(CORPUS, "training")
    files = sorted(os.listdir(src), key=lambda name: (os.path.getsize(os.path.join(src, name)), name))[:n]
    data = os.path.join(tmp, "data")
    os.makedirs(os.path.join(data, "training"))
    os.makedirs(os.path.join(data, "jobs"))
    for name in files:
        shutil.copyfile(os.path.join(src, name), os.path.join(data, "training", name))
        job = name.replace("_training.jsonl", ".json")
        shutil.copyfile(os.path.join(CORPUS, "jobs", job), os.path.join(data, "jobs", job))
    return data


def _standin_cfg(weights: str) -> dict:
    """The fine-tune config on the v12 window with a stand-in actor as the base."""
    with open(CONFIG) as f:
        cfg = json.load(f)
    cfg["code_hash"] = MAIN_CODE_HASH
    cfg["weights"] = weights
    cfg["weights_sha256"] = sha256_file(weights)
    cfg["update"] = {**cfg["update"], "epochs": 3, "minibatch": 256}
    cfg["check"] = SMOKE_CHECK
    return cfg


def _register(cfg: dict, mode: str) -> dict:
    """``LIVE_ACTORS`` with the stand-in as the actor that played the v12 window, in ``mode``."""
    return {cfg["code_hash"]: {"version": 12, "weights_sha256": cfg["weights_sha256"], "trained_decisions": cfg["base_trained_decisions"],
                               "loadout": "boost", "mode": mode}}  # fmt: skip


class EndToEnd(unittest.TestCase):
    """``run`` on six real official matches with a stand-in actor; the league weights are not in git.

    The stand-in did not play these traces, so it is registered as a sampled export: that is the
    one case in which the trainer updates."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.data = _small_corpus(cls.tmp)
        cls.weights = weights_file(cls.tmp, 7, "standin.bin")
        cfg = _standin_cfg(cls.weights)
        cls.cfg = cfg
        cls.out = os.path.join(cls.tmp, "run")
        with mock.patch.dict(os.environ, {"TANK_FINETUNE_WORKERS": "0"}), mock.patch.dict(LIVE_ACTORS, _register(cfg, "sample")):
            cls.report = run(cfg, cls.weights, cls.data, cls.out, check_now=False)
        cls.latest_after_run = os.path.exists(os.path.join(cls.out, "weights", "latest.bin"))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_the_report_counts_every_said_decision(self):
        r = self.report
        self.assertEqual(r["objective"], "advantage")
        self.assertEqual(r["matches"], 6)
        self.assertEqual((r["train_matches"], r["holdout_matches"]), (5, 1))
        self.assertEqual(r["rejected_board"], [])
        self.assertEqual(r["dropped_zero_weight_train"], 0)
        by_place = r["advantage"]["train_by_place"]
        self.assertEqual(sum(v["rows"] for v in by_place.values()), r["finetune_rows"] + r["dropped_unsaid_train"])
        self.assertEqual(r["zero_weight_rows_in_update"] > 0, "4" in by_place)
        self.assertEqual(r["selection_score"], "holdout_gain")
        self.assertIsNone(r["latest_weights_sha256"])
        self.assertIsNone(r["confirm"])
        self.assertNotIn("code_hash", r)
        self.assertEqual(r["trace_code_hash"], MAIN_CODE_HASH)
        self.assertFalse(self.latest_after_run)
        with open(os.path.join(self.out, "log.jsonl")) as f:
            self.assertEqual(len(f.readlines()), r["epochs"])

    def test_a_sampled_export_is_audited_then_trained(self):
        r = self.report
        self.assertTrue(r["identification"]["identified"])
        self.assertEqual(r["trace_actor"]["mode"], "sample")
        # every said row of the update and the holdout is audited; a stand-in does not reproduce the logged play
        self.assertEqual(r["audit"]["rows"], r["finetune_rows"] + r["holdout_rows"])
        self.assertLess(r["audit"]["agree_all"], 0.999)
        self.assertEqual(r["audit"]["disagree_rows"], round(r["audit"]["rows"] * (1 - r["audit"]["agree_all"])))
        self.assertEqual(r["live_place"]["matches"], 6)
        self.assertEqual(r["base_trained_decisions"], self.cfg["base_trained_decisions"])

    def test_the_best_held_out_epoch_is_written_and_checked(self):
        r = self.report
        self.assertEqual(r["verdict"], "check_pending" if r["candidates"] else "keep_league")
        self.assertTrue(r["candidates"], "the stand-in run is expected to leave a candidate to check")
        (c,) = r["candidates"]
        self.assertEqual(c["epoch"], r["best_epoch"])
        self.assertGreater(c["holdout_gain"], 0)
        self.assertEqual(sha256_file(os.path.join(self.out, c["file"])), c["sha256"])
        with mock.patch.dict(os.environ, {"TANK_FINETUNE_WORKERS": "0"}), mock.patch.object(playcheck, "reading", side_effect=_short):
            done = check(self.out)
        self.assertIn(done["verdict"], ("candidate", "keep_league"))
        self.assertEqual(done["verdict"] == "candidate", done["check"]["decision"] == "pass")
        h = done["check"]["readings"]["head_to_head"]
        self.assertEqual(done["check"]["decision"] == "pass", h["delta"] + 1.645 * h["se"] < 0 and done["check"]["readings"]["pool"]["lb"] <= 0)
        latest = os.path.join(self.out, "weights", "latest.bin")
        self.assertEqual(os.path.exists(latest), done["verdict"] == "candidate")
        with self.assertRaises(SystemExit):
            assert_fresh(self.out)

    def test_the_signal_report_covers_the_same_decisions(self):
        rep = signal_report(self.data, MAIN_CODE_HASH)
        self.assertEqual(rep["matches"], 6)
        self.assertEqual(sorted(rep["by_lambda"]), ["0.98", "1.0"])
        for block in rep["by_lambda"].values():
            self.assertEqual(sum(v["rows"] for v in block["by_place"].values()), rep["rows"])


class ArgmaxAudit(unittest.TestCase):
    """``run`` on traces of an argmax export: refused when the base did not play them, else audited with no update."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.data = _small_corpus(cls.tmp, n=3)
        cls.weights = weights_file(cls.tmp, 9, "standin.bin")
        cls.cfg = _standin_cfg(cls.weights)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _run(self, name: str, **patches):
        out = os.path.join(self.tmp, name)
        with mock.patch.dict(os.environ, {"TANK_FINETUNE_WORKERS": "0"}), mock.patch.dict(LIVE_ACTORS, _register(self.cfg, "argmax")):
            if patches:
                with mock.patch.multiple(finetune, **patches):
                    return out, run(self.cfg, self.weights, self.data, out, check_now=False)
            return out, run(self.cfg, self.weights, self.data, out, check_now=False)

    def test_weights_that_did_not_play_the_traces_are_refused(self):
        with self.assertRaises(SystemExit) as ctx:
            self._run("refused")
        self.assertIn("were not played by these weights", str(ctx.exception))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "refused", "finetune.json")))

    def test_the_traces_of_the_base_are_audited_and_not_trained(self):
        real = finetune.provenance

        def reproduced(base, labeled, device, **kw):
            audit = real(base, labeled, device, **kw)
            return {**audit, "agree_all": 1.0, "disagree_rows": 0, "first_disagreements": []}

        with mock.patch.object(finetune, "train_loop", side_effect=AssertionError("argmax traces must not be trained on")):
            out, report = self._run("audit", provenance=mock.Mock(side_effect=reproduced))
        self.assertEqual(report["verdict"], "unidentified")
        self.assertFalse(report["identification"]["identified"])
        self.assertEqual(report["identification"]["doc"], "docs/tank/V10_FINETUNE_PARADIGM.md")
        self.assertEqual((report["audit"]["matches"], report["audit"]["agree_all"]), (3, 1.0))
        self.assertGreater(report["audit"]["rows"], 0)
        self.assertEqual(report["trace_actor"]["mode"], "argmax")
        self.assertEqual((report["finetune_rows"], report["candidates"]), (0, []))
        self.assertEqual(report["trained_decisions"], self.cfg["base_trained_decisions"])
        self.assertIsNone(report["latest_weights_sha256"])
        self.assertIsNone(report["confirm"])
        self.assertEqual(report["live_place"]["matches"], 3)
        with open(os.path.join(out, "finetune.json")) as f:
            self.assertEqual(json.load(f)["verdict"], "unidentified")
        with open(os.path.join(out, "run.json")) as f:
            self.assertIsNone(json.load(f)["latest_weights_sha256"])
        self.assertFalse(os.path.exists(os.path.join(out, "weights")))
        with self.assertRaises(SystemExit):
            assert_fresh(out)


if __name__ == "__main__":
    unittest.main()
