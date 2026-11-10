"""The sc49 scorer on synthetic rows. It does not open stream 84_000_000."""

from __future__ import annotations

import unittest

from tank.scripted.evaluate import se
from tank.scripted.sc49_score import RANGES, SEEDS, SEED_BASE, analyze, cluster, release_ready


def rows(n: int, place_delta: float, star_delta: float = 0.0, early: bool = False,
         cmd_diff: bool = True, nofire_diff: bool = True, errors: int = 0,
         cand_fire: int = 2, cand_predicate: int = 3, cand_leave: int = 0, cand_hold: int = 0,
         ref_predicate: int = 0, ref_fire: int = 0, ref_leave: int = 0, ref_hold: int = 0,
         nofire_calls: int = 4, localize: bool = False) -> list[dict]:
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
                    "nofire_cmd_hash": "cand" if cand and nofire_diff else "same",
                    "nofire_calls": 0 if (localize and cand) else nofire_calls,
                    "sc49_predicate": cand_predicate if cand else ref_predicate,
                    "sc49_fire_tail": cand_fire if cand else ref_fire,
                    "sc49_leave_take": cand_leave if cand else ref_leave,
                    "sc49_hold_take": cand_hold if cand else ref_hold,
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
        self.assertEqual(SEED_BASE, 84_000_000)

    def test_place_pass_needs_nofire_divergence_and_ignores_stars(self):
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
        self.assertTrue(got["fire_tail_is_not_the_lever"])
        self.assertTrue(got["integrity_ok"])
        stars = release_ready(analyze(rows(4, -1, star_delta=-1), 4), True)
        self.assertEqual(stars["place_label"], "S+")
        self.assertTrue(stars["stars_down"])
        self.assertEqual(stars["status"], "PASS")

    def test_nofire_match_is_stopped_as_null_even_with_fire_tail(self):
        quiet = release_ready(analyze(rows(4, -1, nofire_diff=False), 4), True)
        self.assertEqual(quiet["place_label"], "S+")
        self.assertEqual(quiet["status"], "STOPPED")
        self.assertTrue(quiet["stopped_as_null"])
        self.assertFalse(quiet["lever_non_null"])
        self.assertIn("fire-tail counts do not make the lever non-null", quiet["reasons"])
        same = release_ready(analyze(rows(4, -1, cmd_diff=False, nofire_diff=False), 4), True)
        self.assertEqual(same["place_label"], "II")
        self.assertEqual(same["status"], "STOPPED")
        self.assertTrue(same["stopped_as_null"])

    def test_localization_is_ii(self):
        got = release_ready(analyze(rows(4, -1, localize=True), 4), True)
        self.assertEqual(got["place_label"], "II")
        self.assertEqual(got["status"], "STOPPED")
        self.assertGreater(got["localization_rows"], 0)
        self.assertFalse(got["stopped_as_null"])
        self.assertIn("a row that never meets the naked-CD predicate changed cmd_hash", got["reasons"])

    def test_hash_without_substitution_is_no_go(self):
        got = release_ready(analyze(rows(4, -1, cand_fire=0), 4), True)
        self.assertEqual(got["status"], "NO-GO")
        self.assertIn("nofire hash differs with no fire-vs-tail substitution", got["reasons"])
        self.assertFalse(got["integrity_ok"])

    def test_leave_or_hold_take_is_no_go(self):
        leave = release_ready(analyze(rows(4, -1, cand_leave=1), 4), True)
        self.assertEqual(leave["status"], "NO-GO")
        self.assertIn("candidate recorded a leave take under the naked-CD gate", leave["reasons"])
        hold = release_ready(analyze(rows(4, -1, cand_hold=1), 4), True)
        self.assertEqual(hold["status"], "NO-GO")
        self.assertIn("candidate recorded a hold take under the naked-CD gate", hold["reasons"])

    def test_sc1_count_blocks_a_pass(self):
        leaked = release_ready(analyze(rows(4, -1, ref_fire=1), 4), True)
        self.assertEqual(leaked["status"], "NO-GO")
        self.assertIn("sc1 counted sc49_fire_tail", leaked["reasons"])

    def test_harm_early_and_faults(self):
        harm = release_ready(analyze(rows(4, 1), 4), True)
        self.assertEqual(harm["place_label"], "H")
        self.assertEqual(harm["status"], "NO-GO_HARM")
        self.assertFalse(harm["pa_may_test_tip"])
        early = release_ready(analyze(rows(8, -1, early=True), 8), True)
        self.assertEqual(early["status"], "BLOCKED")
        self.assertIn("early-naked flag vs sc1", early["reasons"])
        fault = release_ready(analyze(rows(4, -1, errors=1), 4), True)
        self.assertEqual(fault["status"], "NO-GO")
        budget = release_ready(analyze(rows(4, -1), 4), False)
        self.assertEqual(budget["status"], "NO-GO")
        tie = release_ready(analyze(rows(4, 0), 4), True)
        self.assertEqual(tie["place_label"], "I")
        self.assertEqual(tie["status"], "INCONCLUSIVE")
        self.assertTrue(tie["inconclusive_is_not_safety"])


if __name__ == "__main__":
    unittest.main()
