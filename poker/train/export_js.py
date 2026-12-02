"""Export a `poker.train` cash-nn checkpoint to one AGX `act(view)` JavaScript file.

    python -m poker.train.export_js --ckpt runs/cash24/final.pt --out export/cash24_final.js

`--ckpt` takes `final.pt`, `best.pt`, `latest.pt`, or a bare `snapshots/sNNN.pt`.
A snapshot holds only weights; its configuration comes from the run directory's
`config.json` (found next to `snapshots/`) or from `--config`.

The output is a new, self-contained script: the leak-free encoder from
`features.py`, the discrete actions from `actions.py`, the strength features
from `equity.py` and `fasteval.py`, and the policy path of `PolicyValueNet`
(the value head is not exported), all ported to plain JavaScript in
`export_runtime.js`, with the weights inlined as one base85 blob. It never
writes `runscript.js`, never posts anything, and is not a tip.

Weights: float32, the large Linear matrices as float16, or the large Linear
matrices as int8 with one float32 scale per output row (the JS multiplies each
row's dot product by its scale). Every other tensor stays float32. `--weights
auto` (default) keeps the choices no larger than admitted poker v10 (below),
in that order, or int8 alone when none is, and writes the first that passes
the gate. The full24h network (2.55 M parameters) is 3.4 MB even as int8; the
gate rejects it.

Policy: `--policy sample` (default) draws from the masked softmax with
`Math.random()`, the stochastic policy that self-play and `evaluate.py` play;
`--policy greedy` plays the argmax.

Check (`--check N`, default 1000; needs `node`): N `poker.sim` decisions at 4,
5, and 6 seats are encoded by `features.Encoder` + `selfplay.quantize` and run
through `PolicyValueNet` holding exactly the weights the file stores, and
through the exported file in Node. The JS runs in float64, so it is compared
with the same module evaluated in float64 (`PORT_TOL`, near machine precision)
and in float32 as self-play runs it (`LOGIT_TOL`, `PROB_TOL`). The export is
written only if the float16 inputs match exactly, both comparisons hold,
greedy and sampled (same uniform) choices and their decoded actions agree, and
every action is legal. For float16 or int8 exports the report also gives the
drift from the checkpoint's float32 weights.

Gate (needs `pip install quickjs==1.19.4`; `--skip-init-check` skips it): the
Node check never runs the admission engine. Three cash24 files passed it and
failed rsi-poker-4.1 admission with init_failed (sha256 730b8586..., c25b7c72...,
71cb483c...); the last also passed this exporter's earlier gate, a CPU ratio
against the c25b7c72 loader. The gate now holds the file to what official
admission has passed: `export_admitted_v10.js`, a byte copy of MAIN poker
version 10 (sha256 9fb1d1cd..., `ADMITTED_SHA256`), the largest and
slowest-loading poker file admitted, which then played official jobs with 0
decision faults. Both files run in pip quickjs under the 128 MiB heap limit,
interleaved on the same machine, so the comparison does not depend on how fast
it is. Each CPU bound is `ADMITTED_RATIO_MAX` (1.05) times v10's, the spread of
v10 timed against itself. The file must:

- be no larger than v10 (`ADMITTED_BYTES`);
- load its weights and define `act` within v10's top-level CPU, the median of
  interleaved loads;
- stay within v10's CPU on its slowest `act` among the 6-max opening view and
  the longest flop and river histories of a fixed sample, and within v10's
  mean CPU per `act` over a fixed sample of `poker.sim` views;
- return legal actions on all of them.

The report adds, for both files, mean act CPU times `GAME_DECISIONS` (v10's
official jobs made 266-281 decisions per 240 hands) against the 20 s per-seat
CPU budget, and whether `INIT_SEATS` contexts loading at once in one process,
each under `set_time_limit(INIT_S / PLATFORM_QUICKJS_FACTOR)`, all finished.
That limit reads clock(), the CPU of the whole process, so concurrent contexts
are charged for each other. On the machine the gate was written on, that
simulation finished admitted poker v9, v10, and v11 and none of the three
rejected files, though c25b7c72 and 71cb483c each loaded alone within it. It is a
hypothesis about admission, not a measurement of it, and does not gate. All
timings are on the exporting machine, not agx.cool.

The same checkpoint and flags always produce the same bytes.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import importlib.util
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch

from poker.sim import CashTable
from poker.train import actions as act
from poker.train import equity
from poker.train.checkpoint import load
from poker.train.config import TrainConfig
from poker.train.features import (
    ENCODING_VERSION,
    GLOBAL_DIM,
    MAX_TOKENS,
    SCALAR_DIM,
    SEAT_DIM,
    STRENGTH_DIM,
    TOKEN_CODES,
    TOKEN_DIM,
    Encoder,
)
from poker.train.model import ModelConfig, PolicyValueNet, batch_to_tensors, build_model
from poker.train.selfplay import NET_KEYS, quantize
from poker.train.train import make_model_config

RUNTIME = Path(__file__).resolve().parent / "export_runtime.js"
# MAIN poker version 10 (poker/runscript.js at 042dbe8), byte for byte. It must not be edited.
ADMITTED_REFERENCE = Path(__file__).resolve().parent / "export_admitted_v10.js"
ADMITTED_SHA256 = "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc"
ADMITTED_BYTES = 1_184_992
# v10 timed against itself lands within 0.96-1.03.
ADMITTED_RATIO_MAX = 1.05
EXPORT_FORMAT = "poker.train cash-nn js v2"
AGX_SOURCE_CAP = 4096 * 1024
Z85_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-:+=^!/*?&<>()[]{}@%$#"
# rsi-poker-4.1 limits. PLATFORM_QUICKJS_FACTOR is what runner rsi-quickjs-2
# charged over this quickjs package on the same calls (tank/scripted/engine/constants.py).
INIT_S = 2.0
ACT_S = 0.2
SEAT_CPU_S = 20.0
HEAP_BYTES = 128 * 2**20
PLATFORM_QUICKJS_FACTOR = 3.2
INIT_SEATS = 6
GAME_DECISIONS = 270
ACT_SAMPLE = 100
ACT_SEED = 20261203
WEIGHT_CHOICES = ("auto", "f32", "f16", "int8")
POLICY_CHOICES = ("sample", "greedy")
COMPACT_MIN_NUMEL = 16384
NOT_EXPORTED = ("value_head.",)
CHECK_SEED = 20261202
PORT_TOL = 1e-9
LOGIT_TOL = 1e-4
PROB_TOL = 1e-4

METHOD = """/* METHOD
Category: Neural policy (poker.train cash-nn v1: residual MLP {width} x {blocks} blocks + {layers}-layer action-history transformer, {actions} discrete actions), {policy}, weights inlined ({weights}). Not a tip.
Approach: the poker.train leak-free encoder in JS (own cards and public state only; equity with the trainer's fixed common-random-number table); legal mask over fold, check/call, {raises} pot-fraction raises, all-in; {choice}. Stateless per decision. A throw or non-finite logit returns a passive legal action.
Data & training: league self-play PPO on poker.sim (rsi-poker-4.1 cash, blinds 100/200, 10000 refill); no external data. No Nash-equilibrium or exploitability claim.
Source: {source}, exported by python -m poker.train.export_js.
END */
"""

DRIVER = r"""
const fs = require('fs');
const [modulePath, viewsPath, usPath, outPath] = process.argv.slice(2);
const t0 = process.hrtime.bigint();
const m = require(modulePath);
const loadMs = Number(process.hrtime.bigint() - t0) / 1e6;
if (!m.ready_()) {
  fs.writeFileSync(outPath, JSON.stringify({error: 'weights did not load: ' + m.loadError_()}));
  process.exit(0);
}
const views = JSON.parse(fs.readFileSync(viewsPath, 'utf8'));
const us = JSON.parse(fs.readFileSync(usPath, 'utf8'));
const rows = views.map((v, i) => {
  try {
    const d = m.decide_(v, -1);
    const sampled = m.pick_(d.probs, d.enc.legal, us[i]);
    return {
      scalars: d.enc.scalars, cls: d.enc.cls, tokens: d.enc.tokens, legal: d.enc.legal, logits: d.logits,
      probs: d.probs, greedy: d.index, greedyAction: d.action, sampled: sampled,
      sampledAction: m.decode_(sampled, v, d.enc.targets),
    };
  } catch (e) {
    return {error: String((e && e.stack) || e)};
  }
});
const acts = [], times = [];
for (const v of views) {
  const a = process.hrtime.bigint();
  acts.push(m.act(v));
  times.push(Number(process.hrtime.bigint() - a) / 1e6);
}
fs.writeFileSync(outPath, JSON.stringify({loadMs, rows, acts, times}));
"""

QUICKJS_DRIVER = r"""
import json, statistics, sys, threading, time
import quickjs

