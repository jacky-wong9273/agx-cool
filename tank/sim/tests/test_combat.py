"""Movement, shells, terrain, bombs and skills on hand-made fields (official text S3, S13)."""

import unittest

from tank.sim.arena import Shell
from tank.sim.tests.util import BOMB, FIRE, GO, SKILL, arena, blank, events, park, put, tick


def duel(g=None, a_xy=(5, 5), a_turret=2, b_xy=None, **kw):
    a = arena(g, **kw)
    park(a, 0, 1) if b_xy else park(a, 0)
    put(a, 0, *a_xy, hull=1, turret=a_turret)
    if b_xy:
        put(a, 1, *b_xy, hull=0)
    return a


def add_shell(a, owner, x2, y2, d, bounces=0):
    sh = Shell()
    sh.id, sh.owner, sh.x, sh.y, sh.px, sh.py, sh.dir = a._id(), owner, x2, y2, x2, y2, d
    sh.kind, sh.damage, sh.pierce, sh.bounces, sh.dead = "std", 1, 0, bounces, False
    a.shells.append(sh)
    return sh


class Movement(unittest.TestCase):
    def test_progress_and_position(self):
        a = duel()
        t = a.tanks[0]
        tick(a, {0: [GO]})
        self.assertEqual((t.moving, t.progress, t.total), (True, 1, 3))
        self.assertAlmostEqual(t.pos()[0], 5.5 + 1 / 3)
        self.assertEqual(t.near(), (5, 5))
        tick(a)
        self.assertEqual(t.near(), (6, 5), "nearest cell switches when 2*progress >= total")
        tick(a)
        self.assertEqual((t.moving, (t.cx, t.cy)), (False, (6, 5)))

    def test_boost_moves_in_two_ticks_and_switches_cell_at_once(self):
        a = duel()
        t = a.tanks[0]
        t.effects["boost"] = 40
        tick(a, {0: [GO]})
        self.assertEqual((t.total, t.pos()[0], t.near()), (2, 6.0, (6, 5)))
        tick(a)
        self.assertFalse(t.moving)

    def test_a_move_keeps_its_length_when_boost_runs_out(self):
        a = duel()
        t = a.tanks[0]
        t.effects["boost"] = 1
        tick(a, {0: [GO]})
        self.assertNotIn("boost", t.effects)
        self.assertEqual(t.total, 2)
        tick(a)
        self.assertFalse(t.moving)

    def test_go_is_rejected_by_terrain_and_by_a_tank(self):
        for tile in "sbmw":
            g = blank()
            g[5][6] = tile
            a = duel(g)
            tick(a, {0: [GO]})
            self.assertEqual([e["reason"] for e in events(a, "rejected")], ["blocked_terrain"], tile)
        a = duel(b_xy=(6, 5))
        tick(a, {0: [GO]})
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["blocked_tank"])

    def test_grass_is_passable(self):
        g = blank()
        g[5][6] = "g"
        a = duel(g)
        tick(a, {0: [GO]})
        self.assertTrue(a.tanks[0].moving)

    def test_go_is_rejected_by_a_destination_cell_of_a_moving_tank(self):
        a = duel(b_xy=(6, 6))
        tick(a, {1: [GO]})  # seat 1 heads north into (6, 5)
        tick(a, {0: [GO]})
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["blocked_tank"])

    def test_go_is_rejected_by_the_cell_a_tank_is_leaving(self):
        a = duel(b_xy=(6, 5))
        tick(a, {1: [GO]})
        tick(a, {0: [GO]})
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["blocked_tank"])

    def test_out_of_bounds(self):
        a = duel(blank(border="."), a_xy=(16, 5))
        tick(a, {0: [GO]})
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["out_of_bounds"])


