"""JS export: the exported `act(view)` file computes what PyTorch computes.

Run: python3 -m unittest poker.train.test_export   (needs `node` 18+; about a minute)

`QuickJSInitTest` needs `pip install quickjs` (1.19.4, the local stand-in for
the platform's rsi-quickjs-2). It is the admission init check the Node parity
run does not perform.
"""

from __future__ import annotations

import base64
import dataclasses
import hashlib
import json
import math
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
import torch

from poker.train import equity
from poker.train import export_js as ex
from poker.train.checkpoint import atomic_save, cpu_state
from poker.train.config import preset
from poker.train.features import ACTION_READ_KEYS, ENCODING_VERSION, ME_READ_KEYS, PLAYER_READ_KEYS, READ_KEYS
from poker.train.fasteval import rank_hands
from poker.train.model import build_model, count_parameters
from poker.train.train import make_model_config

REPO = Path(__file__).resolve().parents[2]
RUNSCRIPT = REPO / "poker" / "runscript.js"
RUNTIME = REPO / "poker" / "train" / "export_runtime.js"
NODE = shutil.which("node")

# rsi-poker-4.1 initialization limit. PLATFORM_QUICKJS_FACTOR is how much more
# CPU runner rsi-quickjs-2 charged than this package on the same calls
# (tank/scripted/engine/constants.py). A QuickJS time interrupt is not catchable,
# so init work that projects over 2s fails admission instead of falling back.
INIT_S = 2.0
PLATFORM_QUICKJS_FACTOR = 3.2
# Posted cash24 blob layout: 2,331,648 int8 weights, 4,608 scales, 3,328 perm
# bytes, 85,967 float32s. 2,697,276 bytes, base64 about 3.6M characters.
FULL_I8_ROWS = 4608
FULL_I8_COLS = 506
FULL_F32 = 85967
FULL_U8 = 3328

try:
    import quickjs
except ImportError:
    quickjs = None

HELPERS = r"""
const fs = require('fs');
const [modulePath, inPath, outPath] = process.argv.slice(2);
const m = require(modulePath);
const q = JSON.parse(fs.readFileSync(inPath, 'utf8'));
const finite = (x) => (Number.isFinite(x) ? x : String(x));
fs.writeFileSync(outPath, JSON.stringify({
  ranks: q.hands.map((h) => m.rank_(h)),
  strength: q.spots.map((s) => m.strength_(s.hole, s.board, s.opponents)),
  f16: q.f16.map((x) => finite(m.f16_(x))),
  erf: q.erf.map((x) => m.erf_(x)),
}));
"""

READS = r"""
const fs = require('fs');
const [modulePath, viewsPath, outPath] = process.argv.slice(2);
const m = require(modulePath);
const keys = {view: new Set(), me: new Set(), player: new Set(), action: new Set()};
const watch = (target, seen) => new Proxy(target, {
  get(t, k, r) { if (typeof k === 'string') seen.add(k); return Reflect.get(t, k, r); },
});
const wrap = (v) => watch({
  ...v, me: watch(v.me, keys.me), players: v.players.map((p) => watch(p, keys.player)),
  actions: v.actions.map((a) => watch(a, keys.action)),
}, keys.view);
for (const v of JSON.parse(fs.readFileSync(viewsPath, 'utf8'))) { m.decide_(wrap(v), 0.5); m.act(wrap(v)); }
const sorted = {};
for (const [name, seen] of Object.entries(keys)) sorted[name] = [...seen].sort();
fs.writeFileSync(outPath, JSON.stringify(sorted));
"""

SANDBOX = r"""
const fs = require('fs');
const vm = require('vm');
const [scriptPath, viewsPath, outPath] = process.argv.slice(2);
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(scriptPath, 'utf8'), context);
const views = JSON.parse(fs.readFileSync(viewsPath, 'utf8'));
context.views = views;
const first = vm.runInContext('views.map((v) => act(v))', context);
const again = vm.runInContext('views.map((v) => act(v))', context);
fs.writeFileSync(outPath, JSON.stringify({noModule: vm.runInContext('typeof module', context), first, again}));
"""


