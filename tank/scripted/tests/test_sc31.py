"""sc31 is the sc1 bytes with speech and waitTicks edited, and no other code change."""

from __future__ import annotations

import hashlib
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC31 = HERE / "candidates" / "sc31.js"
RUN = REPO / "tank" / "runscript.js"
WAIT = "  me.wait(P.waitTicks);\n"
AIM = (
    "function aimOrWait(me, game, t) {\n"
    "  const guard = t ? shotDir(game, me.cell, t.c) : -1;\n"
    "  const look = t ? game.dirTo(me.cell[0], me.cell[1], t.c[0], t.c[1]) : (me.turret + 2) % 8;\n"
    "  if (me.turret !== (guard >= 0 ? guard : look)) { me.aim(guard >= 0 ? guard : look); return; }\n"
    "  me.wait(P.waitTicks);\n"
    "}\n"
)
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


class Sc31(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())

    def test_only_speech_and_wait_ticks_change(self):
        sc1 = SC1.read_text()
        sc31 = SC31.read_text()
        self.assertEqual(sc1.split("// @@P_END", 1)[1], sc31.split("// @@P_END", 1)[1])
        self.assertEqual(sc1.count(AIM), 1)
        self.assertEqual(sc31.count(AIM), 1)
        self.assertEqual(sc1.count(WAIT), 1)
        self.assertEqual(sc31.count(WAIT), 1)
        self.assertNotIn("__aimWait", sc31)
        self.assertNotIn("__ammo1", sc31)
        a, b = fields(sc1), fields(sc31)
        self.assertEqual(set(a), set(b))
        self.assertEqual({k for k in a if a[k] != b[k]}, {"speech", "waitTicks"})
        self.assertEqual(b["speech"], '"sc31"')
        self.assertEqual(b["waitTicks"], "1")
        self.assertEqual(a["waitTicks"], "2")
        self.assertEqual(b["fireAmmoMin"], "1")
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
