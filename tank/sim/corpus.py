"""Locate the official replay/export corpus used by the parity check.

The 30 public replays and 26 own-seat policy-input exports (2026-10-16) are already in
this repository's history, on branch ``cursor/tank-v8-4-sim-parity-467b`` at commit
``646242d8bff58b393fdf9254c734f24b54f1160a`` under ``docs/tank/traces/platform``. They
are not copied onto this branch. ``extract`` reads them out of the git object store.

    python3 -m tank.sim.corpus --out /tmp/tank_corpus
"""

from __future__ import annotations

import argparse
import io
import os
import subprocess
import tarfile

BRANCH = "cursor/tank-v8-4-sim-parity-467b"
COMMIT = "646242d8bff58b393fdf9254c734f24b54f1160a"
PATH = "docs/tank/traces/platform"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def available() -> bool:
    r = subprocess.run(["git", "-C", ROOT, "cat-file", "-e", f"{COMMIT}:{PATH}"], capture_output=True)
    return r.returncode == 0


def fetch() -> bool:
    subprocess.run(["git", "-C", ROOT, "fetch", "--quiet", "origin", BRANCH], capture_output=True)
    return available()


def extract(out: str, allow_fetch: bool = False) -> str | None:
    """Write the corpus files into ``out`` and return the directory, or None when the commit is absent."""
    if not available() and not (allow_fetch and fetch()):
        return None
    data = subprocess.run(["git", "-C", ROOT, "archive", COMMIT, PATH], capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(out, filter="data")
    return os.path.join(out, PATH)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    d = extract(args.out, allow_fetch=True)
    if d is None:
        raise SystemExit(f"commit {COMMIT} is not reachable; run: git fetch origin {BRANCH}")
    print(d)


if __name__ == "__main__":
    main()
