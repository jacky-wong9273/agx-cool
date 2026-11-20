"""Bench host identity. No GPU and no Slurm.

The cases are ``docs/tank/traces/v10_bench_host_2026-11-20/bench_host.json``.
A resume on another RTX 4080 SUPER keeps that file. A different GPU model does not.
"""

import json
import os
import tempfile
import unittest
from unittest import mock

import torch

from tank.sim import stamp
from tank.v10 import export, guard, preflight
from tank.v10.spec import AGENT_JS, HERE, REPO
from tank.v10.train import load_config

TRACE = os.path.join(REPO, "docs/tank/traces/v10_bench_host_2026-11-20/bench_host.json")
AGENT = "a" * 64
SIM = "b" * 64
SUPER = "NVIDIA GeForce RTX 4080 SUPER"


def _trace() -> dict:
    with open(TRACE) as f:
        return json.load(f)


class BenchHost(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = load_config(os.path.join(HERE, "config.json"))
        cls.trace = _trace()

    def _check(self, case: dict) -> tuple[dict, bytes]:
        doc = {
            "kind": case.get("kind", "tank v10 host benchmark"),
            "quick": case.get("quick", False),
            "host": case["bench_host"],
            "agent_js_sha256": case.get("agent_js_sha256", AGENT),
            "sim_sha256": case.get("sim_sha256", SIM),
            "critic": self.cfg["critic"],
            "iteration": {"decisions_per_s": 1000.0},
        }
        raw = (json.dumps(doc) + "\n").encode()
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "bench.json")
            ckpt = os.path.join(tmp, "main1", "ckpt.pt")
            os.makedirs(os.path.dirname(ckpt))
            with open(ckpt, "wb") as f:
                f.write(b"checkpoint-bytes")
            with open(path, "wb") as f:
                f.write(raw)

            def sha(p):
                return AGENT if p == AGENT_JS else "bench-sha"

            with mock.patch.object(preflight, "host_info", return_value=case["here"]), \
                 mock.patch.object(guard, "file_sha", side_effect=sha), \
                 mock.patch.object(stamp, "engine_sha", return_value=SIM):  # fmt: skip
                out = preflight.check_bench(self.cfg, path, torch.device("cpu"))
            with open(path, "rb") as f:
                self.assertEqual(f.read(), raw, case["id"])
            with open(ckpt, "rb") as f:
                self.assertEqual(f.read(), b"checkpoint-bytes", case["id"])
        return out, raw

    def test_recorded_cases(self):
        seen = set()
        for case in self.trace["cases"]:
            with self.subTest(case=case["id"]):
                self.assertNotIn(case["id"], seen)
                seen.add(case["id"])
                out, _ = self._check(case)
                text = " ".join(out["problems"])
                self.assertEqual(out["passed"], case["passed"], text)
                cmp = out["host_compare"]
                self.assertEqual(cmp["equivalent_rtx_4080_super"], case["equivalent_rtx_4080_super"])
                self.assertEqual(cmp["same_hostname"], case["same_hostname"])
                self.assertEqual(cmp["bench_hostname"], case["bench_host"].get("hostname"))
                self.assertEqual(cmp["hostname"], case["here"].get("hostname"))
                self.assertEqual(cmp["gpu"], case["here"].get("gpu"))
                for part in case.get("problem_substrings", []):
                    self.assertIn(part, text)
                for part in case.get("problem_absent", []):
                    self.assertNotIn(part, text)
                if "notes_exact" in case:
                    self.assertEqual(out["notes"], case["notes_exact"])
                if "estimate_label" in case:
                    self.assertEqual(out["estimate"]["label"], case["estimate_label"])
        self.assertEqual(seen, {c["id"] for c in self.trace["cases"]})

    def test_model_names(self):
        for row in self.trace["model_names"]:
            with self.subTest(name=row["name"]):
                self.assertEqual(preflight.is_rtx_4080_super(row["name"]), row["super"])
        self.assertTrue(preflight.same_rtx_4080_super(
            {"hostname": "gpu-4080-401", "cpus": 16, "gpu": SUPER},
            {"hostname": "ignored", "cpus": 16, "gpu": SUPER}))
        self.assertFalse(preflight.same_rtx_4080_super(
            {"hostname": "gpu-4080-401", "cpus": 16, "gpu": SUPER},
            {"hostname": "gpu-4080-403", "cpus": 16, "gpu": "NVIDIA GeForce RTX 4080"}))

    def test_a_missing_bench_is_still_refused(self):
        out = preflight.check_bench(self.cfg, None, torch.device("cpu"))
        self.assertFalse(out["passed"])
        self.assertIn("no bench.json", out["problems"][0])
        missing = os.path.join(tempfile.gettempdir(), "v10-bench-host-missing.json")
        self.assertFalse(os.path.exists(missing))
        out = preflight.check_bench(self.cfg, missing, torch.device("cpu"))
        self.assertFalse(out["passed"])
        self.assertIn("no bench.json", out["problems"][0])

    def test_writing_preflight_leaves_the_checkpoint(self):
        with tempfile.TemporaryDirectory() as tmp:
            ckpt = os.path.join(tmp, "ckpt.pt")
            with open(ckpt, "wb") as f:
                f.write(b"checkpoint-bytes")
            preflight._write(self.cfg, tmp, torch.device("cpu"), {"config": {"passed": True, "problems": []}}, {})
            with open(ckpt, "rb") as f:
                self.assertEqual(f.read(), b"checkpoint-bytes")
            self.assertTrue(os.path.isfile(os.path.join(tmp, guard.PREFLIGHT)))

    def test_admit_still_requires_the_preflight_hostname(self):
        self.assertEqual(guard.check_config(self.cfg), [])
        with tempfile.TemporaryDirectory() as tmp:
            pf = {
                "passed": True, "stage": "main", "problems": [], "waived": {},
                "hashes": guard.hashes(self.cfg),
                "host": {"hostname": "gpu-4080-403", "device": "cpu"},
            }
            with open(os.path.join(tmp, guard.PREFLIGHT), "w") as f:
                json.dump(pf, f)
            with mock.patch.object(guard, "hostname", return_value="gpu-4080-403"):
                admitted = guard.admit(self.cfg, tmp, "cpu")
            self.assertEqual(admitted["stage"], "main")
            pf["host"]["hostname"] = "gpu-4080-401"
            with open(os.path.join(tmp, guard.PREFLIGHT), "w") as f:
                json.dump(pf, f)
            with mock.patch.object(guard, "hostname", return_value="gpu-4080-403"):
                with self.assertRaisesRegex(guard.Refused, "gpu-4080-401"):
                    guard.admit(self.cfg, tmp, "cpu")

    def test_seat_bars_and_sbatch_header_stay(self):
        lim = self.trace["limits_unchanged"]
        self.assertEqual(export.LIMITS["seat_cpu_s"], lim["seat_cpu_s"])
        self.assertEqual(export.LIMITS["call_ms"], lim["call_ms"])
        self.assertEqual(export.LIMITS["init_s"], lim["init_s"])
        self.assertEqual(export.FACTOR, lim["planning_factor"])
        self.assertEqual(export.CALLS, lim["calls_assumed"])
        self.assertEqual(lim["seat_cpu_s"], 5.0)
        self.assertEqual(lim["call_ms"], 50.0)
        self.assertEqual(lim["init_s"], 1.0)
        locked = self.trace["sbatch_locked"]
        for name, line in locked["partition_lines"].items():
            with open(os.path.join(HERE, name), newline="") as f:
                text = f.read().splitlines()
            self.assertIn(line, text, name)
            conda = [i for i, row in enumerate(text) if row == locked["conda"][0]]
            self.assertEqual(len(conda), 1, name)
            self.assertEqual(text[conda[0] + 1], locked["conda"][1])


if __name__ == "__main__":
    unittest.main()
