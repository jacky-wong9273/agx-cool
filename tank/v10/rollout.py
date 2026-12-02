"""Play matches on ``tank.sim`` with agent.js seats and collect training rows.

No torch here: rollout processes only simulate. The policy forward pass, the sampling and
the feature rows all come from agent.js through ``tank/sim/host.js``; Python adds what only
the simulator knows (the critic's full state, the score potential, the final place).

Seat specs (plain dicts, so they cross process boundaries):
    {"kind": "v10", "weights": <path to float32 blob>, "loadout": str, "learn": bool, "mode": "sample"|"argmax"}
    {"kind": "js", "file": <path>, "name": str}
    {"kind": "shadow", "file": <path>, "name": str}    a scripted strategy plays; the v10 front end watches it and
                                                       writes, for every call, its features, its options and the
                                                       options the strategy's packet corresponds to (out["labels"])
"""

from __future__ import annotations

import os
import subprocess
import tempfile
import time

import numpy as np

from tank.sim.arena import Arena
from tank.sim.jshost import HOST_JS, HostError, JsHost

from . import spec as SP
from .state import ITEMS, VEC, Encoder, potential, utility

SPEC = SP.load()
REC = SPEC["rec"]
LAB = SPEC["labelCols"]
MAX_SHARED = 64

# Appended to agent.js and the watched strategy, in one context. The strategy's act() is the
# last declaration and wins; the front end is used through TankV10 only and has no weights to run.
SHADOW_SHIM = """
;var __shadow = TankV10.create(new Float32Array(TankV10.SPEC.params), { trace: true, maxTicks: __SHADOW_TICKS });
var __shadow_act = act, __shadow_errors = 0;
act = function (o) {
  var p = __shadow_act(o);
  try { __shadow.label(o, p); } catch (e) { __shadow_errors++; }
  return p;
};
function v10_take() { return __shadow.take(); }
function v10_take_labels() { return __shadow.takeLabels(); }
function v10_shadow_errors() { return __shadow_errors; }
"""
_SOURCES: dict[str, str] = {}


def shadow_source(file: str, max_ticks: int = 1200) -> str:
    """agent.js, then the strategy, then the shim that makes the front end watch the strategy."""
    key = f"{os.path.abspath(file)}:{max_ticks}"
    if key not in _SOURCES:
        with open(SP.AGENT_JS) as f:
            front = f.read()
        with open(file) as f:
            bot = f.read()
        _SOURCES[key] = front + "\n;\n" + bot + "\n" + SHADOW_SHIM.replace("__SHADOW_TICKS", str(int(max_ticks)))
    return _SOURCES[key]


class Host(JsHost):
    """``JsHost`` whose Node stderr goes to a file, so a host that dies says how.

    The protocol, the replies and so the matches are those of ``JsHost``. ``tank/sim/jshost.py``
    and ``host.js`` are engine files (``tank.sim.stamp.ENGINE_FILES``); editing them would change
    the simulator hash that every evaluation records, so this wrapper lives here.
    """

    TAIL = 2000

    def __init__(self, node: str = "node", script: str = HOST_JS):
        self.err = tempfile.TemporaryFile()
        self.proc = subprocess.Popen(
            [node, script], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.err, text=True, bufsize=1 << 20
        )

    def rpc(self, msg: dict) -> dict:
        try:
            return super().rpc(msg)
        except HostError as exc:
            if str(exc) != "host.js exited":
                raise
            raise HostError(self.death()) from exc
        except BrokenPipeError as exc:
            raise HostError(self.death()) from exc

    def death(self) -> str:
        try:
            code = self.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            code = None
        self.err.flush()
        self.err.seek(0, os.SEEK_END)
        size = self.err.tell()
        self.err.seek(max(0, size - self.TAIL))
        tail = self.err.read().decode("utf-8", "replace").strip()
        return f"host.js exited (code {code}); stderr: {tail or '(empty)'}"

    def close(self) -> None:
        super().close()
        self.err.close()


