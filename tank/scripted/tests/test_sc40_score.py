"""The sc40 scorer on synthetic rows. It does not open stream 75_000_000."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import se
from tank.scripted.sc40_score import RANGES, SEEDS, analyze, archive, cluster, release_ready, score_dir


def rows(n: int, place_delta: float, early: bool = False, cmd_diff: bool = True, errors: int = 0) -> list[dict]:
    out = []
    for s in range(n):
        for r in range(4):
            for side in ("cand", "ref"):
                out.append({
                    "side": side,
                    "seed": s,
                    "rot": r,
                    "place": 2 + (place_delta if side == "cand" else 0),
                    "stars": 1,
                    "kills": 1,
                    "deaths": 1,
                    "errors": errors if side == "cand" else 0,
                    "fallbacks": 0,
                    "early_naked": early if side == "cand" else False,
                    "stars_at_first_death": 0,
                    "cmd_hash": "cand" if side == "cand" and cmd_diff else "same",
                })
    return out


class Score(unittest.TestCase):
    def test_se_matches_the_harness(self):
        xs = [(-1) ** i * (i % 5) / 4 for i in range(30)]
        got = cluster(xs)
        self.assertEqual(got["se"], se(xs))
        self.assertEqual(got["ub"], got["mean"] + 1.645 * got["se"])

    def test_ranges_cover_the_locked_seeds_once(self):
        covered = [s for start, end in RANGES for s in range(start, end + 1)]
        self.assertEqual(covered, list(range(SEEDS)))

    def test_primary_pass_is_not_granted_by_the_secondary(self):
        primary = analyze(rows(4, -1), 4)
        secondary = analyze(rows(4, 0), 4)
        got = release_ready(primary, secondary, True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "READY_FOR_REVIEW")
        self.assertTrue(got["release_ready"])

    def test_inconclusive_is_not_harm_and_not_ready(self):
        got = release_ready(analyze(rows(4, 0), 4), analyze(rows(4, 0), 4), True)
        self.assertEqual(got["status"], "INCONCLUSIVE")
        self.assertFalse(got["release_ready"])
        self.assertTrue(got["inconclusive_is_not_safety"])

    def test_place_harm_and_secondary_harm_block(self):
        harm = release_ready(analyze(rows(4, 1), 4), analyze(rows(4, 0), 4), True)
        self.assertEqual(harm["status"], "NO-GO_HARM")
        blocked = release_ready(analyze(rows(4, -1), 4), analyze(rows(4, 1), 4), True)
        self.assertEqual(blocked["status"], "NO-GO_HARM")
        self.assertEqual(blocked["place_label"], "S+")

    def test_early_flag_blocks_release_without_changing_the_place_label(self):
        got = release_ready(analyze(rows(4, -1, early=True), 4), analyze(rows(4, 0), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "BLOCKED")
        self.assertFalse(got["release_ready"])
        self.assertIn("early-naked flag vs sc1", got["reasons"])

    def test_null_commands_and_faults_are_no_go(self):
        null = release_ready(analyze(rows(4, -1, cmd_diff=False), 4), analyze(rows(4, 0), 4), True)
        self.assertEqual(null["place_label"], "II")
        self.assertEqual(null["status"], "NO-GO")
        faults = release_ready(analyze(rows(4, -1, errors=1), 4), analyze(rows(4, 0), 4), True)
        self.assertEqual(faults["status"], "NO-GO")

    def test_archive_round_trip(self):
        measured = analyze(rows(2, -1), 2)
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            cand, ref = root / "cand.js", root / "ref.js"
            cand.write_text("cand")
            ref.write_text("ref")
            prereg = {
                "seed_base": 75_000_000,
                "seeds": 2,
                "candidate_sha256": __import__("hashlib").sha256(cand.read_bytes()).hexdigest(),
                "reference_sha256": __import__("hashlib").sha256(ref.read_bytes()).hexdigest(),
            }
            preg = root / "prereg.json"
            preg.write_text(json.dumps(prereg))
            summary = {
                "seed_base": 75_000_000,
                "n_seeds": 2,
                "mean_delta": measured["place"]["mean"],
                "se_delta": measured["place"]["se"],
                "ucb_delta": measured["place"]["ub"],
                "prereg_sha256": __import__("hashlib").sha256(preg.read_bytes()).hexdigest(),
                "cand_spec": str(cand),
                "ref_spec": str(ref),
                "cand": {"errors": 0, "fallbacks": 0},
                "ref_same_seat": {"errors": 0, "fallbacks": 0},
                "rows": rows(2, -1),
            }
            full = root / "full.json"
            full.write_text(json.dumps(summary))
            dest = root / "out"
            archive(full, dest, preg, prereg["reference_sha256"], n=2, ranges=((0, 0), (1, 1)))
            again = score_dir(dest, preg, prereg["reference_sha256"], n=2)
            self.assertEqual(again["label"]["label"], "S+")
            self.assertTrue(again["harness_agreement"])


if __name__ == "__main__":
    unittest.main()
