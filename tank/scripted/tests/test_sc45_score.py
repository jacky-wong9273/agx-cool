"""The sc45 scorer on synthetic rows. It does not open stream 80_000_000."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import se
from tank.scripted.sc45_score import RANGES, SEEDS, SEED_BASE, analyze, archive, cluster, release_ready, score_dir


def rows(n: int, place_delta: float, star_delta: float = 0.0, early: bool = False,
         cmd_diff: bool = True, incoming_diff: bool = True, errors: int = 0,
         cand_returns: int = 0, cand_refused: int = 2, ref_returns: int = 2,
         ref_refused: int = 0, cand_would: int | None = None, ref_would: int | None = None,
         mismatch: int = 0) -> list[dict]:
    if cand_would is None:
        cand_would = cand_refused
    if ref_would is None:
        ref_would = ref_returns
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
                    "stars_at_first_death": 0,
                    "cmd_hash": "cand" if side == "cand" and cmd_diff else "same",
                    "incoming_cmd_hash": "cand" if side == "cand" and incoming_diff else "same",
                    "dodge_would": cand_would if side == "cand" else ref_would,
                    "dodge_refused": cand_refused if side == "cand" else ref_refused,
                    "dodge_returns": cand_returns if side == "cand" else ref_returns,
                    "dodge_mismatch": mismatch if side == "cand" else 0,
                    "dodge_naked_would": 1 if side == "cand" else 1,
                    "dodge_naked_refused": 1 if side == "cand" else 0,
                    "incoming_calls": 3,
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
        self.assertEqual(SEED_BASE, 80_000_000)

    def test_place_pass_needs_incoming_divergence_and_ignores_stars(self):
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
        stars = release_ready(analyze(rows(4, -1, star_delta=-1), 4), True)
        self.assertEqual(stars["place_label"], "S+")
        self.assertTrue(stars["stars_down"])
        self.assertEqual(stars["status"], "PASS")

    def test_incoming_match_is_stopped_as_null(self):
        quiet = release_ready(analyze(rows(4, -1, incoming_diff=False), 4), True)
        self.assertEqual(quiet["place_label"], "S+")
        self.assertEqual(quiet["status"], "STOPPED")
        self.assertTrue(quiet["stopped_as_null"])
        self.assertFalse(quiet["lever_non_null"])
        self.assertFalse(quiet["pa_may_test_tip"])
        same = release_ready(analyze(rows(4, -1, cmd_diff=False, incoming_diff=False), 4), True)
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
        taken = release_ready(analyze(rows(4, -1, cand_returns=1, cand_refused=1, cand_would=2), 4), True)
        self.assertEqual(taken["status"], "NO-GO")
        self.assertIn("sc45 dodged", taken["reasons"])
        refused = release_ready(analyze(rows(4, -1, ref_refused=1, ref_would=2, ref_returns=2), 4), True)
        self.assertEqual(refused["status"], "NO-GO")
        self.assertIn("sc1 refused a would-dodge", refused["reasons"])
        bad = release_ready(analyze(rows(4, -1, mismatch=1), 4), True)
        self.assertEqual(bad["status"], "NO-GO")
        self.assertIn("dodge counter disagreed with dodge()", bad["reasons"])
        self.assertFalse(release_ready(analyze(rows(4, -1), 4), False)["release_ready"])

    def test_archive_round_trip(self):
        measured = analyze(rows(2, -1), 2)
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            cand, ref = root / "cand.js", root / "ref.js"
            cand.write_text("cand")
            ref.write_text("ref")
            prereg = {
                "seed_base": 80_000_000,
                "seeds": 2,
                "candidate_sha256": hashlib.sha256(cand.read_bytes()).hexdigest(),
                "reference_sha256": hashlib.sha256(ref.read_bytes()).hexdigest(),
            }
            preg = root / "prereg.json"
            preg.write_text(json.dumps(prereg))
            summary = {
                "seed_base": 80_000_000,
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
            self.assertEqual(again["mechanism"]["cand_refused"], 2 * 2 * 4)
            self.assertEqual(again["mechanism"]["ref_returns"], 2 * 2 * 4)
            self.assertEqual(again["incoming_cmd_rows_differ"], 8)
            self.assertFalse(again["stars_down"])


if __name__ == "__main__":
    unittest.main()
