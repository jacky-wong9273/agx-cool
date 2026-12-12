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
import hashlib
import io
import json
import os
import random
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
from poker.train.features_rnn import MIN_RAISE_COLUMNS, EncoderRNN
from poker.train.model import build_model
from poker.train.model_rnn import batch_to_tensors_rnn
from poker.train.official import HANDS_PER_ROTATION, OFFICIAL_BLINDS, official_action_types, official_view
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


def _write_scripted_official_match(folder: Path, ckpt: Path, *, auto_pure_shove: bool = False) -> tr.JobFiles:
    """Write a two-hand match whose training observations use literal official `canRaise`/`legal` values
    (never calling `traces.normalize_legal`), exercising unopened postflop bets, BB option, cover-calls,
    and pure-shove spots (`max < full_min`, `max == full_min`, and unopened `toCall == 0`)."""
    from poker.sim.cards import card_str
    from poker.sim.holdem import Hand

    source = export_rnn.load_source(ckpt)
    code_sha = hashlib.sha256(export_rnn.render(source, "sample", "int8").text.encode("utf-8")).hexdigest()
    job_id = "11111111-2222-3333-4444-555555555555" if not auto_pure_shove else "11111111-2222-3333-4444-666666666666"
    participant = 3
    seating = [2, 4, 0, 3, 1, 5]  # chair 3 holds our participant 3
    events: list[dict] = []
    rows: list[dict] = []
    net = [0] * tr.SEATS
    recent: list[dict] = []
    step = 0

    # Each scripted step for our chair 3 carries the literal official (canRaise, legal) the platform sends.
    scripts = [
        # Hand 1 (button 0, SB=1, BB=2, our chair=3 UTG):
        # preflop UTG 2.5x open to 725 -> BB calls; flop BB checks, we bet 2250 (requested as 'raise');
        # turn BB bets 5000 (our stack 7025 < full_min 10000: pure shove), we call;
        # river BB shoves 2025 (our stack 2025 == toCall: cover call), we call.
        (0, [
            (3, {"type": "raise", "to": 725}, {"type": "raise", "to": 725}, False,
             True, ["fold", "call", "raise", "allin"]),
            (4, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (5, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (0, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (1, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (2, {"type": "call"}, {"type": "call"}, False, None, None),
            (2, {"type": "check"}, {"type": "check"}, False, None, None),
            (3, {"type": "raise", "to": 2250}, {"type": "bet", "to": 2250}, False,
             True, ["check", "raise", "allin"]),
            (2, {"type": "call"}, {"type": "call"}, False, None, None),
            (2, {"type": "bet", "to": 5000}, {"type": "bet", "to": 5000}, False, None, None),
            (3, {"type": "raise", "to": 7024} if auto_pure_shove else {"type": "call"},
             {"type": "allin"} if auto_pure_shove else {"type": "call"},
             auto_pure_shove,
             True, ["fold", "call", "raise", "allin"]),
            *([(2, {"type": "call"}, {"type": "call"}, False, None, None)] if auto_pure_shove else [
                (2, {"type": "allin"}, {"type": "allin"}, False, None, None),
                (3, {"type": "call"}, {"type": "call"}, False,
                 False, ["fold", "call", "allin"]),
            ]),
        ]),
        # Hand 2 (button 1, SB=2, BB=3 ours):
        # preflop folds to SB complete, BB option checks;
        # flop SB bets 4950 (our stack 9900 == full_min 9900: exact-min pure shove), we call;
        # turn SB bets 4900 (our stack 4950: pure shove), we call -> 50 left;
        # river SB checks, we face toCall=0 with stack=min=max=50 (unopened pure shove) and jam.
        (1, [
            (4, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (5, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (0, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (1, {"type": "fold"}, {"type": "fold"}, False, None, None),
            (2, {"type": "call"}, {"type": "call"}, False, None, None),
            (3, {"type": "check"}, {"type": "check"}, False,
             True, ["check", "raise", "allin"]),
            (2, {"type": "bet", "to": 4950}, {"type": "bet", "to": 4950}, False, None, None),
            (3, {"type": "call"}, {"type": "call"}, False,
             True, ["fold", "call", "raise", "allin"]),
            (2, {"type": "bet", "to": 4900}, {"type": "bet", "to": 4900}, False, None, None),
            (3, {"type": "call"}, {"type": "call"}, False,
             True, ["fold", "call", "raise", "allin"]),
            (2, {"type": "check"}, {"type": "check"}, False, None, None),
            (3, {"type": "allin"}, {"type": "allin"}, False,
             True, ["check", "raise", "allin"]),
            (2, {"type": "call"}, {"type": "call"}, False, None, None),
        ]),
    ]

    def emit(kind: str, hand: int, rotation_hand: int, **fields) -> None:
        events.append({"event": kind, "i": len(events), "hand": hand, "rotation": 0,
                       "rotation_hand": rotation_hand, "source_tick": 1000 * len(events),
                       "t": {"numerator": 1000 * len(events), "denominator": 24000}, **fields})

    emit("rotation_start", 1, 0, A=list(seating), button=0)
    for hand_number, (button, plan) in enumerate(scripts, start=1):
        deck = [card_str((hand_number * 7 + c) % 52) for c in range(52)]
        table = Hand(tr.SEATS, button, random.Random(0), starting_stacks=[tr.STARTING_STACK] * tr.SEATS,
                     deck=deck, blinds=OFFICIAL_BLINDS)
        holes = [deck[2 * c:2 * c + 2] for c in range(tr.SEATS)]
        emit("hand_start", hand_number, hand_number, A=list(seating), button=button,
             start_stacks=[tr.STARTING_STACK] * tr.SEATS, holes=holes, net_before=list(net),
             forfeited=[False] * tr.SEATS)
        emit("blind", hand_number, hand_number, blind="small", seat=table.sb_seat, amount=OFFICIAL_BLINDS[0])
        emit("blind", hand_number, hand_number, blind="big", seat=table.bb_seat, amount=OFFICIAL_BLINDS[1])
        emit("deal", hand_number, hand_number, street="preflop", cards=[])
        ctx = fx._Phase(seating, hand_number, 0, hand_number, recent)
        board_seen = 0
        for chair, requested, sim_act, auto, off_can_raise, off_legal in plan:
            assert table.to_act == chair, (hand_number, table.to_act, chair)
            obs = table.observation(chair)
            raw_view = json.loads(json.dumps(official_view(obs, ctx)))
            raw_view["rules"] = fx.RULES_STRING
            before = table.invested[chair]
            table.act(chair, sim_act)
            logged = table.observation(chair)["actions"]
            kind = official_action_types(logged, OFFICIAL_BLINDS[1])[-1]
            to = logged[-1]["to"]
            all_in = table.stack[chair] == 0
            emit("act", hand_number, hand_number, seat=chair, player=seating[chair], street=obs["street"],
                 action=kind, amount=table.invested[chair] - before, to=to, all_in=all_in, auto=auto, forfeited=False)
            if seating[chair] == participant:
                step += 1
                raw_view["canRaise"] = off_can_raise
                raw_view["legal"] = list(off_legal)
                applied_kind = "raise" if kind == "bet" else kind
                applied = {"type": applied_kind, "auto": auto} if applied_kind in ("fold", "check") else \
                    {"type": applied_kind, "to": to, "auto": auto}
                rows.append({"seat": participant, "step": step, "observation": raw_view,
                             "action": requested, "applied_action": applied, "fault": False})
            if len(table.board) > board_seen:
                board_seen = len(table.board)
                emit("street", hand_number, hand_number, street={3: "flop", 4: "turn", 5: "river"}[board_seen],
                     board=[card_str(c) for c in table.board])
        assert table.done
        result = table.result()
        won, uncalled = fx._settlement(result)
        for chair, amount in uncalled:
            emit("uncalled", hand_number, hand_number, seat=chair, amount=amount)
        shown = []
        if result["status"] == "showdown":
            live = [row["seat"] for row in result["shown"]]
            runout = table.observation(0)["actions"][-1]["street"] != "river"
            if runout:
                emit("table", hand_number, hand_number, to_act=None,
                     tabled=[c in live for c in range(tr.SEATS)], pot=result["pot"])
            for chair in live:
                if runout or won[chair] > 0:
                    emit("show", hand_number, hand_number, player=seating[chair], cards=holes[chair])
                    shown.append(chair)
                else:
                    emit("muck", hand_number, hand_number, player=seating[chair])
        emit("award", hand_number, hand_number, awards=won)
        for chair in range(tr.SEATS):
            net[seating[chair]] += result["deltas"][chair]
        emit("hand_end", hand_number, hand_number,
             end_stacks=[tr.STARTING_STACK + d for d in result["deltas"]], net=list(net), awards=won,
             forfeited=[False] * tr.SEATS)
        final_board = [card_str(c) for c in table.board]
        recent = (recent + [{"hand": hand_number, "board": final_board if result["status"] == "showdown" else [],
                             "winners": [{"seat": c, "player": seating[c], "amount": won[c]}
                                         for c in range(tr.SEATS) if won[c] > 0],
                             "shown": [{"seat": c, "player": seating[c], "cards": holes[c],
                                        "rank": tr._rank(holes[c], final_board)} for c in shown]}])[-3:]
    ranks = [sorted(range(tr.SEATS), key=lambda p: -net[p]).index(p) for p in range(tr.SEATS)]
    events.append({"event": "match_end", "i": len(events), "hand": 2, "net": list(net), "ranks": ranks, "hands": 2})
    events.append({"event": "final", "i": len(events), "hand": 2, "net": list(net), "ranks": ranks, "hands": 2})

    meta = {"type": "metadata", "schema": tr.TRAINING_SCHEMAS[0], "complete": False, "job_id": job_id,
            "game_id": tr.GAME_ID, "rules_version": tr.RULES_VERSION,
            "participants": [{"seat": participant, "agent_id": "synthetic", "version_id": "synthetic",
                              "source_hash": code_sha, "team": participant, "role": 0}],
            "decision_encoding": "original-jsonl-bytes", "observation_semantics": "recorded_policy_input",
            "completion_record": "export_complete", "synthetic": fx.NOTE}
    lines = [json.dumps(row, separators=(",", ":")).encode("utf-8") for row in rows]
    outcome = {"type": "outcome", "net": net, "ranks": ranks, "hands": 2, "seating_id": "synthetic"}
    trailer = {"type": "export_complete", "complete": True, "rows": len(lines),
               "raw_bytes": sum(len(line) + 1 for line in lines),
               "sha256": hashlib.sha256(b"".join(line + b"\n" for line in lines)).hexdigest(),
               "seat_calls": {str(participant): len(lines)}}
    training = folder / "training" / f"{job_id}_training.jsonl"
    training.parent.mkdir(parents=True, exist_ok=True)
    training.write_bytes(b"".join(p + b"\n" for p in [
        json.dumps(meta, separators=(",", ":")).encode("utf-8"), *lines,
        json.dumps(outcome, separators=(",", ":")).encode("utf-8"),
        json.dumps(trailer, separators=(",", ":")).encode("utf-8"),
    ]))
    res_obj = {"net": net, "ranks": ranks, "hands": 2, "rotations": 6, "base_hands": HANDS_PER_ROTATION,
               "reason": "synthetic"}
    job_path = folder / "jobs" / f"{job_id}.json"
    job_path.parent.mkdir(parents=True, exist_ok=True)
    job_path.write_text(json.dumps({
        "id": job_id, "game_id": tr.GAME_ID, "competition_id": fx.FIXTURE_COMPETITION, "status": "succeeded",
        "participants": [{"seat": i, "team": i, "role": 0, "display_name": f"P{i}", "is_mine": i == participant,
                          "avatar_url": None} for i in range(tr.SEATS)],
        "training_seats": list(range(tr.SEATS)), "result": res_obj, "synthetic": fx.NOTE,
    }, indent=1) + "\n", encoding="utf-8")
    size, events_sha = tr.event_lines_digest(events)
    replay_path = folder / "replay" / f"{job_id}_replay.json"
    replay_path.parent.mkdir(parents=True, exist_ok=True)
    replay_path.write_text(json.dumps({
        "schema": tr.REPLAY_SCHEMA,
        "descriptor": {"schema": tr.REPLAY_DESCRIPTOR, "job_id": job_id, "game_id": tr.GAME_ID,
                       "rules_version": tr.RULES_VERSION, "participant_count": tr.SEATS, "result": res_obj,
                       "streams": {"public_static": {"chunks": 1, "rows": 1},
                                   "public_frames": {"chunks": 0, "rows": 0},
                                   "public_events": {"chunks": 1, "rows": len(events), "raw_bytes": size,
                                                     "sha256": events_sha}},
                       "complete": True, "simulation_version": fx.RULES_STRING},
        "streams": {"public_static": [{"type": "replay_metadata", "replay": {"game_id": tr.GAME_ID}}],
                    "public_frames": [], "public_events": events},
        "complete": True, "synthetic": fx.NOTE,
    }) + "\n", encoding="utf-8")
    return tr.JobFiles(job_id=job_id, job=job_path, training=training, replay=replay_path)


class OfficialVocabularyTest(unittest.TestCase):
    """Verify replay parity, labels, and encoding against literal official platform `canRaise`/`legal` values."""

    def setUp(self):
        self.root = Fixtures.get()

    def test_literal_official_legal_and_pure_shove_parity(self):
        folder = Path(tempfile.mkdtemp(dir=self.root))
        files = _write_scripted_official_match(folder, self.root / "init.pt")
        match = tr.load_match(files, competition=None, allow_synthetic=True)
        hands = list(tr.replay_hands(match.replay, rules=fx.RULES_STRING))
        pairs, problems = tr.pair_own_decisions(match, hands)
        self.assertEqual(problems, [])
        self.assertEqual(len(pairs), 8)
        for hand in hands:
            for item in hand.acts:
                self.assertNotIn("bet", item.view["legal"])
                self.assertEqual(item.legal_types, item.view["legal"])
        # Action history still uses "bet" for unopened street wagers.
        turn_obs = match.export.decisions[2].observation
        self.assertIn("bet", [entry["type"] for entry in turn_obs["actions"]])
        # Unopened postflop own request is {"type": "raise", "to": 2250} and maps to RAISE0 + 4 (1.5x pot).
        flop_obs = match.export.decisions[1].observation
        self.assertEqual(flop_obs["legal"], ["check", "raise", "allin"])
        self.assertEqual(td.own_label(flop_obs, {"type": "raise", "to": 2250}, FRACTIONS, True), (act.RAISE0 + 4, None))
        self.assertEqual(td.own_label(flop_obs, {"type": "bet", "to": 2250}, FRACTIONS, True),
                         (None, "bet where the policy submits raise"))
        # Pure-shove spots (both own and field) set canRaise True, unlock RAISE0, and keep min-raise scalars active.
        encoder = EncoderRNN(FRACTIONS, 8, ban_free_fold=True)
        pure_turn = pairs[2][0].view
        self.assertEqual((pure_turn["minRaiseTo"], pure_turn["maxRaiseTo"], pure_turn["canRaise"], pure_turn["legal"]),
                         (7025, 7025, True, ["fold", "call", "raise", "allin"]))
        encoded = encoder.encode_batch([pure_turn, pairs[2][1].observation])
        self.assertTrue(np.array_equal(encoded["legal"][0], encoded["legal"][1]))
        self.assertTrue(encoded["legal"][0, act.RAISE0] and encoded["legal"][0, act.allin_index(FRACTIONS)])
        self.assertFalse(encoded["legal"][0, act.RAISE0 + 1:act.allin_index(FRACTIONS)].any())
        self.assertTrue((encoded["scalars"][0, list(MIN_RAISE_COLUMNS)] != 0).all())
        # Field row at river unopened pure-shove (chair 2, stack=min=max=50, toCall=0) also gets official vocabulary.
        river_field_check = hands[1].acts[-3]
        self.assertEqual((river_field_check.chair, river_field_check.view["canRaise"], river_field_check.view["legal"]),
                         (2, True, ["check", "raise", "allin"]))
        river_field_jam = copy.deepcopy(river_field_check.view)
        self.assertEqual(td.field_label(river_field_jam, "bet", 50, True, FRACTIONS, True), act.allin_index(FRACTIONS))
        # Full dataset build accepts all 8 own decisions as usable.
        out = folder / "data"
        built = td.build_dataset([folder], out, self.root / "init.pt", competition=None, allow_synthetic=True, **QUIET)
        self.assertEqual((built["counts"]["jobs_ok"], built["counts"]["own_decisions"], built["counts"]["own_usable"]),
                         (1, 8, 8))

    def test_pure_shove_clamped_raise_is_in_support_and_auto_excluded(self):
        folder = Path(tempfile.mkdtemp(dir=self.root))
        files = _write_scripted_official_match(folder, self.root / "init.pt", auto_pure_shove=True)
        out = folder / "data"
        built = td.build_dataset([folder], out, self.root / "init.pt", competition=None, allow_synthetic=True, **QUIET)
        # Hand 1 had 3 own decisions and its turn pure-shove raise to max-1 was auto-clamped to max; Hand 2 (4 own) stays usable.
        self.assertEqual(built["counts"]["jobs_ok"], 1)
        self.assertEqual(built["jobs"][0]["own_outside_support"], 0)
        self.assertEqual(built["jobs"][0]["own_auto"], 1)
        self.assertEqual(built["counts"]["own_usable"], 4)

    def test_closed_action_or_no_active_opponent_keeps_can_raise_false(self):
        # All opponents already all-in (others_in == 0) with stack > toCall: cannot raise.
        all_jammed = {
            "seat": 0, "toCall": 4000, "minRaiseTo": 8000, "maxRaiseTo": 10000, "canRaise": False,
            "legal": ["fold", "call", "allin"], "me": {"stack": 10000},
            "players": [
                {"seat": 0, "state": "in"},
                {"seat": 1, "state": "allin"},
                {"seat": 2, "state": "folded"},
            ],
        }
        self.assertEqual(tr.normalize_legal(all_jammed, raise_open=True)["canRaise"], False)
        self.assertEqual(tr.normalize_legal(all_jammed, raise_open=True)["legal"], ["fold", "call", "allin"])
        # Short all-in did not reopen raising (raise_open == False) on a pure-shove stack (min == max, stack > toCall).
        unreopened = {
            "seat": 0, "toCall": 1500, "minRaiseTo": 2500, "maxRaiseTo": 2500, "canRaise": False,
            "legal": ["fold", "call", "allin"], "me": {"stack": 2500},
            "players": [
                {"seat": 0, "state": "in"},
                {"seat": 1, "state": "allin"},
                {"seat": 2, "state": "in"},
            ],
        }
        self.assertEqual(tr.normalize_legal(unreopened, raise_open=False)["canRaise"], False)
        self.assertEqual(tr.normalize_legal(unreopened, raise_open=False)["legal"], ["fold", "call", "allin"])
        self.assertEqual(tr.normalize_legal(unreopened, raise_open=True)["canRaise"], True)
        self.assertEqual(tr.normalize_legal(unreopened, raise_open=True)["legal"], ["fold", "call", "raise", "allin"])
        # Official-view caller remains untouched (self-play and JS export path).
        from poker.sim.holdem import Hand
        hand = Hand(6, 0, random.Random(0), blinds=OFFICIAL_BLINDS)
        for chair in (3, 4, 5, 0, 1):
            hand.act(chair, {"type": "call"} if chair == 1 else {"type": "fold"})
        hand.act(2, {"type": "check"})
        flop_obs = hand.observation(1)
        self.assertIn("bet", official_view(flop_obs, fx._Phase(list(range(6)), 1, 0, 1, []))["legal"])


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
