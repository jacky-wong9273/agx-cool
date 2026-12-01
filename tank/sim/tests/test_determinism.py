"""Determinism, invariants under random play, the match runner and the JavaScript host."""

import hashlib
import json
import os
import random
import tempfile
import unittest
from collections import Counter

from tank.sim import corpus, parity
from tank.sim import rules as R
from tank.sim.arena import DEFAULTS, VARIANTS, Arena
from tank.sim.jshost import JsHost, JsPolicy
from tank.sim.match import Match, play
from tank.sim.tests.util import ROOT

KINDS = [{"type": k} for k in ("go", "go", "go", "fire", "fire", "skill", "bomb", "wait")]
KINDS += [{"type": "turn", "side": "left"}, {"type": "turn", "side": "right"}]
BAD = [None, 7, {"commands": 3}, {"x": 1}, {"commands": [{"type": "aim", "dir": 9}]}, {"speech": [1]}, {"commands": [{}]}]


class RandomPolicy:
    def __init__(self, seed, bad=0.0):
        self.rng = random.Random(seed)
        self.bad = bad

    def act(self, obs):
        rng = self.rng
        if rng.random() < self.bad:
            return rng.choice(BAD)
        cmds = [rng.choice(KINDS) for _ in range(rng.randrange(0, 5))]
        if rng.random() < 0.5:
            cmds.insert(rng.randrange(len(cmds) + 1), {"type": "aim", "dir": rng.randrange(8)})
        p = {"commands": cmds}
        if obs["first"]:
            p["loadout"] = rng.choice(list(R.SKILLS) + ["nothing"])
        return p


def digest(m: Match) -> str:
    h = hashlib.sha256()
    h.update(json.dumps(m.arena.log, sort_keys=True).encode())
    h.update(json.dumps(m.arena.frame(), sort_keys=True).encode())
    h.update(json.dumps(m.arena.rows()).encode())
    return h.hexdigest()


def run_random(seed, bad=0.0, check=None, **kw):
    m = Match(seed, [RandomPolicy(seed * 10 + s, bad) for s in range(4)], record=True, **kw)
    while not m.step():
        if check:
            check(m.arena)
    return m


class Determinism(unittest.TestCase):
    def test_equal_seed_and_actions_reproduce_the_match(self):
        for seed in (1, 2, 3):
            a, b = run_random(seed), run_random(seed)
            self.assertEqual(digest(a), digest(b))
            self.assertEqual(a.arena.result(), b.arena.result())

    def test_different_seeds_differ(self):
        self.assertNotEqual(digest(run_random(1)), digest(run_random(2)))

    def test_supply_stream_does_not_depend_on_play(self):
        def supplies(m):
            return [(t, e["id"], e["kind"]) for t, e in m.arena.log if e["type"] == "pickup"]

        a = Arena(9)
        a.external = {0, 1, 2, 3}
        first = None
        for _ in range(60):
            a.begin()
            a.finish({}, {s: [] for s in range(4)})
        first = [(p[1], p[2], p[3]) for p in a.pickups]
        b = Arena(9)
        b.external = {0, 1, 2, 3}
        for i in range(60):
            b.begin()
            b.finish({}, {s: [{"type": "turn", "side": "left"}] for s in range(4)})
        self.assertEqual(first, [(p[1], p[2], p[3]) for p in b.pickups])


