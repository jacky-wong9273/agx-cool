"""Fine-tune a cash-rnn checkpoint on collected official poker-4-cash match traces.

    # dataset from official trace files (a corpus directory, job directories, or files)
    python -m poker.train.trace_ft build --traces ~/agx-traces --init runs/cashrnn/best.pt --out runs/trace_ft/data
    # offline fine-tune (stage A); writes best.pt, final.pt, train.jsonl, final_report.json
    python -m poker.train.trace_ft train --data runs/trace_ft/data --init runs/cashrnn/best.pt --out runs/trace_ft
    # the unchanged export path and gates
    python -m poker.train.export_rnn --ckpt runs/trace_ft/best.pt --out export/cashrnn_trace_ft.js

    # synthetic fixture for a CPU dry run (NOT official data; see the printed commands)
    python -m poker.train.trace_ft fixture --out /tmp/trace_ft_fixture

`build` reads official traces with `traces.py` (attribution, integrity, replay
re-simulation, own-view parity, leak guard) and writes the dataset with
`trace_data.py`. `train` is stage A of docs/poker/DESIGN_cash_rnn_trace_ft.md:

- It starts from the init checkpoint's weights and keeps its config except the
  `TRACE_FT_FIELDS` of the `rnn-trace-ft` preset, so the encoder, the action set
  with the free-check fold ban, the street rewards, and the model shape are the
  init's, and the result exports through `export_rnn` like the init did.
- Only our own decisions from matches whose behavior policy was identified
  train the policy. The loss is the #253 PPO loss in `ppo.PPOLearner`, unchanged:
  clipped ratio against the recorded behavior's log-probability, dual clip,
  street chip-flow rewards with lambda `street_lambda` across streets,
  per-street advantage normalization, per-street heads, entropy. The magnet is
  the init and is never refreshed, so its KL term anchors every step to the init.
- The value heads are fitted first with every other weight frozen, so the policy
  is exactly the init's until the first policy step.
- Whole jobs are held out. After every pass over the training jobs the held-out
  KL(pi || behavior) must stay under `trace_max_kl` (else the pass is undone and
  training stops), and the held-out gain over the init is estimated per
  seat-hand as sum_t (min(pi/mu, cap) - min(pi_init/mu, cap)) * A_t with A from the
  warmed-up critic. `best.pt` is the pass whose lower bound (mean - z * se over
  held-out seat-hands) is highest and above 0; when none is, `best.pt` holds the
  init weights and the report says so. These are offline estimates on recorded
  decisions, not official results.
"""

from __future__ import annotations

import argparse
import copy
import datetime as dt
import hashlib
import json
import math
import time
from dataclasses import replace
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from poker.train import actions as act
from poker.train import traces as tr
from poker.train.checkpoint import atomic_save, cpu_state, load, weights_sha256
from poker.train.config import TRACE_FT_FIELDS, TrainConfig, preset
from poker.train.features_rnn import ENCODING_VERSION_V2
from poker.train.model_rnn import batch_to_tensors_rnn
from poker.train.ppo import RNN_NET_INPUTS, PPOLearner, gae

# runs/cashrnn/best.pt (snapshot s021, slurm job 146966): the weights of live poker v12,
# whose int8 sampled export has code sha256 4dcd1948... (receipt PR #257).
LIVE_V12_WEIGHTS = "631283eabfcbb227b7f344a79d8feb7c4b736deed3b0ca782db36ef8fcd44a03"
LIVE_V12_CODE = "4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c"
REPORT_FORMAT = "poker.train trace-ft report v1"
DRY_RUN_ROWS = 512
CAVEAT = ("offline estimate on recorded official decisions with a fixed critic; not an official result, not a tip, "
          "and not evidence of improvement on agx.cool")


def dataset_sha256(path: str | Path) -> str:
    return hashlib.sha256((Path(path) / "dataset.json").read_bytes()).hexdigest()


def fine_tune_config(init_cfg: TrainConfig, **overrides) -> TrainConfig:
    """The init's config with the rnn-trace-ft fields (and overrides of those fields) on top."""
    unknown = set(overrides) - set(TRACE_FT_FIELDS)
    if unknown:
        raise ValueError(f"not fine-tune fields: {sorted(unknown)}")
    base = preset("rnn-trace-ft").with_overrides(**overrides)
    return replace(init_cfg, **{name: getattr(base, name) for name in TRACE_FT_FIELDS})