class Runner:
    """One Node host with four persistent agent.js contexts (compiled code stays warm).

    ``retries`` and ``recycle`` are for long evaluations. A host that dies mid-match is
    restarted and the match is played again from its seed, at most ``retries`` times per
    match. With ``recycle`` the host is also restarted before every ``recycle``-th match.
    Seats are reloaded from their files and seeds, so a replayed match is the match that
    would have been played (tests/test_evaluate_robust.py). Both default to 0, which is the
    plain host the league trains with.
    """

    def __init__(self, match: dict | None = None, retries: int = 0, recycle: int = 0):
        self.match = {"map_size": 21, "max_ticks": 1200, "lives": 3, **(match or {})}
        self.retries = int(retries)
        self.recycle = int(recycle)
        self.played = 0
        self.recycled = 0
        self._start()

    def _start(self) -> None:
        self.host = Host() if (self.retries or self.recycle) else JsHost()
        self.shared: list[str] = []
        self.bound: dict[int, str] = {}
        self.loaded = [False] * 4

    def restart(self) -> None:
        try:
            self.host.close()
        except (OSError, ValueError):
            pass
        self._start()

    def close(self) -> None:
        self.host.close()

    def _weights(self, path: str) -> str:
        key = os.path.abspath(path)
        if key not in self.shared:
            n = self.host.put(key, key)
            if n != SPEC["params"]:
                raise ValueError(f"{path}: {n} weights, expected {SPEC['params']}")
            self.shared.append(key)
            while len(self.shared) > MAX_SHARED:
                old = self.shared.pop(0)
                if old not in self.bound.values():
                    self.host.forget(old)
        return key

    def _seat(self, seat: int, spec: dict, seed: int, slot_seed: int) -> str:
        if spec["kind"] == "js":
            slot = f"js{seat}"
            self.host.load(slot, file=spec["file"], seed=slot_seed)
            return slot
        if spec["kind"] == "shadow":
            slot = f"sh{seat}"
            self.host.load(slot, source=shadow_source(spec["file"], self.match["max_ticks"]), seed=slot_seed)
            return slot
        slot = f"v{seat}"
        key = self._weights(spec["weights"])
        if not self.loaded[seat]:
            self.host.load(slot, file=SP.AGENT_JS, shared={"V10_WEIGHTS": key})
            self.loaded[seat] = True
        elif self.bound.get(seat) != key:
            self.host.rpc({"op": "bind", "slot": slot, "shared": {"V10_WEIGHTS": key}})
        self.bound[seat] = key
        opts = {"mode": spec.get("mode", "sample"), "loadout": spec.get("loadout", "shield"), "seed": slot_seed,
                "trace": bool(spec.get("learn")), "strict": True, "maxTicks": self.match["max_ticks"]}  # fmt: skip
        if "temperature" in spec:
            opts["temperature"] = spec["temperature"]
        self.host.call(slot, "v10_reset", opts)
        return slot

    def play(self, seed: int, seats: list[dict], collect: bool = True, variants: dict | None = None,
             times: bool = False) -> dict:  # fmt: skip
        """One match. Returns the result summary and, for seats with ``learn``, the training rows.

        When the host died and the match was played again, ``host_restarts`` lists why.
        """
        if self.recycle and self.played and self.played % self.recycle == 0:
            self.restart()
            self.recycled += 1
        deaths = []
        while True:
            try:
                out = self._play(seed, seats, collect, variants, times)
                break
            except HostError as exc:
                if not str(exc).startswith("host.js exited") or len(deaths) >= self.retries:
                    raise
                deaths.append(str(exc)[:600])
                self.restart()
        self.played += 1
        if deaths:
            out["host_restarts"] = deaths
        return out

    def _play(self, seed: int, seats: list[dict], collect: bool, variants: dict | None, times: bool) -> dict:
        m = self.match
        arena = Arena(seed, m["map_size"], m["max_ticks"], m["lives"], record=False, variants=variants)
        slots = [self._seat(s, seats[s], seed, (seed * 4 + s) & 0x7FFFFFFF) for s in range(4)]
        learn = [bool(seats[s].get("learn")) and seats[s]["kind"] == "v10" and collect for s in range(4)]
        enc = Encoder(arena) if any(learn) else None
        rows = {s: [] for s in range(4) if learn[s]}
        errors = []
        ms = [0.0] * 4
        worst = [0.0] * 4
        host = self.host
        done = False
        clock = time.perf_counter if times else (lambda: 0.0)
        seg = [0.0, 0.0, 0.0, 0.0]  # observations, host round trips, critic state, engine tick
        while not done:
            c0 = clock()
            due = arena.begin()
            c1 = clock()
            seg[0] += c1 - c0
            packets = {}
            ops, who = [], []
            for seat in sorted(due):
                if arena.tanks[seat].left:
                    packets[seat] = None
                else:
                    ops.append({"op": "act", "slot": slots[seat], "obs": due[seat]})
                    who.append(seat)
            if ops:
                replies = host.multi(ops)
                c2 = clock()
                seg[1] += c2 - c1
                for seat, r in zip(who, replies):
                    if "packet" in r:
                        packets[seat] = r["packet"]
                        if times:
                            ms[seat] += r["ms"]
                            worst[seat] = max(worst[seat], r["ms"])
                        if learn[seat]:
                            rows[seat].append((arena.tick, potential([t.points() for t in arena.tanks], seat), enc.encode(seat)))
                    else:
                        errors.append([arena.tick, seat, r.get("error") or r.get("host_error")])
                        arena.forfeit(seat)
                        packets[seat] = None
                seg[2] += clock() - c2
            c3 = clock()
            done = arena.finish(packets)
            seg[3] += clock() - c3
        res = arena.result()
        out = {
            "seed": seed, "reason": res["reason"], "ticks": res["ticks"], "ranks": res["ranks"], "placement": res["placement"],
            "points": res["points"], "calls": res["calls"], "faults": res["faults"], "left": res["left"], "errors": errors,
            "kills": [st["kills"] for st in res["standings"]], "stars": [st["stars"] for st in res["standings"]],
            "deaths": [st["deaths"] for st in res["standings"]],
            "rejected": {k[len("rejected."):]: v for k, v in arena.cover.items() if k.startswith("rejected.")},
        }  # fmt: skip
        if times:
            out["js_ms"] = [round(x, 3) for x in ms]
            out["js_ms_max"] = [round(x, 3) for x in worst]
            out["seconds"] = dict(zip(("observations", "host_round_trips", "critic_state", "engine_tick"), (round(x, 4) for x in seg)))
        shadows = [s for s in range(4) if seats[s]["kind"] == "shadow" and collect]
        if shadows:
            out["labels"] = []
            for s in shadows:
                rec = np.frombuffer(host.call(slots[s], "v10_take"), dtype="<f4").reshape(-1, REC)
                lab = np.frombuffer(host.call(slots[s], "v10_take_labels"), dtype="<f4").reshape(-1, LAB)
                bad = host.call(slots[s], "v10_shadow_errors")
                if len(rec) != len(lab) or bad or arena.tanks[s].left:
                    out["label_errors"] = out.get("label_errors", 0) + 1
                    continue  # the front end threw or the strategy left: not a clean record of its play
                out["labels"].append({"seat": s, "name": seats[s].get("name"), "skill": arena.tanks[s].skill, "rec": rec, "lab": lab})
        if not any(learn):
            return out
        n = arena.n
        parts = []
        for seat, rr in rows.items():
            rec = np.frombuffer(host.call(slots[seat], "v10_take"), dtype="<f4").reshape(-1, REC)
            if arena.tanks[seat].left:
                continue  # a seat that threw is not training data
            if len(rec) != len(rr) or (len(rr) and not np.array_equal(rec[:, 0], np.array([r[0] for r in rr], dtype=np.float32))):
                raise RuntimeError(f"seed {seed} seat {seat}: {len(rec)} trace records for {len(rr)} calls")
            k = len(rr)
            part = {
                "rec": rec,
                "tick": rec[:, 0].astype(np.int32),
                "phi": np.array([r[1] for r in rr], dtype=np.float32),
                "grid": np.stack([r[2][0] for r in rr]) if k else np.zeros((0, n * n), np.uint8),
                "cells": np.stack([r[2][1] for r in rr]) if k else np.zeros((0, ITEMS), np.int16),
                "planes": np.stack([r[2][2] for r in rr]) if k else np.zeros((0, ITEMS), np.uint8),
                "vals": np.stack([r[2][3] for r in rr]) if k else np.zeros((0, ITEMS), np.float32),
                "vec": np.stack([r[2][4] for r in rr]) if k else np.zeros((0, VEC), np.float32),
                "own": np.array([r[2][5] for r in rr], dtype=np.int16),
                "u": np.full(k, utility(res["placement"], seat), np.float32),
                "place": np.full(k, res["placement"][seat], np.int8),
                "points": np.full(k, res["points"][seat], np.float32),
                "end": np.full(k, res["ticks"], np.int32),
            }
            parts.append(part)
        out["rows"] = sum(len(p["tick"]) for p in parts)
        out["data"] = parts
        return out


