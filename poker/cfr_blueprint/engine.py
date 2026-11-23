"""Load the one shared poker.py. v8, v9, and v10 must stay the same file."""

from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path

ENGINE_PATHS = ("poker/v8/poker.py", "poker/v9/poker.py", "poker/v10/poker.py")


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def engine_hashes() -> dict[str, str]:
    root = repo_root()
    return {rel: hashlib.sha256((root / rel).read_bytes()).hexdigest() for rel in ENGINE_PATHS}


def load_engine():
    hashes = engine_hashes()
    if len(set(hashes.values())) != 1:
        raise SystemExit(f"poker.py copies diverged: {hashes}")
    path = repo_root() / ENGINE_PATHS[0]
    spec = importlib.util.spec_from_file_location("agx_poker_engine", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, hashes
