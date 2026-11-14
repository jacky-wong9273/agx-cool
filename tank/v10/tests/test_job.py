"""The sbatch helpers and the locked header. No GPU and no Slurm."""

import contextlib
import io
import json
import os
import stat
import tempfile
import unittest
from pathlib import Path

from tank.v10 import deps, guard, job


def logical_lines(text: str) -> list[str]:
    """Shell lines with continuations joined and comments dropped."""
    out, buf = [], ""
    for raw in text.splitlines():
        if raw.lstrip().startswith("#"):
            continue
        piece = raw.split("#", 1)[0].strip()
        if not piece:
            continue
        buf = f"{buf} {piece}".strip() if buf else piece
        if buf.endswith("\\"):
            buf = buf[:-1].rstrip()
            continue
        out.append(buf)
        buf = ""
    if buf:
        out.append(buf)
    return out


def python_modules(text: str) -> list[str]:
    return [line for line in logical_lines(text) if line.startswith("python3 -m ")]


def bench(rows, **extra) -> dict:
    doc = {
        "kind": "tank v10 host benchmark",
        "quick": False,
        "rollout": [{"processes": p, "decisions_per_s": rate} for p, rate in rows],
    }
    doc.update(extra)
    return doc


class Workers(unittest.TestCase):
    def test_the_best_rate_is_chosen_and_a_tie_takes_fewer_processes(self):
        picked = job.choose_workers(bench([(1, 100), (2, 500.0), (4, 500), (8, 900)]), 4)
        self.assertEqual(picked["workers"], 2)
        self.assertEqual(picked["decisions_per_s"], 500.0)
        self.assertEqual([row["processes"] for row in picked["considered"]], [1, 2, 4])

    def test_the_allocation_limits_the_count(self):
        report = bench([(1, 100), (2, 250), (4, 400), (8, 900), (16, 2000), (0, 99999)])
        picked = job.choose_workers(report, 4)
        self.assertEqual(picked["workers"], 4)
        self.assertEqual(picked["cap"], 4)
        self.assertEqual([row["processes"] for row in picked["considered"]], [1, 2, 4])
        with self.assertRaises(job.JobError):
            job.choose_workers(report, 0)
        with self.assertRaises(job.JobError):
            job.choose_workers(bench([(8, 2000), (16, 3000)]), 4)

    def test_a_bench_that_is_quick_or_empty_is_refused(self):
        with self.assertRaises(job.JobError):
            job.choose_workers(bench([(4, 10)], quick=True), 4)
        with self.assertRaises(job.JobError):
            job.choose_workers({"kind": "tank v10 host benchmark", "rollout": []}, 4)
        with self.assertRaises(job.JobError):
            job.choose_workers({"kind": "other", "rollout": [{"processes": 4, "decisions_per_s": 10}]}, 4)

    def test_apply_workers_copies_a_run_local_config_and_leaves_the_shipped_file(self):
        src = os.path.join(job.HERE, "config.probe.json")
        with open(src, "rb") as f:
            before = f.read()
        with tempfile.TemporaryDirectory() as tmp:
            bench_path = os.path.join(tmp, "bench.json")
            out = os.path.join(tmp, "probe1", "config.json")
            with open(bench_path, "w") as f:
                json.dump(bench([(1, 50), (4, 100), (8, 900), (12, 250)], iteration={"learner_share": 0.8}, critic={"channels": 8}), f)
            note = job.apply_workers(bench_path, src, out, 4)
            with open(out) as f:
                written = json.load(f)
            with open(src) as f:
                shipped = json.load(f)
            self.assertEqual(shipped["rollout"]["workers"], 12)
            self.assertEqual(written["rollout"]["workers"], 4)
            self.assertEqual(written["stage"], "probe")
            self.assertEqual(written["run"]["max_decisions"], 50_000_000)
            self.assertEqual(written["run"]["max_hours"], 6)
            self.assertEqual(written["critic"], shipped["critic"])
            self.assertEqual(guard.check_config(written), [])
            self.assertEqual(note["workers_in_shipped_config"], shipped["rollout"]["workers"])
            self.assertIn("critic_note", note)
            with open(note["workers_file"]) as f:
                stored = json.load(f)
            self.assertEqual(stored["workers"], 4)
            self.assertEqual(stored["bench_sha256"], note["bench_sha256"])
        with open(src, "rb") as f:
            self.assertEqual(f.read(), before)

    def test_apply_workers_refuses_a_path_inside_the_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            bench_path = os.path.join(tmp, "bench.json")
            with open(bench_path, "w") as f:
                json.dump(bench([(4, 10)]), f)
            target = os.path.join(job.HERE, "config.json")
            with open(target, "rb") as f:
                before = f.read()
            with self.assertRaises(job.JobError):
                job.apply_workers(bench_path, os.path.join(job.HERE, "config.json"), target, 4)
            with open(target, "rb") as f:
                self.assertEqual(f.read(), before)

    def test_a_gate_must_be_present_and_passed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "gate.json")
            with open(path, "w") as f:
                json.dump({"gate": {"name": "stage1_learning", "passed": True}}, f)
            self.assertTrue(job.require_gate(path, "stage1_learning")["passed"])
            with open(path, "w") as f:
                json.dump({"gate": {"name": "stage1_learning", "passed": False, "note": "place 2.4"}}, f)
            with self.assertRaisesRegex(job.JobError, "did not pass"):
                job.require_gate(path, "stage1_learning")
            with open(path, "w") as f:
                json.dump({"gate": {"name": "stage1_capacity", "passed": True}}, f)
            with self.assertRaisesRegex(job.JobError, "expected stage1_learning"):
                job.require_gate(path, "stage1_learning")
            with self.assertRaisesRegex(job.JobError, "missing"):
                job.require_gate(os.path.join(tmp, "absent.json"), "stage1_capacity")

    def test_the_cli_stops_when_the_gate_failed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "gate.json")
            with open(path, "w") as f:
                json.dump({"gate": {"name": "stage1_capacity", "passed": False}}, f)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit) as raised:
                    job.main(["require-gate", "--file", path, "--name", "stage1_capacity"])
            self.assertEqual(raised.exception.code, 1)
            self.assertIn("stage1_capacity", err.getvalue())


