"""Evaluation labels: the known sc2-sc38 decision mistakes stay corrected. No engine."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tank.scripted.evaluate import check_stream
from tank.scripted.labels import (
    bonferroni_z, decide, early_noninferiority, history, holm, markdown, mcnemar_exact, one_sided_p, place_verdict,
)

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]


def by_sc(rows):
    return {d["sc"]: d for d in rows}


class Bars(unittest.TestCase):
    def test_ub_exactly_zero_is_not_a_pass(self):
        self.assertEqual(place_verdict(-1.645, 1.0), "inconclusive")
        self.assertFalse(decide(-1.645, 1.0, confirmatory=True)["promotable"])
        self.assertEqual(place_verdict(-1.6451, 1.0), "better")

    def test_all_zero_rows_are_no_difference_not_a_tie_pass(self):
        d = decide(0.0, 0.0, confirmatory=True)
        self.assertEqual(d["place"], "no_difference")
        self.assertEqual(d["label"], "I")
        self.assertFalse(d["promotable"])

    def test_identical_commands_are_implementation_null(self):
        d = decide(-0.5, 0.01, confirmatory=True, cmd_identical=True)
        self.assertEqual(d["label"], "II")
        self.assertFalse(d["promotable"])

    def test_exploration_pass_cannot_promote(self):
        d = decide(-0.01875, 0.0097, confirmatory=False, n_tests=37)
        self.assertEqual(d["label"], "I")
        self.assertTrue(d["nominal_better"])
        self.assertFalse(d["promotable"])
        self.assertGreater(d["ub_at_bonferroni_z"], 0)

    def test_ub_above_zero_never_closes_a_family(self):
        d = decide(0.02, 0.02, confirmatory=False)
        self.assertEqual(d["label"], "I")
        self.assertFalse(d["closes_family"])
        self.assertFalse(d["retire_setting"])

    def test_harm_needs_lb_above_zero(self):
        self.assertEqual(decide(0.0725, 0.02866, confirmatory=False, n_tests=37)["strength"], "nominal")
        self.assertEqual(decide(0.30125, 0.03884, confirmatory=False, n_tests=37)["strength"], "fw")
        self.assertTrue(decide(0.30125, 0.03884, confirmatory=False, n_tests=37)["retire_setting"])


class Multiplicity(unittest.TestCase):
    def test_bonferroni_z_for_37_tests(self):
        self.assertAlmostEqual(bonferroni_z(37), 3.0, delta=0.01)
        self.assertAlmostEqual(bonferroni_z(1), 1.645, delta=0.001)

    def test_holm_step_down(self):
        out = holm({"a": 0.01, "b": 0.03, "c": 0.04})
        self.assertEqual(out, {"a": True, "b": False, "c": False})
        self.assertEqual(holm({"a": 0.01, "b": 0.02, "c": 0.04}), {"a": True, "b": True, "c": True})

    def test_one_sided_p_sign(self):
        self.assertLess(one_sided_p(-0.0065625, 0.003266973150650793), 0.05)
        self.assertGreater(one_sided_p(0.01, 0.01), 0.5)


class EarlyNaked(unittest.TestCase):
    def test_mcnemar(self):
        self.assertEqual(mcnemar_exact(3, 2), 1.0)
        self.assertAlmostEqual(mcnemar_exact(10, 14), 0.5413, places=4)
        self.assertAlmostEqual(mcnemar_exact(20, 23), 0.7608, places=4)
        self.assertLess(mcnemar_exact(45, 91), 0.001)

    def test_sc35_plus_one_is_noise_and_only_a_flag(self):
        e = early_noninferiority(3, 2, 800)
        self.assertAlmostEqual(e["diff"], 1 / 800)
        self.assertEqual(e["mcnemar_p"], 1.0)
        self.assertNotIn("kill", e)

    def test_clustered_se_uses_seed_means(self):
        e = early_noninferiority(2, 0, 8, seed_means=[0.5, 0.0])
        self.assertAlmostEqual(e["se"], 0.25)


class History(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        h = history()
        cls.ex = by_sc(h["exploration_65m"])
        cls.conf = by_sc(h["confirmatory"])

    def test_every_historical_decision_is_kept_verbatim(self):
        doc = json.loads((REPO / "docs" / "tank" / "eval" / "history_sc2_sc38.json").read_text())
        for e in doc["candidates"]:
            self.assertEqual(self.ex[e["sc"]]["historical_decision"], e["historical_decision"])
        self.assertEqual(len(self.ex), 37)

    def test_sc27_no_op_is_implementation_null_and_its_pass_test_invalid(self):
        d = self.ex[27]
        self.assertEqual(d["label"], "II")
        self.assertEqual(d["historical_decision"], "PASS-as-tie")
        self.assertIn("a tie or null was read as a pass", d["test_invalid"])
        self.assertFalse(d["promotable"])

    def test_sc35_exploration_kill_was_test_invalid_but_not_certified(self):
        d = self.ex[35]
        self.assertEqual(d["label"], "I")
        self.assertTrue(d["nominal_better"])
        self.assertTrue(any("McNemar p 1.00" in t for t in d["test_invalid"]))
        self.assertFalse(d["promotable"])

    def test_sc35_confirm_is_supported_helpful(self):
        d = self.conf[35]
        self.assertEqual(d["label"], "S+")
        self.assertTrue(d["promotable"])
        self.assertEqual(d["test_invalid"], [])

    def test_sc36_sc38_early_improvement_is_not_supported(self):
        for sc in (36, 38):
            self.assertTrue(any("p 0.54" in t for t in self.ex[sc]["test_invalid"]), sc)
        self.assertIn("early-naked bar forced identical by design", self.ex[38]["test_invalid"])
        self.assertIn("early-naked bar forced identical by design", self.ex[37]["test_invalid"])

    def test_evaluation_doc_table_is_the_generated_table(self):
        doc = (REPO / "docs" / "tank" / "EVALUATION.md").read_text()
        table = doc.split("<!-- relabel-table:begin -->\n", 1)[1].split("\n<!-- relabel-table:end -->", 1)[0]
        self.assertEqual(table, markdown(history()))

    def test_harm_and_inconclusive_counts(self):
        fw = sorted(s for s, d in self.ex.items() if d["label"] == "H" and d["strength"] == "fw")
        nom = sorted(s for s, d in self.ex.items() if d["label"] == "H" and d["strength"] == "nominal")
        inc = [s for s, d in self.ex.items() if d["label"] == "I" and d["place"] == "inconclusive"]
        self.assertEqual(fw, [4, 8, 21])
        self.assertEqual(nom, [6, 20, 25, 26])
        self.assertEqual(len(inc), 28)
        self.assertFalse(any(d["closes_family"] for d in self.ex.values() if d["label"] == "I"))


class Streams(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.reg = t / "reg.json"
        self.reg.write_text(json.dumps({"bases": [
            {"base": 1, "status": "exploration", "use": "x"},
            {"base": 2, "status": "confirmatory_consumed", "use": "x"},
            {"base": 3, "status": "reserved_confirmatory", "use": "x"},
        ]}))
        self.cand, self.ref = t / "c.js", t / "r.js"
        self.cand.write_text("c")
        self.ref.write_text("r")
        self.sha = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.cand, self.ref)}

    def tearDown(self):
        self.tmp.cleanup()

    def prereg(self, **kw):
        p = Path(self.tmp.name) / "prereg.json"
        doc = {"seed_base": 3, "candidate_sha256": self.sha[self.cand], "reference_sha256": self.sha[self.ref]}
        doc.update(kw)
        p.write_text(json.dumps(doc))
        return str(p)

    def check(self, base, prereg=None, allow=False):
        return check_stream(base, str(self.cand), str(self.ref), prereg, allow, registry=self.reg)

    def test_statuses(self):
        self.assertEqual(self.check(1), "exploration")
        self.assertEqual(self.check(9), "unregistered")
        with self.assertRaises(SystemExit):
            self.check(2)
        self.assertEqual(self.check(2, allow=True), "confirmatory_consumed")

    def test_reserved_confirmatory_needs_matching_bytes(self):
        with self.assertRaises(SystemExit):
            self.check(3)
        with self.assertRaises(SystemExit):
            self.check(3, prereg=self.prereg(candidate_sha256="0" * 64))
        with self.assertRaises(SystemExit):
            self.check(3, prereg=self.prereg(seed_base=4))
        self.assertEqual(self.check(3, prereg=self.prereg()), "reserved_confirmatory")

    def test_repo_registry_protects_75m_and_73m(self):
        reg = json.loads((REPO / "docs" / "tank" / "SEED_REGISTRY.json").read_text())
        st = {e["base"]: e["status"] for e in reg["bases"]}
        self.assertEqual(st[75_000_000], "confirmatory_consumed")
        self.assertEqual(st[73_000_000], "confirmatory_consumed")
        self.assertEqual(st[74_000_000], "exploration")
        self.assertEqual(st[65_000_000], "exploration")
        self.assertEqual(st[76_000_000], "confirmatory_consumed")
        self.assertEqual(st[77_000_000], "confirmatory_consumed")
        self.assertEqual(st[78_000_000], "confirmatory_consumed")
        self.assertEqual(st[79_000_000], "confirmatory_consumed")
        self.assertEqual(st[80_000_000], "confirmatory_consumed")
        self.assertEqual(st[81_000_000], "confirmatory_consumed")
        self.assertEqual(st[82_000_000], "confirmatory_consumed")
        self.assertEqual(st[83_000_000], "confirmatory_consumed")
        self.assertEqual(st[84_000_000], "confirmatory_consumed")
        self.assertEqual(st[85_000_000], "confirmatory_consumed")
        use84 = next(e["use"] for e in reg["bases"] if e["base"] == 84_000_000)
        for token in (
            "sc49 vs sc1",
            "51a1ccc1754881ffb1ea724101fe21749c21a3ff",
            "3d98b6be1b2c629e40a5f7f33b1f2930d17ddb46",
            "87a31326de3efc64d47aa37d75f9817aefef1a4ca1c06afdacb5b802179598ba",
            "docs/tank/traces/sc49_2026-11-10/verdict.json",
            "+0.03512345535327425",
            "Primary label H",
        ):
            self.assertIn(token, use84)
        use85 = next(e["use"] for e in reg["bases"] if e["base"] == 85_000_000)
        for token in (
            "sc50 vs sc1",
            "2f6ce4a93615e4d16aabc6fe3a8e93683df55990",
            "9a86e0ea20758999792b23805bbe554c5aeb3596",
            "8647d6369139d95aab8f56c9ae234c3654ba96da00a4621c1c94a33d990641c6",
            "docs/tank/traces/sc50_2026-11-10/verdict.json",
            "+0.003859831297459298",
            "Primary label H",
        ):
            self.assertIn(token, use85)
        self.assertNotIn("sc50", use84)
        use83 = next(e["use"] for e in reg["bases"] if e["base"] == 83_000_000)
        for token in (
            "sc48 vs sc1",
            "df4813293cf36aeae7a55057e7afaa164c730028",
            "33a9ed7b56492cb36a6b36a0bc58f0dde092121f",
            "65a85de4281585ce4e7632c581eab352ad8557465a670099893eb25b45723e2e",
            "docs/tank/traces/sc48_2026-11-10/verdict.json",
            "+0.09861557049566462",
            "Primary label H",
        ):
            self.assertIn(token, use83)
        use82 = next(e["use"] for e in reg["bases"] if e["base"] == 82_000_000)
        for token in (
            "sc47 vs sc1",
            "217430c611d7266580144f08e7bc7d8961e9a4d9",
            "6dbd16a5b91c27771e392aa091dd289ee99a1731",
            "0058bc20f5458a41e54a8139e9c0fe764d0dda30be433d630c81dc79d189949b",
            "docs/tank/traces/sc47_2026-11-10/verdict.json",
            "Primary label H",
        ):
            self.assertIn(token, use82)
        self.assertNotIn("sc48", use82)
        self.assertNotIn("sc49", use82)
        self.assertIn("PR #192", reg["verified"])
        self.assertNotIn("82M is missing", json.dumps(reg))
        self.assertNotIn("82_000_000 is missing", json.dumps(reg))


if __name__ == "__main__":
    unittest.main()
