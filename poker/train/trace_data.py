"""Fine-tune dataset from official poker traces (`docs/poker/DESIGN_cash_rnn_trace_ft.md`).

`build_dataset` turns official trace files (`traces.py`) into one directory:

- `own.npz`: our agent's decisions. Inputs are the export row's observation (what
  the policy received). The label is the action the policy requested, mapped
  back to one of the nine discrete actions; a request that is not exactly one
  of them (a raise `to` off the six targets, fold on a free check, ...) is
  outside the cash-rnn support and is recorded as such. Rewards are the #253
  street chip flow (`rewards.street_rewards`) from the hand the replay settles,
  with the all-in adjustment when every live hand was shown. `logp` and `mu`
  are the behavior policy's log-probabilities, from the checkpoint whose int8
  sampled export reproduces the export's `source_hash` (or, for v3 exports,
  which carry none, the only `--behavior` checkpoint whose support holds every
  action and whose likelihood passes a z-test). A decision is `usable` for the
  importance-weighted policy term only if its whole seat-hand is: behavior
  identified as a sampled cash-rnn policy, every label in support, no auto or
  faulted action.
- `field.npz`: every other seat's decisions, rebuilt from the replay with only
  that seat's cards (`traces.replay_hands`). Labels project the official action
  onto the nearest discrete action; the exact action stays in `rows.jsonl`.
- `rows.jsonl`: one line per row with its job id, hand, and record path
  (`training/...jsonl:LINE` for an export row, `replay/...json:$.streams.public_events[i]`
  for the act event).
- `dataset.json`: inputs and their sha256, attribution per job, every refusal
  and exclusion with its reason, behavior identification, reward settings, and
  a fold / call / raise / jam tendency table by spot from public actions only,
  with example citations per cell.

Nothing here reads another seat's cards to build a view, and nothing crosses a
hand: episodes are one seat's decisions in one hand.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Mapping, Sequence

import numpy as np
import torch

from poker.train import actions as act
from poker.train import traces as tr
from poker.train.config import TrainConfig
from poker.train.features_rnn import ENCODING_VERSION_V2, EncoderRNN, quantize_v2
from poker.train.model import build_model
from poker.train.model_rnn import batch_to_tensors_rnn
from poker.train.official import OFFICIAL_BLINDS
from poker.train.rewards import hand_invested, hand_rewards, runouts_after_last_decision, street_rewards
from poker.train.selfplay_rnn import reward_unit

DATASET_FORMAT = "poker.train trace-ft dataset v1"
NET_KEYS = ("scalars", "hand_class", "street", "tokens", "token_mask", "legal")
STREET_IDS = {"preflop": 0, "flop": 1, "turn": 2, "river": 3}
LIKELIHOOD_Z = 4.0
LIKELIHOOD_MARGIN = 10.0
SUPPORT_LOGP = -30.0
WEIGHT_VARIANTS = ("int8", "f16", "f32")
EXAMPLES_PER_CELL = 3


# ------------------------------------------------------------------ labels


def own_label(view: Mapping, requested: Mapping | None, fractions: Sequence[float],
              ban_free_fold: bool) -> tuple[int | None, str | None]:
    """Discrete index of an action a cash-rnn policy requested, or why no index produces it.

    Inverse of `actions.decode`: fold, check or call (whichever `legal` offers),
    a bet or raise to exactly one of the clamped targets (the first equal one,
    which is the one the mask keeps), or all-in. The index must be legal under
    `legal_mask` with the free-check fold ban.
    """
    kind = (requested or {}).get("type")
    legal = view["legal"]
    if kind == "fold":
        index = act.FOLD
    elif kind in ("check", "call"):
        expected = "check" if "check" in legal else "call"
        if kind != expected:
            return None, f"{kind} where the policy submits {expected}"
        index = act.CHECK_CALL
    elif kind == "allin":
        index = act.allin_index(fractions)
    elif kind in ("bet", "raise"):
        expected = "raise" if "raise" in legal else "bet"
        if kind != expected:
            return None, f"{kind} where the policy submits {expected}"
        targets = act.raise_targets(view, fractions)
        hits = [offset for offset, total in enumerate(targets) if total == requested.get("to")]
        if not hits:
            return None, f"{kind} to {requested.get('to')!r} is not one of the targets {targets}"
        index = act.RAISE0 + hits[0]
    else:
        return None, f"requested action {requested!r} is not a cash-rnn action"
    if not act.legal_mask(view, fractions, ban_free_fold)[index]:
        reason = "fold when checking is free" if index == act.FOLD else f"index {index} is masked"
        return None, reason
    return index, None


def field_label(view: Mapping, kind: str, to: int, all_in: bool, fractions: Sequence[float],
                ban_free_fold: bool) -> int:
    """Nearest discrete action to an official act: sizes snap to the closest legal raise target."""
    mask = act.legal_mask(view, fractions, ban_free_fold)
    allin = act.allin_index(fractions)
    if kind == "fold":
        return act.FOLD
    if kind in ("check", "call"):
        return act.CHECK_CALL
    if all_in and mask[allin]:
        return allin
    targets = act.raise_targets(view, fractions)
    options = [offset for offset in range(len(targets)) if mask[act.RAISE0 + offset]]
    if not options:
        return allin if mask[allin] else act.CHECK_CALL
    return act.RAISE0 + min(options, key=lambda offset: (abs(targets[offset] - to), offset))


def spot(view: Mapping) -> str:
    """Public situation of a decision: street and what the actor faces."""
    street = view["street"]
    if view["toCall"] > 0:
        top = max(row["bet"] for row in view["players"])
        if any(row["state"] == "allin" and row["bet"] == top for row in view["players"]):
            return f"{street}:vs_jam"
    raises = sum(1 for action in view["actions"] if action["street"] == street and action["type"] in ("bet", "raise"))
    if street == "preflop":
        return "preflop:" + ("unopened", "vs_open", "vs_3bet", "vs_4bet+")[min(raises, 3)]
    if view["toCall"] == 0:
        return f"{street}:checked_to"
    return f"{street}:" + ("vs_bet" if raises <= 1 else "vs_raise")


def outcome(view: Mapping, index: int, fractions: Sequence[float]) -> str:
    if index == act.FOLD:
        return "fold"
    if index == act.CHECK_CALL:
        return "check" if view["toCall"] == 0 else "call"
    return "jam" if index == act.allin_index(fractions) else "raise"


def field_outcome(view: Mapping, kind: str, all_in: bool) -> str:
    if kind in ("bet", "raise", "allin"):
        return "jam" if all_in else "raise"
    return kind


# ---------------------------------------------------------------- behavior


@dataclass
class Behavior:
    name: str
    path: str
    weights_sha256: str
    model_config: object
    fractions: tuple
    mc_samples: int
    ban_free_fold: bool
    hashes: dict
    tensors: dict = field(repr=False)


def load_behavior(path: str | Path) -> Behavior:
    """A cash-rnn checkpoint as a behavior candidate: the code sha256 of each export rendering
    (`export_rnn.render`, which runs no gate) and the policy tensors each rendering computes with."""
    from poker.train import export_rnn

    source = export_rnn.load_source(path)
    hashes, tensors = {}, {}
    for weights in WEIGHT_VARIANTS:
        for policy in ("sample", "greedy"):
            rendered = export_rnn.render(source, policy, weights)
            hashes[f"{policy}/{weights}"] = hashlib.sha256(rendered.text.encode("utf-8")).hexdigest()
        tensors[weights] = {key: value.detach().float() for key, value in {**source.weights, **rendered.exported}.items()}
    return Behavior(name=Path(path).name, path=str(path), weights_sha256=source.provenance["weights_sha256"],
                    model_config=source.model_config, fractions=tuple(source.cfg.raise_fractions),
                    mc_samples=int(source.cfg.mc_samples), ban_free_fold=bool(source.cfg.ban_free_fold),
                    hashes=hashes, tensors=tensors)


def policy_log_probs(model_config, weights: Mapping, batch: Mapping, chunk: int = 4096) -> np.ndarray:
    model = build_model(model_config)
    model.load_state_dict(weights)
    model.eval()
    total = len(batch["legal"])
    out = np.zeros((total, model_config.num_actions), dtype=np.float32)
    with torch.inference_mode():
        for start in range(0, total, chunk):
            part = {key: batch[key][start:start + chunk] for key in NET_KEYS}
            logits, _ = model(**batch_to_tensors_rnn(part))
            out[start:start + chunk] = torch.log_softmax(logits.float(), dim=-1).numpy()
    return out


def likelihood(log_probs: np.ndarray, labels: np.ndarray) -> dict:
    """Support and a z-score of the labels' log-likelihood against the policy's own expectation."""
    known = labels >= 0
    if not known.all() or labels.size == 0:
        return {"support": False, "rows": int(labels.size), "outside": int((~known).sum()), "z": float("-inf")}
    picked = log_probs[np.arange(labels.size), labels].astype(np.float64)
    probs = np.exp(log_probs.astype(np.float64))
    logs = np.where(probs > 0, log_probs.astype(np.float64), 0.0)
    entropy = -(probs * logs).sum(axis=1)
    variance = np.maximum((probs * logs ** 2).sum(axis=1) - entropy ** 2, 0.0)
    outside = int((picked < SUPPORT_LOGP).sum())
    z = float((picked.sum() + entropy.sum()) / math.sqrt(variance.sum() + 1e-9))
    return {"support": outside == 0, "rows": int(labels.size), "outside": outside, "z": round(z, 3),
            "mean_logp": round(float(picked.mean()), 4), "mean_entropy": round(float(entropy.mean()), 4)}


def identify(source_hash: str | None, batch: Mapping | None, labels: np.ndarray,
             behaviors: Sequence[Behavior]) -> dict:
    """Which candidate played these decisions. A source_hash must be a rendering of a candidate.
    Without one (v3 exports) a sampled rendering must hold every action in support with
    |z| <= LIKELIHOOD_Z (a greedy player scores far above its sampled self), and when several
    candidates pass, the best must lead the next by LIKELIHOOD_MARGIN nats of total log-likelihood.
    Among one checkpoint's renderings int8 (the shipped weights) is kept unless another leads it
    by the margin."""
    if source_hash:
        for behavior in behaviors:
            for variant, digest in behavior.hashes.items():
                if digest == source_hash:
                    return {"behavior": behavior.name, "variant": variant, "by": "source_hash"}
        return {"behavior": None, "by": "source_hash",
                "reason": f"source_hash {source_hash} is not a rendering of {[b.name for b in behaviors]}"}
    if batch is None or labels.size == 0:
        return {"behavior": None, "by": "likelihood", "reason": "no own decisions to test"}
    passing, tested = [], []
    for behavior in behaviors:
        for weights in WEIGHT_VARIANTS:
            stats = likelihood(policy_log_probs(behavior.model_config, behavior.tensors[weights], batch), labels)
            tested.append({"behavior": behavior.name, "variant": f"sample/{weights}", **stats})
            if stats["support"] and abs(stats["z"]) <= LIKELIHOOD_Z:
                passing.append(tested[-1])

    def total(item: dict) -> float:
        return item["mean_logp"] * item["rows"]

    by_name: dict[str, list[dict]] = {}
    for item in passing:
        by_name.setdefault(item["behavior"], []).append(item)
    ranked = sorted(by_name, key=lambda name: -max(map(total, by_name[name])))
    if not ranked:
        reason = f"no candidate holds every action in support with |z| <= {LIKELIHOOD_Z:g}"
    elif len(ranked) > 1 and max(map(total, by_name[ranked[0]])) - max(map(total, by_name[ranked[1]])) \
            < LIKELIHOOD_MARGIN:
        reason = f"ambiguous: {ranked} pass within {LIKELIHOOD_MARGIN:g} nats of each other"
    else:
        items = by_name[ranked[0]]
        top = max(map(total, items))
        pick = next((item for item in items if item["variant"] == "sample/int8" and top - total(item) < LIKELIHOOD_MARGIN),
                    max(items, key=total))
        return {"behavior": pick["behavior"], "variant": pick["variant"], "by": "likelihood", "tests": tested}
    return {"behavior": None, "by": "likelihood", "reason": reason, "tests": tested}


# --------------------------------------------------------------- per job


@dataclass
class Options:
    fractions: tuple
    mc_samples: int
    ban_free_fold: bool
    reward_mode: str
    reward_scale: float
    unit: float
    fold_reward: float
    check_bonus: float
    allin_ev: bool
    allin_samples: int
    seed: int
    competition: str | None
    allow_synthetic: bool
    require_manifest: bool
    manifest: dict
    encode: bool = True

    @classmethod
    def from_config(cls, cfg: TrainConfig, **kwargs) -> "Options":
        return cls(fractions=tuple(cfg.raise_fractions), mc_samples=int(cfg.mc_samples),
                   ban_free_fold=bool(cfg.ban_free_fold), reward_mode=cfg.reward_mode,
                   reward_scale=float(cfg.reward_scale), unit=reward_unit(cfg, OFFICIAL_BLINDS[1]),
                   fold_reward=float(cfg.fold_reward),
                   check_bonus=float(cfg.check_bonus), allin_ev=bool(cfg.allin_ev),
                   allin_samples=int(cfg.allin_samples), seed=int(cfg.seed), **kwargs)


def _adjusted(hand: tr.HandReplay, options: Options, rng: np.random.Generator) -> tuple[np.ndarray, str]:
    """All-in adjusted deltas, only when every hand still live at showdown was shown."""
    result = hand.result
    need = runouts_after_last_decision(result, hand.actions)
    if not options.allin_ev or need == 0:
        return np.array(result["deltas"], dtype=np.float64), "none"
    live = {layer_seat for layer in result["layers"] if len(layer["eligible"]) > 1 for layer_seat in layer["eligible"]}
    if not live <= {row["seat"] for row in result["shown"]}:
        return np.array(result["deltas"], dtype=np.float64), "skipped (a live hand was not shown)"
    return hand_rewards(result, hand.actions, tr.SEATS, allin_ev=True, rng=rng, samples=options.allin_samples), "applied"


def _tally(table: dict, examples: dict, role: str, where: str, result: str, record: str) -> None:
    cell = table.setdefault(role, {}).setdefault(where, {})
    cell[result] = cell.get(result, 0) + 1
    listed = examples.setdefault(role, {}).setdefault(where, {}).setdefault(result, [])
    if len(listed) < EXAMPLES_PER_CELL:
        listed.append(record)


def process_job(files: tr.JobFiles, options: Options) -> dict:
    """One job: summary, encoded own and field rows, tendency counts. Refusals are returned, not raised."""
    summary: dict = {"job_id": files.job_id, "inputs": {kind: str(path) for kind, path in files.items()}}
    try:
        match = tr.load_match(files, competition=options.competition, allow_synthetic=options.allow_synthetic,
                              manifest=options.manifest, require_manifest=options.require_manifest)
    except tr.TraceError as exc:
        return {"summary": {**summary, "status": "refused", "reason": str(exc)}}
    export = match.export
    summary.update(participant=match.participant, schema=export.schema if export else None,
                   source_hash=match.source_hash, synthetic=match.synthetic, files=match.files, checks=match.checks,
                   own_rows=len(export.decisions) if export else 0)
    if match.replay is None:
        return {"summary": {**summary, "status": "refused",
                            "reason": "no replay: rewards need its settlement and field rows need its public events"}}
    rules = export.decisions[0].observation.get("rules") if export and export.decisions else None
    try:
        hands = list(tr.replay_hands(match.replay, rules))
    except tr.TraceError as exc:
        return {"summary": {**summary, "status": "refused", "reason": f"replay: {exc}"}}
    pairs, problems = tr.pair_own_decisions(match, hands) if export else ([], [])
    if export and problems:
        return {"summary": {**summary, "status": "refused", "reason": "replay parity: " + "; ".join(problems[:3]),
                            "parity_problems": len(problems)}}
    summary["checks"] = match.checks + [
        f"replay re-simulated: {len(hands)} hands, {sum(len(h.acts) for h in hands)} acts, settlement and boards agree",
        f"{len(pairs)} own views rebuilt from the replay equal the export observations",
    ]
    decision_of = {act_.event: decision for act_, decision in pairs}
    unit = options.unit
    job_seed = int(hashlib.sha256(files.job_id.encode()).hexdigest()[:8], 16)
    training_name, replay_name = match.record("training"), match.record("replay")
    own_rows, field_rows = [], []
    tendencies: dict = {}
    examples: dict = {}
    allin_notes: dict = {}
    episode = 0
    for hand in hands:
        rng = np.random.default_rng([options.seed, job_seed, hand.hand])
        adjusted, note = _adjusted(hand, options, rng)
        allin_notes[note] = allin_notes.get(note, 0) + 1
        invested = hand_invested(hand.result)
        steps = []
        for item in hand.acts:
            event_record = f"{replay_name}:$.streams.public_events[{item.event}]"
            if item.player != match.participant:
                if item.auto or item.forfeited:
                    continue
                label = field_label(item.view, item.kind, item.to, item.all_in, options.fractions, options.ban_free_fold)
                field_rows.append({"view": item.view, "label": label, "hand": hand.hand, "rotation": hand.rotation,
                                   "player": item.player, "chair": item.chair, "street": item.street,
                                   "record": event_record,
                                   "official": {"action": item.kind, "to": item.to, "all_in": item.all_in}})
                _tally(tendencies, examples, "field", spot(item.view), field_outcome(item.view, item.kind, item.all_in),
                       f"{files.job_id} hand {hand.hand} {event_record}")
                continue
            if item.forfeited or item.event not in decision_of:
                continue
            decision = decision_of[item.event]
            label, problem = own_label(decision.observation, decision.action, options.fractions, options.ban_free_fold)
            record = f"{training_name}:{decision.line}"
            if label is not None:
                _tally(tendencies, examples, "own", spot(decision.observation),
                       outcome(decision.observation, label, options.fractions), f"{files.job_id} hand {hand.hand} {record}")
            steps.append({"view": decision.observation, "label": label, "problem": problem, "hand": hand.hand,
                          "rotation": hand.rotation, "chair": item.chair, "street": item.street, "record": record,
                          "event": event_record, "added": item.added, "kind": item.step_kind,
                          "auto": bool(item.auto or decision.auto), "requested": decision.action,
                          "applied": decision.applied,
                          "invested": float(decision.observation["me"]["invested"]) / unit})
        if not steps:
            continue
        chair = steps[0]["chair"]
        if options.reward_mode == "street":
            rewards = street_rewards([s["added"] for s in steps], [s["kind"] for s in steps],
                                     float(adjusted[chair] + invested[chair]), unit, options.fold_reward,
                                     options.check_bonus)
        else:
            rewards = np.zeros(len(steps))
            rewards[-1] = float(adjusted[chair]) / unit
        clean = not any(s["auto"] or s["label"] is None for s in steps)
        for position, (step, reward) in enumerate(zip(steps, rewards)):
            later = steps[position + 1] if position + 1 < len(steps) else None
            step.update(reward=float(reward), episode=episode, last=later is None,
                        cut=later is not None and STREET_IDS[later["street"]] != STREET_IDS[step["street"]],
                        clean=clean)
            own_rows.append(step)
        episode += 1
    summary.update(status="ok", hands=len(hands), own_decisions=len(own_rows), field_decisions=len(field_rows),
                   own_outside_support=sum(1 for row in own_rows if row["label"] is None),
                   own_auto=sum(1 for row in own_rows if row["auto"]), allin_adjustment=allin_notes)
    out = {"summary": summary, "tendencies": tendencies, "examples": examples}
    if not options.encode:
        return out
    encoder = _encoder(options)
    out["own"] = _encode(encoder, own_rows)
    out["field"] = _encode(encoder, field_rows)
    out["own_rows"] = [{key: row[key] for key in row if key != "view"} for row in own_rows]
    out["field_rows"] = [{key: row[key] for key in row if key != "view"} for row in field_rows]
    return out


_ENCODERS: dict = {}


def _encoder(options: Options) -> EncoderRNN:
    key = (options.fractions, options.mc_samples, options.ban_free_fold)
    if key not in _ENCODERS:
        _ENCODERS[key] = EncoderRNN(options.fractions, options.mc_samples, ban_free_fold=options.ban_free_fold)
    return _ENCODERS[key]


def _encode(encoder: EncoderRNN, rows: Sequence[Mapping]) -> dict | None:
    if not rows:
        return None
    batch = quantize_v2(encoder.encode_batch([row["view"] for row in rows]))
    return {key: batch[key] for key in NET_KEYS}


# -------------------------------------------------------------------- build


def _concat(parts: Sequence[dict | None], keys: Sequence[str]) -> dict:
    parts = [part for part in parts if part is not None]
    return {key: np.concatenate([part[key] for part in parts]) for key in keys} if parts else {}


def _sha256(path: Path) -> str:
    return tr.sha256_file(path)


def build_dataset(inputs: Sequence[str | Path], out: str | Path, init: str | Path, *,
                  behaviors: Sequence[str | Path] = (), competition: str | None = tr.MAIN_COMPETITION,
                  allow_synthetic: bool = False, include_excluded: bool = False, require_manifest: bool = False,
                  workers: int = 1, limit: int | None = None, dry_run: bool = False, log=print) -> dict:
    """Build the dataset directory (module docstring). With `dry_run`, every job is loaded,
    attributed, re-simulated, and paired, nothing is encoded, and nothing is written."""
    from poker.train import export_rnn

    source = export_rnn.load_source(init)
    cfg = source.cfg
    files = tr.discover(inputs, include_excluded=include_excluded)
    if limit is not None:
        files = files[:limit]
    if not files:
        raise tr.TraceError(f"no trace files under {list(map(str, inputs))}")
    options = Options.from_config(cfg, competition=competition, allow_synthetic=allow_synthetic,
                                  require_manifest=require_manifest, manifest=tr.manifest_index(inputs),
                                  encode=not dry_run)
    log(f"trace-ft build: {len(files)} jobs from {', '.join(map(str, inputs))}"
        f"{' (dry run: no encoding, nothing written)' if dry_run else ''}")
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(process_job, files, [options] * len(files)))
    else:
        results = [process_job(job, options) for job in files]
    candidates = [load_behavior(path) for path in dict.fromkeys([str(init), *map(str, behaviors)])]
    for candidate in candidates:
        if (candidate.fractions, candidate.mc_samples, candidate.ban_free_fold) != (
                options.fractions, options.mc_samples, options.ban_free_fold):
            raise ValueError(f"behavior {candidate.path} has a different encoder or action set than {init}")
    jobs, own_parts, field_parts, own_meta, field_meta = [], [], [], [], []
    tendencies: dict = {}
    examples: dict = {}
    for job_index, result in enumerate(results):
        summary = result["summary"]
        jobs.append(summary)
        if summary.get("status") != "ok":
            log(f"  {summary['job_id']}: {summary.get('status')}: {summary.get('reason')}")
            continue
        for role, cells in result["tendencies"].items():
            for where, counts in cells.items():
                for name, count in counts.items():
                    cell = tendencies.setdefault(role, {}).setdefault(where, {})
                    cell[name] = cell.get(name, 0) + count
                    listed = examples.setdefault(role, {}).setdefault(where, {}).setdefault(name, [])
                    listed += result["examples"][role][where][name][:EXAMPLES_PER_CELL - len(listed)]
        if dry_run:
            summary["behavior"] = identify(summary.get("source_hash"), None, np.zeros(0, dtype=np.int64), candidates) \
                if summary.get("source_hash") else {"behavior": None, "by": "likelihood",
                                                    "reason": "no source_hash: tested by likelihood when built"}
            continue
        own_meta_rows = result["own_rows"]
        labels = np.array([row["label"] if row["label"] is not None else -1 for row in own_meta_rows], dtype=np.int64)
        verdict = identify(summary.get("source_hash"), result["own"], labels, candidates)
        summary["behavior"] = verdict
        own = result["own"]
        if own is not None:
            count = labels.size
            mu = np.full((count, act.num_actions(cfg.raise_fractions)), np.nan, dtype=np.float32)
            usable_job = False
            if verdict.get("behavior") and verdict["variant"].startswith("sample/"):
                behavior = next(b for b in candidates if b.name == verdict["behavior"])
                mu = policy_log_probs(behavior.model_config, behavior.tensors[verdict["variant"].split("/")[1]], own)
                support = likelihood(mu, labels)
                verdict["support"] = support
                usable_job = True
                if verdict["by"] == "source_hash" and support["outside"]:
                    verdict["reason"] = (f"{support['outside']} of {count} requested actions are outside the "
                                         "identified policy's support; own rows are not used")
                    usable_job = False
            elif verdict.get("behavior"):
                verdict["reason"] = "greedy behavior has no support off its argmax; own rows are not used"
            safe = np.where(labels >= 0, labels, 0)
            logp = np.where(labels >= 0, mu[np.arange(count), safe], np.nan).astype(np.float32)
            clean = np.array([row["clean"] for row in own_meta_rows], dtype=bool)
            row_ok = clean & usable_job & np.isfinite(logp) & (np.nan_to_num(logp, nan=-np.inf) > SUPPORT_LOGP)
            episode_ids = np.array([row["episode"] for row in own_meta_rows], dtype=np.int64)
            usable = row_ok & ~np.isin(episode_ids, episode_ids[~row_ok])
            own.update(action=np.where(labels >= 0, labels, -1).astype(np.int8), logp=logp, mu_logp=mu.astype(np.float32),
                       reward=np.array([row["reward"] for row in own_meta_rows], dtype=np.float32),
                       last=np.array([row["last"] for row in own_meta_rows], dtype=bool),
                       cut=np.array([row["cut"] for row in own_meta_rows], dtype=bool),
                       invested=np.array([row["invested"] for row in own_meta_rows], dtype=np.float32),
                       usable=usable, job=np.full(count, job_index, dtype=np.int32),
                       hand=np.array([row["hand"] for row in own_meta_rows], dtype=np.int16),
                       episode=episode_ids.astype(np.int32))
            own_parts.append(own)
            for row, ok, own_ok in zip(own_meta_rows, usable, row_ok):
                if ok:
                    reason = None
                elif not usable_job:
                    reason = verdict.get("reason") or "behavior not identified"
                elif row["problem"] or row["auto"]:
                    reason = row["problem"] or "auto or faulted action"
                elif not own_ok:
                    reason = "another decision of this seat-hand is excluded" if row["clean"] is False \
                        else "outside the behavior policy's support"
                else:
                    reason = "another decision of this seat-hand is excluded"
                own_meta.append({"role": "own", "job": summary["job_id"], "hand": row["hand"],
                                 "rotation": row["rotation"], "chair": row["chair"], "street": row["street"],
                                 "record": row["record"], "event": row["event"], "label": row["label"],
                                 "requested": row["requested"], "applied": row["applied"],
                                 "reward": round(row["reward"], 6), "usable": bool(ok), "excluded": reason})
            summary["own_usable"] = int(usable.sum())
        field_ = result["field"]
        if field_ is not None:
            field_rows = result["field_rows"]
            field_.update(action=np.array([row["label"] for row in field_rows], dtype=np.int8),
                          job=np.full(len(field_rows), job_index, dtype=np.int32),
                          hand=np.array([row["hand"] for row in field_rows], dtype=np.int16))
            field_parts.append(field_)
            for row in field_rows:
                field_meta.append({"role": "field", "job": summary["job_id"], "hand": row["hand"],
                                   "rotation": row["rotation"], "chair": row["chair"], "player": row["player"],
                                   "street": row["street"], "record": row["record"], "label": row["label"],
                                   "official": row["official"]})
    counts = {
        "jobs": len(jobs),
        "jobs_ok": sum(1 for job in jobs if job.get("status") == "ok"),
        "jobs_refused": sum(1 for job in jobs if job.get("status") != "ok"),
        "own_decisions": sum(job.get("own_decisions", 0) for job in jobs),
        "own_usable": sum(job.get("own_usable", 0) for job in jobs),
        "field_decisions": sum(job.get("field_decisions", 0) for job in jobs),
        "behavior_identified": sum(1 for job in jobs if (job.get("behavior") or {}).get("behavior")),
    }
    manifest = {
        "format": DATASET_FORMAT,
        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "synthetic": any(job.get("synthetic") for job in jobs),
        "dry_run": dry_run,
        "inputs": [str(item) for item in inputs],
        "init": {"path": str(init), **{key: source.provenance.get(key) for key in
                                        ("file", "kind", "preset", "weights_sha256", "parameters", "updates")}},
        "behaviors": [{"name": b.name, "path": b.path, "weights_sha256": b.weights_sha256, "code_sha256": b.hashes}
                      for b in candidates],
        "encoder": {"encoding_version": ENCODING_VERSION_V2, "fractions": list(options.fractions),
                    "mc_samples": options.mc_samples, "ban_free_fold": options.ban_free_fold},
        "rewards": {"mode": options.reward_mode, "scale": options.reward_scale,
                    "unit_chips": options.unit, "fold_reward": options.fold_reward,
                    "check_bonus": options.check_bonus, "allin_ev": options.allin_ev,
                    "allin_samples": options.allin_samples, "blinds": list(OFFICIAL_BLINDS)},
        "counts": counts,
        "tendencies": tendencies,
        "tendency_examples": examples,
        "jobs": jobs,
    }
    if dry_run:
        log(json.dumps(counts))
        return manifest
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    own_keys = NET_KEYS + ("action", "logp", "mu_logp", "reward", "last", "cut", "invested", "usable", "job", "hand",
                           "episode")
    field_keys = NET_KEYS + ("action", "job", "hand")
    own_arrays = _concat(own_parts, own_keys)
    if own_arrays:
        offsets = np.cumsum([0] + [int(part["episode"].max()) + 1 if part["episode"].size else 0
                                   for part in own_parts[:-1]])
        own_arrays["episode"] = np.concatenate([part["episode"] + offset for part, offset in zip(own_parts, offsets)])
    files_written = {}
    for name, arrays in (("own.npz", own_arrays), ("field.npz", _concat(field_parts, field_keys))):
        path = out / name
        np.savez(path, **arrays)
        files_written[name] = _sha256(path)
    with (out / "rows.jsonl").open("w", encoding="utf-8") as handle:
        for index, row in enumerate(own_meta):
            handle.write(json.dumps({"row": index, **row}, sort_keys=True) + "\n")
        for index, row in enumerate(field_meta):
            handle.write(json.dumps({"row": index, **row}, sort_keys=True) + "\n")
    files_written["rows.jsonl"] = _sha256(out / "rows.jsonl")
    manifest["files"] = files_written
    (out / "dataset.json").write_text(json.dumps(manifest, indent=1, sort_keys=True, default=str) + "\n",
                                      encoding="utf-8")
    log(json.dumps(counts))
    return manifest


def load_dataset(path: str | Path) -> tuple[dict, dict, dict]:
    """(`dataset.json`, own arrays, field arrays), checking each file's sha256 against the manifest."""
    path = Path(path)
    manifest = json.loads((path / "dataset.json").read_text(encoding="utf-8"))
    if manifest.get("format") != DATASET_FORMAT:
        raise ValueError(f"{path} is not a {DATASET_FORMAT} directory")
    for name, digest in (manifest.get("files") or {}).items():
        if _sha256(path / name) != digest:
            raise ValueError(f"{path / name} sha256 differs from dataset.json")
    arrays = []
    for name in ("own.npz", "field.npz"):
        with np.load(path / name) as data:
            arrays.append({key: data[key] for key in data.files})
    return manifest, arrays[0], arrays[1]
