"""sc40 is sc1 plus a cooldown clear-line exit at Chebyshev 2.

The helpers match the sc39 text. The behaviour checks are decision-level and
do not use stream 75_000_000.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import unittest
from pathlib import Path

from tank.scripted.evaluate import check_stream

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC40 = HERE / "candidates" / "sc40.js"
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


class Sc40Bytes(unittest.TestCase):
    def test_base_is_the_live_main_file(self):
        raw = SC1.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SC1_SHA)
        self.assertEqual(raw, RUN.read_bytes())
        self.assertEqual(len(raw), 17027)

    def test_only_the_guard_is_added(self):
        sc1, sc40 = fields(SC1.read_text()), fields(SC40.read_text())
        added = {
            "aimGuard": "1",
            "aimR": "2",
            "aimAvoid": "0",
            "aimRace": "0",
            "aimBlind": "1",
            "aimCdGate": "1",
        }
        self.assertEqual(set(sc40) - set(sc1), set(added))
        changed = {k for k in sc1 if sc1[k] != sc40[k]}
        self.assertEqual(changed, {"speech"})
        self.assertEqual(sc40["speech"], '"sc40"')
        self.assertEqual(sc40["ammoSteps"], "999")
        self.assertEqual(sc1["ammoSteps"], "999")
        for key, value in added.items():
            self.assertEqual(sc40[key], value)
        text = SC40.read_text()
        for name in HELPERS:
            self.assertEqual(text.count(name), 1)
        # The exit stays after the shot and behind the cooldown gate.
        idle = text.split("function onIdle", 1)[1]
        self.assertLess(idle.index("shootIfLined"), idle.index("if (exposed)"))
        self.assertIn("(!P.aimCdGate || me.skillCd > 0)", idle)
        self.assertNotIn('speech: "sc39"', text)
        self.assertIn("4c6497fd2bb560c9b9e8e308399098727b7c95be", text)

    def test_decision_cases(self):
        script = Path(__file__).with_name("sc40_cases.js")
        proc = subprocess.run(
            ["node", str(script), str(SC40)],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("sc40 cases ok", proc.stdout)

    def test_helpers_match_sc39d(self):
        sc39d = (HERE / "candidates" / "sc39d.js").read_text()
        sc40 = SC40.read_text()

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

        for name in ("aimedOn", "exitAimed"):
            self.assertEqual(fn(sc40, name), fn(sc39d, name))

    def test_prereg_locks_these_bytes(self):
        doc = json.loads((REPO / "docs" / "tank" / "traces" / "sc40_2026-11-09" / "prereg.json").read_text())
        prereg = REPO / "docs" / "tank" / "traces" / "sc40_2026-11-09" / "prereg.json"
        self.assertEqual(doc["candidate_sha256"], hashlib.sha256(SC40.read_bytes()).hexdigest())
        self.assertEqual(doc["reference_sha256"], hashlib.sha256(SC1.read_bytes()).hexdigest())
        self.assertEqual(doc["seeds"], 5400)
        self.assertEqual(doc["seed_base"], 75_000_000)
        refs = {c["name"]: c["reference_sha256"] for c in doc["comparisons"]}
        sc35 = HERE / "candidates" / "sc35.js"
        self.assertEqual(refs["sc1"], hashlib.sha256(SC1.read_bytes()).hexdigest())
        self.assertEqual(refs["sc35"], hashlib.sha256(sc35.read_bytes()).hexdigest())
        self.assertEqual(doc["comparisons"][0]["role"], "primary")
        self.assertEqual(doc["comparisons"][1]["role"], "harm_report")
        self.assertEqual(
            check_stream(75_000_000, str(SC40), str(SC1), str(prereg), False, seeds=5400),
            "reserved_confirmatory",
        )
        self.assertEqual(
            check_stream(75_000_000, str(SC40), str(sc35), str(prereg), False, seeds=5400),
            "reserved_confirmatory",
        )
        with self.assertRaises(SystemExit):
            check_stream(75_000_000, str(SC40), str(SC1), str(prereg), False, seeds=400)
        with self.assertRaises(SystemExit):
            check_stream(75_000_000, str(SC1), str(sc35), str(prereg), False, seeds=5400)


if __name__ == "__main__":
    unittest.main()
