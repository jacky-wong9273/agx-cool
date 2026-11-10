"""sc47 is the sc1 bytes plus speech, P.bankedCdLeave, and the banked-CD leave gate.

The gate counts are assignments on that gate. They do not use stream 82_000_000.
"""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

from tank.scripted.harness import Bot, Bridge, banked_cd_state
from tank.scripted.evaluate import check_stream

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC47 = HERE / "candidates" / "sc47.js"
RUN = REPO / "tank" / "runscript.js"
POKER = REPO / "poker" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"
CAND_SHA = "81d27703761279ee2c0ec7905c3af7bdd4ac8497a2a404387aaf389f5aa14e15"
PREREG = REPO / "docs" / "tank" / "traces" / "sc47_2026-11-10" / "prereg.json"
PREREG_SHA = "0058bc20f5458a41e54a8139e9c0fe764d0dda30be433d630c81dc79d189949b"
BUDGET_SHA = "cd4f782d41a7df701a19f338ae893319114d5b0552007177c07f9e6a48a05f6c"


def fields(text: str) -> dict[str, str]:
    body = text.split("// @@P_BEGIN", 1)[1].split("// @@P_END", 1)[0]
    found_start = body.index("const P = {")
    found = body[found_start:]
    inner = found.split("{", 1)[1].split("\n}", 1)[0]
    out = {}
    for line in inner.splitlines():
        line = line.strip().rstrip(",")
        if not line:
            continue
        key, value = line.split(":", 1)
        out[key.strip()] = value.strip()
    return out


def _map21():
    row = "s" + "." * 19 + "s"
    return ["s" * 21, *([row] * 19), "s" * 21]


