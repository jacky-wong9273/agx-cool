"""The sc51 scorer on synthetic rows. It does not open stream 86_000_000."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import se
from tank.scripted.sc51_score import RANGES, SEEDS, SEED_BASE, analyze, archive, cluster, release_ready, score_dir


def rows(n: int, place_delta: float, star_delta: float = 0.0, early: bool = False,
         cmd_diff: bool = True, errors: int = 0, refuse: int = 3, long_take: int = 0,
         ref_refuse: int = 0, short: int = 2, mismatch: int = 0, ref_long_take: int = 4,
         first_star: float | None = 100.0, first_star_delta: float = 0.0,
         sad: float | None = 1.0, sad_delta: float = 0.0) -> list[dict]:
    out = []
    for s in range(n):
        for r in range(4):
            for side in ("cand", "ref"):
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
                    "stars_at_first_death": None if sad is None else sad + (sad_delta if side == "cand" else 0),
                    "first_star_tick": None if first_star is None else first_star + (first_star_delta if side == "cand" else 0),
                    "cmd_hash": "cand" if side == "cand" and cmd_diff else "same",
                    "kit_long_refuse": refuse if side == "cand" else ref_refuse,
                    "kit_long_take": long_take if side == "cand" else ref_long_take,
                    "kit_short_take": short,
                    "kit_band_mismatch": mismatch if side == "cand" else 0,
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
        self.assertEqual(SEED_BASE, 86_000_000)

    def test_place_pass_needs_the_kit_band_and_ignores_midrank(self):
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
        self.assertEqual(got["long_refusals"], 3 * 4 * 4)
        stars = release_ready(analyze(rows(4, -1, star_delta=-1, first_star_delta=-30, sad_delta=-1), 4), True)
        self.assertEqual(stars["place_label"], "S+")
        self.assertTrue(stars["stars_down"])
        self.assertTrue(stars["first_star_down"])
        self.assertTrue(stars["sad_down"])
        self.assertEqual(stars["status"], "PASS")

    def test_inconclusive_harm_and_null_do_not_tip(self):
        quiet = release_ready(analyze(rows(8, 0), 8), True)
        self.assertEqual(quiet["place_label"], "I")
        self.assertEqual(quiet["status"], "INCONCLUSIVE")
        self.assertFalse(quiet["release_ready"])
        self.assertFalse(quiet["pa_may_test_tip"])
        self.assertTrue(quiet["inconclusive_is_not_safety"])
        self.assertFalse(quiet["closes_family"])
        harm = release_ready(analyze(rows(4, 1), 4), True)
        self.assertEqual(harm["status"], "NO-GO_HARM")
        self.assertEqual(harm["place_label"], "H")
        self.assertFalse(harm["closes_family"])
        null = release_ready(analyze(rows(4, -1, cmd_diff=False, refuse=5), 4), True)
        self.assertEqual(null["place_label"], "II")
        self.assertEqual(null["status"], "STOPPED")
        self.assertTrue(null["stopped_as_null"])
        self.assertFalse(null["lever_non_null"])
        self.assertFalse(null["pa_may_test_tip"])
        matched = release_ready(analyze(rows(4, -1, refuse=0, long_take=4), 4), True)
        self.assertEqual(matched["decide_place_label"], "S+")
        self.assertEqual(matched["place_label"], "II")
        self.assertEqual(matched["status"], "STOPPED")
        self.assertTrue(matched["stopped_as_null"])
        self.assertIn("kit-band behaviour still matches", " ".join(matched["reasons"]))
        unmoved = release_ready(analyze(rows(4, -1, refuse=0, long_take=0), 4), True)
        self.assertEqual(unmoved["place_label"], "S+")
        self.assertEqual(unmoved["status"], "STOPPED")
        self.assertFalse(unmoved["lever_non_null"])
        self.assertIn("long-kit refusals did not move", " ".join(unmoved["reasons"]))

    def test_early_breach_is_harm_without_rewriting_the_place_label(self):
        got = release_ready(analyze(rows(4, -1, early=True), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "NO-GO_HARM")
        self.assertFalse(got["release_ready"])
        self.assertTrue(got["early_flag"])
        self.assertIn("early-naked breach vs sc45", got["reasons"])
        quiet = release_ready(analyze(rows(8, 0, early=True), 8), True)
        self.assertEqual(quiet["place_label"], "I")
        self.assertEqual(quiet["status"], "NO-GO_HARM")

    def test_integrity_and_faults_block_a_place_pass(self):
        faults = release_ready(analyze(rows(4, -1, errors=1), 4), True)
        self.assertEqual(faults["status"], "NO-GO")
        taken = release_ready(analyze(rows(4, -1, long_take=1), 4), True)
        self.assertEqual(taken["status"], "BLOCKED")
        self.assertEqual(taken["place_label"], "S+")
        self.assertIn("sc51 took a kit path in (8, 16]", taken["reasons"])
        refused = release_ready(analyze(rows(4, -1, ref_refuse=1), 4), True)
        self.assertEqual(refused["status"], "BLOCKED")
        self.assertIn("sc45 refused a kit path in (8, 16]", refused["reasons"])
        bad = release_ready(analyze(rows(4, -1, mismatch=1), 4), True)
        self.assertEqual(bad["status"], "BLOCKED")
        self.assertIn("kit band counter disagreed with goFor", bad["reasons"])
        short = release_ready(analyze(rows(4, -1, short=0), 4), True)
        self.assertEqual(short["status"], "BLOCKED")
        self.assertIn("short kit takes in [1, 8] did not remain", short["reasons"])
        self.assertFalse(release_ready(analyze(rows(4, -1), 4), False)["release_ready"])
        self.assertEqual(release_ready(analyze(rows(4, -1), 4), False)["status"], "NO-GO")

    def test_archive_round_trip(self):
        measured = analyze(rows(2, -1), 2)
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            cand, ref = root / "cand.js", root / "ref.js"
            cand.write_text("cand")
            ref.write_text("ref")
            prereg = {
                "seed_base": 86_000_000,
                "seeds": 2,
                "candidate_sha256": hashlib.sha256(cand.read_bytes()).hexdigest(),
                "reference_sha256": hashlib.sha256(ref.read_bytes()).hexdigest(),
            }
            preg = root / "prereg.json"
            preg.write_text(json.dumps(prereg))
            summary = {
                "seed_base": 86_000_000,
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
            self.assertEqual(again["mechanism"]["cand_long_refuse"], 3 * 2 * 4)
            self.assertEqual(again["mechanism"]["cand_short_take"], 2 * 2 * 4)
            self.assertEqual(again["mechanism"]["ref_long_take"], 4 * 2 * 4)
            self.assertGreater(again["mechanism"]["moved_rows"], 0)
            self.assertFalse(again["stars_down"])


if __name__ == "__main__":
    unittest.main()