class Invariants(unittest.TestCase):
    def check(self, a: Arena):
        n = a.n
        cells = {}
        for t in a.tanks:
            self.assertTrue(0 <= t.hp <= R.MAX_HP and 0 <= t.ammo <= R.MAX_AMMO and 0 <= t.lives <= a.config_lives)
            self.assertEqual(t.lives + t.deaths, a.config_lives)
            self.assertTrue(0 <= t.fire_cd <= R.FIRE_COOLDOWN and 0 <= t.reload <= R.RELOAD_TICKS)
            self.assertTrue(0 <= t.skill_cd <= 150 and 0 <= t.bomb_cd <= R.BOMB_COOLDOWN)
            self.assertEqual(t.ammo == R.MAX_AMMO, t.reload == 0)
            self.assertEqual(t.shield_hp > 0, "shield" in t.effects)
            self.assertTrue(all(v > 0 for v in t.effects.values()))
            if not t.alive:
                self.assertEqual((t.hp, t.queue, t.effects, t.moving), (0, [], {}, False))
                continue
            for c in t.cells():
                self.assertIn(a.grid[c[1]][c[0]], R.PASSABLE)
                self.assertNotIn(c, cells, f"tick {a.tick}: two tanks claim {c}")
                cells[c] = t.seat
        for sh in a.shells:
            self.assertTrue(0 <= sh.x <= 2 * n and 0 <= sh.y <= 2 * n and sh.bounces <= R.MAX_BOUNCES)
            # between ticks a shell is on a cell centre, so the cell that decides its visibility is never in doubt
            self.assertEqual((sh.x % 2, sh.y % 2), (1, 1), f"tick {a.tick}: shell off a cell centre")
        self.assertLessEqual(sum(1 for p in a.pickups if p[1] == "star"), 1)
        self.assertLessEqual(sum(1 for p in a.pickups if p[1] != "star"), R.MAX_CRATES)
        self.assertLessEqual(len({b[1] for b in a.bombs}), len(a.bombs))
        self.assertEqual(len({b[1] for b in a.bombs}), len(a.bombs), "one bomb per seat")
        for y in range(n):
            self.assertEqual(a.grid[y][0] + a.grid[y][n - 1], "ss")

    def test_random_play_keeps_every_invariant(self):
        ended = set()
        cover = Counter()
        for seed in range(12):
            m = run_random(seed, check=self.check, map_size=(17, 21, 25)[seed % 3], lives=1 + seed % 5,
                           max_ticks=300 if seed % 4 == 3 else 1200)
            res = m.arena.result()
            ended.add(res["reason"])
            self.assertEqual(res["faults"], [0, 0, 0, 0])
            self.assertEqual(sorted(res["ranks"])[0], 0)
            for st in res["standings"]:
                self.assertEqual(st["points"], 3 * st["kills"] + 2 * st["stars"] + 2 * st["lives"])
            self.assertEqual(sum(t.kills for t in m.arena.tanks), sum(len(e["killers"]) for _, e in m.arena.log if e["type"] == "kill"))
            cover.update(m.arena.cover)
        self.assertEqual(ended, {"last_standing", "time_limit"})
        # Two clauses of the text that cannot fire on an official field. Shells move in lockstep and
        # share coordinate parity, so two that approach each other meet on one point and never swap.
        # The border is steel and steel is never destroyed, so a move off the field is blocked_terrain.
        self.assertGreater(sum(v for k, v in cover.items() if k.startswith("shell.clash.same_point")), 0)
        self.assertEqual(cover["shell.clash.swapped"], 0)
        self.assertGreater(cover["rejected.go.blocked_terrain"], 0)
        self.assertEqual(cover["rejected.go.out_of_bounds"], 0)

    def test_malformed_packets_never_break_the_engine(self):
        for seed in range(4):
            m = run_random(seed, bad=0.3, check=self.check, max_ticks=400)
            res = m.arena.result()
            self.assertTrue(all(f > 0 for f in res["faults"]))
            self.assertEqual(res["left"], [False] * 4, "a parse fault is not a forfeit")

    def test_every_variant_alternative_runs(self):
        for name, values in VARIANTS.items():
            self.assertEqual(DEFAULTS[name], values[0])
            for alt in values[1:]:
                run_random(5, max_ticks=300, variants={name: alt})
        with self.assertRaises(ValueError):
            Arena(1, variants={"reveal_extra": 9})
        with self.assertRaises(ValueError):
            Arena(1, variants={"no_such": 1})


