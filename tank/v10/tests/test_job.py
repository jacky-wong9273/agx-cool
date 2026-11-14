"""The sbatch helpers and the locked header. No GPU and no Slurm."""

import contextlib
import io
import json
import os
import stat
import tempfile
import unittest

from tank.v10 import guard, job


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


if __name__ == "__main__":
    unittest.main()
