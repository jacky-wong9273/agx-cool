"""Bots for the H0 harness, by exact bytes.

JS bots run through node_bridge.js and load only when their bytes hash to the
pinned sha256. Git-sourced bytes are materialized with `git show` into a
temp dir and re-hashed. Python rule bots (H1-v7 port, escalators) and the
Plan A Python reference run in-process.

Probe wrappers (PLAN_v11_A_hybrid.md §5.2):
- C0: v10 LIVE plus the §3.2 premium floor (a fold inside the floor's scope becomes call).
- C1: v10 LIVE snapped to the 6-class menu with the jam floor (extra_2x false).
- C1x: C1 with the 2x-pot bucket (the plan's C1'). The Plan A policy menu
  includes that bucket by default; this probe does not.
- C2: Plan A W0 (H1-v7').  C3: H1-v7 unprojected.
"""
import hashlib
import json
import os
import subprocess
import tempfile

import bootstrap
import escalators
import h1v7
import rules
import teacher
from policy import PlanA, load as load_planA

BRIDGE = os.path.join(bootstrap.HERE, "node_bridge.js")
BYTES = {
    "v10": {"file": "poker/runscript.js",
            "sha256": "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
            "what": "MAIN v10 LIVE runscript (in-tree, read-only)"},
    "v8": {"git": "f534f58", "file": "poker/runscript.js",
           "sha256": "98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5",
           "what": "MAIN v8 runscript"},
    "v9": {"git": "4157cfe", "file": "poker/runscript.js",
           "sha256": "c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36",
           "what": "MAIN v9 runscript"},
    "testv3": {"git": "b86af91", "file": "poker/runscript.js",
               "sha256": "799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e",
               "what": "TEST v3 runscript (v10 net1 @ 11.985M). Diagnostic only, never a teacher or control"},
    "h1v7js": {"file": "poker/v11a/vendor/h1v7_f8cb1d2.js",
               "sha256": "72dbc29446d32fcdffcca97c4c1db96dc636a9c6a6901914c202ec81a213457f",
               "what": "H1-v7 runscript bytes (agx version 7, f8cb1d2)"},
    "base_cs": {"file": "poker/baselines/calling_station.js",
                "sha256": "2cdb57d429fc29ece4dd91a986ab12ee8028a8278aec514ae873e4ab5702aadf",
                "what": "official baseline calling_station"},
    "base_tag": {"file": "poker/baselines/tight_aggressive.js",
                 "sha256": "4a32535b7f28fcfcf43ddbe52b3ab1656003b4df622580c0c833b21390204aeb",
                 "what": "official baseline tight_aggressive"},
    "base_mixed": {"file": "poker/baselines/mixed.js",
                   "sha256": "87afd9dfb0a6ada882620ea1eea8090355176863668fd87335d924c52bc4927b",
                   "what": "official baseline mixed"},
}
PY_RULES = {"h1v7": h1v7.act, **{k: v for k, v in escalators.ACT_FNS.items()}}
_CACHE = os.path.join(tempfile.gettempdir(), "v11a_bytes")


class BridgeError(RuntimeError):
    pass


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def materialize(name):
    """Path to verified bytes for BYTES[name]."""
    spec = BYTES[name]
    if "git" not in spec:
        path = os.path.join(bootstrap.REPO, spec["file"])
        with open(path, "rb") as fh:
            got = sha256_bytes(fh.read())
    else:
        os.makedirs(_CACHE, exist_ok=True)
        path = os.path.join(_CACHE, "%s_%s.js" % (name, spec["git"]))
        if not os.path.exists(path):
            blob = subprocess.run(["git", "show", "%s:%s" % (spec["git"], spec["file"])], cwd=bootstrap.REPO,
                                  check=True, capture_output=True).stdout
            tmp = "%s.%d.tmp" % (path, os.getpid())
            with open(tmp, "wb") as fh:
                fh.write(blob)
            os.replace(tmp, path)
        with open(path, "rb") as fh:
            got = sha256_bytes(fh.read())
    if got != spec["sha256"]:
        raise BridgeError("%s sha256 %s != pinned %s" % (name, got, spec["sha256"]))
    return path


