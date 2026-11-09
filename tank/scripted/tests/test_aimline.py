"""Counter-only aimed-line readout and the per-seat command hash.

The observer must not change any outcome row, its line test must be sc1's
``shotDir``, and the command hash must call sc27 a no-op and sc35 a change.
Needs node and quickjs; about 30 s.
"""

from __future__ import annotations

import json
import random
import re
import tempfile
import unittest
from pathlib import Path

import quickjs

from tank.scripted.evaluate import paired
from tank.scripted.harness import AIM_LOSS_TICKS, DIRS8, AimedLine, Bot, Pool, shot_dir

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
SC1 = HERE / "candidates" / "sc1.js"
SC35 = HERE / "candidates" / "sc35.js"
MAPS = HERE / "engine" / "platform_maps.json"
CONFIRM = REPO / "docs" / "tank" / "traces" / "sc35_confirm_2026-11-09" / "paired.json"


def js_shot_dir():
    src = SC1.read_text()
    solid = re.search(r"function solid\(game, x, y\) \{.*?\}\n", src).group(0)
    body = re.search(r"function shotDir\(game, a, b\) \{[\s\S]*?\n\}\n", src).group(0)
    ctx = quickjs.Context()
    ctx.eval("const DIRS8 = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];")
    ctx.eval(solid + body)
    ctx.eval(
        "function probe(js) { const [rows, a, b] = JSON.parse(js); const game = {tile: (x, y) => "
        "(y >= 0 && y < rows.length && x >= 0 && x < rows[y].length) ? rows[y][x] : 's'}; "
        "return shotDir(game, a, b); }"
    )
    return ctx


class ShotDir(unittest.TestCase):
    def test_python_port_equals_sc1_js_on_frozen_maps(self):
        probe = js_shot_dir().get("probe")
        rng = random.Random(7)
        maps = list(json.loads(MAPS.read_text())["maps"].values())
        checked = lined = 0
        for rows in maps:
            size = len(rows)
            for _ in range(150):
                a = [rng.randrange(size), rng.randrange(size)]
                d, k = rng.randrange(8), rng.randrange(1, 8)
                if rng.random() < 0.7:
                    b = [a[0] + DIRS8[d][0] * k, a[1] + DIRS8[d][1] * k]
                else:
                    b = [rng.randrange(size), rng.randrange(size)]
                got = shot_dir(rows, a, b)
                self.assertEqual(got, probe(json.dumps([rows, a, b])), (a, b))
                checked += 1
                lined += got >= 0
        self.assertGreater(lined, 500)
        self.assertEqual(checked, 150 * len(maps))


class AimedLineUnit(unittest.TestCase):
    ROWS = ["sssssss", "s.....s", "s.....s", "s.....s", "s.....s", "s.....s", "sssssss"]

    def obs(self, tick, me_cell=(1, 3), rival_cell=(5, 3), turret=6, skill_cd=10, shield=False, shells=()):
        me = {"seat": 0, "cell": list(me_cell), "skillCd": skill_cd, "shieldHp": 0,
              "effects": {"shield": 5} if shield else {}}
        rival = {"seat": 1, "cell": list(rival_cell), "turret": turret, "effects": {}}
        return {"tick": tick, "me": me, "rivals": [rival], "shells": list(shells), "_map": self.ROWS}

    def test_classes_and_loss_window(self):
        a = AimedLine()

        class T:
            hp, deaths = 3, 0

        t = T()
        a.after_tick(t, 9)
        a.see(self.obs(10))
        a.see(self.obs(20, turret=2))
        a.see(self.obs(30, rival_cell=(5, 5)))
        a.see(self.obs(40, skill_cd=0))
        a.see(self.obs(50, shield=True))
        t.hp = 2
        a.after_tick(t, 10 + AIM_LOSS_TICKS - 1)
        s = a.summary()
        self.assertEqual(s["aim_decisions"], 5)
        self.assertEqual((s["aim_aimed"], s["aim_lined_only"], s["aim_naked_clear"]), (1, 1, 1))
        self.assertEqual(s["aim_loss_aimed"], 1)
        self.assertEqual(s["aim_loss_lined_only"], 0)
        self.assertEqual(s["hp_losses"], 1)
        self.assertEqual(s["hp_losses_preshot"], 1)
        self.assertEqual(s["first_hp_loss_tick"], 15)

    def test_incoming_shell_is_not_preshot(self):
        a = AimedLine()

        class T:
            hp, deaths = 3, 0

        t = T()
        a.after_tick(t, 0)
        a.see(self.obs(10, shells=[[4.5, 3.5, 6, 1]]))
        t.hp = 2
        a.after_tick(t, 12)
        s = a.summary()
        self.assertEqual(s["aim_aimed"], 1)
        self.assertEqual(s["hp_losses_preshot"], 0)
        self.assertEqual(s["hp_losses_aimed_window"], 1)


def sc27_bytes(tmp: Path) -> Path:
    raw = SC1.read_text()
    assert raw.count("  threatR: 0.449,\n") == 1
    out = tmp / "sc27.js"
    out.write_text(raw.replace("  threatR: 0.449,\n", "  threatR: 0.30,\n"))
    return out


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stored = json.loads(CONFIRM.read_text())

    def test_observer_leaves_the_73m_rows_unchanged(self):
        seeds = 3
        with Pool(1) as pool:
            rep = paired(pool, Bot("sc35", str(SC35)), Bot("ref:sc1", str(SC1)), seeds, 73_000_000, True,
                         min_seeds=1)
        old = self.stored["rows"][: seeds * 8]
        self.assertEqual(len(rep["rows"]), len(old))
        for new, was in zip(rep["rows"], old):
            for k, v in was.items():
                self.assertEqual(new[k], v, (k, was["side"], was["seed"], was["rot"]))
            self.assertIn("cmd_hash", new)
            self.assertIsNotNone(new["aim_decisions"])

    def test_cmd_hash_calls_sc27_a_noop_and_sc35_a_change(self):
        rows = self.stored["rows"]
        moved = next(r["seed"] for c, r in zip(rows[::2], rows[1::2]) if c["place"] != r["place"])
        with tempfile.TemporaryDirectory() as tmp, Pool(1) as pool:
            sc27 = sc27_bytes(Path(tmp))
            null = paired(pool, Bot("sc27", str(sc27)), Bot("ref:sc1", str(SC1)), 2, 73_000_000, True, min_seeds=1)
            real = paired(pool, Bot("sc35", str(SC35)), Bot("ref:sc1", str(SC1)), 1, 73_000_000 + moved, True,
                          min_seeds=1)
        pairs = list(zip(null["rows"][::2], null["rows"][1::2]))
        self.assertTrue(all(c["cmd_hash"] == r["cmd_hash"] for c, r in pairs))
        self.assertEqual(null["mean_delta"], 0)
        pairs = list(zip(real["rows"][::2], real["rows"][1::2]))
        self.assertTrue(any(c["cmd_hash"] != r["cmd_hash"] for c, r in pairs))


if __name__ == "__main__":
    unittest.main()
