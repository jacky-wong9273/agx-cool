"""sc35 is the sc1 bytes with speech and ammoSteps edited, and no other code change."""

from __future__ import annotations

import hashlib
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC35 = HERE / "candidates" / "sc35.js"
RUN = REPO / "tank" / "runscript.js"
AMMO = "    if (box && goFor(me, game, avoid, atCell(box.c), undefined, P.ammoSteps)) return;\n"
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


class Sc35(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())

    def test_only_speech_and_ammo_steps_change(self):
        sc1 = SC1.read_text()
        sc35 = SC35.read_text()
        self.assertEqual(sc1.split("// @@P_END", 1)[1], sc35.split("// @@P_END", 1)[1])
        self.assertEqual(sc1.count(AMMO), 1)
        self.assertEqual(sc35.count(AMMO), 1)
        self.assertNotIn("__ammoLongTake", sc35)
        self.assertNotIn("__ammoChase1", sc35)
        self.assertNotIn("__goDist", sc35)
        a, b = fields(sc1), fields(sc35)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "ammoSteps"})
        self.assertEqual(b["speech"], '"sc35"')
        self.assertEqual(a["speech"], '"sc1"')
        self.assertEqual(b["ammoSteps"], "16")
        self.assertEqual(a["ammoSteps"], "999")
        self.assertEqual(b["ammoAt"], "1")
        self.assertEqual(b["fireAmmoMin"], "1")
        self.assertEqual(b["fireCdMax"], "2")
        self.assertEqual(b["repairHp"], "2")
        self.assertEqual(b["repairFirstHp"], "1")
        self.assertEqual(b["repairSteps"], "16")
        self.assertEqual(b["lowRetreatHp"], "0")
        self.assertEqual(b["waitTicks"], "2")
        self.assertEqual(b["fireRange"], "8.353")
        self.assertEqual(b["hitFloor"], "0.581")
        self.assertEqual(b["skipGuarded"], "0")
        self.assertEqual(b["skipShielded"], "0")
        self.assertEqual(b["dodge"], "1")
        self.assertEqual(b["dodgeShielded"], "1")
        self.assertEqual(b["skillOnThreat"], "1")
        self.assertEqual(b["threatLook"], "14")
        self.assertEqual(b["threatR"], "0.449")
        self.assertEqual(b["skillRivalD"], "9.421")
        self.assertEqual(b["skillHp"], "1")
        self.assertEqual(b["skillLineR"], "2")
        self.assertEqual(b["holdR"], "6")
        self.assertEqual(b["stride"], "1")
        self.assertEqual(b["earlyNoTrade"], "21")
        self.assertEqual(b["coverWait"], "1")
        self.assertEqual(b["approachR"], "0")
        self.assertEqual(b["starRace"], "0")
        self.assertEqual(b["starSteps"], "27")


if __name__ == "__main__":
    unittest.main()
