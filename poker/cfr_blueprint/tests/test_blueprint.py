"""CPU construction checks. No GPU, no holdout parse, no farm submit."""

from __future__ import annotations

import hashlib
import io
import json
import random
import subprocess
import sys
import unittest
from contextlib import redirect_stderr
from pathlib import Path

import numpy as np

from poker.cfr_blueprint.abstraction import (
    decode_request,
    half_up,
    legal_names,
    request_is_legal,
)
from poker.cfr_blueprint.act import act
from poker.cfr_blueprint.buckets import RANKS, SUITS, preflop_bucket
from poker.cfr_blueprint.engine import engine_hashes, load_engine, repo_root
from poker.cfr_blueprint.export_js import render
from poker.cfr_blueprint.features import featurize
from poker.cfr_blueprint.locked import (
    ACT_SOURCE_MAX_BYTES,
    ACTIONS,
    FEAT_DIM,
    FORBIDDEN_GPU,
    MAX_CYCLES,
    MAX_INFOSETS,
    MCCFR_WALL_SECONDS,
    N_SEATS,
)
from poker.cfr_blueprint import mccfr
from poker.cfr_blueprint.mccfr import Blueprint, one_traversal
from poker.cfr_blueprint.net import _batch_grads, init_weights, numpy_cross_entropy, train_numpy
from poker.cfr_blueprint.preflight import assert_run_dir
from poker.cfr_blueprint.scorecard import load_role, score_rows
from poker.cfr_blueprint.train import build_parser, cli_argv, run


def _card(text: str) -> int:
    return RANKS.index(text[0]) + SUITS.index(text[1]) * 13


def _sbatch_module_argv(text: str, run_dir: str) -> list[str]:
    """Argv after `python -m poker.cfr_blueprint`, with `$RUN` substituted."""
    body = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        body.append(stripped)
    python_lines = [line for line in body if line.startswith("python ") or line.startswith("python3 ")]
    if len(python_lines) != 1:
        raise AssertionError(python_lines)
    parts = python_lines[0].split()
    if parts[:3] != ["python", "-m", "poker.cfr_blueprint"]:
        raise AssertionError(parts)
    argv = []
    for token in parts[3:]:
        if token in ('"$RUN"', "'$RUN'", "$RUN"):
            argv.append(run_dir)
        else:
            argv.append(token)
    return argv


def _module(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "poker.cfr_blueprint", *args],
        cwd=repo_root(),
        capture_output=True,
        text=True,
        check=False,
    )


class BlueprintConstructionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine, cls.hashes = load_engine()

    def test_engine_copies_and_protocol_files_unchanged(self):
        self.assertEqual(len(set(self.hashes.values())), 1)
        root = repo_root()
        for rel in (
            "poker/caiduo_hbc/sealed.py",
            "poker/caiduo_hbc/train.sbatch",
            "poker/caiduo_hbc/deps.py",
            "poker/caiduo_hbc/deps.sh",
            "poker/runscript.js",
        ):
            current = (root / rel).read_bytes()
            committed = subprocess.check_output(["git", "show", f"HEAD:{rel}"], cwd=root)
            self.assertEqual(current, committed, rel)
        v8 = (root / "poker/v8/test_engine.py").read_bytes()
        v9 = (root / "poker/v9/test_engine.py").read_bytes()
        self.assertEqual(hashlib.sha256(v8).hexdigest(), hashlib.sha256(v9).hexdigest())

    def test_half_up_and_menu_never_returns_bet(self):
        self.assertEqual(half_up(100, 250, 1, 1), 350)
        self.assertEqual(half_up(100, 250, 1, 2), 225)
        rng = random.Random(0)
        hand = self.engine.Hand(6, 0, rng, deck=self.engine.new_deck(rng))
        _seat, view, _mask = hand.decision()
        self.assertEqual(view["me"]["position"], "UTG")
        names = legal_names(view)
        self.assertEqual(names, ["fold", "check_call", "half", "pot", "allin"])
        decoded = {name: decode_request(name, view) for name in names}
        self.assertEqual(decoded["half"], {"type": "raise", "to": 225})
        self.assertEqual(decoded["pot"], {"type": "raise", "to": 350})
        self.assertEqual(decoded["allin"], {"type": "allin"})
        self.assertNotIn("to", decoded["allin"])
        for action in decoded.values():
            self.assertNotEqual(action["type"], "bet")
            self.assertTrue(request_is_legal(action, view))
            self.assertIn(action["type"], view["legal"])
        same = {
            "street": "flop",
            "toCall": 0,
            "pot": 0,
            "minRaiseTo": 100,
            "maxRaiseTo": 10000,
            "canRaise": True,
            "legal": ["check", "raise", "allin"],
            "me": {"bet": 200, "stack": 9800},
            "actions": [],
        }
        collapsed = legal_names(same)
        self.assertIn("half", collapsed)
        self.assertNotIn("pot", collapsed)
        self.assertEqual(decode_request("half", same)["to"], 200)

    def test_preflop_buckets_are_169(self):
        buckets = set()
        for r1 in range(13):
            for s1 in range(4):
                for r2 in range(13):
                    for s2 in range(4):
                        if (r1, s1) >= (r2, s2):
                            continue
                        cards = [RANKS[r1] + SUITS[s1], RANKS[r2] + SUITS[s2]]
                        buckets.add(preflop_bucket(cards))
        self.assertEqual(buckets, set(range(169)))

    def test_aggressive_allin_log_uses_bet_or_raise(self):
        engine = self.engine
        rng = random.Random(1)
        hand = engine.Hand(6, 0, rng, deck=engine.new_deck(rng))
        hand.decision()
        before = len(hand.acts)
        child = hand.clone()
        child.apply((engine.ALLIN, None))
        self.assertEqual(len(hand.acts), before)
        self.assertEqual(child.acts[-1]["type"], "raise")
        self.assertEqual(child.acts[-1]["to"], 10000)
        rng = random.Random(0)
        hand = engine.Hand(6, 0, rng, deck=engine.new_deck(rng))
        for _ in range(6):
            node = hand.decision()
            hand.apply((engine.CHECK_CALL, None))
        node = hand.decision()
        self.assertEqual(node[1]["street"], "flop")
        self.assertEqual(node[1]["toCall"], 0)
        hand.apply((engine.ALLIN, None))
        self.assertEqual(hand.acts[-1]["type"], "bet")
        self.assertEqual(hand.acts[-1]["to"], 9900)
        self.assertNotIn("allin", {act["type"] for act in hand.acts})

    def test_side_pot_and_odd_chip(self):
        engine = self.engine
        hand = engine.Hand(6, 0, random.Random(0))
        hand.inv = [0, 0, 1000, 150, 1000, 0]
        hand.state = ["folded", "folded", "in", "in", "in", "folded"]
        hand.board = [_card(c) for c in ("2c", "3d", "4h", "5s", "7c")]
        hand.hole = [[_card("2h"), _card("3h")] for _ in range(6)]
        hand.hole[2] = [_card("Kd"), _card("Kc")]
        hand.hole[3] = [_card("Ac"), _card("Ad")]
        hand.hole[4] = [_card("Qc"), _card("Qd")]
        hand.deck = [c for c in range(52) if c not in set(hand.board + [x for pair in hand.hole for x in pair])]
        hand._showdown()
        self.assertEqual(sum(hand.delta), 0)
        self.assertEqual(hand.delta[3] + 150, 450)
        self.assertEqual(hand.delta[2] + 1000, 1700)
        self.assertEqual(hand.delta[4], -1000)

        hand = engine.Hand(6, 0, random.Random(1))
        hand.inv = [0, 0, 225, 225, 225, 0]
        hand.state = ["folded", "folded", "in", "in", "in", "folded"]
        hand.board = [_card(c) for c in ("2c", "3d", "4h", "5s", "7c")]
        hand.hole = [[_card("9h"), _card("8h")] for _ in range(6)]
        hand.hole[2] = [_card("Ac"), _card("Ad")]
        hand.hole[3] = [_card("Ah"), _card("As")]
        hand.hole[4] = [_card("Kc"), _card("Kd")]
        used = set(hand.board + [x for pair in hand.hole for x in pair])
        hand.deck = [c for c in range(52) if c not in used]
        hand._showdown()
        self.assertEqual(sum(hand.delta), 0)
        self.assertEqual(hand.delta[2] + 225, 338)
        self.assertEqual(hand.delta[3] + 225, 337)
        self.assertEqual(hand.delta[4], -225)

    def test_mccfr_updates_regrets_and_respects_cap(self):
        engine = self.engine
        blueprint = Blueprint()
        one_traversal(engine, blueprint, 1, random.Random(20261123))
        self.assertGreater(blueprint.visits, 0)
        self.assertTrue(any(any(value != 0.0 for value in row) for row in blueprint.regret.values()))
        root = min(
            (key for key in blueprint.strategy if key[0] == 0 and key[1] == 0),
            key=lambda key: len(key[3]),
        )
        self.assertAlmostEqual(sum(blueprint.strategy[root]), 1.0, places=9)
        saved = mccfr.MAX_INFOSETS
        try:
            mccfr.MAX_INFOSETS = 0
            empty = Blueprint()
            one_traversal(engine, empty, 1, random.Random(1))
            self.assertEqual(len(empty), 0)
            self.assertEqual(empty.visits, 0)
            self.assertGreater(empty.expansions, 0)
        finally:
            mccfr.MAX_INFOSETS = saved
        self.assertEqual(mccfr.MAX_INFOSETS, MAX_INFOSETS)

    def test_numpy_gradient_and_forward_width(self):
        weights = init_weights(0)
        rng = np.random.default_rng(0)
        features = rng.normal(size=(8, FEAT_DIM))
        legal = np.zeros((8, len(ACTIONS)))
        legal[:, 0] = 1.0
        legal[:, 1] = 1.0
        target = np.zeros_like(legal)
        target[:, 0] = 1.0
        loss, grads = _batch_grads(weights, features, target, legal)
        self.assertTrue(np.isfinite(loss))
        eps = 1e-5
        shifted = {key: value.copy() for key, value in weights.items()}
        shifted["b3"][0] += eps
        up = numpy_cross_entropy(shifted, features, target, legal)
        shifted["b3"][0] -= 2 * eps
        down = numpy_cross_entropy(shifted, features, target, legal)
        numeric = (up - down) / (2 * eps)
        self.assertAlmostEqual(numeric, float(grads["b3"][0]), places=4)
        trained, last = train_numpy(weights, features, target, legal, epochs=2, batch=4, seed=0, lr=1e-2)
        self.assertTrue(np.isfinite(last))
        self.assertFalse(np.allclose(trained["w3"], weights["w3"]))
        logits = __import__("poker.cfr_blueprint.net", fromlist=["forward"]).forward(weights, features[0])
        self.assertEqual(logits.shape, (len(ACTIONS),))

    def test_act_export_and_node_agree(self):
        engine = self.engine
        weights = init_weights(4)
        source = render(weights)
        self.assertLessEqual(len(source.encode()), ACT_SOURCE_MAX_BYTES)
        path = Path("/tmp/cfr-blueprint-act.js")
        path.write_text(source)
        views = []
        rng = random.Random(4)
        for seed in range(8):
            hand = engine.Hand(6, seed % 6, rng, deck=engine.new_deck(random.Random(seed)))
            guard = 0
            while guard < 12 and len(views) < 24:
                guard += 1
                node = hand.decision()
                if node is None:
                    break
                views.append(json.loads(json.dumps(node[1])))
                names = legal_names(node[1])
                if "check_call" in names:
                    hand.apply((engine.CHECK_CALL, None))
                else:
                    hand.apply((engine.FOLD, None))
        driver = r"""
const m = require(process.argv[2]);
const fs = require("fs");
const views = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
process.stdout.write(JSON.stringify(views.map(v => ({f: m.feats(v), a: m.act(v)}))));
"""
        driver_path = Path("/tmp/cfr-blueprint-cmp.js")
        views_path = Path("/tmp/cfr-blueprint-views.json")
        driver_path.write_text(driver)
        views_path.write_text(json.dumps(views))
        raw = subprocess.check_output(["node", str(driver_path), str(path), str(views_path)], text=True)
        got = json.loads(raw)
        self.assertGreaterEqual(sum(1 for view in views if view["street"] != "preflop"), 1)
        for view, row in zip(views, got):
            py = featurize(engine, view)
            self.assertEqual(len(py), FEAT_DIM)
            self.assertEqual(py, row["f"])
            action, legal = act(engine, weights, view)
            self.assertTrue(legal)
            self.assertEqual(action, row["a"])
            self.assertNotEqual(action["type"], "bet")

    def test_holdout_is_refused_and_scorecard_harness_runs(self):
        with self.assertRaises(SystemExit) as raised:
            load_role("holdout")
        self.assertIn("holdout", str(raised.exception))
        engine = self.engine
        rng = random.Random(5)
        hand = engine.Hand(6, 0, rng, deck=engine.new_deck(rng))
        _seat, view, _mask = hand.decision()
        row = {
            "action": {"type": "fold"},
            "applied_action": {"type": "fold"},
            "observation": view,
        }
        summary = score_rows(engine, init_weights(1), [row])
        self.assertEqual(summary["n"], 1)
        self.assertEqual(summary["legality_faults"], 0)

    def test_run_dir_stays_outside_the_checkout_and_tank(self):
        with self.assertRaises(SystemExit):
            assert_run_dir(repo_root() / "runs" / "blueprint")
        with self.assertRaises(SystemExit):
            assert_run_dir(Path("/tmp/tank/blueprint"))
        with self.assertRaises(SystemExit):
            assert_run_dir(Path("/tmp/work/poker/v10/runs/blueprint"))
        kept = assert_run_dir(Path("/tmp/poker-cfr/runs/blueprint-v1"))
        self.assertEqual(kept, Path("/tmp/poker-cfr/runs/blueprint-v1"))

    def test_sbatch_header_and_probe_run(self):
        text = (repo_root() / "poker/cfr_blueprint/train.sbatch").read_text()
        self.assertIn("#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=08:00:00 --mail-type=ALL", text)
        self.assertIn(". $HOME/anaconda3/etc/profile.d/conda.sh", text)
        self.assertIn("conda activate base", text)
        self.assertIn("poker/cfr_blueprint/deps.sh", text)
        self.assertIn("$HOME/poker-cfr/runs/blueprint-v1", text)
        self.assertIn('python -m poker.cfr_blueprint train --run-dir "$RUN"', text)
        self.assertEqual(MAX_CYCLES, 2000)
        self.assertEqual(MCCFR_WALL_SECONDS, 6 * 3600 + 30 * 60)
        self.assertEqual(FORBIDDEN_GPU, ("tank.v10", "poker/v10/train", "poker.v10"))
        runscript = (repo_root() / "poker/runscript.js").read_bytes()
        self.assertEqual(len(runscript), 1_184_992)
        self.assertEqual(
            hashlib.sha256(runscript).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )
        body = "\n".join(line for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#"))
        self.assertNotIn("hostname", body)
        self.assertNotIn("sbatch", body)
        self.assertNotIn("kill", body)
        report = run(["train", "--probe", "--run-dir", "/tmp/cfr-blueprint-probe-test"])
        self.assertEqual(report["command"], "train")
        self.assertTrue(report["probe"])
        self.assertEqual(report["traversals"], N_SEATS * N_SEATS)
        self.assertEqual(report["cycles"], 1)
        self.assertEqual(report["optimizer"], "numpy-sgd")
        self.assertFalse(report["nash_claim"])
        self.assertFalse(report["holdout_parsed"])
        self.assertFalse(report["search_inside_act"])
        self.assertIsNone(report["gpu_index"])
        self.assertTrue(np.isfinite(report["distill_loss"]))
        self.assertGreater(report["distill_rows"], 0)
        self.assertLessEqual(report["act_bytes"], ACT_SOURCE_MAX_BYTES)
        self.assertNotIn("g1", report)

    def test_sbatch_train_command_is_the_cli(self):
        text = (repo_root() / "poker/cfr_blueprint/train.sbatch").read_text()
        run_dir = "/tmp/cfr-blueprint-sbatch-parse"
        argv = _sbatch_module_argv(text, run_dir)
        self.assertEqual(argv, ["train", "--run-dir", run_dir])
        parsed = build_parser().parse_args(argv)
        self.assertEqual(parsed.command, "train")
        self.assertEqual(parsed.run_dir, run_dir)
        self.assertFalse(parsed.probe)
        legacy = build_parser().parse_args(cli_argv(["--probe", "--run-dir", "/tmp/cfr-blueprint-probe-legacy"]))
        self.assertEqual(legacy.command, "train")
        self.assertTrue(legacy.probe)
        self.assertEqual(legacy.run_dir, "/tmp/cfr-blueprint-probe-legacy")
        flagged = build_parser().parse_args(cli_argv(["--run-dir", run_dir]))
        self.assertEqual(flagged.command, "train")
        self.assertEqual(flagged.run_dir, run_dir)
        self.assertFalse(flagged.probe)
        sink = io.StringIO()
        with redirect_stderr(sink):
            with self.assertRaises(SystemExit) as missing:
                build_parser().parse_args(["--run-dir", run_dir])
        self.assertEqual(missing.exception.code, 2)
        self.assertIn("train", sink.getvalue())
        sink = io.StringIO()
        with redirect_stderr(sink):
            with self.assertRaises(SystemExit) as unknown:
                build_parser().parse_args(["trian", "--run-dir", run_dir])
        self.assertEqual(unknown.exception.code, 2)
        self.assertIn("train", sink.getvalue())
        help_run = _module("train", "--help")
        self.assertEqual(help_run.returncode, 0, help_run.stderr)
        self.assertIn("--run-dir", help_run.stdout)
        self.assertIn("--probe", help_run.stdout)
        probe_help = _module("--probe", "--help")
        self.assertEqual(probe_help.returncode, 0, probe_help.stderr)
        self.assertIn("--probe", probe_help.stdout)
        typo = _module("trian", "--run-dir", run_dir)
        self.assertEqual(typo.returncode, 2)
        self.assertIn("train", typo.stderr)
        extra = _module("train", "--run-dir", run_dir, "extra")
        self.assertEqual(extra.returncode, 2)
        self.assertIn("unrecognized arguments", extra.stderr)
        probe_dir = Path("/tmp/cfr-blueprint-cli-probe")
        probe = _module("train", "--probe", "--run-dir", str(probe_dir))
        self.assertEqual(probe.returncode, 0, probe.stderr)
        report = json.loads((probe_dir / "train_report.json").read_text())
        self.assertEqual(report["command"], "train")
        self.assertTrue(report["probe"])
        self.assertEqual(report["traversals"], N_SEATS * N_SEATS)
        self.assertEqual(report["cycles"], 1)
        self.assertEqual(report["optimizer"], "numpy-sgd")
        self.assertFalse(report["nash_claim"])
        self.assertIsNone(report["gpu_index"])


if __name__ == "__main__":
    unittest.main()