class Thrower:
    def __init__(self, at):
        self.at, self.calls = at, 0

    def act(self, obs):
        self.calls += 1
        if self.calls >= self.at:
            raise RuntimeError("boom")
        return {"commands": [{"type": "wait"}]}


class Idle:
    last_ms = 0.0

    def act(self, obs):
        return {}


class Runner(unittest.TestCase):
    def test_an_exception_latches_the_seat_and_every_later_call_is_a_fault(self):
        m = Match(4, [Thrower(3), Idle(), Idle(), Idle()], max_ticks=300)
        res = m.run()
        self.assertEqual(res["left"], [True, False, False, False])
        self.assertEqual(m.policies[0].calls, 3, "a latched strategy is not invoked again")
        self.assertEqual(res["faults"][0], res["calls"][0] - 2)
        self.assertEqual(res["errors"][0][:2], [5, 0], "calls on ticks 1, 3, 5")
        self.assertEqual(res["ranks"], [0, 0, 0, 0], "engine ranks use the normal keys")
        self.assertEqual(res["placement"], [3, 0, 0, 0], "settlement puts the seat that left last")
        self.assertFalse(res["void"])

    def test_all_seats_leaving_voids_the_match(self):
        res = play(4, [Thrower(1) for _ in range(4)], max_ticks=300)
        self.assertTrue(res["void"])
        self.assertEqual(res["placement"], [0, 0, 0, 0])

    def test_time_budget(self):
        class Slow(Idle):
            last_ms = 250.0

        class Steady(Idle):
            last_ms = 150.0

        res = play(4, [Slow(), Steady(), Idle(), Idle()], max_ticks=300, budget={"scale": 1.0})
        self.assertEqual(res["left"], [True, True, False, False])
        errors = {seat: (tick_, why) for tick_, seat, why in res["errors"]}
        self.assertEqual(errors[0], (1, "act() over its time limit"))
        self.assertEqual(errors[1][1], "seat CPU budget exhausted")
        self.assertAlmostEqual(res["cpu_s"][1], 10.05, places=2)

    def test_four_policies_are_required(self):
        with self.assertRaises(ValueError):
            Match(1, [Idle()] * 3)


class JavaScriptHost(unittest.TestCase):
    def baselines(self, host, seed):
        names = ("controller", "rusher", "sniper", "ambusher")
        return [JsPolicy(host, f"s{i}", file=os.path.join(ROOT, "tank", "baselines", n + ".js"), seed=seed + i) for i, n in enumerate(names)]

    def test_sample_strategies_play_a_whole_match_without_faults_and_reproducibly(self):
        with JsHost() as host:
            out = []
            for _ in range(2):
                m = Match(21, self.baselines(host, 100), record=True)
                res = m.run()
                self.assertEqual((res["faults"], res["errors"]), ([0, 0, 0, 0], []))
                out.append(digest(m))
            self.assertEqual(out[0], out[1], "a seeded Math.random makes the match reproducible")
            m = Match(21, self.baselines(host, 200), record=True)
            m.run()
            self.assertNotEqual(digest(m), out[0])

    def test_contexts_are_separate_and_errors_are_reported(self):
        with JsHost() as host:
            a = JsPolicy(host, "a", source="let n = 0; function act(o) { n += 1; return {commands: [], speech: [String(n)]}; }")
            b = JsPolicy(host, "b", source="let n = 100; function act(o) { n += 1; return {commands: [], speech: [String(n)]}; }")
            self.assertEqual([a.act({})["speech"], a.act({})["speech"], b.act({})["speech"]], [["1"], ["2"], ["101"]])
            bad = JsPolicy(host, "c", source="function act(o) { throw new Error('nope'); }")
            with self.assertRaises(Exception) as cm:
                bad.act({})
            self.assertIn("nope", str(cm.exception))
            und = JsPolicy(host, "d", source="function act(o) { }")
            self.assertIsNone(und.act({}), "undefined becomes a packet fault, not an exception")
            arr = JsPolicy(host, "e", source="function act(o) { return {a: Array.isArray(o.map), b: o.map instanceof Array}; }")
            self.assertEqual(arr.act({"map": ["x"]}), {"a": True, "b": True})

    def test_integer_valued_floats_reach_the_parser_as_integers(self):
        with JsHost() as host:
            p = JsPolicy(host, "a", source="function act(o) { return {commands: [{type: 'aim', dir: 4 / 2}]}; }")
            self.assertEqual(p.act({}), {"commands": [{"type": "aim", "dir": 2}]})


