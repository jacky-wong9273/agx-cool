"""Early-naked definition used by the sc2 dig. No engine, no node."""

from __future__ import annotations

import unittest

from tank.scripted.harness import EarlyNaked, early_naked_snapshot


def snap(tick, hp=1, shield=0, stars=0, cell=(10, 10)):
    return {"tick": tick, "hp": hp, "shieldHp": shield, "stars": stars, "cell": list(cell), "deaths": 0}


class EarlyNakedDef(unittest.TestCase):
    def test_boundary(self):
        self.assertTrue(early_naked_snapshot(snap(399)))
        self.assertTrue(early_naked_snapshot(snap(0, cell=(14, 10))))
        self.assertTrue(early_naked_snapshot(snap(10, cell=(6, 10))))
        self.assertFalse(early_naked_snapshot(snap(400)))
        self.assertFalse(early_naked_snapshot(snap(100, hp=2)))
        self.assertFalse(early_naked_snapshot(snap(100, shield=1)))
        self.assertFalse(early_naked_snapshot(snap(100, stars=1)))
        self.assertFalse(early_naked_snapshot(snap(100, cell=(15, 10))))
        self.assertFalse(early_naked_snapshot(None))
        self.assertFalse(early_naked_snapshot({"tick": 10, "hp": 1, "shieldHp": 0, "stars": 0, "cell": None}))

    def test_first_death_uses_the_previous_decision(self):
        t = EarlyNaked()
        t.see({"tick": 164, "me": {"hp": 1, "shieldHp": 0, "stars": 0, "cell": [9, 9], "deaths": 0}})
        t.see({"tick": 190, "me": {"hp": 3, "shieldHp": 0, "stars": 0, "cell": [18, 2], "deaths": 1}})
        self.assertTrue(t.flag)
        t.see({"tick": 400, "me": {"hp": 1, "shieldHp": 0, "stars": 2, "cell": [10, 10], "deaths": 1}})
        t.see({"tick": 420, "me": {"hp": 3, "shieldHp": 0, "stars": 2, "cell": [1, 1], "deaths": 2}})
        self.assertTrue(t.flag)

    def test_later_death_does_not_create_the_flag(self):
        t = EarlyNaked()
        t.see({"tick": 500, "me": {"hp": 1, "shieldHp": 0, "stars": 3, "cell": [10, 10], "deaths": 0}})
        t.see({"tick": 530, "me": {"hp": 3, "shieldHp": 0, "stars": 3, "cell": [2, 2], "deaths": 1}})
        self.assertFalse(t.flag)

    def test_skill_before_death_counts_a_cast_this_life(self):
        t = EarlyNaked()
        t.see({"tick": 40, "me": {"hp": 3, "shieldHp": 0, "stars": 0, "cell": [14, 13], "deaths": 0}})
        t.note({"commands": [{"type": "turn"}, {"type": "skill"}]})
        t.see({"tick": 164, "me": {"hp": 1, "shieldHp": 0, "stars": 0, "cell": [9, 9], "deaths": 0}})
        t.note({"commands": [{"type": "fire"}]})
        t.see({"tick": 190, "me": {"hp": 3, "shieldHp": 0, "stars": 0, "cell": [18, 2], "deaths": 1}})
        self.assertTrue(t.flag)
        self.assertTrue(t.skill_before)

    def test_skill_after_the_death_does_not_count(self):
        t = EarlyNaked()
        t.see({"tick": 164, "me": {"hp": 1, "shieldHp": 0, "stars": 0, "cell": [9, 9], "deaths": 0}})
        t.note({"commands": [{"type": "fire"}]})
        t.see({"tick": 190, "me": {"hp": 3, "shieldHp": 0, "stars": 0, "cell": [18, 2], "deaths": 1}})
        t.note({"commands": [{"type": "skill"}]})
        self.assertTrue(t.flag)
        self.assertFalse(t.skill_before)

    def test_finish_covers_a_death_with_no_later_decision(self):
        t = EarlyNaked()
        t.see({"tick": 120, "me": {"hp": 1, "shieldHp": 0, "stars": 0, "cell": [10, 12], "deaths": 0}})
        t.finish(1)
        self.assertTrue(t.flag)


if __name__ == "__main__":
    unittest.main()