def split_jobs(job_ids: list[str], fraction: float) -> tuple[list[int], list[int]]:
    """Indices of training and held-out jobs. The split depends only on the job ids."""
    order = sorted(range(len(job_ids)), key=lambda i: hashlib.sha256(job_ids[i].encode("utf-8")).hexdigest())
    held = 0 if len(order) < 2 or fraction <= 0 else min(len(order) - 1, max(1, round(fraction * len(order))))
    return sorted(order[held:]), sorted(order[:held])


def _rows(own: dict, mask: np.ndarray) -> dict:
    return {key: value[mask] for key, value in own.items()}


def _forward(model: torch.nn.Module, data: dict, device: torch.device, step: int = 4096) -> tuple[np.ndarray, np.ndarray]:
    """Masked log-probabilities and values for every row."""
    total = data["legal"].shape[0]
    log_probs = np.zeros(data["legal"].shape, dtype=np.float32)
    values = np.zeros(total, dtype=np.float32)
    model.eval()
    with torch.no_grad():
        for start in range(0, total, step):
            index = slice(start, min(start + step, total))
            logits, value = model(**batch_to_tensors_rnn({key: data[key][index] for key in RNN_NET_INPUTS}, device))
            log_probs[index] = torch.log_softmax(logits.float(), dim=-1).cpu().numpy()
            values[index] = value.float().cpu().numpy()
    return log_probs, values


def _lambda(cfg: TrainConfig, data: dict):
    return np.where(data["cut"], cfg.street_lambda, cfg.gae_lambda) if cfg.street_lambda >= 0 else cfg.gae_lambda


def warm_critic(model: torch.nn.Module, data: dict, cfg: TrainConfig, device: torch.device, passes: int,
                generator: torch.Generator) -> list[dict]:
    """Fit the value heads to the training rows' returns with every other weight frozen."""
    heads = [param for name, param in model.named_parameters() if name.startswith("value_heads.")]
    frozen = [param for name, param in model.named_parameters() if not name.startswith("value_heads.")]
    for param in frozen:
        param.requires_grad_(False)
    optimizer = torch.optim.AdamW(heads, lr=cfg.trace_critic_lr, weight_decay=0.0)
    total = data["action"].shape[0]
    history = []
    try:
        for index in range(passes):
            _, values = _forward(model, data, device)
            _, returns = gae(values, data["reward"], data["last"], _lambda(cfg, data))
            variance = float(np.var(returns))
            explained = 1.0 - float(np.var(returns - values)) / variance if variance > 1e-12 else 0.0
            losses = []
            model.train()
            for _ in range(cfg.epochs):
                order = torch.randperm(total, generator=generator)
                for start in range(0, total, cfg.minibatch):
                    rows = order[start:start + cfg.minibatch].numpy()
                    _, value = model(**batch_to_tensors_rnn({key: data[key][rows] for key in RNN_NET_INPUTS}, device))
                    target = torch.as_tensor(returns[rows], device=device)
                    loss = F.huber_loss(value.float(), target, delta=cfg.huber_delta)
                    optimizer.zero_grad(set_to_none=True)
                    loss.backward()
                    optimizer.step()
                    losses.append(loss.item())
            history.append({"pass": index + 1, "explained_variance_before": round(explained, 4),
                            "value_loss": round(float(np.mean(losses)), 6) if losses else None})
    finally:
        for param in frozen:
            param.requires_grad_(True)
        model.eval()
    return history


