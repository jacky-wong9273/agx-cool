"""Train tank v10: league self-play on tank.sim, PPO on one device.

    python3 -m tank.v10.train --config tank/v10/config.smoke.json --run /tmp/v10_smoke
    python3 -m tank.v10.preflight --config tank/v10/config.json --run runs/v10_main --bench bench.json --gate ...
    python3 -m tank.v10.train --config tank/v10/config.json --run runs/v10_main            # RTX 4080
    python3 -m tank.v10.train --config tank/v10/config.json --run runs/v10_main --resume

A config names its stage. ``smoke`` runs anywhere and is capped; ``probe`` and ``main`` start
only with a passing ``preflight.json`` in the run directory (``guard.py``, ``preflight.py``).
On CUDA the run also stops, before it allocates the step, when another process already holds
most of the GPU or the configured minibatch does not fit in the free memory with headroom.
A step that then runs out of memory frees the cache and stops the run.

``run.max_hours`` is the elapsed time of this process, from the start of ``run``
(``time.monotonic``). ``seconds`` in ``ckpt.pt`` is the total trained step time.
Resume restores it and later steps add to it. The decision cap is separate and
still ends the run. The exit summary reports both: ``seconds`` and ``job_wall_s``.

Files in the run directory: ``train.log`` (first line names the version; one line per 100
rounds, a round being one match), ``log.jsonl`` (one object per iteration), ``run.json``
(what was run, and how many decisions the weights have been trained on), ``ckpt.pt`` and
``weights/*.bin``.
"""

from __future__ import annotations

import os

# Before the CUDA context exists. expandable_segments returns freed blocks to later sizes.
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import argparse
import gc
import hashlib
import json
import platform
import random
import shutil
import subprocess
import time

import numpy as np
import torch

from tank.sim import stamp

from . import VERSION, guard, mem, ppo, splits
from .league import League
from .model import Actor, Critic, count
from .rollout import Pool, concat
from .spec import AGENT_JS, HERE, REPO, load
from .state import utility