class Sbatch(unittest.TestCase):
    def text(self, name: str) -> str:
        path = os.path.join(job.HERE, name)
        self.assertTrue(os.path.isfile(path), name)
        self.assertFalse(os.path.islink(path), name)
        self.assertFalse(stat.S_ISLNK(os.lstat(path).st_mode))
        with open(path, newline="") as f:
            text = f.read()
        self.assertNotIn("\r", text, name)
        self.assertTrue(text.startswith("#!/bin/bash\n"), name)
        return text

    def test_sbatch_files_are_real_files_in_the_locked_shape(self):
        limits = {"probe.sbatch": "10:00:00", "train.sbatch": "48:00:00"}
        for name, limit in limits.items():
            text = self.text(name)
            lines = text.splitlines()
            self.assertIn(
                f"#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time={limit} --mail-type=ALL",
                lines,
            )
            self.assertIn("#SBATCH --output=runs/slurm/%x-%j.out", lines)
            self.assertIn("#SBATCH --error=runs/slurm/%x-%j.err", lines)
            self.assertIn('cd "$HOME/tank"', lines)
            self.assertNotIn("EDIT_PARTITION", text)
            self.assertNotIn("module load", text)
            self.assertNotIn("venv", text)
            conda = [i for i, line in enumerate(lines) if line == ". $HOME/anaconda3/etc/profile.d/conda.sh"]
            self.assertEqual(len(conda), 1, name)
            self.assertEqual(lines[conda[0] + 1], "conda activate base")
            for line in logical_lines(text):
                self.assertFalse(line.startswith("sbatch"), line)
            self.assertNotIn("v10_capacity_probe.json", text)
            self.assertNotIn("tank/runscript.js\"", text)  # mentioned only as "does not edit", never as a write target

    def test_the_probe_job_runs_the_line_in_order_and_does_not_start_main(self):
        text = self.text("probe.sbatch")
        modules = python_modules(text)
        kinds = []
        for cmd in modules:
            if "tank.v10.bench" in cmd:
                kinds.append("bench")
            elif "apply-workers" in cmd and "config.probe.json" in cmd:
                kinds.append("workers")
            elif "tank.v10.probe " in cmd or cmd.rstrip().endswith("tank.v10.probe"):
                kinds.append("probe")
            elif "stage1_capacity" in cmd:
                kinds.append("capacity")
            elif "tank.v10.preflight" in cmd:
                kinds.append("preflight")
            elif "tank.v10.train" in cmd:
                kinds.append("train")
            elif "tank.v10.evaluate" in cmd:
                kinds.append("evaluate")
            elif "stage1_learning" in cmd:
                kinds.append("learning")
            else:
                self.fail(cmd)
        self.assertEqual(kinds, ["bench", "workers", "probe", "capacity", "preflight", "train", "train", "evaluate", "learning"])
        self.assertIn("--resume", modules[5])
        self.assertNotIn("--resume", modules[6])
        self.assertIn("--gate stage1_learning", modules[7])
        self.assertIn("controller", modules[7])
        self.assertIn("--seeds 200", modules[7])
        self.assertNotIn("tank/v10/config.json", text)
        self.assertNotIn("tank.v10.export", text)
        joined = "\n".join(logical_lines(text))
        self.assertNotIn("train.sbatch", joined)

    def test_the_main_job_reads_the_learning_gate_before_it_trains(self):
        text = self.text("train.sbatch")
        modules = python_modules(text)
        self.assertIn("stage1_learning", modules[0])
        self.assertIn("stage1_capacity", modules[1])
        self.assertLess(text.index("stage1_learning"), text.index("tank.v10.preflight"))
        self.assertLess(text.index("stage1_learning"), text.index("tank.v10.train"))
        kinds = []
        for cmd in modules:
            if "stage1_learning" in cmd and "require-gate" in cmd:
                kinds.append("learning")
            elif "stage1_capacity" in cmd:
                kinds.append("capacity")
            elif "apply-workers" in cmd:
                kinds.append("workers")
            elif "tank.v10.preflight" in cmd:
                kinds.append("preflight")
            elif "tank.v10.train" in cmd:
                kinds.append("train")
            elif "tank.v10.evaluate" in cmd:
                kinds.append("evaluate")
            elif "tank.v10.export" in cmd:
                kinds.append("export")
            else:
                self.fail(cmd)
        self.assertEqual(kinds, ["learning", "capacity", "workers", "preflight", "train", "train", "evaluate", "export"])
        self.assertIn("tank/v10/config.json", modules[2])
        self.assertNotIn("config.probe.json", text)
        self.assertNotIn("tank.v10.bench", text)
        self.assertNotIn("tank.v10.probe", text)
        self.assertIn("--resume", modules[4])
        self.assertIn("runs/main1/tank_v10_export.js", modules[7].replace("$MAIN", "runs/main1"))
        self.assertIn('"$MAIN/tank_v10_export.js"', modules[7])
        with open(os.path.join(job.HERE, "README.md")) as f:
            readme = f.read()
        self.assertIn("cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch", readme)
        self.assertIn("cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch", readme)

    def test_both_jobs_install_and_recheck_before_bench_or_train(self):
        probe = self.text("probe.sbatch")
        main = self.text("train.sbatch")
        shell = self.text("deps.sh")
        for text in (probe, main, shell):
            self.assertNotIn("module load", text)
            self.assertNotIn("venv", text)
            self.assertNotIn("EDIT_PARTITION", text)
        for text in (probe, main):
            self.assertNotIn("import torch", text)
            self.assertEqual(text.count("\n. tank/v10/deps.sh\n"), 1)
            conda = text.index("conda activate base")
            cd = text.index('cd "$HOME/tank"')
            deps_at = text.index("\n. tank/v10/deps.sh\n")
            self.assertLess(conda, cd)
            self.assertLess(cd, deps_at)
        self.assertLess(probe.index("\n. tank/v10/deps.sh\n"), probe.index("python3 -m tank.v10.bench"))
        self.assertLess(probe.index("\n. tank/v10/deps.sh\n"), probe.index("python3 -m tank.v10.probe "))
        learn = main.index('require-gate --file "$PROBE/gate_learning.json" --name stage1_learning')
        capacity = main.index('require-gate --file "$CAPACITY/probe.json" --name stage1_capacity')
        deps_at = main.index("\n. tank/v10/deps.sh\n")
        self.assertLess(learn, deps_at)
        self.assertLess(capacity, deps_at)
        self.assertLess(deps_at, main.index("python3 -m tank.v10.train"))
        self.assertIn("python3 -m tank.v10.deps --path-file runs/deps.path", shell)
        self.assertIn(". runs/deps.path", shell)
        self.assertIn("\nnode --version\n", shell)


