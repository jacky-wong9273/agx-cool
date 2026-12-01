"""Decision cadence, command slots and packet handling through the real queue (official text S2, S3, S7)."""

import unittest

from tank.sim.tests.util import BOMB, FIRE, GO, LEFT, RIGHT, SKILL, WAIT, aim, arena, drive, events

# Seed 0 on a blank 17x17 field: seat 0 at (2,2) facing east, seat 1 at (14,2) facing south,
# seat 2 at (14,14) facing west, seat 3 at (2,14) facing north.


def P(*commands, **kw):
    return {"commands": list(commands), **kw}


class Cadence(unittest.TestCase):
    def test_first_call_is_tick_one_and_carries_first_and_map(self):
        a = arena(forced=False)
        self.assertEqual(a.frame()["tick"], 0)
        obs = a.begin()
        self.assertEqual(sorted(obs), [0, 1, 2, 3])
        for o in obs.values():
            self.assertTrue(o["first"])
            self.assertEqual(o["tick"], 1)
            self.assertIn("map", o)
            self.assertIsNone(o["me"]["skill"])
        a.finish({s: {} for s in obs})
        o = a.begin()
        self.assertEqual(o, {}, "nobody is due one tick after a call")

    def test_gap_of_two_ticks_with_empty_queues(self):
        a = arena(forced=False)
        calls = drive(a, {}, 9)
        self.assertEqual(calls[0], [1, 3, 5, 7, 9])

    def test_a_seat_is_not_called_while_its_queue_holds_commands(self):
        a = arena(forced=False)
        calls = drive(a, {1: {0: P(WAIT, WAIT, WAIT, WAIT, WAIT)}}, 9)
        # five hull commands take ticks 1..5; the queue is empty when tick 6 begins
        self.assertEqual(calls[0], [1, 6, 8])
        self.assertEqual(calls[1], [1, 3, 5, 7, 9])

    def test_second_observation_has_no_map_and_first_is_false(self):
        a = arena(forced=False)
        drive(a, {}, 2)
        o = a.begin()[0]
        self.assertFalse(o["first"])
        self.assertNotIn("map", o)
        self.assertEqual(o["me"]["skill"], "shield")


class Slots(unittest.TestCase):
    def test_turn_then_go_takes_two_ticks(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(RIGHT, GO)}}, 1)
        t = a.tanks[0]
        self.assertEqual((t.hull, t.moving), (2, False))
        drive(a, {}, 1)
        self.assertEqual((t.moving, t.progress, (t.tx, t.ty)), (True, 1, (2, 3)))

    def test_boost_makes_the_first_turn_free(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(SKILL, loadout="boost")}, 3: {0: P(RIGHT, GO)}}, 3)
        t = a.tanks[0]
        self.assertEqual((t.hull, t.moving, t.total), (2, True, 2))
        self.assertEqual(a.cover["queue.boost_free_turn"], 1)

    def test_boost_frees_only_the_first_turn(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(SKILL, loadout="boost")}, 3: {0: P(RIGHT, RIGHT, GO)}}, 3)
        t = a.tanks[0]
        self.assertEqual((t.hull, t.moving), (3, False), "two turns fit, the go waits")
        drive(a, {}, 1)
        self.assertTrue(t.moving)

    def test_hull_and_crew_slots_are_independent(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(aim(0), GO)}}, 1)
        t = a.tanks[0]
        self.assertEqual((t.turret, t.moving), (0, True))

    def test_one_crew_command_per_tick(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(aim(0), FIRE)}}, 1)
        self.assertEqual(events(a, "shot"), [])
        drive(a, {}, 1)
        self.assertEqual([e["dir"] for e in events(a, "shot", 2)], [0])

    def test_crew_commands_run_while_the_tank_moves(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(GO, aim(4), aim(5))}}, 2)
        t = a.tanks[0]
        self.assertTrue(t.moving)
        self.assertEqual(t.turret, 5)

    def test_a_blocked_hull_head_holds_back_the_commands_behind_it(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(GO, GO, FIRE)}}, 3)
        self.assertEqual(events(a, "shot"), [], "fire sits behind the second go")
        drive(a, {}, 1)
        self.assertEqual(len(events(a, "shot", 4)), 1, "the move ended on tick 3; go and fire both run on tick 4")
        self.assertEqual((a.tanks[0].tx, a.tanks[0].moving), (4, True))

    def test_a_crew_head_is_not_blocked_by_movement(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(GO, FIRE, GO)}}, 1)
        self.assertEqual(len(events(a, "shot", 1)), 1)

    def test_a_rejected_command_still_uses_its_slot(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(FIRE, FIRE, aim(6))}}, 2)
        self.assertEqual([(e["command"], e["reason"]) for e in events(a, "rejected", 2)], [("fire", "fire_cooldown")])
        self.assertEqual(a.tanks[0].turret, 3, "aim waits for tick 3")
        drive(a, {}, 1)
        self.assertEqual(a.tanks[0].turret, 6)

    def test_wait_uses_the_hull_slot(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(WAIT, GO)}}, 1)
        self.assertFalse(a.tanks[0].moving)
        drive(a, {}, 1)
        self.assertTrue(a.tanks[0].moving)

    def test_turn_left_and_right(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(LEFT), 1: P(RIGHT)}}, 1)
        self.assertEqual((a.tanks[0].hull, a.tanks[1].hull), (0, 3))

    def test_go_priority_rotates_with_the_tick(self):
        # Seats 0 and 1 both drive into (8, 2). Priority is (seat - tick) % 4, smaller first.
        for tick_, winner in ((1, 1), (2, 0)):
            a = arena(forced=False)
            a.tanks[0].cx = a.tanks[0].tx = 7
            a.tanks[1].cx = a.tanks[1].tx = 9
            a.tanks[1].hull = 3
            packet = P(GO) if tick_ == 1 else P(WAIT, GO)
            drive(a, {1: {0: packet, 1: packet}}, tick_)
            self.assertTrue(a.tanks[winner].moving, f"tick {tick_}")
            self.assertEqual([(e["seat"], e["reason"]) for e in events(a, "rejected")], [(1 - winner, "blocked_tank")])


