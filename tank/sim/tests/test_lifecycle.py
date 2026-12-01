"""Damage, death, respawn, supplies, scoring and the end of the match (official text S2.7, S3, S10)."""

import unittest

from tank.sim import rules as R
from tank.sim.arena import Arena, SeededSupply, Shell
from tank.sim.mapgen import orbit, spawn_cells, star_sites
from tank.sim.tests.util import BOMB, FIRE, GO, SKILL, arena, blank, events, park, put, tick


def shell_at(a, target, shooter, damage=1):
    """A shell of ``shooter`` half a cell west of ``target``: it lands in the next tick."""
    t = a.tanks[target]
    sh = Shell()
    sh.id, sh.owner, sh.dir, sh.kind, sh.pierce, sh.dead = a._id(), shooter, 2, "std", 0, False
    sh.x = sh.px = 2 * (t.tx if t.moving else t.cx)
    sh.y = sh.py = 2 * (t.ty if t.moving else t.cy) + 1
    sh.bounces = 1  # lets a seat's own shell hurt it, as after a ricochet
    sh.damage = damage
    a.shells.append(sh)


def strike(a, *hits):
    """Run one tick in which the given (target, shooter, damage) hits land together."""
    for h in hits:
        shell_at(a, *h)
    tick(a)


class Damage(unittest.TestCase):
    def test_spawn_guard_absorbs_everything(self):
        a = arena()
        a.tanks[1].effects["spawn_guard"] = 5
        a.tanks[1].effects["shield"] = 5
        a.tanks[1].shield_hp = 2
        strike(a, (1, 0, 2), (1, 2, 1))
        t = a.tanks[1]
        self.assertEqual((t.hp, t.shield_hp), (3, 2), "guard absorbs first; the shield is untouched")
        self.assertEqual([e["absorbed"] for e in events(a, "shield_block")], [3])
        self.assertEqual((a.tanks[0].damage, a.tanks[2].damage), (2, 1), "damage is counted before absorption")

    def test_a_guard_on_its_last_tick_still_absorbs_shell_and_bomb(self):
        # S13: damage is applied before the timers of the tick run down.
        a = arena()
        t = a.tanks[1]
        t.effects["spawn_guard"] = 1
        strike(a, (1, 0, 1))
        self.assertEqual((t.hp, "spawn_guard" in t.effects), (3, False))
        strike(a, (1, 0, 1))
        self.assertEqual(t.hp, 2)
        a = arena()
        put(a, 0, 5, 5)
        put(a, 1, 5, 4)
        tick(a, {0: [BOMB]}, 19)
        a.tanks[0].effects["spawn_guard"] = a.tanks[1].effects["spawn_guard"] = 1
        tick(a)
        self.assertEqual(len(events(a, "explosion")), 1)
        self.assertEqual([a.tanks[0].hp, a.tanks[1].hp], [3, 3])

    def test_skills_of_every_seat_resolve_before_any_crew_command(self):
        # S2.4. Seat 3's skill is logged ahead of seat 0's shot although seat 0 is processed first.
        a = arena()
        tick(a, {0: [FIRE], 3: [SKILL]})
        self.assertEqual([e["type"] for e in events(a) if e["type"] in ("skill", "shot")], ["skill", "shot"])

    def test_shield_absorbs_two_points_then_ends(self):
        a = arena()
        t = a.tanks[1]
        tick(a, {1: [SKILL]})
        self.assertEqual((t.shield_hp, t.effects), (2, {"shield": 29}))
        strike(a, (1, 0, 1))
        self.assertEqual((t.hp, t.shield_hp, "shield" in t.effects), (3, 1, True))
        strike(a, (1, 0, 1))
        self.assertEqual((t.hp, t.shield_hp, "shield" in t.effects), (3, 0, False))
        strike(a, (1, 0, 1))
        self.assertEqual(t.hp, 2)

    def test_shield_overflow_reaches_the_hull(self):
        a = arena()
        t = a.tanks[1]
        tick(a, {1: [SKILL]})
        strike(a, (1, 0, 2), (1, 2, 1))
        self.assertEqual((t.hp, t.shield_hp), (2, 0))

    def test_shield_times_out(self):
        a = arena()
        tick(a, {1: [SKILL]}, 30)
        self.assertEqual((a.tanks[1].effects, a.tanks[1].shield_hp), ({}, 0))

    def test_every_attacker_of_the_lethal_tick_gets_a_kill(self):
        a = arena()
        a.tanks[3].hp = 1
        strike(a, (3, 1, 1), (3, 2, 1))
        self.assertEqual([t.kills for t in a.tanks], [0, 1, 1, 0])
        e = events(a, "kill")[0]
        self.assertEqual((e["killer"], e["killers"]), (1, [1, 2]), "equal damage: the lower seat is named")
        self.assertIn(["died", 1], a.tanks[3].inbox)
        self.assertIn(["kill", 3], a.tanks[1].inbox)
        self.assertIn(["kill", 3], a.tanks[2].inbox)

    def test_named_killer_is_the_highest_damage(self):
        a = arena()
        strike(a, (3, 1, 1), (3, 2, 2))
        self.assertEqual(events(a, "kill")[0]["killer"], 2)

    def test_self_inflicted_death_is_uncredited(self):
        a = arena()
        a.tanks[0].hp = 2
        strike(a, (0, 0, 2))
        e = events(a, "kill")[0]
        self.assertEqual((e["killer"], e["killers"]), (None, []))
        self.assertEqual(([t.kills for t in a.tanks], a.tanks[0].damage), ([0, 0, 0, 0], 0))
        self.assertIn(["died", -1], a.tanks[0].inbox)

    def test_self_damage_does_not_remove_another_attackers_credit(self):
        a = arena()
        a.tanks[0].hp = 2
        strike(a, (0, 0, 2), (0, 1, 1))
        self.assertEqual((events(a, "kill")[0]["killers"], a.tanks[1].kills), ([1], 1))

    def test_inbox_events_for_hits(self):
        a = arena()
        strike(a, (1, 0, 1))
        self.assertEqual(a.tanks[1].inbox, [["hit_taken", 0, 1]])
        self.assertEqual(a.tanks[0].inbox, [["hit_dealt", 1, 1]])


