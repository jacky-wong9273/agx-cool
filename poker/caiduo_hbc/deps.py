"""Install and re-check numpy and a CUDA torch in the active conda env.

``train.sbatch`` sources ``deps.sh`` after ``conda activate base``. This is
the poker form of ``tank/v10/deps.py`` (PR #218, head
``486e22fa6ca09f76c5bf4f24d4073483a1eea04e``). Node and quickjs are not
installed. Numpy and torch are separate pip commands: the cu124 index does
not carry numpy.

A missing torch, a CPU wheel, or a build older than 2.2 is replaced with the
cu124 wheel. A CUDA build that is new enough and simply has no visible device
is left in place: another wheel will not create a GPU. The re-check still
exits if ``import torch`` fails or ``torch.cuda.is_available()`` is false.
"""

from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys

TORCH_INDEX = "https://download.pytorch.org/whl/cu124"
NUMPY_SPEC = "numpy>=1.26,<3"
CUDA_STILL_MISSING = "CUDA torch still cannot be imported after install."

_FACTS = r"""
import json
facts = {}
try:
    import numpy
    facts["numpy"] = {"installed": True, "version": numpy.__version__}
except Exception as exc:
    facts["numpy"] = {"installed": False, "version": None, "error": "%s: %s" % (type(exc).__name__, exc)}
try:
    import torch
    available = False
    gpu = ""
    error = ""
    try:
        available = bool(torch.cuda.is_available())
        if available:
            gpu = str(torch.cuda.get_device_name(0))
    except Exception as exc:
        available = False
        error = "%s: %s" % (type(exc).__name__, exc)
    facts["torch"] = {
        "installed": True,
        "version": torch.__version__,
        "cuda": getattr(torch.version, "cuda", None),
        "available": available,
        "gpu": gpu,
        "error": error,
    }
except Exception as exc:
    facts["torch"] = {
        "installed": False,
        "version": None,
        "cuda": None,
        "available": False,
        "gpu": "",
        "error": "%s: %s" % (type(exc).__name__, exc),
    }
print(json.dumps(facts))
"""


def _version_parts(version: str | None) -> tuple[int, ...] | None:
    if not version:
        return None
    parts: list[int] = []
    for piece in str(version).split("+", 1)[0].split(".")[:3]:
        digits = ""
        for ch in piece:
            if ch.isdigit():
                digits += ch
            else:
                break
        if digits == "":
            break
        parts.append(int(digits))
    return tuple(parts) if parts else None


def _version_at_least(version: str | None, major: int, minor: int) -> bool:
    parts = _version_parts(version)
    if not parts:
        return False
    got = (parts[0], parts[1] if len(parts) > 1 else 0)
    return got >= (major, minor)


def _version_below_major(version: str | None, major: int) -> bool:
    parts = _version_parts(version)
    return bool(parts) and parts[0] < major


def judge_numpy(facts: dict) -> dict:
    version = facts.get("version")
    ok = bool(facts.get("installed")) and _version_at_least(version, 1, 26) and _version_below_major(version, 3)
    if ok:
        why = ""
    elif not facts.get("installed"):
        why = f"numpy is not installed ({facts.get('error')})"
    else:
        why = f"numpy {version} is not >=1.26,<3"
    return {"ok": ok, "version": version, "why": why}


def judge_torch(facts: dict) -> dict:
    version = facts.get("version")
    cuda = facts.get("cuda") or None
    cuda_build = bool(cuda)
    available = bool(facts.get("available"))
    version_ok = _version_at_least(version, 2, 2)
    imported = bool(facts.get("installed"))
    ok = imported and cuda_build and available and version_ok
    if ok:
        why = ""
    elif not imported:
        why = f"torch is not installed ({facts.get('error')})"
    elif not cuda_build:
        why = f"torch {version} is not a CUDA build"
    elif not version_ok:
        why = f"torch {version} is older than 2.2"
    else:
        why = f"torch {version} is a CUDA build but CUDA is not available"
    return {
        "ok": ok,
        "imported": imported,
        "version": version,
        "cuda_build": cuda_build,
        "cuda": cuda,
        "version_ok": version_ok,
        "available": available,
        "gpu": facts.get("gpu") or "",
        "why": why,
    }