path, reference_path, views_path, sample_path, out_path = sys.argv[1:6]
runs, heap, seats, seat_limit = int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), float(sys.argv[9])
# Index 0 is admitted poker v10, index 1 the candidate.
sources = [open(reference_path, encoding="utf-8").read(), open(path, encoding="utf-8").read()]
LOADED = ["typeof act === 'function'", "typeof act === 'function' && (typeof CN_W === 'undefined' || CN_W !== null)"]
views = json.load(open(views_path, encoding="utf-8"))
sample = json.load(open(sample_path, encoding="utf-8"))


def context(time_limit=None):
    ctx = quickjs.Context()
    ctx.set_memory_limit(heap)
    if time_limit is not None:
        ctx.set_time_limit(time_limit)
    return ctx


loads, contexts = [[], []], [None, None]
for _ in range(runs):
    for index, text in enumerate(sources):
        ctx = context()
        started = time.process_time()
        ctx.eval(text)
        loads[index].append(time.process_time() - started)
        contexts[index] = ctx
loaded = [bool(ctx.eval(check)) for ctx, check in zip(contexts, LOADED)]
out = {"loads": loads, "loaded": loaded, "error": contexts[1].eval("typeof CN_ERR === 'undefined' ? null : CN_ERR"),
       "memory": contexts[1].memory()["memory_used_size"]}

if all(loaded):
    calls = []
    for ctx in contexts:
        ctx.eval("globalThis.__exportGateAct = function (s) { return JSON.stringify(act(JSON.parse(s))); };")
        calls.append(ctx.get("__exportGateAct"))

    def timed(index, payload):
        started = time.process_time()
        try:
            action = json.loads(calls[index](payload))
        except quickjs.JSException as exc:
            action = {"threw": str(exc).splitlines()[0]}
        return time.process_time() - started, action

    worst, actions = [[], []], []
    for view in views:
        payload = json.dumps(view)
        seconds = [[], []]
        for _ in range(3):
            for index in (0, 1):
                spent, action = timed(index, payload)
                seconds[index].append(spent)
        worst[0].append(statistics.median(seconds[0]))
        worst[1].append(statistics.median(seconds[1]))
        actions.append(action)
    totals, sample_actions = [0.0, 0.0], []
    for view in sample:
        payload = json.dumps(view)
        for index in (0, 1):
            spent, action = timed(index, payload)
            totals[index] += spent
        sample_actions.append(action)
    out.update({"acts": worst, "actions": actions, "means": [total / len(sample) for total in totals],
                "sample_actions": sample_actions})