class DeathAndRespawn(unittest.TestCase):
    def kill(self, a, seat=1, by=0):
        strike(a, (seat, by, 3))
        return a.tanks[seat], a.tick

    def test_death_clears_queue_effects_and_movement(self):
        a = arena()
        t = a.tanks[1]
        t.effects.update({"boost": 30, "cloak": 30})
        t.queue = [GO, GO]
        tick(a, {1: [GO]})
        t, at = self.kill(a)
        self.assertEqual((t.alive, t.hp, t.lives, t.deaths, t.queue, t.effects, t.moving), (False, 0, 2, 1, [], {}, False))
        self.assertEqual(a.frame()["tanks"][1]["respawn_in"], 30)
        self.assertEqual(a.observation(0)["board"][1], [1, 4, 2, 0])

    def test_respawn_after_thirty_ticks_restores_the_tank_with_spawn_guard(self):
        a = arena()
        t = a.tanks[1]
        t.ammo, t.reload, t.hull, t.turret = 1, 7, 0, 0
        put(a, 1, 8, 8)
        t, at = self.kill(a)
        tick(a, n=29)
        self.assertFalse(t.alive)
        tick(a)
        self.assertEqual(a.tick, at + 30)
        self.assertEqual((t.alive, t.hp, t.ammo, t.reload, t.fire_cd), (True, 3, 4, 0, 0))
        self.assertEqual(((t.cx, t.cy), t.hull, t.turret), (t.spawn, t.spawn_hull, t.spawn_turret))
        self.assertEqual(t.effects, {"spawn_guard": R.SPAWN_GUARD_TICKS - 1})
        self.assertEqual(t.inbox[-1], ["respawn", t.spawn[0], t.spawn[1]])
        tick(a, n=19)
        self.assertEqual(t.effects, {})

    def test_cooldowns_keep_running_while_dead(self):
        a = arena()
        t = a.tanks[1]
        t.skill_cd, t.bomb_cd, t.fire_cd = 50, 40, 4
        self.kill(a)
        tick(a, n=3)
        self.assertEqual((t.skill_cd, t.bomb_cd, t.fire_cd), (46, 36, 0))

    def test_a_dead_seat_is_not_called_and_is_called_the_tick_after_respawn(self):
        a = arena(forced=False)
        for _ in range(2):
            a.finish({s: {} for s in a.begin()})
        shell_at(a, 1, 0, 3)
        calls = []
        for _ in range(34):
            due = a.begin()
            if 1 in due:
                calls.append(a.tick)
            a.finish({s: {} for s in due})
        died = [t for t, e in a.log if e["type"] == "kill"][0]
        self.assertEqual((died, calls), (3, [3, died + 30 + 1, died + 30 + 3]), "called on tick 3 before dying in it")

    def test_occupied_spawn_moves_the_respawn_to_the_nearest_free_cell(self):
        a = arena()
        t, at = self.kill(a)
        put(a, 0, *t.spawn)
        tick(a, n=30)
        x, y = t.spawn
        self.assertTrue(t.alive)
        self.assertEqual((t.cx, t.cy), min([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]))

    def test_the_official_respawn_beside_an_occupied_spawn(self):
        """Job 3e8cea45 (2026-10-15, seed 1743806205): seat 3 came back on (1, 2) while seat 2 stood on its spawn (2, 2).

        All four neighbours were free, so the cell is the first of the layer in the engine's
        order: sorted by (x, y) it is (1, 2); by (y, x), or in the order north, east, south,
        west in which the layer is built, it would be (2, 1). tank.sim.exports.respawns reads
        the case from the export itself; this test keeps it without the corpus.
        """
        for order, want in (("xy", (1, 2)), ("yx", (2, 1)), ("insertion", (2, 1))):
            a = Arena(1743806205, variants={"respawn_order": order})
            me, rival = a.tanks[3], a.tanks[2]
            self.assertEqual(me.spawn, (2, 2))
            me.alive = False
            put(a, 2, 2, 2)
            for s in (0, 1):
                a.tanks[s].alive = False
            self.assertTrue(rival.alive)
            self.assertEqual(a._respawn_cell(me.spawn), want, order)
        self.assertEqual(Arena(1).v["respawn_order"], "xy")

    def test_respawn_waits_when_no_cell_is_free(self):
        g = blank()
        sx, sy = spawn_cells(17)[1]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            g[sy + dy][sx + dx] = "s"
        a = arena(g)
        t, at = self.kill(a)
        put(a, 0, sx, sy)
        tick(a, n=35)
        self.assertFalse(t.alive)
        self.assertEqual(a.cover["respawn.no_free_cell_waits"], 6)
        put(a, 0, 8, 8)
        tick(a)
        self.assertTrue(t.alive)

    def test_respawn_search_crosses_water_and_brick_but_not_steel(self):
        g = blank()
        sx, sy = spawn_cells(17)[1]
        g[sy][sx - 1], g[sy][sx + 1], g[sy - 1][sx], g[sy + 1][sx] = "w", "s", "s", "s"
        a = arena(g)
        t, at = self.kill(a)
        put(a, 0, sx, sy)
        tick(a, n=30)
        self.assertEqual((t.cx, t.cy), (sx - 2, sy))

    def test_last_life(self):
        a = arena(lives=1)
        t, at = self.kill(a)
        self.assertEqual((t.lives, t.eliminated_tick, t.respawn_at), (0, at, None))
        self.assertEqual([e["seat"] for e in events(a, "eliminated")], [1])
        tick(a, n=40)
        self.assertFalse(t.alive)


