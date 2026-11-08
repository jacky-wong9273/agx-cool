"""sc28 is the sc1 bytes with speech and dodgeShielded edited, and no other code change."""

from __future__ import annotations

import hashlib
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC28 = HERE / "candidates" / "sc28.js"
RUN = REPO / "tank" / "runscript.js"
GATE = "  if (P.dodge && (P.dodgeShielded || !shieldUp) && dodge(me, game, avoid)) return;\n"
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


class Sc28(unittest.TestCase):
    def test_sc1_bytes_are_the_live_tip(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())

    def test_only_speech_and_dodge_shielded_change(self):
        sc1 = SC1.read_text()
        sc28 = SC28.read_text()
        self.assertEqual(sc1.split("// @@P_END", 1)[1], sc28.split("// @@P_END", 1)[1])
        self.assertEqual(sc1.count(GATE), 1)
        self.assertEqual(sc28.count(GATE), 1)
        a, b = fields(sc1), fields(sc28)
        self.assertEqual(set(a), set(b))
        self.assertEqual(
            {k for k in a if a[k] != b[k]},
            {"speech", "dodgeShielded"},
        )
        self.assertEqual(b["speech"], '"sc28"')
        self.assertEqual(b["dodgeShielded"], "0")
        self.assertEqual(a["dodgeShielded"], "1")
        self.assertEqual(b["dodge"], "1")
        self.assertEqual(b["threatR"], "0.449")
        self.assertEqual(b["threatLook"], "14")
        self.assertEqual(b["skillOnThreat"], "1")
        self.assertEqual(b["skipGuarded"], "0")
        self.assertEqual(b["skipShielded"], "0")


if __name__ == "__main__":
    unittest.main()
