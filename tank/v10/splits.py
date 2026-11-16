"""Seed streams, held-out opponents and the lock that fixes them.

``SPLIT_LOCK.json`` is committed before any v10 match is used as evidence. Every stream
below is also listed in ``docs/tank/SEED_REGISTRY.json``. A v10 match seed is the source
integer itself (``Arena(seed)``); it is not passed through the legacy ``match_seed``.

    python3 -m tank.v10.splits --check      # recompute hashes, compare with the lock
    python3 -m tank.v10.splits --write      # only before first use
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os

from .spec import HERE, REPO

LOCK = os.path.join(HERE, "SPLIT_LOCK.json")

# name -> (base, seeds, registry status, use)
STREAMS = {
    "train": (110_000_000, 10_000_000, "used", "tank v10 training matches (generated maps only); never evidence"),
    "dev": (121_000_000, 20_000, "exploration", "tank v10 dev split: tuning and stage-1 probes; reusable, never confirmatory"),
    "validation": (122_000_000, 20_000, "reserved", "tank v10 validation split: checkpoint choice and gate G2; not for tuning"),
    "test": (123_000_000, 20_000, "reserved_confirmatory", "tank v10 test split: one preregistered run per candidate, in blocks of 2,000 seeds"),
    "smoke": (124_000_000, 100_000, "exploration", "tank v10 unit tests, smoke runs and benchmarks; never evidence"),
}
TEST_BLOCK = 2_000

# Scripted opponents. HOLDOUT never enters a training or dev table.
ANCHORS = {
    "controller": "tank/baselines/controller.js",
    "rusher": "tank/baselines/rusher.js",
    "sniper": "tank/baselines/sniper.js",
    "v5": "tank/scripted/bots/v5.js",
    "v6": "tank/scripted/bots/v6.js",
    "v7": "tank/scripted/bots/v7.js",
    "hunter": "tank/scripted/bots/hunter.js",
    "sc1": "tank/scripted/candidates/sc1.js",
    "sc35": "tank/scripted/candidates/sc35.js",
    "sc45": "tank/scripted/candidates/sc45.js",
    "sc51": "tank/scripted/candidates/sc51.js",
}
HOLDOUT = {
    "ambusher": "tank/baselines/ambusher.js",
    "edge": "tank/scripted/bots/edge.js",
}


def sha256(path: str) -> str:
    full = os.path.join(REPO, path)
    try:
        with open(full, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError as exc:
        return f"unreadable: {exc}"


def seed(split: str, index: int) -> int:
    base, size, _, _ = STREAMS[split]
    if not 0 <= index < size:
        raise ValueError(f"{split} index {index} outside [0, {size})")
    return base + index


def split_of(match_seed: int) -> str | None:
    for name, (base, size, _, _) in STREAMS.items():
        if base <= match_seed < base + size:
            return name
    return None


def build() -> dict:
    return {
        "kind": "tank v10 split lock",
        "rule": "Committed before any v10 match is used as evidence. Changing a stream, a held-out opponent or a "
                "hash after that needs a new lock file under a new name; this one is never rewritten.",
        "seed_is": "Arena(seed): the source integer itself",
        "streams": {k: {"base": b, "seeds": n, "status": s, "use": u} for k, (b, n, s, u) in STREAMS.items()},
        "test_block": TEST_BLOCK,
        "test_blocks_consumed": [],
        "maps": "Every split uses maps generated from its own seeds. tank.sim reproduces 30 of 30 official maps "
                "from their seeds, so recorded maps are draws of the same generator and are not a separate split. "
                "The 30 recorded seeds are outside every stream above.",
        "anchors": {k: {"file": v, "sha256": sha256(v)} for k, v in ANCHORS.items()},
        "holdout_opponents": {k: {"file": v, "sha256": sha256(v)} for k, v in HOLDOUT.items()},
        "holdout_opponents_pending": [
            "one v10 league agent from an independent training seed (does not exist yet; added by a new lock before test use)",
            "clones built from exports fetched after this lock (optional; none exist)",
        ],
        "top1_rows": "The 12 holdout jobs of the earlier duckduck study have been looked at and count as seen. v10 fits "
                     "nothing to top-1 rows. A model fitted to such rows later needs a job-level split by a creation-time "
                     "cutoff after 2026-11-13T00:00:00Z, written into a new lock.",
        "agent_js_note": "agent.js and the simulator may change while v10 is untrained; a trained checkpoint records their sha256.",
    }  # fmt: skip


def load() -> dict:
    with open(LOCK) as f:
        return json.load(f)


def files(lock: dict | None = None, now: dict | None = None) -> list[dict]:
    """Every anchor and holdout file, with the lock hash and the working-tree hash."""
    if lock is None:
        lock = load()
    if now is None:
        now = build()
    rows = []
    for group in ("anchors", "holdout_opponents"):
        locked = lock.get(group) or {}
        current = now.get(group) or {}
        for name in sorted(set(locked) | set(current)):
            a, b = locked.get(name), current.get(name)
            rows.append({
                "group": group,
                "name": name,
                "file": (b or a or {}).get("file") if isinstance(b or a, dict) else None,
                "lock_sha256": a.get("sha256") if isinstance(a, dict) else None,
                "tree_sha256": b.get("sha256") if isinstance(b, dict) else None,
                "match": a == b,
            })
    return rows


def differences(lock: dict | None = None, now: dict | None = None) -> list[str]:
    """One line per difference. Each file line names the path and both hashes."""
    if lock is None:
        lock = load()
    if now is None:
        now = build()
    bad = []
    for key in ("streams", "test_block", "seed_is"):
        if lock.get(key) != now.get(key):
            bad.append(f"{key}: lock {lock.get(key)!r} tree {now.get(key)!r}")
    for row in files(lock, now):
        if not row["match"]:
            bad.append(
                f"{row['group']}.{row['name']} {row['file']}: lock {row['lock_sha256']} tree {row['tree_sha256']}"
            )
    return bad


def check() -> list[str]:
    """Differences between the lock and the working tree (empty when consistent)."""
    return differences()


def refusal() -> str | None:
    bad = check()
    if not bad:
        return None
    return "SPLIT_LOCK.json does not match the working tree:\n" + "\n".join(bad)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.write:
        if os.path.exists(LOCK):
            raise SystemExit("SPLIT_LOCK.json exists; a lock is never rewritten")
        with open(LOCK, "w") as f:
            json.dump(build(), f, indent=1)
            f.write("\n")
    bad = check()
    print(json.dumps({
        "lock": os.path.relpath(LOCK, REPO),
        "consistent": not bad,
        "differs": bad,
        "files": files(),
    }, indent=1))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
