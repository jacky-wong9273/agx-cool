"""Visibility and the observation (official text S3 "Visibility", S6)."""

import random
import unittest

from tank.sim.arena import Arena, Shell
from tank.sim.tests.util import BOMB, FIRE, GO, SKILL, arena, blank, doc_json_blocks, park, put, tick, validate


def pair(g=None, a_xy=(5, 5), b_xy=(8, 5)):
    a = arena(g)
    park(a, 0, 1)
    put(a, 0, *a_xy, hull=1, turret=2)
    put(a, 1, *b_xy, hull=0)
    return a


def seen(a, viewer=0):
    return [r["seat"] for r in a.observation(viewer)["rivals"]]


class Visibility(unittest.TestCase):
    def test_radius_is_squared_distance_sixty_four(self):
        for b_xy, ok in (((13, 5), True), ((14, 5), False), ((10, 11), True), ((11, 11), False)):
            a = pair(a_xy=(5, 5), b_xy=b_xy)
            self.assertEqual(seen(a) == [1], ok, b_xy)

    def test_opaque_tiles_block_and_water_and_grass_do_not(self):
        for tile, ok in (("s", False), ("b", False), ("m", False), ("w", True), ("g", True), (".", True)):
            g = blank()
            g[5][6] = tile
            self.assertEqual(seen(pair(g)) == [1], ok, tile)

    def test_a_line_through_a_corner_is_blocked_by_an_opaque_cell_on_either_side(self):
        for cells, ok in (((), True), (((6, 5),), False), (((5, 6),), False), (((7, 6),), False), (((8, 5),), True)):
            g = blank()
            for x, y in cells:
                g[y][x] = "b"
            self.assertEqual(seen(pair(g, a_xy=(5, 5), b_xy=(7, 7))) == [1], ok, cells)

    def test_line_of_sight_is_symmetric(self):
        rng = random.Random(4)
        g = blank()
        for _ in range(60):
            g[rng.randrange(1, 16)][rng.randrange(1, 16)] = rng.choice("bms")
        a = arena(g)
        for _ in range(400):
            p = (rng.randrange(1, 16), rng.randrange(1, 16))
            q = (rng.randrange(1, 16), rng.randrange(1, 16))
            a._los.clear()
            x = a.los(p, q)
            a._los.clear()
            self.assertEqual(x, a.los(q, p))

    def test_destroying_the_wall_opens_the_line(self):
        g = blank()
        g[5][6] = "m"
        a = pair(g)
        self.assertEqual(seen(a), [])
        tick(a, {0: [FIRE]})
        self.assertEqual(seen(a), [1])

    def test_grass_hides_a_distant_tank_but_not_an_adjacent_one(self):
        g = blank()
        g[5][8] = g[5][6] = g[6][6] = "g"
        self.assertEqual(seen(pair(g)), [])
        self.assertEqual(seen(pair(g, b_xy=(6, 5))), [1])
        self.assertEqual(seen(pair(g, b_xy=(6, 6))), [1])

    def test_a_tank_on_grass_sees_out(self):
        g = blank()
        g[5][8] = "g"
        self.assertEqual(seen(pair(g), viewer=1), [0])

    def test_firing_reveals_a_grass_tank_for_the_next_six_observations(self):
        g = blank()
        g[5][8] = "g"
        a = pair(g)
        a.tanks[1].turret = 0
        tick(a, {1: [FIRE]})
        shown = []
        for _ in range(8):
            a.begin()  # an observation is frozen at the start of a tick
            shown.append(a.sees(a.tanks[0], a.tanks[1]))
            a.finish({}, {s: [] for s in range(4)})
        self.assertEqual(shown, [True] * 6 + [False] * 2)

    def test_cloak_hides_beyond_adjacent_range_and_still_needs_line_of_sight(self):
        a = pair()
        a.tanks[1].skill = "cloak"
        tick(a, {1: [SKILL]})
        self.assertEqual(seen(a), [])
        put(a, 1, 6, 5)
        self.assertEqual(seen(a), [1])
        g = blank()
        g[5][6] = "b"
        a = pair(g, b_xy=(6, 6))
        a.tanks[1].effects["cloak"] = 10
        self.assertEqual(seen(a), [], "adjacent on the diagonal, but the line touches an opaque corner")

    def test_dead_tanks_are_not_listed(self):
        a = pair()
        a.tanks[1].alive = False
        self.assertEqual(seen(a), [])


