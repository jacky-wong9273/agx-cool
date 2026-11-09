"""The sc42 scorer on synthetic rows. It does not open stream 77_000_000."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import se
from tank.scripted.sc42_score import RANGES, SEEDS, SEED_BASE, analyze, archive, cluster, release_ready, score_dir


def rows(n: int, place_delta: float, star_delta: float = 0.0, death_delta: float = 0.0,
         early: bool = False, cmd_diff: bool = True, errors: int = 0,
         exits: int = 3, banks: int = 2, holds: int = 1, outcome_same: bool = False,
         zero_star: bool = False) -> list[dict]:
    out = []
    for s in range(n):
        for r in range(4):
            for side in ("cand", "ref"):
                stars = 0 if zero_star and side == "cand" else 5 + (star_delta if side == "cand" else 0)
                out.append({
                    "side": side,
                    "seed": s,
                    "rot": r,
                    "place": 2 + (place_delta if side == "cand" else 0),
                    "stars": stars,
                    "kills": 1,
                    "deaths": 1 + (death_delta if side == "cand" else 0),
                    "errors": errors if side == "cand" else 0,
                    "fallbacks": 0,
                    "early_naked": early if side == "cand" else False,
                    "stars_at_first_death": 0,
                    "cmd_hash": "same" if outcome_same or not cmd_diff or side == "ref" else "cand",
                    "sc42_exit": exits if side == "cand" else 0,
                    "sc42_banked_suppress": banks if side == "cand" else 0,
                    "sc42_star_hold": holds if side == "cand" else 0,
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
        self.assertEqual(SEED_BASE, 77_000_000)

    def test_place_pass_needs_the_lever_and_does_not_tip(self):
        got = release_ready(analyze(rows(4, -1), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "PASS")
        self.assertTrue(got["pa_may_test_tip"])
        self.assertFalse(got["tip_main"])
        self.assertFalse(got["tip_test"])
        self.assertFalse(got["closes_family"])
        self.assertTrue(got["main_held"])

    def test_inconclusive_is_not_a_tip(self):
        got = release_ready(analyze(rows(4, 0), 4), True)
        self.assertEqual(got["status"], "INCONCLUSIVE")
        self.assertFalse(got["release_ready"])
        self.assertFalse(got["pa_may_test_tip"])
        self.assertTrue(got["inconclusive_is_not_safety"])
        self.assertFalse(got["closes_family"])

    def test_place_harm_blocks(self):
        harm = release_ready(analyze(rows(4, 1), 4), True)
        self.assertEqual(harm["status"], "NO-GO_HARM")
        self.assertEqual(harm["place_label"], "H")
        self.assertFalse(harm["pa_may_test_tip"])
        self.assertFalse(harm["closes_family"])

    def test_clear_star_loss_stays_descriptive(self):
        got = release_ready(analyze(rows(4, -1, star_delta=-1), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "PASS")
        self.assertTrue(got["stars_down"])
        self.assertTrue(got["stars_are_descriptive"])
        self.assertTrue(got["pa_may_test_tip"])
        self.assertNotIn("stars upper bound is below 0", got["reasons"])

    def test_deaths_up_do_not_change_a_place_pass(self):
        got = release_ready(analyze(rows(4, -1, death_delta=1), 4), True)
        self.assertEqual(got["status"], "PASS")
        self.assertGreater(analyze(rows(4, -1, death_delta=1), 4)["deaths"]["lb"], 0)

    def test_early_flag_blocks_release_without_changing_the_place_label(self):
        got = release_ready(analyze(rows(4, -1, early=True), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "BLOCKED")
        self.assertFalse(got["release_ready"])
        self.assertIn("early-naked flag vs sc1", got["reasons"])

    def test_null_commands_missing_lever_and_faults_are_no_go(self):
        null = release_ready(analyze(rows(4, -1, cmd_diff=False), 4), True)
        self.assertEqual(null["place_label"], "II")
        self.assertEqual(null["status"], "NO-GO")
        faults = release_ready(analyze(rows(4, -1, errors=1), 4), True)
        self.assertEqual(faults["status"], "NO-GO")
        quiet = release_ready(analyze(rows(4, -1, exits=0, banks=0), 4), True)
        self.assertEqual(quiet["place_label"], "S+")
        self.assertEqual(quiet["status"], "BLOCKED")
        self.assertIn("exits did not fire", quiet["reasons"])
        self.assertIn("banked suppressions are 0", quiet["reasons"])
        no_bank = release_ready(analyze(rows(4, -1, banks=0), 4), True)
        self.assertEqual(no_bank["status"], "BLOCKED")
        self.assertIn("banked suppressions are 0", no_bank["reasons"])
        self.assertNotIn("exits did not fire", no_bank["reasons"])

    def test_zero_star_rows_are_counted_and_not_a_gate(self):
        measured = analyze(rows(4, -1, zero_star=True), 4)
        self.assertEqual(measured["mechanism"]["zero_star_rows"], 16)
        self.assertEqual(measured["mechanism"]["exit_on_zero_star_rows"], 16)
        self.assertEqual(measured["mechanism"]["exit_on_zero_star_count"], 3 * 16)
        got = release_ready(measured, True)
        self.assertEqual(got["status"], "PASS")
        self.assertEqual(got["exit_on_zero_star_rows"], 16)
        absent = analyze(rows(4, -1), 4)
        self.assertEqual(absent["mechanism"]["exit_on_zero_star_rows"], 0)
        self.assertEqual(release_ready(absent, True)["status"], "PASS")

    def test_archive_round_trip(self):
        measured = analyze(rows(2, -1), 2)
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            cand, ref = root / "cand.js", root / "ref.js"
            cand.write_text("cand")
            ref.write_text("ref")
            prereg = {
                "seed_base": 77_000_000,
                "seeds": 2,
                "candidate_sha256": hashlib.sha256(cand.read_bytes()).hexdigest(),
                "reference_sha256": hashlib.sha256(ref.read_bytes()).hexdigest(),
            }
            preg = root / "prereg.json"
            preg.write_text(json.dumps(prereg))
            summary = {
                "seed_base": 77_000_000,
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
            self.assertEqual(again["mechanism"]["cand_exit"], 3 * 2 * 4)
            self.assertEqual(again["mechanism"]["cand_banked_suppress"], 2 * 2 * 4)
            self.assertFalse(again["stars_down"])


if __name__ == "__main__":
    unittest.main()
