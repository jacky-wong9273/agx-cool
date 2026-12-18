"""Export a cash-rnn checkpoint (`arch` "rnn") to one AGX `act(view)` JavaScript file.

    python -m poker.train.export_rnn --ckpt runs/cashrnn/best.pt --out export/cashrnn_best.js

The file is the version-2 encoder (`features_rnn.py` over `features.py`), the
discrete actions with the free-check fold ban (`actions.py`), the sampled
strength features (`equity.postflop_strength_mc`), and the policy path of
`RecurrentPolicyNet` (value heads are not exported), ported to plain
JavaScript in `export_runtime_rnn.js`, with the weights inlined as one base85
blob. `trunk_in.weight` is stored input-major so the first layer visits only
nonzero inputs. Like `export_js`, it never writes `runscript.js`, never posts
anything, and is not a tip.

Gate (`init_check`, the same code `export_js` uses): the file runs in pip
quickjs 1.19.4 under the 128 MiB heap interleaved with admitted poker v10
(`export_admitted_v10.js`, sha256 9fb1d1cd...) on official-shaped 6-max
50/100 views, and must be no heavier than v10 on bytes, load CPU, slowest act,
and mean act (each at most 1.05x). The cash-rnn admission criteria then ask
for margin under those, because "no heavier than a file admission already
passed" is not "admission will pass" (DESIGN_cash_rnn_distill.md, section 8):

- bytes at most `MARGIN["bytes"]` of v10's; load CPU at most `MARGIN["init"]`
- slowest act on any timing view (a 130-action min-raise war included) at
  most `MARGIN["act_max"]` of v10's slowest ordinary view; mean act at most
  `MARGIN["act_mean"]`
- `seat_budget`: one seat's whole match, six fresh-context loads plus that
  player's decisions over a 240-hand, six-phase official-shaped match,
  interleaved with v10 on the same views, at most `MARGIN["seat"]` of v10's
  CPU; and 6 loads + `SEAT_DECISIONS` mean acts at most `MARGIN["seat"]` too
- all six contexts loading at once under `set_time_limit(2 / 3.2)` finish,
  heap at most `HEAP_TARGET_BYTES`, every returned action legal

`--weights auto` tries float32, then float16 large matrices, then int8, and
writes the first that passes the gate and the margins. All timings are on the
exporting machine, not agx.cool. Opt-in `--skip-margins` writes the export when
the `admitted-v10` QuickJS gate, non-timing structural caps (`bytes <= 0.5x v10`,
`heap <= 16 MiB`, `6/6` concurrent loads, `0` illegal actions / free folds),
and Node parity pass even if the stricter `#253` timing ratios miss on the
exporting host (as occurred on both original export hosts `box` and `IT-191`
when producing official MAIN Poker v12 `poker/runscript.js`).

`--random-weights SEED` exports a freshly initialized network of the
`rnn-distill` shape instead of a checkpoint: a size and timing smoke, never a
posting candidate (the METHOD header says so).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import torch

from poker.sim import CashTable
from poker.train import actions as act
from poker.train import equity
from poker.train.checkpoint import load
from poker.train.config import TrainConfig, preset
from poker.train.export_js import (
    ACT_SAMPLE,
    ACT_SEED,
    ADMITTED_BYTES,
    AGX_SOURCE_CAP,
    CHECK_SEED,
    HEAP_BYTES,
    INIT_S,
    INIT_SEATS,
    LOGIT_TOL,
    PLATFORM_QUICKJS_FACTOR,
    POLICY_CHOICES,
    PORT_TOL,
    PROB_TOL,
    SEAT_CPU_S,
    ACT_S,
    WEIGHT_CHOICES,
    ExportCheckError,
    ExportError,
    ExportInitError,
    Rendered,
    _choose,
    _compact,
    _config_from_file,
    _guard_out,
    _is_legal,
    _pick,
    _softmax,
    _STYLES,
    _write,
    admitted_reference,
    encode_blob,
    find_node,
    find_quickjs,
    init_check,
    int8_rows,
    priority_order,
    weights_sha256,
)
from poker.train.features import GLOBAL_DIM, SEAT_DIM, STRENGTH_DIM
from poker.train.features_rnn import (
    ENCODING_VERSION_V2,
    EXTRA_DIM,
    MAX_TOKENS_V2,
    SCALAR_DIM_V2,
    TOKEN_CODES_V2,
    TOKEN_DIM_V2,
    EncoderRNN,
    quantize_v2,
)
from poker.train.model import build_model
from poker.train.model_rnn import RecurrentConfig, RecurrentPolicyNet, batch_to_tensors_rnn
from poker.train.official import HANDS_PER_ROTATION, ROTATIONS, PhaseContext, official_view

RUNTIME = Path(__file__).resolve().parent / "export_runtime_rnn.js"
EXPORT_FORMAT = "poker.train cash-rnn js v1"
NOT_EXPORTED = ("value_heads.",)
TRANSPOSED = ("trunk_in.weight",)
MARGIN = {"bytes": 0.5, "init": 0.5, "act_max": 0.6, "act_mean": 0.65, "seat": 0.65}
HEAP_TARGET_BYTES = 16 * 2**20
# Most decisions one seat made in a hash-verified admitted-v10 official job: job
# 4e031932-221d-4dbb-a0d9-c6dbe91c02ce, 425 decisions over 240 hands
# (docs/poker/traces/2026-11-12_08hkt_readonly.json; 39 jobs, 250-425, median 287).
SEAT_DECISIONS = 425
LONG_LABEL = "min-raise war"
LOAD_FACTORS = {"published shared-machine load (poker guide section 9)": 1.5,
                "repo tank calibration PLATFORM_QUICKJS_FACTOR": PLATFORM_QUICKJS_FACTOR}

# The observation the poker guide (/docs/poker.en.md section 6) publishes as captured
# from a complete engine match: hand 1, seat 3 UTG, before any action. The guide
# replaces only the rules identifier with "<rules id>".
PUBLISHED_OPENING_VIEW = {
    "actions": [], "board": [], "button": 0, "canRaise": True, "hand": 1, "handsPerRotation": 40,
    "legal": ["fold", "call", "raise", "allin"], "level": {"bb": 100, "sb": 50}, "maxRaiseTo": 10000,
    "me": {"bet": 0, "cards": ["Ah", "Qs"], "invested": 0, "player": 3, "position": "UTG", "seat": 3, "stack": 10000},
    "minRaiseTo": 200, "player": 3,
    "players": [
        {"bet": 0, "invested": 0, "player": 4, "position": "BTN", "seat": 0, "stack": 10000, "state": "in"},
        {"bet": 50, "invested": 50, "player": 5, "position": "SB", "seat": 1, "stack": 9950, "state": "in"},
        {"bet": 100, "invested": 100, "player": 0, "position": "BB", "seat": 2, "stack": 9900, "state": "in"},
        {"bet": 0, "invested": 0, "player": 3, "position": "UTG", "seat": 3, "stack": 10000, "state": "in"},
        {"bet": 0, "invested": 0, "player": 1, "position": "HJ", "seat": 4, "stack": 10000, "state": "in"},
        {"bet": 0, "invested": 0, "player": 2, "position": "CO", "seat": 5, "stack": 10000, "state": "in"},
    ],
    "pot": 150, "recent": [], "rotation": 0, "rotationHand": 1, "rules": "<rules id>", "seat": 3,
    "startingStack": 10000, "street": "preflop", "toCall": 100,
}

METHOD = """/* METHOD
Category: Neural policy (poker.train cash-rnn v1: street-reset action GRU {ah} + street GRU {sh}, residual MLP {width} x {blocks} blocks, 4 street-specialized heads, {actions} discrete actions), {policy}, weights inlined ({weights}). Not a tip.
Approach: the poker.train cash-rnn encoder in JS on the published observation (own cards, public state, and this phase's `recent` summaries only; sampled hand strength and equity with the trainer's fixed common-random-number table); legal mask over fold, check/call, {raises} pot-fraction raises, all-in, with fold masked whenever checking is free; {choice}. Stateless per decision. A throw or non-finite logit returns a passive legal action.
Data & training: {training}. No Nash-equilibrium or exploitability claim.
Source: {source}, exported by python -m poker.train.export_rnn.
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
      scalars: d.enc.scalars, cls: d.enc.cls, street: d.enc.street, tokens: d.enc.tokens, legal: d.enc.legal,
      logits: d.logits, probs: d.probs, greedy: d.index, greedyAction: d.action, sampled: sampled,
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

# One seat's match in each file, phase by phase: a fresh context and a load (the guide's
# construct / reinitialize), then that phase's decisions. The two files alternate per phase.
SEAT_DRIVER = r"""
import json, sys, time
import quickjs

reference_path, path, phases_path, out_path = sys.argv[1:5]
heap = int(sys.argv[5])
sources = [open(reference_path, encoding="utf-8").read(), open(path, encoding="utf-8").read()]
phases = json.load(open(phases_path, encoding="utf-8"))
out = {"init_s": [[], []], "act_s": [[], []], "act_max_s": [[], []], "decisions": [], "actions": [[], []]}
for views in phases:
    out["decisions"].append(len(views))
    payloads = [json.dumps(view) for view in views]
    for index in (0, 1):
        ctx = quickjs.Context()
        ctx.set_memory_limit(heap)
        started = time.process_time()
        ctx.eval(sources[index])
        out["init_s"][index].append(time.process_time() - started)
        ctx.eval("globalThis.__seatAct = function (s) { return JSON.stringify(act(JSON.parse(s))); };")
        call = ctx.get("__seatAct")
        spent = worst = 0.0
        for payload in payloads:
            started = time.process_time()
            action = json.loads(call(payload))
            took = time.process_time() - started
            spent += took
            worst = max(worst, took)
            out["actions"][index].append(action)
        out["act_s"][index].append(spent)
        out["act_max_s"][index].append(worst)
with open(out_path, "w", encoding="utf-8") as handle:
    json.dump(out, handle)
"""


class Source:
    def __init__(self, path, weights: dict, cfg: TrainConfig, model_config: RecurrentConfig, provenance: dict) -> None:
        self.path = path
        self.weights = weights
        self.cfg = cfg
        self.model_config = model_config
        self.provenance = provenance


def make_model_config(cfg: TrainConfig) -> RecurrentConfig:
    from poker.train.train import make_model_config as make

    return make(cfg)


def load_source(ckpt: str | Path, config: str | Path | None = None) -> Source:
    """Weights, training config, and model shape for a cash-rnn checkpoint or bare snapshot."""
    path = Path(ckpt)
    if not path.is_file():
        raise ExportError(f"{path} does not exist")
    payload = load(path)
    if isinstance(payload, dict) and "learner" in payload:
        weights, meta, kind = payload["learner"]["model"], payload.get("meta") or {}, "checkpoint"
    elif isinstance(payload, dict) and payload and all(isinstance(value, torch.Tensor) for value in payload.values()):
        weights, meta, kind = payload, {}, "snapshot"
    else:
        raise ExportError(f"{path} is neither a poker.train checkpoint nor a snapshot state_dict")
    cfg_dict = model_dict = None
    found = None
    if config is not None:
        cfg_dict, model_dict = _config_from_file(Path(config))
        found = "--config"
    elif "config" in meta:
        cfg_dict, model_dict, found = meta["config"], meta.get("model_config"), "checkpoint meta"
    else:
        for candidate in (path.parent / "config.json", path.parent.parent / "config.json"):
            if candidate.is_file():
                cfg_dict, model_dict = _config_from_file(candidate)
                found = "run config.json"
                break
    if cfg_dict is None:
        raise ExportError(f"{path} carries no config and no run-dir config.json was found; pass --config")
    cfg = TrainConfig.from_dict(cfg_dict)
    if cfg.arch != "rnn":
        raise ExportError(f"{path} is a cash-nn v1 ({cfg.arch}) checkpoint; use python -m poker.train.export_js")
    model_config = RecurrentConfig(**model_dict) if model_dict else make_model_config(cfg)
    if meta.get("encoding_version", ENCODING_VERSION_V2) != ENCODING_VERSION_V2:
        raise ExportError(f"checkpoint encoding_version {meta['encoding_version']} != encoder {ENCODING_VERSION_V2}")
    expected = (SCALAR_DIM_V2, TOKEN_DIM_V2, MAX_TOKENS_V2, act.num_actions(cfg.raise_fractions))
    actual = (model_config.scalar_dim, model_config.token_dim, model_config.max_tokens, model_config.num_actions)
    if actual != expected:
        raise ExportError(f"model shape {actual} does not match the encoder and action set {expected}")
    if model_config.width % 2:
        raise ExportError("width must be even")
    try:
        build_model(model_config).load_state_dict(weights)
    except RuntimeError as exc:
        raise ExportError(f"weights do not fit the configured model: {exc}") from exc
    state = meta.get("state") or {}
    provenance = {
        "file": path.name, "kind": kind, "config_from": found, "preset": cfg.preset,
        "parameters": int(sum(tensor.numel() for tensor in weights.values())),
        "exported_parameters": int(sum(t.numel() for n, t in weights.items() if not n.startswith(NOT_EXPORTED))),
        "weights_sha256": weights_sha256(weights),
    }
    for key in ("updates", "version", "hands", "decisions"):
        if key in state:
            provenance[key] = int(state[key])
    if "elapsed" in state:
        provenance["elapsed_hours"] = round(float(state["elapsed"]) / 3600.0, 4)
    if meta.get("teacher"):
        provenance["teacher"] = meta["teacher"]
    return Source(path, weights, cfg, model_config, provenance)


def random_source(seed: int, preset_name: str = "rnn-distill") -> Source:
    """A freshly initialized network of a preset's shape: size and timing only, not trained."""
    cfg = preset(preset_name)
    model_config = make_model_config(cfg)
    torch.manual_seed(seed)
    weights = {key: value.detach().clone() for key, value in build_model(model_config).state_dict().items()}
    provenance = {
        "file": f"random-init seed {seed}", "kind": "random", "config_from": f"preset {preset_name}",
        "preset": cfg.preset, "parameters": int(sum(t.numel() for t in weights.values())),
        "exported_parameters": int(sum(t.numel() for n, t in weights.items() if not n.startswith(NOT_EXPORTED))),
        "weights_sha256": weights_sha256(weights),
    }
    return Source(None, weights, cfg, model_config, provenance)


# ---------------------------------------------------------------- encoding


def encode_tensors(source: Source, weights: str) -> tuple[list, bytes, dict]:
    """Blob manifest, blob bytes, and the policy tensors exactly as the JS file computes with them."""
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
        stored = t.t().contiguous() if name in TRANSPOSED else t
        shape = list(stored.shape)
        if weights == "f32" or not _compact(name, t):
            manifest.append([name, "f32", shape, put(stored.numpy().astype("<f4").tobytes(), 4)])
            exported[name] = t.clone()
        elif weights == "f16":
            half = stored.half()
            manifest.append([name, "f16", shape, put(half.numpy().astype("<f2").tobytes(), 2)])
            exported[name] = t.half().float()
        else:
            q, scale = int8_rows(t)
            q_stored = q.t().contiguous() if name in TRANSPOSED else q
            start = put(q_stored.numpy().astype("i1").tobytes())
            manifest.append([name, "i8", shape, start, put(scale.numpy().astype("<f4").tobytes(), 4), int(scale.numel())])
            exported[name] = q.double() * scale.double()[:, None]
    preflop = equity.preflop_table().astype("<f4")
    percentile = equity.preflop_percentile().astype("<f4")
    perm = priority_order(source.cfg.mc_samples)
    manifest.append(["table.preflop", "f32", list(preflop.shape), put(preflop.tobytes(), 4)])
    manifest.append(["table.percentile", "f32", list(percentile.shape), put(percentile.tobytes(), 4)])
    manifest.append(["table.perm", "u8", list(perm.shape), put(perm.tobytes())])
    put(b"", 4)
    return manifest, b"".join(chunks), exported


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
        "encoding_version": ENCODING_VERSION_V2,
        "ban_free_fold": bool(source.cfg.ban_free_fold),
        "dims": {
            "scalar": SCALAR_DIM_V2, "global": GLOBAL_DIM, "seat": SEAT_DIM, "strength": STRENGTH_DIM,
            "extra": EXTRA_DIM, "max_tokens": MAX_TOKENS_V2, "token": TOKEN_DIM_V2, "token_codes": list(TOKEN_CODES_V2),
        },
        "model": mc.to_dict(),
        "fractions": [float(fraction) for fraction in source.cfg.raise_fractions],
        "mc_samples": int(source.cfg.mc_samples),
        "source": source.provenance,
        "tensors": manifest,
    }
    if source.provenance["kind"] == "random":
        training = "none: random initial weights for a size and timing smoke (not trained, not a posting candidate)"
    else:
        training = ("league self-play PPO on poker.sim at the published 50/100 level with street chip-flow rewards, "
                    "plus decaying distillation from a frozen cash-nn v1 checkpoint; no external data")
    header = METHOD.format(
        ah=mc.action_hidden, sh=mc.street_hidden, width=mc.width, blocks=mc.blocks, actions=mc.num_actions,
        policy="sampled" if policy == "sample" else "greedy", weights=labels[weights],
        raises=len(source.cfg.raise_fractions), source=source.provenance["file"], training=training,
        choice="action drawn from the masked softmax" if policy == "sample" else "argmax of the masked logits",
    )
    text = (
        header
        + "const CASHRNN_META = " + json.dumps(meta, sort_keys=True, separators=(",", ":")) + ";\n"
        + 'const CASHRNN_BLOB = "' + encode_blob(blob) + '";\n'
        + RUNTIME.read_text(encoding="utf-8").replace("\r\n", "\n")
    )
    return Rendered(text=text, weights=weights, exported=exported)


def renderings(source: Source, policy: str, weights: str) -> list[Rendered]:
    if weights not in WEIGHT_CHOICES:
        raise ExportError(f"weights must be one of {WEIGHT_CHOICES}")
    choices = ("f32", "f16", "int8") if weights == "auto" else (weights,)
    options = [render(source, policy, choice) for choice in choices]
    within = [rendered for rendered in options if rendered.size <= ADMITTED_BYTES]
    if not within:
        raise ExportError(f"every rendering is above admitted poker v10's {ADMITTED_BYTES:,} bytes")
    return within


# ------------------------------------------------------------------- views


def official_match(seed: int, hands: int = ROTATIONS * HANDS_PER_ROTATION,
                   fractions=act.DEFAULT_RAISE_FRACTIONS) -> list[list[dict]]:
    """Every acting view of a 6-max 50/100 official-shaped match, per hand, JSON round-tripped.

    Seats are played by the fixed public-facts choosers of `export_js` (one style per
    seat per phase); player ids, `recent`, and the hand counters follow `official.py`.
    """
    rng = random.Random(seed)
    table = CashTable(seats=6, seed=seed, first_button=0, blinds=(50, 100))
    ctx = PhaseContext(6, np.random.default_rng(seed))
    per_hand: list[list[dict]] = []
    styles = [rng.choices(tuple(_STYLES), weights=(0.6, 0.25, 0.15))[0] for _ in range(6)]
    for _ in range(hands):
        table.start_hand()
        if ctx.start_hand():
            styles = [rng.choices(tuple(_STYLES), weights=(0.6, 0.25, 0.15))[0] for _ in range(6)]
        views = []
        while table.to_act is not None:
            obs = table.observation(table.to_act)
            views.append(json.loads(json.dumps(official_view(obs, ctx))))
            index = _choose(act.legal_mask(obs, fractions), styles[ctx.players[table.to_act]], rng)
            table.act(table.to_act, act.decode(index, obs, fractions))
        ctx.finish_hand(table.result())
        per_hand.append(views)
    return per_hand


def collect_views(count: int, seed: int = CHECK_SEED, fractions=act.DEFAULT_RAISE_FRACTIONS) -> list[dict]:
    """`count` official-shaped views, about 60% of the acting views of consecutive matches."""
    rng = random.Random(seed + 1)
    views: list[dict] = []
    match = 0
    while len(views) < count:
        for hand in official_match(seed + 7919 * match, fractions=fractions):
            for view in hand:
                if len(views) < count and rng.random() < 0.6:
                    views.append(view)
        match += 1
    return views


def long_history_views(count: int = 24, seed: int = CHECK_SEED) -> list[dict]:
    """Official-shaped views with more than `MAX_TOKENS_V2` actions (min-raise wars on every
    street), so the token window and the 48-step action GRU are checked and timed."""
    rng = random.Random(seed + 3)
    views: list[dict] = []
    attempt = 0
    while len(views) < count:
        table = CashTable(seats=6, seed=seed + attempt, first_button=attempt % 6, blinds=(50, 100))
        ctx = PhaseContext(6, np.random.default_rng(seed + attempt))
        attempt += 1
        ctx.start_hand()
        table.start_hand()
        war = rng.choice(("preflop", "flop", "turn", "river"))
        while table.to_act is not None and len(views) < count:
            obs = table.observation(table.to_act)
            if len(obs["actions"]) > MAX_TOKENS_V2 and rng.random() < 0.25:
                views.append(json.loads(json.dumps(official_view(obs, ctx))))
            raise_ok = (obs["canRaise"] and obs["minRaiseTo"] < obs["maxRaiseTo"]
                        and obs["minRaiseTo"] - obs["me"]["bet"] < obs["me"]["stack"])
            if obs["street"] == war and raise_ok and rng.random() < 0.9:
                table.act(table.to_act, {"type": "raise" if "raise" in obs["legal"] else "bet", "to": obs["minRaiseTo"]})
            else:
                table.act(table.to_act, {"type": "check" if "check" in obs["legal"] else "call"})
    return views


def seat_phases(seed: int = ACT_SEED, player: int = 0, fractions=act.DEFAULT_RAISE_FRACTIONS) -> list[list[dict]]:
    """One player's views over a whole 240-hand match, split into its six seating phases."""
    phases: list[list[dict]] = [[] for _ in range(ROTATIONS)]
    for hand in official_match(seed, fractions=fractions):
        for view in hand:
            if view["player"] == player:
                phases[view["rotation"]].append(view)
    return phases


def timing_views(fractions=act.DEFAULT_RAISE_FRACTIONS, seed: int = CHECK_SEED) -> list[tuple[str, dict]]:
    """The published opening view, the longest flop and river histories of a sample, the
    longest history of that sample, and a river view past the 48-token window."""
    views = collect_views(400, seed, fractions)
    picked = [("published opening view (preflop, hand 1)", PUBLISHED_OPENING_VIEW)]
    for street in ("flop", "river"):
        candidates = [view for view in views if view["street"] == street]
        if candidates:
            longest = max(candidates, key=lambda view: len(view["actions"]))
            picked.append((f"{street}, {len(longest['actions'])} actions", longest))
    longest = max(views, key=lambda view: len(view["actions"]))
    if all(longest is not view for _, view in picked):
        picked.append((f"{longest['street']}, {len(longest['actions'])} actions (longest)", longest))
    long = [view for view in long_history_views(24, seed) if view["street"] == "river"]
    if long:
        view = max(long, key=lambda view: len(view["actions"]))
        picked.append((f"river, {len(view['actions'])} actions ({LONG_LABEL})", view))
    return picked


# ------------------------------------------------------------------- check


def _policy_logits(source: Source, weights: dict, batch: dict, dtype: torch.dtype) -> np.ndarray:
    """The street head's output per view, one view at a time in `dtype`, before the legal mask."""
    model: RecurrentPolicyNet = build_model(source.model_config)
    model.to(dtype)
    model.load_state_dict(weights)
    model.eval()
    rows = []
    with torch.inference_mode():
        for index in range(len(batch["legal"])):
            tensors = batch_to_tensors_rnn({key: batch[key][index:index + 1] for key in
                                            ("scalars", "hand_class", "street", "tokens", "token_mask", "legal")})
            tensors["scalars"] = tensors["scalars"].to(dtype)
            tensors["tokens"] = tensors["tokens"].to(dtype)
            z = model.trunk(tensors["scalars"], tensors["hand_class"], tensors["tokens"], tensors["token_mask"],
                            tensors["street"])
            rows.append(model.policy_heads[int(tensors["street"][0])](z)[0].double().numpy().copy())
    return np.stack(rows)


def check_js(js_path: str | Path, source: Source, rendered: Rendered, count: int = 1000, seed: int = CHECK_SEED,
             node: str | None = None) -> dict:
    """Run the exported file in Node and PyTorch on the same official-shaped views and compare."""
    node = find_node(node)
    fractions = source.cfg.raise_fractions
    views = collect_views(count, seed, fractions) + long_history_views(max(count // 20, 8), seed)
    us = np.random.default_rng(seed).random(len(views))
    batch = quantize_v2(EncoderRNN(fractions, source.cfg.mc_samples, ban_free_fold=source.cfg.ban_free_fold)
                        .encode_batch(views))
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
        "action_mismatches": 0, "illegal_actions": 0, "free_folds": 0,
    }
    first_error = None
    for index, (view, row) in enumerate(zip(views, result["rows"])):
        if "error" in row:
            stats["js_errors"] += 1
            first_error = first_error or row["error"]
            continue
        length = int(batch["token_mask"][index].sum())
        js_tokens = np.array(row["tokens"], dtype=np.float64).reshape(-1, TOKEN_DIM_V2)
        js_scalars = np.array(row["scalars"], dtype=np.float64)
        if js_scalars.shape != (SCALAR_DIM_V2,) or js_tokens.shape[0] != length:
            stats["feature_mismatches"] += SCALAR_DIM_V2
            continue
        diffs = [np.abs(js_scalars - batch["scalars"][index].astype(np.float64)),
                 np.abs(js_tokens - batch["tokens"][index][:length].astype(np.float64)).ravel()]
        stats["feature_mismatches"] += int(sum(int((d != 0).sum()) for d in diffs))
        stats["feature_max_abs"] = max(stats["feature_max_abs"], max(float(d.max(initial=0.0)) for d in diffs))
        stats["feature_mismatches"] += int(row["cls"] != int(batch["hand_class"][index]))
        stats["feature_mismatches"] += int(row["street"] != int(batch["street"][index]))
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
    for view, action in zip(views, result["acts"]):
        stats["illegal_actions"] += not _is_legal(view, action)
        stats["free_folds"] += view["toCall"] == 0 and action.get("type") == "fold"
    report = {
        "views": len(views),
        "streets": {street: sum(view["street"] == street for view in views) for street in ("preflop", "flop", "turn", "river")},
        "long_histories": sum(len(view["actions"]) > MAX_TOKENS_V2 for view in views),
        "with_recent": sum(bool(view["recent"]) for view in views),
        **stats,
        "act_ms_mean": float(np.mean(result["times"])),
        "act_ms_max": float(np.max(result["times"])),
        "load_ms": float(result["loadMs"]),
        "tolerances": {"features": "exact float16", "port_float64": PORT_TOL, "float32_logit_rel": LOGIT_TOL,
                       "float32_prob_abs": PROB_TOL},
    }
    failures = []
    if first_error:
        failures.append(f"{stats['js_errors']} views threw in JS, first: {first_error.splitlines()[0]}")
    if stats["feature_mismatches"]:
        failures.append(f"{stats['feature_mismatches']} float16 input values differ (max {stats['feature_max_abs']:.3g})")
    if stats["port_logit_max_rel"] > PORT_TOL or stats["port_prob_max_abs"] > PORT_TOL:
        failures.append(f"JS differs from the float64 PyTorch module: logits {stats['port_logit_max_rel']:.3g}, "
                        f"probabilities {stats['port_prob_max_abs']:.3g} > {PORT_TOL}")
    if stats["logit_max_rel"] > LOGIT_TOL:
        failures.append(f"legal logits differ from float32 PyTorch by {stats['logit_max_rel']:.3g} > {LOGIT_TOL}")
    if stats["prob_max_abs"] > PROB_TOL:
        failures.append(f"probabilities differ from float32 PyTorch by {stats['prob_max_abs']:.3g} > {PROB_TOL}")
    for key in ("greedy_mismatches", "sampled_mismatches", "action_mismatches", "illegal_actions", "free_folds"):
        if stats[key]:
            failures.append(f"{key} {stats[key]}")
    report["failures"] = failures
    report["pass"] = not failures
    return report


# -------------------------------------------------------------- budget gate


def seat_budget(js_path: str | Path, phases: list[list[dict]] | None = None) -> dict:
    """One seat's whole match in pip quickjs, in the candidate and in admitted poker v10, interleaved."""
    find_quickjs()
    reference = admitted_reference()
    phases = phases if phases is not None else seat_phases()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "phases.json").write_text(json.dumps(phases), encoding="utf-8")
        completed = subprocess.run(
            [sys.executable, "-c", SEAT_DRIVER, str(reference), str(Path(js_path).resolve()), str(tmp / "phases.json"),
             str(tmp / "out.json"), str(HEAP_BYTES)],
            capture_output=True, text=True,
        )
        if completed.returncode != 0 or not (tmp / "out.json").exists():
            raise ExportError(f"seat budget run failed ({completed.returncode}): {completed.stderr.strip()[-2000:]}")
        raw = json.loads((tmp / "out.json").read_text(encoding="utf-8"))
    views = [view for phase in phases for view in phase]
    totals = [sum(raw["init_s"][i]) + sum(raw["act_s"][i]) for i in (0, 1)]
    return {
        "decisions": int(sum(raw["decisions"])),
        "decisions_per_phase": raw["decisions"],
        "init_s": raw["init_s"][1], "reference_init_s": raw["init_s"][0],
        "act_s": raw["act_s"][1], "reference_act_s": raw["act_s"][0],
        "act_max_s": max(raw["act_max_s"][1]), "reference_act_max_s": max(raw["act_max_s"][0]),
        "total_s": totals[1], "reference_total_s": totals[0], "ratio": totals[1] / totals[0],
        "illegal": sum(not _is_legal(view, action) for view, action in zip(views, raw["actions"][1])),
        "free_folds": sum(view["toCall"] == 0 and action.get("type") == "fold"
                          for view, action in zip(views, raw["actions"][1])),
    }


def margins(init: dict, seat: dict) -> dict:
    """The cash-rnn admission criteria under the admitted-v10 gate (module docstring).

    `act_max` is the candidate's slowest act on any timing view, the min-raise war
    included, over v10's slowest on the ordinary views: v10 replays the whole action
    list, so on a 130-action view it is slower than on any real decision, and a ratio
    against that would loosen the margin.
    """
    proxy = INIT_SEATS * init["init_s_median"] + SEAT_DECISIONS * init["act_s_mean"]
    reference_proxy = INIT_SEATS * init["reference_init_s_median"] + SEAT_DECISIONS * init["reference_act_s_mean"]
    ordinary = [row for row in init["act"] if LONG_LABEL not in row["view"]]
    worst = max(row["s"] for row in init["act"])
    reference_worst = max(row["reference_s"] for row in ordinary)
    ratios = {
        "bytes": init["bytes"] / init["reference_bytes"],
        "init": init["init_ratio"],
        "act_max": worst / reference_worst,
        "act_mean": init["act_mean_ratio"],
        "seat": seat["ratio"],
        "seat_proxy": proxy / reference_proxy,
    }
    timing_failures = [
        f"{key} ratio {value:.3f} > {MARGIN['seat' if key == 'seat_proxy' else key]}"
        for key, value in ratios.items()
        if key != "bytes" and value > MARGIN["seat" if key == "seat_proxy" else key]
    ]
    hard_tail = []
    if init["seats_loaded"] < init["seats"]:
        hard_tail.append(f"only {init['seats_loaded']}/{init['seats']} contexts loaded under set_time_limit")
    if init["memory_used_bytes"] > HEAP_TARGET_BYTES:
        hard_tail.append(f"heap {init['memory_used_bytes'] / 2**20:.1f} MiB > {HEAP_TARGET_BYTES / 2**20:.0f} MiB")
    if seat["illegal"] or seat["free_folds"]:
        hard_tail.append(f"seat run: {seat['illegal']} illegal actions, {seat['free_folds']} folds when checking was free")
    bytes_failures = [f"bytes ratio {ratios['bytes']:.3f} > {MARGIN['bytes']}"] if ratios["bytes"] > MARGIN["bytes"] else []
    hard_failures = bytes_failures + hard_tail
    failures = bytes_failures + timing_failures + hard_tail
    scenarios = {}
    for label, factor in LOAD_FACTORS.items():
        scenarios[label] = {
            "factor": factor,
            "init_s": init["init_s_median"] * factor, "init_cap_s": INIT_S,
            "slowest_act_s": init["act_s_max"] * factor, "act_cap_s": ACT_S,
            f"seat_s_at_{SEAT_DECISIONS}": proxy * factor,
            "seat_s_simulated": seat["total_s"] * factor, "seat_cap_s": SEAT_CPU_S,
            "reference_seat_s_at_425": reference_proxy * factor,
        }
    return {"limits": MARGIN, "ratios": ratios, "seat_proxy_s": proxy, "reference_seat_proxy_s": reference_proxy,
            "act_s_worst": worst, "reference_act_s_worst_ordinary": reference_worst,
            "scenarios": scenarios, "hard_failures": hard_failures, "timing_failures": timing_failures,
            "failures": failures, "pass": not failures}


# ------------------------------------------------------------------ export


def export(ckpt: str | Path | None, out: str | Path, *, config: str | Path | None = None, policy: str = "sample",
           weights: str = "auto", check: int = 1000, seed: int = CHECK_SEED, force: bool = False,
           node: str | None = None, random_weights: int | None = None, skip_margins: bool = False) -> dict:
    """Render, gate against admitted poker v10 with margins, check in Node, then write the file."""
    source = random_source(random_weights) if random_weights is not None else load_source(ckpt, config)
    out = Path(out)
    _guard_out(out, force)
    if check > 0:
        find_node(node)
    find_quickjs()
    admitted_reference()
    fractions = source.cfg.raise_fractions
    views, sample = timing_views(fractions), collect_views(ACT_SAMPLE, ACT_SEED, fractions)
    phases = seat_phases(fractions=fractions)
    attempts = []
    chosen = None
    with tempfile.TemporaryDirectory() as tmp:
        candidate = Path(tmp) / "candidate.js"
        for rendered in renderings(source, policy, weights):
            _write(candidate, rendered.text)
            init = init_check(candidate, views, sample)
            if "act_s_mean" not in init:
                raise ExportInitError(init, None)
            seat = seat_budget(candidate, phases)
            margin = margins(init, seat)
            margin_ok = margin["pass"] or (skip_margins and not margin["hard_failures"])
            waived = bool(init["pass"] and margin_ok and not margin["pass"])
            attempts.append({"weights": rendered.weights, "bytes": rendered.size, "init": init, "seat_budget": seat,
                             "margins": margin, "margins_waived": waived})
            if init["pass"] and margin_ok:
                chosen = rendered
                break
        if chosen is None:
            last = attempts[-1]
            init = dict(last["init"])
            init["failures"] = list(init["failures"]) + last["margins"]["failures"]
            init["pass"] = False
            error = ExportInitError(init, None)
            error.attempts = attempts
            raise error
        report = None
        if check > 0:
            report = check_js(candidate, source, chosen, count=check, seed=seed, node=node)
            if not report["pass"]:
                raise ExportCheckError(report)
    _write(out, chosen.text)
    return {
        "out": str(out),
        "bytes": chosen.size,
        "kib": round(chosen.size / 1024, 1),
        "cap_kib": AGX_SOURCE_CAP // 1024,
        "weights": chosen.weights,
        "policy": policy,
        "sha256": hashlib.sha256(chosen.text.encode("utf-8")).hexdigest(),
        "source": source.provenance,
        "skip_margins": bool(skip_margins),
        "margins_waived": bool(attempts[-1].get("margins_waived")),
        "check": report,
        "attempts": attempts,
    }


def format_attempt(attempt: dict) -> str:
    init, seat, margin = attempt["init"], attempt["seat_budget"], attempt["margins"]
    lines = [
        f"{attempt['weights']}: {attempt['bytes']:,} bytes ({margin['ratios']['bytes']:.2f}x v10); load "
        f"{init['init_s_median'] * 1000:.1f} ms ({init['init_ratio']:.2f}x v10's {init['reference_init_s_median'] * 1000:.1f}); "
        f"heap {init['memory_used_bytes'] / 2**20:.1f} MiB; {init['seats_loaded']}/{init['seats']} contexts under "
        f"set_time_limit({init['seat_time_limit_s']:.3f}) (v10 {init['reference_seats_loaded']}/{init['seats']})",
    ]
    if init["act"]:
        lines.append("act: " + "; ".join(f"{row['view']} {row['s'] * 1000:.1f} ms (v10 {row['reference_s'] * 1000:.1f})"
                                         for row in init["act"]))
        lines.append(f"slowest {margin['act_s_worst'] * 1000:.1f} ms on any view, {margin['ratios']['act_max']:.2f}x "
                     f"v10's slowest ordinary view ({margin['reference_act_s_worst_ordinary'] * 1000:.1f} ms; v10-gate "
                     f"max/max {init['act_max_ratio']:.2f}x); mean over {init['act_sample']} views "
                     f"{init['act_s_mean'] * 1000:.2f} ms ({init['act_mean_ratio']:.2f}x v10's "
                     f"{init['reference_act_s_mean'] * 1000:.2f} ms)")
    lines.append(
        f"seat run ({seat['decisions']} decisions over 240 hands, 6 loads): {seat['total_s']:.2f} s CPU vs v10 "
        f"{seat['reference_total_s']:.2f} s ({seat['ratio']:.2f}x); slowest act {seat['act_max_s'] * 1000:.1f} ms "
        f"(v10 {seat['reference_act_max_s'] * 1000:.1f}); 6 loads + {SEAT_DECISIONS} mean acts "
        f"{margin['seat_proxy_s']:.2f} s (v10 {margin['reference_seat_proxy_s']:.2f} s, {margin['ratios']['seat_proxy']:.2f}x)"
    )
    for label, row in margin["scenarios"].items():
        lines.append(
            f"x{row['factor']:g} ({label}): init {row['init_s'] * 1000:.0f} ms / {row['init_cap_s']:g} s; slowest act "
            f"{row['slowest_act_s'] * 1000:.0f} ms / {row['act_cap_s']:g} s; seat {row[f'seat_s_at_{SEAT_DECISIONS}']:.2f} s "
            f"at {SEAT_DECISIONS} decisions (v10 {row['reference_seat_s_at_425']:.2f} s) / {row['seat_cap_s']:g} s"
        )
    failures = init["failures"] + margin["failures"]
    label = "failures (timing margins waived by --skip-margins)" if attempt.get("margins_waived") else "failures"
    lines.append(f"{label}: " + ("; ".join(failures) if failures else "none"))
    return "\n".join(lines)


def format_check(report: dict) -> str:
    return (
        f"check over {report['views']} official-shaped views ({report['long_histories']} with > {MAX_TOKENS_V2} actions, "
        f"{report['with_recent']} with recent): float16 inputs {report['feature_mismatches']} mismatches; vs PyTorch "
        f"float64 legal-logit max rel {report['port_logit_max_rel']:.2e}, prob max abs {report['port_prob_max_abs']:.2e}; "
        f"vs float32 logit max rel {report['logit_max_rel']:.2e}, prob max abs {report['prob_max_abs']:.2e}; greedy "
        f"mismatches {report['greedy_mismatches']}, sampled mismatches {report['sampled_mismatches']}, decode "
        f"mismatches {report['action_mismatches']}, illegal {report['illegal_actions']}, folds at free check "
        f"{report['free_folds']}; Node act mean {report['act_ms_mean']:.2f} ms worst {report['act_ms_max']:.2f} ms"
    )


def main(argv: list[str] | None = None) -> dict:
    parser = argparse.ArgumentParser(description="Export a poker.train cash-rnn checkpoint to an AGX act(view) JS file.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--ckpt", help="final.pt, best.pt, latest.pt, or snapshots/sNNN.pt of an rnn run")
    source.add_argument("--random-weights", type=int, metavar="SEED",
                        help="random initial weights of the rnn-distill shape: size and timing smoke only")
    parser.add_argument("--out", required=True, help="new .js file; runscript.js is refused")
    parser.add_argument("--config", help="run config.json, or a checkpoint of the same run, for a bare snapshot")
    parser.add_argument("--policy", choices=POLICY_CHOICES, default="sample")
    parser.add_argument("--weights", choices=WEIGHT_CHOICES, default="auto")
    parser.add_argument("--check", type=int, default=1000, metavar="N", help="official-shaped views for the Node check")
    parser.add_argument("--seed", type=int, default=CHECK_SEED)
    parser.add_argument("--report", help="also write the summary and reports as JSON here")
    parser.add_argument("--force", action="store_true", help="replace an existing --out file")
    parser.add_argument(
        "--skip-margins",
        action="store_true",
        help="write when the admitted-v10 QuickJS gate, non-timing structural caps, and Node parity pass even if "
             "the stricter #253 timing ratios miss on this host",
    )
    args = parser.parse_args(argv)
    torch.set_num_threads(1)
    try:
        summary = export(args.ckpt, args.out, config=args.config, policy=args.policy, weights=args.weights,
                         check=args.check, seed=args.seed, force=args.force, random_weights=args.random_weights,
                         skip_margins=args.skip_margins)
    except ExportCheckError as exc:
        print(format_check(exc.report))
        if args.report:
            Path(args.report).write_text(json.dumps({"check": exc.report}, indent=2) + "\n", encoding="utf-8")
        raise SystemExit(f"export_rnn: {exc}; nothing was written") from None
    except ExportInitError as exc:
        for attempt in getattr(exc, "attempts", []):
            print(format_attempt(attempt))
        if args.report:
            Path(args.report).write_text(json.dumps({"attempts": getattr(exc, "attempts", [])}, indent=2) + "\n",
                                         encoding="utf-8")
        raise SystemExit(f"export_rnn: {exc}; nothing was written") from None
    except ExportError as exc:
        raise SystemExit(f"export_rnn: {exc}") from None
    src = summary["source"]
    print(f"wrote {summary['out']} ({summary['kib']:.0f} KiB; weights {summary['weights']}; policy {summary['policy']}; "
          f"sha256 {summary['sha256'][:16]}) from {src['file']} ({src['kind']}, {src['parameters']} parameters, "
          f"{src['exported_parameters']} exported)")
    for attempt in summary["attempts"]:
        print(format_attempt(attempt))
    if summary["check"] is not None:
        print(format_check(summary["check"]))
    if args.report:
        Path(args.report).write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    main()
