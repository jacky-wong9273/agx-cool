"""Train a cash-table policy by league self-play PPO on `poker.sim`.

One learner process owns the GPU. `actors` CPU processes run `SelfPlayWorker`
tables and stream learner-seat episodes back. One evaluation process scores
snapshots on duplicate deals. The run stops training at
`budget - final_eval_reserve`, writes `final.pt`, runs the final evaluation,
and writes `final_report.json`.

Run directory layout:

- `config.json`: resolved configuration
- `train.jsonl`: banner line, then one line per PPO update
- `hands.jsonl`: banner line, then one learner-seat summary per 1000 table
  hands per actor (`log_every_hands`)
- `eval.jsonl`: one line per evaluation
- `latest.pt` (every `checkpoint_minutes`), `final.pt`, `best.pt`
- `snapshots/sNNN.pt` and `league.json` (the opponent manifest actors poll)
- `final_report.json`

Usage:

    cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch
    python -m poker.train.train --preset full24h --run-dir runs/cash24
    python -m poker.train.train --run-dir runs/cash24 --resume
    python -m poker.train.train --preset smoke --run-dir /tmp/smoke

cash-rnn (docs/poker/DESIGN_cash_rnn_distill.md), distilling from the full24h best.pt:

    cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch
    python -m poker.train.train --preset rnn-distill --device cuda --seats 6 \
        --teacher runs/cash24/best.pt --run-dir runs/cashrnn
    python -m poker.train.train --preset rnn-distill --device cuda --seats 6 \
        --teacher runs/cash24/best.pt --run-dir runs/cashrnn --dry-run
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
import queue
import sys
import threading
import time
import traceback
from pathlib import Path

import numpy as np
import torch
import torch.multiprocessing as mp

from poker.train import actions as act
from poker.train.checkpoint import atomic_save, cpu_state, load, load_weights
from poker.train.config import PRESETS, TrainConfig, allocated_cpus, preset
from poker.train.evaluate import evaluate_weights
from poker.train.features import ENCODING_VERSION, MAX_TOKENS, SCALAR_DIM, TOKEN_DIM
from poker.train.features_rnn import ENCODING_VERSION_V2, MAX_TOKENS_V2, SCALAR_DIM_V2, TOKEN_DIM_V2
from poker.train.model import ModelConfig, build_model, count_parameters, model_config_from_dict
from poker.train.model_rnn import RecurrentConfig
from poker.train.ppo import DATA_KEYS, RNN_DATA_KEYS, PPOLearner, assemble, gpu_memory_probe
from poker.train.selfplay import SelfPlayWorker
from poker.train.selfplay_rnn import RecurrentSelfPlayWorker, load_teacher

BANNER = "poker-train cash-nn v1 (league self-play PPO on poker.sim, rsi-poker-4.1 cash 100/200, 10000 refill)"
BANNER_RNN = (
    "poker-train cash-rnn v1 (league self-play PPO with decaying cash-nn v1 distillation on poker.sim, "
    "rsi-poker-4.1 official views at 50/100 in 6-max 40-hand phases, 10000 refill)"
)


def banner_for(cfg: TrainConfig) -> str:
    return BANNER_RNN if cfg.arch == "rnn" else BANNER


def resolve_device(name: str) -> torch.device:
    if name == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch.device(name)


def make_model_config(cfg: TrainConfig):
    if cfg.arch == "rnn":
        return RecurrentConfig(
            scalar_dim=SCALAR_DIM_V2,
            token_dim=TOKEN_DIM_V2,
            max_tokens=MAX_TOKENS_V2,
            num_actions=act.num_actions(cfg.raise_fractions),
            width=cfg.width,
            blocks=cfg.blocks,
            token_embed=cfg.rnn_token_embed,
            action_hidden=cfg.rnn_action_hidden,
            street_hidden=cfg.rnn_street_hidden,
        )
    return ModelConfig(
        scalar_dim=SCALAR_DIM,
        token_dim=TOKEN_DIM,
        max_tokens=MAX_TOKENS,
        num_actions=act.num_actions(cfg.raise_fractions),
        width=cfg.width,
        blocks=cfg.blocks,
        token_width=cfg.token_width,
        token_layers=cfg.token_layers,
        token_heads=cfg.token_heads,
    )


def append_jsonl(path: Path, record: dict) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, default=_json_default) + "\n")


def _json_default(value):
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    if isinstance(value, np.ndarray):
        return value.tolist()
    return str(value)


def read_league(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def write_league(path: Path, entries: list[dict], revision: int) -> None:
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps({"revision": revision, "entries": entries}, indent=1) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def league_entries(snapshots: list[dict], size: int, recent: int) -> list[dict]:
    """Recent snapshots at double weight plus evenly spaced older ones, at most `size`."""
    pool = [snap for snap in snapshots if snap["index"] > 0]
    if not pool:
        return []
    newest = pool[-recent:]
    older = pool[:-recent] if len(pool) > recent else []
    room = max(size - len(newest), 0)
    if len(older) > room:
        picks = np.linspace(0, len(older) - 1, room).round().astype(int) if room > 0 else []
        older = [older[int(i)] for i in sorted(set(picks))]
    entries = [{"name": snap["name"], "path": snap["path"], "weight": 1.0} for snap in older]
    entries += [{"name": snap["name"], "path": snap["path"], "weight": 2.0} for snap in newest]
    return entries


def eval_opponents(snapshots: list[dict], final: bool) -> dict[str, str]:
    """Snapshots to evaluate against: the initial weights, plus earlier points of the run."""
    if not snapshots:
        return {}
    chosen = {snapshots[0]["name"]: snapshots[0]["path"]}
    trained = [snap for snap in snapshots if snap["index"] > 0]
    if final:
        for fraction in (0.25, 0.5, 0.75):
            if trained:
                snap = trained[int(fraction * (len(trained) - 1))]
                chosen[snap["name"]] = snap["path"]
    elif len(trained) >= 2:
        chosen[trained[-2]["name"]] = trained[-2]["path"]
        far = trained[max(0, len(trained) - 7)]
        chosen[far["name"]] = far["path"]
    return chosen


def actor_main(worker_id, cfg_dict, model_cfg_dict, shared_model, version, lock, data_queue, stop, progress,
               league_path, seed_offset):
    torch.set_num_threads(1)
    cfg = TrainConfig.from_dict(cfg_dict)
    if cfg.arch == "rnn":
        teacher = load_teacher(cfg.teacher, cfg.teacher_sha256)[0] if cfg.teacher else None
        worker = RecurrentSelfPlayWorker(cfg, model_config_from_dict(model_cfg_dict), worker_id,
                                         seed=cfg.seed + seed_offset, teacher=teacher)
        pop_stats = worker.pop_stats
    else:
        worker = SelfPlayWorker(cfg, ModelConfig(**model_cfg_dict), worker_id, seed=cfg.seed + seed_offset)
        pop_stats = worker.stats.pop

    def sync() -> None:
        with lock:
            worker.set_weights(shared_model.state_dict(), version.value)

    sync()
    league_path = Path(league_path)
    league_revision = None
    ticks = 0
    hands_reported = 0
    while not stop.is_set():
        if version.value != worker.version:
            sync()
        if ticks % 64 == 0 and league_path.exists():
            try:
                league = read_league(league_path)
            except (OSError, json.JSONDecodeError):
                league = None
            if league is not None and league["revision"] != league_revision:
                league_revision = league["revision"]
                worker.set_league(league["entries"])
        worker.step(progress.value)
        ticks += 1
        chunk = worker.pop_chunk(cfg.chunk_decisions)
        if chunk is None:
            continue
        chunk["stats"] = pop_stats()
        chunk["worker"] = worker_id
        chunk["hands"] = worker.hands_played - hands_reported
        hands_reported = worker.hands_played
        while not stop.is_set():
            try:
                data_queue.put(chunk, timeout=1.0)
                break
            except queue.Full:
                continue
    data_queue.cancel_join_thread()


def eval_main(cfg_dict, model_cfg_dict, requests, results, eval_log):
    torch.set_num_threads(1)
    cfg = TrainConfig.from_dict(cfg_dict)
    model_config = model_config_from_dict(model_cfg_dict)
    while True:
        request = requests.get()
        if request is None:
            return
        try:
            report = evaluate_weights(
                cfg, model_config, load_weights(request["checkpoint"]), request["snapshots"],
                request["decks"], request["seed"],
            )
        except Exception:  # noqa: BLE001 - the learner must keep running if one evaluation fails
            report = {"error": traceback.format_exc()}
        report.update({key: request[key] for key in ("name", "kind", "checkpoint", "elapsed_hours", "version")})
        append_jsonl(Path(eval_log), report)
        results.put(report)


class Trainer:
    def __init__(self, cfg: TrainConfig, run_dir: Path, resume: bool) -> None:
        self.cfg = cfg
        self.run_dir = run_dir
        self.resume = resume
        self.device = resolve_device(cfg.device)
        self.model_config = make_model_config(cfg)
        teacher, self.teacher_info = None, None
        if cfg.arch == "rnn" and cfg.teacher:
            teacher, self.teacher_info = load_teacher(cfg.teacher, cfg.teacher_sha256)
        self.learner = PPOLearner(cfg, self.model_config, self.device, teacher=teacher)
        self.fold_streak = 0
        self.state = {
            "elapsed": 0.0,
            "updates": 0,
            "version": 0,
            "decisions": 0,
            "hands": 0,
            "best_score": None,
            "best_name": None,
            "snapshots": [],
            "league_revision": 0,
            "next_checkpoint": cfg.checkpoint_minutes * 60.0,
            "next_snapshot": cfg.snapshot_minutes * 60.0,
            "next_magnet": cfg.magnet_minutes * 60.0,
            "actor_restarts": 0,
        }
        self.paths = {
            "train": run_dir / "train.jsonl",
            "hands": run_dir / "hands.jsonl",
            "eval": run_dir / "eval.jsonl",
            "league": run_dir / "league.json",
            "latest": run_dir / "latest.pt",
            "final": run_dir / "final.pt",
            "best": run_dir / "best.pt",
            "snapshots": run_dir / "snapshots",
        }
        self.last_stats: dict = {}
        self.last_block: dict = {}
        self.pending_evals = 0
        self.session_start = time.time()
        self.elapsed_at_start = 0.0

    # ------------------------------------------------------------------ setup
    def meta(self) -> dict:
        meta = {
            "banner": banner_for(self.cfg),
            "config": self.cfg.to_dict(),
            "model_config": self.model_config.to_dict(),
            "encoding_version": ENCODING_VERSION_V2 if self.cfg.arch == "rnn" else ENCODING_VERSION,
            "state": self.state,
            "torch": str(torch.__version__),
            "saved_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
        if self.teacher_info is not None:
            meta["teacher"] = self.teacher_info
        return meta

    def elapsed(self) -> float:
        return self.elapsed_at_start + (time.time() - self.session_start)

    def save_checkpoint(self, path: Path) -> None:
        self.state["elapsed"] = float(self.elapsed())
        atomic_save({"learner": self.learner.state_dict(), "meta": self.meta()}, path)

    def setup(self) -> None:
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.paths["snapshots"].mkdir(exist_ok=True)
        if self.resume:
            payload = load(self.paths["latest"])
            self.learner.load_state_dict(payload["learner"])
            self.state.update(payload["meta"]["state"])
            self.elapsed_at_start = float(self.state["elapsed"])
        (self.run_dir / "config.json").write_text(self.cfg.dumps() + "\n", encoding="utf-8")
        banner = {
            "banner": banner_for(self.cfg),
            "event": "resume" if self.resume else "start",
            "time": dt.datetime.now(dt.timezone.utc).isoformat(),
            "device": str(self.device),
            "cuda_device": torch.cuda.get_device_name(self.device) if self.device.type == "cuda" else None,
            "actors": self.cfg.resolved_actors(),
            "parameters": count_parameters(self.learner.model),
            "budget_hours": self.cfg.budget_hours,
            "train_hours": self.cfg.train_seconds / 3600.0,
            "elapsed_hours": self.elapsed_at_start / 3600.0,
            "preset": self.cfg.preset,
        }
        if self.teacher_info is not None:
            banner["teacher"] = self.teacher_info
        if self.device.type == "cuda":
            torch.backends.cuda.matmul.allow_tf32 = True
            torch.backends.cudnn.allow_tf32 = True
            if self.cfg.arch == "rnn":
                shapes = (SCALAR_DIM_V2, (MAX_TOKENS_V2, TOKEN_DIM_V2))
            else:
                shapes = (SCALAR_DIM, (MAX_TOKENS, TOKEN_DIM))
            peak = gpu_memory_probe(self.learner, *shapes, self.model_config.num_actions)
            banner["gpu_probe_peak_gb"] = round(peak, 3)
            total = torch.cuda.get_device_properties(self.device).total_memory / 2**30
            banner["gpu_total_gb"] = round(total, 2)
            if peak > self.cfg.gpu_memory_limit_gb:
                raise SystemExit(
                    f"minibatch {self.cfg.minibatch} needs {peak:.1f} GB > limit {self.cfg.gpu_memory_limit_gb} GB; "
                    "lower --minibatch"
                )
        for key in ("train", "hands"):
            append_jsonl(self.paths[key], banner)
        print(json.dumps(banner), flush=True)
        if not self.state["snapshots"]:
            self.add_snapshot(request_eval=False)

    # -------------------------------------------------------------- snapshots
    def add_snapshot(self, request_eval: bool) -> None:
        index = len(self.state["snapshots"])
        name = f"s{index:03d}"
        path = self.paths["snapshots"] / f"{name}.pt"
        atomic_save(cpu_state(self.learner.model), path)
        elapsed = float(self.elapsed())
        self.state["snapshots"].append(
            {"index": index, "name": name, "path": str(path), "elapsed_hours": elapsed / 3600.0, "version": self.state["version"]}
        )
        self.state["league_revision"] += 1
        entries = league_entries(self.state["snapshots"], self.cfg.league_size, self.cfg.league_recent)
        write_league(self.paths["league"], entries, self.state["league_revision"])
        if request_eval:
            self.request_eval(name, str(path), "periodic", self.cfg.eval_decks)

    def request_eval(self, name: str, checkpoint: str, kind: str, decks: int) -> None:
        opponents = eval_opponents(self.state["snapshots"], final=(kind == "final"))
        opponents.pop(name, None)
        self.eval_requests.put(
            {
                "name": name,
                "checkpoint": checkpoint,
                "kind": kind,
                "decks": decks,
                "seed": self.cfg.seed + 17,
                "snapshots": opponents,
                "elapsed_hours": self.elapsed() / 3600.0,
                "version": self.state["version"],
            }
        )
        self.pending_evals += 1

    def handle_eval(self, report: dict) -> None:
        self.pending_evals -= 1
        if "error" in report:
            print(f"evaluation {report.get('name')} failed:\n{report['error']}", file=sys.stderr, flush=True)
            return
        print(f"eval {report['name']} ({report['kind']}): score {report['score']:.1f} mbb/hand", flush=True)
        if report["kind"] != "periodic":
            return
        best = self.state["best_score"]
        if best is None or report["score"] > best:
            self.state["best_score"] = float(report["score"])
            self.state["best_name"] = report["name"]
            weights = load_weights(report["checkpoint"])
            learner_state = {"model": weights}
            atomic_save({"learner": learner_state, "meta": {**self.meta(), "best_eval": report}}, self.paths["best"])

    def watch_folds(self, block: dict, elapsed: float) -> None:
        """Stop training once the learner has folded `fold_abort_share` of its decisions in
        `fold_abort_blocks` consecutive official-level blocks after `fold_abort_after` decisions."""
        cfg = self.cfg
        if cfg.fold_abort_share <= 0:
            return
        share = float(block["action_freq"][0]) if block.get("action_freq") else 0.0
        self.fold_streak = self.fold_streak + 1 if share >= cfg.fold_abort_share else 0
        if self.state["decisions"] >= cfg.fold_abort_after and self.fold_streak >= cfg.fold_abort_blocks:
            self.state["fold_abort"] = {"elapsed_hours": round(elapsed / 3600.0, 4), "fold_share": share,
                                        "blocks": self.fold_streak, "decisions": self.state["decisions"]}
            append_jsonl(self.paths["train"], {"event": "fold_abort", **self.state["fold_abort"]})
            print(f"fold abort: learner folded {share:.1%} of decisions in {self.fold_streak} consecutive blocks",
                  flush=True)

    # ------------------------------------------------------------------- loop
    def publish(self) -> None:
        with self.lock:
            with torch.no_grad():
                for shared, live in zip(self.shared_model.state_dict().values(), self.learner.model.state_dict().values()):
                    shared.copy_(live.detach().to("cpu"))
            self.version_value.value = self.state["version"]

    def spawn_actor(self, worker_id: int) -> mp.Process:
        offset = 7919 * (worker_id + 1) + 104729 * self.state["actor_restarts"]
        process = self.ctx.Process(
            target=actor_main,
            args=(
                worker_id, self.cfg.to_dict(), self.model_config.to_dict(), self.shared_model, self.version_value,
                self.lock, self.data_queue, self.stop, self.progress, str(self.paths["league"]), offset,
            ),
            daemon=True,
        )
        process.start()
        return process

    def _drain(self) -> None:
        # Hold at most one batch beyond the one being trained on; past that, actors block on the
        # bounded queue, which keeps policy lag bounded when the learner is the slower side.
        while not self.drain_stop.is_set():
            if self.inbox_steps >= self.cfg.batch_decisions:
                time.sleep(0.01)
                continue
            try:
                chunk = self.data_queue.get(timeout=0.5)
            except queue.Empty:
                continue
            except (EOFError, OSError):
                return
            with self.inbox_lock:
                self.inbox.append(chunk)
                self.inbox_steps += int(chunk["action"].shape[0])

    def _take_chunk(self) -> dict | None:
        with self.inbox_lock:
            if not self.inbox:
                return None
            chunk = self.inbox.popleft()
            self.inbox_steps -= int(chunk["action"].shape[0])
            return chunk

    def run(self) -> dict:
        self.setup()
        cfg = self.cfg
        self.ctx = mp.get_context("spawn")
        actors = cfg.resolved_actors()
        # Actors and the evaluator each use one core; more learner threads than the rest
        # oversubscribe the CPU and OpenMP spin-waiting stalls every process.
        # `allocated_cpus` follows the Slurm request when there is one.
        torch.set_num_threads(max(1, allocated_cpus() - actors - 1))
        self.shared_model = build_model(self.model_config)
        self.shared_model.load_state_dict(cpu_state(self.learner.model))
        self.shared_model.share_memory()
        self.version_value = self.ctx.Value("i", int(self.state["version"]))
        self.lock = self.ctx.Lock()
        self.stop = self.ctx.Event()
        self.progress = self.ctx.Value("d", min(self.elapsed() / cfg.train_seconds, 1.0))
        self.data_queue = self.ctx.Queue(maxsize=max(4, 3 * actors))
        self.eval_requests = self.ctx.Queue()
        self.eval_results = self.ctx.Queue()
        self.inbox: collections.deque = collections.deque()
        self.inbox_steps = 0
        self.inbox_lock = threading.Lock()
        self.drain_stop = threading.Event()
        drainer = threading.Thread(target=self._drain, daemon=True)
        drainer.start()
        evaluator = self.ctx.Process(
            target=eval_main,
            args=(cfg.to_dict(), self.model_config.to_dict(), self.eval_requests, self.eval_results, str(self.paths["eval"])),
            daemon=True,
        )
        evaluator.start()
        workers = [self.spawn_actor(index) for index in range(actors)]
        self.session_start = time.time()
        buffer: list[dict] = []
        buffered = 0
        window = collections.deque(maxlen=64)
        last_status = time.time()
        interrupted = False
        try:
            while True:
                elapsed = self.elapsed()
                progress = min(elapsed / cfg.train_seconds, 1.0)
                self.progress.value = progress
                if elapsed >= cfg.train_seconds:
                    break
                while buffered < cfg.batch_decisions:
                    chunk = self._take_chunk()
                    if chunk is None:
                        break
                    steps = int(chunk["action"].shape[0])
                    self.state["hands"] += int(chunk["hands"])
                    window.append((time.time(), steps, int(chunk["hands"])))
                    for block in chunk["stats"]:
                        block.update({"elapsed_hours": round(elapsed / 3600.0, 4), "version": self.state["version"]})
                        append_jsonl(self.paths["hands"], block)
                        if block.get("level", "official") == "official":
                            self.last_block = block
                            self.watch_folds(block, elapsed)
                    buffer.append(chunk)
                    buffered += steps
                if "fold_abort" in self.state:
                    break
                if buffered >= cfg.batch_decisions:
                    keys = RNN_DATA_KEYS if cfg.arch == "rnn" else DATA_KEYS
                    data, info = assemble(buffer, self.state["version"], cfg.max_policy_lag, keys)
                    buffer, buffered = [], 0
                    if info["kept_steps"] > 0:
                        stats = self.learner.update(data, progress)
                        self.state["updates"] += 1
                        self.state["version"] += 1
                        self.state["decisions"] += info["kept_steps"]
                        self.publish()
                        rate = _rates(window)
                        record = {
                            "update": self.state["updates"],
                            "version": self.state["version"],
                            "elapsed_hours": round(elapsed / 3600.0, 4),
                            "progress": round(progress, 5),
                            "hands": self.state["hands"],
                            "learner_decisions": self.state["decisions"],
                            **rate,
                            **info,
                            **{key: (round(value, 6) if isinstance(value, float) else value) for key, value in stats.items()},
                        }
                        if self.device.type == "cuda":
                            record["gpu_peak_gb"] = round(torch.cuda.max_memory_allocated(self.device) / 2**30, 3)
                        append_jsonl(self.paths["train"], record)
                        self.last_stats = record
                else:
                    time.sleep(0.02)
                while True:
                    try:
                        self.handle_eval(self.eval_results.get_nowait())
                    except queue.Empty:
                        break
                elapsed = self.elapsed()
                if elapsed >= self.state["next_checkpoint"]:
                    self.state["next_checkpoint"] = elapsed + cfg.checkpoint_minutes * 60.0
                    self.save_checkpoint(self.paths["latest"])
                if elapsed >= self.state["next_snapshot"]:
                    self.state["next_snapshot"] = elapsed + cfg.snapshot_minutes * 60.0
                    self.add_snapshot(request_eval=True)
                if elapsed >= self.state["next_magnet"]:
                    self.state["next_magnet"] = elapsed + cfg.magnet_minutes * 60.0
                    self.learner.refresh_magnet()
                    append_jsonl(self.paths["train"], {"event": "magnet_refresh", "elapsed_hours": elapsed / 3600.0,
                                                       "version": self.state["version"]})
                for index, process in enumerate(workers):
                    if not process.is_alive():
                        self.state["actor_restarts"] += 1
                        append_jsonl(self.paths["train"], {"event": "actor_restart", "worker": index,
                                                           "exitcode": process.exitcode, "elapsed_hours": elapsed / 3600.0})
                        workers[index] = self.spawn_actor(index)
                if time.time() - last_status >= cfg.status_seconds:
                    last_status = time.time()
                    self.print_status(elapsed, progress, window)
        except KeyboardInterrupt:
            interrupted = True
        finally:
            self.stop.set()
            for process in workers:
                process.join(timeout=5)
                if process.is_alive():
                    process.terminate()
            self.drain_stop.set()
            drainer.join(timeout=2)
        self.save_checkpoint(self.paths["latest"])
        if interrupted:
            self.eval_requests.put(None)
            evaluator.join(timeout=5)
            print(f"interrupted; resume with --resume --run-dir {self.run_dir}", flush=True)
            return {"interrupted": True}
        self.save_checkpoint(self.paths["final"])
        self.request_eval("final", str(self.paths["final"]), "final", cfg.final_eval_decks)
        final_report = None
        deadline = time.time() + max(cfg.final_eval_reserve_minutes * 60.0 * 2, 120.0)
        while self.pending_evals > 0 and time.time() < deadline:
            try:
                report = self.eval_results.get(timeout=5)
            except queue.Empty:
                continue
            if report.get("kind") == "final":
                final_report = report
                self.pending_evals -= 1
            else:
                self.handle_eval(report)
        self.eval_requests.put(None)
        evaluator.join(timeout=10)
        if evaluator.is_alive():
            evaluator.terminate()
        summary = {
            "banner": banner_for(cfg),
            "finished_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "elapsed_hours": self.elapsed() / 3600.0,
            "updates": self.state["updates"],
            "version": self.state["version"],
            "hands": self.state["hands"],
            "learner_decisions": self.state["decisions"],
            "actor_restarts": self.state["actor_restarts"],
            "best_periodic": {"name": self.state["best_name"], "score": self.state["best_score"]},
            "final_eval": final_report,
            "snapshots": [snap["name"] for snap in self.state["snapshots"]],
        }
        if "fold_abort" in self.state:
            summary["fold_abort"] = self.state["fold_abort"]
        if self.teacher_info is not None:
            summary["teacher"] = self.teacher_info
        (self.run_dir / "final_report.json").write_text(json.dumps(summary, indent=2, default=_json_default) + "\n",
                                                        encoding="utf-8")
        print(json.dumps({key: summary[key] for key in ("elapsed_hours", "updates", "hands", "best_periodic")}), flush=True)
        return summary

    def print_status(self, elapsed: float, progress: float, window) -> None:
        rate = _rates(window)
        stats = self.last_stats
        block = self.last_block
        print(
            f"[{elapsed / 3600.0:6.2f}h {progress:6.1%}] updates {self.state['updates']} "
            f"hands {self.state['hands']} ({rate['hands_per_second']:.0f}/s) "
            f"learner decisions/s {rate['learner_decisions_per_second']:.0f} "
            f"entropy {stats.get('entropy', float('nan')):.3f} kl {stats.get('approx_kl', float('nan')):.4f} "
            f"ev {stats.get('explained_variance', float('nan')):.3f} "
            f"block mbb_adj {block.get('mbb_adjusted', float('nan'))} vpip {block.get('vpip', float('nan'))}",
            flush=True,
        )


def _rates(window) -> dict:
    if len(window) < 2:
        return {"hands_per_second": 0.0, "learner_decisions_per_second": 0.0}
    span = max(window[-1][0] - window[0][0], 1e-6)
    steps = sum(item[1] for item in list(window)[1:])
    hands = sum(item[2] for item in list(window)[1:])
    return {"hands_per_second": round(hands / span, 1), "learner_decisions_per_second": round(steps / span, 1)}


def build_config(args: argparse.Namespace) -> TrainConfig:
    run_dir = Path(args.run_dir)
    if args.resume:
        saved = load(run_dir / "latest.pt")["meta"]["config"]
        cfg = TrainConfig.from_dict(saved)
    else:
        cfg = preset(args.preset)
    if cfg.preset == "rnn-trace-ft":
        raise SystemExit("rnn-trace-ft fine-tunes a cash-rnn checkpoint on official traces, not self-play from "
                         "random weights: use python -m poker.train.trace_ft")
    overrides = {
        "device": args.device,
        "actors": args.actors,
        "seed": args.seed,
        "minibatch": args.minibatch,
        "batch_decisions": args.batch_decisions,
        "tables_per_actor": args.tables_per_actor,
    }
    if args.budget_hours is not None:
        overrides["budget_hours"] = args.budget_hours
    if args.budget_minutes is not None:
        overrides["budget_hours"] = args.budget_minutes / 60.0
    if args.final_eval_reserve_minutes is not None:
        overrides["final_eval_reserve_minutes"] = args.final_eval_reserve_minutes
    if args.seats is not None:
        if not 2 <= args.seats <= 6:
            raise SystemExit("--seats must be 2..6")
        overrides["seat_weights"] = ((args.seats, 1.0),)
        if cfg.arch == "rnn":
            overrides["table_seats"] = args.seats
    if not args.resume:
        if args.teacher is not None:
            overrides["teacher"] = str(args.teacher)
        if args.teacher_sha256 is not None:
            overrides["teacher_sha256"] = args.teacher_sha256
        if args.no_teacher:
            overrides.update(teacher="", teacher_share_start=0.0, teacher_share_end=0.0, teacher_opponents=0.0,
                             distill_start=0.0, distill_end=0.0, teacher_value_start=0.0, teacher_value_end=0.0)
    cfg = cfg.with_overrides(**overrides)
    if cfg.arch == "rnn" and not cfg.teacher and (cfg.distill_start > 0 or cfg.teacher_share_start > 0):
        if cfg.preset == "rnn-distill":
            raise SystemExit("rnn-distill distills from a cash-nn v1 checkpoint: pass --teacher runs/cash24/best.pt "
                             "(or --no-teacher to train without one)")
    if cfg.teacher and cfg.arch != "rnn":
        raise SystemExit("--teacher is for the cash-rnn presets")
    return cfg


def dry_run(cfg: TrainConfig, run_dir: Path) -> dict:
    """Print what a run would do, without starting actors, the learner, or a GPU context."""
    model_config = make_model_config(cfg)
    model = build_model(model_config)
    plan = {
        "banner": banner_for(cfg),
        "run_dir": str(run_dir),
        "preset": cfg.preset,
        "device": cfg.device,
        "actors": cfg.resolved_actors(),
        "allocated_cpus": allocated_cpus(),
        "parameters": count_parameters(model),
        "model_config": model_config.to_dict(),
        "budget_hours": cfg.budget_hours,
        "train_hours": cfg.train_seconds / 3600.0,
    }
    if cfg.arch == "rnn":
        exported = sum(t.numel() for n, t in model.state_dict().items() if not n.startswith("value_heads."))
        plan["exported_parameters"] = int(exported)
        plan["level"] = {"blinds": list(cfg.blinds), "teacher_blinds": list(cfg.teacher_blinds),
                         "phase_hands": cfg.phase_hands, "table_seats": cfg.table_seats}
        if cfg.teacher:
            plan["teacher"] = load_teacher(cfg.teacher, cfg.teacher_sha256)[1]
    print(json.dumps(plan, indent=2, default=_json_default))
    print(cfg.dumps())
    return plan


def main(argv: list[str] | None = None) -> dict:
    parser = argparse.ArgumentParser(description="League self-play PPO trainer for the poker.sim cash table.")
    parser.add_argument("--preset", default="full24h", choices=sorted(PRESETS))
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--resume", action="store_true", help="continue from <run-dir>/latest.pt with its saved config")
    parser.add_argument("--device", default=None, help="auto (default), cuda, cuda:0, or cpu")
    parser.add_argument("--actors", type=int, default=None, help="self-play processes (default: CPU count - 2)")
    parser.add_argument("--tables-per-actor", type=int, default=None)
    parser.add_argument("--budget-hours", type=float, default=None)
    parser.add_argument("--budget-minutes", type=float, default=None)
    parser.add_argument("--final-eval-reserve-minutes", type=float, default=None)
    parser.add_argument("--minibatch", type=int, default=None)
    parser.add_argument("--batch-decisions", type=int, default=None)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--seats", type=int, default=None, help="deal every self-play table at this size (6 = official)")
    parser.add_argument("--teacher", default=None, help="cash-rnn: frozen cash-nn v1 checkpoint to distill from")
    parser.add_argument("--teacher-sha256", default=None,
                        help="cash-rnn: expected weights sha256 of --teacher ('' to skip the pin)")
    parser.add_argument("--no-teacher", action="store_true", help="cash-rnn: train without teacher phases or distillation")
    parser.add_argument("--dry-run", action="store_true", help="print the resolved plan and config, then exit")
    args = parser.parse_args(argv)
    run_dir = Path(args.run_dir)
    if not args.resume and not args.dry_run and (run_dir / "latest.pt").exists():
        parser.error(f"{run_dir} already has latest.pt; pass --resume or pick a new --run-dir")
    cfg = build_config(args)
    if args.dry_run:
        try:
            return dry_run(cfg, run_dir)
        except ValueError as exc:
            raise SystemExit(f"train: {exc}") from None
    torch.manual_seed(cfg.seed)
    try:
        trainer = Trainer(cfg, run_dir, resume=args.resume)
    except ValueError as exc:
        raise SystemExit(f"train: {exc}") from None
    return trainer.run()


if __name__ == "__main__":
    main()