def simulate(text, check):
    results = [None] * seats
    barrier = threading.Barrier(seats)

    def seat(index):
        ctx = context(seat_limit)
        barrier.wait()
        try:
            ctx.eval(text)
            results[index] = "loaded" if ctx.eval(check) else "loaded without act or weights"
        except quickjs.JSException as exc:
            results[index] = str(exc).splitlines()[0]

    threads = [threading.Thread(target=seat, args=(index,)) for index in range(seats)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return results


out["seats"] = [simulate(text, check) for text, check in zip(sources, LOADED)]
with open(out_path, "w", encoding="utf-8") as handle:
    json.dump(out, handle)
"""


class ExportError(RuntimeError):
    pass


class ExportCheckError(ExportError):
    def __init__(self, report: dict) -> None:
        super().__init__("JS-vs-PyTorch check failed: " + "; ".join(report["failures"]))
        self.report = report


class ExportInitError(ExportError):
    def __init__(self, init: dict, check: dict | None) -> None:
        super().__init__("QuickJS init check failed: " + "; ".join(init["failures"]))
        self.init = init
        self.check = check


@dataclass
class Source:
    path: Path
    weights: dict
    cfg: TrainConfig
    model_config: ModelConfig
    provenance: dict


@dataclass
class Rendered:
    text: str
    weights: str
    exported: dict = field(repr=False)

    @property
    def size(self) -> int:
        return len(self.text.encode("utf-8"))


# ------------------------------------------------------------------ loading


def _config_from_file(path: Path) -> tuple[dict, dict | None]:
    if path.suffix == ".pt":
        meta = load(path).get("meta") or {}
        if "config" not in meta:
            raise ExportError(f"{path} has no saved config")
        return meta["config"], meta.get("model_config")
    payload = json.loads(path.read_text(encoding="utf-8"))
    if "config" in payload and isinstance(payload["config"], dict):
        return payload["config"], payload.get("model_config")
    return payload, None


def load_source(ckpt: str | Path, config: str | Path | None = None) -> Source:
    """Weights, training config, and model shape for a checkpoint or a bare snapshot."""
    path = Path(ckpt)
    if not path.is_file():
        raise ExportError(f"{path} does not exist")
    payload = load(path)
    if isinstance(payload, dict) and "learner" in payload:
        weights = payload["learner"]["model"]
        meta = payload.get("meta") or {}
        kind = "checkpoint"
    elif isinstance(payload, dict) and payload and all(isinstance(value, torch.Tensor) for value in payload.values()):
        weights, meta, kind = payload, {}, "snapshot"
    else:
        raise ExportError(f"{path} is neither a poker.train checkpoint nor a snapshot state_dict")

    cfg_dict = model_dict = None
    if config is not None:
        cfg_dict, model_dict = _config_from_file(Path(config))
        found = "--config"
    elif "config" in meta:
        cfg_dict, model_dict = meta["config"], meta.get("model_config")
        found = "checkpoint meta"
    else:
        found = None
        for candidate in (path.parent / "config.json", path.parent.parent / "config.json"):
            if candidate.is_file():
                cfg_dict, model_dict = _config_from_file(candidate)
                found = "run config.json"
                break
    if cfg_dict is None:
        raise ExportError(
            f"{path} carries no config and no run-dir config.json was found; "
            "pass --config runs/<run>/config.json (or a final.pt / latest.pt of the same run)"
        )
    cfg = TrainConfig.from_dict(cfg_dict)
    if cfg.arch != "mlp":
        raise ExportError(f"{path} is a cash-rnn ({cfg.arch}) checkpoint; export it with python -m poker.train.export_rnn")
    model_config = ModelConfig(**model_dict) if model_dict else make_model_config(cfg)

    if meta.get("encoding_version", ENCODING_VERSION) != ENCODING_VERSION:
        raise ExportError(f"checkpoint encoding_version {meta['encoding_version']} != encoder {ENCODING_VERSION}")
    expected = (SCALAR_DIM, TOKEN_DIM, MAX_TOKENS, act.num_actions(cfg.raise_fractions))
    actual = (model_config.scalar_dim, model_config.token_dim, model_config.max_tokens, model_config.num_actions)
    if actual != expected:
        raise ExportError(f"model shape {actual} does not match the encoder and action set {expected}")
    if model_config.width % 2 or model_config.token_width % model_config.token_heads:
        raise ExportError("width must be even and token_width divisible by token_heads")
    try:
        build_model(model_config).load_state_dict(weights)
    except RuntimeError as exc:
        raise ExportError(f"weights do not fit the configured model: {exc}") from exc

    state = meta.get("state") or {}
    provenance = {
        "file": path.name,
        "kind": kind,
        "config_from": found,
        "preset": cfg.preset,
        "parameters": int(sum(tensor.numel() for tensor in weights.values())),
        "weights_sha256": weights_sha256(weights),
    }
    for key in ("updates", "version", "hands", "decisions"):
        if key in state:
            provenance[key] = int(state[key])
    if "elapsed" in state:
        provenance["elapsed_hours"] = round(float(state["elapsed"]) / 3600.0, 4)
    best = meta.get("best_eval")
    if isinstance(best, dict) and "score" in best:
        provenance["best_eval"] = {"name": best.get("name"), "score": round(float(best["score"]), 3)}
    return Source(path, weights, cfg, model_config, provenance)


def weights_sha256(weights: dict) -> str:
    """sha256 over each tensor's name and little-endian float32 bytes, in state_dict order."""
    digest = hashlib.sha256()
    for name, tensor in weights.items():
        digest.update(name.encode("utf-8"))
        digest.update(np.ascontiguousarray(tensor.detach().cpu().float().numpy(), dtype="<f4").tobytes())
    return digest.hexdigest()


# ---------------------------------------------------------------- encoding


def _compact(name: str, tensor: torch.Tensor) -> bool:
    return tensor.ndim == 2 and tensor.numel() >= COMPACT_MIN_NUMEL and name.endswith(".weight") and "embedding" not in name and "token_codes" not in name


def int8_rows(tensor: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """Symmetric int8 per output row: q in [-127, 127], scale = row max |w| / 127."""
    absmax = tensor.abs().amax(dim=1)
    scale = torch.where(absmax > 0, absmax / 127.0, torch.ones_like(absmax)).float()
    q = torch.round(tensor / scale[:, None]).clamp(-127, 127).to(torch.int8)
    return q, scale


def priority_order(samples: int) -> np.ndarray:
    """Row s lists all 52 cards in the order `equity.postflop_strength` draws them for sample s."""
    priorities = equity._priorities(samples)
    if np.any(np.diff(np.sort(priorities, axis=1), axis=1) == 0):
        raise ExportError("equity priority table has ties; the draw order is not unique")
    return np.argsort(priorities, axis=1, kind="stable").astype(np.uint8)


def encode_tensors(source: Source, weights: str) -> tuple[list, bytes, dict]:
    """Blob manifest, blob bytes, and the policy tensors exactly as the JS file computes with them.

    float32 data starts on a 4-byte boundary so the JS can view it in place, and the
    blob is padded to whole 4-byte words. An int8 matrix is exported as q * scale in
    float64, which is exact and is what the JS's per-row `scale * (q . x)` computes.
    """
    manifest: list = []
    chunks: list[bytes] = []
    exported: dict[str, torch.Tensor] = {}
    offset = 0

    def put(data: bytes, align: int = 1) -> int:
        nonlocal offset
        pad = -offset % align
        if pad:
            chunks.append(b"\0" * pad)
            offset += pad
        start = offset
        chunks.append(data)
        offset += len(data)
        return start

    for name, tensor in source.weights.items():
        if name.startswith(NOT_EXPORTED):
            continue
        t = tensor.detach().cpu().float().contiguous()
        shape = list(t.shape)
        if weights == "f32" or not _compact(name, t):
            manifest.append([name, "f32", shape, put(t.numpy().astype("<f4").tobytes(), 4)])
            exported[name] = t.clone()
        elif weights == "f16":
            half = t.half()
            manifest.append([name, "f16", shape, put(half.numpy().astype("<f2").tobytes(), 2)])
            exported[name] = half.float()
        else:
            q, scale = int8_rows(t)
            start = put(q.numpy().astype("i1").tobytes())
            manifest.append([name, "i8", shape, start, put(scale.numpy().astype("<f4").tobytes(), 4)])
            exported[name] = q.double() * scale.double()[:, None]
    preflop = equity.preflop_table().astype("<f4")
    percentile = equity.preflop_percentile().astype("<f4")
    perm = priority_order(source.cfg.mc_samples)
    manifest.append(["table.preflop", "f32", list(preflop.shape), put(preflop.tobytes(), 4)])
    manifest.append(["table.percentile", "f32", list(percentile.shape), put(percentile.tobytes(), 4)])
    manifest.append(["table.perm", "u8", list(perm.shape), put(perm.tobytes())])
    put(b"", 4)
    return manifest, b"".join(chunks), exported


def encode_blob(blob: bytes) -> str:
    """Each little-endian uint32 word as 5 base-85 digits, most significant first, in the Z85 alphabet."""
    if len(blob) % 4:
        raise ExportError("blob length is not a whole number of 4-byte words")
    words = np.frombuffer(blob, dtype="<u4").astype(np.uint64)
    digits = np.empty((words.size, 5), dtype=np.uint8)
    for place in range(4, -1, -1):
        digits[:, place] = words % 85
        words //= 85
    return np.frombuffer(Z85_ALPHABET.encode("ascii"), dtype=np.uint8)[digits].tobytes().decode("ascii")


def _runtime_text() -> str:
    return RUNTIME.read_text(encoding="utf-8").replace("\r\n", "\n")


def render(source: Source, policy: str, weights: str) -> Rendered:
    if policy not in POLICY_CHOICES:
        raise ExportError(f"policy must be one of {POLICY_CHOICES}")
    manifest, blob, exported = encode_tensors(source, weights)
    mc = source.model_config
    labels = {"f32": "float32", "f16": "float16 large matrices", "int8": "int8 per-row large matrices"}
    meta = {
        "format": EXPORT_FORMAT,
        "policy": policy,
        "weights": weights,
        "encoding_version": ENCODING_VERSION,
        "dims": {
            "scalar": SCALAR_DIM, "global": GLOBAL_DIM, "seat": SEAT_DIM, "strength": STRENGTH_DIM,
            "max_tokens": MAX_TOKENS, "token": TOKEN_DIM, "token_codes": list(TOKEN_CODES),
        },
        "model": mc.to_dict(),
        "fractions": [float(fraction) for fraction in source.cfg.raise_fractions],
        "mc_samples": int(source.cfg.mc_samples),
        "source": source.provenance,
        "tensors": manifest,
    }
    header = METHOD.format(
        width=mc.width, blocks=mc.blocks, layers=mc.token_layers, actions=mc.num_actions,
        policy="sampled" if policy == "sample" else "greedy", weights=labels[weights],
        raises=len(source.cfg.raise_fractions), source=source.provenance["file"],
        choice="action drawn from the masked softmax" if policy == "sample" else "argmax of the masked logits",
    )
    text = (
        header
        + "const CASHNN_META = " + json.dumps(meta, sort_keys=True, separators=(",", ":")) + ";\n"
        + 'const CASHNN_BLOB = "' + encode_blob(blob) + '";\n'
        + _runtime_text()
    )
    return Rendered(text=text, weights=weights, exported=exported)


def renderings(source: Source, policy: str, weights: str, allow_oversize: bool) -> list[Rendered]:
    """The files `export` may write, most precise first: for `auto`, every choice no larger than
    admitted poker v10, or int8 alone when none is."""
    if weights not in WEIGHT_CHOICES:
        raise ExportError(f"weights must be one of {WEIGHT_CHOICES}")
    if weights == "auto":
        if allow_oversize:
            return [render(source, policy, "f32")]
        options = [render(source, policy, choice) for choice in ("f32", "f16", "int8")]
        within = [rendered for rendered in options if rendered.size <= ADMITTED_BYTES]
        if within:
            return within
        if options[-1].size <= AGX_SOURCE_CAP:
            return options[-1:]
        raise ExportError(f"even int8 weights give {options[-1].size / 1024:.0f} KiB > {AGX_SOURCE_CAP // 1024} KiB")
    rendered = render(source, policy, weights)
    if rendered.size > AGX_SOURCE_CAP and not allow_oversize:
        raise ExportError(
            f"{weights} export is {rendered.size / 1024:.0f} KiB > the {AGX_SOURCE_CAP // 1024} KiB AGX source cap; "
            "use --weights auto or int8, or pass --allow-oversize"
        )
    return [rendered]


def render_within_cap(source: Source, policy: str, weights: str, allow_oversize: bool) -> Rendered:
    return renderings(source, policy, weights, allow_oversize)[0]


# ------------------------------------------------------------------- check

_STYLES = {
    "mixed": (0.10, 0.60, 0.25, 0.03),
    "long": (0.00, 0.80, 0.20, 0.00),
    "aggressive": (0.15, 0.30, 0.45, 0.10),
}


def _choose(mask: np.ndarray, style: str, rng: random.Random) -> int:
    fold, passive, raises, allin = _STYLES[style]
    sized = mask.size - 3
    weights = np.zeros(mask.size)
    weights[act.FOLD] = fold
    weights[act.CHECK_CALL] = passive
    if style == "long":
        weights[act.RAISE0] = raises
    else:
        weights[act.RAISE0:act.RAISE0 + sized] = raises / sized
    weights[-1] = allin
    weights = np.where(mask, weights, 0.0)
    if weights.sum() <= 0:
        weights = mask.astype(float)
    roll = rng.random() * weights.sum()
    return int(min(np.searchsorted(np.cumsum(weights), roll, side="right"), mask.size - 1))


def collect_views(count: int, seed: int = CHECK_SEED, fractions=act.DEFAULT_RAISE_FRACTIONS) -> list[dict]:
    """`poker.sim` decisions at 4, 5, and 6 seats under fixed public-facts choosers, JSON round-tripped."""
    rng = random.Random(seed)
    tables = {seats: CashTable(seats=seats, seed=seed + seats, first_button=seats - 1) for seats in (4, 5, 6)}
    views: list[dict] = []
    while len(views) < count:
        table = tables[rng.choices((4, 5, 6), weights=(0.2, 0.2, 0.6))[0]]
        style = rng.choices(tuple(_STYLES), weights=(0.6, 0.25, 0.15))[0]
        table.start_hand()
        while table.to_act is not None:
            obs = table.observation(table.to_act)
            if len(views) < count and rng.random() < 0.6:
                views.append(json.loads(json.dumps(obs)))
            index = _choose(act.legal_mask(obs, fractions), style, rng)
            table.act(table.to_act, act.decode(index, obs, fractions))
    return views


def _policy_logits(source: Source, weights: dict, batch: dict, dtype: torch.dtype) -> np.ndarray:
    """`policy_head` output per view, one view at a time in `dtype`, before `forward` masks it and casts to float32."""
    model: PolicyValueNet = build_model(source.model_config)
    model.to(dtype)
    model.load_state_dict(weights)
    model.eval()
    rows: list[np.ndarray] = []
    hook = model.policy_head.register_forward_hook(
        lambda module, inputs, output: rows.append(output[0].detach().double().numpy().copy())
    )
    try:
        with torch.inference_mode():
            for index in range(len(batch["legal"])):
                tensors = batch_to_tensors({key: batch[key][index:index + 1] for key in NET_KEYS})
                tensors["scalars"] = tensors["scalars"].to(dtype)
                tensors["tokens"] = tensors["tokens"].to(dtype)
                model(**tensors)
    finally:
        hook.remove()
    return np.stack(rows)


def _softmax(logits: np.ndarray, legal: np.ndarray) -> np.ndarray:
    masked = np.where(legal, logits, -np.inf)
    shifted = np.exp(masked - masked.max(axis=1, keepdims=True))
    return shifted / shifted.sum(axis=1, keepdims=True)


def _pick(probs: np.ndarray, legal: np.ndarray, u: float) -> int:
    last, total = -1, 0.0
    for index in np.flatnonzero(legal):
        last = int(index)
        total += float(probs[index])
        if u < total:
            return last
    return last


def _is_legal(view: dict, action: dict) -> bool:
    kind = action.get("type") if isinstance(action, dict) else None
    if kind not in view["legal"]:
        return False
    if kind in ("bet", "raise"):
        to = action.get("to")
        return isinstance(to, int) and not isinstance(to, bool) and view["minRaiseTo"] <= to <= view["maxRaiseTo"] - 1
    return True


def find_node(node: str | None = None) -> str:
    path = node or shutil.which("node")
    if not path:
        raise ExportError("node (Node.js 18+) is not on PATH; install it or pass --check 0 to skip the parity check")
    return path


def check_js(js_path: str | Path, source: Source, rendered: Rendered, count: int = 1000, seed: int = CHECK_SEED,
             node: str | None = None) -> dict:
    """Run the exported file in Node and PyTorch on the same `poker.sim` views and compare."""
    node = find_node(node)
    fractions = source.cfg.raise_fractions
    views = collect_views(count, seed, fractions)
    us = np.random.default_rng(seed).random(len(views))
    batch = quantize(Encoder(fractions, source.cfg.mc_samples).encode_batch(views))
    legal = batch["legal"]

    stored = {**source.weights, **rendered.exported}
    port_logits = _policy_logits(source, stored, batch, torch.float64)
    port_probs = _softmax(port_logits, legal)
    ref_logits = _policy_logits(source, stored, batch, torch.float32)
    ref_probs = _softmax(ref_logits, legal)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "driver.js").write_text(DRIVER, encoding="utf-8")
        (tmp / "views.json").write_text(json.dumps(views), encoding="utf-8")
        (tmp / "us.json").write_text(json.dumps(us.tolist()), encoding="utf-8")
        completed = subprocess.run(
            [node, str(tmp / "driver.js"), str(Path(js_path).resolve()), str(tmp / "views.json"), str(tmp / "us.json"),
             str(tmp / "out.json")],
            capture_output=True, text=True,
        )
        if completed.returncode != 0 or not (tmp / "out.json").exists():
            raise ExportError(f"node failed ({completed.returncode}): {completed.stderr.strip()[-2000:]}")
        result = json.loads((tmp / "out.json").read_text(encoding="utf-8"))
    if "error" in result:
        raise ExportError(result["error"])

    stats = {
        "feature_mismatches": 0, "feature_max_abs": 0.0, "js_errors": 0, "port_logit_max_rel": 0.0,
        "port_prob_max_abs": 0.0, "logit_max_abs": 0.0, "logit_max_rel": 0.0, "prob_max_abs": 0.0,
        "greedy_mismatches": 0, "greedy_near_ties": 0, "sampled_mismatches": 0, "sampled_near_boundary": 0,
        "action_mismatches": 0, "illegal_actions": 0,
    }
    first_error = None
    for index, (view, row) in enumerate(zip(views, result["rows"])):
        if "error" in row:
            stats["js_errors"] += 1
            first_error = first_error or row["error"]
            continue
        length = int(batch["token_mask"][index].sum())
        js_tokens = np.array(row["tokens"], dtype=np.float64).reshape(-1, TOKEN_DIM)
        js_scalars = np.array(row["scalars"], dtype=np.float64)
        if js_scalars.shape != (SCALAR_DIM,) or js_tokens.shape[0] != length:
            stats["feature_mismatches"] += SCALAR_DIM
            continue
        diffs = [np.abs(js_scalars - batch["scalars"][index].astype(np.float64)),
                 np.abs(js_tokens - batch["tokens"][index][:length].astype(np.float64)).ravel()]
        stats["feature_mismatches"] += int(sum(int((d != 0).sum()) for d in diffs))
        stats["feature_max_abs"] = max(stats["feature_max_abs"], max(float(d.max(initial=0.0)) for d in diffs))
        stats["feature_mismatches"] += int(row["cls"] != int(batch["hand_class"][index]))
        stats["feature_mismatches"] += int(not np.array_equal(np.array(row["legal"], dtype=bool), legal[index]))

        mask = legal[index]
        js_logits = np.array(row["logits"], dtype=np.float64)
        js_probs = np.array(row["probs"], dtype=np.float64)
        scale = np.maximum(np.abs(port_logits[index][mask]), 1.0)
        port_error = np.abs(js_logits - port_logits[index])[mask] / scale
        stats["port_logit_max_rel"] = max(stats["port_logit_max_rel"], float(port_error.max()))
        stats["port_prob_max_abs"] = max(stats["port_prob_max_abs"], float(np.abs(js_probs - port_probs[index]).max()))
        error = np.abs(js_logits - ref_logits[index])[mask]
        stats["logit_max_abs"] = max(stats["logit_max_abs"], float(error.max()))
        stats["logit_max_rel"] = max(stats["logit_max_rel"], float((error / np.maximum(np.abs(ref_logits[index][mask]), 1.0)).max()))
        stats["prob_max_abs"] = max(stats["prob_max_abs"], float(np.abs(js_probs - ref_probs[index]).max()))

        greedy = int(np.flatnonzero(mask)[np.argmax(port_logits[index][mask])])
        if row["greedy"] != greedy:
            gap = abs(port_logits[index][greedy] - port_logits[index][row["greedy"]])
            if gap <= 2 * PORT_TOL * float(scale.max()):
                stats["greedy_near_ties"] += 1
            else:
                stats["greedy_mismatches"] += 1
        sampled = _pick(port_probs[index], mask, float(us[index]))
        if row["sampled"] != sampled:
            boundaries = np.cumsum(port_probs[index][mask])
            if float(np.abs(boundaries - us[index]).min()) <= PORT_TOL * int(mask.sum()):
                stats["sampled_near_boundary"] += 1
            else:
                stats["sampled_mismatches"] += 1
        for key, chosen in (("greedyAction", row["greedy"]), ("sampledAction", row["sampled"])):
            if row[key] != act.decode(int(chosen), view, fractions):
                stats["action_mismatches"] += 1
            if not _is_legal(view, row[key]):
                stats["illegal_actions"] += 1
    stats["illegal_actions"] += sum(not _is_legal(view, action) for view, action in zip(views, result["acts"]))

    report = {
        "views": len(views),
        "seats": {str(seats): sum(view["seats"] == seats for view in views) for seats in (4, 5, 6)},
        "streets": {street: sum(view["street"] == street for view in views) for street in ("preflop", "flop", "turn", "river")},
        "long_histories": sum(len(view["actions"]) > MAX_TOKENS for view in views),
        **stats,
        "act_ms_mean": float(np.mean(result["times"])),
        "act_ms_max": float(np.max(result["times"])),
        "load_ms": float(result["loadMs"]),
        "tolerances": {
            "features": "exact float16", "port_float64": PORT_TOL, "float32_logit_rel": LOGIT_TOL,
            "float32_prob_abs": PROB_TOL,
        },
        "drift_vs_float32": None,
    }
    if rendered.weights != "f32":
        orig_logits = _policy_logits(source, source.weights, batch, torch.float32)
        orig_probs = _softmax(orig_logits, legal)
        tv = 0.5 * np.abs(orig_probs - ref_probs).sum(axis=1)
        orig_greedy = np.where(legal, orig_logits, -np.inf).argmax(axis=1)
        ref_greedy = np.where(legal, ref_logits, -np.inf).argmax(axis=1)
        report["drift_vs_float32"] = {
            "logit_max_abs": float(np.abs(orig_logits - ref_logits)[legal].max()),
            "prob_max_abs": float(np.abs(orig_probs - ref_probs).max()),
            "tv_mean": float(tv.mean()),
            "tv_max": float(tv.max()),
            "greedy_agreement": float((orig_greedy == ref_greedy).mean()),
        }
    failures = []
    if first_error:
        failures.append(f"{stats['js_errors']} views threw in JS, first: {first_error.splitlines()[0]}")
    if stats["feature_mismatches"]:
        failures.append(f"{stats['feature_mismatches']} float16 input values differ (max {stats['feature_max_abs']:.3g})")
    if stats["port_logit_max_rel"] > PORT_TOL or stats["port_prob_max_abs"] > PORT_TOL:
        failures.append(
            f"JS differs from the float64 PyTorch module: logits {stats['port_logit_max_rel']:.3g} (relative), "
            f"probabilities {stats['port_prob_max_abs']:.3g} > {PORT_TOL}"
        )
    if stats["logit_max_rel"] > LOGIT_TOL:
        failures.append(f"legal logits differ from float32 PyTorch by {stats['logit_max_rel']:.3g} (relative) > {LOGIT_TOL}")
    if stats["prob_max_abs"] > PROB_TOL:
        failures.append(f"probabilities differ from float32 PyTorch by {stats['prob_max_abs']:.3g} > {PROB_TOL}")
    for key in ("greedy_mismatches", "sampled_mismatches", "action_mismatches", "illegal_actions"):
        if stats[key]:
            failures.append(f"{key} {stats[key]}")
    report["failures"] = failures
    report["pass"] = not failures
    return report


def opening_view(button: int = 0) -> dict:
    """First preflop decision under the rsi-poker-4.1 cash observation: 6-max, 50/100, blinds posted, no actions yet."""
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


def timing_views(fractions=act.DEFAULT_RAISE_FRACTIONS, seed: int = CHECK_SEED) -> list[tuple[str, dict]]:
    """The opening view plus the longest-history flop and river views of a fixed `poker.sim` sample."""
    views = collect_views(300, seed, fractions)
    picked = [("opening 6-max preflop", opening_view())]
    for street in ("flop", "river"):
        candidates = [view for view in views if view["street"] == street]
        if candidates:
            longest = max(candidates, key=lambda view: len(view["actions"]))
            picked.append((f"{street}, {len(longest['actions'])} actions", longest))
    return picked


def find_quickjs() -> str:
    if importlib.util.find_spec("quickjs") is None:
        raise ExportError(
            "the init check needs pip quickjs 1.19.4 (pip install quickjs==1.19.4); "
            "pass --skip-init-check to write the file without it"
        )
    return importlib.metadata.version("quickjs")


def admitted_reference() -> Path:
    data = ADMITTED_REFERENCE.read_bytes()
    if hashlib.sha256(data).hexdigest() != ADMITTED_SHA256 or len(data) != ADMITTED_BYTES:
        raise ExportError(f"{ADMITTED_REFERENCE.name} is not admitted poker v10 (sha256 {ADMITTED_SHA256[:12]}...)")
    return ADMITTED_REFERENCE


def init_check(js_path: str | Path, views: list[tuple[str, dict]] | None = None, sample: list[dict] | None = None,
               runs: int = 5, seats: int = INIT_SEATS) -> dict:
    """Load and play the file in pip quickjs next to admitted poker v10, and hold it to v10's size, load, and act CPU."""
    version = find_quickjs()
    reference_path = admitted_reference()
    views = views if views is not None else timing_views()
    sample = sample if sample is not None else collect_views(ACT_SAMPLE, ACT_SEED)
    js_path = Path(js_path).resolve()
    seat_limit = INIT_S / PLATFORM_QUICKJS_FACTOR
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "views.json").write_text(json.dumps([view for _, view in views]), encoding="utf-8")
        (tmp / "sample.json").write_text(json.dumps(sample), encoding="utf-8")
        completed = subprocess.run(
            [sys.executable, "-c", QUICKJS_DRIVER, str(js_path), str(reference_path), str(tmp / "views.json"),
             str(tmp / "sample.json"), str(tmp / "out.json"), str(runs), str(HEAP_BYTES), str(seats), str(seat_limit)],
            capture_output=True, text=True,
        )
        if completed.returncode != 0 or not (tmp / "out.json").exists():
            raise ExportError(f"quickjs init check failed to run ({completed.returncode}): {completed.stderr.strip()[-2000:]}")
        raw = json.loads((tmp / "out.json").read_text(encoding="utf-8"))
    if not raw["loaded"][0]:
        raise ExportError("admitted poker v10 did not load in quickjs on this machine")
    size = js_path.stat().st_size
    init, reference = float(np.median(raw["loads"][1])), float(np.median(raw["loads"][0]))
    report = {
        "engine": f"pip quickjs {version}, this machine (not agx.cool)",
        "reference": f"admitted poker v10, sha256 {ADMITTED_SHA256[:12]}",
        "bytes": size,
        "reference_bytes": ADMITTED_BYTES,
        "heap_limit_bytes": HEAP_BYTES,
        "memory_used_bytes": raw["memory"],
        "init_s": raw["loads"][1],
        "reference_init_s": raw["loads"][0],
        "init_s_median": init,
        "reference_init_s_median": reference,
        "init_ratio": init / reference,
        "ratio_max": ADMITTED_RATIO_MAX,
        "seats": seats,
        "seat_time_limit_s": seat_limit,
        "seats_loaded": sum(result == "loaded" for result in raw["seats"][1]),
        "reference_seats_loaded": sum(result == "loaded" for result in raw["seats"][0]),
        "seats_results": raw["seats"][1],
        "act": [],
    }
    failures = []
    if size > ADMITTED_BYTES:
        failures.append(f"file is {size:,} bytes, more than admitted poker v10's {ADMITTED_BYTES:,}")
    if not raw["loaded"][1]:
        failures.append(f"weights or act did not load in quickjs: {raw['error']}")
    if report["init_ratio"] > ADMITTED_RATIO_MAX:
        failures.append(
            f"load takes {init * 1000:.0f} ms CPU, {report['init_ratio']:.2f}x the {reference * 1000:.0f} ms admitted "
            f"poker v10 takes on this machine (at most {ADMITTED_RATIO_MAX:g}x)"
        )
    if "acts" in raw:
        report["act"] = [
            {"view": label, "s": seconds, "reference_s": reference_s, "action": action, "legal": _is_legal(view, action)}
            for (label, view), seconds, reference_s, action in zip(views, raw["acts"][1], raw["acts"][0], raw["actions"])
        ]
        worst, reference_worst = max(raw["acts"][1]), max(raw["acts"][0])
        mean, reference_mean = raw["means"][1], raw["means"][0]
        report.update({
            "act_s_max": worst,
            "reference_act_s_max": reference_worst,
            "act_max_ratio": worst / reference_worst,
            "act_sample": len(sample),
            "act_s_mean": mean,
            "reference_act_s_mean": reference_mean,
            "act_mean_ratio": mean / reference_mean,
            "game_decisions": GAME_DECISIONS,
            "game_act_s": mean * GAME_DECISIONS,
            "reference_game_act_s": reference_mean * GAME_DECISIONS,
            "seat_cpu_s": SEAT_CPU_S,
            "sample_illegal": sum(not _is_legal(view, action) for view, action in zip(sample, raw["sample_actions"])),
        })
        if report["act_max_ratio"] > ADMITTED_RATIO_MAX:
            failures.append(
                f"slowest act takes {worst * 1000:.0f} ms CPU, {report['act_max_ratio']:.2f}x admitted poker v10's "
                f"{reference_worst * 1000:.0f} ms on the same views (at most {ADMITTED_RATIO_MAX:g}x)"
            )
        if report["act_mean_ratio"] > ADMITTED_RATIO_MAX:
            failures.append(
                f"act takes {mean * 1000:.1f} ms CPU on average, {report['act_mean_ratio']:.2f}x admitted poker v10's "
                f"{reference_mean * 1000:.1f} ms over the same {len(sample)} views (at most {ADMITTED_RATIO_MAX:g}x)"
            )
        failures += [f"illegal action {row['action']} on the {row['view']} view" for row in report["act"] if not row["legal"]]
        if report["sample_illegal"]:
            failures.append(f"{report['sample_illegal']} illegal actions over {len(sample)} sampled views")
    report["failures"] = failures
    report["pass"] = not failures
    return report


