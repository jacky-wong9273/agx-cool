"""The sc48 scorer on synthetic rows. It does not open stream 83_000_000."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import se
from tank.scripted.sc48_score import RANGES, SEEDS, SEED_BASE, analyze, archive, cluster, release_ready, score_dir


def rows(n: int, place_delta: float, star_delta: float = 0.0, early: bool = False,
         cmd_diff: bool = True, hold_diff: bool = True, errors: int = 0,
         cand_take: int = 1, cand_star: int = 1, cand_kit: int = 0, cand_line: int = 0,
         cand_cover: int = 0, cand_leave: int = 0, ref_take: int = 0, ref_leave: int = 0,
         hold_calls: int = 1, localize: bool = False) -> list[dict]:
    out = []
    for s in range(n):
        for r in range(4):
            for side in ("cand", "ref"):
                calls = 0 if (localize and side == "cand") else hold_calls
                out.append({
                    "side": side,
                    "seed": s,
                    "rot": r,
                    "place": 2 + (place_delta if side == "cand" else 0),
                    "stars": 5 + (star_delta if side == "cand" else 0),
                    "kills": 1,
                    "deaths": 1,
                    "errors": errors if side == "cand" else 0,
                    "fallbacks": 0,
                    "early_naked": early if side == "cand" else False,
                    "stars_at_first_death": 0,
                    "cmd_hash": "cand" if side == "cand" and cmd_diff else "same",
                    "hold_cmd_hash": "cand" if side == "cand" and hold_diff else "same",
                    "hold_calls": calls,
                    "early_hold_take": cand_take if side == "cand" else ref_take,
                    "early_hold_star_skip": cand_star if side == "cand" else 0,
                    "early_hold_kit_skip": cand_kit if side == "cand" else 0,
                    "early_hold_line_skip": cand_line if side == "cand" else 0,
                    "early_hold_cover_skip": cand_cover if side == "cand" else 0,
                    "early_hold_leave": cand_leave if side == "cand" else ref_leave,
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
        self.assertEqual(SEED_BASE, 83_000_000)

    def test_place_pass_needs_the_hold_hash_and_ignores_stars(self):
        got = release_ready(analyze(rows(4, -1), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "PASS")
        self.assertTrue(got["pa_may_test_tip"])
        self.assertTrue(got["lever_non_null"])
        self.assertTrue(got["integrity_ok"])
        self.assertFalse(got["tip_main"])
        self.assertFalse(got["tip_test"])
        self.assertFalse(got["closes_family"])
        self.assertTrue(got["main_held"])
        self.assertFalse(got["stopped_as_null"])
        stars = release_ready(analyze(rows(4, -1, star_delta=-1), 4), True)
        self.assertEqual(stars["place_label"], "S+")
        self.assertTrue(stars["stars_down"])
        self.assertEqual(stars["status"], "PASS")

    def test_matching_hold_hash_is_stopped_as_null(self):
        quiet = release_ready(analyze(rows(4, -1, hold_diff=False), 4), True)
        self.assertEqual(quiet["place_label"], "S+")
        self.assertEqual(quiet["status"], "STOPPED")
        self.assertTrue(quiet["stopped_as_null"])
        self.assertFalse(quiet["lever_non_null"])
        self.assertFalse(quiet["pa_may_test_tip"])
        same = release_ready(analyze(rows(4, -1, cmd_diff=False, hold_diff=False), 4), True)
        self.assertEqual(same["place_label"], "II")
        self.assertEqual(same["status"], "STOPPED")
        self.assertTrue(same["stopped_as_null"])
        harm = release_ready(analyze(rows(4, 1, hold_diff=False), 4), True)
        self.assertEqual(harm["place_label"], "H")
        self.assertEqual(harm["status"], "STOPPED")
        self.assertTrue(harm["stopped_as_null"])

    def test_localization_is_ii(self):
        got = release_ready(analyze(rows(4, -1, localize=True, hold_diff=True), 4), True)
        self.assertEqual(got["place_label"], "II")
        self.assertEqual(got["status"], "STOPPED")
        self.assertFalse(got["stopped_as_null"])
        self.assertGreater(got["localization_rows"], 0)
        self.assertIn("never meets the early-hold predicate", " ".join(got["reasons"]))

    def test_inconclusive_and_harm_do_not_tip(self):
        quiet = release_ready(analyze(rows(4, 0), 4), True)
        self.assertEqual(quiet["status"], "INCONCLUSIVE")
        self.assertEqual(quiet["place_label"], "I")
        self.assertFalse(quiet["release_ready"])
        self.assertFalse(quiet["pa_may_test_tip"])
        self.assertTrue(quiet["inconclusive_is_not_safety"])
        self.assertFalse(quiet["closes_family"])
        harm = release_ready(analyze(rows(4, 1), 4), True)
        self.assertEqual(harm["status"], "NO-GO_HARM")
        self.assertEqual(harm["place_label"], "H")
        self.assertFalse(harm["closes_family"])
        self.assertFalse(harm["pa_may_test_tip"])

    def test_early_flag_blocks_release_without_changing_the_place_label(self):
        got = release_ready(analyze(rows(4, -1, early=True), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "BLOCKED")
        self.assertFalse(got["release_ready"])
        self.assertIn("early-naked flag vs sc1", got["reasons"])

    def test_integrity_and_faults_are_no_go(self):
        faults = release_ready(analyze(rows(4, -1, errors=1), 4), True)
        self.assertEqual(faults["status"], "NO-GO")
        ref_hit = release_ready(analyze(rows(4, -1, ref_take=1), 4), True)
        self.assertEqual(ref_hit["status"], "NO-GO")
        self.assertIn("sc1 recorded an early-hold skip or hold-take", ref_hit["reasons"])
        quiet_counts = release_ready(analyze(rows(4, -1, cand_take=0, cand_star=0), 4), True)
        self.assertEqual(quiet_counts["status"], "NO-GO")
        self.assertIn("hold hash differs with no sc48 skip or hold-take", quiet_counts["reasons"])
        left = release_ready(analyze(rows(4, -1, cand_leave=1), 4), True)
        self.assertEqual(left["status"], "NO-GO")
        self.assertIn("sc48 left the band under the early hold", left["reasons"])
        self.assertFalse(release_ready(analyze(rows(4, -1), 4), False)["release_ready"])

    def test_archive_round_trip(self):
        measured = analyze(rows(2, -1), 2)
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            cand, ref = root / "cand.js", root / "ref.js"
            cand.write_text("cand")
            ref.write_text("ref")
            prereg = {
                "seed_base": 83_000_000,
                "seeds": 2,
                "candidate_sha256": hashlib.sha256(cand.read_bytes()).hexdigest(),
                "reference_sha256": hashlib.sha256(ref.read_bytes()).hexdigest(),
            }
            preg = root / "prereg.json"
            preg.write_text(json.dumps(prereg))
            summary = {
                "seed_base": 83_000_000,
                "n_seeds": 2,
                "mean_delta": measured["place"]["mean"],
                "se_delta": measured["place"]["se"],
                "ucb_delta": measured["place"]["ub"],
                "prereg_sha256": hashlib.sha256(preg.read_bytes()).hexdigest(),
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
            self.assertEqual(again["hold_cmd_rows_differ"], 8)
            self.assertEqual(again["mechanism"]["cand_take"], 1 * 2 * 4)
            self.assertEqual(again["mechanism"]["ref_take"], 0)
            self.assertFalse(again["stars_down"])


if __name__ == "__main__":
    unittest.main()
