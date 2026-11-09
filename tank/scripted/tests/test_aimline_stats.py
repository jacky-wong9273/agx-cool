"""Stage 2a statistics and the arm localization check. No engine."""

from __future__ import annotations

import math
import unittest

from tank.scripted.aimline import localize, ratios, stage2a, totals


def row(seed, rot, side="cand", place=2.0, dec=100, aimed=0, lined=0, clear=0, la=0, ll=0, lc=0, losses=0, pre=0,
        cmd="h", **extra):
    r = {"side": side, "seed": seed, "rot": rot, "place": place, "cmd_hash": cmd, "aim_decisions": dec,
         "aim_aimed": aimed, "aim_lined_only": lined, "aim_naked_clear": clear, "aim_loss_aimed": la,
         "aim_loss_lined_only": ll, "aim_loss_clear": lc, "hp_losses": losses, "hp_losses_preshot": pre}
    r.update(extra)
    return r


class Ratios(unittest.TestCase):
    def test_point_ratios(self):
        t = totals([row(0, 0, aimed=10, lined=20, clear=70, la=5, ll=2, lc=3, losses=8, pre=4)])
        p = ratios(t)
        self.assertAlmostEqual(p["aimed_share"], 0.10)
        self.assertAlmostEqual(p["p_aimed"], 0.5)
        self.assertAlmostEqual(p["p_not_aimed"], 5 / 90)
        self.assertAlmostEqual(p["hr_aimed"], 0.5 / (5 / 90))
        self.assertAlmostEqual(p["hr_turret"], 0.5 / 0.1)
        self.assertAlmostEqual(p["preshot_share"], 0.5)

    def test_empty_denominators_are_none(self):
        p = ratios(totals([row(0, 0)]))
        self.assertIsNone(p["p_aimed"])
        self.assertIsNone(p["hr_aimed"])
        self.assertIsNone(p["preshot_share"])


class Stage2a(unittest.TestCase):
    def strong(self):
        rows = []
        for s in range(60):
            for r in range(4):
                rows.append(row(s, r, place=1.0 if r % 2 else 3.0, aimed=4, lined=10, clear=50, la=2, ll=1, lc=2,
                                losses=4, pre=2))
        return rows

    def test_strong_signal_passes_every_gate(self):
        out = stage2a(self.strong())
        self.assertTrue(out["pass"], out["gates"])
        self.assertGreater(out["log_hr_aimed_lb90"], 0)

    def test_turret_adds_nothing_fails_s3(self):
        rows = self.strong()
        for r in rows:
            r["aim_loss_lined_only"] = 5
        out = stage2a(rows)
        self.assertFalse(out["gates"]["S3_turret_information"])
        self.assertFalse(out["pass"])

    def test_signal_only_in_lost_matches_fails_s5(self):
        rows = self.strong()
        for r in rows:
            if r["place"] == 1.0:
                r["aim_loss_aimed"] = 0
        out = stage2a(rows)
        self.assertFalse(out["gates"]["S5_not_only_bad_matches"])

    def test_rare_signal_fails_s1(self):
        rows = self.strong()
        for r in rows:
            r["aim_decisions"] = 1000
        self.assertFalse(stage2a(rows)["gates"]["S1_reach"])

    def test_lower_bound_is_seed_clustered_and_reproducible(self):
        a, b = stage2a(self.strong()), stage2a(self.strong())
        self.assertEqual(a["log_hr_aimed_lb90"], b["log_hr_aimed_lb90"])
        self.assertTrue(math.isfinite(a["log_hr_aimed_lb90"]))
        self.assertEqual(a["seeds"], 60)


class Localize(unittest.TestCase):
    def test_quiet_rows_must_match(self):
        rows = [row(0, 0, cmd="x"), row(0, 0, side="ref", cmd="x"),
                row(0, 1, aimed=2, cmd="y"), row(0, 1, side="ref", cmd="z")]
        out = localize(rows, "A")
        self.assertTrue(out["ok"])
        self.assertEqual((out["quiet_rows"], out["triggered_rows_changed"]), (1, 1))

    def test_change_without_trigger_is_implementation_invalid(self):
        rows = [row(0, 0, cmd="x"), row(0, 0, side="ref", cmd="q")]
        self.assertFalse(localize(rows, "A")["ok"])

    def test_turret_blind_arm_uses_lined_rows(self):
        rows = [row(0, 0, lined=3, cmd="x"), row(0, 0, side="ref", cmd="q")]
        self.assertFalse(localize(rows, "A")["ok"])
        self.assertTrue(localize(rows, "D")["ok"])


if __name__ == "__main__":
    unittest.main()