def _obs(me, pickups=None, rivals=None, shells=None):
    return {
        "tick": 100,
        "first": False,
        "size": 21,
        "center": [10.5, 10.5],
        "me": me,
        "rivals": rivals or [],
        "board": [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
        "shells": shells or [],
        "pickups": pickups or [],
        "bombs": [],
        "map": _map21(),
        "events": [],
    }


def _me(cell=(10, 10), stars=0, skill_cd=40, shield=False, hp=3, ammo=5, fire_cd=0):
    return {
        "seat": 0, "x": cell[0] + 0.5, "y": cell[1] + 0.5, "cell": list(cell), "moving": False,
        "hull": 0, "turret": 0, "hp": hp, "ammo": ammo, "fireCd": fire_cd, "reload": 0, "skill": "shield",
        "skillCd": skill_cd, "effects": {"shield": True} if shield else {}, "shieldHp": 1 if shield else 0,
        "pierce": False, "bombCd": 0, "bombActive": False, "lives": 3, "score": 0, "kills": 0,
        "deaths": 0, "stars": stars,
    }


def _rival(cell, hull=0):
    return {
        "seat": 1, "x": cell[0] + 0.5, "y": cell[1] + 0.5, "cell": list(cell), "moving": False,
        "hull": hull, "turret": 0, "hp": 3, "effects": {},
    }


def _shell():
    return [12.5, 10.5, 6, 1]


class Sc47Bytes(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)
        self.assertEqual(
            hashlib.sha256(POKER.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_only_speech_banked_cd_leave_and_the_gate_change(self):
        sc1 = SC1.read_text()
        sc47 = SC47.read_text()
        body_all = sc47.split("// @@P_END", 1)[1]
        self.assertNotIn("function aimedOn", body_all)
        self.assertNotIn("function exitAimed", body_all)
        self.assertNotIn("aimedOn", body_all)
        self.assertNotIn("dodge: 0", sc47)
        self.assertNotIn("oneCast: 0", sc47)
        self.assertNotIn("turnAware: 0", sc47)
        self.assertNotIn("repairSteps: 8", sc47)
        self.assertNotIn("ammoSteps: 16", sc47)
        a, b = fields(sc1), fields(sc47)
        self.assertEqual(set(b) - set(a), {"bankedCdLeave"})
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech"})
        self.assertEqual(b["speech"], '"sc47"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["bankedCdLeave"], "1")
        for key in (
            "repairFirstHp", "repairHp", "repairSteps", "ammoAt", "ammoSteps", "lineStep", "fireRange",
            "fireCdMax", "fireAmmoMin", "skillHp", "skillLineR", "skillOnThreat", "skillRivalD", "starSteps",
            "starRace", "dodge", "dodgeShielded", "oneCast", "turnAware", "waitTicks", "hitFloor",
            "threatLook", "threatR", "holdR", "stride", "earlyNoTrade", "coverWait", "approachR",
            "skipGuarded", "skipShielded", "lowRetreatHp",
        ):
            self.assertEqual(b[key], a[key], key)
        self.assertEqual(b["dodge"], "1")
        self.assertEqual(b["oneCast"], "1")
        self.assertEqual(b["turnAware"], "1")
        self.assertEqual(b["repairSteps"], "16")
        self.assertEqual(b["ammoSteps"], "999")
        self.assertEqual(b["skillOnThreat"], "1")
        self.assertEqual(b["repairFirstHp"], "1")
        self.assertEqual(b["ammoAt"], "1")
        self.assertEqual(b["repairHp"], "2")
        self.assertEqual(b["holdR"], "6")
        self.assertEqual(b["coverWait"], "1")
        body = sc47.split("// @@P_END", 1)[1]
        self.assertIn("P.bankedCdLeave && (me.stars|0) >= 1 && !shieldUp && me.skillCd > 0", body)
        self.assertIn("cheb([x,y],c) > 4 && !lined(game, rivals, x, y), 300", body)
        self.assertIn("if (dist(me.cell, c) > P.holdR) { if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR)) return; }", body)
        gate = (
            "  const bankedCdLeave = P.bankedCdLeave && (me.stars|0) >= 1 && !shieldUp && me.skillCd > 0;\n"
            "  if (bankedCdLeave) globalThis.__sc47Predicate = (globalThis.__sc47Predicate || 0) + 1; // count only; queues nothing\n"
        )
        star = (
            "    if (ok && bankedCdLeave) globalThis.__sc47StarSkip = (globalThis.__sc47StarSkip || 0) + 1; // count only; the star step is not queued\n"
            "    else {\n"
            "    if (ok) { step(me, r); return; }\n"
            "    }\n"
        )
        tail = (
            "  if (bankedCdLeave) {\n"
            "    if (dist(me.cell, c) > P.holdR) globalThis.__sc47HoldSkip = (globalThis.__sc47HoldSkip || 0) + 1; // count only; inbound hold is not queued\n"
            "    else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) globalThis.__sc47CoverSkip = (globalThis.__sc47CoverSkip || 0) + 1; // count only; coverWait is not queued\n"
            "    if (cheb(me.cell, c) <= 4 && goFor(me, game, avoid, (x, y) => cheb([x,y],c) > 4 && !lined(game, rivals, x, y), 300)) {\n"
            "      globalThis.__sc47LeaveTake = (globalThis.__sc47LeaveTake || 0) + 1; // count only; goFor already queued the step\n"
            "      return;\n"
            "    }\n"
            "    aimOrWait(me, game, t);\n"
            "    return;\n"
            "  }\n"
        )
        restored = body.replace(gate, "", 1).replace(star, "    if (ok) { step(me, r); return; }\n", 1).replace(tail, "", 1)
        self.assertEqual(sc1.split("// @@P_END", 1)[1], restored)

    @unittest.skipUnless(PREREG.is_file(), "preregistration lands before the stream opens")
    def test_prereg_locks_these_bytes(self):
        raw = PREREG.read_bytes()
        doc = json.loads(raw)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), PREREG_SHA)
        self.assertEqual(hashlib.sha256(SC47.read_bytes()).hexdigest(), CAND_SHA)
        self.assertEqual(len(SC47.read_bytes()), 18759)
        budget = (PREREG.parent / "budget.json").read_bytes()
        self.assertEqual(hashlib.sha256(budget).hexdigest(), BUDGET_SHA)
        self.assertTrue(json.loads(budget)["ok"])
        self.assertEqual(doc["candidate_sha256"], hashlib.sha256(SC47.read_bytes()).hexdigest())
        self.assertEqual(doc["reference_sha256"], SC1_SHA)
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc47.js")
        self.assertEqual(doc["candidate"]["sha256"], doc["candidate_sha256"])
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 82_000_000)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        self.assertIn("82000000", json.dumps(doc))
        with self.assertRaises(SystemExit):
            check_stream(82_000_000, str(SC47), str(SC1), str(PREREG), False, seeds=5400)
        self.assertEqual(
            check_stream(82_000_000, str(SC47), str(SC1), str(PREREG), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(82_000_000, str(SC47), str(SC1), None, False, seeds=5400)
        for base in (73_000_000, 75_000_000, 76_000_000, 77_000_000, 78_000_000, 79_000_000, 80_000_000):
            with self.assertRaises(SystemExit):
                check_stream(base, str(SC47), str(SC1), str(PREREG), False, seeds=5400)


class Sc47Gate(unittest.TestCase):
    def _act(self, bridge, path, obs):
        sid = bridge.slot(Bot(path.stem, str(path.resolve())), 0)
        bridge.reset(sid, 1)
        out, err, meta = bridge.act(sid, obs)
        self.assertFalse(err, path.name)
        self.assertIsInstance(out, dict)
        return out, meta

    def test_state_clause_matches_the_observation_fields(self):
        self.assertFalse(banked_cd_state(_obs(_me(stars=0, skill_cd=40))))
        self.assertFalse(banked_cd_state(_obs(_me(stars=1, skill_cd=0))))
        self.assertFalse(banked_cd_state(_obs(_me(stars=1, skill_cd=40, shield=True))))
        self.assertTrue(banked_cd_state(_obs(_me(stars=1, skill_cd=40))))
        self.assertTrue(banked_cd_state(_obs(_me(stars=2, skill_cd=1))))

    def test_predicate_false_matches_sc1(self):
        bridge = Bridge()
        try:
            cases = [
                _obs(_me(stars=0), [["star", 12, 10]]),
                _obs(_me(stars=1, shield=True), [["star", 12, 10]]),
                _obs(_me(stars=1, skill_cd=0), [["star", 12, 10]]),
                _obs(_me(cell=(10, 3), stars=0)),
                _obs(_me(stars=1), shells=[_shell()]),
                _obs(_me(hp=1, stars=1), [["repair", 12, 10]]),
            ]
            for obs in cases:
                sc47, meta47 = self._act(bridge, SC47, obs)
                sc1, meta1 = self._act(bridge, SC1, obs)
                self.assertEqual(sc47["commands"], sc1["commands"])
                self.assertEqual(meta47["sc47_predicate"], 0 if not banked_cd_state(obs) else 1)
                self.assertEqual(meta47["sc47_star_skip"], 0)
                self.assertEqual(meta47["sc47_hold_skip"], 0)
                self.assertEqual(meta47["sc47_cover_skip"], 0)
                self.assertEqual(meta47["sc47_leave_take"], 0)
                self.assertEqual(meta1["sc47_star_skip"], 0)
                self.assertEqual(meta1["sc47_leave_take"], 0)
                self.assertEqual(meta1["sc47_predicate"], 0)
        finally:
            bridge.close()

    def test_banked_star_is_skipped_and_the_tank_leaves(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(stars=1), [["star", 12, 10]])
            sc47, meta47 = self._act(bridge, SC47, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertNotEqual(sc47["commands"], sc1["commands"])
            self.assertTrue(any(c["type"] in ("go", "turn") for c in sc47["commands"]))
            self.assertEqual(meta47["sc47_predicate"], 1)
            self.assertEqual(meta47["sc47_star_skip"], 1)
            self.assertEqual(meta47["sc47_leave_take"], 1)
            self.assertEqual(meta47["sc47_hold_skip"], 0)
            self.assertEqual(meta1["sc47_star_skip"], 0)
            self.assertEqual(meta1["sc47_leave_take"], 0)
            self.assertEqual(sc47["speech"], ["sc47"])
            self.assertEqual(sc1["speech"], ["sc1"])
        finally:
            bridge.close()

    def test_star_skip_can_chase_ammo_without_a_leave_take(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(stars=1, ammo=1), [["star", 12, 10], ["ammo", 8, 10]])
            sc47, meta47 = self._act(bridge, SC47, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertNotEqual(sc47["commands"], sc1["commands"])
            self.assertEqual(meta47["sc47_star_skip"], 1)
            self.assertEqual(meta47["sc47_leave_take"], 0)
            self.assertEqual(meta47["sc47_hold_skip"], 0)
            self.assertEqual(meta1["sc47_star_skip"], 0)
        finally:
            bridge.close()

    def test_outside_the_band_does_not_walk_in(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(cell=(10, 3), stars=1))
            sc47, meta47 = self._act(bridge, SC47, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertNotEqual(sc47["commands"], sc1["commands"])
            self.assertEqual([c["type"] for c in sc47["commands"]], ["aim"])
            self.assertTrue(any(c["type"] == "go" for c in sc1["commands"]))
            self.assertEqual(meta47["sc47_predicate"], 1)
            self.assertEqual(meta47["sc47_hold_skip"], 1)
            self.assertEqual(meta47["sc47_leave_take"], 0)
            self.assertEqual(meta47["sc47_star_skip"], 0)
            self.assertEqual(meta1["sc47_hold_skip"], 0)
        finally:
            bridge.close()

    def test_lined_center_skips_cover_and_leaves(self):
        bridge = Bridge()
        try:
            grid = [["s"] * 21]
            for y in range(1, 20):
                row = ["s"] + ["."] * 19 + ["s"]
                for x in range(11, 20):
                    if not (x == 11 and y == 10):
                        row[x] = "s"
                grid.append(row)
            grid.append(["s"] * 21)
            obs = _obs(_me(stars=1, fire_cd=3), rivals=[_rival([10, 16])])
            obs["map"] = ["".join(row) for row in grid]
            sc47, meta47 = self._act(bridge, SC47, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertNotEqual(sc47["commands"], sc1["commands"])
            self.assertEqual(meta47["sc47_cover_skip"], 1)
            self.assertEqual(meta47["sc47_leave_take"], 1)
            self.assertEqual(meta47["sc47_hold_skip"], 0)
            self.assertEqual(meta1["sc47_cover_skip"], 0)
            self.assertEqual(meta1["sc47_leave_take"], 0)
        finally:
            bridge.close()

    def test_dodge_still_happens_before_the_gate(self):
        bridge = Bridge()
        try:
            obs = _obs(_me(stars=1), shells=[_shell()])
            sc47, meta47 = self._act(bridge, SC47, obs)
            sc1, meta1 = self._act(bridge, SC1, obs)
            self.assertEqual(sc47["commands"], sc1["commands"])
            self.assertIn("go", [c["type"] for c in sc47["commands"]])
            self.assertEqual(meta47["sc47_predicate"], 1)
            self.assertEqual(meta47["sc47_star_skip"], 0)
            self.assertEqual(meta47["sc47_leave_take"], 0)
            self.assertEqual(meta47["dodge_returns"], 1)
            self.assertEqual(meta1["dodge_returns"], 1)
        finally:
            bridge.close()

    def test_scripted_files_still_load(self):
        bridge = Bridge()
        try:
            files = [SC1, SC47, HERE / "candidates" / "sc35.js", HERE / "candidates" / "sc45.js", HERE / "sc.js"]
            obs = _obs(_me())
            for path in files:
                out, meta = self._act(bridge, path, obs)
                self.assertIsInstance(out, dict)
                self.assertEqual(meta["sc47_predicate"], 0)
                self.assertEqual(meta["sc47_leave_take"], 0)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
