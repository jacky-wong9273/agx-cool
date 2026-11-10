"""sc48 is the sc1 bytes with an early cooldown hold inside Chebyshev 4.

The hold counts are a bridge wrap. They do not use stream 83_000_000.
"""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

from tank.scripted.evaluate import check_stream
from tank.scripted.harness import Bot, Bridge, hold_observation, play

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC48 = HERE / "candidates" / "sc48.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"
CAND_SHA = "d0d15059fe040d0df5f445cb41faee2efc47295be258708d1d89bf97efe4f12a"
PREREG = REPO / "docs" / "tank" / "traces" / "sc48_2026-11-10" / "prereg.json"
PREREG_SHA = "65a85de4281585ce4e7632c581eab352ad8557465a670099893eb25b45723e2e"


def fields(text: str) -> dict[str, str]:
    body = text.split("// @@P_BEGIN", 1)[1].split("// @@P_END", 1)[0]
    found = re.search(r"const P = \{([\s\S]*?)\n\}", body)
    if not found:
        raise AssertionError("P block missing")
    out = {}
    for line in found.group(1).splitlines():
        line = line.strip().rstrip(",")
        if not line:
            continue
        key, value = line.split(":", 1)
        out[key.strip()] = value.strip()
    return out


def _map21():
    row = "s" + "." * 19 + "s"
    return ["s" * 21, *([row] * 19), "s" * 21]


