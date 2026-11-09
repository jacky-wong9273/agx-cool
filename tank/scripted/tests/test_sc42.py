"""sc42 is sc1 plus a banked-star suppress on the cooldown line exit at Chebyshev 2.

The helpers match the sc41 / sc40 / sc39d text. The behaviour checks are
decision-level and do not use stream 77_000_000.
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
SC42 = HERE / "candidates" / "sc42.js"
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


class Sc42Bytes(unittest.TestCase):
    def test_base_is_the_live_main_file(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)

    def test_only_the_guard_is_added(self):
        sc1, sc42 = fields(SC1.read_text()), fields(SC42.read_text())
        added = {
            "aimGuard": "1",
            "aimR": "2",
            "aimAvoid": "0",
            "aimRace": "0",
            "aimBlind": "1",
            "aimCdGate": "1",
        }
        self.assertEqual(set(sc42) - set(sc1), set(added))
        changed = {k for k in sc1 if sc1[k] != sc42[k]}
        self.assertEqual(changed, {"speech"})
        self.assertEqual(sc42["speech"], '"sc42"')
        self.assertEqual(sc42["ammoSteps"], "999")
        self.assertEqual(sc42["starSteps"], "27")
        self.assertEqual(sc42["starRace"], "0")
        self.assertEqual(sc42["lineStep"], "1")
        self.assertEqual(sc1["ammoSteps"], "999")
        for key, value in added.items():
            self.assertEqual(sc42[key], value)
        text = SC42.read_text()
        for name in HELPERS:
            self.assertEqual(text.count(name), 1)
        idle = text.split("function onIdle", 1)[1]
        self.assertLess(idle.index("shootIfLined"), idle.index("if (exposed)"))
        self.assertIn("(!P.aimCdGate || me.skillCd > 0)", idle)
        self.assertIn("takingStar = !!sr && sr.dist <= P.starSteps", idle)
        self.assertIn("if (!takingStar && (me.stars|0) === 0)", idle)
        self.assertNotIn('speech: "sc35"', text)
        self.assertNotIn('speech: "sc40"', text)
        self.assertNotIn('speech: "sc41"', text)
        self.assertIn("4c6497fd2bb560c9b9e8e308399098727b7c95be", text)
        self.assertNotIn("ammoSteps: 16", text)

    def test_helpers_match_sc39d_and_sc40(self):
        sc42 = SC42.read_text()
        for other in ("sc39d.js", "sc40.js"):
            src = (HERE / "candidates" / other).read_text()
            for name in ("aimedOn", "exitAimed"):
                self.assertEqual(fn(sc42, name), fn(src, name), f"{name} vs {other}")

    def test_decision_cases(self):
        script = Path(__file__).with_name("sc42_cases.js")
        proc = subprocess.run(
            ["node", str(script), str(SC42)],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("sc42 cases ok", proc.stdout)

    def test_runscript_is_untouched(self):
        self.assertEqual(hashlib.sha256(RUN.read_bytes()).hexdigest(), SC1_SHA)
        poker = REPO / "poker" / "runscript.js"
        self.assertTrue(poker.is_file())
        self.assertEqual(
            hashlib.sha256(poker.read_bytes()).hexdigest(),
            "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc",
        )

    def test_prereg_locks_these_bytes(self):
        prereg = REPO / "docs" / "tank" / "traces" / "sc42_2026-11-09" / "prereg.json"
        doc = json.loads(prereg.read_text())
        self.assertEqual(doc["candidate_sha256"], hashlib.sha256(SC42.read_bytes()).hexdigest())
        self.assertEqual(doc["reference_sha256"], hashlib.sha256(SC1.read_bytes()).hexdigest())
        self.assertEqual(doc["candidate"]["path"], "tank/scripted/candidates/sc42.js")
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 77_000_000)
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][0]["name"], "sc1")
        self.assertEqual(len(doc["comparisons"]), 1)
        self.assertFalse(doc["closes_family"])
        self.assertFalse(doc["tip"]["main"])
        self.assertFalse(doc["tip"]["test"])
        with self.assertRaises(SystemExit):
            check_stream(77_000_000, str(SC42), str(SC1), str(prereg), False, seeds=5400)
        self.assertEqual(
            check_stream(77_000_000, str(SC42), str(SC1), str(prereg), True, seeds=5400),
            "confirmatory_consumed",
        )
        with self.assertRaises(SystemExit):
            check_stream(77_000_000, str(SC42), str(SC1), str(prereg), False, seeds=100)
        with self.assertRaises(SystemExit):
            check_stream(75_000_000, str(SC42), str(SC1), str(prereg), False)
        with self.assertRaises(SystemExit):
            check_stream(76_000_000, str(SC42), str(SC1), str(prereg), False)
        with self.assertRaises(SystemExit):
            check_stream(73_000_000, str(SC42), str(SC1), str(prereg), False)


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


class Sc42Bridge(unittest.TestCase):
    def test_bridge_forwards_the_counts(self):
        bridge = Bridge()
        try:
            sid = bridge.slot(Bot("sc42", str(SC42.resolve())), 0)
            ref = bridge.slot(Bot("sc1", str(SC1.resolve())), 0)
            bare = _obs(_me(stars=0), [_rival([12, 10], 0)], [])
            out, err, meta = bridge.act(sid, bare)
            self.assertFalse(err)
            self.assertIsInstance(out, dict)
            self.assertEqual(meta["sc42_exit"], 1)
            self.assertEqual(meta["sc42_banked_suppress"], 0)
            self.assertEqual(meta["sc42_star_hold"], 0)
            bridge.reset(sid, 1)
            held = _obs(_me(stars=0), [_rival([12, 10], 0)], [["star", 14.5, 10.5]])
            out, err, meta = bridge.act(sid, held)
            self.assertFalse(err)
            self.assertEqual(meta["sc42_exit"], 0)
            self.assertEqual(meta["sc42_banked_suppress"], 0)
            self.assertEqual(meta["sc42_star_hold"], 1)
            bridge.reset(sid, 2)
            banked = _obs(_me(stars=1), [_rival([12, 10], 0)], [])
            out, err, meta = bridge.act(sid, banked)
            self.assertFalse(err)
            self.assertEqual(meta["sc42_exit"], 0)
            self.assertEqual(meta["sc42_banked_suppress"], 1)
            self.assertEqual(meta["sc42_star_hold"], 0)
            ref_out, ref_err, ref_meta = bridge.act(ref, banked)
            self.assertFalse(ref_err)
            self.assertEqual(out["commands"], ref_out["commands"])
            self.assertEqual(ref_meta["sc42_exit"], 0)
            self.assertEqual(ref_meta["sc42_banked_suppress"], 0)
            self.assertEqual(ref_meta["sc42_star_hold"], 0)
        finally:
            bridge.close()


if __name__ == "__main__":
    unittest.main()
