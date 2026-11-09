"""The sc44 scorer on synthetic rows. It does not open stream 79_000_000."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import se
from tank.scripted.sc44_score import RANGES, SEEDS, SEED_BASE, analyze, archive, cluster, release_ready, score_dir


def rows(n: int, place_delta: float, star_delta: float = 0.0, early: bool = False,
         cmd_diff: bool = True, errors: int = 0, cand_bfs: int = 4, cand_dijkstra: int = 0,
         ref_bfs: int = 0, ref_dijkstra: int = 4, split: int = 2, dir_split: int = 1) -> list[dict]:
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
                    "route_calls": (cand_bfs + cand_dijkstra) if side == "cand" else (ref_bfs + ref_dijkstra),
                    "route_bfs": cand_bfs if side == "cand" else ref_bfs,
                    "route_dijkstra": cand_dijkstra if side == "cand" else ref_dijkstra,
                    "route_split": split,
                    "route_dir_split": dir_split,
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
        self.assertEqual(SEED_BASE, 79_000_000)

    def test_place_pass_uses_command_divergence_and_ignores_stars(self):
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
        quiet_split = release_ready(analyze(rows(4, -1, split=0, dir_split=0), 4), True)
        self.assertEqual(quiet_split["status"], "PASS")
        self.assertEqual(quiet_split["route_splits"], 0)
        self.assertTrue(quiet_split["lever_non_null"])

    def test_inconclusive_harm_and_null_do_not_tip(self):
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
        null = release_ready(analyze(rows(4, -1, cmd_diff=False, split=5), 4), True)
        self.assertEqual(null["place_label"], "II")
        self.assertEqual(null["status"], "STOPPED")
        self.assertTrue(null["stopped_as_null"])
        self.assertFalse(null["lever_non_null"])
        self.assertFalse(null["pa_may_test_tip"])
        self.assertFalse(null["closes_family"])

    def test_early_flag_blocks_release_without_changing_the_place_label(self):
        got = release_ready(analyze(rows(4, -1, early=True), 4), True)
        self.assertEqual(got["place_label"], "S+")
        self.assertEqual(got["status"], "BLOCKED")
        self.assertFalse(got["release_ready"])
        self.assertIn("early-naked flag vs sc1", got["reasons"])

    def test_integrity_and_faults_are_no_go(self):
        faults = release_ready(analyze(rows(4, -1, errors=1), 4), True)
        self.assertEqual(faults["status"], "NO-GO")
        taken = release_ready(analyze(rows(4, -1, cand_dijkstra=1), 4), True)
        self.assertEqual(taken["status"], "NO-GO")
        self.assertIn("sc44 selected dijkstra", taken["reasons"])
        silent = release_ready(analyze(rows(4, -1, cand_bfs=0), 4), True)
        self.assertEqual(silent["status"], "NO-GO")
        self.assertIn("sc44 never selected bfs", silent["reasons"])
        ref_bfs = release_ready(analyze(rows(4, -1, ref_bfs=1), 4), True)
        self.assertEqual(ref_bfs["status"], "NO-GO")
        self.assertIn("sc1 selected bfs", ref_bfs["reasons"])
        ref_quiet = release_ready(analyze(rows(4, -1, ref_dijkstra=0), 4), True)
        self.assertEqual(ref_quiet["status"], "NO-GO")
        self.assertIn("sc1 never selected dijkstra", ref_quiet["reasons"])
        self.assertFalse(release_ready(analyze(rows(4, -1), 4), False)["release_ready"])

    def test_archive_round_trip(self):
        measured = analyze(rows(2, -1), 2)
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            cand, ref = root / "cand.js", root / "ref.js"
            cand.write_text("cand")
            ref.write_text("ref")
            prereg = {
                "seed_base": 79_000_000,
                "seeds": 2,
                "candidate_sha256": hashlib.sha256(cand.read_bytes()).hexdigest(),
                "reference_sha256": hashlib.sha256(ref.read_bytes()).hexdigest(),
            }
            preg = root / "prereg.json"
            preg.write_text(json.dumps(prereg))
            summary = {
                "seed_base": 79_000_000,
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
            self.assertEqual(again["mechanism"]["cand_bfs"], 4 * 2 * 4)
            self.assertEqual(again["mechanism"]["cand_dijkstra"], 0)
            self.assertEqual(again["mechanism"]["ref_dijkstra"], 4 * 2 * 4)
            self.assertEqual(again["mechanism"]["cand_split"], 2 * 2 * 4)
            self.assertEqual(again["mechanism"]["cand_dir_split"], 1 * 2 * 4)
            self.assertFalse(again["stars_down"])


if __name__ == "__main__":
    unittest.main()