def evaluate(log_pi: np.ndarray, log_init: np.ndarray, data: dict, advantages: np.ndarray,
             cfg: TrainConfig, unit_chips: float, bb: int) -> dict:
    """KL to the behavior and to the init, fold propensity, and the importance-weighted gain over the init."""
    legal = data["legal"]
    mu = data["mu_logp"]
    pi = np.exp(log_pi)
    kl_mu = np.where(legal, pi * (log_pi - np.where(legal, mu, 0.0)), 0.0).sum(axis=1)
    kl_init = np.where(legal, pi * (log_pi - np.where(legal, log_init, 0.0)), 0.0).sum(axis=1)
    rows = np.arange(legal.shape[0])
    actions = data["action"].astype(np.int64)
    cap = cfg.trace_ratio_cap
    weight = np.minimum(np.exp(log_pi[rows, actions] - data["logp"]), cap)
    weight_init = np.minimum(np.exp(log_init[rows, actions] - data["logp"]), cap)
    _, episode = np.unique(data["episode"], return_inverse=True)
    count = int(episode.max()) + 1 if episode.size else 0
    per_hand = np.bincount(episode, weights=(weight - weight_init) * advantages, minlength=count)
    mean = float(per_hand.mean()) if count else 0.0
    se = float(per_hand.std(ddof=1) / math.sqrt(count)) if count > 1 else float("inf")
    fold_legal = legal[:, act.FOLD]
    to_bb = unit_chips / bb
    return {
        "rows": int(legal.shape[0]),
        "seat_hands": count,
        "kl_behavior": round(max(float(kl_mu.mean()), 0.0), 6) if kl_mu.size else 0.0,
        "kl_init": round(max(float(kl_init.mean()), 0.0), 6) if kl_init.size else 0.0,
        "fold_prob": round(float(pi[fold_legal, act.FOLD].mean()), 4) if fold_legal.any() else None,
        "fold_prob_behavior": round(float(np.exp(mu[fold_legal, act.FOLD]).mean()), 4) if fold_legal.any() else None,
        "gain_bb_per_seat_hand": round(mean * to_bb, 5),
        "gain_se_bb": round(se * to_bb, 5) if math.isfinite(se) else None,
        "gain_lcb_bb": round((mean - cfg.trace_lcb_z * se) * to_bb, 5) if math.isfinite(se) else None,
    }


def _advantages(model, data, cfg, device) -> np.ndarray:
    _, values = _forward(model, data, device)
    advantages, _ = gae(values, data["reward"], data["last"], _lambda(cfg, data))
    return advantages


def _limit_rows(data: dict, rows: int) -> dict:
    """The first whole seat-hands holding at most `rows` decisions."""
    ends = np.flatnonzero(data["last"])
    keep = ends[ends < rows]
    stop = int(keep[-1]) + 1 if keep.size else int(ends[0]) + 1 if ends.size else 0
    return {key: value[:stop] for key, value in data.items()}


def _save(path: Path, weights: dict, cfg: TrainConfig, source, init_meta: dict, ft: dict) -> str:
    meta = {"config": cfg.to_dict(), "model_config": source.model_config.to_dict(),
            "encoding_version": ENCODING_VERSION_V2, "state": dict(init_meta.get("state") or {}), "trace_ft": ft}
    if init_meta.get("teacher"):
        meta["teacher"] = init_meta["teacher"]
    atomic_save({"learner": {"model": weights}, "meta": meta}, path)
    return weights_sha256(weights)