class EndAndRanking(unittest.TestCase):
    def test_last_standing(self):
        a = arena(lives=1)
        strike(a, (1, 0, 3), (2, 0, 3))
        self.assertFalse(a.done, "two seats remain")
        strike(a, (3, 0, 3))
        self.assertEqual((a.done, a.reason, a.result()["winner"]), (True, "last_standing", 0))
        with self.assertRaises(RuntimeError):
            a.begin()

    def test_all_remaining_seats_dying_together_also_ends_the_match(self):
        a = arena(lives=1)
        strike(a, (0, 1, 3), (1, 0, 3), (2, 0, 3), (3, 0, 3))
        self.assertEqual((a.done, a.reason), (True, "last_standing"))
        self.assertEqual(a.ranks(), [0, 1, 2, 2], "seat 0 has three kills, seat 1 one; equal keys share a rank")

    def test_time_limit(self):
        a = arena(max_ticks=300)
        tick(a, n=299)
        self.assertFalse(a.done)
        tick(a)
        self.assertEqual((a.done, a.reason, a.tick), (True, "time_limit", 300))

    def test_points(self):
        a = arena()
        t = a.tanks[0]
        t.kills, t.stars, t.lives = 2, 3, 1
        self.assertEqual(t.points(), 3 * 2 + 2 * 3 + 2 * 1)

    def test_rank_keys_in_order(self):
        a = arena()
        t0, t1, t2, t3 = a.tanks
        t0.kills = 1  # most points
        t1.hp, t2.hp, t3.hp = 3, 2, 2  # equal points and lives; hp splits 1 from 2 and 3
        t2.damage, t3.damage = 5, 4  # damage splits 2 from 3
        self.assertEqual(a.ranks(), [0, 1, 2, 3])
        t3.damage = 5
        self.assertEqual(a.ranks(), [0, 1, 2, 2], "identical keys share a rank")
        self.assertEqual(a.result()["scores"], [1.0, 2 / 3, 1 / 3, 1 / 3])

    def test_a_shared_first_rank_names_the_lowest_seat_as_winner(self):
        """``winner`` on a shared first rank is not published and no official match has one (ledger:
        result.winner_on_shared_first). ``ranks`` and ``scores`` carry the tie; nothing in v10 reads ``winner``."""
        a = arena()
        a.tanks[0].hp = 2  # seats 1, 2 and 3 are identical on every key
        res = a.result()
        self.assertEqual(res["ranks"], [3, 0, 0, 0])
        self.assertEqual(res["winner"], 1)
        self.assertEqual(res["scores"], [0.0, 1.0, 1.0, 1.0])

    def test_lives_outrank_hit_points_and_later_elimination_is_better(self):
        a = arena(lives=2)
        t0, t1, t2, t3 = a.tanks
        t0.lives, t0.stars = 1, 1  # same points as t1 (2*1+2 vs 2*2), fewer lives
        self.assertGreater(a.ranks()[0], a.ranks()[1])
        for t, when in ((t2, 100), (t3, 200)):
            t.lives, t.alive, t.hp, t.eliminated_tick = 0, False, 0, when
        self.assertEqual(a.ranks(), [1, 0, 3, 2])

    def test_a_dead_tank_counts_zero_hit_points(self):
        a = arena()
        a.tanks[1].alive = False
        a.tanks[1].hp = 3
        self.assertLess(a.rank_key(a.tanks[1]), a.rank_key(a.tanks[0]))