class Shells(unittest.TestCase):
    def test_adjacent_target_is_hit_in_the_firing_tick(self):
        a = duel(b_xy=(6, 5))
        tick(a, {0: [FIRE]})
        self.assertEqual(a.tanks[1].hp, 2)
        self.assertEqual([(e["shooter"], e["target"], e["x"], e["y"]) for e in events(a, "hit")], [(0, 1, 6.5, 5.5)])

    def test_a_shell_covers_one_cell_per_tick(self):
        a = duel(b_xy=(8, 5))
        tick(a, {0: [FIRE]}, 2)
        self.assertEqual((a.tanks[1].hp, a.shells[0].x / 2), (3, 7.5))
        tick(a)
        self.assertEqual(a.tanks[1].hp, 2)

    def test_hitbox_is_strict(self):
        # The shell crosses x = 8.5 on y = 5.5 in tick 3. The target leaves (8, 5) northwards.
        for go_tick, boost, hit in ((3, False, True), (2, False, False), (3, True, False)):
            a = duel(b_xy=(8, 5))
            if boost:
                a.tanks[1].effects["boost"] = 40
            for t in (1, 2, 3):
                tick(a, {0: [FIRE] if t == 1 else [], 1: [GO] if t == go_tick else []})
            self.assertEqual(a.tanks[1].hp == 2, hit, f"go at {go_tick}, boost {boost}: offset must be < 0.45")

    def test_shell_starts_at_the_nearest_cell_of_a_moving_tank(self):
        # Fire is applied before movement advances, so the nearest cell is the one after the previous tick.
        for fire_tick, x in ((2, 5.5), (3, 6.5)):
            a = duel(a_turret=0)
            for t in (1, 2, 3):
                tick(a, {0: [GO] if t == 1 else [FIRE] if t == fire_tick else []})
            self.assertEqual((events(a, "shot")[0]["x"], events(a, "shot")[0]["y"]), (x, 5.5), fire_tick)

    def test_straight_shell_stops_at_steel(self):
        a = duel(a_turret=0)
        tick(a, {0: [FIRE]}, 6)
        self.assertEqual([(e["x"], e["y"], e["tile"]) for e in events(a, "blocked")], [(5.5, 1.0, "s")])
        self.assertEqual(a.shells, [])

    def test_brick_takes_two_hits_mound_one_and_water_none(self):
        g = blank()
        g[3][5] = "b"
        a = duel(g, a_turret=0)
        tick(a, {0: [FIRE]}, 6)
        self.assertEqual((a.grid[3][5], a.brick_hp[(5, 3)], a.map_version), ("b", 1, 1))
        tick(a, {0: [FIRE]}, 6)
        self.assertEqual((a.grid[3][5], a.map_version), (".", 2))
        self.assertEqual([e["type"] for e in events(a) if e["type"].startswith("terrain")], ["terrain_damaged", "terrain_destroyed"])
        g = blank()
        g[3][5] = "m"
        a = duel(g, a_turret=0)
        tick(a, {0: [FIRE]}, 3)
        self.assertEqual(a.grid[3][5], ".")
        g = blank()
        g[3][5] = "w"
        g[2][5] = "b"
        a = duel(g, a_turret=0)
        tick(a, {0: [FIRE]}, 4)
        self.assertEqual((a.grid[3][5], a.brick_hp.get((5, 2))), ("w", 1))

    def test_diagonal_shell_reflects_the_blocked_axis(self):
        a = duel(a_xy=(5, 3), a_turret=1)
        tick(a, {0: [FIRE]}, 3)
        self.assertEqual([(e["x"], e["y"], e["dir"]) for e in events(a, "ricochet")], [(8.0, 1.0, 3)])
        self.assertEqual(a.shells[0].bounces, 1)

    def test_diagonal_shell_into_a_corner_reverses(self):
        a = duel(a_xy=(13, 3), a_turret=1)
        put(a, 1, 8, 12)
        tick(a, {0: [FIRE]}, 3)
        self.assertEqual([(e["x"], e["y"], e["dir"]) for e in events(a, "ricochet")], [(16.0, 1.0, 5)])

    def test_diagonal_shell_on_an_isolated_steel_corner_reverses(self):
        g = blank()
        g[2][8] = "s"
        a = duel(g, a_turret=1)
        tick(a, {0: [FIRE]}, 3)
        self.assertEqual([(e["x"], e["y"], e["dir"]) for e in events(a, "ricochet")], [(8.0, 3.0, 5)])

    def test_third_steel_contact_ends_the_shell(self):
        a = duel(a_xy=(5, 3), a_turret=1)
        tick(a, {0: [FIRE]})
        a.shells[0].bounces = 2
        tick(a, n=2)
        self.assertEqual([e["tile"] for e in events(a, "blocked")], ["bounce_limit"])

    def test_two_solid_cells_at_a_corner_block_a_diagonal_shell(self):
        g = blank()
        g[5][6] = g[4][5] = "b"
        a = duel(g, a_turret=1)
        tick(a, {0: [FIRE]})
        self.assertEqual(a.shells, [])
        self.assertEqual((a.brick_hp[(6, 5)], a.brick_hp[(5, 4)]), (1, 1))

    def test_one_solid_cell_at_a_corner_lets_a_diagonal_shell_pass(self):
        g = blank()
        g[5][6] = "b"
        a = duel(g, a_turret=1)
        tick(a, {0: [FIRE]})
        self.assertEqual(len(a.shells), 1)
        self.assertEqual(a.brick_hp, {})

    def test_steel_and_brick_corner_reflects_and_spares_the_brick(self):
        for steel, brick in (((6, 5), (5, 4)), ((5, 4), (6, 5))):
            g = blank()
            g[steel[1]][steel[0]] = "s"
            g[brick[1]][brick[0]] = "b"
            a = duel(g, a_turret=1)
            tick(a, {0: [FIRE]})
            self.assertEqual(a.brick_hp, {})
            self.assertEqual([(e["x"], e["y"], e["dir"]) for e in events(a, "ricochet")], [(6.0, 5.0, 5)])

    def test_a_reflected_shell_can_hit_its_owner_and_the_damage_is_not_credited(self):
        g = blank()
        g[5][6] = g[4][5] = "s"
        a = duel(g, a_turret=1)
        tick(a, {0: [FIRE]})
        self.assertEqual([(e["shooter"], e["target"]) for e in events(a, "hit")], [(0, 0)])
        self.assertEqual((a.tanks[0].hp, a.tanks[0].damage), (2, 0))

    def test_an_unreflected_shell_passes_through_its_owner(self):
        a = duel()
        add_shell(a, 0, 2 * 3 + 1, 11, 2)
        tick(a, n=3)
        self.assertEqual(a.tanks[0].hp, 3)

    def test_head_on_shells_cancel(self):
        a = duel(a_xy=(4, 5), b_xy=(9, 5))
        a.tanks[1].turret = 6
        tick(a, {0: [FIRE], 1: [FIRE]}, 3)
        self.assertEqual(a.shells, [])
        self.assertEqual([(e["x"], e["y"]) for e in events(a, "clash")], [(7.0, 5.5)])
        self.assertEqual([t.hp for t in a.tanks[:2]], [3, 3])

    def test_shells_that_swap_positions_cancel(self):
        a = duel()
        add_shell(a, 0, 20, 21, 2)
        add_shell(a, 1, 21, 21, 6)
        tick(a)
        self.assertEqual(a.shells, [])
        self.assertEqual(a.cover["shell.clash.swapped"], 1)

    def test_shells_of_one_owner_do_not_cancel(self):
        a = duel()
        add_shell(a, 0, 19, 21, 2)
        add_shell(a, 0, 21, 21, 6)
        tick(a)
        self.assertEqual(len(a.shells), 2)

    def test_three_shells_on_one_point_are_one_clash(self):
        a = duel()
        add_shell(a, 0, 19, 21, 2)
        add_shell(a, 1, 21, 21, 6)
        add_shell(a, 2, 20, 20, 4)
        tick(a)
        self.assertEqual(a.shells, [])
        self.assertEqual([len(e["shell_ids"]) for e in events(a, "clash")], [3])

    def test_fire_cooldown_and_reload(self):
        a = duel()
        t = a.tanks[0]
        tick(a, {0: [FIRE]})
        self.assertEqual((t.ammo, t.fire_cd, t.reload), (3, 4, 11))
        for _ in range(4):
            tick(a, {0: [FIRE]})
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["fire_cooldown"] * 4)
        tick(a, n=6)
        self.assertEqual((t.ammo, t.reload), (3, 1))
        tick(a)
        self.assertEqual((t.ammo, t.reload), (4, 0))

    def test_sixth_tick_after_a_shot_can_fire_again(self):
        a = duel()
        tick(a, {0: [FIRE]}, 5)
        tick(a, {0: [FIRE]})
        self.assertEqual(len(events(a, "shot")), 2)

    def test_no_ammo(self):
        a = duel()
        t = a.tanks[0]
        t.ammo, t.reload = 0, 5
        tick(a, {0: [FIRE]})
        t.fire_cd = 3
        tick(a, {0: [FIRE]})
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["no_ammo", "no_ammo"])


