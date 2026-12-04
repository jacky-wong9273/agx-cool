"""Official-trace fine-tune tests: the loader (attribution, integrity, replay
re-simulation, phase isolation, leak guard), action labels with the free-check
fold ban, behavior identification, the dataset, and the trace_ft entrypoints.

The matches are `trace_fixture` files (synthetic, never official data). Nothing
here runs a real fine-tune: `train` runs only as its one-update CPU dry run.

    python3 -m unittest poker.train.test_traces       # about 10 seconds

With POKER_TRACE_DIR set to an official corpus folder (manifest.json, jobs/,
training/, replay/), `RealTraceTest` also re-simulates up to two official jobs
from it and checks own-view parity.
"""

from __future__ import annotations

import contextlib
import copy
import io
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path

import numpy as np
import torch

from poker.train import actions as act
from poker.train import export_rnn
from poker.train import trace_data as td
from poker.train import trace_fixture as fx
from poker.train import trace_ft
from poker.train import traces as tr
from poker.train.config import TRACE_FT_FIELDS, preset
from poker.train.features_rnn import EncoderRNN
from poker.train.model import build_model
from poker.train.model_rnn import batch_to_tensors_rnn
from poker.train.official import HANDS_PER_ROTATION
from poker.train.ppo import RNN_NET_INPUTS
from poker.train.train import main as train_main

FRACTIONS = act.DEFAULT_RAISE_FRACTIONS
QUIET = {"log": lambda *args: None}


def _quiet(fn, *args, **kwargs):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*args, **kwargs)


class Fixtures:
    """One temporary corpus shared by every test class."""

    root: Path | None = None

    @classmethod
    def get(cls) -> Path:
        if cls.root is None:
            cls.root = Path(tempfile.mkdtemp(prefix="trace_ft_test_"))
            fx.write_random_checkpoint(cls.root / "init.pt", 7)
            fx.write_random_checkpoint(cls.root / "other.pt", 8)
            cls.v2 = fx.write_match(cls.root / "corpus", cls.root / "init.pt", seed=1, hands=45, participant=3,
                                    schema="v2")
            cls.v3 = fx.write_match(cls.root / "corpus", cls.root / "init.pt", seed=2, hands=42, participant=5,
                                    schema="v3")
            cls.greedy = fx.write_match(cls.root / "greedy", cls.root / "init.pt", seed=3, hands=41, participant=1,
                                        schema="v3", policy="greedy")
        return cls.root


def tearDownModule():
    if Fixtures.root is not None:
        shutil.rmtree(Fixtures.root, ignore_errors=True)


def _files(written: dict) -> tr.JobFiles:
    return tr.JobFiles(job_id=written["job_id"], job=written["job"], training=written["training"],
                       replay=written["replay"])


def _match(written: dict, **kwargs) -> tr.Match:
    return tr.load_match(_files(written), competition=None, allow_synthetic=True, **kwargs)


class AttributionTest(unittest.TestCase):
    def setUp(self):
        self.root = Fixtures.get()

    def test_v2_attribution_ignores_display_name_seat_zero_and_order(self):
        match = _match(Fixtures.v2)
        self.assertEqual(match.participant, 3)
        names = {p["display_name"]: p["seat"] for p in match.job["participants"]}
        self.assertNotEqual(names[fx.DECOY_NAME], match.participant)
        self.assertNotEqual(match.participant, 0)
        chairs = {d.observation["seat"] for d in match.export.decisions}
        self.assertGreater(len(chairs), 1, "our chair moves between phases")
        for decision in match.export.decisions:
            self.assertEqual((decision.seat, decision.observation["player"], decision.observation["me"]["player"]),
                             (3, 3, 3))

    def test_v3_attribution_from_top_level_seat(self):
        match = _match(Fixtures.v3)
        self.assertEqual(match.participant, 5)
        self.assertIsNone(match.source_hash)
        self.assertEqual(match.export.schema, tr.TRAINING_SCHEMAS[1])

    def test_sources_that_disagree_are_refused(self):
        folder = Path(tempfile.mkdtemp(dir=self.root))
        job = json.loads(Path(Fixtures.v2["job"]).read_text())
        for participant in job["participants"]:
            participant["is_mine"] = participant["display_name"] == fx.DECOY_NAME
        path = folder / Path(Fixtures.v2["job"]).name
        path.write_text(json.dumps(job))
        files = tr.JobFiles(job_id=Fixtures.v2["job_id"], job=path, training=Fixtures.v2["training"],
                            replay=Fixtures.v2["replay"])
        with self.assertRaisesRegex(tr.TraceError, "attribution sources disagree"):
            tr.load_match(files, competition=None, allow_synthetic=True)


