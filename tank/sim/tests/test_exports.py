"""Official own-seat exports (2026-10-14 to 2026-11-09): solo replay, respawn cells, strategy files."""

import unittest

from tank.sim import exports
from tank.sim import rules as R


def need() -> str:
    return ", ".join(sorted({s[3] for s in exports.SOURCES}))


class ExportsWithoutReplays(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = exports.run()
        cls.tot = cls.report["totals"]
        if not cls.tot.get("exports"):
            raise unittest.SkipTest(f"no export commit is in this clone; git fetch origin {need()}")

    def test_every_map_and_spawn_follows_from_the_seed(self):
        n = self.tot["exports"]
        self.assertEqual(self.tot["map_from_seed"], n)
        self.assertEqual(self.tot["spawn_rule"], n)

    def test_observations_keep_the_format_of_the_replay_corpus(self):
        self.assertEqual(self.tot["exports_without_format_fault"], self.tot["exports"])
        self.assertEqual(self.tot["first_call_tick_1"], self.tot["exports"])
        self.assertEqual(self.tot["min_call_gap_at_least_2"], self.tot["exports"])

    def test_solo_replay_leaves_nothing_unexplained(self):
        t = self.tot
        self.assertEqual(t["solo.compared"], t["observations"])
        self.assertEqual(t.get("solo.unexplained", 0), 0, [e for e in self.report["exports"] if e.get("examples")][:2])
        self.assertEqual(t["solo.equal"] + t["solo.differs_after_outside_event"], t["solo.compared"])
        # a sanity bound, not a rule: the check would say little if most calls were copied from the recording.
        # 54,843 of 56,558 calls (96.97%) are equal on the 235 exports of the export-only directories.
        self.assertGreater(t["solo.equal"], 0.95 * t["solo.compared"])

    def test_solo_replay_notices_a_wrong_constant(self):
        for name, value in (("MOVE_TICKS", 4), ("FIRE_COOLDOWN", 6), ("DECISION_GAP", 3), ("MAX_BOUNCES", 1)):
            old = getattr(R, name)
            setattr(R, name, value)
            try:
                t = exports.run(later_only=True)["totals"]
            finally:
                setattr(R, name, old)
            self.assertGreater(t.get("solo.unexplained", 0), 0, name)


class Respawns(unittest.TestCase):
    def test_every_recorded_respawn_is_where_the_search_puts_it(self):
        rep = exports.respawns()
        t = rep["totals"]
        if not t.get("respawns"):
            self.skipTest(f"no export commit is in this clone; git fetch origin {need()}")
        self.assertEqual(t["on_spawn_cell"] + t.get("off_spawn_cell", 0), t["respawns"])
        self.assertNotIn("event_cell_differs_from_me.cell", t)
        # away from the spawn cell the default order must explain every case
        self.assertEqual(t.get("off_spawn.agrees.xy", 0), t.get("off_spawn_cell", 0))
        for case in rep["off_spawn"]:
            self.assertIn("xy", case["agrees"], case)
        if t["exports"] >= 285:
            self.assertEqual((t["respawns"], t["off_spawn_cell"]), (516, 1))
            self.assertEqual((t["off_spawn.differs.yx"], t["off_spawn.differs.insertion"]), (1, 1))


class ShellOrder(unittest.TestCase):
    def test_equal_distance_shells_are_in_the_order_of_the_engine_key(self):
        t = exports.shell_order()["totals"]
        if not t.get("observations"):
            self.skipTest(f"no export commit is in this clone; git fetch origin {need()}")
        self.assertEqual(t["pairs_out_of_order.double_unrounded"], 0)
        self.assertEqual(t.get("exact_ties.double_unrounded.contradicts", 0), 0)
        if t["observations"] >= 100000:
            self.assertEqual((t["exact_ties"], t["exact_ties.double_unrounded.agrees"]), (9, 9))
            self.assertEqual(t["exact_ties.double_rounded.contradicts"], 9)


class StrategyFiles(unittest.TestCase):
    def test_the_file_an_export_names_returns_the_recorded_packets(self):
        rep = exports.policies(quickjs_too=False)
        t = rep["totals"]
        if not t.get("exports_with_a_matching_file"):
            self.skipTest(f"no export commit is in this clone; git fetch origin {need()}")
        self.assertEqual(t["node_equal"], t["rows"])
        self.assertEqual(t["node_exports_equal"], t["exports_with_a_matching_file"])
        self.assertGreater(t["rows"], 2000)


if __name__ == "__main__":
    unittest.main()
