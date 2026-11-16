"""Install and re-check the training dependencies in the active conda env.

``probe.sbatch`` and ``train.sbatch`` source ``deps.sh``, which runs::

    python3 -m tank.v10.deps --path-file runs/deps.path

numpy, quickjs==1.19.4 and a CUDA torch are installed with pip only when the
active interpreter is missing them or has the wrong build. Torch comes from
the cu124 wheel index, on its own pip command, because that index does not
carry numpy or quickjs. Node 20.20.2 is unpacked under the home directory
when ``node`` is missing or older than 20. A new interpreter then imports
torch, numpy and quickjs and checks that CUDA is available.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import shlex
import subprocess
import sys
import tarfile
import urllib.request
from pathlib import Path

TORCH_INDEX = "https://download.pytorch.org/whl/cu124"
NUMPY_SPEC = "numpy>=1.26,<3"
QUICKJS_VERSION = "1.19.4"
NODE_VERSION = "20.20.2"
NODE_DIST = f"node-v{NODE_VERSION}-linux-x64"
NODE_URL = f"https://nodejs.org/dist/v{NODE_VERSION}/{NODE_DIST}.tar.xz"
NODE_SHA256 = "df770b2a6f130ed8627c9782c988fda9669fa23898329a61a871e32f965e007d"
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
    import quickjs
    version = getattr(quickjs, "__version__", None)
    try:
        from importlib.metadata import version as pkg_version
        version = pkg_version("quickjs")
    except Exception:
        pass
    facts["quickjs"] = {"installed": True, "version": version}
except Exception as exc:
    facts["quickjs"] = {"installed": False, "version": None, "error": "%s: %s" % (type(exc).__name__, exc)}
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


def judge_quickjs(facts: dict) -> dict:
    version = facts.get("version")
    ok = bool(facts.get("installed")) and version == QUICKJS_VERSION
    if ok:
        why = ""
    elif not facts.get("installed"):
        why = f"quickjs is not installed ({facts.get('error')})"
    else:
        why = f"quickjs {version} is not {QUICKJS_VERSION}"
    return {"ok": ok, "version": version, "why": why}


def judge_torch(facts: dict) -> dict:
    version = facts.get("version")
    cuda = facts.get("cuda") or None
    cuda_build = bool(cuda)
    available = bool(facts.get("available"))
    version_ok = _version_at_least(version, 2, 3)
    imported = bool(facts.get("installed"))
    ok = imported and cuda_build and available and version_ok
    if ok:
        why = ""
    elif not imported:
        why = f"torch is not installed ({facts.get('error')})"
    elif not cuda_build:
        why = f"torch {version} is not a CUDA build"
    elif not version_ok:
        why = f"torch {version} is older than 2.3"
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
    numpy and quickjs stay on a separate command so pip still finds them.
    A CUDA build that is new enough and simply has no visible device is left
    as it is: another wheel will not create a GPU.
    """
    cmds: list[list[str]] = []
    if not status["numpy"]["ok"]:
        cmds.append([python, "-m", "pip", "install", NUMPY_SPEC])
    if not status["quickjs"]["ok"]:
        cmds.append([python, "-m", "pip", "install", f"quickjs=={QUICKJS_VERSION}"])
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
    for name in ("numpy", "quickjs", "node"):
        item = status[name]
        if not item["ok"]:
            lines.append(f"- {item['why']}")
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
        f" quickjs {status['quickjs'].get('version')}"
        f" torch {torch.get('version')}"
        f" cuda {torch.get('cuda')}"
        f" cuda_available {torch.get('available')}"
        f" gpu {torch.get('gpu')}"
        f" node {status['node'].get('version')}"
    )


def read_facts() -> dict:
    """Import numpy, quickjs and torch in a fresh interpreter."""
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
    for name in ("numpy", "quickjs", "torch"):
        if name not in facts or not isinstance(facts[name], dict):
            raise SystemExit(f"could not read the active Python environment: missing {name}")
    return facts


def python_status() -> dict:
    facts = read_facts()
    return {
        "numpy": judge_numpy(facts["numpy"]),
        "quickjs": judge_quickjs(facts["quickjs"]),
        "torch": judge_torch(facts["torch"]),
    }


def node_report(extra_bin: str | None = None) -> dict:
    env = os.environ.copy()
    if extra_bin:
        env["PATH"] = extra_bin + os.pathsep + env.get("PATH", "")
    try:
        proc = subprocess.run(
            ["node", "--version"],
            capture_output=True,
            text=True,
            env=env,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"ok": False, "version": None, "why": f"node is not installed ({exc})"}
    version = (proc.stdout or "").strip() or (proc.stderr or "").strip()
    text = version[1:] if version.startswith("v") else version
    if proc.returncode == 0 and _version_at_least(text, 20, 0):
        return {"ok": True, "version": version, "why": ""}
    if version and _version_parts(text) is not None:
        why = f"node {version} is older than 20"
    elif version:
        why = f"node --version failed ({proc.returncode}): {version}"
    else:
        why = "node is not installed"
    return {"ok": False, "version": version or None, "why": why}