class PacketHandling(unittest.TestCase):
    def test_default_and_unknown_loadout_select_shield_and_are_recorded_as_not_accepted(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(), 1: P(loadout="laser"), 2: P(loadout="pierce"), 3: P(loadout=None)}}, 1)
        self.assertEqual([t.skill for t in a.tanks], ["shield", "shield", "pierce", "shield"])
        self.assertEqual([e["accepted"] for e in events(a, "loadout")], [False, False, True, False])

    def test_a_fault_empties_the_queue_drops_speech_and_loadout_and_is_not_a_forfeit(self):
        a = arena(forced=False)
        bad = {"commands": [GO, {"type": "aim", "dir": 8}], "speech": ["hi"], "loadout": "boost"}
        calls = drive(a, {1: {0: bad}}, 3)
        t = a.tanks[0]
        self.assertEqual((t.faults, t.skill, t.moving, t.left), (1, "shield", False, False))
        self.assertEqual(events(a, "speech"), [])
        self.assertEqual(events(a, "rejected"), [], "a parse fault is not an in-game rejection")
        self.assertEqual(calls[0], [1, 3], "the next eligible call continues")

    def test_loadout_key_after_the_first_call_is_a_fault(self):
        a = arena(forced=False)
        drive(a, {3: {0: P(GO, loadout="boost")}}, 3)
        self.assertEqual((a.tanks[0].faults, a.tanks[0].moving), (1, False))

    def test_none_is_a_fault(self):
        a = arena(forced=False)
        a.begin()
        a.finish({0: None, 1: {}, 2: {}, 3: {}})
        self.assertEqual([t.faults for t in a.tanks], [1, 0, 0, 0])

    def test_speech_limit_per_seat(self):
        a = arena(forced=False)
        drive(a, {t: {0: P(speech=["x"])} for t in range(1, 80, 2)}, 79)
        self.assertEqual(len(events(a, "speech")), 32)

    def test_bomb_and_skill_are_crew_commands_and_a_waiting_crew_head_blocks_the_hull_command_behind_it(self):
        a = arena(forced=False)
        drive(a, {1: {0: P(BOMB, SKILL, GO)}}, 1)
        self.assertEqual(len(a.bombs), 1)
        self.assertEqual(a.tanks[0].effects, {})
        self.assertFalse(a.tanks[0].moving, "skill waits for the crew slot, so go is not reached")
        drive(a, {}, 1)
        self.assertIn("shield", a.tanks[0].effects)
        self.assertTrue(a.tanks[0].moving)


if __name__ == "__main__":
    unittest.main()
