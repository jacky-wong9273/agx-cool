"""JS export: the exported `act(view)` file computes what PyTorch computes, and loads inside admission init.

Run: python3 -m unittest poker.train.test_export   (needs `node` 18+; about a minute)

`QuickJSInitTest` and the init check in the export tests need
`pip install quickjs==1.19.4`, the engine rsi-poker-4.1 admission runs. The
Node parity run does not load the file in it.
"""

from __future__ import annotations

import dataclasses
import hashlib
import io
import json
import math
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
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

# Blob layout of the three cash24 files admission rejected: 2,331,648 int8 weights,
# 4,608 scales, 3,328 perm bytes, 85,967 float32s. 2,697,276 bytes, base85 about 3.4M characters.
FULL_I8_ROWS, FULL_I8_COLS, FULL_U8, FULL_F32 = 4608, 506, 3328, 85967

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
        summary = ex.export(self.run_dir / "final.pt", out, weights="f32", check=400, quickjs_init=False)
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
            summary = ex.export(self.run_dir / "final.pt", self.root / kind / "final.js", weights=kind, check=150,
                                quickjs_init=False)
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
                ex.export(self.run_dir / "final.pt", out, check=10, quickjs_init=False)
        self.assertFalse(out.exists())
        self.assertFalse(out.parent.exists() and any(out.parent.iterdir()))

    def test_same_checkpoint_same_bytes(self):
        source = ex.load_source(self.run_dir / "final.pt")
        self.assertEqual(ex.render(source, "sample", "int8").text, ex.render(source, "sample", "int8").text)
        first, second = self.root / "det" / "a.js", self.root / "det" / "b.js"
        ex.export(self.run_dir / "final.pt", first, check=0, quickjs_init=False)
        ex.export(self.run_dir / "final.pt", second, check=0, quickjs_init=False)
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
        ex.export(self.run_dir / "final.pt", existing, check=0, force=True, quickjs_init=False)
        self.assertIn("function act(view)", existing.read_text(encoding="utf-8"))

    def test_default_out_is_a_new_file_under_export(self):
        self.assertEqual(ex.default_out("runs/cash24/final.pt"), Path("export/cash24_final.js"))
        self.assertEqual(ex.default_out("runs/cash24/best.pt"), Path("export/cash24_best.js"))
        self.assertEqual(ex.default_out("runs/cash24/snapshots/s012.pt"), Path("export/cash24_s012.js"))

    def test_cli_writes_a_script_that_runs_without_module(self):
        # This model's two-layer history transformer acts slower than admitted poker v10, so the
        # gate refuses it (QuickJSInitTest covers the gate); the file is written without it.
        out, report = self.root / "cli" / "s001.js", self.root / "cli" / "report.json"
        completed = subprocess.run(
            [sys.executable, "-m", "poker.train.export_js", "--ckpt", str(self.run_dir / "snapshots" / "s001.pt"),
             "--out", str(out), "--policy", "greedy", "--check", "40", "--report", str(report), "--skip-init-check"],
            cwd=REPO, capture_output=True, text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("wrote", completed.stdout)
        self.assertIn("init check skipped", completed.stdout)
        summary = json.loads(report.read_text(encoding="utf-8"))
        self.assert_parity(summary["check"])
        self.assertEqual(summary["policy"], "greedy")
        self.assertIsNone(summary["init"])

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
            options = ex.renderings(source, "sample", "auto", allow_oversize=False)
            self.assertEqual([rendered.weights for rendered in options], ["int8"])
            self.assertGreater(options[0].size, 2 * ex.ADMITTED_BYTES)
            out = Path(tmp) / "export" / "cash24_final.js"
            if quickjs:
                with self.assertRaises(ex.ExportInitError) as caught:
                    ex.export(run_dir / "final.pt", out, check=0)
                self.assertFalse(out.exists())
                init = caught.exception.init
                self.assertFalse(init["pass"])
                self.assertEqual(init["bytes"], options[0].size)
                self.assertGreater(init["init_ratio"], 2.0)
                self.assertGreater(init["act_max_ratio"], 2.0)
                self.assertGreater(init["act_mean_ratio"], 3.0)
                self.assertGreater(init["game_act_s"], 3 * init["reference_game_act_s"])
                self.assertEqual(len(init["failures"]), 4, init["failures"])
                self.assertTrue(all(row["legal"] for row in init["act"]), init["act"])
                self.assertEqual(init["sample_illegal"], 0)
            summary = ex.export(run_dir / "final.pt", out, check=60, quickjs_init=False)
            self.assertEqual(summary["weights"], "int8")
            self.assertLessEqual(summary["bytes"], ex.AGX_SOURCE_CAP)
            report = summary["check"]
            self.assertTrue(report["pass"], report["failures"])
            self.assertEqual(report["feature_mismatches"], 0)
            self.assertLessEqual(report["port_logit_max_rel"], ex.PORT_TOL)
            self.assertLess(report["act_ms_mean"], 50.0)


def _z85_decode(text: str) -> bytes:
    digit = {char: value for value, char in enumerate(ex.Z85_ALPHABET)}
    out = bytearray()
    for start in range(0, len(text), 5):
        word = 0
        for char in text[start:start + 5]:
            word = word * 85 + digit[char]
        out += word.to_bytes(4, "little")
    return bytes(out)


def _layout(parts: list, aligned: bool = True) -> tuple[bytes, list]:
    """Blob and manifest for [name, kind, shape, data(, row scales)] parts; `aligned` places them as `encode_tensors` does."""
    chunks: list[bytes] = []
    tensors: list = []
    offset = 0

    def put(data: bytes, align: int) -> int:
        nonlocal offset
        pad = -offset % align if aligned else 0
        chunks.append(b"\0" * pad + data)
        offset += pad + len(data)
        return offset - len(data)

    for name, kind, shape, data, *scales in parts:
        row = [name, kind, shape, put(data, 4 if kind == "f32" else 1)]
        if scales:
            row.append(put(scales[0], 4))
        tensors.append(row)
    if aligned:
        put(b"", 4)
    return b"".join(chunks), tensors


def _meta(tensors: list) -> str:
    meta = {
        "format": "test", "policy": "greedy", "weights": "int8",
        "fractions": [0.5, 0.75, 1.0, 1.5, 2.0, 3.0], "dims": {}, "model": {}, "tensors": tensors,
    }
    return "const CASHNN_META = " + json.dumps(meta, separators=(",", ":")) + ";\n"


def _script(blob: bytes, tensors: list, runtime: str | None = None) -> str:
    runtime = RUNTIME.read_text(encoding="utf-8") if runtime is None else runtime
    return _meta(tensors) + 'const CASHNN_BLOB = "' + ex.encode_blob(blob) + '";\n' + runtime


def _full_parts() -> list:
    weights = ((np.arange(FULL_I8_ROWS * FULL_I8_COLS) * 13) & 255).astype(np.uint8).tobytes()
    scales = (0.01 + (np.arange(FULL_I8_ROWS) % 17) * 1e-4).astype("<f4").tobytes()
    perm = (np.arange(FULL_U8) & 255).astype(np.uint8).tobytes()
    rest = np.linspace(-1.0, 1.0, FULL_F32).astype("<f4").tobytes()
    return [
        ["w", "i8", [FULL_I8_ROWS, FULL_I8_COLS], weights, scales],
        ["perm", "u8", [FULL_U8], perm],
        ["b", "f32", [FULL_F32], rest],
    ]


_LE_LINE = "const CN_LE = new Uint8Array(new Uint32Array([1]).buffer)[0] === 1;"


def _eval(source: str, memory: int = ex.HEAP_BYTES):
    ctx = quickjs.Context()
    ctx.set_memory_limit(memory)
    started = time.process_time()
    ctx.eval(source)
    return ctx, time.process_time() - started


@unittest.skipUnless(quickjs, "pip quickjs 1.19.4 stands in for the admission engine; the Node check does not")
class QuickJSInitTest(unittest.TestCase):
    def test_blob_round_trips_through_the_runtime_decoder(self):
        big_endian = RUNTIME.read_text(encoding="utf-8").replace(_LE_LINE, "const CN_LE = false;")
        self.assertIn("const CN_LE = false;", big_endian)
        for length in (0, 4, 8, 12, 400, 4096, 4100):
            blob = bytes((index * 17 + length) & 255 for index in range(length))
            if length >= 8:
                blob = blob[:-8] + b"\xff" * 4 + b"\0" * 4
            text = ex.encode_blob(blob)
            self.assertEqual(len(text), length // 4 * 5)
            self.assertLessEqual(set(text), set(ex.Z85_ALPHABET))
            self.assertNotIn('"', ex.Z85_ALPHABET)
            self.assertNotIn("\\", ex.Z85_ALPHABET)
            self.assertEqual(_z85_decode(text), blob)
            for runtime in (None, big_endian):
                ctx, _ = _eval(_script(blob, [], runtime))
                self.assertIsNone(ctx.eval("CN_ERR"))
                self.assertEqual(bytes(json.loads(ctx.eval("JSON.stringify(Array.from(cnBytes_(CASHNN_BLOB)))"))), blob)
        with self.assertRaisesRegex(ex.ExportError, "4-byte words"):
            ex.encode_blob(b"abc")

    def test_both_byte_orders_load_the_same_tensors(self):
        rng = np.random.default_rng(3)
        q = rng.integers(-127, 128, size=(64, 70)).astype(np.int8)
        scales = rng.uniform(1e-3, 1e-1, size=64).astype("<f4")
        f32 = rng.standard_normal(33).astype("<f4")
        blob, tensors = _layout([
            ["m", "i8", [64, 70], q.tobytes(), scales.tobytes()],
            ["p", "u8", [13], bytes(range(13))],
            ["f", "f32", [33], f32.tobytes()],
        ])
        self.assertEqual([row[3] % 4 for row in tensors if row[1] == "f32"], [0])
        big_endian = RUNTIME.read_text(encoding="utf-8").replace(_LE_LINE, "const CN_LE = false;")
        seen = []
        for runtime in (None, big_endian):
            ctx, _ = _eval(_script(blob, tensors, runtime))
            self.assertIsNone(ctx.eval("CN_ERR"))
            got = json.loads(ctx.eval(
                "JSON.stringify({q: Array.from(CN_W.m.q), s: Array.from(CN_W.m.scale), p: Array.from(CN_W.p), "
                "f: Array.from(CN_W.f)})"
            ))
            self.assertEqual(got["q"], q.ravel().tolist())
            self.assertEqual(got["s"], scales.astype(np.float64).tolist())
            self.assertEqual(got["p"], list(range(13)))
            self.assertEqual(got["f"], f32.astype(np.float64).tolist())
            x = rng.standard_normal(70).tolist()
            bias = [0.25] * 64
            out = json.loads(ctx.eval(f"JSON.stringify(cnLinear_(CN_W.m, {json.dumps(bias)}, {json.dumps(x)}, 64, 70))"))
            want = 0.25 + (q.astype(np.float64) * scales.astype(np.float64)[:, None]) @ np.array(x)
            self.assertLess(float(np.max(np.abs(np.array(out) - want))), 1e-12)
            seen.append(got)
        self.assertEqual(seen[0], seen[1])

    def test_bad_blob_still_defines_act(self):
        # A catchable load error must not fail evaluation. Admission init_failed is the
        # uncatchable time interrupt, which the init check is what rejects.
        good = ex.encode_blob(bytes(range(8)))
        for bad in ("~" + good[1:], good[:3] + "\u00e9" + good[4:], good[:7] + "\u4e00" + good[8:], good[:-1]):
            source = _script(bytes(range(8)), [["t", "u8", [8], 0]]).replace(good, bad)
            ctx, _ = _eval(source)
            self.assertEqual(ctx.eval("typeof act"), "function")
            self.assertEqual(ctx.eval("CN_W === null"), True)
            self.assertEqual(ctx.eval("CN_ERR"), "blob")
            view = ex.opening_view()
            action = json.loads(ctx.eval(f"JSON.stringify(act({json.dumps(view)}))"))
            self.assertTrue(ex._is_legal(view, action), action)

    def _gate(self, source: str, views: int = 1, sample: int = 20, runs: int = 3) -> dict:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "candidate.js"
            path.write_text(source, encoding="utf-8")
            return ex.init_check(path, ex.timing_views()[:views], ex.collect_views(sample, ex.ACT_SEED), runs=runs)

    def test_reference_is_admitted_poker_v10(self):
        self.assertEqual(ex.admitted_reference(), ex.ADMITTED_REFERENCE)
        data = ex.ADMITTED_REFERENCE.read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), ex.ADMITTED_SHA256)
        self.assertEqual(len(data), ex.ADMITTED_BYTES)
        ctx, _ = _eval(data.decode("utf-8"))
        view = ex.opening_view()
        self.assertTrue(ex._is_legal(view, json.loads(ctx.eval(f"JSON.stringify(act({json.dumps(view)}))"))))
        with tempfile.TemporaryDirectory() as tmp:
            edited = Path(tmp) / "v10.js"
            edited.write_bytes(data.replace(b"NOT A TIP", b"NOT A TIQ", 1))
            with mock.patch.object(ex, "ADMITTED_REFERENCE", edited):
                with self.assertRaisesRegex(ex.ExportError, "not admitted poker v10"):
                    ex.admitted_reference()

    def test_admitted_v10_passes_its_own_gate(self):
        init = self._gate(ex.ADMITTED_REFERENCE.read_text(encoding="utf-8"), views=3, sample=ex.ACT_SAMPLE, runs=5)
        self.assertTrue(init["pass"], init["failures"])
        for key in ("init_ratio", "act_max_ratio", "act_mean_ratio"):
            self.assertAlmostEqual(init[key], 1.0, delta=ex.ADMITTED_RATIO_MAX - 1.0 + 0.1, msg=key)
        self.assertEqual(init["seats_results"], ["loaded"] * ex.INIT_SEATS)

    def test_gate_rejects_the_rejected_files_blob(self):
        # The blob size and loader of the three cash24 files admission rejected.
        blob, tensors = _layout(_full_parts())
        self.assertEqual(len(blob), 2_331_648 + FULL_I8_ROWS * 4 + FULL_U8 + FULL_F32 * 4)
        init = self._gate(_script(blob, tensors))
        self.assertFalse(init["pass"])
        self.assertGreater(init["bytes"], 2 * ex.ADMITTED_BYTES)
        self.assertGreater(init["init_ratio"], 2.0)
        self.assertLess(init["memory_used_bytes"], ex.HEAP_BYTES / 4)
        self.assertEqual(len(init["failures"]), 2, init["failures"])
        self.assertIn("more than admitted poker v10's", init["failures"][0])
        self.assertIn("load takes", init["failures"][1])

    def test_gate_rejects_a_small_file_that_loads_slowly(self):
        slow = _script(*_layout([["t", "u8", [4], b"\1\2\3\4"]])) + ';cnBytes_("0".repeat(5000000));\n'
        init = self._gate(slow)
        self.assertFalse(init["pass"])
        self.assertLess(init["bytes"], ex.ADMITTED_BYTES)
        self.assertGreater(init["init_ratio"], 1.5)
        self.assertEqual(len(init["failures"]), 1, init["failures"])
        self.assertIn("load takes", init["failures"][0])

    def test_gate_rejects_a_file_that_acts_slowly(self):
        slow = _script(*_layout([["t", "u8", [4], b"\1\2\3\4"]])) + (
            ';var __slow = "0".repeat(2500000), __inner = act;\n'
            "act = function (view) { cnBytes_(__slow); return __inner(view); };\n"
        )
        init = self._gate(slow, views=3)
        self.assertFalse(init["pass"])
        self.assertLess(init["init_ratio"], ex.ADMITTED_RATIO_MAX)
        self.assertGreater(init["act_max_ratio"], 1.5)
        self.assertGreater(init["act_mean_ratio"], 2.0)
        self.assertEqual(len(init["failures"]), 2, init["failures"])
        self.assertIn("slowest act", init["failures"][0])
        self.assertIn("on average", init["failures"][1])
        self.assertTrue(all(row["legal"] for row in init["act"]), init["act"])

    def test_export_runs_the_gate_and_writes_nothing_when_it_fails(self):
        torch.set_num_threads(2)
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp) / "cash-test"
            # The cut docs/poker/DESIGN_cash_nn_trainer.md section 17 recommends: width 128, 2 blocks,
            # a 1-layer 16-wide history transformer.
            make_run(run_dir, "smoke", seed=3, blocks=2, token_width=16, token_layers=1, token_heads=2, mc_samples=64)
            out = Path(tmp) / "cut.js"
            summary = ex.export(run_dir / "final.pt", out, check=0, policy="greedy")
            self.assertEqual(summary["weights"], "f32")
            init = summary["init"]
            self.assertTrue(init["pass"], init["failures"])
            for key in ("init_ratio", "act_max_ratio", "act_mean_ratio"):
                self.assertLess(init[key], ex.ADMITTED_RATIO_MAX, key)
            self.assertLess(init["bytes"], ex.ADMITTED_BYTES)
            self.assertEqual(init["sample_illegal"], 0)
            self.assertEqual(init["act_sample"], ex.ACT_SAMPLE)
            self.assertTrue(all(row["legal"] for row in init["act"]), init["act"])
            self.assertEqual([row["view"].split(",")[0] for row in init["act"]], ["opening 6-max preflop", "flop", "river"])

            passing, failing = {"pass": True, "failures": []}, {"pass": False, "failures": ["forced"]}
            second = Path(tmp) / "second.js"
            with mock.patch.object(ex, "init_check", side_effect=[failing, passing]) as gate:
                summary = ex.export(run_dir / "final.pt", second, check=0)
            self.assertEqual(gate.call_count, 2)
            self.assertEqual(summary["weights"], "f16")
            with mock.patch.object(ex, "init_check", side_effect=[passing]):
                self.assertEqual(ex.export(run_dir / "final.pt", Path(tmp) / "int8.js", check=0, weights="int8")["weights"],
                                 "int8")

            blocked, report = Path(tmp) / "blocked.js", Path(tmp) / "blocked.json"
            with mock.patch.object(ex, "init_check", return_value={**ex.init_check(out), "pass": False, "failures": ["forced"]}):
                with self.assertRaises(ex.ExportInitError):
                    ex.export(run_dir / "final.pt", blocked, check=0)
                printed = io.StringIO()
                with self.assertRaisesRegex(SystemExit, "forced; nothing was written"), redirect_stdout(printed):
                    ex.main(["--ckpt", str(run_dir / "final.pt"), "--out", str(blocked), "--check", "0",
                             "--report", str(report)])
            self.assertIn("against admitted poker v10", printed.getvalue())
            self.assertIn("failures: forced", printed.getvalue())
            self.assertFalse(blocked.exists())
            self.assertEqual(json.loads(report.read_text(encoding="utf-8"))["init"]["failures"], ["forced"])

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
            ctx, _ = _eval(out.read_text(encoding="utf-8") + probe)
            view = ex.opening_view()
            probe_fn = ctx.get("__probe")
            got = json.loads(probe_fn(ctx.parse_json(json.dumps(view))))
            self.assertTrue(got["ready"], got["err"])
            self.assertIsNone(got["threw"], got["threw"])
            self.assertEqual(got["action"], got["act"])
            self.assertTrue(ex._is_legal(view, got["action"]), got["action"])
            empty = json.loads(probe_fn(ctx.parse_json("{}")))
            self.assertIsInstance(empty["act"], dict)
            self.assertIn("type", empty["act"])

if __name__ == "__main__":
    unittest.main()
