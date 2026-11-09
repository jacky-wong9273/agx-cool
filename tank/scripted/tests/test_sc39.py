"""sc39 aimed-line arms: byte provenance, sc35 identity when off, localization when on.

Needs node; about 40 s.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import unittest
from pathlib import Path

from tank.scripted.aimline import diverge, localize
from tank.scripted.evaluate import paired
from tank.scripted.harness import Bot, Bridge, Pool, play
from tank.scripted.pool import ROSTER, draw_table

HERE = Path(__file__).resolve().parents[1]
C = HERE / "candidates"
SC35_SHA = "1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5"
ARMS = {
    "a": {"aimGuard": "1"},
    "b": {"aimGuard": "1", "aimAvoid": "1"},
    "c": {"aimGuard": "1", "aimRace": "1"},
    "d": {"aimGuard": "1", "aimBlind": "1"},
    "e": {"aimGuard": "1", "aimCdGate": "0"},
}


def p_block(text: str) -> dict:
    body = re.search(r"const P = \{([\s\S]*?)\n\}", text).group(1)
    out = {}
    for line in body.splitlines():
        line = line.strip().rstrip(",")
        if line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


class Bytes(unittest.TestCase):
    def test_base_cites_the_sc35_hash_and_defaults_off(self):
        base = (C / "sc39.js").read_text()
        self.assertEqual(hashlib.sha256((C / "sc35.js").read_bytes()).hexdigest(), SC35_SHA)
        self.assertIn(SC35_SHA, base)
        p = p_block(base)
        self.assertEqual((p["aimGuard"], p["aimAvoid"], p["aimRace"], p["aimBlind"], p["aimCdGate"]),
                         ("0", "0", "0", "0", "1"))
        sc35 = p_block((C / "sc35.js").read_text())
        for k, v in sc35.items():
            if k != "speech":
                self.assertEqual(p[k], v, k)

    def test_arms_change_only_their_p_keys(self):
        base = (C / "sc39.js").read_text()
        pb = p_block(base)
        code = base.split("// @@P_END", 1)[1]
        for arm, edits in ARMS.items():
            text = (C / f"sc39{arm}.js").read_text()
            self.assertEqual(text.split("// @@P_END", 1)[1], code, arm)
            p = p_block(text)
            changed = {k for k in p if p[k] != pb[k]}
            self.assertEqual(changed, set(edits) | {"speech"}, arm)
            for k, v in edits.items():
                self.assertEqual(p[k], v)


class Engine(unittest.TestCase):
    def test_off_is_sc35_and_arm_a_is_localized(self):
        with Pool(1) as pool:
            off = paired(pool, Bot("sc39", str(C / "sc39.js")), Bot("ref:sc35", str(C / "sc35.js")), 1,
                         74_000_000, True, min_seeds=1)
            on = paired(pool, Bot("sc39a", str(C / "sc39a.js")), Bot("ref:sc35", str(C / "sc35.js")), 1,
                        74_000_000, True, min_seeds=1)
        pairs = list(zip(off["rows"][::2], off["rows"][1::2]))
        self.assertTrue(all(a["cmd_hash"] == b["cmd_hash"] for a, b in pairs))
        loc = localize(on["rows"], "A")
        self.assertTrue(loc["ok"], loc)
        self.assertEqual(sum(r["errors"] for r in on["rows"]), 0)

    def test_first_divergence_sits_on_a_trigger_decision(self):
        out = diverge(str(C / "sc39a.js"), "A", str(C / "sc35.js"), 1, 74_000_000)
        self.assertTrue(out["ok"], out)
        self.assertEqual(out["obs_differ_before"], 0)
        self.assertEqual(out["trigger_at_divergence"], out["diverged"])
        self.assertGreater(out["diverged"], 0)

    def test_recorded_commands_are_snapshots(self):
        _kind, opps = draw_table(random.Random(74_000_000), holdout=True)
        bots = [ROSTER[o] for o in opps]
        b = Bridge()
        try:
            res = play(b, [Bot("ref:sc35", str(C / "sc35.js"))] + bots, 74_000_000, record=(0,))
        finally:
            b.close()
        cmds = res["cmds"][0]
        self.assertEqual(len(cmds), len(res["obs"][0]))
        self.assertTrue(all(json.loads(c)[2] for c in cmds[1:]))
        h = hashlib.sha256("".join(cmds).encode()).hexdigest()[:16]
        self.assertEqual(h, res["seats"][0]["cmd_hash"])


if __name__ == "__main__":
    unittest.main()