class Skills(unittest.TestCase):
    def use(self, skill, **kw):
        a = duel(**kw)
        a.tanks[0].skill = skill
        tick(a, {0: [SKILL]})
        return a, a.tanks[0]

    def test_timers_lose_one_on_the_activation_tick(self):
        for skill, cd, dur in (("shield", 120, 30), ("boost", 100, 40), ("cloak", 140, 40), ("pierce", 110, 60)):
            a, t = self.use(skill)
            self.assertEqual((t.skill_cd, t.effects), (cd - 1, {skill: dur - 1}), skill)
            tick(a, n=dur - 1)
            self.assertEqual(t.effects, {}, skill)

    def test_skill_on_cooldown_is_rejected(self):
        a, t = self.use("shield")
        tick(a, {0: [SKILL]})
        self.assertEqual([(e["command"], e["reason"]) for e in events(a, "rejected")], [("skill", "skill_cooldown")])
        tick(a, n=118)
        tick(a, {0: [SKILL]})
        self.assertEqual(len(events(a, "skill")), 2)

    def test_repair(self):
        a, t = self.use("repair")
        self.assertEqual((t.hp, t.skill_cd, t.effects), (3, 149, {}))
        a = duel()
        a.tanks[0].skill, a.tanks[0].hp = "repair", 1
        tick(a, {0: [SKILL]})
        self.assertEqual(a.tanks[0].hp, 2)

    def test_pierce_shell_does_two_damage_and_passes_one_brick(self):
        g = blank()
        g[5][7] = "b"
        a, t = self.use("pierce", g=g, b_xy=(9, 5))
        tick(a, {0: [FIRE]})
        self.assertNotIn("pierce", t.effects)
        self.assertEqual(events(a, "shot")[0]["kind"], "pierce")
        tick(a, n=3)
        self.assertEqual((a.grid[5][7], a.tanks[1].hp), (".", 1))

    def test_pierce_passes_only_one_destructible_contact(self):
        g = blank()
        g[5][7] = g[5][8] = "b"
        a, t = self.use("pierce", g=g)
        tick(a, {0: [FIRE]}, 4)
        self.assertEqual((a.grid[5][7], a.grid[5][8], a.brick_hp.get((8, 5)), a.shells), (".", "b", 1, []))

    def test_pierce_shell_at_a_steel_and_brick_corner_is_a_steel_contact_and_keeps_its_charge(self):
        """No official match shows this (ledger: shell.pierce_at_mixed_corner). The rule for a plain shell is
        applied: the corner is a steel contact, the brick is spared, and the penetration is not spent."""
        for steel, brick in (((6, 5), (5, 4)), ((5, 4), (6, 5))):
            g = blank()
            g[steel[1]][steel[0]] = "s"
            g[brick[1]][brick[0]] = "b"
            a, t = self.use("pierce", g=g, a_turret=1)
            tick(a, {0: [FIRE]})
            self.assertEqual(a.brick_hp, {})
            self.assertEqual(a.grid[brick[1]][brick[0]], "b")
            self.assertEqual(a.cover["shell.mixed_corner.pierce_shell"], 1)
            self.assertEqual(a.cover["shell.pierce_through.corner"], 0)
            self.assertEqual([(e["x"], e["y"], e["dir"]) for e in events(a, "ricochet")], [(6.0, 5.0, 5)])
            # the alternative reading is a switch: the shell goes through the brick and spends its charge
            a, t = self.use("pierce", g=g, a_turret=1, variants={"pierce_mixed_corner": "destructible"})
            tick(a, {0: [FIRE]})
            self.assertEqual((a.grid[brick[1]][brick[0]], a.cover["shell.pierce_through.corner"]), (".", 1))
            self.assertEqual(events(a, "ricochet"), [])

    def test_pierce_arms_only_the_next_shell(self):
        a, t = self.use("pierce")
        tick(a, {0: [FIRE]}, 6)
        tick(a, {0: [FIRE]})
        self.assertEqual([e["kind"] for e in events(a, "shot")], ["pierce", "std"])

    def test_firing_ends_cloak(self):
        a, t = self.use("cloak")
        tick(a, {0: [FIRE]})
        self.assertNotIn("cloak", t.effects)


