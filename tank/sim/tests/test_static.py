"""Constants, map generation and packet validation against the stored official text."""

import hashlib
import json
import os
import re
import unittest

from tank.sim import rules as R
from tank.sim.arena import Arena
from tank.sim.mapgen import generate, orbit, reachable, spawn_cells, star_sites
from tank.sim.packet import PacketFault, parse_packet
from tank.sim.tests.util import doc_json_blocks, doc_text, validate

HERE = os.path.dirname(os.path.abspath(__file__))


class Constants(unittest.TestCase):
    def test_every_generated_constant_matches_the_text(self):
        text = doc_text()
        block = text[text.index("<!-- generated:tank-constants begin -->"):text.index("<!-- generated:tank-constants end -->")]
        seen = 0
        for name, value in re.findall(r"^\|`([A-Z_]+)`\|([^|]+)\|", block, flags=re.M):
            if hasattr(R, name) and not isinstance(getattr(R, name), (tuple, dict, str)):
                self.assertEqual(float(getattr(R, name)), float(value), name)
                seen += 1
        self.assertGreaterEqual(seen, 30)

    def test_skill_table(self):
        text = doc_text()
        block = text[text.index("<!-- generated:tank-skills begin -->"):text.index("<!-- generated:tank-skills end -->")]
        table = {m[0]: (int(m[1]), int(m[2])) for m in re.findall(r"^\|([a-z]+)\|(\d+)\|(\d+)\|", block, flags=re.M)}
        self.assertEqual(table, R.SKILLS)

    def test_direction_tables(self):
        text = doc_text()
        hull = {int(i): tuple(map(int, v.split(","))) for i, v in re.findall(r"^\|HULL\|(\d)\|(-?\d,-?\d)\|", text, flags=re.M)}
        turret = {int(i): tuple(map(int, v.split(","))) for i, v in re.findall(r"^\|TURRET\|(\d)\|(-?\d,-?\d)\|", text, flags=re.M)}
        self.assertEqual([hull[i] for i in range(4)], list(R.HULL))
        self.assertEqual([turret[i] for i in range(8)], list(R.TURRET))

    def test_config_ranges_are_enforced(self):
        for kw in ({"map_size": 15}, {"map_size": 27}, {"map_size": 20}, {"max_ticks": 299}, {"max_ticks": 1201}, {"lives": 0}, {"lives": 6}):
            with self.assertRaises(ValueError, msg=str(kw)):
                Arena(1, **kw)
        for kw in ({"map_size": 17}, {"map_size": 25}, {"max_ticks": 300}, {"lives": 1}, {"lives": 5}):
            Arena(1, **kw)


