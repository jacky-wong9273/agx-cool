"""sc51 is the live sc45 bytes with speech and repairSteps edited, and no other code change.

The kit-band counts are the sc43 bridge wrap around the existing takeKit.
They do not use stream 86_000_000.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import unittest
from pathlib import Path

from tank.scripted.evaluate import check_stream
from tank.scripted.harness import Bot, Bridge

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC45 = HERE / "candidates" / "sc45.js"
SC51 = HERE / "candidates" / "sc51.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC45_SHA = "15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9"
CAND_SHA = "60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f"
PREREG = REPO / "docs" / "tank" / "traces" / "sc51_2026-11-12" / "prereg.json"
PREREG_SHA = "fe95d03c94c67431a08f0d850e5e9a8d476bc83e18f1f8e85ce06c5b7a4ad373"
BUDGET_SHA = "c1538942e5284d119a06ae0dd8bb3ad47d7488713321adf6acf9d7e42e65891d"
P_BLOCK = """const P = {
  loadout: "shield",
  speech: "sc51",
  threatLook: 14,
  threatR: 0.449,
  skillOnThreat: 1,
  skillHp: 1,
  skillRivalD: 9.421,
  oneCast: 1,
  dodge: 0,
  dodgeShielded: 1,
  fireRange: 8.353,
  fireCdMax: 2,
  fireAmmoMin: 1,
  skipGuarded: 0,
  skipShielded: 0,
  starSteps: 27,
  repairHp: 2,
  repairSteps: 8,
  ammoAt: 1,
  ammoSteps: 999,
  approachR: 0,
  approachCenterR: 4.44,
  approachHpMin: 2,
  holdR: 6,
  waitTicks: 2,
  stride: 1,
  skillLineR: 2,
  hitFloor: 0.581,
  earlyNoTrade: 21,
  starRace: 0,
  starRaceMargin: -1,
  repairFirstHp: 1,
  turnAware: 1,
  lineStep: 1,
  lowRetreatHp: 0,
  retreatR: 3.284,
  coverWait: 1,
};
"""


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


def _obs(me, pickups):
    return {
        "tick": 100,
        "first": False,
        "size": 21,
        "center": [10.5, 10.5],
        "me": me,
        "rivals": [],
        "board": [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
        "shells": [],
        "pickups": pickups,
        "bombs": [],
        "map": _map21(),
        "events": [],
    }


def _me():
    return {
        "seat": 0, "x": 10.5, "y": 10.5, "cell": [10, 10], "moving": False, "hull": 1, "turret": 2,
        "hp": 2, "ammo": 5, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 40,
        "effects": {}, "shieldHp": 0, "pierce": False, "bombCd": 0, "bombActive": False,
        "lives": 3, "score": 0, "kills": 0, "deaths": 0, "stars": 0,
    }


def _kit(cell):
    return ["repair", cell[0] + 0.5, cell[1] + 0.5]


class Sc51Bytes(unittest.TestCase):
    def test_sc45_bytes_are_live_main(self):
        raw = SC45.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC45_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17631)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )
        self.assertTrue(SC51.is_file())

    def test_only_speech_and_repair_steps_change(self):
        sc45 = SC45.read_text()
        sc51 = SC51.read_text()
        self.assertEqual(hashlib.sha256(SC51.read_bytes()).hexdigest(), CAND_SHA)
        self.assertEqual(len(SC51.read_bytes()), 17902)
        body = sc51.split("// @@P_END", 1)[1]
        self.assertEqual(sc45.split("// @@P_END", 1)[1], body)
        p_text = sc51.split("// @@P_BEGIN\n", 1)[1].split("// @@P_END", 1)[0]
        self.assertEqual(p_text, P_BLOCK)
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("__kitLong", sc51)
        self.assertNotIn("ammoSteps: 16", body)
        self.assertNotIn("repairSteps: 4", sc51)
        a, b = fields(sc45), fields(sc51)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "repairSteps"})
        self.assertEqual(b["speech"], '"sc51"')
        self.assertEqual(a["speech"], '"sc45"')
        self.assertEqual(b["repairSteps"], "8")
        self.assertEqual(a["repairSteps"], "16")
        for key in (
            "dodge", "turnAware", "oneCast", "repairFirstHp", "repairHp", "ammoAt", "ammoSteps",
            "starSteps", "starRace", "skillOnThreat", "earlyNoTrade", "holdR", "coverWait", "lineStep",
            "lowRetreatHp", "dodgeShielded", "fireRange", "fireCdMax", "fireAmmoMin", "skillHp",
            "skillLineR", "skillRivalD", "waitTicks", "hitFloor", "threatLook", "threatR", "stride",
            "approachR", "skipGuarded", "skipShielded",
        ):
            self.assertEqual(b[key], a[key], key)
        self.assertEqual(b["dodge"], "0")
        self.assertEqual(b["turnAware"], "1")
        self.assertEqual(b["oneCast"], "1")
        self.assertEqual(b["ammoSteps"], "999")
        self.assertEqual(b["repairFirstHp"], "1")
        self.assertEqual(b["repairHp"], "2")
        self.assertEqual(b["lineStep"], "1")
        self.assertEqual(b["starRace"], "0")
        self.assertEqual(b["starSteps"], "27")
        for absent in ("bankedCdLeave", "earlyCdHold", "nakedCdNoFire", "earlyCdLineAvoid"):
            self.assertNotIn(absent, b)
        self.assertIn("live MAIN sc45", sc51.split("// @@P_BEGIN", 1)[0])
        self.assertIn("goFor(me, game, avoid, atCell(kit.c), undefined, P.repairSteps)", body)

    def test_prereg_locks_these_bytes(self):
        raw = PREREG.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), PREREG_SHA)
        doc = json.loads(raw)
        self.assertEqual(doc["candidate_sha256"], CAND_SHA)
        self.assertEqual(doc["reference_sha256"], SC45_SHA)
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc51.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 86_000_000)
        self.assertTrue(doc["multiplicity"]["confirmatory"])
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc45")
        self.assertEqual(doc["metric"]["better"], "negative")
        self.assertIn("86000000", doc["commands"][0])
        self.assertIn("sc51.js", doc["commands"][0])
        self.assertIn("sc45.js", doc["commands"][0])
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        budget = (PREREG.parent / "budget.json").read_bytes()
        self.assertEqual(hashlib.sha256(budget).hexdigest(), BUDGET_SHA)
        self.assertTrue(json.loads(budget)["ok"])
        self.assertEqual(json.loads(budget)["seed_base"], 91_000_000)
        with self.assertRaises(SystemExit):
            check_stream(86_000_000, str(SC51), str(SC45), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(86_000_000, str(SC51), str(SC45), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(86_000_000, str(SC51), str(SC45), None, False, seeds=5400)
        for base in (73_000_000, 78_000_000, 80_000_000, 85_000_000):
            with self.assertRaises(SystemExit):
                check_stream(base, str(SC51), str(SC45), str(PREREG), False)
        self.assertEqual(check_stream(91_000_000, str(SC51), str(SC45), str(PREREG), False), "used")
        self.assertEqual(check_stream(92_000_000, str(SC51), str(SC45), str(PREREG), False), "used")


class Sc51KitBand(unittest.TestCase):
    def _act(self, bridge, path, cell):
        sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
        bridge.reset(sid, 1)
        out, err, meta = bridge.act(sid, _obs(_me(), [_kit(cell)]))
        self.assertFalse(err)
        self.assertIsInstance(out, dict)
        return out, meta

    def test_long_band_falls_and_short_band_stays(self):
        bridge = Bridge()
        try:
            for cell, dist_name in (((10, 1), "9"), ((1, 3), "16")):
                out, meta = self._act(bridge, SC51, cell)
                self.assertEqual(meta["kit_long_refuse"], 1, dist_name)
                self.assertEqual(meta["kit_long_take"], 0, dist_name)
                self.assertEqual(meta["kit_short_take"], 0, dist_name)
                self.assertEqual(meta["kit_band_mismatch"], 0, dist_name)
                self.assertNotIn("go", [c["type"] for c in out["commands"]])
                out, meta = self._act(bridge, SC45, cell)
                self.assertEqual(meta["kit_long_take"], 1, dist_name)
                self.assertEqual(meta["kit_long_refuse"], 0, dist_name)
                self.assertEqual(meta["kit_short_take"], 0, dist_name)
                self.assertEqual(meta["kit_band_mismatch"], 0, dist_name)
                self.assertIn("go", [c["type"] for c in out["commands"]])
            sc51, meta51 = self._act(bridge, SC51, (10, 2))
            sc45, meta45 = self._act(bridge, SC45, (10, 2))
            self.assertEqual(meta51["kit_short_take"], 1)
            self.assertEqual(meta45["kit_short_take"], 1)
            self.assertEqual(meta51["kit_long_refuse"], 0)
            self.assertEqual(meta45["kit_long_take"], 0)
            self.assertEqual(meta51["kit_band_mismatch"], 0)
            self.assertEqual(meta45["kit_band_mismatch"], 0)
            self.assertEqual(sc51["commands"], sc45["commands"])
            self.assertIn("go", [c["type"] for c in sc51["commands"]])
        finally:
            bridge.close()

    def test_counter_does_not_change_commands(self):
        cell = (10, 1)
        old = os.environ.get("SC_KIT_COUNT")
        os.environ["SC_KIT_COUNT"] = "0"
        bare = Bridge()
        try:
            off51, _ = self._act(bare, SC51, cell)
            off45, _ = self._act(bare, SC45, cell)
        finally:
            bare.close()
            if old is None:
                os.environ.pop("SC_KIT_COUNT", None)
            else:
                os.environ["SC_KIT_COUNT"] = old
        counted = Bridge()
        try:
            on51, meta51 = self._act(counted, SC51, cell)
            on45, meta45 = self._act(counted, SC45, cell)
        finally:
            counted.close()
        self.assertEqual(on51["commands"], off51["commands"])
        self.assertEqual(on45["commands"], off45["commands"])
        self.assertEqual(meta51["kit_long_refuse"], 1)
        self.assertEqual(meta45["kit_long_take"], 1)

    def test_scripted_files_still_load(self):
        bridge = Bridge()
        try:
            files = [SC45, SC51, HERE / "candidates" / "sc43.js", HERE / "candidates" / "sc35.js", HERE / "sc.js"]
            for path in files:
                sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
                bridge.reset(sid, 1)
                out, err, meta = bridge.act(sid, _obs(_me(), []))
                self.assertFalse(err, path.name)
                self.assertIsInstance(out, dict)
                self.assertEqual(meta["kit_band_mismatch"], 0)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
