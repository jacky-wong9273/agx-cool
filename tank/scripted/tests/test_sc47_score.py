"""The sc47 scorer on synthetic rows. It does not open stream 82_000_000."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import se
from tank.scripted.sc47_score import RANGES, SEEDS, SEED_BASE, analyze, archive, cluster, release_ready, score_dir


def rows(n: int, place_delta: float, star_delta: float = 0.0, early: bool = False,
         cmd_diff: bool = True, leave_diff: bool = True, errors: int = 0,
         cand_leave: int = 2, cand_star: int = 1, cand_hold: int = 0, cand_cover: int = 0,
         cand_predicate: int = 3, ref_predicate: int = 0, ref_star: int = 0,
         ref_hold: int = 0, ref_cover: int = 0, ref_leave: int = 0) -> list[dict]:
    out = []
    for s in range(n):
        for r in range(4):
            for side in ("cand", "ref"):
                cand = side == "cand"
                out.append({
                    "side": side,
                    "seed": s,
                    "rot": r,
                    "place": 2 + (place_delta if cand else 0),
                    "stars": 5 + (star_delta if cand else 0),
                    "kills": 1,
                    "deaths": 1,
                    "errors": errors if cand else 0,
                    "fallbacks": 0,
                    "early_naked": early if cand else False,
                    "stars_at_first_death": 0,
                    "cmd_hash": "cand" if cand and cmd_diff else "same",
                    "leave_cmd_hash": "cand" if cand and leave_diff else "same",
                    "sc47_predicate": cand_predicate if cand else ref_predicate,
                    "sc47_star_skip": cand_star if cand else ref_star,
                    "sc47_hold_skip": cand_hold if cand else ref_hold,
                    "sc47_cover_skip": cand_cover if cand else ref_cover,
                    "sc47_leave_take": cand_leave if cand else ref_leave,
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
        self.assertEqual(SEED_BASE, 82_000_000)

    def test_place_pass_needs_leave_divergence_and_ignores_stars(self):
        got = release_ready(analyze(rows(4, -1), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "PASS")
        self.assertTrue(got["pa_may_test_tip"])
        self.assertTrue(got["lever_non_null"])
        self.assertFalse(got["tip_main"])
        self.assertFalse(got["tip_test"])
        self.assertFalse(got["closes_family"])
        self.assertTrue(got["main_held"])
        self.assertFalse(got["stopped_as_null"])
        self.assertTrue(got["leave_take_is_not_the_lever"])
        stars = release_ready(analyze(rows(4, -1, star_delta=-1), 4), True)
        self.assertEqual(stars["place_label"], "S+")
        self.assertTrue(stars["stars_down"])
        self.assertEqual(stars["status"], "PASS")

    def test_leave_match_is_stopped_as_null_even_with_leave_takes(self):
        quiet = release_ready(analyze(rows(4, -1, leave_diff=False), 4), True)
        self.assertEqual(quiet["place_label"], "S+")
        self.assertEqual(quiet["status"], "STOPPED")
        self.assertTrue(quiet["stopped_as_null"])
        self.assertFalse(quiet["lever_non_null"])
        self.assertFalse(quiet["pa_may_test_tip"])
        self.assertIn("leave takes do not make the lever non-null", quiet["reasons"])
        same = release_ready(analyze(rows(4, -1, cmd_diff=False, leave_diff=False, cand_leave=0), 4), True)
        self.assertEqual(same["place_label"], "II")
        self.assertEqual(same["status"], "STOPPED")
        self.assertTrue(same["stopped_as_null"])

    def test_inconclusive_and_harm_do_not_tip(self):
        quiet = release_ready(analyze(rows(4, 0), 4), True)
        self.assertEqual(quiet["status"], "INCONCLUSIVE")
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
        bare = release_ready(analyze(rows(4, -1, cand_leave=0, cand_star=0, cand_hold=0, cand_cover=0), 4), True)
        self.assertEqual(bare["status"], "NO-GO")
        self.assertIn("leave hash differs without a star skip, a hold skip, a cover skip, or a leave take", bare["reasons"])
        leaked = release_ready(analyze(rows(4, -1, ref_leave=1), 4), True)
        self.assertEqual(leaked["status"], "NO-GO")
        self.assertIn("sc1 counted sc47_leave_take", leaked["reasons"])
        self.assertFalse(release_ready(analyze(rows(4, -1), 4), False)["release_ready"])

    def test_archive_round_trip(self):
        measured = analyze(rows(2, -1), 2)
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            cand, ref = root / "cand.js", root / "ref.js"
            cand.write_text("cand")
            ref.write_text("ref")
            prereg = {
                "seed_base": 82_000_000,
                "seeds": 2,
                "candidate_sha256": hashlib.sha256(cand.read_bytes()).hexdigest(),
                "reference_sha256": hashlib.sha256(ref.read_bytes()).hexdigest(),
            }
            preg = root / "prereg.json"
            preg.write_text(json.dumps(prereg))
            summary = {
                "seed_base": 82_000_000,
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
            self.assertEqual(again["mechanism"]["cand_leave_take"], 2 * 2 * 4)
            self.assertEqual(again["mechanism"]["ref_leave_take"], 0)
            self.assertEqual(again["leave_cmd_rows_differ"], 8)
            self.assertFalse(again["stars_down"])


if __name__ == "__main__":
    unittest.main()
