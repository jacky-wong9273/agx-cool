"""sc45 is the sc1 bytes with speech and dodge edited, and no other code change.

The dodge counts are a bridge wrap around the existing incoming() and dodge
gate. They do not use stream 80_000_000.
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
SC45 = HERE / "candidates" / "sc45.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"
CAND_SHA = "15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9"
PREREG = REPO / "docs" / "tank" / "traces" / "sc45_2026-11-09" / "prereg.json"
PREREG_SHA = "62d1d0906bc67534b70058b9ea763879d1f8c3c8b8f174c4528ba94cecc64c0b"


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


def _obs(me, shells):
    return {
        "tick": 100,
        "first": False,
        "size": 21,
        "center": [10.5, 10.5],
        "me": me,
        "rivals": [],
        "board": [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
        "shells": shells,
        "pickups": [],
        "bombs": [],
        "map": _map21(),
        "events": [],
    }


def _me(shield=False):
    return {
        "seat": 0, "x": 10.5, "y": 10.5, "cell": [10, 10], "moving": False, "hull": 0, "turret": 0,
        "hp": 3, "ammo": 5, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 40,
        "effects": {"shield": True} if shield else {}, "shieldHp": 1 if shield else 0, "pierce": False,
        "bombCd": 0, "bombActive": False,
        "lives": 3, "score": 0, "kills": 0, "deaths": 0, "stars": 0,
    }


def _shell():
    # Westbound shell four cells east. Half-step 4 lands on this cell.
    return [12.5, 10.5, 6, 1]


class Sc45Bytes(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_speech_and_dodge_change(self):
        sc1 = SC1.read_text()
        sc45 = SC45.read_text()
        self.assertEqual(hashlib.sha256(SC45.read_bytes()).hexdigest(), CAND_SHA)
        self.assertEqual(len(SC45.read_bytes()), 17631)
        body = sc45.split("// @@P_END", 1)[1]
        self.assertEqual(sc1.split("// @@P_END", 1)[1], body)
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("__dodgeWould", sc45)
        self.assertNotIn("repairSteps: 8", body)
        self.assertNotIn("ammoSteps: 16", body)
        self.assertNotIn("turnAware: 0", body)
        a, b = fields(sc1), fields(sc45)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "dodge"})
        self.assertEqual(b["speech"], '"sc45"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["dodge"], "0")
        self.assertEqual(a["dodge"], "1")
        for key in (
            "repairFirstHp", "repairHp", "repairSteps", "ammoAt", "ammoSteps", "lineStep", "fireRange",
            "fireCdMax", "fireAmmoMin", "skillHp", "skillLineR", "skillOnThreat", "skillRivalD", "starSteps",
            "starRace", "dodgeShielded", "turnAware", "waitTicks", "hitFloor", "threatLook", "threatR",
            "holdR", "stride", "earlyNoTrade", "coverWait", "approachR", "skipGuarded", "skipShielded",
            "lowRetreatHp",
        ):
            self.assertEqual(b[key], a[key], key)
        self.assertEqual(b["turnAware"], "1")
        self.assertEqual(b["dodgeShielded"], "1")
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
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc45.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 80_000_000)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        with self.assertRaises(SystemExit):
            check_stream(80_000_000, str(SC45), str(SC1), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(80_000_000, str(SC45), str(SC1), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(80_000_000, str(SC45), str(SC1), None, False, seeds=5400)
        for base in (73_000_000, 75_000_000, 76_000_000, 77_000_000, 78_000_000):
            with self.assertRaises(SystemExit):
                check_stream(base, str(SC45), str(SC1), str(PREREG), False)


class Sc45Dodge(unittest.TestCase):
    def _act(self, bridge, path, shells, shield=False):
        sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
        bridge.reset(sid, 1)
        out, err, meta = bridge.act(sid, _obs(_me(shield), shells))
        self.assertFalse(err)
        self.assertIsInstance(out, dict)
        return out, meta

    def test_incoming_dodge_is_taken_by_sc1_and_refused_by_sc45(self):
        bridge = Bridge()
        try:
            sc45, meta45 = self._act(bridge, SC45, [_shell()])
            sc1, meta1 = self._act(bridge, SC1, [_shell()])
            self.assertNotEqual(sc45["commands"], sc1["commands"])
            self.assertIn("go", [c["type"] for c in sc1["commands"]])
            self.assertNotIn("go", [c["type"] for c in sc45["commands"]])
            self.assertEqual(meta45["incoming_calls"], 1)
            self.assertEqual(meta1["incoming_calls"], 1)
            self.assertEqual(meta45["dodge_would"], 1)
            self.assertEqual(meta45["dodge_refused"], 1)
            self.assertEqual(meta45["dodge_returns"], 0)
            self.assertEqual(meta45["dodge_naked_would"], 1)
            self.assertEqual(meta45["dodge_naked_refused"], 1)
            self.assertEqual(meta45["dodge_mismatch"], 0)
            self.assertEqual(meta45["dodge_shield_refused"], 0)
            self.assertEqual(meta1["dodge_would"], 1)
            self.assertEqual(meta1["dodge_returns"], 1)
            self.assertEqual(meta1["dodge_refused"], 0)
            self.assertEqual(meta1["dodge_naked_would"], 1)
            self.assertEqual(meta1["dodge_mismatch"], 0)
            self.assertEqual(meta1["dodge_shield_returns"], 0)
            shielded45, meta_s45 = self._act(bridge, SC45, [_shell()], shield=True)
            shielded1, meta_s1 = self._act(bridge, SC1, [_shell()], shield=True)
            self.assertNotEqual(shielded45["commands"], shielded1["commands"])
            self.assertEqual(meta_s45["dodge_refused"], 1)
            self.assertEqual(meta_s45["dodge_naked_refused"], 0)
            self.assertEqual(meta_s45["dodge_shield_refused"], 1)
            self.assertEqual(meta_s45["dodge_returns"], 0)
            self.assertEqual(meta_s1["dodge_returns"], 1)
            self.assertEqual(meta_s1["dodge_shield_returns"], 1)
            self.assertEqual(meta_s1["dodge_refused"], 0)
            self.assertEqual(meta_s1["dodge_shield_refused"], 0)
            quiet45, meta_q45 = self._act(bridge, SC45, [])
            quiet1, meta_q1 = self._act(bridge, SC1, [])
            self.assertEqual(quiet45["commands"], quiet1["commands"])
            self.assertEqual(meta_q45["incoming_calls"], 0)
            self.assertEqual(meta_q1["incoming_calls"], 0)
            self.assertEqual(meta_q45["dodge_would"], 0)
            self.assertEqual(meta_q45["dodge_refused"], 0)
            self.assertEqual(meta_q1["dodge_returns"], 0)
        finally:
            bridge.close()

    def test_counter_does_not_change_commands(self):
        old = os.environ.get("SC_THREATLOOK_COUNT")
        os.environ["SC_THREATLOOK_COUNT"] = "0"
        bare = Bridge()
        try:
            off45, _ = self._act(bare, SC45, [_shell()])
            off1, _ = self._act(bare, SC1, [_shell()])
        finally:
            bare.close()
            if old is None:
                os.environ.pop("SC_THREATLOOK_COUNT", None)
            else:
                os.environ["SC_THREATLOOK_COUNT"] = old
        counted = Bridge()
        try:
            on45, meta45 = self._act(counted, SC45, [_shell()])
            on1, meta1 = self._act(counted, SC1, [_shell()])
        finally:
            counted.close()
        self.assertEqual(on45["commands"], off45["commands"])
        self.assertEqual(on1["commands"], off1["commands"])
        self.assertEqual(meta45["dodge_refused"], 1)
        self.assertEqual(meta1["dodge_returns"], 1)
        self.assertNotEqual(on45["commands"], on1["commands"])

    def test_scripted_files_still_load(self):
        bridge = Bridge()
        try:
            files = [SC1, SC45, HERE / "candidates" / "sc35.js", HERE / "candidates" / "sc43.js", HERE / "sc.js"]
            for path in files:
                sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
                bridge.reset(sid, 1)
                out, err, meta = bridge.act(sid, _obs(_me(), []))
                self.assertFalse(err, path.name)
                self.assertIsInstance(out, dict)
                self.assertEqual(meta["dodge_mismatch"], 0)
                self.assertGreaterEqual(meta["incoming_calls"], 0)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
