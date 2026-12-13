"""What has to hold before a training run starts or resumes.

A config names its ``stage``:

* ``smoke``  smoke seeds only, at most ``SMOKE_MAX_DECISIONS``; needs no preflight and is never a model.
* ``probe``  the Stage 1 learning probe from random initialization (at most 5e7 decisions).
* ``main``   the full run.

``probe`` and ``main`` start only with a ``preflight.json`` in the run directory that passed
on this host for exactly this config, front end, engine and split lock
(``python3 -m tank.v10.preflight``). A resumed run must have the front end, engine, pinned
config and worker count it was started with; anything else needs a stated reason, which is
written into ``run.json``.

``init_from`` starts a ``smoke`` or ``main`` run from exported weights: a weights-only load of
an actor blob, and of the critic weights of a checkpoint (or a fresh critic). No optimizer,
iteration, league or RNG state is carried. Such a run seats its start in ``frozen`` tables,
keeps every learning rate in 0 < lr < ``LR_CAP``, warms up its critic
(``continuation.critic_warmup_iterations``) and carries the pre-registered ``play_check``
(``tank.v10.playcheck``, docs/tank/V10_CONTINUATION_CHECK.md). The frozen-seat check of
``continuation.check`` is retired. The files it reads are checked before anything is written
(``check_start``).
"""

from __future__ import annotations

import hashlib
import json
import os
import platform

from tank.sim import stamp
from tank.sim.arena import VARIANTS

from . import VERSION, playcheck, splits
from .spec import AGENT_JS, SPEC_JSON

STAGES = ("smoke", "probe", "main")
SMOKE_MAX_DECISIONS = 400_000  # about one and a half iterations of the main config: enough for a benchmark, nothing learnable
PROBE_MAX_DECISIONS = 50_000_000
OFFICIAL_MATCH = {"map_size": 21, "max_ticks": 1200, "lives": 3}
TRAIN_SEEDS = (0, 1, 2, 3)  # seed * TRAIN_SPAN is the first train-stream index of a run
TRAIN_SPAN = 2_500_000
TRAIN_USABLE = 2_400_000  # the last 100,000 indices of the stream belong to tank.v10.probe (FIT_FIRST, HELD_FIRST)
PPO_KEYS = ("epochs", "minibatch", "lr_actor", "lr_critic", "clip", "kl_target", "entropy", "lambda", "max_grad_norm")
WAIVABLE = ("environment", "bench", "gates")
GATES = {"smoke": (), "probe": ("stage1_capacity",), "main": ("stage1_capacity", "stage1_learning")}
PREFLIGHT = "preflight.json"
LR_CAP = 3e-4  # a run from trained weights, like the fine-tune: every rate strictly below the league's first rate
LR_KEYS = ("lr_actor", "lr_critic", "lr_min", "lr_max")
FROZEN_FILE = "frozen.bin"


def match_index(stream: str, seed: int, n: int, size: int) -> int:
    """Stream index of a run's ``n``-th match.

    On the train stream every seed has its own range, and a run that outlasts it plays its own matches again (new policies
    on the same maps) instead of walking into another seed's range or into the capacity probe's.
    """
    if stream == "train":
        return seed * TRAIN_SPAN + n % TRAIN_USABLE
    return (seed * TRAIN_SPAN + n) % size


class Refused(Exception):
    """A run that must not start. The message says what to do."""


