"""sc50 is the sc1 bytes plus speech, P.earlyCdLineAvoid, and the avoid-set reroute.

The gate counts are assignments on that gate. They do not use stream 85_000_000.
"""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

from tank.scripted.harness import Bot, Bridge, early_cd_lineavoid_state

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC50 = HERE / "candidates" / "sc50.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"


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


def _obs(me, rivals, pickups=None, tick=100):
    return {
        "tick": tick,
        "first": False,
        "size": 21,
        "center": [10.5, 10.5],
        "me": me,
        "rivals": rivals,
        "board": [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
        "shells": [],
        "pickups": pickups or [],
        "bombs": [],
        "map": _map21(),
        "events": [],
    }


def _me(**extra):
    base = {
        "seat": 0, "x": 10.5, "y": 10.5, "cell": [10, 10], "moving": False, "hull": 0, "turret": 0,
        "hp": 3, "ammo": 4, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 5,
        "effects": {}, "shieldHp": 0, "pierce": False,
        "bombCd": 0, "bombActive": False,
        "lives": 3, "score": 0, "kills": 0, "deaths": 0, "stars": 0,
    }
    base.update(extra)
    if "cell" in extra:
        base["x"] = extra["cell"][0] + 0.5
        base["y"] = extra["cell"][1] + 0.5
    return base


def _rival(cell):
    return {
        "seat": 1, "x": cell[0] + 0.5, "y": cell[1] + 0.5, "cell": list(cell), "moving": False,
        "hull": 0, "turret": 0, "hp": 3, "effects": {},
    }


def _types(commands):
    return [c["type"] for c in commands]


class Sc50Bytes(unittest.TestCase):
    def test_prereg_locks_these_bytes(self):
        raw = (REPO / "docs/tank/traces/sc50_2026-11-10/prereg.json").read_bytes()
        self.assertEqual(
            hashlib.sha256(raw).hexdigest(),
            "8647d6369139d95aab8f56c9ae234c3654ba96da00a4621c1c94a33d990641c6",
        )
        doc = json.loads(raw)
        self.assertEqual(doc["candidate_sha256"], hashlib.sha256(SC50.read_bytes()).hexdigest())
        self.assertEqual(doc["reference_sha256"], hashlib.sha256(SC1.read_bytes()).hexdigest())
        self.assertEqual(doc["seed_base"], 85_000_000)
        self.assertEqual(doc["seeds"], 5400)
        self.assertTrue(doc["multiplicity"]["confirmatory"])
        self.assertEqual(doc["metric"]["z"], 1.645)
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        self.assertFalse(doc["closes_family"])
        self.assertEqual(doc["alignment"], "9a86e0ea20758999792b23805bbe554c5aeb3596")

    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_the_lineavoid_extension_changes(self):
        sc1 = SC1.read_text()
        sc50 = SC50.read_text()
        body = sc50.split("// @@P_END", 1)[1]
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("aimedOn", body)
        self.assertNotIn("bankedCdLeave", body)
        self.assertNotIn("earlyCdHold", body)
        self.assertNotIn("nakedCdNoFire", body)
        self.assertNotIn("repairSteps: 8", sc50)
        self.assertNotIn("ammoSteps: 16", sc50)
        self.assertNotIn("turnAware: 0", sc50)
        self.assertNotIn("dodge: 0", sc50)
        self.assertNotIn("oneCast: 0", sc50)
        floor_c = "const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];"
        self.assertEqual(sc50.count(floor_c), 2)
        self.assertEqual(sc1.count(floor_c), 2)
        self.assertEqual(sc50.count("const floorC = [Math.floor(game.center[0]), Math.floor(game.center[1])];"), 1)
        blast = "for (const c of blastCells(game)) avoid.add(c); // never path through a live blast cross"
        self.assertEqual(sc50.count(blast), 1)
        self.assertIn(blast, sc1)
        trade = "  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;"
        self.assertEqual(sc50.count(trade), 1)
        self.assertEqual(sc1.count(trade), 1)
        fire = "  if (!noTrade && shootIfLined(me, game, targets)) return;"
        self.assertEqual(sc50.count(fire), 1)
        self.assertIn(fire, sc1)
        avoid = "  const avoid = rivalCells(rivals);\n"
        repair = "  if (P.repairFirstHp > 0 && me.hp <= P.repairFirstHp && takeKit(me, game, avoid)) return;\n"
        gate = "  if (P.earlyCdLineAvoid && !shieldUp && me.skillCd > 0 && game.tick < 400 && cheb(me.cell, floorC) <= 4) {\n"
        self.assertEqual(sc50.split(avoid, 1)[1].split(gate, 1)[0], sc1.split(avoid, 1)[1].split(repair, 1)[0])
        region = sc50.split(gate, 1)[1].split(repair, 1)[0]
        self.assertNotIn("aimOrWait", region)
        self.assertNotIn("goFor", region)
        self.assertNotIn("return", region)
        self.assertEqual(sc50.split(repair, 1)[1], sc1.split(repair, 1)[1])
        a, b = fields(sc1), fields(sc50)
        self.assertEqual(set(b) - set(a), {"earlyCdLineAvoid"})
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech"})
        self.assertEqual(b["speech"], '"sc50"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["earlyCdLineAvoid"], "1")
        self.assertNotIn("earlyCdLineAvoid", a)
        for key in (
            "repairFirstHp", "repairHp", "repairSteps", "ammoAt", "ammoSteps", "lineStep", "fireRange",
            "fireCdMax", "fireAmmoMin", "skillHp", "skillLineR", "skillOnThreat", "skillRivalD", "starSteps",
            "starRace", "dodge", "dodgeShielded", "turnAware", "waitTicks", "hitFloor", "threatLook", "threatR",
            "holdR", "stride", "earlyNoTrade", "coverWait", "approachR", "skipGuarded", "skipShielded",
            "lowRetreatHp", "oneCast",
        ):
            self.assertEqual(b[key], a[key], key)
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
        self.assertEqual(b["earlyNoTrade"], "21")
        self.assertEqual(b["lowRetreatHp"], "0")
        harness = (HERE / "harness.py").read_text()
        self.assertIn("lineavoid_cmd_hash", harness)
        self.assertIn("def early_cd_lineavoid_state", harness)


class Sc50Gate(unittest.TestCase):
    def _act(self, bridge, path, obs, params=None):
        bot = Bot(path.stem, str(path.resolve()))
        if params is not None:
            bot = bot.with_params(path.stem, params)
        sid = bridge.slot(bot, 0)
        bridge.reset(sid, 1)
        out, err, meta = bridge.act(sid, obs)
        self.assertFalse(err, path.name)
        self.assertIsInstance(out, dict)
        return out, meta

    def _counts(self, meta, **expect):
        base = {
            "sc50_predicate": 0, "sc50_reroute": 0, "sc50_dead_end": 0,
            "sc50_leave_take": 0, "sc50_hold_take": 0, "sc50_fire_skip": 0,
        }
        base.update(expect)
        for key, value in base.items():
            self.assertEqual(meta[key], value, key)

    def test_state_clause_ignores_hp_and_stars(self):
        rival = [_rival((10, 8))]
        self.assertTrue(early_cd_lineavoid_state(_obs(_me(), rival)))
        self.assertTrue(early_cd_lineavoid_state(_obs(_me(hp=1, stars=3), rival)))
        self.assertTrue(early_cd_lineavoid_state(_obs(_me(hp=3), rival)))
        self.assertFalse(early_cd_lineavoid_state(_obs(_me(skillCd=0), rival)))
        self.assertFalse(early_cd_lineavoid_state(_obs(_me(effects={"shield": True}, shieldHp=1), rival)))
        self.assertFalse(early_cd_lineavoid_state(_obs(_me(), rival, tick=400)))
        self.assertFalse(early_cd_lineavoid_state(_obs(_me(cell=(15, 10)), [_rival((15, 8))])))
        self.assertTrue(early_cd_lineavoid_state(_obs(_me(cell=(14, 10)), [_rival((14, 8))])))

    def test_lined_shot_still_fires_before_the_gate(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(cell=(10, 10), hp=1), [_rival((10, 8))])
            sc50, meta50 = self._act(bridge, SC50, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertIn("fire", _types(sc1["commands"]))
            self.assertEqual(sc50["commands"], sc1["commands"])
            self._counts(meta50)
            self._counts(meta1)
            self.assertEqual(sc50["speech"], ["sc50"])
            self.assertEqual(sc1["speech"], ["sc1"])
        finally:
            bridge.close()

    def test_enlarged_avoid_reroutes_the_star_step(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(cell=(11, 10), hp=3), [_rival((10, 4))], [["star", 8, 10]])
            sc50, meta50 = self._act(bridge, SC50, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertNotEqual(sc50["commands"], sc1["commands"])
            self.assertTrue(any(c["type"] in ("go", "turn") for c in sc50["commands"]))
            self.assertTrue(any(c["type"] in ("go", "turn") for c in sc1["commands"]))
            self.assertNotIn("fire", _types(sc50["commands"]))
            self.assertNotIn("fire", _types(sc1["commands"]))
            self._counts(meta50, sc50_predicate=1, sc50_reroute=1)
            self._counts(meta1)
        finally:
            bridge.close()

    def test_blocked_star_falls_through_to_aim_or_wait(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(cell=(11, 10), hp=3), [_rival((10, 4))], [["star", 10, 10]])
            sc50, meta50 = self._act(bridge, SC50, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertTrue(any(c["type"] in ("go", "turn") for c in sc1["commands"]))
            self.assertFalse(any(c["type"] in ("go", "turn") for c in sc50["commands"]))
            self.assertTrue(any(c["type"] in ("aim", "wait") for c in sc50["commands"]))
            self._counts(meta50, sc50_predicate=1, sc50_dead_end=1)
            self._counts(meta1)
        finally:
            bridge.close()

    def test_predicate_false_matches_sc1_commands(self):
        bridge = Bridge()
        try:
            star = [["star", 8, 10]]
            cases = [
                _obs(_me(cell=(11, 10), skillCd=0), [_rival((10, 4))], star),
                _obs(_me(cell=(11, 10), effects={"shield": True}, shieldHp=1), [_rival((10, 4))], star),
                _obs(_me(cell=(11, 10)), [_rival((10, 4))], star, tick=400),
                _obs(_me(cell=(15, 10)), [_rival((10, 4))], [["star", 12, 10]]),
            ]
            for obs in cases:
                sc50, meta50 = self._act(bridge, SC50, obs)
                sc1, _ = self._act(bridge, SC1, obs)
                self.assertFalse(early_cd_lineavoid_state(obs))
                self.assertEqual(sc50["commands"], sc1["commands"], (obs["tick"], obs["me"]["cell"]))
                self._counts(meta50)
        finally:
            bridge.close()

    def test_switch_off_matches_sc1_commands(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(cell=(11, 10), hp=3), [_rival((10, 4))], [["star", 8, 10]])
            off, meta = self._act(bridge, SC50, obs, {"earlyCdLineAvoid": 0})
            sc1, _ = self._act(bridge, SC1, obs)
            self.assertEqual(off["commands"], sc1["commands"])
            self._counts(meta)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
