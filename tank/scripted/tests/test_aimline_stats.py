"""Stage 2a statistics and the arm localization check. No engine."""

from __future__ import annotations

import math
import unittest

from tank.scripted.aimline import contrast, localize, ratios, select, stage2a, totals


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


def summary(delta, se=0.02, improves=True, errors=0, loc_ok=True, quiet=0):
    return {"mean_delta": delta, "se_delta": se, "errors": errors, "fallbacks": 0,
            "localization": {"ok": loc_ok, "quiet_rows": quiet, "quiet_violations": 0 if loc_ok else 1},
            "mechanism": {"improves": improves}}


class Select(unittest.TestCase):
    def screens(self, **over):
        s = {"A": summary(-0.0175), "B": summary(-0.019375), "C": summary(0.146875, improves=False),
             "D": summary(-0.03125), "E": summary(0.05)}
        s.update(over)
        return s

    def test_turret_blind_control_better_stops_the_shape(self):
        out = select(self.screens())
        self.assertEqual(out["eligible"], ["A", "B"])
        self.assertEqual(out["selected"], "B")
        self.assertFalse(out["turret_control"]["ok"])
        self.assertEqual(out["decision"], "NO-GO")
        self.assertIn("turret", out["reason"])

    def test_d_is_never_selected_even_when_best(self):
        out = select(self.screens(D=summary(-0.2)))
        self.assertNotEqual(out["selected"], "D")
        self.assertEqual(out["decision"], "NO-GO")

    def test_advance_needs_d_worse_and_selected_below_zero(self):
        self.assertEqual(select(self.screens(D=summary(0.01)))["decision"], "ADVANCE")
        out = select(self.screens(A=summary(0.004), B=summary(0.002), D=summary(0.01)))
        self.assertEqual(out["decision"], "NO-GO")
        self.assertIn("not below 0", out["reason"])

    def test_failed_implementation_check_labels_ii_and_blocks_selection(self):
        out = select(self.screens(B=summary(-0.05, loc_ok=False), D=summary(0.01)))
        self.assertEqual(out["arms"]["B"]["label"]["label"], "II")
        self.assertEqual(out["selected"], "A")
        dv = {"A": {"ok": False, "matches": 4, "diverged": 4, "trigger_at_divergence": 3, "obs_differ_before": 0}}
        out = select(self.screens(D=summary(0.01)), dv)
        self.assertFalse(out["arms"]["A"]["implementation_ok"])
        self.assertEqual(out["selected"], "B")

    def test_vacuous_row_localization_is_flagged(self):
        out = select(self.screens())
        self.assertTrue(out["arms"]["A"]["row_localization"]["vacuous"])

    def test_screen_labels_never_promote(self):
        out = select(self.screens(D=summary(-0.2, se=0.01)))
        self.assertTrue(all(not a["label"].get("promotable") for a in out["arms"].values()))
        self.assertEqual(out["arms"]["C"]["label"]["label"], "H")

    def test_contrast_is_paired_by_seed(self):
        x = [row(0, 0, place=1.0), row(0, 0, side="ref", place=2.0), row(1, 0, place=2.0), row(1, 0, side="ref", place=2.0)]
        y = [row(0, 0, place=2.0), row(0, 0, side="ref", place=2.0), row(1, 0, place=2.0), row(1, 0, side="ref", place=2.0)]
        c = contrast(x, y)
        self.assertAlmostEqual(c["mean"], -0.5)
        self.assertEqual(c["seeds"], 2)


if __name__ == "__main__":
    unittest.main()
