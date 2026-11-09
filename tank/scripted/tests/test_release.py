"""The sc35 MAIN release manifest names the exact candidate and rollback bytes."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
MANIFEST = REPO / "docs" / "tank" / "release" / "sc35_main_candidate.json"
TIP = REPO / "docs" / "tank" / "traces" / "sc35_confirm_2026-11-09" / "tip.json"
VERDICT = REPO / "docs" / "tank" / "traces" / "sc35_confirm_2026-11-09" / "verdict.json"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Release(unittest.TestCase):
    def setUp(self):
        self.m = json.loads(MANIFEST.read_text())

    def test_candidate_bytes(self):
        c = self.m["candidate"]
        path = REPO / c["path"]
        self.assertEqual(sha(path), c["sha256"])
        self.assertEqual(path.stat().st_size, c["bytes"])

    def test_candidate_is_test_v4(self):
        self.assertEqual(self.m["test_receipt"]["code_hash"], self.m["candidate"]["sha256"])
        self.assertEqual(self.m["test_receipt"]["version"], 4)
        self.assertIn(self.m["candidate"]["sha256"], TIP.read_text())

    def test_rollback_bytes_are_live_main(self):
        r = self.m["known_good_rollback_bytes"]
        self.assertEqual(sha(REPO / "tank" / "runscript.js"), r["sha256"])
        self.assertEqual(sha(HERE / "candidates" / "sc1.js"), r["sha256"])
        self.assertEqual((REPO / "tank" / "runscript.js").stat().st_size, r["bytes"])

    def test_runscript_is_not_rewritten_before_a_receipt(self):
        self.assertNotEqual(sha(REPO / "tank" / "runscript.js"), self.m["candidate"]["sha256"])

    def test_confirmatory_numbers_match_the_verdict(self):
        conf = self.m["offline_evidence"]["confirmatory"]
        verdict = VERDICT.read_text()
        for key in ("delta", "se_seed_clustered", "ub_z1645"):
            self.assertIn(repr(conf[key]), verdict)
        self.assertLess(conf["ub_z1645"], 0)

    def test_no_platform_version_claimed_for_main(self):
        text = json.dumps(self.m)
        self.assertNotIn("MAIN version 9", text)
        self.assertIn("do not assume 9", text)


if __name__ == "__main__":
    unittest.main()