def concat(parts: list[dict]) -> dict:
    """Stack per-seat trajectories; ``traj`` numbers them."""
    keys = [k for k in parts[0]] if parts else []
    data = {k: np.concatenate([p[k] for p in parts]) for k in keys}
    data["traj"] = np.concatenate([np.full(len(p["tick"]), i, np.int32) for i, p in enumerate(parts)]) if parts else np.zeros(0, np.int32)
    return data


_RUNNER: Runner | None = None


def _init(match: dict, retries: int = 0, recycle: int = 0) -> None:
    global _RUNNER
    _RUNNER = Runner(match, retries, recycle)


def _play(task: dict) -> dict:
    """Pool entry: ``task`` is {"seed", "seats", "tag", ...}."""
    out = _RUNNER.play(task["seed"], task["seats"], collect=task.get("collect", True), variants=task.get("variants"),
                       times=task.get("times", False))  # fmt: skip
    out["tag"] = task.get("tag")
    return out


class Pool:
    """Matches in ``workers`` processes; ``workers == 0`` runs them in this process (deterministic order)."""

    def __init__(self, workers: int, match: dict | None = None, retries: int = 0, recycle: int = 0):
        self.workers = workers
        self.match = match or {}
        if workers > 0:
            import multiprocessing as mp

            self.pool = mp.get_context("spawn").Pool(workers, initializer=_init, initargs=(self.match, retries, recycle))
            self.local = None
        else:
            self.pool = None
            self.local = Runner(self.match, retries, recycle)

    def run(self, tasks):
        """Yield results as they finish (in order when local)."""
        if self.pool is None:
            for t in tasks:
                out = self.local.play(t["seed"], t["seats"], collect=t.get("collect", True), variants=t.get("variants"),
                                      times=t.get("times", False))  # fmt: skip
                out["tag"] = t.get("tag")
                yield out
        else:
            yield from self.pool.imap_unordered(_play, tasks, chunksize=1)

    def close(self) -> None:
        if self.pool is not None:
            self.pool.terminate()
            self.pool.join()
        if self.local is not None:
            self.local.close()