class Bombs(unittest.TestCase):
    def test_bomb_lies_on_the_start_cell_of_a_moving_tank(self):
        a = duel()
        tick(a, {0: [GO]}, 2)
        tick(a, {0: [BOMB]})
        self.assertEqual((a.bombs[0][2], a.bombs[0][3]), (5, 5))
        self.assertEqual(a.observation(0)["me"]["cell"], [6, 5])

    def test_fuse_counts_the_placement_tick(self):
        a = duel()
        tick(a, {0: [BOMB]})
        self.assertEqual(a.bombs[0][4], 19)
        put(a, 0, 10, 10)
        tick(a, n=18)
        self.assertEqual(events(a, "explosion"), [])
        tick(a)
        self.assertEqual(len(events(a, "explosion", 20)), 1)

    def test_one_bomb_per_seat_and_cooldown_after_the_blast(self):
        a = duel()
        tick(a, {0: [BOMB]})
        put(a, 0, 10, 10)
        tick(a, {0: [BOMB]})
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["bomb_active"])
        tick(a, n=18)  # blast on tick 20
        self.assertEqual(a.tanks[0].bomb_cd, 39)
        tick(a, n=38)
        tick(a, {0: [BOMB]})  # tick 59: one tick of cooldown left
        self.assertEqual([e["reason"] for e in events(a, "rejected")], ["bomb_active", "bomb_cooldown"])
        tick(a, {0: [BOMB]})  # tick 60
        self.assertEqual(len(a.bombs), 1)

    def test_blast_shape_steel_and_brick(self):
        g = blank()
        g[5][6] = "s"
        g[7][5] = "b"
        a = duel(g)
        tick(a, {0: [BOMB]})
        put(a, 0, 10, 10)
        tick(a, n=19)
        e = events(a, "explosion")[0]
        self.assertEqual(e["cells"], [[5, 5], [5, 4], [5, 3], [5, 6], [4, 5], [3, 5]])
        self.assertEqual(a.brick_hp[(5, 7)], 1)

    def test_blast_damage_and_reach(self):
        a = arena()
        put(a, 0, 5, 5)
        put(a, 1, 5, 3)
        put(a, 2, 5, 8)
        put(a, 3, 8, 8)
        tick(a, {0: [BOMB]}, 20)
        self.assertEqual([t.hp for t in a.tanks], [1, 1, 3, 3])
        self.assertEqual((a.tanks[0].damage, a.tanks[0].kills), (2, 0), "own damage is not credited")

    def test_blast_tests_start_and_destination_of_a_moving_tank(self):
        for start, hull, label in (((5, 2), 2, "destination_only"), ((5, 3), 0, "start_cell_only")):
            a = duel(b_xy=start)
            a.tanks[1].hull = hull
            tick(a, {0: [BOMB]})
            put(a, 0, 10, 10)
            tick(a, n=18)
            tick(a, {1: [GO]})
            self.assertEqual(a.tanks[1].hp, 1, label)
            self.assertEqual(a.cover["bomb.hits_moving_tank." + label], 1)

    def test_blasts_of_one_tick_use_one_terrain_snapshot(self):
        g = blank()
        g[5][7] = "b"
        a = duel(g, a_xy=(6, 5), b_xy=(8, 5))
        put(a, 2, 9, 5)
        tick(a, {0: [BOMB], 1: [BOMB]})
        put(a, 0, 12, 12)
        put(a, 1, 13, 13)
        tick(a, n=19)
        self.assertEqual(a.grid[5][7], ".", "two blasts, one point each")
        self.assertEqual(a.tanks[2].hp, 1, "only the bomb at (8, 5) reaches (9, 5); the brick stopped the other ray")


if __name__ == "__main__":
    unittest.main()