class Supplies(unittest.TestCase):
    def idle(self, seed=5):
        a = Arena(seed)
        a.external = {0, 1, 2, 3}
        return a

    def test_star_appears_on_tick_fifty_on_a_star_site_and_only_one_at_a_time(self):
        a = self.idle()
        tick(a, n=49)
        self.assertEqual(a.pickups, [])
        tick(a)
        self.assertEqual(len(a.pickups), 1)
        self.assertEqual(a.pickups[0][1], "star")
        self.assertIn((a.pickups[0][2], a.pickups[0][3]), star_sites(21))
        tick(a, n=24)
        self.assertEqual(len(a.pickups), 1)
        tick(a, n=26)
        self.assertEqual(sum(1 for p in a.pickups if p[1] == "star"), 1, "no second star while one lies on the field")

    def test_crates_come_in_one_orbit_ammo_first_then_repair_up_to_the_cap(self):
        a = self.idle()
        tick(a, n=74)
        self.assertEqual([p for p in a.pickups if p[1] != "star"], [])
        tick(a)
        crates = [p for p in a.pickups if p[1] != "star"]
        self.assertEqual([p[1] for p in crates], ["ammo"] * 4)
        cells = [(p[2], p[3]) for p in crates]
        self.assertEqual(cells, orbit(cells[0], 21))
        for x, y in cells:
            self.assertEqual(a.initial_rows[y][x], ".")
            self.assertNotIn((x, y), spawn_cells(21))
        tick(a, n=150)
        self.assertEqual([p[1] for p in a.pickups if p[1] != "star"], ["ammo"] * 4 + ["repair"] * 4)
        tick(a, n=150)
        self.assertEqual(len([p for p in a.pickups if p[1] != "star"]), 8, "tick 375: the cap holds")
        self.assertEqual(a.cover["crate.skipped.with_8_on_field"], 1)

    def test_no_star_on_an_occupied_site_or_under_a_bomb_or_supply(self):
        a = arena(n=21, supply=SeededSupply(3))
        sites = star_sites(21)
        for s in range(4):
            put(a, s, *sites[s])
        a.bombs.append([a._id(), 0, sites[4][0], sites[4][1], 99])
        tick(a, n=50)
        self.assertEqual(a.pickups, [])
        a.bombs.clear()
        a.pickups.append([a._id(), "ammo", sites[4][0], sites[4][1]])
        tick(a, n=50)
        self.assertNotIn("star", [p[1] for p in a.pickups])

    def test_pickup_effects(self):
        a = arena()
        park(a, 0)
        t = put(a, 0, 5, 5, hull=1)
        t.ammo, t.reload, t.hp = 1, 7, 1
        for i, kind in enumerate(("ammo", "repair", "star")):
            a.pickups.append([a._id(), kind, 6 + i, 5])
        tick(a, {0: [GO]}, 2)
        self.assertEqual(len(a.pickups), 3, "a tank whose nearest cell is the supply does not collect while moving")
        tick(a)
        self.assertEqual((t.ammo, t.reload, len(a.pickups)), (4, 0, 2))
        tick(a, {0: [GO]}, 3)
        self.assertEqual(t.hp, 2)
        tick(a, {0: [GO]}, 3)
        self.assertEqual((t.stars, t.points()), (1, 2 + 6))
        self.assertEqual([e[1] for e in t.inbox if e[0] == "pickup"], ["ammo", "repair", "star"])

    def test_the_crate_redraw_limit_is_a_variant(self):
        """The official limit is not published; official matches needed up to 7 draws (ledger: supply.crate_tries)."""

        class Stream:
            def __init__(self, bad):
                self.left = bad

            def randint(self, lo, hi):
                self.left -= 1
                return 1 if self.left >= 0 else 3  # (1, 1) is a spawn-corner cell of the 17 field: never eligible

        for tries, bad_draws, placed in ((64, 14, True), (7, 12, True), (7, 14, False), (64, 200, False)):
            a = arena(variants={"crate_tries": tries})
            for t in a.tanks:
                park(a, t.seat)
            a.spawns = set(a.spawns) | {(1, 1)}
            sup = SeededSupply(0)
            sup.rng = Stream(bad_draws)
            got = sup.crates(a, "ammo")
            self.assertEqual(got is not None, placed, (tries, bad_draws))
            self.assertEqual(a.cover["crate.draws.exhausted"], 0 if placed else 1)
            if placed:
                self.assertEqual(sorted(got), sorted(orbit((3, 3), 17)))

    def test_repair_crate_stops_at_full_health(self):
        a = arena()
        t = put(a, 0, 5, 5)
        a.pickups.append([a._id(), "repair", 5, 5])
        tick(a)
        self.assertEqual((t.hp, a.pickups), (3, []))

    def test_a_tank_killed_on_arrival_does_not_collect(self):
        for lethal in (False, True):
            a = arena()
            park(a, 0)
            t = put(a, 0, 5, 5, hull=1)
            a.pickups.append([a._id(), "star", 6, 5])
            tick(a, {0: [GO]}, 2)
            if lethal:
                shell_at(a, 0, 1, 3)
            tick(a)  # the move ends here; damage and deaths come before collection
            self.assertEqual((t.alive, t.stars, len(a.pickups)), (not lethal, 0 if lethal else 1, 1 if lethal else 0))


if __name__ == "__main__":
    unittest.main()