def file_sha(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sim_sha() -> str:
    """Hash of the simulator files a match depends on (not of its analysis tools and tests)."""
    return stamp.engine_sha()


def host_info(device: torch.device) -> dict:
    info = {"hostname": platform.node(), "python": platform.python_version(), "torch": torch.__version__, "machine": platform.machine(),
            "cpus": os.cpu_count(), "torch_threads": torch.get_num_threads(), "device": str(device),
            "cuda": torch.cuda.is_available()}  # fmt: skip
    if device.type == "cuda":
        info["gpu"] = torch.cuda.get_device_name(device)
        info["gpu_memory_gb"] = round(torch.cuda.get_device_properties(device).total_memory / 2**30, 1)
    return info


def pick_device(name: str) -> torch.device:
    if name == "auto":
        name = "cuda" if torch.cuda.is_available() else "cpu"
    return torch.device(name)


def release_cuda(device: torch.device) -> None:
    """Drop unreachable tensors and give the caching allocator's blocks back to the driver."""
    gc.collect()
    if getattr(device, "type", None) != "cuda":
        return
    try:
        torch.cuda.synchronize(device)
    except RuntimeError:
        pass
    try:
        torch.cuda.empty_cache()
    except RuntimeError:
        pass


def _family_pids() -> set[int]:
    pids = {os.getpid()}
    try:
        proc = subprocess.run(
            ["ps", "-o", "pid=", "--ppid", str(os.getpid())],
            capture_output=True, text=True, timeout=10,
        )
        for tok in (proc.stdout or "").split():
            pids.add(int(tok))
    except (OSError, subprocess.TimeoutExpired, ValueError):
        pass
    return pids


def _smi(args: list[str]) -> str:
    try:
        proc = subprocess.run(args, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f"{args[0]} failed: {exc}"
    return ((proc.stdout or "") + (proc.stderr or "")).strip()


def gpu_busy(device: torch.device) -> str | None:
    """When another process already holds most of this GPU, the nvidia-smi text. Else None."""
    if getattr(device, "type", None) != "cuda":
        return None
    free, total = torch.cuda.mem_get_info(device)
    apps = mem.parse_compute_apps(_smi([
        "nvidia-smi", "--query-compute-apps=pid,process_name,used_gpu_memory",
        "--format=csv,noheader,nounits",
    ]))
    return mem.busy_message(int(total), int(free), apps, _family_pids(), _smi(["nvidia-smi"]))


def require_minibatch(device: torch.device, cfg: dict) -> None:
    """Refuse to start a step the free memory cannot hold, before any allocation of that size."""
    if getattr(device, "type", None) != "cuda":
        return
    release_cuda(device)
    free, total = torch.cuda.mem_get_info(device)
    critic, match, ppo_cfg = cfg["critic"], cfg["match"], cfg["ppo"]
    amp = bool(ppo_cfg.get("amp"))
    batch = int(ppo_cfg["minibatch"])
    if mem.fits(int(free), batch, critic["channels"], critic["blocks"], match["map_size"], amp):
        return
    need = mem.step_bytes(batch, critic["channels"], critic["blocks"], match["map_size"], amp)
    raise guard.Refused(
        f"minibatch {batch} needs about {need} bytes with headroom and {int(free)} of {int(total)} bytes are free"
    )


def load_config(path: str) -> dict:
    with open(path) as f:
        return json.load(f)


def cpu_byte_rng(state: torch.Tensor) -> torch.Tensor:
    """Contiguous CPU ``torch.ByteTensor`` of the same bytes, for ``torch.set_rng_state``.

    ``save`` stores ``torch.get_rng_state()``, a CPU byte tensor. ``load`` keeps
    ``map_location=self.device`` so the actor, the critic and both optimizer
    states stay on the training device. On a CUDA run that map also moves this
    tensor onto the GPU, and ``set_rng_state`` raises ``TypeError: RNG state
    must be a torch.ByteTensor``. A CPU ``uint8`` tensor that is not that class
    is rebuilt from the same bytes. The checkpoint file is left as saved.
    """
    if not isinstance(state, torch.Tensor):
        raise TypeError(f"torch_rng is {type(state).__name__}, not a tensor")
    cpu = state.detach().to(device="cpu", dtype=torch.uint8).contiguous()
    if isinstance(cpu, torch.ByteTensor):
        return cpu
    return torch.ByteTensor(cpu.numpy())


class Trainer:
    def __init__(self, cfg: dict, run_dir: str, device: torch.device, workers: int | None = None, resume: bool = False,
                 accept_change: str | None = None):  # fmt: skip
        self.cfg, self.run_dir, self.device = cfg, run_dir, device
        self.spec = load()
        nw = cfg["rollout"]["workers"] if workers is None else workers
        # refuse before anything is written or started
        admitted = guard.admit(cfg, run_dir, device.type)
        busy = gpu_busy(device)
        if busy:
            raise guard.Refused(busy)
        if cfg.get("torch_threads"):
            # with several threads the CPU update differs in the last bits from run to run; one thread makes it repeat exactly
            torch.set_num_threads(cfg["torch_threads"])
        changes: list[dict] = []
        if resume:
            new = guard.check_resume(cfg, run_dir, nw, accept_change)
            with open(os.path.join(run_dir, "run.json")) as f:
                changes = json.load(f).get("changes", []) + new
        elif os.path.exists(os.path.join(run_dir, "ckpt.pt")):
            raise guard.Refused(f"{run_dir} holds a checkpoint: pass --resume to continue it, or use a new run directory")
        os.makedirs(os.path.join(run_dir, "weights"), exist_ok=True)
        seed = cfg["seed"]
        torch.manual_seed(seed)
        self.np_rng = np.random.default_rng(seed)
        self.rng = random.Random(seed)
        self.actor = Actor(self.spec, seed=seed).to(device)
        self.critic = Critic(cfg["match"]["map_size"], **cfg["critic"]).to(device)
        p = cfg["ppo"]
        self.opt_a = torch.optim.Adam(self.actor.parameters(), lr=p["lr_actor"], eps=1e-5)
        self.opt_c = torch.optim.Adam(self.critic.parameters(), lr=p["lr_critic"], eps=1e-5)
        self.scaler = torch.amp.GradScaler("cuda") if p.get("amp") and device.type == "cuda" else None
        require_minibatch(device, cfg)
        self.league = League(cfg["league"])
        self.iteration = 0
        self.decisions = 0
        self.matches = 0
        self.seconds = 0.0  # total trained step time; max_hours does not read this
        self.logged_round = 0
        self.window: list[dict] = []
        if resume:
            self.load()
        self.pool = Pool(nw, cfg["match"])
        self.workers = nw
        self.meta = {
            "version": VERSION, "stage": cfg["stage"], "config": cfg, "host": host_info(device), "workers": nw,
            **guard.hashes(cfg), "admitted": admitted, "changes": changes, "actor_parameters": count(self.actor),
            "critic_parameters": count(self.critic), "initialization": "random (seed %d); no weights from any earlier model" % seed,
        }  # fmt: skip
        if not resume or not os.path.exists(os.path.join(run_dir, "train.log")):
            with open(os.path.join(run_dir, "train.log"), "w") as f:
                f.write(f"{VERSION} run={os.path.basename(os.path.abspath(run_dir))} seed={seed} device={device} "
                        f"workers={nw} agent_js={self.meta['agent_js_sha256'][:12]} sim={self.meta['sim_sha256'][:12]}\n")  # fmt: skip

    # ---- persistence
    def weights_path(self, name: str) -> str:
        return os.path.join(self.run_dir, "weights", name + ".bin")

    def save(self) -> None:
        tmp = os.path.join(self.run_dir, "ckpt.pt.tmp")
        torch.save({
            "version": VERSION, "iteration": self.iteration, "decisions": self.decisions, "matches": self.matches,
            "seconds": self.seconds, "logged_round": self.logged_round,
            "actor": self.actor.state_dict(), "critic": self.critic.state_dict(),
            "opt_a": self.opt_a.state_dict(), "opt_c": self.opt_c.state_dict(), "league": self.league.state(),
            "rng": self.rng.getstate(), "np_rng": self.np_rng.bit_generator.state, "torch_rng": torch.get_rng_state(),
        }, tmp)  # fmt: skip
        os.replace(tmp, os.path.join(self.run_dir, "ckpt.pt"))
        self.actor.blob().tofile(self.weights_path("latest"))
        tmp = os.path.join(self.run_dir, "run.json.tmp")
        with open(tmp, "w") as f:
            json.dump({**self.meta, "iteration": self.iteration, "trained_decisions": self.decisions,
                       "matches": self.matches, "train_seconds": round(self.seconds, 1),
                       "latest_weights_sha256": file_sha(self.weights_path("latest"))}, f, indent=1)  # fmt: skip
            f.write("\n")
        os.replace(tmp, os.path.join(self.run_dir, "run.json"))

    def load(self) -> None:
        ck = torch.load(os.path.join(self.run_dir, "ckpt.pt"), map_location=self.device, weights_only=False)
        self.actor.load_state_dict(ck["actor"])
        self.critic.load_state_dict(ck["critic"])
        self.opt_a.load_state_dict(ck["opt_a"])
        self.opt_c.load_state_dict(ck["opt_c"])
        self.league.load_state(ck["league"])
        self.iteration, self.decisions, self.matches = ck["iteration"], ck["decisions"], ck["matches"]
        self.seconds, self.logged_round = ck["seconds"], ck["logged_round"]
        self.rng.setstate(ck["rng"])
        self.np_rng.bit_generator.state = ck["np_rng"]
        # map_location leaves the saved CPU RNG on the training device
        torch.set_rng_state(cpu_byte_rng(ck["torch_rng"]))
        # iterations after the checkpoint are played again: their log lines go, so that the log has each iteration once
        log = os.path.join(self.run_dir, "log.jsonl")
        if os.path.exists(log):
            with open(log) as f:
                rows = [ln for ln in f if ln.strip() and json.loads(ln)["iteration"] <= self.iteration]
            with open(log + ".tmp", "w") as f:
                f.writelines(rows)
            os.replace(log + ".tmp", log)

    # ---- one iteration
    def collect(self, current: str) -> tuple[dict, list[dict], dict]:
        """Play league tables until the iteration has enough decisions. Whole matches only."""
        cfg = self.cfg
        target = cfg["rollout"]["decisions_per_iteration"]
        stream = cfg.get("seed_stream", "train")
        size = splits.STREAMS[stream][1]
        tables: dict[int, list[dict]] = {}
        results: list[dict] = []
        rows = 0

        def task() -> dict:
            kind, seats = self.league.table(self.rng, current)
            seed = splits.seed(stream, guard.match_index(stream, cfg["seed"], self.matches + len(tables), size))
            tables[seed] = seats
            # rules the official material cannot settle are drawn per match (docs/tank/SIM_SPEC.md, CHOICE)
            variants = {k: self.rng.choice(v) for k, v in sorted(cfg.get("variants", {}).items())}
            return {"seed": seed, "seats": seats, "tag": kind, "variants": variants or None}

        batch = max(1, 4 * self.workers)
        while rows < target:
            for out in self.pool.run([task() for _ in range(batch)]):
                rows += out.get("rows", 0)
                results.append(out)
        results.sort(key=lambda r: r["seed"])  # the same matches give the same batch whatever the finishing order
        parts = [p for r in results for p in r.pop("data", [])]
        return concat(parts), results, tables

    def summarize(self, summaries: list[dict], tables: dict) -> dict:
        kinds: dict[str, list[float]] = {}
        anchors: dict[str, list[int]] = {}
        loadouts: dict[str, list[float]] = {}
        rejected: dict[str, int] = {}
        errors = faults = 0
        kills = stars = deaths = seats_n = 0
        ticks = 0
        for s in summaries:
            seats = tables[s["seed"]]
            self.league.record(seats, s["placement"])
            ticks += s["ticks"]
            errors += len(s["errors"])
            for k, v in s["rejected"].items():
                rejected[k] = rejected.get(k, 0) + v
            names = sorted({x["name"] for x in seats if x["kind"] == "js" or x["name"].startswith("clone:")})
            for seat, x in enumerate(seats):
                if not x.get("learn"):
                    continue
                u = utility(s["placement"], seat)
                kinds.setdefault(s["tag"], []).append(u)
                loadouts.setdefault(x["loadout"], []).append(u)
                faults += s["faults"][seat]
                kills += s["kills"][seat]
                stars += s["stars"][seat]
                deaths += s["deaths"][seat]
                seats_n += 1
                for a in names:
                    anchors.setdefault(a, []).append(1 + s["placement"][seat])
        mean = lambda v: round(sum(v) / len(v), 4)  # noqa: E731
        return {
            "iteration_matches": len(summaries), "ticks": ticks, "learner_seats": seats_n, "errors": errors, "learner_faults": faults,
            "utility_by_table": {k: [mean(v), len(v)] for k, v in sorted(kinds.items())},
            "place_with_anchor": {k: [mean(v), len(v)] for k, v in sorted(anchors.items())},
            "utility_by_loadout": {k: [mean(v), len(v)] for k, v in sorted(loadouts.items())},
            "per_seat": {"kills": round(kills / max(seats_n, 1), 3), "stars": round(stars / max(seats_n, 1), 3),
                         "deaths": round(deaths / max(seats_n, 1), 3)},
            "rejected": dict(sorted(rejected.items())),
        }  # fmt: skip

    def step(self) -> dict:
        cfg = self.cfg
        t0 = time.time()
        current = self.weights_path(f"current_{self.iteration:06d}")
        self.actor.blob().tofile(current)
        data, summaries, tables = self.collect(current)
        t1 = time.time()
        p = cfg["ppo"]
        e0, e1 = p["entropy"]
        frac = min(1.0, self.iteration / max(1, p.get("entropy_decay_iterations", 1)))
        ent = e0 + (e1 - e0) * frac
        try:
            stats = ppo.update(self.actor, self.critic, self.opt_a, self.opt_c, data, p, self.device, self.np_rng, ent, self.scaler)
        except RuntimeError as exc:
            text = str(exc)
            oom = self.device.type == "cuda" and "out of memory" in text.lower()
            line = (text.splitlines() or [text])[0][:300]
            if not oom:
                raise
            del exc
            release_cuda(self.device)
            raise guard.Refused(f"training minibatch ran out of GPU memory: {line}") from None
        t2 = time.time()
        summary = self.summarize(summaries, tables)
        self.matches += len(summaries)
        self.decisions += stats["rows"]
        self.iteration += 1
        self.seconds += t2 - t0
        lg = cfg["league"]
        if self.iteration % lg.get("snapshot_every", 10) == 0:
            key = f"snap_{self.iteration:06d}"
            shutil.copyfile(current, self.weights_path(key))
            for old in self.league.add_snapshot(key, self.weights_path(key), self.iteration):
                if os.path.exists(old):
                    os.remove(old)
        os.remove(current)
        row = {
            "iteration": self.iteration, "decisions": self.decisions, "matches": self.matches,
            "rollout_s": round(t1 - t0, 2), "learn_s": round(t2 - t1, 2),
            "decisions_per_s": round(stats["rows"] / max(t2 - t0, 1e-9), 1),
            "rollout_decisions_per_s": round(stats["rows"] / max(t1 - t0, 1e-9), 1),
            "entropy_coef": round(ent, 5), "snapshots": len(self.league.snapshots), **summary,
            **{k: (float(f"{v:.6g}") if isinstance(v, float) else v) for k, v in stats.items()},
        }  # fmt: skip
        with open(os.path.join(self.run_dir, "log.jsonl"), "a") as f:
            f.write(json.dumps(row) + "\n")
        self.window.append(row)
        if self.matches - self.logged_round >= 100:
            self.logged_round = self.matches - self.matches % 100
            w = self.window
            self.window = []
            line = (f"round {self.logged_round} iteration {self.iteration} decisions {self.decisions} "
                    f"dps {sum(r['decisions_per_s'] for r in w) / len(w):.0f} kl {w[-1]['kl']:.4f} ent {w[-1]['ent']:.3f} "
                    f"value_explained {w[-1]['value_explained']:.3f} utility_by_table {json.dumps(w[-1]['utility_by_table'])} "
                    f"place_with_anchor {json.dumps(w[-1]['place_with_anchor'])}")  # fmt: skip
            with open(os.path.join(self.run_dir, "train.log"), "a") as f:
                f.write(line + "\n")
        return row

    def close(self) -> None:
        self.pool.close()


def _monotonic() -> float:
    """Elapsed clock for the ``max_hours`` cap.

    ``Trainer.step`` keeps ``time.time`` for the trained-time total in the
    checkpoint. Tests replace this function.
    """
    return time.monotonic()


def run(cfg: dict, run_dir: str, device: torch.device, workers: int | None = None, resume: bool = False,
        iterations: int | None = None, quiet: bool = False, accept_change: str | None = None) -> dict:  # fmt: skip
    """Train. Raises ``guard.Refused`` when the config, the preflight or the resumed state does not allow it.

    ``max_hours`` is the elapsed time of this call. ``Trainer.seconds`` is the
    total trained step time in ``ckpt.pt`` and stays there across resumes.
    """
    started = _monotonic()
    tr = Trainer(cfg, run_dir, device, workers, resume, accept_change)
    lim = cfg["run"]
    total = lim["iterations"] if iterations is None else iterations
    cap = guard.decision_cap(cfg)
    max_hours = lim.get("max_hours", float("inf"))
    row = {}
    try:
        while tr.iteration < total:
            # This process only. Restored tr.seconds is the total trained time
            # (job 142551 exited at 172868.1s, past 48h, with 576,595,097 decisions).
            if tr.decisions >= cap or _monotonic() - started >= 3600 * max_hours:
                break
            row = tr.step()
            if not quiet:
                print(json.dumps({k: row[k] for k in ("iteration", "decisions", "matches", "decisions_per_s", "kl", "ent",
                                                      "value_explained", "utility_by_table", "logp_js_torch_max_abs")}), flush=True)  # fmt: skip
            if tr.iteration % lim.get("checkpoint_every", 10) == 0:
                tr.save()
        tr.save()
    finally:
        tr.close()
    return {
        "iteration": tr.iteration, "decisions": tr.decisions, "matches": tr.matches,
        "seconds": round(tr.seconds, 1), "job_wall_s": round(_monotonic() - started, 1), "last": row,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=os.path.join(HERE, "config.json"))
    ap.add_argument("--run", required=True, help="run directory")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--device", default=None)
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--iterations", type=int, default=None)
    ap.add_argument("--accept-change", metavar="REASON",
                    help="resume although the config, simulator, split lock or worker count differ; the reason goes into run.json")
    args = ap.parse_args()
    cfg = load_config(args.config)
    device = pick_device(args.device or cfg.get("device", "auto"))
    try:
        out = run(cfg, args.run, device, args.workers, args.resume, args.iterations, accept_change=args.accept_change)
    except guard.Refused as e:
        raise SystemExit(f"refused: {e}")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