def _node_binary_ok(binary: Path) -> bool:
    if not binary.is_file():
        return False
    try:
        proc = subprocess.run(
            [str(binary), "--version"],
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    version = (proc.stdout or "").strip()
    text = version[1:] if version.startswith("v") else version
    return proc.returncode == 0 and _version_at_least(text, 20, 0)


def _extract(archive: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive, "r:xz") as tar:
        for member in tar.getmembers():
            if member.name.startswith("/") or ".." in Path(member.name).parts:
                raise SystemExit(f"node tarball member is refused: {member.name}")
        kwargs = {}
        if "filter" in tar.extractall.__code__.co_varnames:
            kwargs["filter"] = "data"
        tar.extractall(dest, **kwargs)


def fetch_url(url: str) -> bytes:
    try:
        with urllib.request.urlopen(url, timeout=180) as resp:
            return resp.read()
    except OSError as exc:
        raise SystemExit(f"could not download {url}: {exc}") from exc


def default_node_root() -> Path:
    return Path.home() / ".local" / "share" / "agx-tank-v10"


def install_node(root: Path, *, fetch, machine: str) -> Path:
    """Return the bin directory of a Node 20+ install under ``root``.

    A prefix that already runs as Node 20 or newer is reused. Otherwise the
    pinned linux-x86_64 tarball is downloaded, checked, and unpacked.
    """
    if machine != "x86_64":
        raise SystemExit(
            f"node is missing or older than 20, and the pinned Node {NODE_VERSION} "
            f"tarball is linux-x86_64 (this host is {machine}). "
            "Install Node 20 or newer on PATH and resubmit."
        )
    node = root / NODE_DIST / "bin" / "node"
    if _node_binary_ok(node):
        print(f"node {NODE_VERSION} already installed at {node}", flush=True)
        return node.parent
    data = fetch(NODE_URL)
    digest = hashlib.sha256(data).hexdigest()
    if digest != NODE_SHA256:
        raise SystemExit(
            f"node tarball sha256 {digest} does not match the pinned {NODE_VERSION} checksum {NODE_SHA256}"
        )
    print(f"installing node {NODE_VERSION} from {NODE_URL}", flush=True)
    root.mkdir(parents=True, exist_ok=True)
    archive = root / f"{NODE_DIST}.tar.xz"
    archive.write_bytes(data)
    try:
        _extract(archive, root)
    except (tarfile.TarError, OSError) as exc:
        raise SystemExit(
            f"could not unpack {archive.name} ({exc}). Install Node 20 or newer on PATH and resubmit."
        ) from exc
    if not _node_binary_ok(node):
        raise SystemExit(
            f"node {NODE_VERSION} unpacked, but {node} is not Node 20 or newer. "
            "Install Node 20 or newer on PATH and resubmit."
        )
    return node.parent


def _write_path(path: Path, bin_dir: str) -> None:
    if not bin_dir or any(ch in bin_dir for ch in "\"'\n\r\t "):
        raise SystemExit(f"node bin path cannot be exported: {bin_dir!r}")
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(f'export PATH="{bin_dir}:${{PATH:-}}"\n')
    os.replace(tmp, path)


def run_job(status_fn, run, node_installer, path_file: Path | None, python: str) -> dict:
    """Install what ``status_fn`` reports as missing, then re-check in a new read.

    ``status_fn(extra_bin)`` returns numpy, quickjs, torch and node.
    ``node_installer()`` returns the bin directory added to PATH for the re-check
    and, on success, written to ``path_file`` for the calling shell.
    """
    before = status_fn(None)
    cmds = pip_commands(python, before)
    extra = None
    for cmd in cmds:
        print("installing " + shlex.join(cmd), flush=True)
        run(cmd)
    if not before["node"]["ok"]:
        extra = node_installer()
    print("re-checking torch, cuda, numpy, quickjs, node", flush=True)
    status = status_fn(str(extra) if extra is not None else None)
    problems = [name for name in ("numpy", "quickjs", "torch", "node") if not status[name]["ok"]]
    if not problems and path_file is not None:
        if extra is not None:
            _write_path(path_file, str(extra))
        elif path_file.exists():
            path_file.unlink()
    if problems:
        raise SystemExit(failure_text(status))
    print(success_line(status), flush=True)
    return status


def _live_status(extra_bin: str | None) -> dict:
    report = python_status()
    report["node"] = node_report(extra_bin)
    return report


def _install_default_node() -> Path:
    return install_node(default_node_root(), fetch=fetch_url, machine=platform.machine())


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Install tank v10 training dependencies into the active conda env.")
    parser.add_argument("--path-file", default="runs/deps.path")
    args = parser.parse_args(argv)
    run_job(_live_status, subprocess.check_call, _install_default_node, Path(args.path_file), sys.executable)


if __name__ == "__main__":
    main()
