"""sc44 is the sc1 bytes with speech and turnAware edited, and no other code change.

The route-planner counts are a bridge wrap around the existing route. They do
not use stream 79_000_000.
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
SC44 = HERE / "candidates" / "sc44.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"
CAND_SHA = "8f8c96599af00b3aa072991140da62d5df23eb1cbd67f58d5bd570f1189458a2"
PREREG = REPO / "docs" / "tank" / "traces" / "sc44_2026-11-09" / "prereg.json"
PREREG_SHA = "4f5ccd63b8c639c1a8d603e18644a7c220c4ce51051682e603aecce41f21db02"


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


def _me(hull=0):
    return {
        "seat": 0, "x": 10.5, "y": 10.5, "cell": [10, 10], "moving": False, "hull": hull, "turret": 0,
        "hp": 3, "ammo": 5, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 40,
        "effects": {}, "shieldHp": 0, "pierce": False, "bombCd": 0, "bombActive": False,
        "lives": 3, "score": 0, "kills": 0, "deaths": 0, "stars": 0,
    }


def _star(cell):
    return ["star", cell[0] + 0.5, cell[1] + 0.5]


class Sc44Bytes(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_speech_and_turn_aware_change(self):
        sc1 = SC1.read_text()
        sc44 = SC44.read_text()
        self.assertEqual(hashlib.sha256(SC44.read_bytes()).hexdigest(), CAND_SHA)
        self.assertEqual(len(SC44.read_bytes()), 17461)
        body = sc44.split("// @@P_END", 1)[1]
        self.assertEqual(sc1.split("// @@P_END", 1)[1], body)
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("__routeSplit", sc44)
        self.assertNotIn("repairSteps: 8", body)
        self.assertNotIn("ammoSteps: 16", body)
        a, b = fields(sc1), fields(sc44)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "turnAware"})
        self.assertEqual(b["speech"], '"sc44"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["turnAware"], "0")
        self.assertEqual(a["turnAware"], "1")
        for key in (
            "repairFirstHp", "repairHp", "repairSteps", "ammoAt", "ammoSteps", "lineStep", "fireRange",
            "fireCdMax", "fireAmmoMin", "skillHp", "skillLineR", "skillOnThreat", "skillRivalD", "starSteps",
            "starRace", "dodge", "dodgeShielded", "waitTicks", "hitFloor", "threatLook", "threatR", "holdR",
            "stride", "earlyNoTrade", "coverWait", "approachR", "skipGuarded", "skipShielded", "lowRetreatHp",
        ):
            self.assertEqual(b[key], a[key], key)
        self.assertEqual(b["repairSteps"], "16")
        self.assertEqual(b["ammoSteps"], "999")
        self.assertEqual(b["repairFirstHp"], "1")
        self.assertEqual(b["repairHp"], "2")
        self.assertEqual(b["lineStep"], "1")

    def test_prereg_locks_these_bytes(self):
        raw = PREREG.read_bytes()
        doc = json.loads(raw)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), PREREG_SHA)
        self.assertEqual(doc["candidate_sha256"], CAND_SHA)
        self.assertEqual(doc["reference_sha256"], SC1_SHA)
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc44.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 79_000_000)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        with self.assertRaises(SystemExit):
            check_stream(79_000_000, str(SC44), str(SC1), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(79_000_000, str(SC44), str(SC1), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(79_000_000, str(SC44), str(SC1), None, False, seeds=5400)
        for base in (73_000_000, 75_000_000, 76_000_000, 77_000_000, 78_000_000):
            with self.assertRaises(SystemExit):
                check_stream(base, str(SC44), str(SC1), str(PREREG), False)


class Sc44Route(unittest.TestCase):
    def _act(self, bridge, path, cell, hull=0):
        sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
        bridge.reset(sid, 1)
        out, err, meta = bridge.act(sid, _obs(_me(hull), [_star(cell)]))
        self.assertFalse(err)
        self.assertIsInstance(out, dict)
        return out, meta

    def test_bfs_and_dijkstra_disagree_on_the_open_star(self):
        bridge = Bridge()
        try:
            sc44, meta44 = self._act(bridge, SC44, (8, 11))
            sc1, meta1 = self._act(bridge, SC1, (8, 11))
            self.assertNotEqual(sc44["commands"], sc1["commands"])
            self.assertEqual(meta44["route_bfs"], 1)
            self.assertEqual(meta44["route_dijkstra"], 0)
            self.assertEqual(meta44["route_split"], 1)
            self.assertEqual(meta44["route_dir_split"], 1)
            self.assertEqual(meta1["route_bfs"], 0)
            self.assertEqual(meta1["route_dijkstra"], 1)
            self.assertEqual(meta1["route_split"], 1)
            self.assertEqual(meta1["route_dir_split"], 1)
            self.assertIn("go", [c["type"] for c in sc44["commands"]])
            self.assertIn("go", [c["type"] for c in sc1["commands"]])
            same44, meta_same44 = self._act(bridge, SC44, (10, 8))
            same1, meta_same1 = self._act(bridge, SC1, (10, 8))
            self.assertEqual(same44["commands"], same1["commands"])
            self.assertEqual(meta_same44["route_split"], 0)
            self.assertEqual(meta_same44["route_dir_split"], 0)
            self.assertEqual(meta_same44["route_bfs"], 1)
            self.assertEqual(meta_same44["route_dijkstra"], 0)
            self.assertEqual(meta_same1["route_bfs"], 0)
            self.assertEqual(meta_same1["route_dijkstra"], 1)
            self.assertEqual(meta_same1["route_split"], 0)
        finally:
            bridge.close()

    def test_counter_does_not_change_commands(self):
        cell = (8, 11)
        old = os.environ.get("SC_ROUTE_COUNT")
        os.environ["SC_ROUTE_COUNT"] = "0"
        bare = Bridge()
        try:
            off44, _ = self._act(bare, SC44, cell)
            off1, _ = self._act(bare, SC1, cell)
        finally:
            bare.close()
            if old is None:
                os.environ.pop("SC_ROUTE_COUNT", None)
            else:
                os.environ["SC_ROUTE_COUNT"] = old
        counted = Bridge()
        try:
            on44, meta44 = self._act(counted, SC44, cell)
            on1, meta1 = self._act(counted, SC1, cell)
        finally:
            counted.close()
        self.assertEqual(on44["commands"], off44["commands"])
        self.assertEqual(on1["commands"], off1["commands"])
        self.assertEqual(meta44["route_bfs"], 1)
        self.assertEqual(meta1["route_dijkstra"], 1)
        self.assertNotEqual(on44["commands"], on1["commands"])

    def test_scripted_files_still_load(self):
        bridge = Bridge()
        try:
            files = [SC1, SC44, HERE / "candidates" / "sc35.js", HERE / "candidates" / "sc43.js", HERE / "sc.js"]
            for path in files:
                sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
                bridge.reset(sid, 1)
                out, err, meta = bridge.act(sid, _obs(_me(), []))
                self.assertFalse(err, path.name)
                self.assertIsInstance(out, dict)
                self.assertGreaterEqual(meta["route_calls"], 0)
                if path == SC44:
                    self.assertEqual(meta["route_dijkstra"], 0)
                elif path.name != "sc.js":
                    self.assertEqual(meta["route_bfs"], 0)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
