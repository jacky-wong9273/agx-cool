"""sc41 is sc1 plus a star-preserving cooldown line exit at Chebyshev 2.

The helpers match the sc40 / sc39d text. The behaviour checks are decision-level
and do not use stream 76_000_000.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import unittest
from pathlib import Path

from tank.scripted.evaluate import check_stream
from tank.scripted.harness import Bot, Bridge

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC41 = HERE / "candidates" / "sc41.js"
RUN = REPO / "tank" / "runscript.js"
SC1_SHA = "ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf"
HELPERS = ("function aimedOn", "function exitAimed")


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


def fn(text: str, name: str) -> str:
    i = text.index(f"function {name}")
    j = text.index("{", i)
    depth = 0
    for k in range(j, len(text)):
        if text[k] == "{":
            depth += 1
        elif text[k] == "}":
            depth -= 1
            if depth == 0:
                return text[i:k + 1]
    raise AssertionError(name)


class Sc41Bytes(unittest.TestCase):
    def test_base_is_the_live_main_file(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)

    def test_only_the_guard_is_added(self):
        sc1, sc41 = fields(SC1.read_text()), fields(SC41.read_text())
        added = {
            "aimGuard": "1",
            "aimR": "2",
            "aimAvoid": "0",
            "aimRace": "0",
            "aimBlind": "1",
            "aimCdGate": "1",
        }
        self.assertEqual(set(sc41) - set(sc1), set(added))
        changed = {k for k in sc1 if sc1[k] != sc41[k]}
        self.assertEqual(changed, {"speech"})
        self.assertEqual(sc41["speech"], '"sc41"')
        self.assertEqual(sc41["ammoSteps"], "999")
        self.assertEqual(sc41["starSteps"], "27")
        self.assertEqual(sc41["starRace"], "0")
        self.assertEqual(sc41["lineStep"], "1")
        self.assertEqual(sc1["ammoSteps"], "999")
        for key, value in added.items():
            self.assertEqual(sc41[key], value)
        text = SC41.read_text()
        for name in HELPERS:
            self.assertEqual(text.count(name), 1)
        idle = text.split("function onIdle", 1)[1]
        self.assertLess(idle.index("shootIfLined"), idle.index("if (exposed)"))
        self.assertIn("(!P.aimCdGate || me.skillCd > 0)", idle)
        self.assertIn("takingStar = !!sr && sr.dist <= P.starSteps", idle)
        self.assertIn("if (!takingStar)", idle)
        self.assertNotIn('speech: "sc35"', text)
        self.assertNotIn('speech: "sc40"', text)
        self.assertIn("4c6497fd2bb560c9b9e8e308399098727b7c95be", text)
        self.assertNotIn("ammoSteps: 16", text)

    def test_helpers_match_sc39d(self):
        sc39d = (HERE / "candidates" / "sc39d.js").read_text()
        sc41 = SC41.read_text()
        for name in ("aimedOn", "exitAimed"):
            self.assertEqual(fn(sc41, name), fn(sc39d, name))

    def test_decision_cases(self):
        script = Path(__file__).with_name("sc41_cases.js")
        proc = subprocess.run(
            ["node", str(script), str(SC41)],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("sc41 cases ok", proc.stdout)

    def test_runscript_is_untouched(self):
        self.assertEqual(hashlib.sha256(RUN.read_bytes()).hexdigest(), SC1_SHA)
        poker = REPO / "poker" / "runscript.js"
        self.assertTrue(poker.is_file())

    def test_prereg_locks_these_bytes(self):
        prereg = REPO / "docs" / "tank" / "traces" / "sc41_2026-11-09" / "prereg.json"
        doc = json.loads(prereg.read_text())
        self.assertEqual(doc["candidate_sha256"], hashlib.sha256(SC41.read_bytes()).hexdigest())
        self.assertEqual(doc["reference_sha256"], hashlib.sha256(SC1.read_bytes()).hexdigest())
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc41.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 76_000_000)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        self.assertEqual(
            check_stream(76_000_000, str(SC41), str(SC1), str(prereg), False, seeds=5400),
            "reserved_confirmatory",
        )
        with self.assertRaises(SystemExit):
            check_stream(76_000_000, str(SC41), str(SC1), str(prereg), False, seeds=100)
        with self.assertRaises(SystemExit):
            check_stream(75_000_000, str(SC41), str(SC1), str(prereg), False)


def _map21():
    row = "s" + "." * 19 + "s"
    return ["s" * 21, *([row] * 19), "s" * 21]


def _obs(me, rivals, pickups):
    return {
        "tick": 100,
        "first": False,
        "size": 21,
        "center": [10.5, 10.5],
        "me": me,
        "rivals": rivals,
        "board": [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
        "shells": [],
        "pickups": pickups,
        "bombs": [],
        "map": _map21(),
        "events": [],
    }


def _me(**extra):
    base = {
        "seat": 0, "x": 10.5, "y": 10.5, "cell": [10, 10], "moving": False, "hull": 1, "turret": 2,
        "hp": 3, "ammo": 0, "fireCd": 0, "reload": 0, "skill": "shield", "skillCd": 40,
        "effects": {}, "shieldHp": 0, "pierce": False, "bombCd": 0, "bombActive": False,
        "lives": 3, "score": 0, "kills": 0, "deaths": 0, "stars": 0,
    }
    base.update(extra)
    return base


def _rival(cell, turret):
    return {
        "seat": 1, "x": cell[0] + 0.5, "y": cell[1] + 0.5, "cell": cell, "moving": False,
        "hull": 0, "turret": turret, "hp": 3, "effects": {},
    }


class Sc41Bridge(unittest.TestCase):
    def test_bridge_forwards_the_counts(self):
        bridge = Bridge()
        try:
            sid = bridge.slot(Bot("sc41", str(SC41.resolve())), 0)
            bare = _obs(_me(), [_rival([12, 10], 0)], [])
            out, err, meta = bridge.act(sid, bare)
            self.assertFalse(err)
            self.assertIsInstance(out, dict)
            self.assertEqual(meta["sc41_exit"], 1)
            self.assertEqual(meta["sc41_star_hold"], 0)
            bridge.reset(sid, 1)
            held = _obs(_me(), [_rival([12, 10], 0)], [["star", 14.5, 10.5]])
            out, err, meta = bridge.act(sid, held)
            self.assertFalse(err)
            self.assertEqual(meta["sc41_exit"], 0)
            self.assertEqual(meta["sc41_star_hold"], 1)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
