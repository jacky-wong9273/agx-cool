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

Files in the run directory: ``train.log`` (first line names the version; then one line per
100 rounds up to round 1,000 and one per 1,000 rounds after, a round being one match),
``log.jsonl`` (one object per iteration), ``run.json`` (what was run, and how many decisions
the weights have been trained on; ``jobs`` lists each process that trained it, with its Slurm
job, host, first iteration and the sha256 of the tank/v10 modules), ``ckpt.pt`` and
``weights/*.bin``.

A config with ``init_from`` starts from exported weights instead of a random actor
(``guard.check_continuation``): the actor blob and, unless ``critic`` is ``"fresh"``, the
critic weights of a checkpoint, nothing else. The frozen weights are copied to
``weights/frozen.bin``. The first ``critic_warmup_iterations`` train the critic only.
``trained_decisions`` in ``run.json`` adds the start's count; the decision cap counts this
run's decisions.

Such a run carries the pre-registered ``play_check`` (``playcheck.py``,
docs/tank/V10_CONTINUATION_CHECK.md). At each of its ``looks`` and at the end of the run (the
iterations of the config or the decision cap) the weights are written to
``weights/look_<iteration>.bin`` and played as MAIN plays them against the start, on dev seeds;
the rows and the record of each look go to ``check/``. A look that stops the run, or a final
look that fails, writes ``check_failed`` to ``run.json``, and the run cannot be resumed. A job
that dies during a look plays the rest of that look on resume. The frozen seat's utility stays
in ``log.jsonl`` and each look as a diagnostic; it decides nothing.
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

from . import VERSION, guard, mem, playcheck, ppo, splits
from .continuation import frozen_check
from .league import FROZEN, League
from .model import CRITIC_VALUE_STD, Actor, Critic, count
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


def log_due(logged_round: int, matches: int) -> int | None:
    """The round a new ``train.log`` line stands for, or None: at most one line per 100 rounds up to round 1,000, then per 1,000."""
    every = 100 if logged_round < 1000 else 1000
    return matches - matches % every if matches - logged_round >= every else None


def blob_sha(actor: Actor) -> str:
    return hashlib.sha256(actor.blob().tobytes()).hexdigest()


def write_blob(actor: Actor, path: str) -> None:
    """The actor's weights to ``path`` through a rename: a job killed while writing leaves the previous file whole."""
    tmp = path + ".tmp"
    actor.blob().tofile(tmp)
    os.replace(tmp, path)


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
        init = cfg.get("init_from")
        start = guard.check_start(cfg, run_dir) if init else None
        busy = gpu_busy(device)
        if busy:
            raise guard.Refused(busy)
        if cfg.get("torch_threads"):
            # with several threads the CPU update differs in the last bits from run to run; one thread makes it repeat exactly
            torch.set_num_threads(cfg["torch_threads"])
        changes: list[dict] = []
        initialization = None
        old: dict = {}
        if resume:
            new = guard.check_resume(cfg, run_dir, nw, accept_change)
            with open(os.path.join(run_dir, "run.json")) as f:
                old = json.load(f)
            if old.get("check_failed"):
                raise guard.Refused(f"{run_dir}: the in-run check failed at iteration {old.get('iteration')}. This continuation is not "
                                    "resumed (docs/tank/V10_CONTINUATION_CHECK.md)")  # fmt: skip
            changes = old.get("changes", []) + new
            initialization = old.get("initialization") if init else None
        elif os.path.exists(os.path.join(run_dir, "ckpt.pt")):
            raise guard.Refused(f"{run_dir} holds a checkpoint: pass --resume to continue it, or use a new run directory")
        os.makedirs(os.path.join(run_dir, "weights"), exist_ok=True)
        links = [p for p in guard.run_tree(os.path.join(run_dir, "weights")) if os.path.islink(p)]
        if links:
            raise guard.Refused(f"symlinks in the run tree: {links}. Use real directories")
        seed = cfg["seed"]
        torch.manual_seed(seed)
        self.np_rng = np.random.default_rng(seed)
        self.rng = random.Random(seed)
        self.actor = Actor(self.spec, seed=seed).to(device)
        self.critic = Critic(cfg["match"]["map_size"], **cfg["critic"]).to(device)
        self.base_decisions = init["trained_decisions"] if init else 0
        self.frozen = self.weights_path("frozen") if init else None
        cont = cfg.get("continuation") or {}
        self.warmup = cont.get("critic_warmup_iterations", 0)
        self.actor_warmup = cont.get("actor_warmup_iterations", 0)
        self.plan = cfg.get("play_check")
        self.frozen_log: list[list[float]] = []  # [iteration, tables, sum, sum of squares] of the frozen seat's utility
        self.check: dict | None = {"status": "running", "looks": []} if self.plan else None
        self.league = League(cfg["league"], frozen=self.frozen)
        self.evicted: list[str] = []  # snapshot files deleted at the next save, once no checkpoint lists them
        if init:
            if not resume:
                shutil.copyfile(start["frozen"]["path"], self.frozen)
                initialization = self.start_from(start)
            if os.path.islink(self.frozen) or file_sha(self.frozen) != start["frozen"]["sha256"]:
                raise guard.Refused(f"{self.frozen} is not a real copy of the frozen weights {start['frozen']['sha256']}")
        p = cfg["ppo"]
        self.opt_a = torch.optim.Adam(self.actor.parameters(), lr=p["lr_actor"], eps=1e-5)
        self.opt_c = torch.optim.Adam(self.critic.parameters(), lr=p["lr_critic"], eps=1e-5)
        self.scaler = torch.amp.GradScaler("cuda") if p.get("amp") and device.type == "cuda" else None
        require_minibatch(device, cfg)
        self.iteration = 0
        self.decisions = 0  # this run's; trained_decisions in run.json adds base_decisions
        self.matches = 0
        self.seconds = 0.0  # total trained step time; max_hours does not read this
        self.logged_round = 0
        self.window: list[dict] = []
        if resume:
            self.load()
        self.pool = Pool(nw, cfg["match"])
        self.workers = nw
        job = {"slurm_job_id": os.environ.get("SLURM_JOB_ID"), "host": platform.node(),
               "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "from_iteration": self.iteration,
               "code_sha256": guard.code_files()}  # fmt: skip
        self.meta = {
            "version": VERSION, "stage": cfg["stage"], "config": cfg, "host": host_info(device), "workers": nw,
            **guard.hashes(cfg), "admitted": admitted, "changes": changes, "jobs": old.get("jobs", []) + [job],
            "actor_parameters": count(self.actor), "critic_parameters": count(self.critic),
            "initialization": initialization or "random (seed %d); no weights from any earlier model" % seed,
        }  # fmt: skip
        if not resume or not os.path.exists(os.path.join(run_dir, "train.log")):
            start_note = f" init_from={init['weights_sha256'][:12]}" if init else ""
            with open(os.path.join(run_dir, "train.log"), "w") as f:
                f.write(f"{VERSION} run={os.path.basename(os.path.abspath(run_dir))} seed={seed} device={device} "
                        f"workers={nw} agent_js={self.meta['agent_js_sha256'][:12]} sim={self.meta['sim_sha256'][:12]}{start_note}\n")  # fmt: skip

    def start_from(self, start: dict) -> dict:
        """Weights-only load of ``init_from``: the actor blob and the critic weights. Returns the provenance record."""
        init = self.cfg["init_from"]
        blob = np.fromfile(start["weights"]["path"], dtype="<f4")
        if blob.size != self.spec["params"]:
            raise guard.Refused(f"init_from weights: {blob.size} floats, this agent.js reads {self.spec['params']}")
        self.actor.load_blob(blob)
        if blob_sha(self.actor) != start["weights"]["sha256"]:
            raise guard.Refused("init_from weights: the loaded actor does not give back the bytes of the file")
        critic: dict = {"fresh": f"Gaussian, model.critic_std, value head std {CRITIC_VALUE_STD}, torch seed {self.cfg['seed']}"}
        if init["critic"] != "fresh":
            path = start["critic"]["path"]
            ck = torch.load(path, map_location="cpu", weights_only=False)
            if ck.get("version") != VERSION:
                raise guard.Refused(f"init_from critic: {path} is {ck.get('version')}, this code is {VERSION}")
            saved = Actor(self.spec)
            saved.load_state_dict(ck["actor"])
            got = blob_sha(saved)
            if got != init["critic"]["actor_sha256"]:
                raise guard.Refused(f"init_from critic: the actor saved with {path} has sha256 {got}; "
                                    f"the config expects {init['critic']['actor_sha256']}")  # fmt: skip
            self.critic.load_state_dict(ck["critic"])
            same_actor = got == start["weights"]["sha256"]
            critic = {
                **start["critic"],
                "actor_sha256": got,
                "actor_matches_start": same_actor,
                "iteration": ck.get("iteration"),
            }
            if not same_actor:
                critic["note"] = (
                    f"critic weights loaded from checkpoint trained with actor {got}, "
                    f"not starting actor {start['weights']['sha256']}; "
                    f"adapted during {self.warmup} critic_warmup_iterations before actor updates"
                )
            del ck, saved
        out = {
            "from": "weights-only", "weights": {**start["weights"], "trained_decisions": init["trained_decisions"]},
            "critic": critic, "frozen": {**start["frozen"], "copy": os.path.relpath(self.frozen, self.run_dir)},
            "carried": "the actor blob and the critic weights; no optimizer, iteration, league, snapshot or RNG state",
        }  # fmt: skip
        if start.get("snapshots"):
            seeded = []
            for i, entry in enumerate(start["snapshots"]):
                key = f"seed_snap_{i:03d}"
                dst = self.weights_path(key)
                shutil.copyfile(entry["path"], dst)
                s_blob = np.fromfile(dst, dtype="<f4")
                if s_blob.size != self.spec["params"]:
                    raise guard.Refused(f"init_from snapshots[{i}]: {s_blob.size} floats, this agent.js reads {self.spec['params']}")
                if os.path.islink(dst) or file_sha(dst) != entry["sha256"]:
                    raise guard.Refused(f"{dst} is not a real copy of snapshot {entry['sha256']}")
                self.evicted += self.league.add_snapshot(key, dst, entry["iteration"])
                seeded.append({**entry, "copy": os.path.relpath(dst, self.run_dir)})
            out["snapshots"] = seeded
            out["carried"] = (f"the actor blob, the critic weights and {len(seeded)} weights-only snapshot blobs; "
                              "no optimizer, iteration, league score or RNG state")  # fmt: skip
        return out

    # ---- persistence
    def weights_path(self, name: str) -> str:
        return os.path.join(self.run_dir, "weights", name + ".bin")

    def check_failed(self) -> bool:
        return self.check is not None and self.check["status"] in ("stopped", "failed")

    def look_due(self, final: bool) -> bool:
        """Whether a look is owed at this iteration: one of the plan's looks, or the final one."""
        if self.check is None or self.check["status"] != "running":
            return False
        if any(x["iteration"] == self.iteration for x in self.check["looks"]):
            return False
        return final or self.iteration in self.plan.get("looks", [])

    def look(self, final: bool) -> dict:
        """Play the weights of this iteration against the start (``playcheck.look``) and record the decision."""
        plan, it = self.plan, self.iteration
        path = self.weights_path(f"look_{it:06d}")
        write_blob(self.actor, path)
        fut = plan.get("futility_from")
        futility = not final and fut is not None and it >= fut
        rec = playcheck.look(plan, playcheck.arm(self.frozen, name="start"), playcheck.arm(path, name="run"),
                             os.path.join(self.run_dir, "check"), f"{it:06d}", final, futility, self.workers,
                             self.cfg["match"])  # fmt: skip
        window = min(100, it - self.warmup)
        diag = frozen_check(self.frozen_log, self.warmup, {"at_iteration": it, "window": window, "z": playcheck.Z})
        diag.pop("passed", None)
        rec = {"iteration": it, **rec, "frozen_seat_diagnostic": {**diag, "decides": False}}
        self.check["looks"].append(rec)
        self.check["status"] = {"continue": "running", "stop": "stopped", "pass": "passed", "fail": "failed"}[rec["decision"]]
        h, p = rec["readings"]["head_to_head"], rec["readings"]["pool"]
        sp_note = ""
        if "strong_pool" in rec["readings"]:
            sp = rec["readings"]["strong_pool"]
            sp_note = f" strong_pool {sp['delta']:+.4f} se {sp['se']:.4f}"
        line = (f"look iteration {it}{' final' if final else ''} head_to_head {h['delta']:+.4f} se {h['se']:.4f} "
                f"pool {p['delta']:+.4f} se {p['se']:.4f}{sp_note} decision {rec['decision']}: {rec['reason']}")  # fmt: skip
        with open(os.path.join(self.run_dir, "train.log"), "a") as f:
            f.write(line + "\n")
        return rec

    def save(self) -> None:
        tmp = os.path.join(self.run_dir, "ckpt.pt.tmp")
        ck = {
            "version": VERSION, "iteration": self.iteration, "decisions": self.decisions, "matches": self.matches,
            "seconds": self.seconds, "logged_round": self.logged_round,
            "actor": self.actor.state_dict(), "critic": self.critic.state_dict(),
            "opt_a": self.opt_a.state_dict(), "opt_c": self.opt_c.state_dict(), "league": self.league.state(),
            "rng": self.rng.getstate(), "np_rng": self.np_rng.bit_generator.state, "torch_rng": torch.get_rng_state(),
        }  # fmt: skip
        if self.frozen:
            ck["continuation"] = {"frozen": self.frozen_log, "play_check": self.check}
        torch.save(ck, tmp)
        os.replace(tmp, os.path.join(self.run_dir, "ckpt.pt"))
        write_blob(self.actor, self.weights_path("latest"))
        extra = {"play_check": self.check, "check_failed": self.check_failed()} if self.frozen else {}
        tmp = os.path.join(self.run_dir, "run.json.tmp")
        with open(tmp, "w") as f:
            json.dump({**self.meta, "iteration": self.iteration, "trained_decisions": self.base_decisions + self.decisions,
                       "run_decisions": self.decisions, "matches": self.matches, "train_seconds": round(self.seconds, 1),
                       "latest_weights_sha256": file_sha(self.weights_path("latest")), **extra}, f, indent=1)  # fmt: skip
            f.write("\n")
        os.replace(tmp, os.path.join(self.run_dir, "run.json"))
        for path in self.evicted:
            if os.path.exists(path):
                os.remove(path)
        self.evicted = []

    def load(self) -> None:
        ck = torch.load(os.path.join(self.run_dir, "ckpt.pt"), map_location=self.device, weights_only=False)
        if self.frozen:
            self.frozen_log, self.check = ck["continuation"]["frozen"], ck["continuation"]["play_check"]
        self.actor.load_state_dict(ck["actor"])
        self.critic.load_state_dict(ck["critic"])
        self.opt_a.load_state_dict(ck["opt_a"])
        self.opt_c.load_state_dict(ck["opt_c"])
        # a snapshot is weights/<key>.bin of this run; the saved path is spelled as the job that took it named the run
        # directory, and load_state drops a path that does not exist, so read each one from this directory
        league = {**ck["league"], "snapshots": [{**s, "path": self.weights_path(s["key"])} for s in ck["league"]["snapshots"]]}
        self.league.load_state(league)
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
        frozen = [0, 0.0, 0.0]
        for s in summaries:
            seats = tables[s["seed"]]
            self.league.record(seats, s["placement"])
            ticks += s["ticks"]
            errors += len(s["errors"])
            for k, v in s["rejected"].items():
                rejected[k] = rejected.get(k, 0) + v
            names = sorted({x["name"] for x in seats if x["kind"] == "js" or x["name"].startswith("clone:")})
            for seat, x in enumerate(seats):
                if x["name"] == FROZEN:
                    u = utility(s["placement"], seat)
                    frozen = [frozen[0] + 1, frozen[1] + u, frozen[2] + u * u]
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
        out = {
            "iteration_matches": len(summaries), "ticks": ticks, "learner_seats": seats_n, "errors": errors, "learner_faults": faults,
            "utility_by_table": {k: [mean(v), len(v)] for k, v in sorted(kinds.items())},
            "place_with_anchor": {k: [mean(v), len(v)] for k, v in sorted(anchors.items())},
            "utility_by_loadout": {k: [mean(v), len(v)] for k, v in sorted(loadouts.items())},
            "per_seat": {"kills": round(kills / max(seats_n, 1), 3), "stars": round(stars / max(seats_n, 1), 3),
                         "deaths": round(deaths / max(seats_n, 1), 3)},
            "rejected": dict(sorted(rejected.items())),
        }  # fmt: skip
        if self.frozen:
            out["frozen_seat"] = {"tables": frozen[0], "sum": frozen[1], "sumsq": frozen[2],
                                  "utility": round(frozen[1] / frozen[0], 4) if frozen[0] else None}  # fmt: skip
        return out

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
        train_actor = self.iteration >= self.warmup
        actor_iter = self.iteration - self.warmup
        lr_scale = (actor_iter + 1) / self.actor_warmup if (train_actor and self.actor_warmup > 0 and actor_iter < self.actor_warmup) else 1.0
        try:
            stats = ppo.update(self.actor, self.critic, self.opt_a, self.opt_c, data, p, self.device, self.np_rng, ent, self.scaler,
                               train_actor=train_actor, lr_scale=lr_scale)  # fmt: skip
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
        # during the critic warm-up the actor does not change, so there is nothing new to snapshot
        if self.iteration > self.warmup and self.iteration % lg.get("snapshot_every", 10) == 0:
            key = f"snap_{self.iteration:06d}"
            shutil.copyfile(current, self.weights_path(key))
            # a job killed before the next save resumes from a checkpoint that still lists these
            self.evicted += self.league.add_snapshot(key, self.weights_path(key), self.iteration)
        os.remove(current)
        frozen = summary.pop("frozen_seat", None)
        row = {
            "iteration": self.iteration, "decisions": self.decisions, "matches": self.matches,
            "rollout_s": round(t1 - t0, 2), "learn_s": round(t2 - t1, 2),
            "decisions_per_s": round(stats["rows"] / max(t2 - t0, 1e-9), 1),
            "rollout_decisions_per_s": round(stats["rows"] / max(t1 - t0, 1e-9), 1),
            "entropy_coef": round(ent, 5), "snapshots": len(self.league.snapshots), **summary,
            **{k: (float(f"{v:.6g}") if isinstance(v, float) else v) for k, v in stats.items()},
        }  # fmt: skip
        if frozen is not None:
            self.frozen_log.append([self.iteration, frozen["tables"], frozen["sum"], frozen["sumsq"]])
            row["phase"] = "learn" if train_actor else "critic_warmup"
            row["frozen_utility"] = [frozen["utility"], frozen["tables"]]
        with open(os.path.join(self.run_dir, "log.jsonl"), "a") as f:
            f.write(json.dumps(row) + "\n")
        self.window.append(row)
        due = log_due(self.logged_round, self.matches)
        if due is not None:
            self.logged_round = due
            w = self.window
            self.window = []
            line = (f"round {self.logged_round} iteration {self.iteration} decisions {self.decisions} "
                    f"dps {sum(r['decisions_per_s'] for r in w) / len(w):.0f} kl {w[-1]['kl']:.4f} ent {w[-1]['ent']:.3f} "
                    f"value_explained {w[-1]['value_explained']:.3f} utility_by_table {json.dumps(w[-1]['utility_by_table'])} "
                    f"place_with_anchor {json.dumps(w[-1]['place_with_anchor'])}")  # fmt: skip
            if frozen is not None:
                line += f" phase {w[-1]['phase']} frozen_utility {json.dumps(w[-1]['frozen_utility'])}"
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
    def look(final: bool) -> None:
        tr.save()  # a job that dies during the look resumes at this iteration and plays the rest of it
        rec = tr.look(final)
        tr.save()
        if not quiet:
            print(json.dumps({"look": rec["iteration"], "final": final, "decision": rec["decision"], "reason": rec["reason"]}), flush=True)

    def at_end() -> bool:
        # the end of the run is the config's iterations or the decision cap, not --iterations or max_hours;
        # a look that falls there is the final one (the cap can stop the run at an interim look's iteration)
        return tr.iteration >= lim["iterations"] or tr.decisions >= cap

    try:
        if not at_end() and tr.look_due(final=False):
            look(final=False)
        while tr.iteration < total and not tr.check_failed():
            # This process only. Restored tr.seconds is the total trained time
            # (job 142551 exited at 172868.1s, past 48h, with 576,595,097 decisions).
            if tr.decisions >= cap or _monotonic() - started >= 3600 * max_hours:
                break
            row = tr.step()
            if not quiet:
                keys = ("iteration", "decisions", "matches", "decisions_per_s", "kl", "ent", "value_explained", "utility_by_table",
                        "logp_js_torch_max_abs", "phase", "frozen_utility")  # fmt: skip
                print(json.dumps({k: row[k] for k in keys if k in row}), flush=True)
            if not at_end() and tr.look_due(final=False):
                look(final=False)
            elif tr.iteration % lim.get("checkpoint_every", 10) == 0:
                tr.save()
        if at_end() and tr.look_due(final=True):
            look(final=True)
        tr.save()
    finally:
        tr.close()
    out = {
        "iteration": tr.iteration, "decisions": tr.decisions, "matches": tr.matches,
        "seconds": round(tr.seconds, 1), "job_wall_s": round(_monotonic() - started, 1), "last": row,
    }  # fmt: skip
    if tr.frozen:
        out.update(trained_decisions=tr.base_decisions + tr.decisions, stopped="check_failed" if tr.check_failed() else None,
                   check=None if tr.check is None else {"status": tr.check["status"], "looks": [
                       {k: x[k] for k in ("iteration", "final", "decision", "reason")} for x in tr.check["looks"]]})  # fmt: skip
    return out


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
