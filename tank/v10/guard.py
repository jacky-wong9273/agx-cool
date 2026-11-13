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
"""

from __future__ import annotations

import hashlib
import json
import os
import platform

from tank.sim import stamp
from tank.sim.arena import VARIANTS

from . import VERSION, splits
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
    lg = cfg["league"]
    from .league import KINDS

    shares = {k: lg.get(k, 0) for k in KINDS}
    if any(not isinstance(v, (int, float)) or v < 0 for v in shares.values()) or sum(shares.values()) <= 0:
        bad.append(f"league: shares {shares} must be >= 0 and not all zero")
    if stage != "smoke" and shares.get("self", 0) <= 0:
        bad.append("league.self: a run that learns by self-play needs a share of self-play tables")
    names = lg.get("anchor_names") or list(splits.ANCHORS)
    wrong = [n for n in names if n in splits.HOLDOUT or n not in splits.ANCHORS]
    if wrong:
        bad.append(f"league.anchor_names: {wrong} are not training anchors (held-out opponents never enter a training table)")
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
    return bad


def decision_cap(cfg: dict) -> float:
    cap = {"smoke": SMOKE_MAX_DECISIONS, "probe": PROBE_MAX_DECISIONS}.get(cfg.get("stage"), float("inf"))
    return min(cap, cfg["run"].get("max_decisions", float("inf")))


def admit(cfg: dict, run_dir: str, device_type: str) -> dict:
    """The record of why this run may start; raises ``Refused`` when it may not."""
    bad = check_config(cfg)
    if bad:
        raise Refused("config: " + "; ".join(bad))
    if splits.check():
        raise Refused(f"SPLIT_LOCK.json does not match the working tree: {splits.check()}")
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
    was = config_sha(pinned(old.get("config", {})))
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
