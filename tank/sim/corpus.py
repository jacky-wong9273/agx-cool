"""Official replays and own-seat exports that live in this repository's history.

Nothing here is downloaded from the platform: every file was committed to this repository by
earlier work, and is read back out of the git object store by commit and path. A replay and
an export belong together when their file names carry the same job id; which seat an export
belongs to is read from its rows.

Two roles are kept apart, because evidence a simulator was fitted to is weaker than evidence
it was first run against after it was finished:

* ``construction``: the 30 replays of 2026-10-16 the simulator was written and debugged against;
* ``held_out``: 44 replays of 2026-10-14 to 2026-11-09 that were first run after the engine
  was complete. No engine file was changed because of them.

    python3 -m tank.sim.corpus --out /tmp/tank_corpus          # every set, one directory each
"""

from __future__ import annotations

import argparse
import os
import subprocess
from typing import NamedTuple

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class Set(NamedTuple):
    name: str
    date: str
    role: str
    commit: str
    path: str
    prefix: str  # file-name prefix inside ``path`` ("" = every replay and export below it)
    fetch: str  # a branch whose history holds the commit


SETS = (
    Set("platform_2026-10-16", "2026-10-16", "construction", "646242d8bff58b393fdf9254c734f24b54f1160a",
        "docs/tank/traces/platform", "", "cursor/tank-v8-4-sim-parity-467b"),
    Set("v3_2026-10-14", "2026-10-14", "held_out", "d3194dd4d80089ed6b3c11ee056b193bea2eb8c2",
        "docs/tank/traces", "2026-10-14_v3_", "main"),
    Set("v4_2026-10-14", "2026-10-14", "held_out", "ff4c0cec88f1dc0227bb86437d68258859213f85",
        "docs/tank/traces", "2026-10-14_v4_", "cursor/tank-cloak-ambush-v4-traces-5507"),
    Set("v6_2026-10-14", "2026-10-14", "held_out", "92abf7cf4d133259d03f8a9881d4d7f3990a66bb",
        "docs/tank/traces", "2026-10-14_v6_", "cursor/tank-v6-feedback-tip-e377"),
    Set("v6_2026-10-15", "2026-10-15", "held_out", "c016a7edf7846516442a20602744f2fc66d6e52a",
        "docs/tank/traces", "2026-10-15_v6_", "cursor/tank-v6-live-tip-19fe"),
    Set("test_v2_2026-10-16", "2026-10-16", "held_out", "d2b65f2777b5c258dc82e49b436017ba8bd6b0fb",
        "docs/tank/traces", "2026-10-16_test_v2_", "cursor/path-farther-mid-dial-fc72"),
    Set("v3_2026-10-18", "2026-10-18", "held_out", "e9ef915957bd0d95f482dd880541a1a69869101a",
        "docs/tank/traces", "2026-10-18_v3_", "cursor/tank-v3-test-traces-d984"),
    Set("live_2026-11-09", "2026-11-09", "held_out", "8e112339e05e0f6a4c3b419c7ed213ad89f07a35",
        "docs/tank/traces/sc40_2026-11-09/live", "", "main"),
)  # fmt: skip
BY_NAME = {s.name: s for s in SETS}
CONSTRUCTION = SETS[0]
SUFFIXES = ("_replay.json", "_replay.json.gz", "_training.jsonl", "_training.jsonl.gz")


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True)


def available(s: Set = CONSTRUCTION) -> bool:
    return git("cat-file", "-e", f"{s.commit}:{s.path}").returncode == 0


def fetch(s: Set = CONSTRUCTION) -> bool:
    git("fetch", "--quiet", "origin", s.fetch)
    return available(s)


def files(s: Set) -> list[str]:
    names = git("ls-tree", "-r", "--name-only", s.commit, "--", s.path).stdout.decode().split()
    return [n for n in names if n.endswith(SUFFIXES) and os.path.basename(n).startswith(s.prefix)]


def extract(out: str, s: Set = CONSTRUCTION, allow_fetch: bool = False) -> str | None:
    """Write one set's files into ``out/<name>`` and return that directory, or None when its commit is absent."""
    if not available(s) and not (allow_fetch and fetch(s)):
        return None
    d = os.path.join(out, s.name)
    os.makedirs(d, exist_ok=True)
    for n in files(s):
        p = os.path.join(d, os.path.basename(n))
        if not os.path.exists(p):
            with open(p, "wb") as f:
                f.write(git("show", f"{s.commit}:{n}").stdout)
    return d


def extract_all(out: str, allow_fetch: bool = False) -> dict[str, str | None]:
    return {s.name: extract(out, s, allow_fetch) for s in SETS}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    dirs = extract_all(args.out, allow_fetch=True)
    for name, d in dirs.items():
        s = BY_NAME[name]
        print(f"{name}: {d or 'MISSING: git fetch origin ' + s.fetch}")
    if not all(dirs.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