def _obs(me, rivals, pickups=None, shells=None, tick=100):
    return {
        "tick": tick,
        "first": False,
        "size": 21,
        "center": [10.5, 10.5],
        "me": me,
        "rivals": rivals,
        "board": [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
        "shells": shells or [],
        "pickups": pickups or [],
        "bombs": [],
        "map": _map21(),
        "events": [],
    }


def _me(**extra):
    base = {
        "seat": 0, "x": 10.5, "y": 10.5, "cell": [10, 10], "moving": False, "hull": 0, "turret": 4,
        "hp": 3, "ammo": 0, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 5,
        "effects": {}, "shieldHp": 0, "pierce": False,
        "bombCd": 0, "bombActive": False,
        "lives": 3, "score": 0, "kills": 0, "deaths": 0, "stars": 0,
    }
    base.update(extra)
    return base


def _rival(cell, turret=0):
    return {
        "seat": 1, "x": cell[0] + 0.5, "y": cell[1] + 0.5, "cell": list(cell), "moving": False,
        "hull": 0, "turret": turret, "hp": 3, "effects": {},
    }


def _types(commands):
    return [c["type"] for c in commands]


def _zeros(meta):
    for key in (
        "early_hold_take", "early_hold_star_skip", "early_hold_kit_skip",
        "early_hold_line_skip", "early_hold_cover_skip", "early_hold_leave",
    ):
        if meta[key] != 0:
            return key
    return None


class Sc48Bytes(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_the_early_hold_changes(self):
        sc1 = SC1.read_text()
        sc48 = SC48.read_text()
        body = sc48.split("// @@P_END", 1)[1]
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("__earlyHold", sc48)
        self.assertNotIn("__countEarlyHold", sc48)
        self.assertNotIn("repairSteps: 8", sc48)
        self.assertNotIn("ammoSteps: 16", sc48)
        self.assertNotIn("turnAware: 0", sc48)
        self.assertNotIn("dodge: 0", sc48)
        self.assertNotIn("oneCast: 0", sc48)
        gate = sc48.split("if (P.earlyCdHold && !shieldUp && me.skillCd > 0 && game.tick < 400 && cheb(me.cell, c) <= 4)", 1)[1]
        gate = gate.split("if (P.lowRetreatHp", 1)[0]
        self.assertNotIn("goFor", gate)
        self.assertIn("aimOrWait(me, game, t);", gate)
        self.assertIn("game.tick < 400", sc48)
        self.assertNotIn("game.tick >= 400", sc48)
        self.assertEqual(sc48.count("const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];"), 1)
        a, b = fields(sc1), fields(sc48)
        self.assertEqual(set(b) - set(a), {"earlyCdHold"})
        self.assertNotIn("bankedCdLeave", b)
        self.assertEqual(b["speech"], '"sc48"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["earlyCdHold"], "1")
        self.assertNotIn("earlyCdHold", a)
        for key in (
            "repairFirstHp", "repairHp", "repairSteps", "ammoAt", "ammoSteps", "lineStep", "fireRange",
            "fireCdMax", "fireAmmoMin", "skillHp", "skillLineR", "skillOnThreat", "skillRivalD", "starSteps",
            "starRace", "dodge", "dodgeShielded", "turnAware", "waitTicks", "hitFloor", "threatLook", "threatR",
            "holdR", "stride", "earlyNoTrade", "coverWait", "approachR", "skipGuarded", "skipShielded",
            "lowRetreatHp", "oneCast",
        ):
            self.assertEqual(b[key], a[key], key)
        harness = (HERE / "harness.py").read_text()
        self.assertIn("skill_multi_cmd_hash", harness)
        self.assertIn("hold_cmd_hash", harness)
        self.assertIn("leave_cmd_hash", harness)
        self.assertEqual(b["dodge"], "1")
        self.assertEqual(b["oneCast"], "1")
        self.assertEqual(b["turnAware"], "1")
        self.assertEqual(b["repairSteps"], "16")
        self.assertEqual(b["ammoSteps"], "999")
        self.assertEqual(b["skillOnThreat"], "1")
        self.assertEqual(b["repairFirstHp"], "1")
        self.assertEqual(b["repairHp"], "2")
        self.assertEqual(b["ammoAt"], "1")
        self.assertEqual(b["lineStep"], "1")
        self.assertEqual(b["holdR"], "6")
        self.assertEqual(b["coverWait"], "1")

    def test_prereg_locks_these_bytes(self):
        raw = PREREG.read_bytes()
        doc = json.loads(raw)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), PREREG_SHA)
        self.assertEqual(hashlib.sha256(SC48.read_bytes()).hexdigest(), CAND_SHA)
        self.assertEqual(doc["candidate_sha256"], CAND_SHA)
        self.assertEqual(doc["reference_sha256"], SC1_SHA)
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc48.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 83_000_000)
        self.assertEqual(doc["metric"]["z"], 1.645)
        self.assertEqual(doc["sample_size"]["planning_sd"], 0.44138757910420257)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        self.assertIn("15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9", doc["tip"]["note"])
        self.assertNotIn("TEST stays sc43", doc["tip"]["note"])
        self.assertIn("hold_cmd_hash", doc["rules"]["lever"])
        self.assertIn("4eeee5288c33c13783914725ab12dfa459f9eb9d152319c4f3d5317eef04cbf8", doc["rules"]["runtime"])
        budget = REPO / "docs" / "tank" / "traces" / "sc48_2026-11-10" / "budget.json"
        self.assertEqual(
            hashlib.sha256(budget.read_bytes()).hexdigest(),
            "4eeee5288c33c13783914725ab12dfa459f9eb9d152319c4f3d5317eef04cbf8",
        )
        self.assertTrue(json.loads(budget.read_text())["ok"])
        with self.assertRaises(SystemExit):
            check_stream(83_000_000, str(SC48), str(SC1), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(83_000_000, str(SC48), str(SC1), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(83_000_000, str(SC48), str(SC1), None, False, seeds=5400)
        with self.assertRaises(SystemExit):
            check_stream(82_000_000, str(SC48), str(SC1), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(82_000_000, str(SC48), str(SC1), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        for base in (73_000_000, 75_000_000, 76_000_000, 77_000_000, 78_000_000, 79_000_000, 80_000_000, 81_000_000):
            with self.assertRaises(SystemExit):
                check_stream(base, str(SC48), str(SC1), str(PREREG), False)


class Sc48Hold(unittest.TestCase):
    def _act(self, bridge, path, rivals, pickups=None, shells=None, tick=100, **me):
        sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
        bridge.reset(sid, 1)
        out, err, meta = bridge.act(sid, _obs(_me(**me), rivals, pickups, shells, tick))
        self.assertFalse(err, out)
        self.assertIsInstance(out, dict)
        return out, meta

    def test_hold_observation_matches_the_gate(self):
        me = _me()
        obs = _obs(me, [_rival([14, 14])])
        self.assertTrue(hold_observation(obs))
        self.assertFalse(hold_observation(_obs(_me(skillCd=0), [_rival([14, 14])])))
        self.assertFalse(hold_observation(_obs(_me(effects={"shield": 2}), [_rival([14, 14])])))
        self.assertFalse(hold_observation(_obs(me, [_rival([14, 14])], tick=400)))
        self.assertTrue(hold_observation(_obs(me, [_rival([14, 14])], tick=399)))
        self.assertFalse(hold_observation(_obs(_me(cell=[15, 10], x=15.5, y=10.5), [_rival([14, 14])])))
        self.assertTrue(hold_observation(_obs(_me(cell=[14, 10], x=14.5, y=10.5, stars=0), [_rival([14, 14])])))

    def test_star_kit_line_and_cover_are_held_at_zero_stars(self):
        bridge = Bridge()
        star = [["star", 10.5, 12.5]]
        kit = [["repair", 12.5, 10.5]]
        try:
            held, meta = self._act(bridge, SC48, [_rival([10, 14])], star)
            chased, meta1 = self._act(bridge, SC1, [_rival([10, 14])], star)
            self.assertEqual(_types(held["commands"]), ["wait", "wait"])
            self.assertIn("go", _types(chased["commands"]))
            self.assertEqual(meta["early_hold_take"], 1)
            self.assertEqual(meta["early_hold_star_skip"], 1)
            self.assertEqual(meta["early_hold_kit_skip"], 0)
            self.assertEqual(meta["early_hold_line_skip"], 0)
            self.assertEqual(meta["early_hold_cover_skip"], 0)
            self.assertEqual(meta["early_hold_leave"], 0)
            self.assertIsNone(_zeros(meta1))
            self.assertEqual(held["commands"][0].get("type") != "go", True)

            held, meta = self._act(bridge, SC48, [_rival([14, 14])], kit, hp=1, turret=1)
            chased, meta1 = self._act(bridge, SC1, [_rival([14, 14])], kit, hp=1, turret=1)
            self.assertNotIn("go", _types(held["commands"]))
            self.assertIn("go", _types(chased["commands"]))
            self.assertEqual(meta["early_hold_take"], 1)
            self.assertEqual(meta["early_hold_kit_skip"], 1)
            self.assertEqual(meta["early_hold_star_skip"], 0)
            self.assertEqual(meta["early_hold_leave"], 0)
            self.assertIsNone(_zeros(meta1))

            held, meta = self._act(bridge, SC48, [_rival([11, 11])], turret=3)
            chased, meta1 = self._act(bridge, SC1, [_rival([11, 11])], turret=3)
            self.assertEqual(_types(held["commands"]), ["wait", "wait"])
            self.assertIn("go", _types(chased["commands"]))
            self.assertEqual(meta["early_hold_take"], 1)
            self.assertEqual(meta["early_hold_line_skip"], 1)
            self.assertEqual(meta["early_hold_leave"], 0)
            self.assertIsNone(_zeros(meta1))

            held, meta = self._act(bridge, SC48, [_rival([10, 16])])
            chased, meta1 = self._act(bridge, SC1, [_rival([10, 16])])
            self.assertNotIn("go", _types(held["commands"]))
            self.assertIn("go", _types(chased["commands"]))
            self.assertEqual(meta["early_hold_take"], 1)
            self.assertEqual(meta["early_hold_cover_skip"], 1)
            self.assertEqual(meta["early_hold_star_skip"], 0)
            self.assertEqual(meta["early_hold_leave"], 0)
            self.assertIsNone(_zeros(meta1))
        finally:
            bridge.close()

    def test_false_predicate_matches_sc1_and_combat_head_stays(self):
        bridge = Bridge()
        star = [["star", 10.5, 12.5]]
        far = [_rival([10, 14])]
        try:
            cases = [
                dict(rivals=far, pickups=star, tick=400),
                dict(rivals=far, pickups=star, tick=399, skillCd=0),
                dict(rivals=far, pickups=star, effects={"shield": 2}),
                dict(rivals=far, pickups=star, cell=[15, 10], x=15.5, y=10.5),
                dict(rivals=[_rival([14, 12])], pickups=[["star", 14.5, 14.5]], cell=[14, 10], x=14.5, y=10.5, tick=400),
            ]
            for case in cases:
                held, meta = self._act(bridge, SC48, **case)
                chased, meta1 = self._act(bridge, SC1, **case)
                self.assertEqual(held["commands"], chased["commands"], case)
                self.assertIsNone(_zeros(meta), case)
                self.assertIsNone(_zeros(meta1), case)

            band, meta = self._act(
                bridge, SC48, [_rival([14, 14])], [["star", 12.5, 10.5]],
                cell=[14, 10], x=14.5, y=10.5, turret=4,
            )
            self.assertEqual(meta["early_hold_take"], 1)
            self.assertEqual(meta["early_hold_star_skip"], 1)
            self.assertNotIn("go", _types(band["commands"]))

            dodge_shells = [[10.5, 10.5, 2, 1]]
            held, meta = self._act(bridge, SC48, far, star, dodge_shells)
            chased, meta1 = self._act(bridge, SC1, far, star, dodge_shells)
            self.assertEqual(held["commands"], chased["commands"])
            self.assertIn("go", _types(held["commands"]))
            self.assertEqual(meta["early_hold_take"], 0)
            self.assertIsNone(_zeros(meta1))

            fired_r = [_rival([10, 12])]
            held, meta = self._act(bridge, SC48, fired_r, ammo=3, turret=4)
            chased, meta1 = self._act(bridge, SC1, fired_r, ammo=3, turret=4)
            self.assertEqual(held["commands"], chased["commands"])
            self.assertIn("fire", _types(held["commands"]))
            self.assertEqual(meta["early_hold_take"], 0)
            self.assertIsNone(_zeros(meta1))
        finally:
            bridge.close()

    def test_one_match_hold_hash_diverges_off_the_confirmatory_stream(self):
        # Seed 12345 is not stream 83_000_000. This does not open that stream.
        bridge = Bridge()
        try:
            opps = [Bot("sc1", str(SC1.resolve())) for _ in range(3)]
            cand = play(bridge, [Bot("sc48", str(SC48.resolve())), *opps], 12345)
            ref = play(bridge, [Bot("sc1", str(SC1.resolve())), *opps], 12345)
        finally:
            bridge.close()
        a, b = cand["seats"][0], ref["seats"][0]
        self.assertGreater(a["hold_calls"], 0)
        self.assertNotEqual(a["hold_cmd_hash"], b["hold_cmd_hash"])
        self.assertNotEqual(a["cmd_hash"], b["cmd_hash"])
        self.assertGreater(a["early_hold_take"], 0)
        self.assertEqual(a["early_hold_leave"], 0)
        self.assertEqual(b["early_hold_take"], 0)
        self.assertEqual(b["early_hold_star_skip"], 0)
        self.assertEqual(b["early_hold_kit_skip"], 0)
        self.assertEqual(b["early_hold_line_skip"], 0)
        self.assertEqual(b["early_hold_cover_skip"], 0)
        self.assertEqual(b["early_hold_leave"], 0)
        self.assertEqual(a["errors"], 0)
        self.assertEqual(b["errors"], 0)


if __name__ == "__main__":
    unittest.main()
