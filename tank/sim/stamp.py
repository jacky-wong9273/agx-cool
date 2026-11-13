"""The identity of the engine and the record of its last validation.

``VALIDATED.json`` is written by ``python3 -m tank.sim.validate`` and committed. It names the
hash of the files a match depends on and what was checked against official material with that
exact engine. A consumer that is about to spend real compute on the simulator (the v10
preflight) refuses when the engine no longer has that hash, and re-plays the reference matches
to see that this machine's Python and Node give the same games as the machine that validated.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STAMP = os.path.join(HERE, "VALIDATED.json")
LEDGER = os.path.join(HERE, "ledger.json")

# what a match depends on; analysis tools and tests are not part of the engine
ENGINE_FILES = ("arena.py", "host.js", "jshost.py", "mapgen.py", "match.py", "packet.py", "rules.py")

# fixed tables for the reference games: strategy files of the repository, on seeds outside every split
REFERENCE = (
    (990_000_001, ("tank/baselines/controller.js", "tank/baselines/rusher.js", "tank/baselines/sniper.js", "tank/scripted/candidates/sc45.js")),
    (990_000_002, ("tank/scripted/candidates/sc45.js", "tank/scripted/candidates/sc51.js", "tank/scripted/bots/v7.js", "tank/scripted/candidates/sc1.js")),
    (990_000_003, ("tank/scripted/bots/hunter.js", "tank/scripted/candidates/sc35.js", "tank/scripted/bots/v5.js", "tank/scripted/bots/v6.js")),
    (990_000_004, ("tank/scripted/candidates/sc45.js",) * 4),
)  # fmt: skip


def engine_sha() -> str:
    h = hashlib.sha256()
    for name in ENGINE_FILES:
        h.update(name.encode())
        with open(os.path.join(HERE, name), "rb") as f:
            h.update(f.read())
    return h.hexdigest()


def open_variants() -> set[str]:
    """Switches of ``arena.VARIANTS`` that neither the official text nor official data decides (ledger status ``choice``)."""
    with open(LEDGER) as f:
        return {r["variant"] for r in json.load(f)["rules"] if r["status"] == "choice" and r.get("variant")}


def node_version() -> str:
    try:
        return subprocess.run(["node", "--version"], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "missing"


def reference_games() -> list[dict]:
    """Play the reference tables and digest everything a replay holds: every event and the result."""
    from .jshost import JsHost, JsPolicy
    from .match import Match

    out = []
    with JsHost() as host:
        for seed, files in REFERENCE:
            pol = [JsPolicy(host, f"r{s}", file=os.path.join(ROOT, f), seed=seed * 4 + s) for s, f in enumerate(files)]
            m = Match(seed, pol, record=True)
            res = m.run()
            h = hashlib.sha256()
            h.update(json.dumps(m.arena.log, sort_keys=True).encode())
            h.update(json.dumps(res, sort_keys=True).encode())
            out.append({"seed": seed, "ticks": res["ticks"], "points": res["points"], "errors": len(res["errors"]),
                        "sha256": h.hexdigest()})  # fmt: skip
    return out


def load() -> dict | None:
    if not os.path.exists(STAMP):
        return None
    with open(STAMP) as f:
        return json.load(f)


def check(play: bool = True) -> dict:
    """Is the engine in this working tree the one that was validated, and does this machine play it the same way?"""
    st = load()
    now = engine_sha()
    out = {"engine_sha256": now, "python": platform.python_version(), "node": node_version(), "problems": []}
    if st is None:
        out["problems"].append("tank/sim/VALIDATED.json is missing: run python3 -m tank.sim.validate --stamp")
        return out
    out["validated_at"] = st.get("validated_at")
    if st.get("engine_sha256") != now:
        out["problems"].append("the engine files changed after the last validation: run python3 -m tank.sim.validate --stamp")
    if not st.get("passed"):
        out["problems"].append("the last validation did not pass: " + "; ".join(st.get("failed", [])))
    if play and not out["problems"]:
        got = reference_games()
        out["reference_games"] = len(got)
        if got != st.get("reference_games"):
            bad = [g["seed"] for g, w in zip(got, st.get("reference_games", [])) if g != w]
            out["problems"].append(f"reference games differ on this machine (seeds {bad}): Python {out['python']} and Node "
                                   f"{out['node']} here, {st.get('python')} and {st.get('node')} at validation")  # fmt: skip
    return out
