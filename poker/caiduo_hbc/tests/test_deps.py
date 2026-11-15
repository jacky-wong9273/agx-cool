"""Deps decisions without a GPU and without pip."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout

from poker.caiduo_hbc import deps


def _good() -> dict:
    return {
        "numpy": {"ok": True, "version": "1.26.4", "why": ""},
        "torch": {
            "ok": True,
            "imported": True,
            "version": "2.6.0+cu124",
            "cuda_build": True,
            "cuda": "12.4",
            "version_ok": True,
            "available": True,
            "gpu": "NVIDIA GeForce RTX 4080",
            "why": "",
        },
    }


def _refuse(*_args, **_kwargs):
    raise AssertionError("pip must not run")


class DepsTests(unittest.TestCase):
    def test_cpu_wheel_and_missing_torch_ask_for_cu124(self) -> None:
        self.assertEqual(deps.TORCH_INDEX, "https://download.pytorch.org/whl/cu124")
        cpu = deps.judge_torch(
            {"installed": True, "version": "2.6.0+cpu", "cuda": None, "available": False, "gpu": ""}
        )
        self.assertFalse(cpu["ok"])
        self.assertTrue(cpu["imported"])
        self.assertFalse(cpu["cuda_build"])
        self.assertIn("not a CUDA build", cpu["why"])
        missing = deps.judge_torch(
            {
                "installed": False,
                "version": None,
                "cuda": None,
                "available": False,
                "gpu": "",
                "error": "ModuleNotFoundError: No module named 'torch'",
            }
        )
        self.assertIn("No module named 'torch'", missing["why"])
        status = _good()
        status["numpy"] = deps.judge_numpy({"installed": False, "version": None, "error": "missing"})
        status["torch"] = cpu
        cmds = deps.pip_commands("python3", status)
        self.assertEqual(cmds[0][-1], deps.NUMPY_SPEC)
        self.assertNotIn(deps.TORCH_INDEX, cmds[0])
        self.assertIn("--force-reinstall", cmds[1])
        self.assertEqual(cmds[1][cmds[1].index("--index-url") + 1], deps.TORCH_INDEX)
        gone = _good()
        gone["torch"] = missing
        torch_cmd = deps.pip_commands("python3", gone)[0]
        self.assertEqual(
            torch_cmd,
            ["python3", "-m", "pip", "install", "--upgrade", "torch", "--index-url", deps.TORCH_INDEX],
        )

    def test_a_visible_cuda_build_is_left_alone(self) -> None:
        self.assertTrue(
            deps.judge_torch(
                {
                    "installed": True,
                    "version": "2.6.0+cu124",
                    "cuda": "12.4",
                    "available": True,
                    "gpu": "RTX 4080",
                }
            )["ok"]
        )
        self.assertTrue(deps.judge_numpy({"installed": True, "version": "2.2.0"})["ok"])
        self.assertFalse(deps.judge_numpy({"installed": True, "version": "1.25.2"})["ok"])
        blind = _good()
        blind["torch"] = deps.judge_torch(
            {"installed": True, "version": "2.6.0+cu124", "cuda": "12.4", "available": False, "gpu": ""}
        )
        self.assertEqual(deps.pip_commands("python3", blind), [])

    def test_recheck_exits_when_torch_is_still_missing(self) -> None:
        missing = _good()
        missing["torch"] = deps.judge_torch(
            {
                "installed": False,
                "version": None,
                "cuda": None,
                "available": False,
                "gpu": "",
                "error": "ModuleNotFoundError: No module named 'torch'",
            }
        )
        calls = []
        out = io.StringIO()
        with redirect_stdout(out):
            with self.assertRaises(SystemExit) as raised:
                deps.run_job(lambda: missing, calls.append, "python3")
        self.assertIn(deps.CUDA_STILL_MISSING, str(raised.exception.code))
        self.assertIn("No module named 'torch'", str(raised.exception.code))
        self.assertEqual(len(calls), 1)
        self.assertIn(deps.TORCH_INDEX, calls[0])
        text = out.getvalue()
        self.assertLess(text.index("installing "), text.index("re-checking torch, cuda, numpy"))

    def test_a_cuda_build_with_no_device_is_not_reinstalled(self) -> None:
        blind = _good()
        blind["torch"] = deps.judge_torch(
            {"installed": True, "version": "2.6.0+cu124", "cuda": "12.4", "available": False, "gpu": ""}
        )
        out = io.StringIO()
        with redirect_stdout(out):
            with self.assertRaises(SystemExit) as raised:
                deps.run_job(lambda: blind, _refuse, "python3")
        code = str(raised.exception.code)
        self.assertIn(deps.CUDA_STILL_MISSING, code)
        self.assertIn("cuda_available=False", code)
        self.assertNotIn("installing ", out.getvalue())

    def test_a_good_stack_does_not_install(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            deps.run_job(lambda: _good(), _refuse, "python3")
        text = out.getvalue()
        self.assertIn("re-checking torch, cuda, numpy", text)
        self.assertIn("cuda_available True", text)
        self.assertNotIn("installing ", text)
