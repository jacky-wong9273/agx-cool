"""Hardware and path isolation from the sealed recipe.

A busy 4080 is left alone. This module does not kill a process and does not
set exclusive mode. Checkpoint and data directories stay outside the git
checkout, outside `tank/`, and outside `poker/v10/runs/`. The sealed
projections are read from `poker/caiduo_hbc/data` and copied out. The job
does not write its log or replay cache back into that directory.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.sealed import FORBIDDEN_GPU, KEY_ENV, MEMORY_FRACTION


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def assert_not_tank_branch() -> None:
    try:
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=repo_root(),
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return
    if branch == "train/tank-v10":
        raise RecipeError("refusing to run on train/tank-v10")


def conda_or_venv(prefix: str, base_prefix: str, conda_prefix: str) -> bool:
    """Anaconda base has prefix == base_prefix. A virtualenv does not.

    The GPU node activates conda base. Either one is an isolated runtime.
    """
    return bool(conda_prefix) or prefix != base_prefix


def assert_virtualenv() -> None:
    conda = os.environ.get("CONDA_PREFIX", "")
    if not conda_or_venv(sys.prefix, sys.base_prefix, conda):
        raise RecipeError("refusing to run outside conda base or a virtualenv")
    blob = " ".join(
        [
            str(Path(sys.prefix).resolve()),
            os.environ.get("VIRTUAL_ENV", ""),
            conda,
            str(Path.cwd().resolve()),
        ]
    )
    for needle in ("train/tank-v10", "tank/v10"):
        if needle in blob:
            raise RecipeError(f"runtime or cwd is inside {needle}")


def assert_isolated_dir(path: Path, what: str) -> Path:
    resolved = path.expanduser().resolve()
    root = repo_root().resolve()
    if resolved == root or root in resolved.parents:
        extra = ""
        if what == "data dir":
            extra = (
                " The sealed files are read from poker/caiduo_hbc/data and copied"
                " into a directory outside the checkout."
            )
        raise RecipeError(f"{what} must be outside the git checkout: {resolved}.{extra}")
    parts = resolved.parts
    if "tank" in parts:
        raise RecipeError(f"{what} must not be under tank/: {resolved}")
    for index in range(len(parts) - 2):
        if parts[index : index + 3] == ("poker", "v10", "runs"):
            raise RecipeError(f"{what} must not be under poker/v10/runs/: {resolved}")
    return resolved


def gpu_conflict(commands: list[str]) -> str | None:
    for command in commands:
        for needle in FORBIDDEN_GPU:
            if needle in command:
                return needle
    return None


def assert_gpu_free(commands: list[str]) -> None:
    needle = gpu_conflict(commands)
    if needle is not None:
        raise RecipeError(
            "nvidia-smi shows a process command containing "
            f"{needle!r}. Exiting without killing it and without exclusive mode."
        )


def _smi(args: list[str]) -> str:
    try:
        return subprocess.check_output(["nvidia-smi", *args], text=True, stderr=subprocess.STDOUT)
    except FileNotFoundError as exc:
        raise RecipeError("nvidia-smi is not available") from exc
    except subprocess.CalledProcessError as exc:
        detail = (exc.output or "").strip().splitlines()
        tail = detail[-1] if detail else "nvidia-smi failed"
        raise RecipeError(tail) from exc


def live_gpu_commands() -> list[str]:
    text = _smi(["--query-compute-apps=pid,process_name", "--format=csv,noheader"])
    commands = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        pid, _sep, name = stripped.partition(",")
        pid = pid.strip()
        command = name.strip()
        cmdline = Path(f"/proc/{pid}/cmdline")
        if pid.isdigit() and cmdline.exists():
            raw = cmdline.read_bytes().replace(b"\x00", b" ").decode("utf-8", "replace")
            command = f"{raw} {command}".strip()
        commands.append(command)
    return commands


def gpu_names() -> list[str]:
    text = _smi(["--query-gpu=name", "--format=csv,noheader"])
    return [line.strip() for line in text.splitlines() if line.strip()]


def select_4080(names: list[str]) -> int:
    indexes = [index for index, name in enumerate(names) if "4080" in name]
    if len(indexes) != 1:
        raise RecipeError(f"the sealed card is one RTX 4080; nvidia-smi reports {names!r}")
    return indexes[0]


def reserve_cuda() -> int:
    """Read nvidia-smi, then cap this process at a quarter of the 4080.

    Called before any CUDA allocation. A failure exits. Nothing is killed.
    """
    import torch

    names = gpu_names()
    assert_gpu_free(live_gpu_commands())
    index = select_4080(names)
    try:
        torch.cuda.set_per_process_memory_fraction(MEMORY_FRACTION, index)
        torch.cuda.set_device(index)
    except Exception as exc:
        raise RecipeError(f"cannot reserve {MEMORY_FRACTION} of the card: {exc}") from exc
    return index


def redact(text: str) -> str:
    redacted = text
    for name in (KEY_ENV, "agx_cool_test_api_key", "AGX_COOL_API_KEY"):
        secret = os.environ.get(name)
        if secret:
            redacted = redacted.replace(secret, "[redacted]")
    return redacted


def scrubbed_env() -> dict[str, str]:
    env = dict(os.environ)
    for name in (KEY_ENV, "agx_cool_test_api_key", "AGX_COOL_API_KEY"):
        env.pop(name, None)
    return env
