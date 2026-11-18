"""The vendored sealed projections match the protocol, and staging does not fetch."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import torch

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.fetch import main, sealed_data_dir, stage_job, stage_sealed
from poker.caiduo_hbc.model import decode_to
from poker.caiduo_hbc.protocol import file_for, jobs_by_role, load_protocol
from poker.caiduo_hbc.replay import load_replay
from poker.caiduo_hbc.schema import file_sha256, parse_examples
from poker.caiduo_hbc.sealed import KEY_ENV, ORIGINAL4, ORIGINAL4_ROWS

MANIFEST = (
    Path(__file__).resolve().parents[3]
    / "docs"
    / "poker"
    / "traces"
    / "2026-11-15_caiduo_hbc_sealed.json"
)


def _boom(*_args, **_kwargs):
    raise AssertionError("the sealed path contacted the network")


def _job(body: bytes, job_id: str = "job-a", seat: int = 2) -> dict:
    return {
        "job_id": job_id,
        "seat": seat,
        "role": "train",
        "rows": 1,
        "sha256": hashlib.sha256(body).hexdigest(),
        "bytes": len(body),
    }


class SealedTreeTests(unittest.TestCase):
    def test_every_vendored_file_matches_the_protocol_and_the_manifest(self) -> None:
        doc = load_protocol()
        manifest = json.loads(MANIFEST.read_text())
        root = sealed_data_dir()
        self.assertEqual(manifest["sealed_dir"], "poker/caiduo_hbc/data")
        self.assertEqual(manifest["protocol_sha256"], doc["_sha256"])
        self.assertEqual(manifest["counts"]["files"], 54)
        self.assertEqual(manifest["counts"]["bytes"], 44490632)
        self.assertEqual(manifest["counts"]["train_jobs"], 29)
        self.assertEqual(manifest["counts"]["inner_jobs"], 8)
        self.assertEqual(manifest["counts"]["holdout_jobs"], 17)
        self.assertEqual(manifest["counts"]["train_rows"], 13658)
        self.assertEqual(manifest["counts"]["inner_rows"], 3877)
        self.assertEqual(manifest["counts"]["holdout_rows"], 7838)
        self.assertEqual(manifest["counts"]["original4_jobs"], 4)
        self.assertEqual(manifest["counts"]["original4_rows"], ORIGINAL4_ROWS)
        self.assertTrue(manifest["original4_is_subset_of_holdout"])
        self.assertEqual(len(manifest["files"]), 54)
        names = {path.name for path in root.glob("*.jsonl")}
        self.assertEqual(names, {file_for(job) for job in doc["jobs"]})
        extras = {path.name for path in root.iterdir()} - names - {"README.md", ".gitignore"}
        self.assertEqual(extras, set())
        total = 0
        original = []
        for job, listed in zip(doc["jobs"], manifest["files"]):
            path = root / file_for(job)
            raw = path.read_bytes()
            digest = file_sha256(raw)
            self.assertEqual(digest, job["sha256"])
            self.assertEqual(len(raw), int(job["bytes"]))
            self.assertEqual(listed["path"], f"poker/caiduo_hbc/data/{file_for(job)}")
            self.assertEqual(listed["job_id"], job["job_id"])
            self.assertEqual(listed["seat"], job["seat"])
            self.assertEqual(listed["role"], job["role"])
            self.assertEqual(listed["rows"], job["rows"])
            self.assertEqual(listed["bytes"], job["bytes"])
            self.assertEqual(listed["sha256"], job["sha256"])
            self.assertEqual(listed["in_original_holdout4"], job["in_original_holdout4"])
            total += len(raw)
            if job["in_original_holdout4"]:
                original.append(job["job_id"])
                self.assertEqual(job["role"], "holdout")
        self.assertEqual(total, 44490632)
        self.assertEqual(tuple(original), ORIGINAL4)

    def test_cli_stages_without_the_account_key_and_does_not_fetch(self) -> None:
        saved = os.environ.pop(KEY_ENV, None)
        try:
            with patch("poker.caiduo_hbc.fetch._get", _boom):
                with tempfile.TemporaryDirectory() as tmp:
                    code = main(["--data-dir", tmp])
                    self.assertEqual(code, 0)
                    log = json.loads((Path(tmp) / "fetch_log.json").read_text())
                    self.assertEqual(log["files"], 54)
                    self.assertEqual(log["fetched"], 0)
                    self.assertEqual(log["copied"], 54)
                    self.assertEqual(log["bytes"], 44490632)
                    self.assertNotIn("Bearer", json.dumps(log))
                    again = main(["--data-dir", tmp])
                    self.assertEqual(again, 0)
                    second = json.loads((Path(tmp) / "fetch_log.json").read_text())
                    self.assertEqual(second["cached"], 54)
                    self.assertEqual(second["fetched"], 0)
                    self.assertEqual(second["copied"], 0)
        finally:
            if saved is not None:
                os.environ[KEY_ENV] = saved


class StageTests(unittest.TestCase):
    def test_mismatch_and_missing_fail_without_a_fetch(self) -> None:
        body = b"sealed-bytes\n"
        job = _job(body)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sealed = root / "sealed"
            data = root / "data"
            sealed.mkdir()
            data.mkdir()
            name = file_for(job)
            (sealed / name).write_bytes(body)
            with patch("poker.caiduo_hbc.fetch._get", _boom):
                copied = stage_job(data, job, sealed_root=sealed)
                self.assertEqual(copied["status"], "copied")
                self.assertEqual((data / name).read_bytes(), body)
                cached = stage_job(data, job, sealed_root=sealed)
                self.assertEqual(cached["status"], "cached")
                (data / name).write_bytes(b"tampered\n")
                repaired = stage_job(data, job, refresh=False, sealed_root=sealed)
                self.assertEqual(repaired["status"], "copied")
                self.assertEqual((data / name).read_bytes(), body)
                (sealed / name).write_bytes(b"also-tampered\n")
                (data / name).write_bytes(body)
                with self.assertRaises(RecipeError) as caught:
                    stage_job(data, job, refresh=False, sealed_root=sealed)
                text = str(caught.exception)
                self.assertIn("not fetching", text)
                self.assertIn(file_sha256(b"also-tampered\n"), text)
                self.assertIn(job["sha256"], text)
                (sealed / name).unlink()
                with self.assertRaises(RecipeError) as missing:
                    stage_job(data, job, refresh=False, sealed_root=sealed)
                self.assertIn("missing", str(missing.exception))
                self.assertIn("not fetching", str(missing.exception))

    def test_refresh_requires_the_key_and_skips_a_match(self) -> None:
        body = b"sealed-bytes\n"
        other = b"replacement-bytes\n"
        job = _job(body)
        saved = os.environ.pop(KEY_ENV, None)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                sealed = root / "sealed"
                data = root / "data"
                sealed.mkdir()
                data.mkdir()
                name = file_for(job)
                (sealed / name).write_bytes(b"bad-tree\n")
                (data / name).write_bytes(b"bad-data\n")
                calls = []

                def fake_get(url, key, timeout, attempts=6):
                    calls.append((url, key))
                    self.assertNotIn("unit-test-key-not-real", url)
                    return 200, "req-1", other

                with patch("poker.caiduo_hbc.fetch._get", fake_get):
                    with self.assertRaises(RecipeError) as caught:
                        stage_job(data, job, refresh=True, sealed_root=sealed)
                    self.assertIn("refresh was requested", str(caught.exception))
                    self.assertIn(KEY_ENV, str(caught.exception))
                    self.assertEqual(calls, [])
                    os.environ[KEY_ENV] = "unit-test-key-not-real"
                    # The local bytes do not match this job, so refresh downloads.
                    # Point the expected hash at `other` by using a job for those bytes.
                    download_job = _job(other, job_id=job["job_id"], seat=job["seat"])
                    row = stage_job(data, download_job, refresh=True, sealed_root=sealed)
                    self.assertEqual(row["status"], "fetched")
                    self.assertEqual(len(calls), 1)
                    self.assertEqual(calls[0][1], "unit-test-key-not-real")
                    self.assertNotIn("unit-test-key-not-real", calls[0][0])
                    calls.clear()
                    again = stage_job(data, download_job, refresh=True, sealed_root=sealed)
                    self.assertEqual(again["status"], "cached")
                    self.assertEqual(calls, [])
        finally:
            if saved is None:
                os.environ.pop(KEY_ENV, None)
            else:
                os.environ[KEY_ENV] = saved

    def test_fetch_all_reports_a_bad_tree_without_a_connection(self) -> None:
        saved = os.environ.pop(KEY_ENV, None)
        try:
            with patch("poker.caiduo_hbc.fetch._get", _boom):
                with tempfile.TemporaryDirectory() as tmp:
                    # Corrupt one vendored file's view by pointing sealed_root at an empty dir
                    # through stage_job's sibling: fetch_all uses the real tree, so a
                    # matching tree must succeed. An empty sealed_root must fail closed.
                    with self.assertRaises(RecipeError) as caught:
                        stage_sealed(
                            Path(tmp) / "out",
                            load_protocol(),
                            refresh=False,
                            sealed_root=Path(tmp) / "empty",
                        )
                    self.assertIn("not fetching", str(caught.exception))
                    self.assertIn("missing", str(caught.exception))
        finally:
            if saved is not None:
                os.environ[KEY_ENV] = saved


class ReplayKeyTests(unittest.TestCase):
    def test_public_replay_failure_does_not_ask_for_the_key(self) -> None:
        saved = os.environ.pop(KEY_ENV, None)
        try:
            def fake_get(url, key, timeout, attempts=6):
                self.assertIsNone(key)
                raise RecipeError("HTTP 404 x-request-id abc")

            with patch("poker.caiduo_hbc.replay._get", fake_get):
                with tempfile.TemporaryDirectory() as tmp:
                    with self.assertRaises(RecipeError) as caught:
                        load_replay(Path(tmp), "job-1")
            text = str(caught.exception)
            self.assertIn("HTTP 404", text)
            self.assertIn("not retrying", text)
        finally:
            if saved is not None:
                os.environ[KEY_ENV] = saved

    def test_a_set_key_retries_the_public_replay(self) -> None:
        saved = os.environ.get(KEY_ENV)
        os.environ[KEY_ENV] = "unit-test-key-not-real"
        try:
            calls = []

            def fake_get(url, key, timeout, attempts=6):
                calls.append(key)
                self.assertNotIn("unit-test-key-not-real", url)
                if key is None:
                    raise RecipeError("HTTP 503 x-request-id abc")
                return 200, "req", b'{"schema": "ok"}'

            with patch("poker.caiduo_hbc.replay._get", fake_get):
                with tempfile.TemporaryDirectory() as tmp:
                    doc = load_replay(Path(tmp), "job-1")
            self.assertEqual(doc["schema"], "ok")
            self.assertEqual(calls, [None, "unit-test-key-not-real"])
        finally:
            if saved is None:
                os.environ.pop(KEY_ENV, None)
            else:
                os.environ[KEY_ENV] = saved


class InnerSizeRoundtripTests(unittest.TestCase):
    def test_inner_raise_targets_decode_and_the_window_is_wide(self) -> None:
        doc = load_protocol()
        root = sealed_data_dir()
        sized = 0
        unsized = 0
        small_u = 0
        widths = []
        for job in jobs_by_role(doc, "inner"):
            examples, _report = parse_examples(root / file_for(job), job, False)
            for example in examples:
                if not example["size_row"]:
                    unsized += 1
                    continue
                sized += 1
                u = float(example["u_star"])
                if u <= 0.05:
                    small_u += 1
                widths.append(float(example["hi"]) - float(example["lo"]))
                scale = float(example["scale"])
                width = float(example["hi"]) - float(example["lo"])
                offset = 0.0 if scale <= 0 else u * width / scale
                got = int(
                    decode_to(
                        torch.tensor([[offset]], dtype=torch.float32),
                        torch.tensor([float(example["lo"])]),
                        torch.tensor([float(example["hi"])]),
                        torch.tensor([scale]),
                    )
                )
                self.assertEqual(got, example["requested_to"])
        self.assertEqual(sized, 1818)
        self.assertEqual(unsized, 2059)
        self.assertGreaterEqual(small_u, sized // 2)
        widths.sort()
        self.assertGreater(widths[len(widths) // 2], 5000)


if __name__ == "__main__":
    unittest.main()
