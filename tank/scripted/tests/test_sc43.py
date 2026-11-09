"""sc43 is the sc1 bytes with speech and repairSteps edited, and no other code change.

The kit-band counts are a bridge wrap around the existing takeKit. They do not
use stream 78_000_000.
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
SC1 = HERE / "candidates" / "sc1.js"
SC43 = HERE / "candidates" / "sc43.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"
CAND_SHA = "7696c1ab49949aea930efa65d36ecfc3da9e61e1ac09a73f47874f8746f9c50a"
PREREG = REPO / "docs" / "tank" / "traces" / "sc43_2026-11-09" / "prereg.json"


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


class Sc43Bytes(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_speech_and_repair_steps_change(self):
        sc1 = SC1.read_text()
        sc43 = SC43.read_text()
        self.assertEqual(hashlib.sha256(SC43.read_bytes()).hexdigest(), CAND_SHA)
        self.assertEqual(len(SC43.read_bytes()), 17524)
        body = sc43.split("// @@P_END", 1)[1]
        self.assertEqual(sc1.split("// @@P_END", 1)[1], body)
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("__kitLong", sc43)
        self.assertNotIn("ammoSteps: 16", body)
        a, b = fields(sc1), fields(sc43)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "repairSteps"})
        self.assertEqual(b["speech"], '"sc43"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["repairSteps"], "8")
        self.assertEqual(a["repairSteps"], "16")
        for key in (
            "repairFirstHp", "repairHp", "ammoAt", "ammoSteps", "lineStep", "fireRange", "fireCdMax",
            "fireAmmoMin", "skillHp", "skillLineR", "skillOnThreat", "skillRivalD", "starSteps", "starRace",
            "dodge", "dodgeShielded", "waitTicks", "hitFloor", "threatLook", "threatR", "holdR", "stride",
            "earlyNoTrade", "coverWait", "approachR", "skipGuarded", "skipShielded", "lowRetreatHp",
        ):
            self.assertEqual(b[key], a[key], key)
        self.assertEqual(b["ammoSteps"], "999")
        self.assertEqual(b["repairFirstHp"], "1")
        self.assertEqual(b["repairHp"], "2")
        self.assertEqual(b["lineStep"], "1")

    def test_prereg_locks_these_bytes(self):
        doc = json.loads(PREREG.read_text())
        self.assertEqual(doc["candidate_sha256"], CAND_SHA)
        self.assertEqual(doc["reference_sha256"], SC1_SHA)
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc43.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 78_000_000)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        with self.assertRaises(SystemExit):
            check_stream(78_000_000, str(SC43), str(SC1), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(78_000_000, str(SC43), str(SC1), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(78_000_000, str(SC43), str(SC1), None, False, seeds=5400)
        with self.assertRaises(SystemExit):
            check_stream(76_000_000, str(SC43), str(SC1), str(PREREG), False)
        with self.assertRaises(SystemExit):
            check_stream(75_000_000, str(SC43), str(SC1), str(PREREG), False)
        with self.assertRaises(SystemExit):
            check_stream(73_000_000, str(SC43), str(SC1), str(PREREG), False)


class Sc43KitBand(unittest.TestCase):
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
                out, meta = self._act(bridge, SC43, cell)
                self.assertEqual(meta["kit_long_refuse"], 1, dist_name)
                self.assertEqual(meta["kit_long_take"], 0, dist_name)
                self.assertEqual(meta["kit_short_take"], 0, dist_name)
                self.assertEqual(meta["kit_band_mismatch"], 0, dist_name)
                self.assertNotIn("go", [c["type"] for c in out["commands"]])
                out, meta = self._act(bridge, SC1, cell)
                self.assertEqual(meta["kit_long_take"], 1, dist_name)
                self.assertEqual(meta["kit_long_refuse"], 0, dist_name)
                self.assertEqual(meta["kit_short_take"], 0, dist_name)
                self.assertEqual(meta["kit_band_mismatch"], 0, dist_name)
                self.assertIn("go", [c["type"] for c in out["commands"]])
            sc43, meta43 = self._act(bridge, SC43, (10, 2))
            sc1, meta1 = self._act(bridge, SC1, (10, 2))
            self.assertEqual(meta43["kit_short_take"], 1)
            self.assertEqual(meta1["kit_short_take"], 1)
            self.assertEqual(meta43["kit_long_refuse"], 0)
            self.assertEqual(meta1["kit_long_take"], 0)
            self.assertEqual(meta43["kit_band_mismatch"], 0)
            self.assertEqual(meta1["kit_band_mismatch"], 0)
            self.assertEqual(sc43["commands"], sc1["commands"])
            self.assertIn("go", [c["type"] for c in sc43["commands"]])
        finally:
            bridge.close()

    def test_counter_does_not_change_commands(self):
        cell = (10, 1)
        old = os.environ.get("SC_KIT_COUNT")
        os.environ["SC_KIT_COUNT"] = "0"
        bare = Bridge()
        try:
            off43, _ = self._act(bare, SC43, cell)
            off1, _ = self._act(bare, SC1, cell)
        finally:
            bare.close()
            if old is None:
                os.environ.pop("SC_KIT_COUNT", None)
            else:
                os.environ["SC_KIT_COUNT"] = old
        counted = Bridge()
        try:
            on43, meta43 = self._act(counted, SC43, cell)
            on1, meta1 = self._act(counted, SC1, cell)
        finally:
            counted.close()
        self.assertEqual(on43["commands"], off43["commands"])
        self.assertEqual(on1["commands"], off1["commands"])
        self.assertEqual(meta43["kit_long_refuse"], 1)
        self.assertEqual(meta1["kit_long_take"], 1)

    def test_scripted_files_still_load(self):
        bridge = Bridge()
        try:
            files = [SC1, SC43, HERE / "candidates" / "sc35.js", HERE / "candidates" / "sc41.js", HERE / "sc.js"]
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