class Bridge:
    def __init__(self):
        self.p = subprocess.Popen(["node", BRIDGE], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  text=True, bufsize=1)
        self.loaded = {}

    def call(self, msg):
        self.p.stdin.write(json.dumps(msg, separators=(",", ":")) + "\n")
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise BridgeError("node bridge exited")
        r = json.loads(line)
        if not r.get("ok"):
            raise BridgeError(r.get("error"))
        return r

    def load(self, name, path, sha):
        if name not in self.loaded:
            r = self.call({"op": "load", "name": name, "path": path, "sha256": sha})
            self.loaded[name] = {"path": path, "sha256": sha, "kind": r["kind"], "exports": r["exports"]}
        return self.loaded[name]

    def act(self, name, view, explain=False):
        r = self.call({"op": "act", "name": name, "view": view, "explain": explain})
        return r["action"], r.get("why")

    def batch(self, name, views, explain=False):
        r = self.call({"op": "batch", "items": [{"name": name, "view": v, "explain": explain} for v in views]})
        return r["out"]

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=5)
        except Exception:
            self.p.kill()


class Bot:
    """act(view) -> platform action dict. `explain(view)` -> (action, why)."""

    def __init__(self, name, fn, explain=None, sha256=None, what=""):
        self.name, self.fn, self._explain, self.sha256, self.what = name, fn, explain, sha256, what

    def act(self, view):
        return self.fn(view)

    def explain(self, view):
        if self._explain is None:
            return self.fn(view), None
        return self._explain(view)


def js_bot(bridge, name, path=None, sha=None):
    if path is None:
        path, sha = materialize(name), BYTES[name]["sha256"]
    bridge.load(name, path, sha)
    return Bot(name, lambda v: bridge.act(name, v)[0], lambda v: bridge.act(name, v, True), sha,
               BYTES.get(name, {}).get("what", path))


def planA_js_bot(bridge, export_path, tag):
    with open(export_path, "rb") as fh:
        sha = sha256_bytes(fh.read())
    return js_bot(bridge, tag, export_path, sha)


def py_rule_bot(name):
    fn = PY_RULES[name]
    return Bot(name, fn, None, None, "python rule bot %s" % name)


def planA_py_bot(weights="w0_identity.json", tag=None):
    p = load_planA(weights)
    return Bot(tag or ("planA_py:" + p.meta["stage"]), p.act, p.decide, p.meta.get("sha256"),
               "Plan A Python reference, %s" % p.meta["stage"])


def planA_zero_bot():
    p = PlanA()
    return Bot("planA_py:zeros", p.act, p.decide, None, "Plan A Python reference, in-memory zeros")


def c0(inner):
    """v10 + premium floor: fold inside the §3.2 scope becomes call."""
    def fn(view):
        a = inner.act(view)
        if a.get("type") == "fold" and rules.floor_scope(view):
            return rules.encode(rules.CC, view, {})
        return a
    return Bot("C0(%s)" % inner.name, fn, None, inner.sha256, "probe C0")


def snap(view, a, extra_2x=False):
    """Map a platform action onto A(view) = legal ∩ menu ∩ jam floor (no premium floor)."""
    A, totals, alias, facts = rules.allowed(view, extra_2x)
    if facts["premium_floor"] and (int(view.get("toCall") or 0) > 0) and "fold" in (view.get("legal") or []):
        A.add(rules.FOLD)
    t = a.get("type")
    if t == "fold":
        k = rules.FOLD if rules.FOLD in A else rules.CC
    elif t in ("check", "call"):
        k = rules.CC
    elif t == "allin":
        if rules.JAM in A:
            k = rules.JAM
        else:
            k = teacher.nearest_bucket(int(view.get("maxRaiseTo") or 0), A, totals)
            k = rules.CC if k is None else k
    elif t in ("raise", "bet"):
        k = teacher.nearest_bucket(int(a.get("to") or 0), A, totals)
        if k is None:
            k = rules.JAM if rules.JAM in A else rules.CC
    else:
        k = rules.CC
    return rules.encode(k, view, totals)


def c1(inner, extra_2x=False):
    tag = "C1x" if extra_2x else "C1"
    return Bot("%s(%s)" % (tag, inner.name), lambda v: snap(v, inner.act(v), extra_2x), None, inner.sha256,
               "probe %s" % tag)