def file_sha(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def config_sha(cfg: dict) -> str:
    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()


def pinned(cfg: dict) -> dict:
    """The part of a config that decides what is learned and from which matches: all but the note and the run limits."""
    return {k: v for k, v in cfg.items() if k not in ("about", "run")}


def run_end(cfg: dict) -> dict:
    """The run limits that end a run. A run with a ``play_check`` reads its final look there, so they are pinned for it."""
    return {k: cfg.get("run", {}).get(k) for k in ("iterations", "max_decisions")}


def code_files() -> dict:
    """sha256 of each module of tank/v10 (tests aside): the program a job of a run trained and read its looks with."""
    here = os.path.dirname(os.path.abspath(__file__))
    return {n: file_sha(os.path.join(here, n)) for n in sorted(os.listdir(here)) if n.endswith(".py")}


def hashes(cfg: dict) -> dict:
    return {"config_sha256": config_sha(cfg), "pinned_config_sha256": config_sha(pinned(cfg)), "agent_js_sha256": file_sha(AGENT_JS),
            "spec_json_sha256": file_sha(SPEC_JSON), "sim_sha256": stamp.engine_sha(), "split_lock_sha256": file_sha(splits.LOCK)}  # fmt: skip


def hostname() -> str:
    return platform.node()


def check_config(cfg: dict) -> list[str]:
    """Everything wrong with a config (empty when it may be used)."""
    bad: list[str] = []
    stage = cfg.get("stage")
    if stage not in STAGES:
        return [f"stage {stage!r}: a config names its stage, one of {list(STAGES)}"]
    if cfg.get("version") != VERSION:
        bad.append(f"version {cfg.get('version')!r} is not {VERSION}")
    for key in ("seed", "match", "rollout", "league", "ppo", "critic", "run"):
        if key not in cfg:
            bad.append(f"{key} is missing")
    threads = cfg.get("torch_threads")
    if threads is not None and (not isinstance(threads, int) or isinstance(threads, bool) or threads < 1):
        bad.append(f"torch_threads {threads!r}: a positive integer, or leave it out")
    if bad:
        return bad
    stream = cfg.get("seed_stream", "train")
    want = "smoke" if stage == "smoke" else "train"
    if stream != want:
        bad.append(f"seed_stream {stream!r}: stage {stage} plays on the {want} stream")
    if not isinstance(cfg["seed"], int) or cfg["seed"] < 0 or (stream == "train" and cfg["seed"] not in TRAIN_SEEDS):
        bad.append(f"seed {cfg['seed']!r}: a run on the train stream uses one of {list(TRAIN_SEEDS)} (disjoint ranges of 2,500,000 matches)")
    m = cfg["match"]
    if stage != "smoke" and m != OFFICIAL_MATCH:
        bad.append(f"match {m}: stage {stage} plays the official settings {OFFICIAL_MATCH}")
    if m.get("map_size") != 21 or not 300 <= m.get("max_ticks", 0) <= 1200 or m.get("lives") != 3:
        bad.append(f"match {m}: map_size 21, lives 3, max_ticks 300..1200")
    ro = cfg["rollout"]
    if not isinstance(ro.get("workers"), int) or ro["workers"] < 0:
        bad.append("rollout.workers: an integer >= 0")
    if not isinstance(ro.get("decisions_per_iteration"), int) or ro["decisions_per_iteration"] < 1:
        bad.append("rollout.decisions_per_iteration: an integer >= 1")
    p = cfg["ppo"]
    missing = [k for k in PPO_KEYS if k not in p]
    if missing:
        bad.append(f"ppo: missing {missing}")
    elif not 1 <= p["minibatch"] <= ro.get("decisions_per_iteration", 0):
        bad.append("ppo.minibatch: between 1 and rollout.decisions_per_iteration")
    if "undo_kl_breach" in p and not isinstance(p["undo_kl_breach"], bool):
        bad.append("ppo.undo_kl_breach: a boolean")
    lg = cfg["league"]
    from .league import KINDS, SKILLS, parse_weights

    shares = {k: lg.get(k, 0) for k in KINDS}
    if any(not isinstance(v, (int, float)) or v < 0 for v in shares.values()) or sum(shares.values()) <= 0:
        bad.append(f"league: shares {shares} must be >= 0 and not all zero")
    if stage != "smoke" and shares.get("self", 0) <= 0:
        bad.append("league.self: a run that learns by self-play needs a share of self-play tables")
    names = lg.get("anchor_names") or list(splits.ANCHORS)
    wrong = [n for n in names if n in splits.HOLDOUT or n not in splits.ANCHORS]
    if wrong:
        bad.append(f"league.anchor_names: {wrong} are not training anchors (held-out opponents never enter a training table)")
    for field, allowed in (("learner_loadouts", SKILLS), ("past_loadouts", SKILLS),
                           ("anchor_weights", names if not wrong else splits.ANCHORS)):  # fmt: skip
        try:
            parse_weights(allowed, lg.get(field), f"league.{field}")
        except ValueError as exc:
            bad.append(str(exc))
    if shares.get("clones", 0) > 0:
        from . import clones

        if not lg.get("clone_dirs"):
            bad.append("league.clones > 0 needs league.clone_dirs")
        for d in lg.get("clone_dirs", []):
            bad += clones.check_clone(d)[1]
    open_ = stamp.open_variants()
    for key, values in sorted(cfg.get("variants", {}).items()):
        if key not in VARIANTS:
            bad.append(f"variants.{key}: not a switch of tank.sim.arena.VARIANTS")
        elif key not in open_:
            bad.append(f"variants.{key}: settled by official material (tank/sim/ledger.json); only {sorted(open_)} may be sampled")
        elif not isinstance(values, list) or not values or any(v not in VARIANTS[key] for v in values):
            bad.append(f"variants.{key}: a non-empty list out of {list(VARIANTS[key])}")
    run = cfg["run"]
    if not isinstance(run.get("iterations"), int) or run["iterations"] < 1:
        bad.append("run.iterations: an integer >= 1")
    cap = {"smoke": SMOKE_MAX_DECISIONS, "probe": PROBE_MAX_DECISIONS}.get(stage)
    if cap is not None and run.get("max_decisions", cap) > cap:
        bad.append(f"run.max_decisions: stage {stage} is capped at {cap:,} decisions")
    c = cfg["critic"]
    if any(not isinstance(c.get(k), int) or c[k] < 1 for k in ("channels", "blocks", "hidden")):
        bad.append("critic: channels, blocks and hidden are integers >= 1")
    return bad + check_continuation(cfg)


def _sha(v) -> bool:
    return isinstance(v, str) and len(v) == 64 and all(ch in "0123456789abcdef" for ch in v)


def _int(v, low: int) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= low


def check_continuation(cfg: dict) -> list[str]:
    """What is wrong with ``init_from``, ``continuation`` and the ``frozen`` share of a config."""
    init, cont = cfg.get("init_from"), cfg.get("continuation")
    frozen = cfg["league"].get("frozen", 0)
    if init is None:
        bad = ["league.frozen > 0 needs init_from: the frozen seat is the weights the run starts from"] if frozen else []
        bad += ["play_check needs init_from: it reads the run against its start"] if "play_check" in cfg else []
        return bad + (["continuation needs init_from"] if cont is not None else [])
    if cfg["stage"] == "probe":
        return ["init_from: the probe starts from random initialization"]
    if not isinstance(init, dict):
        return ["init_from: an object with weights, weights_sha256, trained_decisions and critic"]
    bad = []
    if not isinstance(init.get("weights"), str) or not _sha(init.get("weights_sha256")):
        bad.append("init_from: weights (an exported actor blob) and its weights_sha256")
    if not _int(init.get("trained_decisions"), 0):
        bad.append("init_from.trained_decisions: the decisions the start weights were trained on, an integer >= 0")
    critic = init.get("critic")
    if critic != "fresh":
        ok_critic = (
            isinstance(critic, dict)
            and isinstance(critic.get("checkpoint"), str)
            and _sha(critic.get("actor_sha256"))
            and ("checkpoint_sha256" not in critic or _sha(critic.get("checkpoint_sha256")))
            and set(critic) <= {"checkpoint", "actor_sha256", "checkpoint_sha256"}
        )
        if not ok_critic:
            bad.append(
                'init_from.critic: "fresh", or {"checkpoint": <ckpt.pt>, "actor_sha256": <sha256 of the actor saved with that critic>'
                ', optional "checkpoint_sha256": <sha256 of ckpt.pt>}'
            )
    fz = init.get("frozen")
    if fz is not None and not (isinstance(fz, dict) and isinstance(fz.get("weights"), str) and _sha(fz.get("weights_sha256"))):
        bad.append("init_from.frozen: leave it out to freeze the start weights, or give weights and weights_sha256")
    snaps = init.get("snapshots")
    if snaps is not None:
        max_snaps = cfg["league"].get("max_snapshots", 40)
        if not isinstance(snaps, list) or len(snaps) > max_snaps or not all(
            isinstance(s, dict) and isinstance(s.get("weights"), str) and _sha(s.get("weights_sha256")) and _int(s.get("iteration"), 0)
            for s in snaps
        ):
            bad.append(f"init_from.snapshots: a list (at most {max_snaps}) of {{weights, weights_sha256, iteration >= 0}}")
    p = cfg["ppo"]
    rates = {k: p.get(k) for k in LR_KEYS}
    wrong = [k for k, v in rates.items() if not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 < v < LR_CAP]
    if wrong:
        bad.append(f"ppo {wrong}: a run from trained weights keeps every rate in 0 < lr < {LR_CAP} ({rates})")
    elif not rates["lr_min"] <= rates["lr_actor"] <= rates["lr_max"]:
        bad.append(f"ppo: lr_min <= lr_actor <= lr_max ({rates})")
    if not frozen > 0:
        bad.append("league.frozen: a run from trained weights seats its start in frozen tables (V10_FINETUNE_PARADIGM.md 11.3)")
    warmup = cont.get("critic_warmup_iterations") if isinstance(cont, dict) else None
    if not _int(warmup, 1):
        return bad + ["continuation: {critic_warmup_iterations >= 1}"]
    if "actor_warmup_iterations" in cont and not _int(cont.get("actor_warmup_iterations"), 0):
        bad.append("continuation.actor_warmup_iterations: an integer >= 0")
    if "check" in cont:
        bad.append("continuation.check: the frozen-seat check is retired (docs/tank/V10_CONTINUATION_CHECK.md); "
                   "a run from trained weights carries play_check")  # fmt: skip
    extra_cont = sorted(set(cont) - {"critic_warmup_iterations", "actor_warmup_iterations", "check"})
    if extra_cont:
        bad.append(f"continuation: unknown keys {extra_cont}")
    return bad + playcheck.check_plan(cfg.get("play_check"), cfg["run"].get("iterations"), warmup)


def _links(paths: list[str]) -> list[str]:
    return [p for p in paths if os.path.islink(p)]


def run_tree(path: str) -> list[str]:
    """A file or directory and the two directories above it: what must not be a symlink in a run tree."""
    a = os.path.abspath(path)
    return [a, os.path.dirname(a), os.path.dirname(os.path.dirname(a))]


def source_run(path: str) -> str:
    """The run directory a weights file or checkpoint belongs to."""
    d = os.path.dirname(os.path.abspath(path))
    return os.path.dirname(d) if os.path.basename(d) == "weights" else d


def _nested(a: str, b: str) -> bool:
    a, b = os.path.realpath(a), os.path.realpath(b)
    return a == b or a.startswith(b + os.sep) or b.startswith(a + os.sep)


def check_start(cfg: dict, run_dir: str) -> dict:
    """The files ``init_from`` names, checked before anything is written. Raises ``Refused``."""
    init = cfg["init_from"]
    links = _links(run_tree(os.path.join(run_dir, "weights")))
    files = {"weights": (init["weights"], init["weights_sha256"])}
    fz = init.get("frozen") or {"weights": init["weights"], "weights_sha256": init["weights_sha256"]}
    files["frozen"] = (fz["weights"], fz["weights_sha256"])
    if init["critic"] != "fresh":
        files["critic"] = (init["critic"]["checkpoint"], init["critic"].get("checkpoint_sha256"))
    out: dict = {}
    for name, (path, want) in files.items():
        links += _links(run_tree(path))
        if not os.path.isfile(path):
            raise Refused(f"init_from {name}: {path} is not a file")
        if _nested(run_dir, source_run(path)):
            raise Refused(f"run directory {run_dir} and the run that holds {path} overlap: a run from exported weights "
                          "writes a new directory and never into the one it reads")  # fmt: skip
        got = file_sha(path)
        if want is not None and got != want:
            raise Refused(f"init_from {name}: {path} has sha256 {got}, the config expects {want}")
        out[name] = {"path": os.path.abspath(path), "sha256": got}
    if init.get("snapshots") is not None:
        snaps = []
        for i, entry in enumerate(init["snapshots"]):
            path, want = entry["weights"], entry["weights_sha256"]
            links += _links(run_tree(path))
            if not os.path.isfile(path):
                raise Refused(f"init_from snapshots[{i}]: {path} is not a file")
            if _nested(run_dir, source_run(path)):
                raise Refused(f"run directory {run_dir} and the run that holds {path} overlap: a run from exported weights "
                              "writes a new directory and never into the one it reads")  # fmt: skip
            got = file_sha(path)
            if got != want:
                raise Refused(f"init_from snapshots[{i}]: {path} has sha256 {got}, the config expects {want}")
            snaps.append({"path": os.path.abspath(path), "sha256": got, "iteration": entry["iteration"]})
        out["snapshots"] = snaps
    if links:
        raise Refused(f"symlinks in the run tree: {sorted(set(links))}. Use real directories and files")
    return out


def decision_cap(cfg: dict) -> float:
    cap = {"smoke": SMOKE_MAX_DECISIONS, "probe": PROBE_MAX_DECISIONS}.get(cfg.get("stage"), float("inf"))
    return min(cap, cfg["run"].get("max_decisions", float("inf")))


def admit(cfg: dict, run_dir: str, device_type: str) -> dict:
    """The record of why this run may start; raises ``Refused`` when it may not."""
    bad = check_config(cfg)
    if bad:
        raise Refused("config: " + "; ".join(bad))
    mismatch = splits.refusal()
    if mismatch:
        raise Refused(mismatch)
    stage = cfg["stage"]
    if stage == "smoke":
        return {"stage": stage, "preflight": None, "note": "smoke stage: no preflight, capped, never a model"}
    path = os.path.join(run_dir, PREFLIGHT)
    cmd = f"python3 -m tank.v10.preflight --config <config> --run {run_dir}"
    if not os.path.exists(path):
        raise Refused(f"stage {stage} needs a passing preflight in the run directory: {cmd}")
    with open(path) as f:
        pf = json.load(f)
    why = []
    if not pf.get("passed"):
        why.append("it did not pass: " + "; ".join(pf.get("problems", []))[:600])
    if pf.get("stage") != stage:
        why.append(f"it is for stage {pf.get('stage')}")
    now = hashes(cfg)
    for k, v in now.items():
        if pf.get("hashes", {}).get(k) != v:
            why.append(f"{k[:-7]} changed since")
    if pf.get("host", {}).get("hostname") != hostname():
        why.append(f"it was run on host {pf.get('host', {}).get('hostname')!r}, this is {hostname()!r}")
    if pf.get("host", {}).get("device") != device_type and "environment" not in pf.get("waived", {}):
        why.append(f"it checked device {pf.get('host', {}).get('device')!r}, this run uses {device_type!r}")
    if why:
        raise Refused(f"{path} does not admit this run ({'; '.join(why)}). Run it again: {cmd}")
    return {"stage": stage, "preflight": {"sha256": file_sha(path), "created": pf.get("created"), "waived": pf.get("waived", {}),
                                          "gates": {k: v.get("sha256") for k, v in pf.get("checks", {}).get("gates", {}).get("files", {}).items()}}}  # fmt: skip


def check_resume(cfg: dict, run_dir: str, workers: int, accept: str | None = None) -> list[dict]:
    """Differences between a run and what it is resumed with. Refuses unless a reason is given; never for agent.js."""
    path = os.path.join(run_dir, "run.json")
    if not os.path.exists(path) or not os.path.exists(os.path.join(run_dir, "ckpt.pt")):
        raise Refused(f"{run_dir}: nothing to resume (no run.json and ckpt.pt)")
    with open(path) as f:
        old = json.load(f)
    now = hashes(cfg)
    diff = []
    if old.get("agent_js_sha256") != now["agent_js_sha256"]:
        raise Refused("agent.js is not the one this run was trained with: its weights mean nothing to another front end. "
                      "Check out the recorded agent.js or start a new run.")  # fmt: skip
    if old.get("version") != VERSION:
        raise Refused(f"the run is {old.get('version')}, this code is {VERSION}")
    first = old.get("config", {})
    if "play_check" in first or "play_check" in cfg:
        if cfg.get("play_check") != first.get("play_check"):
            raise Refused(f"play_check is pre-registered: the run is read with the plan it started with ({first.get('play_check')}). "
                          "Resume with the run's own config.json; --accept-change does not apply")  # fmt: skip
        if run_end(cfg) != run_end(first):
            raise Refused(f"the end of a play-checked run is pre-registered: its final look is read at {run_end(first)}, this "
                          f"config ends at {run_end(cfg)}. Resume with the run's own config.json; --accept-change does not apply")  # fmt: skip
    was = config_sha(pinned(first))
    if was != now["pinned_config_sha256"]:
        keys = sorted(k for k in set(pinned(cfg)) | set(pinned(old.get("config", {}))) if cfg.get(k) != old.get("config", {}).get(k))
        diff.append({"what": "config", "keys": keys, "was": was, "now": now["pinned_config_sha256"]})
    if old.get("sim_sha256") != now["sim_sha256"]:
        diff.append({"what": "simulator", "was": old.get("sim_sha256"), "now": now["sim_sha256"]})
    if old.get("split_lock_sha256") != now["split_lock_sha256"]:
        diff.append({"what": "split lock", "was": old.get("split_lock_sha256"), "now": now["split_lock_sha256"]})
    if old.get("workers") != workers:
        diff.append({"what": "workers", "was": old.get("workers"), "now": workers,
                     "effect": "the matches of an iteration depend on the worker count; the run stays valid but is no longer the same run"})  # fmt: skip
    if diff and not accept:
        raise Refused("resume with a difference: " + "; ".join(f"{d['what']} ({d.get('keys') or ''} {str(d['was'])[:12]} -> {str(d['now'])[:12]})" for d in diff)
                      + ". Restore it, or pass --accept-change \"reason\" to continue; the reason is written into run.json.")  # fmt: skip
    return [{**d, "at_iteration": old.get("iteration"), "reason": accept} for d in diff]