def train(data_dir: str | Path, init: str | Path, out: str | Path, *, expect_init: str = LIVE_V12_WEIGHTS,
          dry_run: bool = False, device: str | None = None, log=print, **overrides) -> dict:
    from poker.train import export_rnn
    from poker.train import trace_data as td

    started = time.time()
    data_dir, init, out = Path(data_dir), Path(init), Path(out)
    if (out / "final_report.json").is_file():
        raise SystemExit(f"{out} already holds a finished fine-tune (final_report.json); choose another --out")
    if out.resolve() == init.resolve().parent:
        raise SystemExit("--out must not be the init checkpoint's directory: best.pt there is the init")
    manifest, own, _ = td.load_dataset(data_dir)
    if manifest.get("dry_run"):
        raise SystemExit(f"{data_dir} was built with --dry-run and holds no arrays")
    source = export_rnn.load_source(init)
    init_sha = source.provenance["weights_sha256"]
    if expect_init != "any" and init_sha != expect_init:
        raise SystemExit(f"init weights sha256 {init_sha} is not the expected {expect_init} (live v12's s021 by "
                         "default); pass --expect-init-sha256 to fine-tune another cash-rnn checkpoint")
    if manifest["init"]["weights_sha256"] != init_sha:
        raise SystemExit(f"{data_dir} was built for init {manifest['init']['weights_sha256']}, not {init_sha}")
    cfg0 = source.cfg
    encoder = {"encoding_version": ENCODING_VERSION_V2, "fractions": list(cfg0.raise_fractions),
               "mc_samples": cfg0.mc_samples, "ban_free_fold": cfg0.ban_free_fold}
    if manifest["encoder"] != encoder:
        raise SystemExit(f"dataset encoder {manifest['encoder']} != init encoder {encoder}")
    if not cfg0.ban_free_fold:
        raise SystemExit("the init does not ban folding on a free check; the fine-tune keeps that ban")
    cfg = fine_tune_config(cfg0, **{key: value for key, value in overrides.items() if value is not None})
    if dry_run:
        cfg = replace(cfg, trace_updates=1, trace_critic_warmup=1, epochs=1, minibatch=256, device="cpu", amp=False)
    torch.manual_seed(cfg.seed)
    generator = torch.Generator().manual_seed(cfg.seed)
    want = device or cfg.device
    run_device = torch.device("cuda" if want == "auto" and torch.cuda.is_available() else
                              "cpu" if want == "auto" else want)

    jobs = manifest["jobs"]
    usable = own.get("usable", np.zeros(0, dtype=bool))
    used_jobs = sorted(set(own["job"][usable].tolist())) if usable.any() else []
    if not used_jobs:
        raise SystemExit(f"{data_dir} has no usable own decisions (behavior identified for "
                         f"{manifest['counts']['behavior_identified']} of {manifest['counts']['jobs']} jobs)")
    train_idx, val_idx = split_jobs([jobs[i]["job_id"] for i in used_jobs], cfg.trace_val_fraction)
    train_jobs, val_jobs = [used_jobs[i] for i in train_idx], [used_jobs[i] for i in val_idx]
    train_data = _rows(own, usable & np.isin(own["job"], train_jobs))
    val_data = _rows(own, usable & np.isin(own["job"], val_jobs))
    if dry_run:
        train_data, val_data = _limit_rows(train_data, DRY_RUN_ROWS), _limit_rows(val_data, DRY_RUN_ROWS)
    unit_chips, bb = float(manifest["rewards"]["unit_chips"]), int(manifest["rewards"]["blinds"][1])
    plan = {"init": str(init), "init_weights_sha256": init_sha, "dataset": str(data_dir),
            "dataset_sha256": dataset_sha256(data_dir), "synthetic": bool(manifest.get("synthetic")),
            "train_jobs": len(train_jobs), "train_rows": int(train_data["action"].shape[0]),
            "val_jobs": len(val_jobs), "val_rows": int(val_data["action"].shape[0]), "device": str(run_device),
            "dry_run": dry_run, "fields": {name: getattr(cfg, name) for name in TRACE_FT_FIELDS}}
    log("trace-ft train: " + json.dumps({k: v for k, v in plan.items() if k != "fields"}))
    if plan["synthetic"]:
        log("trace-ft train: SYNTHETIC dataset (fixture): outputs are for testing only")

    out.mkdir(parents=True, exist_ok=True)
    (out / "config.json").write_text(cfg.dumps() + "\n", encoding="utf-8")
    init_payload = load(init)
    init_meta = init_payload.get("meta") or {} if isinstance(init_payload, dict) and "learner" in init_payload else {}
    init_weights = {key: value.float() for key, value in source.weights.items()}
    learner = PPOLearner(cfg, source.model_config, run_device)
    learner.model.load_state_dict(init_weights)
    learner.refresh_magnet()
    warmup = warm_critic(learner.model, train_data, cfg, run_device, cfg.trace_critic_warmup, generator)
    log(f"trace-ft train: critic warm-up {warmup}")
    critic = copy.deepcopy(learner.model)
    splits = {"train": train_data, **({"val": val_data} if val_jobs else {})}
    advantages = {name: _advantages(critic, data, cfg, run_device) for name, data in splits.items()}
    log_init = {name: _forward(critic, data, run_device)[0] for name, data in splits.items()}
    judge = "val" if val_jobs else "train"

    def measure() -> dict:
        return {name: evaluate(_forward(learner.model, data, run_device)[0], log_init[name], data, advantages[name],
                               cfg, unit_chips, bb) for name, data in splits.items()}

    history = [{"update": 0, **measure()}]
    best = {"update": 0, "lcb": 0.0, "weights": cpu_state(learner.model), "metrics": history[0]}
    stop = f"completed {cfg.trace_updates} passes"
    previous = cpu_state(learner.model)
    with (out / "train.jsonl").open("w", encoding="utf-8") as handle:
        handle.write(json.dumps({"update": 0, "warmup": warmup, **history[0]}) + "\n")
        for update in range(1, cfg.trace_updates + 1):
            stats = learner.update(train_data, progress=(update - 1) / max(cfg.trace_updates, 1))
            metrics = measure()
            row = {"update": update, **metrics,
                   "learner": {key: round(float(value), 6) for key, value in stats.items()
                               if isinstance(value, (int, float))}}
            handle.write(json.dumps(row) + "\n")
            handle.flush()
            if metrics[judge]["kl_behavior"] > cfg.trace_max_kl:
                learner.model.load_state_dict(previous)
                stop = (f"update {update}: held-out KL(pi || behavior) {metrics[judge]['kl_behavior']} > "
                        f"trace_max_kl {cfg.trace_max_kl}; update undone")
                break
            history.append(row)
            previous = cpu_state(learner.model)
            lcb = metrics["val"]["gain_lcb_bb"] if val_jobs else None
            if lcb is not None and lcb > best["lcb"]:
                best = {"update": update, "lcb": lcb, "weights": previous, "metrics": row}
            log(f"trace-ft update {update}: " + json.dumps({name: {key: metrics[name][key] for key in
                ("kl_behavior", "kl_init", "fold_prob", "gain_bb_per_seat_hand", "gain_lcb_bb")} for name in metrics}))
    final_update = history[-1]["update"]
    selected = "init" if best["update"] == 0 else f"update {best['update']}"
    if not val_jobs:
        selected_reason = "no held-out jobs: best.pt is the init"
    elif best["update"] == 0:
        selected_reason = "no update's held-out gain lower bound beat the init; best.pt is the init"
    else:
        selected_reason = f"highest held-out gain lower bound ({best['lcb']} bb per seat-hand) above the init's 0"
    ft = {"init_weights_sha256": init_sha, "init_file": init.name, "dataset_sha256": plan["dataset_sha256"],
          "jobs": len(train_jobs), "decisions": plan["train_rows"], "val_jobs": len(val_jobs),
          "val_decisions": plan["val_rows"], "synthetic": plan["synthetic"], "dry_run": dry_run}
    outputs = {
        "best.pt": _save(out / "best.pt", best["weights"], cfg, source, init_meta,
                         {**ft, "updates": best["update"], "selected": selected}),
        "final.pt": _save(out / "final.pt", previous, cfg, source, init_meta,
                          {**ft, "updates": final_update, "selected": f"update {final_update}"}),
    }
    report = {
        "format": REPORT_FORMAT,
        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "seconds": round(time.time() - started, 1),
        "caveat": CAVEAT,
        "plan": plan,
        "init_provenance": source.provenance,
        "expect_init_sha256": expect_init,
        "train_jobs": [jobs[i]["job_id"] for i in train_jobs],
        "val_jobs": [jobs[i]["job_id"] for i in val_jobs],
        "critic_warmup": warmup,
        "updates_kept": final_update,
        "stop": stop,
        "best": {"update": best["update"], "selected": selected, "reason": selected_reason,
                 "metrics": {k: v for k, v in best["metrics"].items() if k != "learner"}},
        "final": {k: v for k, v in history[-1].items() if k != "learner"},
        "outputs_weights_sha256": outputs,
        "export": f"python -m poker.train.export_rnn --ckpt {out / 'best.pt'} --out export/cashrnn_trace_ft.js",
    }
    (out / "final_report.json").write_text(json.dumps(report, indent=1, default=str) + "\n", encoding="utf-8")
    log(f"trace-ft train: {stop}; best.pt = {selected} ({selected_reason}); report {out / 'final_report.json'}")
    return report