def good_status() -> dict:
    return {
        "numpy": {"ok": True, "version": "1.26.4", "why": ""},
        "quickjs": {"ok": True, "version": "1.19.4", "why": ""},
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
        "node": {"ok": True, "version": "v20.20.2", "why": ""},
    }


def _refuse(*args, **kwargs):
    raise AssertionError(args)


class Deps(unittest.TestCase):
    def test_version_rules_match_the_readme_pins(self):
        self.assertTrue(deps.judge_numpy({"installed": True, "version": "1.26.4"})["ok"])
        self.assertTrue(deps.judge_numpy({"installed": True, "version": "2.2.0"})["ok"])
        self.assertFalse(deps.judge_numpy({"installed": True, "version": "1.25.2"})["ok"])
        self.assertFalse(deps.judge_numpy({"installed": True, "version": "3.0.0"})["ok"])
        missing = deps.judge_numpy({"installed": False, "version": None, "error": "ModuleNotFoundError"})
        self.assertIn("not installed", missing["why"])
        self.assertTrue(deps.judge_quickjs({"installed": True, "version": "1.19.4"})["ok"])
        self.assertFalse(deps.judge_quickjs({"installed": True, "version": "1.19.2"})["ok"])
        cpu = deps.judge_torch({
            "installed": True, "version": "2.6.0+cpu", "cuda": None, "available": False, "gpu": "",
        })
        self.assertFalse(cpu["ok"])
        self.assertTrue(cpu["imported"])
        self.assertFalse(cpu["cuda_build"])
        cuda = deps.judge_torch({
            "installed": True, "version": "2.6.0+cu124", "cuda": "12.4", "available": True, "gpu": "RTX 4080",
        })
        self.assertTrue(cuda["ok"])
        nod = deps.judge_torch({
            "installed": True, "version": "2.6.0+cu124", "cuda": "12.4", "available": False, "gpu": "",
        })
        self.assertFalse(nod["ok"])
        self.assertTrue(nod["cuda_build"] and nod["version_ok"])
        gone = deps.judge_torch({
            "installed": False, "version": None, "cuda": None, "available": False, "gpu": "",
            "error": "ModuleNotFoundError: No module named 'torch'",
        })
        self.assertIn("No module named 'torch'", gone["why"])
        self.assertFalse(gone["imported"])

    def test_pip_installs_only_what_is_missing_or_the_wrong_build(self):
        self.assertEqual(deps.TORCH_INDEX, "https://download.pytorch.org/whl/cu124")
        status = good_status()
        status["numpy"] = deps.judge_numpy({"installed": False, "version": None, "error": "missing"})
        status["quickjs"] = deps.judge_quickjs({"installed": True, "version": "1.19.2"})
        status["torch"] = deps.judge_torch({
            "installed": True, "version": "2.6.0+cpu", "cuda": None, "available": False, "gpu": "",
        })
        cmds = deps.pip_commands("python3", status)
        self.assertEqual(
            [cmd[-1] if deps.TORCH_INDEX not in cmd else cmd[cmd.index("--index-url") + 1] for cmd in cmds],
            ["numpy>=1.26,<3", "quickjs==1.19.4", deps.TORCH_INDEX],
        )
        self.assertNotIn(deps.TORCH_INDEX, cmds[0])
        self.assertNotIn(deps.TORCH_INDEX, cmds[1])
        self.assertIn("--force-reinstall", cmds[2])
        self.assertEqual(cmds[2][cmds[2].index("--index-url") + 1], deps.TORCH_INDEX)

        missing = good_status()
        missing["torch"] = deps.judge_torch({
            "installed": False, "version": None, "cuda": None, "available": False, "gpu": "",
            "error": "ModuleNotFoundError: No module named 'torch'",
        })
        torch_cmd = deps.pip_commands("python3", missing)[0]
        self.assertEqual(
            torch_cmd,
            ["python3", "-m", "pip", "install", "--upgrade", "torch", "--index-url", deps.TORCH_INDEX],
        )

        old = good_status()
        old["torch"] = deps.judge_torch({
            "installed": True, "version": "1.13.1+cu117", "cuda": "11.7", "available": True, "gpu": "old",
        })
        old_cmd = deps.pip_commands("python3", old)[0]
        self.assertIn("--force-reinstall", old_cmd)
        self.assertIn(deps.TORCH_INDEX, old_cmd)

        blind = good_status()
        blind["torch"] = deps.judge_torch({
            "installed": True, "version": "2.6.0+cu124", "cuda": "12.4", "available": False, "gpu": "",
        })
        self.assertEqual(deps.pip_commands("python3", blind), [])

    def test_run_job_does_not_install_when_the_stack_is_already_good(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "deps.path"
            path.write_text('export PATH="/stale:$PATH"\n')
            seen = []

            def status_fn(extra):
                seen.append(extra)
                return good_status()

            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                deps.run_job(status_fn, _refuse, _refuse, path, "python3")
            self.assertEqual(seen, [None, None])
            self.assertFalse(path.exists())
            text = out.getvalue()
            self.assertIn("re-checking torch, cuda, numpy, quickjs, node", text)
            self.assertIn("numpy 1.26.4", text)
            self.assertIn("quickjs 1.19.4", text)
            self.assertIn("cuda_available True", text)
            self.assertIn("node v20.20.2", text)
            self.assertNotIn("installing ", text)

    def test_run_job_installs_torch_then_stops_when_it_still_cannot_be_imported(self):
        missing = good_status()
        missing["torch"] = deps.judge_torch({
            "installed": False, "version": None, "cuda": None, "available": False, "gpu": "",
            "error": "ModuleNotFoundError: No module named 'torch'",
        })
        calls = []

        def status_fn(extra):
            self.assertIsNone(extra)
            return missing

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            with self.assertRaises(SystemExit) as raised:
                deps.run_job(status_fn, calls.append, _refuse, None, "python3")
        self.assertIn(deps.CUDA_STILL_MISSING, str(raised.exception.code))
        self.assertIn("No module named 'torch'", str(raised.exception.code))
        self.assertEqual(len(calls), 1)
        self.assertIn(deps.TORCH_INDEX, calls[0])
        self.assertNotIn("--force-reinstall", calls[0])
        text = out.getvalue()
        self.assertLess(text.index("installing "), text.index("re-checking torch, cuda, numpy, quickjs, node"))

    def test_a_cuda_build_with_no_device_is_not_reinstalled(self):
        blind = good_status()
        blind["torch"] = deps.judge_torch({
            "installed": True, "version": "2.6.0+cu124", "cuda": "12.4", "available": False, "gpu": "",
        })
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            with self.assertRaises(SystemExit) as raised:
                deps.run_job(lambda extra: blind, _refuse, _refuse, None, "python3")
        code = str(raised.exception.code)
        self.assertIn(deps.CUDA_STILL_MISSING, code)
        self.assertIn("cuda_available=False", code)
        self.assertIn("2.6.0+cu124", code)
        self.assertNotIn("installing ", out.getvalue())
        self.assertIn("re-checking torch, cuda, numpy, quickjs, node", out.getvalue())

    def test_run_job_exports_node_when_it_had_to_install_one(self):
        first = good_status()
        first["node"] = {"ok": False, "version": None, "why": "node is not installed"}
        calls = {"n": 0}

        def status_fn(extra):
            calls["n"] += 1
            if calls["n"] == 1:
                self.assertIsNone(extra)
                return first
            self.assertEqual(extra, "/opt/node/bin")
            return good_status()

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "deps.path"
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                result = deps.run_job(status_fn, _refuse, lambda: Path("/opt/node/bin"), path, "python3")
            self.assertTrue(result["node"]["ok"])
            self.assertEqual(path.read_text(), 'export PATH="/opt/node/bin:${PATH:-}"\n')
            self.assertEqual(calls["n"], 2)
            self.assertIn("deps ok:", out.getvalue())

    def test_node_install_reuses_a_v20_prefix_and_refuses_a_bad_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            binary = root / deps.NODE_DIST / "bin" / "node"
            binary.parent.mkdir(parents=True)
            binary.write_text("#!/bin/sh\necho v20.20.2\n")
            binary.chmod(0o755)
            fetched = []
            with contextlib.redirect_stdout(io.StringIO()):
                got = deps.install_node(root, fetch=lambda url: fetched.append(url), machine="x86_64")
            self.assertEqual(got, binary.parent)
            self.assertEqual(fetched, [])

        with tempfile.TemporaryDirectory() as tmp:
            def fetch(url):
                self.assertEqual(url, deps.NODE_URL)
                return b"not-the-tarball"

            with self.assertRaises(SystemExit) as raised:
                deps.install_node(Path(tmp), fetch=fetch, machine="x86_64")
            self.assertIn("sha256", str(raised.exception.code))
            self.assertIn(deps.NODE_SHA256, str(raised.exception.code))

        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit) as raised:
                deps.install_node(Path(tmp), fetch=_refuse, machine="aarch64")
            self.assertIn("aarch64", str(raised.exception.code))
            self.assertIn("x86_64", str(raised.exception.code))

    def test_node_report_accepts_v20_and_rejects_v18(self):
        with tempfile.TemporaryDirectory() as tmp:
            binary = Path(tmp) / "node"
            binary.write_text("#!/bin/sh\necho v20.20.2\n")
            binary.chmod(0o755)
            report = deps.node_report(tmp)
            self.assertTrue(report["ok"])
            self.assertEqual(report["version"], "v20.20.2")
            binary.write_text("#!/bin/sh\necho v18.19.1\n")
            report = deps.node_report(tmp)
            self.assertFalse(report["ok"])
            self.assertIn("older than 20", report["why"])

    def test_live_python_status_reports_the_active_interpreter(self):
        report = deps.python_status()
        numpy = report["numpy"]
        self.assertEqual(
            numpy["ok"],
            bool(numpy["version"])
            and deps._version_at_least(numpy["version"], 1, 26)
            and deps._version_below_major(numpy["version"], 3),
        )
        torch = report["torch"]
        self.assertEqual(
            torch["ok"],
            bool(torch["imported"] and torch["cuda_build"] and torch["available"] and torch["version_ok"]),
        )
        if not torch["imported"]:
            self.assertIn("not installed", torch["why"])
        self.assertEqual(report["quickjs"]["ok"], report["quickjs"]["version"] == deps.QUICKJS_VERSION)


if __name__ == "__main__":
    unittest.main()
