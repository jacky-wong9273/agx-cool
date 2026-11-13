"""Later official own-seat exports (2026-11-06 to 2026-11-09), which have no public replay."""

import unittest

from tank.sim import exports
from tank.sim import rules as R


class LaterExports(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = exports.run()
        cls.tot = cls.report["totals"]
        if not cls.tot.get("exports"):
            need = ", ".join(sorted({s["fetch"] for s in cls.report["sources"]}))
            raise unittest.SkipTest(f"no export commit is in this clone; git fetch origin {need}")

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
        self.assertGreater(t["solo.equal"], 0.97 * t["solo.compared"])

    def test_solo_replay_notices_a_wrong_constant(self):
        for name, value in (("MOVE_TICKS", 4), ("FIRE_COOLDOWN", 6), ("DECISION_GAP", 3), ("MAX_BOUNCES", 1)):
            old = getattr(R, name)
            setattr(R, name, value)
            try:
                t = exports.run()["totals"]
            finally:
                setattr(R, name, old)
            self.assertGreater(t.get("solo.unexplained", 0), 0, name)


if __name__ == "__main__":
    unittest.main()