def _competition(value: str) -> str | None:
    if value == "any":
        return None
    if value == "main":
        return tr.MAIN_COMPETITION
    if not tr.UUID.fullmatch(value):
        raise SystemExit("--competition is main, any, or a competition uuid")
    return value


def main(argv: list[str] | None = None) -> dict:
    parser = argparse.ArgumentParser(prog="python -m poker.train.trace_ft", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    build = sub.add_parser("build", help="dataset from official trace files")
    build.add_argument("--traces", nargs="+", required=True,
                       help="corpus directories (manifest.json, jobs/, training/, replay/), job directories, or files")
    build.add_argument("--init", required=True, help="the checkpoint to fine-tune (runs/cashrnn/best.pt for live v12)")
    build.add_argument("--out", required=True)
    build.add_argument("--behavior", action="append", default=[],
                       help="another checkpoint that may have played some matches (repeatable); the init is always one")
    build.add_argument("--competition", default="main", help="main (default), any, or a competition uuid")
    build.add_argument("--include-excluded", action="store_true", help="also read excluded/ subtrees of a corpus")
    build.add_argument("--require-manifest", action="store_true", help="refuse files no manifest.json lists")
    build.add_argument("--allow-synthetic", action="store_true", help="accept trace_fixture files (tests only)")
    build.add_argument("--workers", type=int, default=1)
    build.add_argument("--limit", type=int, default=None, help="first N jobs only")
    build.add_argument("--dry-run", action="store_true", help="check and count; no encoding, nothing written")

    fit = sub.add_parser("train", help="offline fine-tune (stage A)")
    fit.add_argument("--data", required=True)
    fit.add_argument("--init", required=True)
    fit.add_argument("--out", required=True)
    fit.add_argument("--expect-init-sha256", default=LIVE_V12_WEIGHTS,
                     help="weights sha256 the init must have (default: live v12's s021), or any")
    fit.add_argument("--updates", type=int, default=None, help="passes over the training jobs (trace_updates)")
    fit.add_argument("--lr", type=float, default=None)
    fit.add_argument("--max-kl", type=float, default=None, help="held-out KL(pi || behavior) stop (trace_max_kl)")
    fit.add_argument("--val-fraction", type=float, default=None)
    fit.add_argument("--critic-warmup", type=int, default=None)
    fit.add_argument("--seed", type=int, default=None)
    fit.add_argument("--device", default=None, choices=("auto", "cpu", "cuda"))
    fit.add_argument("--dry-run", action="store_true",
                     help="CPU, one critic pass and one update on at most 512 rows; outputs are marked dry_run")

    fixture = sub.add_parser("fixture", help="synthetic official-format matches for a dry run (NOT official)")
    fixture.add_argument("--out", required=True)
    fixture.add_argument("--init", default=None, help="checkpoint our seat plays; default: a random-init one")
    fixture.add_argument("--seed", type=int, default=1)
    fixture.add_argument("--matches", type=int, default=3)
    fixture.add_argument("--hands", type=int, default=45)

    args = parser.parse_args(argv)
    if args.command == "build":
        from poker.train.trace_data import build_dataset

        return build_dataset(args.traces, args.out, args.init, behaviors=args.behavior,
                             competition=_competition(args.competition), allow_synthetic=args.allow_synthetic,
                             include_excluded=args.include_excluded, require_manifest=args.require_manifest,
                             workers=args.workers, limit=args.limit, dry_run=args.dry_run)
    if args.command == "train":
        return train(args.data, args.init, args.out, expect_init=args.expect_init_sha256, dry_run=args.dry_run,
                     device=args.device, trace_updates=args.updates, lr=args.lr, trace_max_kl=args.max_kl,
                     trace_val_fraction=args.val_fraction, trace_critic_warmup=args.critic_warmup, seed=args.seed)
    from poker.train import trace_fixture as fx

    out = Path(args.out)
    init = Path(args.init) if args.init else fx.write_random_checkpoint(out / "random_init.pt", args.seed)
    written = [fx.write_match(out / "traces", init, seed=args.seed + index, hands=args.hands,
                              participant=(3 + index) % tr.SEATS, schema="v2" if index % 2 == 0 else "v3")
               for index in range(args.matches)]
    print(f"SYNTHETIC fixture (not official traces): {len(written)} matches under {out / 'traces'}")
    print(f"  python -m poker.train.trace_ft build --traces {out / 'traces'} --init {init} --out {out / 'data'} "
          "--competition any --allow-synthetic --require-manifest")
    print(f"  python -m poker.train.trace_ft train --data {out / 'data'} --init {init} --out {out / 'run'} "
          "--expect-init-sha256 any --dry-run")
    print(f"  python -m poker.train.export_rnn --ckpt {out / 'run' / 'best.pt'} --out {out / 'export.js'}")
    return {"matches": [{key: str(value) for key, value in item.items()} for item in written], "init": str(init)}


if __name__ == "__main__":
    main()
