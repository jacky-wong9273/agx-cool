"""Python side of ``host.js``: run JavaScript strategies as match policies."""

from __future__ import annotations

import base64
import json
import os
import subprocess

HOST_JS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "host.js")


class HostError(RuntimeError):
    pass


class PolicyError(RuntimeError):
    """The strategy threw. The match runner turns this into a forfeit."""


class JsHost:
    def __init__(self, node: str = "node", script: str = HOST_JS):
        self.proc = subprocess.Popen(
            [node, script], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1 << 20
        )

    def rpc(self, msg: dict) -> dict:
        self.proc.stdin.write(json.dumps(msg, separators=(",", ":")) + "\n")
        self.proc.stdin.flush()
        line = self.proc.stdout.readline()
        if not line:
            raise HostError("host.js exited")
        out = json.loads(line)
        if "host_error" in out:
            raise HostError(out["host_error"])
        return out

    @staticmethod
    def load_msg(slot: str, file: str | None = None, source: str | None = None, seed: int | None = None,
                 globals: dict | None = None, shared: dict | None = None) -> dict:  # fmt: skip
        msg = {"op": "load", "slot": slot, "seed": seed, "globals": globals}
        if shared:
            msg["shared"] = shared
        if source is not None:
            msg["source"] = source
        else:
            msg["file"] = os.path.abspath(file)
        return msg

    def load(self, slot: str, **kw) -> dict:
        return self.rpc(self.load_msg(slot, **kw))

    def put(self, key: str, file: str) -> int:
        """Keep a float32 file in the host; ``shared={"NAME": key}`` in ``load`` binds it to a context."""
        return self.rpc({"op": "put", "key": key, "file": os.path.abspath(file)})["length"]

    def forget(self, key: str) -> None:
        self.rpc({"op": "forget", "key": key})

    def multi(self, ops: list[dict]) -> list[dict]:
        return self.rpc({"op": "multi", "ops": ops})["results"]

    def act(self, slot: str, obs: dict) -> dict:
        return self.rpc({"op": "act", "slot": slot, "obs": obs})

    def batch(self, calls: list[tuple[str, dict]]) -> list[dict]:
        return self.rpc({"op": "batch", "calls": [{"slot": s, "obs": o} for s, o in calls]})["results"]

    def call(self, slot: str, fn: str, *args):
        """Call a global function of the slot. A typed-array result comes back as bytes."""
        r = self.rpc({"op": "call", "slot": slot, "fn": fn, "args": list(args)})
        return base64.b64decode(r["b64"]) if "b64" in r else r["result"]

    def drop(self, slot: str) -> None:
        self.rpc({"op": "drop", "slot": slot})

    def close(self) -> None:
        if self.proc.poll() is None:
            try:
                self.proc.stdin.write('{"op":"exit"}\n')
                self.proc.stdin.flush()
            except (BrokenPipeError, OSError):
                pass
            try:
                self.proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        for pipe in (self.proc.stdin, self.proc.stdout):
            try:
                pipe.close()
            except OSError:
                pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


class JsPolicy:
    """One loaded strategy. ``act`` returns the packet; ``last_ms`` is the time the call took."""

    def __init__(self, host: JsHost, slot: str, file: str | None = None, source: str | None = None,
                 seed: int | None = None, globals: dict | None = None, shared: dict | None = None):  # fmt: skip
        self.host = host
        self.slot = slot
        self.last_ms = 0.0
        host.load(slot, file=file, source=source, seed=seed, globals=globals, shared=shared)

    def act(self, obs: dict):
        r = self.host.act(self.slot, obs)
        self.last_ms = r.get("ms", 0.0)
        if "error" in r:
            raise PolicyError(r["error"])
        return r["packet"]