class IntegrityTest(unittest.TestCase):
    def setUp(self):
        self.root = Fixtures.get()

    def test_synthetic_files_are_refused_by_default(self):
        with self.assertRaisesRegex(tr.TraceError, "synthetic"):
            tr.load_export(Fixtures.v2["training"])
        with self.assertRaisesRegex(tr.TraceError, "synthetic"):
            tr.load_job(Fixtures.v2["job"], competition=None)
        with self.assertRaisesRegex(tr.TraceError, "synthetic"):
            tr.load_replay(Fixtures.v2["replay"])

    def test_competition_filter(self):
        with self.assertRaisesRegex(tr.TraceError, "competition"):
            tr.load_job(Fixtures.v2["job"], allow_synthetic=True)

    def test_tampered_decision_row_breaks_the_trailer(self):
        lines = Path(Fixtures.v2["training"]).read_text().splitlines()
        lines[1] = lines[1].replace('"step":1,', '"step":7,', 1)
        path = Path(tempfile.mkdtemp(dir=self.root)) / Path(Fixtures.v2["training"]).name
        path.write_text("\n".join(lines) + "\n")
        with self.assertRaisesRegex(tr.TraceError, "sha256"):
            tr.load_export(path, allow_synthetic=True)

    def test_manifest_digest_is_enforced(self):
        corpus = Path(tempfile.mkdtemp(dir=self.root)) / "corpus"
        shutil.copytree(self.root / "corpus", corpus)
        job = corpus / "jobs" / Path(Fixtures.v2["job"]).name
        job.write_text(job.read_text() + " ")
        files = [item for item in tr.discover([corpus]) if item.job_id == Fixtures.v2["job_id"]][0]
        with self.assertRaisesRegex(tr.TraceError, "manifest"):
            tr.load_match(files, competition=None, allow_synthetic=True, manifest=tr.manifest_index([corpus]))

    def test_excluded_subtrees_are_skipped(self):
        corpus = Path(tempfile.mkdtemp(dir=self.root)) / "corpus"
        shutil.copytree(self.root / "corpus", corpus)
        hidden = corpus / "excluded" / "unknown"
        hidden.mkdir(parents=True)
        shutil.copytree(self.root / "greedy" / "training", hidden / "training")
        ids = {item.job_id for item in tr.discover([corpus])}
        self.assertNotIn(Fixtures.greedy["job_id"], ids)
        self.assertIn(Fixtures.greedy["job_id"], {item.job_id for item in tr.discover([corpus], include_excluded=True)})


class ReplayTest(unittest.TestCase):
    def setUp(self):
        Fixtures.get()
        self.match = _match(Fixtures.v2)
        self.hands = list(tr.replay_hands(self.match.replay, rules=fx.RULES_STRING))

    def test_every_hand_re_simulates_and_own_views_match(self):
        self.assertEqual(len(self.hands), 45)
        pairs, problems = tr.pair_own_decisions(self.match, self.hands)
        self.assertEqual(problems, [])
        self.assertEqual(len(pairs), len(self.match.export.decisions))

    def test_recent_never_crosses_a_phase(self):
        boundary = 0
        for hand in self.hands:
            first = hand.rotation * HANDS_PER_ROTATION + 1
            for item in hand.acts:
                seen = [entry["hand"] for entry in item.view["recent"]]
                self.assertTrue(all(first <= h < hand.hand for h in seen), (hand.hand, seen))
                if hand.hand == HANDS_PER_ROTATION + 1:
                    self.assertEqual(seen, [])
                    boundary += 1
        self.assertGreater(boundary, 0)

    def test_fold_outs_publish_no_board(self):
        folded = [hand for hand in self.hands if hand.result["status"] != "showdown"]
        self.assertTrue(folded)
        for hand in folded:
            self.assertEqual(hand.summary["board"], [])

    def test_leak_guard(self):
        hand = self.hands[0]
        item = hand.acts[0]
        holes = json.loads(json.dumps(self.match.replay.events[hand.event]["holes"]))
        tr._leak_guard(item.view, holes, item.chair, "ok")
        other = (item.chair + 1) % tr.SEATS
        leaked = copy.deepcopy(item.view)
        leaked["board"] = [holes[other][0]]
        with self.assertRaisesRegex(tr.TraceError, "hole card"):
            tr._leak_guard(leaked, holes, item.chair, "leak")


