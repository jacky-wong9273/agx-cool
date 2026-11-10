"""sc49 is the sc1 bytes plus speech, P.nakedCdNoFire, and the no-trade extension.

The gate counts are assignments on that gate. They do not use stream 84_000_000.
"""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

from tank.scripted.harness import Bot, Bridge, naked_cd_nofire_state

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC49 = HERE / "candidates" / "sc49.js"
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
        "hp": 1, "ammo": 4, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 5,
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


class Sc49Bytes(unittest.TestCase):
    def test_prereg_locks_these_bytes(self):
        raw = (REPO / "docs/tank/traces/sc49_2026-11-10/prereg.json").read_bytes()
        self.assertEqual(
            hashlib.sha256(raw).hexdigest(),
            "87a31326de3efc64d47aa37d75f9817aefef1a4ca1c06afdacb5b802179598ba",
        )
        doc = json.loads(raw)
        self.assertEqual(doc["candidate_sha256"], hashlib.sha256(SC49.read_bytes()).hexdigest())
        self.assertEqual(doc["reference_sha256"], hashlib.sha256(SC1.read_bytes()).hexdigest())
        self.assertEqual(doc["seed_base"], 84_000_000)
        self.assertEqual(doc["seeds"], 5400)
        self.assertTrue(doc["multiplicity"]["confirmatory"])
        self.assertEqual(doc["metric"]["z"], 1.645)
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        self.assertFalse(doc["closes_family"])

    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_the_nofire_extension_changes(self):
        sc1 = SC1.read_text()
        sc49 = SC49.read_text()
        body = sc49.split("// @@P_END", 1)[1]
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("bankedCdLeave", body)
        self.assertNotIn("earlyCdHold", body)
        self.assertNotIn("repairSteps: 8", sc49)
        self.assertNotIn("ammoSteps: 16", sc49)
        self.assertNotIn("turnAware: 0", sc49)
        self.assertNotIn("dodge: 0", sc49)
        self.assertNotIn("oneCast: 0", sc49)
        self.assertEqual(sc49.count("const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];"), 2)
        self.assertEqual(sc1.count("const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];"), 2)
        blast = "for (const c of blastCells(game)) avoid.add(c); // never path through a live blast cross"
        self.assertEqual(sc49.count(blast), 1)
        self.assertIn(blast, sc1)
        fire = "  if (!noTrade && shootIfLined(me, game, targets)) return;"
        self.assertEqual(sc49.count(fire), 1)
        self.assertIn(fire, sc1)
        gate = sc49.split(fire, 1)[1].split("  const t = nearest(me, rivals);", 1)[0]
        self.assertNotIn("aimOrWait", gate)
        self.assertNotIn("goFor", gate)
        self.assertNotIn("return;", gate)
        self.assertNotIn("return ", gate)
        tail_at = "  const t = nearest(me, rivals);"
        self.assertEqual(sc49.split(tail_at, 1)[1], sc1.split(tail_at, 1)[1])
        shoot = sc1.split("function shootIfLined(me, game, rivals) {", 1)[1].split("function nearest", 1)[0]
        self.assertIn(shoot, sc49)
        a, b = fields(sc1), fields(sc49)
        self.assertEqual(set(b) - set(a), {"nakedCdNoFire"})
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech"})
        self.assertEqual(b["speech"], '"sc49"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["nakedCdNoFire"], "1")
        self.assertNotIn("nakedCdNoFire", a)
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
        harness = (HERE / "harness.py").read_text()
        self.assertIn("nofire_cmd_hash", harness)
        self.assertIn("def naked_cd_nofire_state", harness)


class Sc49Gate(unittest.TestCase):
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

    def test_state_clause_reads_hp_and_ignores_stars(self):
        rival = [_rival((10, 8))]
        me = _me()
        self.assertTrue(naked_cd_nofire_state(_obs(me, rival)))
        self.assertTrue(naked_cd_nofire_state(_obs(_me(stars=3), rival)))
        self.assertFalse(naked_cd_nofire_state(_obs(_me(hp=2), rival)))
        self.assertFalse(naked_cd_nofire_state(_obs(_me(skillCd=0), rival)))
        self.assertFalse(naked_cd_nofire_state(_obs(_me(effects={"shield": True}, shieldHp=1), rival)))
        self.assertFalse(naked_cd_nofire_state(_obs(_me(), rival, tick=400)))
        self.assertFalse(naked_cd_nofire_state(_obs(_me(cell=(15, 10)), [_rival((15, 8))])))
        self.assertTrue(naked_cd_nofire_state(_obs(_me(cell=(14, 10)), [_rival((14, 8))])))

    def test_predicate_suppresses_the_fire_and_falls_through_the_tail(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(stars=2), [_rival((10, 8))], [["repair", 12, 10]])
            sc49, meta49 = self._act(bridge, SC49, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertIn("fire", _types(sc1["commands"]))
            self.assertNotIn("fire", _types(sc49["commands"]))
            self.assertTrue(any(c["type"] in ("go", "turn") for c in sc49["commands"]))
            self.assertNotEqual(sc49["commands"], sc1["commands"])
            self.assertEqual(meta49["sc49_predicate"], 1)
            self.assertEqual(meta49["sc49_fire_tail"], 1)
            self.assertEqual(meta49["sc49_leave_take"], 0)
            self.assertEqual(meta49["sc49_hold_take"], 0)
            self.assertEqual(meta1["sc49_predicate"], 0)
            self.assertEqual(meta1["sc49_fire_tail"], 0)
            self.assertEqual(meta1["sc49_leave_take"], 0)
            self.assertEqual(meta1["sc49_hold_take"], 0)
            self.assertEqual(sc49["speech"], ["sc49"])
            self.assertEqual(sc1["speech"], ["sc1"])
        finally:
            bridge.close()

    def test_predicate_false_matches_sc1_commands(self):
        bridge = Bridge()
        try:
            cases = [
                _obs(_me(hp=2), [_rival((10, 8))]),
                _obs(_me(skillCd=0), [_rival((10, 8))]),
                _obs(_me(effects={"shield": True}, shieldHp=1), [_rival((10, 8))]),
                _obs(_me(), [_rival((10, 8))], tick=400),
                _obs(_me(cell=(15, 10)), [_rival((15, 8))]),
                _obs(_me(), [_rival((10, 8))], tick=21),
            ]
            for obs in cases:
                sc49, meta49 = self._act(bridge, SC49, obs)
                sc1, meta1 = self._act(bridge, SC1, obs)
                self.assertEqual(sc49["commands"], sc1["commands"], obs["tick"])
                self.assertEqual(meta49["sc49_leave_take"], 0)
                self.assertEqual(meta49["sc49_hold_take"], 0)
                self.assertEqual(meta1["sc49_predicate"], 0)
                self.assertEqual(meta1["sc49_fire_tail"], 0)
                if not naked_cd_nofire_state(obs):
                    self.assertEqual(meta49["sc49_predicate"], 0)
                    self.assertEqual(meta49["sc49_fire_tail"], 0)
        finally:
            bridge.close()

    def test_switch_off_matches_sc1_commands(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(), [_rival((10, 8))], [["repair", 12, 10]])
            off, meta = self._act(bridge, SC49, obs, {"nakedCdNoFire": 0})
            sc1, _ = self._act(bridge, SC1, obs)
            self.assertEqual(off["commands"], sc1["commands"])
            self.assertIn("fire", _types(off["commands"]))
            self.assertEqual(meta["sc49_predicate"], 0)
            self.assertEqual(meta["sc49_fire_tail"], 0)
            self.assertEqual(meta["sc49_leave_take"], 0)
            self.assertEqual(meta["sc49_hold_take"], 0)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