class OfficialCorpus(unittest.TestCase):
    """The full differential against the official replays the engine was built on; skipped when their commit is absent."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = corpus.extract(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_tick_and_every_observation_matches(self):
        if self.dir is None:
            c = corpus.CONSTRUCTION
            self.skipTest(f"corpus commit {c.commit[:8]} not in this clone; git fetch origin {c.fetch}")
        rep = parity.run(self.dir, "seeded", detail=1)
        t = rep["totals"]
        self.assertEqual((t["replays"], t["exports"], t["seeded"]), (30, 26, 26))
        self.assertEqual((t["ticks"], t["ticks_diff"]), (30487, 0))
        self.assertEqual(t["replays_state_exact"], 30)
        self.assertEqual(t["replays_result_exact"], 30)
        self.assertEqual((t["obs_rows"], t["obs_rows_diff"]), (5973, 0))
        self.assertEqual((t["exports_obs_exact"], t["export_call_ticks_exact"], t["export_identity_ok"]), (26, 26, 26))
        self.assertEqual((t["map_from_seed_exact"], t["spawn_rule_ok"]), (26, 26))
        self.assertEqual((t["supply_star_ok"], t["supply_crate_ok"]), (414, 84))
        self.assertNotIn("supply_star_diff", t)
        self.assertNotIn("supply_crate_diff", t)


class OfficialHeldOut(unittest.TestCase):
    """Official replays that played no part in building the engine (2026-10-14 to 2026-11-09)."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dirs = {s.name: corpus.extract(cls.tmp.name, s) for s in corpus.SETS if s.role == "held_out"}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_tick_and_every_observation_matches(self):
        have = {k: v for k, v in self.dirs.items() if v}
        if not have:
            need = ", ".join(sorted({s.fetch for s in corpus.SETS if s.role == "held_out"}))
            self.skipTest(f"no held-out commit is in this clone; git fetch origin {need}")
        rep = parity.run_sets(have, "seeded")
        t = rep["by_role"]["held_out"]
        self.assertEqual(t["ticks_diff"], 0)
        self.assertEqual(t["replays_state_exact"], t["replays"])
        self.assertEqual(t["replays_result_exact"], t["replays"])
        self.assertEqual(t["obs_rows_diff"], 0)
        self.assertEqual((t["exports_obs_exact"], t["export_call_ticks_exact"], t["export_identity_ok"]), (t["exports"],) * 3)
        self.assertEqual((t["map_from_seed_exact"], t["spawn_rule_ok"]), (t["seeded"], t["seeded"]))
        self.assertNotIn("supply_star_diff", t)
        self.assertNotIn("supply_crate_diff", t)
        if len(have) == len(self.dirs):
            self.assertEqual((t["replays"], t["ticks"], t["exports"], t["obs_rows"]), (44, 47166, 44, 12694))
            self.assertEqual((t["supply_star_ok"], t["supply_crate_ok"]), (737, 158))
            # behaviour the construction set never showed
            self.assertEqual(rep["coverage_by_role"]["held_out"].get("bomb.hits_moving_tank.start_cell_only"), 8)