# ------------------------------------------------------------------ export


def default_out(ckpt: str | Path) -> Path:
    """`export/<run>_<name>.js`: runs/cash24/final.pt -> export/cash24_final.js, snapshots/s012.pt -> cash24_s012.js."""
    path = Path(ckpt).resolve()
    run = path.parent.parent if path.parent.name == "snapshots" else path.parent
    return Path("export") / f"{run.name}_{path.stem}.js"


def _guard_out(out: Path, force: bool) -> None:
    if out.name.lower() == "runscript.js":
        raise ExportError("refusing to write runscript.js; the exporter only writes a new file")
    if out.exists() and not force:
        raise ExportError(f"{out} already exists; pass --force to replace it")


def _write(out: Path, text: str) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    temporary = out.with_name(out.name + ".tmp")
    with open(temporary, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.replace(temporary, out)


def export(ckpt: str | Path, out: str | Path | None = None, *, config: str | Path | None = None,
           policy: str = "sample", weights: str = "auto", check: int = 1000, seed: int = CHECK_SEED,
           force: bool = False, allow_oversize: bool = False, node: str | None = None,
           quickjs_init: bool = True) -> dict:
    """Render, gate against admitted poker v10 (unless `quickjs_init` is False), check (unless
    `check` is 0), then write the file. Nothing is written if either fails."""
    source = load_source(ckpt, config)
    out = Path(out) if out is not None else default_out(ckpt)
    _guard_out(out, force)
    if check > 0:
        find_node(node)
    if quickjs_init:
        find_quickjs()
        admitted_reference()
    options = renderings(source, policy, weights, allow_oversize)
    rendered, report, init = options[0], None, None
    with tempfile.TemporaryDirectory() as tmp:
        candidate = Path(tmp) / "candidate.js"
        if quickjs_init:
            fractions = source.cfg.raise_fractions
            views, sample = timing_views(fractions), collect_views(ACT_SAMPLE, ACT_SEED, fractions)
            for rendered in options:
                _write(candidate, rendered.text)
                init = init_check(candidate, views, sample)
                if init["pass"]:
                    break
            else:
                raise ExportInitError(init, None)
        else:
            _write(candidate, rendered.text)
        if check > 0:
            report = check_js(candidate, source, rendered, count=check, seed=seed, node=node)
            if not report["pass"]:
                raise ExportCheckError(report)
    _write(out, rendered.text)
    return {
        "out": str(out),
        "bytes": rendered.size,
        "kib": round(rendered.size / 1024, 1),
        "cap_kib": AGX_SOURCE_CAP // 1024,
        "weights": rendered.weights,
        "policy": policy,
        "sha256": hashlib.sha256(rendered.text.encode("utf-8")).hexdigest(),
        "source": source.provenance,
        "check": report,
        "init": init,
    }


def _format_init(init: dict) -> str:
    line = (
        f"init check ({init['engine']}) against {init['reference']}, each at most {init['ratio_max']:g}x v10: "
        f"{init['bytes']:,} bytes (v10 {init['reference_bytes']:,}); load median {init['init_s_median'] * 1000:.0f} ms CPU, "
        f"{init['init_ratio']:.2f}x v10's {init['reference_init_s_median'] * 1000:.0f} ms; "
        f"heap {init['memory_used_bytes'] / 2**20:.1f} MiB"
    )
    extras = []
    if init["act"]:
        acts = "; ".join(
            f"{row['view']} {row['s'] * 1000:.1f} ms (v10 {row['reference_s'] * 1000:.1f}) {row['action']}" for row in init["act"]
        )
        line += (
            f"\nact CPU: {acts}; slowest {init['act_max_ratio']:.2f}x v10; mean over {init['act_sample']} views "
            f"{init['act_s_mean'] * 1000:.1f} ms, {init['act_mean_ratio']:.2f}x v10's {init['reference_act_s_mean'] * 1000:.1f} ms"
        )
        extras.append(
            f"mean act x {init['game_decisions']} decisions (v10's official jobs) = {init['game_act_s']:.1f}s CPU here "
            f"(v10 {init['reference_game_act_s']:.1f}s; per-seat budget {init['seat_cpu_s']:g}s)"
        )
    extras.append(
        f"{init['seats_loaded']}/{init['seats']} contexts loading at once under "
        f"set_time_limit({init['seat_time_limit_s']:.3f}) finished (v10 {init['reference_seats_loaded']}/{init['seats']})"
    )
    line += "\nreported, not gated: " + "; ".join(extras)
    if init["failures"]:
        line += "\nfailures: " + "; ".join(init["failures"])
    return line


def _format_check(report: dict) -> str:
    line = (
        f"check over {report['views']} poker.sim views ({report['long_histories']} with > {MAX_TOKENS} actions): "
        f"float16 inputs {report['feature_mismatches']} mismatches; vs PyTorch float64 legal-logit max rel "
        f"{report['port_logit_max_rel']:.2e}, prob max abs {report['port_prob_max_abs']:.2e} (tol {PORT_TOL:g}); "
        f"vs PyTorch float32 legal-logit max abs {report['logit_max_abs']:.2e} (rel {report['logit_max_rel']:.2e}, "
        f"tol {LOGIT_TOL:g}), prob max abs {report['prob_max_abs']:.2e} (tol {PROB_TOL:g}); "
        f"greedy mismatches {report['greedy_mismatches']} (near ties {report['greedy_near_ties']}), "
        f"sampled mismatches {report['sampled_mismatches']} (near boundary {report['sampled_near_boundary']}), "
        f"decode mismatches {report['action_mismatches']}, illegal {report['illegal_actions']}, "
        f"JS act mean {report['act_ms_mean']:.2f} ms worst {report['act_ms_max']:.2f} ms, load {report['load_ms']:.0f} ms"
    )
    drift = report.get("drift_vs_float32")
    if drift:
        line += (
            f"\ndrift of the stored weights from the float32 checkpoint: logit max abs {drift['logit_max_abs']:.3g}, "
            f"prob max abs {drift['prob_max_abs']:.3g}, TV mean {drift['tv_mean']:.3g} max {drift['tv_max']:.3g}, "
            f"greedy agreement {drift['greedy_agreement']:.4f}"
        )
    return line


def main(argv: list[str] | None = None) -> dict:
    parser = argparse.ArgumentParser(description="Export a poker.train cash-nn checkpoint to an AGX act(view) JS file.")
    parser.add_argument("--ckpt", required=True, help="final.pt, best.pt, latest.pt, or snapshots/sNNN.pt")
    parser.add_argument("--out", help="new .js file (default export/<run>_<name>.js); runscript.js is refused")
    parser.add_argument("--config", help="run config.json, or a checkpoint of the same run, for a snapshot without one nearby")
    parser.add_argument("--policy", choices=POLICY_CHOICES, default="sample")
    parser.add_argument("--weights", choices=WEIGHT_CHOICES, default="auto")
    parser.add_argument("--check", type=int, default=1000, metavar="N", help="poker.sim views for the Node check; 0 skips it")
    parser.add_argument("--seed", type=int, default=CHECK_SEED)
    parser.add_argument("--report", help="also write the summary and check report as JSON here")
    parser.add_argument("--force", action="store_true", help="replace an existing --out file")
    parser.add_argument("--allow-oversize", action="store_true", help=f"allow a file above {AGX_SOURCE_CAP // 1024} KiB")
    parser.add_argument("--skip-init-check", action="store_true",
                        help="write without the pip quickjs 1.19.4 gate against admitted poker v10 (not for posting)")
    args = parser.parse_args(argv)
    torch.set_num_threads(1)
    try:
        summary = export(
            args.ckpt, args.out, config=args.config, policy=args.policy, weights=args.weights, check=args.check,
            seed=args.seed, force=args.force, allow_oversize=args.allow_oversize, quickjs_init=not args.skip_init_check,
        )
    except ExportCheckError as exc:
        print(_format_check(exc.report))
        if args.report:
            Path(args.report).write_text(json.dumps({"check": exc.report}, indent=2) + "\n", encoding="utf-8")
        raise SystemExit(f"export_js: {exc}; nothing was written") from None
    except ExportInitError as exc:
        if exc.check is not None:
            print(_format_check(exc.check))
        print(_format_init(exc.init))
        if args.report:
            Path(args.report).write_text(json.dumps({"check": exc.check, "init": exc.init}, indent=2) + "\n", encoding="utf-8")
        raise SystemExit(f"export_js: {exc}; nothing was written") from None
    except ExportError as exc:
        raise SystemExit(f"export_js: {exc}") from None
    source = summary["source"]
    print(
        f"wrote {summary['out']} ({summary['kib']:.0f} KiB of the {summary['cap_kib']} KiB AGX source cap; "
        f"weights {summary['weights']}; policy {summary['policy']}; sha256 {summary['sha256'][:16]}) "
        f"from {source['file']} ({source['kind']}, {source['parameters']} parameters, config from {source['config_from']})"
    )
    if summary["check"] is not None:
        print(_format_check(summary["check"]))
    else:
        print("check skipped (--check 0)")
    if summary["init"] is not None:
        print(_format_init(summary["init"]))
    else:
        print("init check skipped (--skip-init-check): admission initialization was not checked")
    if args.report:
        Path(args.report).write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    main()
