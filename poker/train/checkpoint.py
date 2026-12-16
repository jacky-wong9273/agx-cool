"""Checkpoint and snapshot files.

- `latest.pt`, `final.pt`, `best.pt`: `{"learner": {...}, "meta": {...}}` with
  model, magnet, optimizer, the full config, the model shape, and the run
  counters (elapsed seconds, updates, version, decisions, hands, snapshots).
  `--resume` restores all of it, including elapsed time, so the 24-hour budget
  is the total across restarts.
- `snapshots/sNNN.pt`: a bare model `state_dict`. League opponents and
  evaluation baselines load these.

Every write goes to a temporary file first and is renamed into place, so an
interrupted run never leaves a truncated checkpoint.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

import numpy as np
import torch


def atomic_save(payload: object, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    torch.save(payload, temporary)
    os.replace(temporary, path)


def load(path: str | Path) -> dict:
    return torch.load(Path(path), map_location="cpu", weights_only=True)


def load_weights(path: str | Path) -> dict:
    """Model state_dict from either a training checkpoint or a bare snapshot."""
    payload = load(path)
    if isinstance(payload, dict) and "learner" in payload:
        return payload["learner"]["model"]
    return payload


def cpu_state(model: torch.nn.Module) -> dict:
    return {key: value.detach().to("cpu").clone() for key, value in model.state_dict().items()}


def weights_sha256(weights: dict) -> str:
    """sha256 over each tensor's name and little-endian float32 bytes, in state_dict order."""
    digest = hashlib.sha256()
    for name, tensor in weights.items():
        digest.update(name.encode("utf-8"))
        digest.update(np.ascontiguousarray(tensor.detach().cpu().float().numpy(), dtype="<f4").tobytes())
    return digest.hexdigest()
