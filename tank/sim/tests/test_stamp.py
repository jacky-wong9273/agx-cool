"""The rule ledger and the validation stamp stay true to the code."""

import os
import unittest

from tank.sim import stamp, validate


class Ledger(unittest.TestCase):
    def test_every_rule_names_tests_that_exist_and_every_variant_has_one_owner(self):
        self.assertEqual(validate.ledger_problems(), [])


@unittest.skipIf(os.environ.get("TANK_SIM_VALIDATING"), "the stamp is being rewritten by tank.sim.validate")
class Stamp(unittest.TestCase):
    def test_the_engine_is_the_one_that_was_validated(self):
        st = stamp.load()
        self.assertIsNotNone(st, "run python3 -m tank.sim.validate --stamp")
        self.assertEqual(st["engine_sha256"], stamp.engine_sha(), "engine files changed: run python3 -m tank.sim.validate --stamp")
        self.assertTrue(st["passed"], st["failed"])

    def test_reference_games_play_the_same_on_this_machine(self):
        self.assertEqual(stamp.check(play=True)["problems"], [])


if __name__ == "__main__":
    unittest.main()