def run_node(script: str, *args) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        path, out = Path(tmp) / "run.js", Path(tmp) / "out.json"
        path.write_text(script, encoding="utf-8")
        subprocess.run([NODE, str(path), *map(str, args), str(out)], check=True, capture_output=True, text=True)
        return json.loads(out.read_text(encoding="utf-8"))


def make_run(run_dir: Path, name: str, seed: int, **overrides) -> torch.nn.Module:
    """A run directory shaped like the trainer's, holding a randomly perturbed (untrained) model."""
    cfg = preset(name).with_overrides(**overrides)
    model_config = make_model_config(cfg)
    torch.manual_seed(seed)
    model = build_model(model_config)
    with torch.no_grad():
        for pname, parameter in model.named_parameters():
            parameter.add_(torch.randn_like(parameter) * (0.3 if pname.startswith("policy_head.2") else 0.05))
    meta = {
        "config": cfg.to_dict(), "model_config": model_config.to_dict(), "encoding_version": ENCODING_VERSION,
        "state": {"updates": 7, "version": 7, "hands": 1000, "decisions": 9000, "elapsed": 600.0},
    }
    weights = cpu_state(model)
    atomic_save({"learner": {"model": weights, "magnet": weights}, "meta": meta}, run_dir / "final.pt")
    best = {"name": "s001", "kind": "periodic", "score": 12.5}
    atomic_save({"learner": {"model": weights}, "meta": {**meta, "best_eval": best}}, run_dir / "best.pt")
    atomic_save(weights, run_dir / "snapshots" / "s001.pt")
    (run_dir / "config.json").write_text(cfg.dumps() + "\n", encoding="utf-8")
    return model


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@unittest.skipUnless(NODE, "the JS export tests need node (Node.js 18+) on PATH")
class ExportParityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(2)
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.tmp.name)
        cls.run_dir = cls.root / "cash-test"
        cls.model = make_run(cls.run_dir, "smoke", seed=3, blocks=2, token_layers=2, token_heads=4, mc_samples=64)
        cls.runscript_sha = sha256(RUNSCRIPT)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def tearDown(self):
        self.assertEqual(sha256(RUNSCRIPT), self.runscript_sha, "poker/runscript.js changed")

    def assert_parity(self, report: dict) -> None:
        self.assertTrue(report["pass"], report["failures"])
        self.assertEqual(report["js_errors"], 0)
        self.assertEqual(report["feature_mismatches"], 0)
        self.assertLessEqual(report["port_logit_max_rel"], ex.PORT_TOL)
        self.assertLessEqual(report["port_prob_max_abs"], ex.PORT_TOL)
        self.assertLessEqual(report["logit_max_rel"], ex.LOGIT_TOL)
        self.assertLessEqual(report["prob_max_abs"], ex.PROB_TOL)
        for key in ("greedy_mismatches", "sampled_mismatches", "action_mismatches", "illegal_actions"):
            self.assertEqual(report[key], 0, key)

    def test_float32_export_matches_pytorch(self):
        out = self.root / "f32" / "final.js"
        summary = ex.export(self.run_dir / "final.pt", out, weights="f32", check=400)
        report = summary["check"]
        self.assert_parity(report)
        self.assertEqual(report["views"], 400)
        self.assertTrue(all(count > 0 for count in report["streets"].values()), report["streets"])
        self.assertTrue(all(count > 0 for count in report["seats"].values()), report["seats"])
        self.assertGreater(report["long_histories"], 0)
        self.assertIsNone(report["drift_vs_float32"])
        self.assertEqual(summary["source"]["parameters"], count_parameters(self.model))
        text = out.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("/* METHOD\n"))
        self.assertIn("Not a tip.", text)
        self.assertIn("No Nash-equilibrium or exploitability claim.", text)
        self.assertNotIn("value_head", text)

    def test_float16_and_int8_match_the_weights_they_store(self):
        weights = cpu_state(self.model)
        for kind in ("f16", "int8"):
            summary = ex.export(self.run_dir / "final.pt", self.root / kind / "final.js", weights=kind, check=150)
            self.assert_parity(summary["check"])
            drift = summary["check"]["drift_vs_float32"]
            self.assertGreater(drift["greedy_agreement"], 0.9, drift)
            self.assertLess(drift["tv_mean"], 0.05, drift)
        rendered = ex.render(ex.load_source(self.run_dir / "final.pt"), "sample", "int8")
        compact = [name for name in rendered.exported if ex._compact(name, weights[name])]
        self.assertIn("blocks.0.fc1.weight", compact)
        for name in compact:
            original, stored = weights[name], rendered.exported[name]
            step = original.abs().amax(dim=1, keepdim=True) / 127.0
            self.assertTrue(torch.all((stored - original).abs() <= step / 2 + 1e-7), name)
            self.assertLessEqual(int(torch.unique(torch.round(stored / step)).numel()), 255, name)
        for name, tensor in rendered.exported.items():
            if name not in compact:
                self.assertTrue(torch.equal(tensor, weights[name]), name)

    def test_check_fails_when_js_and_pytorch_disagree(self):
        source = ex.load_source(self.run_dir / "final.pt")
        rendered = ex.render(source, "sample", "f32")
        script = self.root / "tamper" / "candidate.js"
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_text(rendered.text, encoding="utf-8")
        self.assertTrue(ex.check_js(script, source, rendered, count=60)["pass"])

        bias = rendered.exported["policy_head.2.bias"].clone()
        bias[1] += 1e-3
        nudged = dataclasses.replace(rendered, exported={**rendered.exported, "policy_head.2.bias": bias})
        report = ex.check_js(script, source, nudged, count=60)
        self.assertFalse(report["pass"])
        self.assertGreater(report["port_logit_max_rel"], ex.PORT_TOL)

        fewer_samples = rendered.text.replace('"mc_samples":64', '"mc_samples":32', 1)
        self.assertNotEqual(fewer_samples, rendered.text)
        script.write_text(fewer_samples, encoding="utf-8")
        report = ex.check_js(script, source, rendered, count=60)
        self.assertFalse(report["pass"])
        self.assertGreater(report["feature_mismatches"], 0)

    def test_failed_check_writes_nothing(self):
        out = self.root / "failed" / "final.js"
        failing = {"pass": False, "failures": ["forced"]}
        with mock.patch.object(ex, "check_js", return_value=failing):
            with self.assertRaises(ex.ExportCheckError):
                ex.export(self.run_dir / "final.pt", out, check=10)
        self.assertFalse(out.exists())
        self.assertFalse(out.parent.exists() and any(out.parent.iterdir()))

    def test_same_checkpoint_same_bytes(self):
        source = ex.load_source(self.run_dir / "final.pt")
        self.assertEqual(ex.render(source, "sample", "int8").text, ex.render(source, "sample", "int8").text)
        first, second = self.root / "det" / "a.js", self.root / "det" / "b.js"
        ex.export(self.run_dir / "final.pt", first, check=0)
        ex.export(self.run_dir / "final.pt", second, check=0)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        self.assertNotIn(b"\r\n", first.read_bytes())
        greedy = ex.render(source, "greedy", "f32").text
        self.assertNotEqual(greedy, first.read_text(encoding="utf-8"))

    def test_every_checkpoint_kind_loads(self):
        final = ex.load_source(self.run_dir / "final.pt")
        best = ex.load_source(self.run_dir / "best.pt")
        snapshot = ex.load_source(self.run_dir / "snapshots" / "s001.pt")
        self.assertEqual((final.provenance["kind"], final.provenance["config_from"]), ("checkpoint", "checkpoint meta"))
        self.assertEqual(best.provenance["best_eval"], {"name": "s001", "score": 12.5})
        self.assertEqual((snapshot.provenance["kind"], snapshot.provenance["config_from"]), ("snapshot", "run config.json"))
        self.assertEqual(len({source.provenance["weights_sha256"] for source in (final, best, snapshot)}), 1)
        self.assertEqual(snapshot.model_config, final.model_config)
        self.assertEqual(final.provenance["updates"], 7)

        loose = self.root / "loose" / "s001.pt"
        loose.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(self.run_dir / "snapshots" / "s001.pt", loose)
        with self.assertRaisesRegex(ex.ExportError, "--config"):
            ex.load_source(loose)
        for config in (self.run_dir / "config.json", self.run_dir / "final.pt"):
            source = ex.load_source(loose, config=config)
            self.assertEqual(source.provenance["config_from"], "--config")
            self.assertEqual(source.model_config, final.model_config)

        wrong = self.root / "wrong.json"
        wrong.write_text(preset("full24h").dumps(), encoding="utf-8")
        with self.assertRaisesRegex(ex.ExportError, "do not fit"):
            ex.load_source(loose, config=wrong)

    def test_never_writes_runscript_or_over_an_existing_file(self):
        for name in ("runscript.js", "RunScript.js"):
            with self.assertRaisesRegex(ex.ExportError, "runscript.js"):
                ex.export(self.run_dir / "final.pt", self.root / "poker" / name, check=0)
        with self.assertRaisesRegex(ex.ExportError, "runscript.js"):
            ex.export(self.run_dir / "final.pt", RUNSCRIPT, check=0, force=True)
        existing = self.root / "existing.js"
        existing.write_text("// keep\n", encoding="utf-8")
        with self.assertRaisesRegex(ex.ExportError, "already exists"):
            ex.export(self.run_dir / "final.pt", existing, check=0)
        self.assertEqual(existing.read_text(encoding="utf-8"), "// keep\n")
        ex.export(self.run_dir / "final.pt", existing, check=0, force=True)
        self.assertIn("function act(view)", existing.read_text(encoding="utf-8"))

    def test_default_out_is_a_new_file_under_export(self):
        self.assertEqual(ex.default_out("runs/cash24/final.pt"), Path("export/cash24_final.js"))
        self.assertEqual(ex.default_out("runs/cash24/best.pt"), Path("export/cash24_best.js"))
        self.assertEqual(ex.default_out("runs/cash24/snapshots/s012.pt"), Path("export/cash24_s012.js"))

    def test_cli_writes_a_script_that_runs_without_module(self):
        out, report = self.root / "cli" / "s001.js", self.root / "cli" / "report.json"
        completed = subprocess.run(
            [sys.executable, "-m", "poker.train.export_js", "--ckpt", str(self.run_dir / "snapshots" / "s001.pt"),
             "--out", str(out), "--policy", "greedy", "--check", "40", "--report", str(report)],
            cwd=REPO, capture_output=True, text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("wrote", completed.stdout)
        summary = json.loads(report.read_text(encoding="utf-8"))
        self.assert_parity(summary["check"])
        self.assertEqual(summary["policy"], "greedy")

        views = ex.collect_views(40, seed=5)
        views_path = self.root / "cli" / "views.json"
        views_path.write_text(json.dumps(views), encoding="utf-8")
        result = run_node(SANDBOX, out, views_path)
        self.assertEqual(result["noModule"], "undefined")
        self.assertEqual(result["first"], result["again"])
        for view, action in zip(views, result["first"]):
            self.assertTrue(ex._is_legal(view, action), (view, action))

        again = subprocess.run(
            [sys.executable, "-m", "poker.train.export_js", "--ckpt", str(self.run_dir / "final.pt"), "--out", str(out)],
            cwd=REPO, capture_output=True, text=True,
        )
        self.assertNotEqual(again.returncode, 0)
        self.assertIn("already exists", again.stderr)


@unittest.skipUnless(NODE, "the JS export tests need node (Node.js 18+) on PATH")
class RuntimeHelperTest(unittest.TestCase):
    """The ported hand ranking, equity sampling, float16 rounding, and erf, one function at a time."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        run_dir = Path(cls.tmp.name) / "run"
        make_run(run_dir, "smoke", seed=4, mc_samples=64)
        cls.script = Path(cls.tmp.name) / "helpers.js"
        cls.script.write_text(ex.render(ex.load_source(run_dir / "final.pt"), "sample", "f32").text, encoding="utf-8")
        rng = np.random.default_rng(9)
        cls.hands = [np.argsort(rng.random(52))[:size].tolist() for size in (5, 6, 7) for _ in range(1500)]
        cls.spots = []
        for index in range(90):
            cards = np.argsort(rng.random(52))
            board = 3 + index % 3
            cls.spots.append({"hole": cards[:2].tolist(), "board": cards[2:2 + board].tolist(), "opponents": int(index % 7)})
        tiny = [2.0 ** -25, 3 * 2.0 ** -25, 2.0 ** -24, 1.5 * 2.0 ** -24, 2.0 ** -14, 2.0 ** -14 * (1 - 2.0 ** -12)]
        ties = [1 + 2.0 ** -11, 1 + 3 * 2.0 ** -11, 2048 + 1, 2048 + 3, 65504.0, 65519.0, 65520.0, 1e6, 1e-9]
        randoms = (rng.choice([-1, 1], 3000) * 10 ** rng.uniform(-9, 5, 3000)).tolist()
        cls.f16 = [0.0] + tiny + [-x for x in tiny] + ties + [-x for x in ties] + randoms
        cls.erf = np.concatenate([np.linspace(-7, 7, 2801), [1e-12, -1e-12, 5.999, -5.999, 6.0, 26.0]]).tolist()
        query = Path(cls.tmp.name) / "query.json"
        query.write_text(json.dumps({"hands": cls.hands, "spots": cls.spots, "f16": cls.f16, "erf": cls.erf}),
                         encoding="utf-8")
        cls.result = run_node(HELPERS, cls.script, query)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_hand_rank_matches_fasteval(self):
        expected = [int(rank_hands(np.array(hand))) for hand in self.hands]
        self.assertEqual(self.result["ranks"], expected)

    def test_strength_matches_postflop_strength(self):
        for spot, got in zip(self.spots, self.result["strength"]):
            want = equity.postflop_strength(
                np.array([spot["hole"]]), np.array([spot["board"]]), np.array([spot["opponents"]]), samples=64
            )[0]
            self.assertEqual(got[0], float(want[0]), spot)
            self.assertEqual(got[1], float(want[1]), spot)
            self.assertAlmostEqual(got[2], float(want[2]), delta=1e-6, msg=spot)

    def test_float16_rounding_matches_numpy(self):
        with np.errstate(over="ignore"):
            expected = [float(np.float32(value).astype(np.float16)) for value in self.f16]
        for value, got, want in zip(self.f16, self.result["f16"], expected):
            self.assertEqual(got, want if math.isfinite(want) else str(want).replace("inf", "Infinity"), value)

    def test_erf_matches_math_erf(self):
        errors = [abs(got - math.erf(x)) for x, got in zip(self.erf, self.result["erf"])]
        self.assertLess(max(errors), 5e-15)

    def test_reads_only_what_the_python_encoder_reads(self):
        views = ex.collect_views(150, seed=21)
        path = Path(self.tmp.name) / "reads.json"
        path.write_text(json.dumps(views), encoding="utf-8")
        reads = run_node(READS, self.script, path)
        self.assertTrue(set(reads["view"]) <= READ_KEYS, set(reads["view"]) - READ_KEYS)
        self.assertTrue(set(reads["me"]) <= ME_READ_KEYS, set(reads["me"]) - ME_READ_KEYS)
        self.assertTrue(set(reads["player"]) <= PLAYER_READ_KEYS, set(reads["player"]) - PLAYER_READ_KEYS)
        self.assertTrue(set(reads["action"]) <= ACTION_READ_KEYS, set(reads["action"]) - ACTION_READ_KEYS)
        self.assertIn("actions", reads["view"])
        self.assertNotIn("position", reads["me"])


@unittest.skipUnless(NODE, "the JS export tests need node (Node.js 18+) on PATH")
class FullSizeExportTest(unittest.TestCase):
    def test_full24h_shape_fits_the_agx_cap_and_matches(self):
        torch.set_num_threads(2)
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp) / "cash24"
            model = make_run(run_dir, "full24h", seed=5)
            self.assertEqual(count_parameters(model), 2_548_186)
            source = ex.load_source(run_dir / "final.pt")
            with self.assertRaisesRegex(ex.ExportError, "AGX source cap"):
                ex.render_within_cap(source, "sample", "f32", allow_oversize=False)
            summary = ex.export(run_dir / "final.pt", Path(tmp) / "export" / "cash24_final.js", check=60)
            self.assertEqual(summary["weights"], "int8")
            self.assertLessEqual(summary["bytes"], ex.AGX_SOURCE_CAP)
            report = summary["check"]
            self.assertTrue(report["pass"], report["failures"])
            self.assertEqual(report["feature_mismatches"], 0)
            self.assertLessEqual(report["port_logit_max_rel"], ex.PORT_TOL)
            self.assertLess(report["act_ms_mean"], 50.0)


def opening_view(button: int = 0) -> dict:
    """First preflop decision under the rsi-poker-4.1 cash observation: blinds already posted, no actions yet."""
    seats = 6
    sb, bb = 50, 100
    stacks = [10000] * seats
    bets = [0] * seats
    invested = [0] * seats
    for seat, amount in (((button + 1) % seats, sb), ((button + 2) % seats, bb)):
        stacks[seat] -= amount
        bets[seat] = amount
        invested[seat] = amount
    actor = (button + 3) % seats
    positions = ["BTN", "SB", "BB", "UTG", "HJ", "CO"]
    players = [
        {
            "seat": seat, "player": seat, "stack": stacks[seat], "bet": bets[seat],
            "invested": invested[seat], "state": "in", "position": positions[(seat - button) % seats],
        }
        for seat in range(seats)
    ]
    return {
        "rules": "rsi-poker-4.1", "hand": 1, "rotation": 0, "rotationHand": 1, "handsPerRotation": 40,
        "street": "preflop", "pot": sum(invested), "toCall": bb - bets[actor],
        "minRaiseTo": bb * 2, "maxRaiseTo": bets[actor] + stacks[actor], "canRaise": True,
        "legal": ["fold", "call", "raise", "allin"], "board": [],
        "me": {
            "seat": actor, "player": actor, "cards": ["As", "Kd"], "stack": stacks[actor],
            "bet": bets[actor], "invested": invested[actor], "position": positions[(actor - button) % seats],
        },
        "players": players, "actions": [], "button": button, "level": {"sb": sb, "bb": bb},
        "startingStack": 10000, "seat": actor, "player": actor, "seats": seats,
    }


def _script(blob: bytes, tensors: list) -> str:
    meta = {
        "format": "test", "policy": "greedy", "weights": "int8",
        "fractions": [0.5, 0.75, 1.0, 1.5, 2.0, 3.0], "dims": {}, "model": {}, "tensors": tensors,
    }
    return (
        "const CASHNN_META = " + json.dumps(meta, separators=(",", ":")) + ";\n"
        + 'const CASHNN_BLOB = "' + base64.b64encode(blob).decode("ascii") + '";\n'
        + RUNTIME.read_text(encoding="utf-8")
    )


def _full_blob() -> tuple[bytes, list]:
    weights = bytes((index * 13) & 255 for index in range(FULL_I8_ROWS * FULL_I8_COLS))
    scales = b"".join(struct.pack("<f", 0.01 + (index % 17) * 1e-4) for index in range(FULL_I8_ROWS))
    perm = bytes(index & 255 for index in range(FULL_U8))
    rest = b"\x00" * (FULL_F32 * 4)
    blob = weights + scales + perm + rest
    scale_at = len(weights)
    perm_at = scale_at + len(scales)
    rest_at = perm_at + len(perm)
    tensors = [
        ["w", "i8", [FULL_I8_ROWS, FULL_I8_COLS], 0, scale_at],
        ["table.perm", "u8", [FULL_U8], perm_at],
        ["b", "f32", [FULL_F32], rest_at],
    ]
    return blob, tensors


_OLD_DECODE = r"""
function cnBytesOld_(text) {
  const T = new Array(128).fill(-1);
  const s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  for (let i = 0; i < 64; i++) T[s.charCodeAt(i)] = i;
  let n = text.length;
  while (n > 0 && text.charCodeAt(n - 1) === 61) n--;
  const out = new Uint8Array((n * 3) >> 2);
  let o = 0, acc = 0, bits = 0;
  for (let i = 0; i < n; i++) {
    const code = text.charCodeAt(i), v = code < 128 ? T[code] : -1;
    if (v < 0) throw new Error('blob');
    acc = ((acc << 6) | v) & 0xffffff;
    bits += 6;
    if (bits >= 8) { bits -= 8; out[o++] = (acc >> bits) & 255; }
  }
  return out;
}
"""


def _eval(source: str, memory: int = 128 * 1024 * 1024):
    ctx = quickjs.Context()
    ctx.set_memory_limit(memory)
    started = time.process_time()
    ctx.eval(source)
    return ctx, time.process_time() - started


@unittest.skipUnless(quickjs, "pip quickjs stands in for rsi-quickjs-2; the Node check does not")
class QuickJSInitTest(unittest.TestCase):
    def test_decoder_matches_python_base64(self):
        for length in (0, 1, 2, 3, 4, 5, 50, 51, 52, 1000, 4096):
            blob = bytes((index * 17 + length) & 255 for index in range(length))
            tensors = [["t", "f32" if length % 4 == 0 and length else "u8", [length // 4 if length % 4 == 0 and length else length], 0]]
            if length == 0:
                tensors = []
            ctx, _ = _eval(_script(blob, tensors) + " globalThis.__n = function(){ const b = cnBytes_(CASHNN_BLOB); return b.length; };")
            decoded = ctx.eval("__n()")
            self.assertEqual(decoded, length, length)
            digest = ctx.eval(
                "var b = cnBytes_(CASHNN_BLOB); var h = 2166136261; "
                "for (var i = 0; i < b.length; i++) h = Math.imul(h ^ b[i], 16777619); h >>> 0"
            )
            want = 2166136261
            for byte in blob:
                want = ((want ^ byte) * 16777619) & 0xFFFFFFFF
            self.assertEqual(digest, want, length)

    def test_bad_blob_still_defines_act(self):
        # A catchable load error must not fail evaluation. Admission init_failed is the
        # uncatchable time interrupt, which this budget test is what rejects.
        source = _script(b"", []).replace('const CASHNN_BLOB = "";', 'const CASHNN_BLOB = "!!!!";')
        ctx, _ = _eval(source)
        self.assertEqual(ctx.eval("typeof act"), "function")
        self.assertEqual(ctx.eval("CN_W === null"), True)
        self.assertEqual(ctx.eval("CN_ERR"), "blob")

    def test_full_size_int8_load_fits_the_init_budget(self):
        blob, tensors = _full_blob()
        self.assertEqual(len(blob), 2_331_648 + FULL_I8_ROWS * 4 + FULL_U8 + FULL_F32 * 4)
        ctx, init_s = _eval(_script(blob, tensors) + _OLD_DECODE)
        self.assertIsNone(ctx.eval("CN_ERR"), ctx.eval("CN_ERR"))
        self.assertEqual(ctx.eval("CN_W !== null"), True)
        self.assertEqual(ctx.eval("typeof act"), "function")
        projected = init_s * PLATFORM_QUICKJS_FACTOR
        self.assertLess(
            projected, INIT_S,
            f"QuickJS init {init_s:.3f}s projects to {projected:.2f}s at {PLATFORM_QUICKJS_FACTOR}×, over the {INIT_S:.0f}s cap",
        )
        compared = json.loads(ctx.eval(
            "var t0 = Date.now(); var a = cnBytes_(CASHNN_BLOB); var t1 = Date.now(); "
            "var b = cnBytesOld_(CASHNN_BLOB); var t2 = Date.now(); "
            "var bad = a.length === b.length ? 0 : -1; "
            "if (!bad) { for (var i = 0; i < a.length; i++) if (a[i] !== b[i]) { bad = i + 1; break; } } "
            "JSON.stringify({newMs: t1 - t0, oldMs: t2 - t1, bad: bad});"
        ))
        self.assertEqual(compared["bad"], 0)
        self.assertLess(
            compared["newMs"], compared["oldMs"] * 0.75,
            f"pair decoder {compared['newMs']}ms is not faster than the byte loop {compared['oldMs']}ms",
        )
        # fround(q * scale) still, not a faster approximation.
        scale = struct.unpack_from("<f", blob, FULL_I8_ROWS * FULL_I8_COLS)[0]
        q = blob[0]
        signed = q - 256 if q > 127 else q
        want = struct.unpack("<f", struct.pack("<f", signed * scale))[0]
        self.assertEqual(ctx.eval("CN_W.w[0]"), want)

    def test_smoke_export_opening_action_is_legal_in_quickjs(self):
        torch.set_num_threads(2)
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp) / "cash-test"
            make_run(run_dir, "smoke", seed=3, blocks=2, token_layers=2, token_heads=4, mc_samples=64)
            out = Path(tmp) / "smoke.js"
            ex.export(run_dir / "final.pt", out, check=0, weights="int8", policy="greedy")
            probe = r"""
;globalThis.__probe = function(view) {
  var threw = null, action = null;
  try { action = decide_(view, -1).action; }
  catch (e) { threw = String((e && e.message) || e); }
  var acted;
  try { acted = act(view); } catch (e2) { acted = {threw: String(e2)}; }
  return JSON.stringify({ready: CN_W !== null, err: CN_ERR, threw: threw, action: action, act: acted});
};
"""
            ctx, init_s = _eval(out.read_text(encoding="utf-8") + probe)
            self.assertLess(init_s * PLATFORM_QUICKJS_FACTOR, INIT_S)
            view = opening_view()
            probe_fn = ctx.get("__probe")
            got = json.loads(probe_fn(ctx.parse_json(json.dumps(view))))
            self.assertTrue(got["ready"], got["err"])
            self.assertIsNone(got["threw"], got["threw"])
            self.assertEqual(got["action"], got["act"])
            self.assertIn(got["action"]["type"], view["legal"])
            if got["action"]["type"] in ("bet", "raise"):
                self.assertIsInstance(got["action"]["to"], int)
                self.assertGreaterEqual(got["action"]["to"], view["minRaiseTo"])
                self.assertLessEqual(got["action"]["to"], view["maxRaiseTo"] - 1)
            empty = json.loads(probe_fn(ctx.parse_json("{}")))
            self.assertIsInstance(empty["act"], dict)
            self.assertIn("type", empty["act"])


if __name__ == "__main__":
    unittest.main()