class MapGeneration(unittest.TestCase):
    def test_seed_17_first_observation_equals_the_published_sample(self):
        sample = doc_json_blocks()[0]
        obs = Arena(17).begin()[sample["me"]["seat"]]
        self.assertEqual(obs, sample)

    def test_official_maps_with_known_seed(self):
        with open(os.path.join(HERE, "fixtures", "official_maps.json")) as f:
            fx = json.load(f)["maps"]
        self.assertGreaterEqual(len(fx), 30)
        later_attempts = 0
        for seed, want in fx.items():
            got, attempt = generate(int(seed))
            self.assertEqual(hashlib.sha256("\n".join(got).encode()).hexdigest(), want["sha256"], seed)
            self.assertEqual(attempt, want["attempt"], seed)
            later_attempts += attempt > 0
        self.assertGreaterEqual(later_attempts, 4, "the fixture must exercise a failed first attempt")

    def test_structure_for_every_size(self):
        for n in (17, 19, 21, 23, 25):
            for seed in range(40):
                g, _ = generate(seed, n)
                self.assertTrue(all(g[0][i] == g[n - 1][i] == g[i][0] == g[i][n - 1] == "s" for i in range(n)))
                for y in range(n):
                    for x in range(n):
                        self.assertEqual(len({g[q[1]][q[0]] for q in orbit((x, y), n)}), 1)
                c = n // 2
                clear = [(sx + dx, sy + dy) for sx, sy in spawn_cells(n) + [(c, c)] for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
                self.assertTrue(all(g[y][x] == "." for x, y in clear + star_sites(n)))
                seen = reachable([list(r) for r in g], spawn_cells(n)[0])
                self.assertTrue(all(p in seen for p in spawn_cells(n) + star_sites(n)))

    def test_spawn_and_facing_rule(self):
        for seed in range(8):
            a = Arena(seed)
            for t in a.tanks:
                si = (t.seat + seed % 4) % 4
                self.assertEqual((t.cx, t.cy), spawn_cells(21)[si])
                self.assertEqual((t.hull, t.turret), ((1 + si) % 4, (3 + 2 * si) % 8))

    def test_even_or_out_of_range_size_is_refused(self):
        for n in (16, 20, 15, 27):
            with self.assertRaises(ValueError):
                generate(1, n)


class Packets(unittest.TestCase):
    def ok(self, packet, first=False):
        return parse_packet(packet, first)

    def fault(self, packet, first=False):
        with self.assertRaises(PacketFault, msg=json.dumps(packet)):
            parse_packet(packet, first)

    def test_defaults(self):
        self.assertEqual(self.ok({}), ([], [], None))
        self.assertEqual(self.ok({"commands": [], "speech": []}), ([], [], None))

    def test_every_command_form(self):
        cmds = [{"type": t} for t in ("go", "wait", "fire", "skill", "bomb")]
        cmds += [{"type": "turn", "side": "left"}, {"type": "turn", "side": "right"}] + [{"type": "aim", "dir": d} for d in range(8)]
        self.assertEqual(self.ok({"commands": cmds})[0], cmds)

    def test_faults_named_in_the_text(self):
        for p in (
            None, [], "x", 3,
            {"extra": 1},
            {"commands": {}},
            {"commands": [{"type": "jump"}]},
            {"commands": [{"type": "turn", "side": "up"}]},
            {"commands": [{"type": "turn"}]},
            {"commands": [{"type": "aim", "dir": 8}]},
            {"commands": [{"type": "aim", "dir": -1}]},
            {"commands": [{"type": "aim", "dir": 2.0}]},
            {"commands": [{"type": "aim", "dir": True}]},
            {"commands": [{"type": "aim", "dir": "2"}]},
            {"commands": [{"type": "aim"}]},
            {"commands": [{"type": "go", "dir": 1}]},
            {"commands": [{"type": "fire", "x": 1}]},
            {"commands": ["go"]},
            {"commands": [{"type": "go"}] * 17},
            {"speech": "hi"},
            {"speech": ["a", "b"]},
            {"speech": [1]},
            {"loadout": "shield"},
            {"loadout": None},
        ):
            self.fault(p)

    def test_sixteen_commands_is_the_limit(self):
        self.assertEqual(len(self.ok({"commands": [{"type": "wait"}] * 16})[0]), 16)

    def test_speech_is_trimmed_and_truncated_not_rejected(self):
        self.assertEqual(self.ok({"speech": ["  " + "x" * 60 + "  "]})[1], ["x" * 40])

    def test_loadout_only_on_first_call(self):
        self.assertEqual(self.ok({"loadout": "boost"}, first=True)[2], "boost")
        self.assertEqual(self.ok({"loadout": None}, first=True)[2], None)
        self.assertEqual(self.ok({"loadout": "x" * 30}, first=True)[2], "x" * 16)
        self.fault({"loadout": 3}, first=True)

    def test_parser_agrees_with_the_official_action_schema(self):
        schema = doc_json_blocks()[2]
        cases = [
            {}, {"commands": [{"type": "go"}]}, {"commands": [{"type": "aim", "dir": 7}], "speech": ["a"]},
            {"commands": [{"type": "aim", "dir": 8}]}, {"commands": [{"type": "turn", "side": "x"}]},
            {"commands": [{"type": "go", "k": 1}]}, {"x": 1}, {"speech": ["a", "b"]}, {"commands": [{"type": "wait"}] * 17},
            {"commands": [{"type": "turn", "side": "left"}, {"type": "bomb"}, {"type": "skill"}], "loadout": "pierce"},
        ]  # fmt: skip
        for c in cases:
            schema_ok = not validate(schema, c)
            try:
                parse_packet(c, first=True)
                parser_ok = True
            except PacketFault:
                parser_ok = False
            self.assertEqual(schema_ok, parser_ok, json.dumps(c))


if __name__ == "__main__":
    unittest.main()