def pip_commands(python: str, status: dict) -> list[list[str]]:
    """Pip commands for packages that are missing or the wrong build.

    Torch is its own command with ``--index-url`` pointed at the cu124 wheels.
    A CUDA build that is new enough and simply has no visible device is left
    as it is.
    """
    cmds: list[list[str]] = []
    if not status["numpy"]["ok"]:
        cmds.append([python, "-m", "pip", "install", NUMPY_SPEC])
    torch = status["torch"]
    if not torch["ok"]:
        device_only = (
            torch.get("imported")
            and torch.get("cuda_build")
            and torch.get("version_ok")
            and not torch.get("available")
        )
        if not device_only:
            cmd = [python, "-m", "pip", "install", "--upgrade"]
            if torch.get("imported"):
                cmd.append("--force-reinstall")
            cmd.extend(["torch", "--index-url", TORCH_INDEX])
            cmds.append(cmd)
    return cmds


def failure_text(status: dict) -> str:
    lines = ["dependency check failed:"]
    numpy = status["numpy"]
    if not numpy["ok"]:
        lines.append(f"- {numpy['why']}")
    torch = status["torch"]
    if not torch["ok"]:
        lines.append(f"- {torch['why']}")
        lines.append(CUDA_STILL_MISSING)
        lines.append(
            "  torch={version} cuda_build={cuda} cuda_available={available} gpu={gpu}".format(
                version=torch.get("version"),
                cuda=torch.get("cuda"),
                available=torch.get("available"),
                gpu=torch.get("gpu") or "",
            )
        )
    return "\n".join(lines)


def success_line(status: dict) -> str:
    torch = status["torch"]
    return (
        "deps ok:"
        f" numpy {status['numpy'].get('version')}"
        f" torch {torch.get('version')}"
        f" cuda {torch.get('cuda')}"
        f" cuda_available {torch.get('available')}"
        f" gpu {torch.get('gpu')}"
    )


def read_facts() -> dict:
    """Import numpy and torch in a fresh interpreter."""
    try:
        proc = subprocess.run(
            [sys.executable, "-c", _FACTS],
            capture_output=True,
            text=True,
            timeout=120,
        )
    except subprocess.TimeoutExpired as exc:
        raise SystemExit("reading the active Python environment timed out") from exc
    lines = [line for line in (proc.stdout or "").splitlines() if line.strip()]
    if proc.returncode != 0 or not lines:
        detail = (proc.stderr or proc.stdout or "").strip()
        raise SystemExit(
            f"could not read the active Python environment (exit {proc.returncode}):\n{detail}"
        )
    try:
        facts = json.loads(lines[-1])
    except ValueError as exc:
        raise SystemExit(f"could not read the active Python environment: {exc}") from exc
    for name in ("numpy", "torch"):
        if name not in facts or not isinstance(facts[name], dict):
            raise SystemExit(f"could not read the active Python environment: missing {name}")
    return facts


def python_status() -> dict:
    facts = read_facts()
    return {"numpy": judge_numpy(facts["numpy"]), "torch": judge_torch(facts["torch"])}


def run_job(status_fn, run, python: str) -> dict:
    """Install what ``status_fn`` reports as missing, then re-check in a new read."""
    before = status_fn()
    for cmd in pip_commands(python, before):
        print("installing " + shlex.join(cmd), flush=True)
        run(cmd)
    print("re-checking torch, cuda, numpy", flush=True)
    status = status_fn()
    problems = [name for name in ("numpy", "torch") if not status[name]["ok"]]
    if problems:
        raise SystemExit(failure_text(status))
    print(success_line(status), flush=True)
    return status


def main(argv: list[str] | None = None) -> None:
    argparse.ArgumentParser(description="Install poker HBC training dependencies into the active conda env.").parse_args(argv)
    run_job(python_status, subprocess.check_call, sys.executable)


if __name__ == "__main__":
    main()