class LabelTest(unittest.TestCase):
    def setUp(self):
        Fixtures.get()
        match = _match(Fixtures.v2)
        self.views = [item.view for hand in tr.replay_hands(match.replay, rules=fx.RULES_STRING) for item in hand.acts]

    def test_fold_on_a_free_check_has_no_label_and_is_masked(self):
        free = [view for view in self.views if "check" in view["legal"]]
        self.assertTrue(free)
        encoder = EncoderRNN(FRACTIONS, 8, ban_free_fold=True)
        for view in free[:20]:
            self.assertEqual(td.own_label(view, {"type": "fold"}, FRACTIONS, True),
                             (None, "fold when checking is free"))
            self.assertFalse(act.legal_mask(view, FRACTIONS, True)[act.FOLD])
            self.assertFalse(encoder.encode_batch([view])["legal"][0][act.FOLD])

    def test_off_target_raise_has_no_label(self):
        for view in self.views:
            if not view["canRaise"]:
                continue
            targets = act.raise_targets(view, FRACTIONS)
            odd = next((to for to in range(view["minRaiseTo"], view["maxRaiseTo"]) if to not in targets), None)
            if odd is None:
                continue
            kind = "raise" if "raise" in view["legal"] else "bet"
            index, reason = td.own_label(view, {"type": kind, "to": odd}, FRACTIONS, True)
            self.assertIsNone(index)
            self.assertIn("not one of the targets", reason)
            return
        self.fail("no raisable view")

    def test_label_inverts_decode(self):
        checked = 0
        for view in self.views[:60]:
            mask = act.legal_mask(view, FRACTIONS, True)
            for index in np.flatnonzero(mask):
                label, reason = td.own_label(view, act.decode(int(index), view, FRACTIONS), FRACTIONS, True)
                self.assertEqual(label, int(index), reason)
                checked += 1
        self.assertGreater(checked, 100)


class DatasetTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Fixtures.get()
        cls.data = root / "data"
        if not (cls.data / "dataset.json").is_file():
            td.build_dataset([root / "corpus"], cls.data, root / "init.pt", competition=None, allow_synthetic=True,
                             require_manifest=True, **QUIET)
        cls.manifest, cls.own, cls.field = td.load_dataset(cls.data)
        cls.rows = [json.loads(line) for line in (cls.data / "rows.jsonl").read_text().splitlines()]

    def test_behavior_identification(self):
        verdicts = {job["job_id"]: job["behavior"] for job in self.manifest["jobs"]}
        v2, v3 = verdicts[Fixtures.v2["job_id"]], verdicts[Fixtures.v3["job_id"]]
        self.assertEqual((v2["behavior"], v2["variant"], v2["by"]), ("init.pt", "sample/int8", "source_hash"))
        self.assertEqual((v3["behavior"], v3["variant"], v3["by"]), ("init.pt", "sample/int8", "likelihood"))
        self.assertTrue(self.manifest["synthetic"])
        self.assertEqual(self.manifest["encoder"]["ban_free_fold"], True)

    def test_greedy_and_ambiguous_behaviors_are_refused(self):
        root = Fixtures.get()
        out = Path(tempfile.mkdtemp(dir=root))
        greedy = td.build_dataset([root / "greedy"], out / "g", root / "init.pt", competition=None,
                                  allow_synthetic=True, **QUIET)
        self.assertIsNone(greedy["jobs"][0]["behavior"]["behavior"])
        self.assertEqual(greedy["counts"]["own_usable"], 0)
        both = td.build_dataset([root / "corpus"], out / "b", root / "init.pt", behaviors=[root / "other.pt"],
                                competition=None, allow_synthetic=True, **QUIET)
        verdicts = {job["job_id"]: job["behavior"] for job in both["jobs"]}
        self.assertEqual(verdicts[Fixtures.v2["job_id"]]["by"], "source_hash")
        self.assertIn("ambiguous", verdicts[Fixtures.v3["job_id"]]["reason"])

    def test_usable_rows_are_whole_seat_hands(self):
        usable, episode = self.own["usable"], self.own["episode"]
        for ep in np.unique(episode):
            self.assertEqual(len(set(usable[episode == ep].tolist())), 1)
        self.assertEqual(int(self.own["last"].sum()), len(np.unique(episode)))
        self.assertTrue(np.isfinite(self.own["logp"][usable]).all())
        self.assertGreater(int(usable.sum()), 100)

    def test_free_checks_are_masked_in_the_arrays(self):
        own_rows = [row for row in self.rows if row["role"] == "own"]
        checks = [row["row"] for row in own_rows if row["applied"]["type"] == "check"]
        self.assertTrue(checks)
        self.assertFalse(self.own["legal"][checks, act.FOLD].any())

    def test_rows_cite_their_records(self):
        training = {Fixtures.v2["job_id"]: Path(Fixtures.v2["training"]), Fixtures.v3["job_id"]: Path(Fixtures.v3["training"])}
        for row in [row for row in self.rows if row["role"] == "own"][:40]:
            name, line = row["record"].rsplit(":", 1)
            self.assertEqual(name, f"training/{training[row['job']].name}")
            record = json.loads(training[row["job"]].read_text().splitlines()[int(line) - 1])
            self.assertEqual(record["observation"]["hand"], row["hand"])
            self.assertTrue(row["event"].endswith("]") and ":$.streams.public_events[" in row["event"])
        field_rows = [row for row in self.rows if row["role"] == "field"]
        self.assertEqual(len(field_rows), self.field["action"].shape[0])

    def test_tampered_arrays_are_refused(self):
        copy_dir = Path(tempfile.mkdtemp(dir=Fixtures.get())) / "data"
        shutil.copytree(self.data, copy_dir)
        with (copy_dir / "own.npz").open("ab") as handle:
            handle.write(b"\0")
        with self.assertRaisesRegex(ValueError, "sha256"):
            td.load_dataset(copy_dir)


class TrainerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        DatasetTest.setUpClass()
        cls.root = Fixtures.get()
        cls.data = DatasetTest.data

    def test_fine_tune_config_keeps_the_init_shape(self):
        source = export_rnn.load_source(self.root / "init.pt")
        cfg = trace_ft.fine_tune_config(source.cfg, lr=1e-5)
        self.assertEqual(cfg.preset, "rnn-trace-ft")
        self.assertEqual(cfg.lr, 1e-5)
        for name in ("arch", "width", "blocks", "raise_fractions", "mc_samples", "ban_free_fold", "reward_mode",
                     "reward_scale", "fold_reward", "street_lambda", "street_adv_norm", "blinds"):
            self.assertEqual(getattr(cfg, name), getattr(source.cfg, name), name)
        self.assertEqual((cfg.distill_start, cfg.teacher_share_start, cfg.teacher_sha256), (0.0, 0.0, ""))
        with self.assertRaises(ValueError):
            trace_ft.fine_tune_config(source.cfg, width=512)
        self.assertNotIn("width", TRACE_FT_FIELDS)

    def test_job_split_is_by_job_and_deterministic(self):
        ids = [f"{i:08d}-0000-0000-0000-000000000000" for i in range(8)]
        train, held = trace_ft.split_jobs(ids, 0.25)
        self.assertEqual((len(train), len(held)), (6, 2))
        self.assertFalse(set(train) & set(held))
        self.assertEqual(trace_ft.split_jobs(list(reversed(ids)), 0.25)[1],
                         sorted(len(ids) - 1 - i for i in held))
        self.assertEqual(trace_ft.split_jobs(ids[:1], 0.25), ([0], []))

    def test_critic_warmup_leaves_the_policy_unchanged(self):
        source = export_rnn.load_source(self.root / "init.pt")
        _, own, _ = td.load_dataset(self.data)
        data = {key: value[own["usable"]][:120] for key, value in own.items()}
        data = trace_ft._limit_rows(data, 100)
        model = build_model(source.model_config)
        model.load_state_dict(source.weights)
        before = {name: tensor.clone() for name, tensor in model.state_dict().items()}
        with torch.no_grad():
            logits_before, _ = model(**batch_to_tensors_rnn({key: data[key] for key in RNN_NET_INPUTS}))
        cfg = trace_ft.fine_tune_config(source.cfg, minibatch=64, epochs=1)
        trace_ft.warm_critic(model, data, cfg, torch.device("cpu"), 2, torch.Generator().manual_seed(0))
        with torch.no_grad():
            logits_after, _ = model(**batch_to_tensors_rnn({key: data[key] for key in RNN_NET_INPUTS}))
        self.assertTrue(torch.equal(logits_before, logits_after))
        after = model.state_dict()
        changed = [name for name in before if not torch.equal(before[name], after[name])]
        self.assertTrue(changed)
        self.assertTrue(all(name.startswith("value_heads.") for name in changed), changed)
        self.assertTrue(all(param.requires_grad for param in model.parameters()))

    def test_dry_run_trains_and_exports_through_export_rnn(self):
        out = Path(tempfile.mkdtemp(dir=self.root)) / "run"
        report = trace_ft.train(self.data, self.root / "init.pt", out, expect_init="any", dry_run=True, **QUIET)
        self.assertTrue(report["plan"]["dry_run"] and report["plan"]["synthetic"])
        self.assertIn("not an official result", report["caveat"])
        for name in ("best.pt", "final.pt", "train.jsonl", "final_report.json", "config.json"):
            self.assertTrue((out / name).is_file(), name)
        init = export_rnn.load_source(self.root / "init.pt")
        tuned = export_rnn.load_source(out / "final.pt")
        self.assertEqual(tuned.provenance["parameters"], init.provenance["parameters"])
        self.assertEqual(tuned.provenance["trace_ft"]["init_weights_sha256"], init.provenance["weights_sha256"])
        self.assertEqual(tuned.cfg.preset, "rnn-trace-ft")
        text = export_rnn.render(tuned, "sample", "int8").text
        header = text.split("END */")[0]
        self.assertIn("Not a tip", header)
        self.assertIn("SYNTHETIC trace_fixture matches", header)
        self.assertIn("rnn-trace-ft, dry run", header)
        self.assertNotIn("rnn-trace-ft", export_rnn.render(init, "sample", "int8").text.split("END */")[0])
        with self.assertRaises(SystemExit):
            trace_ft.train(self.data, self.root / "init.pt", out, expect_init="any", dry_run=True, **QUIET)

    def test_guards(self):
        out = Path(tempfile.mkdtemp(dir=self.root)) / "never"
        with self.assertRaisesRegex(SystemExit, "631283ea"):
            trace_ft.train(self.data, self.root / "init.pt", out, dry_run=True, **QUIET)
        with self.assertRaisesRegex(SystemExit, "built for init"):
            trace_ft.train(self.data, self.root / "other.pt", out, expect_init="any", dry_run=True, **QUIET)
        with self.assertRaisesRegex(SystemExit, "init checkpoint's directory"):
            trace_ft.train(self.data, self.root / "init.pt", self.root, expect_init="any", dry_run=True, **QUIET)
        with self.assertRaisesRegex(SystemExit, "trace_ft"):
            train_main(["--preset", "rnn-trace-ft", "--run-dir", str(out), "--dry-run"])
        self.assertFalse(out.exists())
        self.assertEqual(trace_ft.LIVE_V12_WEIGHTS[:8], "631283ea")
        self.assertEqual(preset("rnn-trace-ft").ban_free_fold, True)

    def test_cli_fixture_build_train(self):
        out = Path(tempfile.mkdtemp(dir=self.root))
        _quiet(trace_ft.main, ["fixture", "--out", str(out / "fx"), "--matches", "2", "--hands", "41"])
        _quiet(trace_ft.main, ["build", "--traces", str(out / "fx" / "traces"), "--init", str(out / "fx" / "random_init.pt"),
                               "--out", str(out / "data"), "--dry-run", "--competition", "any", "--allow-synthetic"])
        self.assertFalse((out / "data").exists())
        _quiet(trace_ft.main, ["build", "--traces", str(out / "fx" / "traces"), "--init", str(out / "fx" / "random_init.pt"),
                               "--out", str(out / "data"), "--competition", "any", "--allow-synthetic",
                               "--require-manifest"])
        report = _quiet(trace_ft.main, ["train", "--data", str(out / "data"), "--init",
                                        str(out / "fx" / "random_init.pt"), "--out", str(out / "run"),
                                        "--expect-init-sha256", "any", "--dry-run"])
        self.assertEqual(report["updates_kept"], 1)
        with self.assertRaises(SystemExit):
            _quiet(trace_ft.main, ["build", "--traces", str(out / "fx" / "traces"), "--init",
                                   str(out / "fx" / "random_init.pt"), "--out", str(out / "x"), "--competition", "bad"])


@unittest.skipUnless(os.environ.get("POKER_TRACE_DIR"), "set POKER_TRACE_DIR to an official corpus folder")
class RealTraceTest(unittest.TestCase):
    def test_official_jobs_re_simulate_with_own_view_parity(self):
        corpus = Path(os.environ["POKER_TRACE_DIR"])
        manifest = tr.manifest_index([corpus])
        jobs = [item for item in tr.discover([corpus]) if item.replay and item.training][:2]
        self.assertTrue(jobs, f"no job with a training export and a replay under {corpus}")
        for files in jobs:
            match = tr.load_match(files, competition=None, manifest=manifest)
            self.assertFalse(match.synthetic)
            hands = list(tr.replay_hands(match.replay, rules=match.export.decisions[0].observation["rules"]))
            pairs, problems = tr.pair_own_decisions(match, hands)
            self.assertEqual(problems, [], files.job_id)
            self.assertEqual(len(pairs), len(match.export.decisions))


if __name__ == "__main__":
    unittest.main()