class Fields(unittest.TestCase):
    def test_me_cell_is_the_destination_and_rival_cell_the_nearest(self):
        a = pair()
        a.tanks[1].hull = 3
        tick(a, {0: [GO], 1: [GO]})
        o = a.observation(0)
        self.assertEqual((o["me"]["cell"], o["me"]["moving"], o["me"]["x"]), ([6, 5], True, 5.8333))
        r = o["rivals"][0]
        self.assertEqual((r["cell"], r["moving"], r["x"]), ([8, 5], True, 8.1667))
        tick(a)
        self.assertEqual(a.observation(0)["rivals"][0]["cell"], [7, 5])

    def test_rival_shows_only_shield_boost_and_spawn_guard(self):
        a = pair(b_xy=(6, 5))
        a.tanks[1].effects.update({"shield": 9, "boost": 8, "spawn_guard": 7, "cloak": 6, "pierce": 5})
        r = a.observation(0)["rivals"][0]
        self.assertEqual(r["effects"], {"shield": 9, "boost": 8, "spawn_guard": 7})
        self.assertEqual(sorted(r), ["cell", "effects", "hp", "hull", "moving", "seat", "turret", "x", "y"])
        self.assertEqual(a.observation(1)["me"]["effects"], a.tanks[1].effects)
        self.assertTrue(a.observation(1)["me"]["pierce"])

    def test_board_always_has_four_rows(self):
        a = pair()
        a.tanks[2].alive = False
        self.assertEqual(a.observation(0)["board"], [[0, 6, 3, 1], [1, 6, 3, 1], [2, 6, 3, 0], [3, 6, 3, 1]])

    def test_own_shells_always_rival_shells_by_cell_and_at_most_twelve_nearest_first(self):
        a = pair()

        def shell(owner, x2, y2):
            sh = Shell()
            sh.id, sh.owner, sh.x, sh.y, sh.px, sh.py, sh.dir = a._id(), owner, x2, y2, x2, y2, 0
            sh.kind, sh.damage, sh.pierce, sh.bounces, sh.dead = "std", 1, 0, 0, False
            a.shells.append(sh)

        shell(0, 29, 29)  # own, far out of sight
        shell(1, 29, 27)  # rival, out of range
        self.assertEqual(a.observation(0)["shells"], [[14.5, 14.5, 0, 0]])
        for i in range(14):
            shell(1, 11 + 2 * (i % 7), 15 + 2 * (i // 7))
        got = a.observation(0)["shells"]
        self.assertEqual(len(got), 12)
        d = [(x - 5.5) ** 2 + (y - 5.5) ** 2 for x, y, _, _ in got]
        self.assertEqual(d, sorted(d))
        self.assertNotIn([14.5, 14.5, 0, 0], got, "the cap also drops the seat's own far shell")
        self.assertEqual(a.cover["obs.shells_over_cap"], 1)

    def test_shells_at_equal_distance_from_a_moving_tank_follow_double_precision(self):
        """Official order, 9 cases of 9 (sim_exports.json, shell_order).

        One of them: seat a third of a cell into a move east from (14, 4); shells on (18, 3) and
        (12, 1) are both 130/9 away. From 14.5 + 1/3 in doubles the first comes out
        14.44444444444444 and the second 14.444444444444446, and the official list has them in
        that order. An id tie-break, or distances from the rounded 14.8333, would not.
        """
        a = pair()
        t = put(a, 0, 14, 4, hull=1)
        t.moving, t.tx, t.ty, t.progress, t.total = True, 15, 4, 1, 3
        for x2, y2 in ((25, 3), (37, 7)):  # the farther-in-doubles shell is created first and has the lower id
            sh = Shell()
            sh.id, sh.owner, sh.x, sh.y, sh.px, sh.py, sh.dir = a._id(), 0, x2, y2, x2, y2, 0
            sh.kind, sh.damage, sh.pierce, sh.bounces, sh.dead = "std", 1, 0, 0, False
            a.shells.append(sh)
        o = a.observation(0)
        self.assertEqual((o["me"]["x"], o["me"]["y"]), (14.8333, 4.5))
        self.assertEqual([s[:2] for s in o["shells"]], [[18.5, 3.5], [12.5, 1.5]])

    def test_equal_distance_shells_are_ordered_by_id(self):
        a = pair()
        for x2, y2 in ((15, 11), (7, 11), (11, 15), (11, 7)):
            sh = Shell()
            sh.id, sh.owner, sh.x, sh.y, sh.px, sh.py, sh.dir = a._id(), 1, x2, y2, x2, y2, 0
            sh.kind, sh.damage, sh.pierce, sh.bounces, sh.dead = "std", 1, 0, 0, False
            a.shells.append(sh)
        self.assertEqual([s[:2] for s in a.observation(0)["shells"]], [[7.5, 5.5], [3.5, 5.5], [5.5, 7.5], [5.5, 3.5]])

    def test_rival_bomb_is_hidden_on_grass_and_own_bomb_never(self):
        g = blank()
        g[5][8] = "g"
        a = pair(g)
        tick(a, {0: [BOMB], 1: [BOMB]})
        self.assertEqual(a.observation(0)["bombs"], [[5.5, 5.5, 19, 0]])
        self.assertEqual(sorted(a.observation(1)["bombs"]), [[5.5, 5.5, 19, 0], [8.5, 5.5, 19, 1]])
        self.assertTrue(a.observation(0)["me"]["bombActive"])

    def test_pickups_are_always_listed(self):
        a = pair()
        a.pickups.append([a._id(), "star", 15, 15])
        self.assertEqual(a.observation(0)["pickups"], [["star", 15.5, 15.5]])

    def test_events_are_delivered_once_and_only_the_latest_twelve(self):
        a = pair()
        a.tanks[0].inbox = [["pickup", "star"]] * 3 + [["rejected", "go", "blocked_tank"]] * 12
        o = a.observation(0)
        self.assertEqual(o["events"], [["rejected", "go", "blocked_tank"]] * 12)
        self.assertEqual(a.observation(0)["events"], [])

    def test_map_is_sent_first_and_after_any_terrain_change(self):
        g = blank()
        g[5][7] = "b"
        a = pair(g, b_xy=(12, 12))
        self.assertIn("map", a.observation(0))
        self.assertNotIn("map", a.observation(0))
        tick(a, {0: [FIRE]}, 2)  # the brick is damaged, the tiles are the same
        o = a.observation(0)
        self.assertEqual(o["map"][5][7], "b")
        self.assertNotIn("map", a.observation(0))
        tick(a, {0: [FIRE]}, 6)
        tick(a, {0: [FIRE]}, 2)
        self.assertEqual(a.observation(0)["map"][5][7], ".")
        self.assertIn("map", a.observation(1), "every seat gets the new map")

    def test_coordinates_have_four_decimals(self):
        a = pair()
        tick(a, {0: [GO]})
        self.assertEqual(a.observation(0)["me"]["x"], 5.8333)
        self.assertEqual(a.frame()["tanks"][0]["x"], 5.833)


class Schema(unittest.TestCase):
    def test_random_play_observations_satisfy_the_official_schema(self):
        _, schema, _ = doc_json_blocks()
        rng = random.Random(11)
        kinds = [GO, FIRE, SKILL, BOMB, {"type": "wait"}, {"type": "turn", "side": "left"}, {"type": "turn", "side": "right"}]
        checked = 0
        keys = set()
        for seed in (3, 8):
            a = Arena(seed, max_ticks=600)
            while not a.done:
                due = a.begin()
                packets = {}
                for s, o in due.items():
                    errs = validate(schema, o)
                    self.assertEqual(errs, [], f"seed {seed} tick {a.tick} seat {s}")
                    checked += 1
                    keys |= set(o)
                    cmds = [rng.choice(kinds) for _ in range(rng.randrange(1, 4))]
                    if rng.random() < 0.4:
                        cmds.insert(0, {"type": "aim", "dir": rng.randrange(8)})
                    packets[s] = {"commands": cmds, "loadout": rng.choice(["shield", "boost", "cloak", "repair", "pierce"])} if o["first"] else {"commands": cmds}
                a.finish(packets)
        self.assertGreater(checked, 500)
        self.assertEqual(keys, {"tick", "first", "size", "center", "me", "rivals", "board", "shells", "pickups", "bombs", "events", "map"})


if __name__ == "__main__":
    unittest.main()
