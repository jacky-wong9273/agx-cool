"""sc46 is the sc1 bytes with speech and oneCast edited, and no other code change.

The skill counts are a bridge wrap around the existing castSkill. They do not
use stream 81_000_000.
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
SC46 = HERE / "candidates" / "sc46.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"
CAND_SHA = "087ffd2a5fa84a4421a865e99b6d6236f385a15bc313e15448092ad36b1d12fc"
PREREG = REPO / "docs" / "tank" / "traces" / "sc46_2026-11-10" / "prereg.json"
PREREG_SHA = "471a709fbb1424cf24a27898ccd39bc50e481eb2cc146bb8a88ea13128567912"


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


def _obs(me, rivals):
    return {
        "tick": 100,
        "first": False,
        "size": 21,
        "center": [10.5, 10.5],
        "me": me,
        "rivals": rivals,
        "board": [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
        "shells": [],
        "pickups": [],
        "bombs": [],
        "map": _map21(),
        "events": [],
    }


def _me(**extra):
    base = {
        "seat": 0, "x": 10.5, "y": 10.5, "cell": [10, 10], "moving": False, "hull": 0, "turret": 0,
        "hp": 1, "ammo": 0, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 0,
        "effects": {}, "shieldHp": 0, "pierce": False,
        "bombCd": 0, "bombActive": False,
        "lives": 3, "score": 0, "kills": 0, "deaths": 0, "stars": 0,
    }
    base.update(extra)
    return base


def _rival():
    # Two cells south. Chebyshev 2, a clear north-south line, inside skillLineR and skillRivalD.
    return {
        "seat": 1, "x": 10.5, "y": 12.5, "cell": [10, 12], "moving": False,
        "hull": 0, "turret": 0, "hp": 3, "effects": {},
    }


def _skills(commands):
    return [c["type"] for c in commands].count("skill")


class Sc46Bytes(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_speech_and_one_cast_change(self):
        sc1 = SC1.read_text()
        sc46 = SC46.read_text()
        self.assertEqual(hashlib.sha256(SC46.read_bytes()).hexdigest(), CAND_SHA)
        self.assertEqual(len(SC46.read_bytes()), 17630)
        body = sc46.split("// @@P_END", 1)[1]
        self.assertEqual(sc1.split("// @@P_END", 1)[1], body)
        self.assertNotIn("function aimedOn", body)
        self.assertNotIn("exitAimed", body)
        self.assertNotIn("__skillGates", sc46)
        self.assertNotIn("repairSteps: 8", body)
        self.assertNotIn("ammoSteps: 16", body)
        self.assertNotIn("turnAware: 0", body)
        self.assertNotIn("dodge: 0", body)
        a, b = fields(sc1), fields(sc46)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "oneCast"})
        self.assertEqual(b["speech"], '"sc46"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["oneCast"], "0")
        self.assertEqual(a["oneCast"], "1")
        for key in (
            "repairFirstHp", "repairHp", "repairSteps", "ammoAt", "ammoSteps", "lineStep", "fireRange",
            "fireCdMax", "fireAmmoMin", "skillHp", "skillLineR", "skillOnThreat", "skillRivalD", "starSteps",
            "starRace", "dodge", "dodgeShielded", "turnAware", "waitTicks", "hitFloor", "threatLook", "threatR",
            "holdR", "stride", "earlyNoTrade", "coverWait", "approachR", "skipGuarded", "skipShielded",
            "lowRetreatHp",
        ):
            self.assertEqual(b[key], a[key], key)
        self.assertEqual(b["dodge"], "1")
        self.assertEqual(b["turnAware"], "1")
        self.assertEqual(b["dodgeShielded"], "1")
        self.assertEqual(b["repairSteps"], "16")
        self.assertEqual(b["ammoSteps"], "999")
        self.assertEqual(b["skillOnThreat"], "1")
        self.assertEqual(b["repairFirstHp"], "1")
        self.assertEqual(b["repairHp"], "2")
        self.assertEqual(b["lineStep"], "1")

    def test_prereg_locks_these_bytes(self):
        raw = PREREG.read_bytes()
        doc = json.loads(raw)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), PREREG_SHA)
        self.assertEqual(doc["candidate_sha256"], CAND_SHA)
        self.assertEqual(doc["reference_sha256"], SC1_SHA)
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc46.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 81_000_000)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        with self.assertRaises(SystemExit):
            check_stream(81_000_000, str(SC46), str(SC1), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(81_000_000, str(SC46), str(SC1), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(81_000_000, str(SC46), str(SC1), None, False, seeds=5400)
        for base in (73_000_000, 75_000_000, 76_000_000, 77_000_000, 78_000_000, 79_000_000):
            with self.assertRaises(SystemExit):
                check_stream(base, str(SC46), str(SC1), str(PREREG), False)


class Sc46OneCast(unittest.TestCase):
    def _act(self, bridge, path, rivals, **me):
        sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
        bridge.reset(sid, 1)
        out, err, meta = bridge.act(sid, _obs(_me(**me), rivals))
        self.assertFalse(err)
        self.assertIsInstance(out, dict)
        return out, meta

    def test_two_gates_queue_one_skill_on_sc1_and_two_on_sc46(self):
        bridge = Bridge()
        try:
            sc46, meta46 = self._act(bridge, SC46, [_rival()])
            sc1, meta1 = self._act(bridge, SC1, [_rival()])
            self.assertNotEqual(sc46["commands"], sc1["commands"])
            self.assertEqual(_skills(sc46["commands"]), 2)
            self.assertEqual(_skills(sc1["commands"]), 1)
            self.assertEqual(meta46["skill_gates"], 2)
            self.assertEqual(meta46["skill_queued"], 2)
            self.assertEqual(meta46["skill_swallowed"], 0)
            self.assertEqual(meta46["skill_multi"], 1)
            self.assertEqual(meta46["skill_multi_queued"], 1)
            self.assertEqual(meta46["skill_multi_swallowed"], 0)
            self.assertEqual(meta46["skill_cast_mismatch"], 0)
            self.assertEqual(meta1["skill_gates"], 2)
            self.assertEqual(meta1["skill_queued"], 1)
            self.assertEqual(meta1["skill_swallowed"], 1)
            self.assertEqual(meta1["skill_multi"], 1)
            self.assertEqual(meta1["skill_multi_queued"], 0)
            self.assertEqual(meta1["skill_multi_swallowed"], 1)
            self.assertEqual(meta1["skill_cast_mismatch"], 0)
            one46, meta_one46 = self._act(bridge, SC46, [_rival()], hp=3)
            one1, meta_one1 = self._act(bridge, SC1, [_rival()], hp=3)
            self.assertEqual(one46["commands"], one1["commands"])
            self.assertEqual(_skills(one46["commands"]), 1)
            self.assertEqual(meta_one46["skill_gates"], 1)
            self.assertEqual(meta_one46["skill_multi"], 0)
            self.assertEqual(meta_one46["skill_multi_queued"], 0)
            self.assertEqual(meta_one1["skill_gates"], 1)
            self.assertEqual(meta_one1["skill_swallowed"], 0)
            self.assertEqual(meta_one1["skill_multi"], 0)
            quiet46, meta_q46 = self._act(bridge, SC46, [_rival()], skillCd=40)
            quiet1, meta_q1 = self._act(bridge, SC1, [_rival()], skillCd=40)
            self.assertEqual(quiet46["commands"], quiet1["commands"])
            self.assertEqual(_skills(quiet46["commands"]), 0)
            self.assertEqual(meta_q46["skill_gates"], 0)
            self.assertEqual(meta_q1["skill_gates"], 0)
            self.assertEqual(meta_q46["skill_multi"], 0)
            self.assertEqual(meta_q1["skill_multi"], 0)
        finally:
            bridge.close()

    def test_counter_does_not_change_commands(self):
        old = os.environ.get("SC_ONECAST_COUNT")
        os.environ["SC_ONECAST_COUNT"] = "0"
        bare = Bridge()
        try:
            off46, _ = self._act(bare, SC46, [_rival()])
            off1, _ = self._act(bare, SC1, [_rival()])
        finally:
            bare.close()
            if old is None:
                os.environ.pop("SC_ONECAST_COUNT", None)
            else:
                os.environ["SC_ONECAST_COUNT"] = old
        counted = Bridge()
        try:
            on46, meta46 = self._act(counted, SC46, [_rival()])
            on1, meta1 = self._act(counted, SC1, [_rival()])
        finally:
            counted.close()
        self.assertEqual(on46["commands"], off46["commands"])
        self.assertEqual(on1["commands"], off1["commands"])
        self.assertEqual(meta46["skill_multi_queued"], 1)
        self.assertEqual(meta1["skill_multi_swallowed"], 1)
        self.assertNotEqual(on46["commands"], on1["commands"])

    def test_scripted_files_still_load(self):
        bridge = Bridge()
        try:
            files = [SC1, SC46, HERE / "candidates" / "sc35.js", HERE / "candidates" / "sc43.js",
                     HERE / "candidates" / "sc44.js", HERE / "sc.js"]
            for path in files:
                sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
                bridge.reset(sid, 1)
                out, err, meta = bridge.act(sid, _obs(_me(hp=3, skillCd=40), []))
                self.assertFalse(err, path.name)
                self.assertIsInstance(out, dict)
                self.assertEqual(meta["skill_cast_mismatch"], 0)
                self.assertGreaterEqual(meta["skill_gates"], 0)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