class Identity(unittest.TestCase):
    """parity.identity: an export is compared with a replay only as the seat and the job its own contents name."""

    def pair(self):
        replay = {"job": "job-a", "rules": "rsi-tank-3.1", "result": {"ranks": [0, 1, 2, 3], "steps": 900}}
        rows = [{"seat": 2, "step": t, "observation": {"me": {"seat": 2}}} for t in (1, 3, 5)]
        export = {"meta": {"job_id": "job-a", "rules_version": "rsi-tank-3.1", "participants": [{"seat": 2, "agent_id": "x"}]},
                  "rows": rows, "outcome": {"ranks": [0, 1, 2, 3], "steps": 900}}  # fmt: skip
        return replay, export

    def test_a_matching_pair_has_no_problem(self):
        self.assertEqual(parity.identity(*self.pair()), [])

    def test_another_job_another_seat_or_another_result_is_reported(self):
        replay, export = self.pair()
        export["meta"]["job_id"] = "job-b"
        self.assertIn("export of job job-b", parity.identity(replay, export)[0])
        replay, export = self.pair()
        export["rows"][1]["observation"]["me"]["seat"] = 1
        self.assertEqual(parity.identity(replay, export), ["an observation is of another seat"])
        replay, export = self.pair()
        export["rows"][2]["seat"] = 0
        self.assertIn("rows of seats", parity.identity(replay, export)[0])
        replay, export = self.pair()
        export["meta"]["participants"] = [{"seat": 0, "agent_id": "x"}]
        self.assertEqual(parity.identity(replay, export), ["the metadata names no participant for seat 2"])
        replay, export = self.pair()
        export["outcome"]["ranks"] = [3, 2, 1, 0]
        self.assertEqual(parity.identity(replay, export), ["the export's outcome ranks is not the replay's"])
        replay, export = self.pair()
        export["meta"]["rules_version"] = "rsi-tank-3.2"
        self.assertIn("rules", parity.identity(replay, export)[0])


class SlotCheck(unittest.TestCase):
    """parity.slot_faults: the commands a frame shows a tank executing must fit the slots of one tick."""

    def tank(self, **kw):
        a = Arena(3)
        t = a.tanks[0]
        t.skill = "boost"
        for k, v in kw.items():
            setattr(t, k, v)
        return a, t

    def test_one_hull_and_one_crew_command_per_tick(self):
        a, t = self.tank()
        go, turn, fire, aim = ({"type": k} for k in ("go", "turn", "fire", "aim"))
        self.assertEqual(parity.slot_faults(a, t, [go, fire], None), [])
        self.assertEqual(parity.slot_faults(a, t, [turn, go], None), ["slots.hull"])
        self.assertEqual(parity.slot_faults(a, t, [aim, fire], None), ["slots.crew"])
        t.moving = True
        self.assertEqual(parity.slot_faults(a, t, [fire], None), [])
        self.assertEqual(parity.slot_faults(a, t, [go], None), ["slots.hull_while_moving"])

    def test_boost_gives_one_free_turn_and_only_while_it_is_active(self):
        go, turn, skill = ({"type": k} for k in ("go", "turn", "skill"))
        a, t = self.tank(effects={"boost": 5})
        cover = Counter()
        self.assertEqual(parity.slot_faults(a, t, [turn, go], cover), [])
        self.assertEqual(parity.slot_faults(a, t, [turn, turn], cover), [])
        self.assertEqual(parity.slot_faults(a, t, [turn, turn, go], cover), ["slots.hull"])
        self.assertEqual(parity.slot_faults(a, t, [go, go], cover), ["slots.hull"])
        self.assertEqual(cover["frames.hull.boost.go+turn"], 1)
        a.v["boost_free_turn"] = False
        self.assertEqual(parity.slot_faults(a, t, [turn, go], None), ["slots.hull"])
        # the tick in which boost starts: slots were assigned before the skill took effect
        a, t = self.tank()
        self.assertEqual(parity.slot_faults(a, t, [skill, turn, go], cover), ["slots.hull"])
        self.assertEqual(parity.slot_faults(a, t, [skill, go], cover), [])
        self.assertEqual(cover["frames.hull.boost_starts_this_tick.go"], 1)


if __name__ == "__main__":
    unittest.main()
