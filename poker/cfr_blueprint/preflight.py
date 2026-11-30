"""4080 isolation. No hostname check. Nothing is killed."""

from __future__ import annotations

import subprocess
from pathlib import Path

from poker.cfr_blueprint.engine import repo_root
from poker.cfr_blueprint.locked import FORBIDDEN_GPU, MEMORY_FRACTION


def assert_run_dir(path: Path) -> Path:
    resolved = path.expanduser().resolve()
    root = repo_root().resolve()
    if resolved == root or root in resolved.parents:
        raise SystemExit(f"run dir must be outside the git checkout: {resolved}")
    if "tank" in resolved.parts:
        raise SystemExit(f"run dir must not be under tank/: {resolved}")
    parts = resolved.parts
    for index in range(len(parts) - 2):
        if parts[index : index + 3] == ("poker", "v10", "runs"):
            raise SystemExit(f"run dir must not be under poker/v10/runs/: {resolved}")
    return resolved


def _smi(args: list[str]) -> str:
    try:
        return subprocess.check_output(["nvidia-smi", *args], text=True, stderr=subprocess.STDOUT)
    except FileNotFoundError as exc:
        raise SystemExit("nvidia-smi is not available") from exc
    except subprocess.CalledProcessError as exc:
        detail = (exc.output or "").strip().splitlines()
        tail = detail[-1] if detail else "nvidia-smi failed"
        raise SystemExit(tail) from exc


def live_commands() -> list[str]:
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


def assert_gpu_free(commands: list[str]) -> None:
    for command in commands:
        for needle in FORBIDDEN_GPU:
            if needle in command:
                raise SystemExit(
                    "nvidia-smi shows a process command containing "
                    f"{needle!r}. Exiting without killing it."
                )


def reserve_cuda() -> int:
    import torch

    names = [line.strip() for line in _smi(["--query-gpu=name", "--format=csv,noheader"]).splitlines() if line.strip()]
    assert_gpu_free(live_commands())
    indexes = [index for index, name in enumerate(names) if "4080" in name]
    if len(indexes) != 1:
        raise SystemExit(f"expected one GPU whose name contains 4080; nvidia-smi reports {names!r}")
    index = indexes[0]
    try:
        torch.cuda.set_per_process_memory_fraction(MEMORY_FRACTION, index)
        torch.cuda.set_device(index)
    except Exception as exc:
        raise SystemExit(f"cannot reserve {MEMORY_FRACTION} of the card: {exc}") from exc
    if not torch.cuda.is_available():
        raise SystemExit("torch.cuda.is_available() is false after selecting the 4080")
    return index
