"""sc30 is the sc1 bytes with speech and fireAmmoMin edited, and no other code change."""

from __future__ import annotations

import hashlib
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC30 = HERE / "candidates" / "sc30.js"
RUN = REPO / "tank" / "runscript.js"
GATE = "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return false;\n"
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


class Sc30(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())

    def test_only_speech_and_fire_ammo_min_change(self):
        sc1 = SC1.read_text()
        sc30 = SC30.read_text()
        self.assertEqual(sc1.split("// @@P_END", 1)[1], sc30.split("// @@P_END", 1)[1])
        self.assertEqual(sc1.count(GATE), 1)
        self.assertEqual(sc30.count(GATE), 1)
        self.assertNotIn("__ammo1", sc30)
        self.assertNotIn("__fireCd2", sc30)
        a, b = fields(sc1), fields(sc30)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "fireAmmoMin"})
        self.assertEqual(b["speech"], '"sc30"')
        self.assertEqual(b["fireAmmoMin"], "2")
        self.assertEqual(a["fireAmmoMin"], "1")
        self.assertEqual(b["fireCdMax"], "2")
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
        self.assertEqual(b["lowRetreatHp"], "0")
        self.assertEqual(b["approachR"], "0")
        self.assertEqual(b["starRace"], "0")


if __name__ == "__main__":
    unittest.main()
