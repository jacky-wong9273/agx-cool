"""Simulator, reward split, legal actions, and JS parity."""

from __future__ import annotations

import copy
import hashlib
import json
import random
import sys
import re
import tempfile
import unittest
from pathlib import Path

import torch

from tank.v8.actions import commands_from_heads, fallback_act, masks, sanitize_commands
from tank.v8.arena import generate_arena, load_map, symmetric
from tank.v8.calibrate import reward_report, taken_out_anchors
from tank.v8.constants import (
    CELL_UNITS,
    LOADOUTS,
    MAX_AMMO,
    MAX_HP,
    PLACE_DEFAULT,
    PLACE_JACKY,
    REWARD_WINDOW,
    STAR_CELLS,
)
from tank.v8.export_js import render_module
from tank.v8.features import encode_obs, feature_dim, feature_names
from tank.v8.model import DecisionNet, weights_sha256
from tank.v8.parity import check_features, check_forward, run_js
from tank.v8.reward import place_bonus, taken_out_penalty, uses_dense, uses_taken_out, window_dense
from tank.v8.sim import CELL_UNITS as SIM_CELL, Match, Pickup, Shell, official_score
from tank.v8.train import (
    FrozenPool,
    apply_defaults,
    load_checkpoint,
    metric_improved,
    next_stop,
    parse_args,
    render_leaderboard,
    render_round_md,
    resolve_train_log,
    round_sample,
    save_checkpoint,
    start_train_log,
    stop_train_log,
    scheduled_entropy,
    scheduled_lr,
    scripted_plans,
    write_round_sample,
)


def _step(match: Match, decisions: dict | None = None):
    match.begin()
    return match.finish(decisions or {})


class RewardTests(unittest.TestCase):
    def test_taken_out_curve_keeps_c2(self):
        anchors = taken_out_anchors(1200)
        self.assertEqual(anchors["t0"], -50.0)
        self.assertEqual(anchors["tT"], 0.0)
        self.assertLess(anchors["mid"], -36.5)
        self.assertGreater(anchors["mid"], -36.6)
        self.assertGreater(abs(anchors["mid"] - anchors["brief_mid_not_used"]), 5)
        self.assertLess(taken_out_penalty(0, 100), taken_out_penalty(50, 100))
        self.assertLess(taken_out_penalty(50, 100), taken_out_penalty(100, 100))

    def test_window_dense_has_no_life_argument(self):
        self.assertEqual(window_dense(2, 1, 4), 4 + 3 - 2)
        self.assertEqual(window_dense(0, 0, 3), -1.5)
        self.assertEqual(list(window_dense.__code__.co_varnames[:3]), ["delta_stars", "delta_kills", "hp_lost"])

    def test_place_tables(self):
        for index, value in enumerate(PLACE_DEFAULT):
            self.assertEqual(place_bonus(index, "default"), value)
            self.assertEqual(place_bonus(index, "place_only"), value)
        for index, value in enumerate(PLACE_JACKY):
            self.assertEqual(place_bonus(index, "place_jacky"), value)
        self.assertTrue(uses_dense("default"))
        self.assertFalse(uses_dense("place_only"))
        self.assertFalse(uses_dense("place_jacky"))
        self.assertTrue(uses_taken_out("default"))
        self.assertFalse(uses_taken_out("place_jacky"))

    def test_kill_does_not_charge_the_life_in_the_dense_window(self):
        report = reward_report("default", damage=3, max_ticks=100)
        acc = report["accounted"]
        self.assertEqual(report["snapshot"]["hp_lost"], 3)
        self.assertEqual(report["snapshot"]["lives"], 2)
        self.assertEqual(acc["dense"], -1.5)
        self.assertLess(acc["taken_out"], 0)
        self.assertEqual(report["hp_lost_after_window"], [0.0, 0.0, 0.0, 0.0])
        # Two windows (50 and 100) must not replay the same hull loss.
        self.assertAlmostEqual(report["totals"][0], acc["total"], places=8)

    def test_nonlethal_chip_is_hull_only_and_has_no_taken_out(self):
        report = reward_report("default", damage=1, max_ticks=100)
        self.assertEqual(report["snapshot"]["lives"], 3)
        self.assertEqual(report["snapshot"]["hp_lost"], 1)
        self.assertEqual(report["accounted"]["taken_out"], 0.0)
        self.assertEqual(report["accounted"]["dense"], -0.5)

    def test_ablations_drop_dense_and_taken_out(self):
        for mode in ("place_only", "place_jacky"):
            report = reward_report(mode, damage=3, max_ticks=100)
            self.assertEqual(report["accounted"]["dense"], 0.0)
            self.assertEqual(report["accounted"]["taken_out"], 0.0)
            self.assertEqual(report["snapshot"]["hp_lost"], 3)
            self.assertEqual(report["snapshot"]["lives"], 2)
            self.assertAlmostEqual(report["totals"][0], report["accounted"]["place"], places=8)

    def test_official_score_still_counts_lives_for_place(self):
        self.assertEqual(official_score(2, 2, 1), 12)
        report = reward_report("default", damage=3, max_ticks=100)
        self.assertEqual(report["scores"][0], official_score(0, 0, 2))
        self.assertEqual(report["scores"][1], official_score(1, 0, 3))
        self.assertLess(report["places"][1], report["places"][0])


class SimTests(unittest.TestCase):
    def test_maps_are_four_fold(self):
        self.assertTrue(symmetric(load_map("iron", 0)))
        for seed in (0, 1, 20261015):
            rows = generate_arena(seed)
            self.assertTrue(symmetric(rows))
            self.assertEqual(len(rows), 21)
            self.assertTrue(all(len(row) == 21 for row in rows))

    def test_normal_speed_is_three_ticks_per_cell(self):
        match = Match(seed=0, map_name="iron", max_ticks=20)
        tank = match.tanks[2]
        self.assertEqual(tank.cell, (2, 2))
        self.assertEqual(tank.hull, 1)
        for _ in range(9):
            match.begin()
            decisions = {2: [{"type": "go"}]} if 2 in match.seats_to_act() else {}
            match.finish(decisions)
        self.assertEqual((tank.x, tank.y), (5.5, 2.5))

    def test_boost_speed_is_two_ticks_per_cell(self):
        match = Match(seed=0, map_name="iron", max_ticks=10)
        tank = match.tanks[2]
        match.begin()
        tank.boost = 30
        match.finish({2: [{"type": "go"}]})
        _step(match)
        self.assertEqual(tank.x, 3.5)
        self.assertFalse(tank.moving)

    def test_illegal_go_does_not_enter_steel(self):
        match = Match(seed=0, map_name="iron", max_ticks=5)
        tank = match.tanks[2]
        tank.ux = 1 * CELL_UNITS + CELL_UNITS // 2
        tank.uy = 2 * CELL_UNITS + CELL_UNITS // 2
        tank.hull = 3
        match.begin()
        match.finish({2: [{"type": "go"}]})
        self.assertEqual(tank.cell, (1, 2))
        self.assertTrue(any(event[0] == "rejected" for event in tank.events))

    def test_commands_reject_illegal_go_and_never_return_empty(self):
        match = Match(seed=0, map_name="iron", max_ticks=5)
        tank = match.tanks[2]
        tank.ux = 1 * CELL_UNITS + CELL_UNITS // 2
        tank.uy = 2 * CELL_UNITS + CELL_UNITS // 2
        tank.hull = 3
        obs = match.observation(2)
        self.assertEqual(masks(obs)["move"][4], 0)
        turret = int(obs["me"]["turret"])
        self.assertEqual(commands_from_heads(obs, 4, turret, 0, 0), [{"type": "wait"}])
        self.assertEqual(sanitize_commands(None), [{"type": "wait"}])
        self.assertEqual(len(sanitize_commands([{"type": "wait"}] * 20)), 16)
        self.assertEqual(sanitize_commands([{"type": "aim", "dir": 9}, {"type": "aim", "dir": 2}]), [{"type": "aim", "dir": 2}])
        self.assertEqual(fallback_act()["commands"], [{"type": "wait"}])
        self.assertEqual(fallback_act(True, "boost")["loadout"], "boost")

    def test_shield_absorb_is_not_hull_loss(self):
        match = Match(seed=2, map_name="iron", max_ticks=REWARD_WINDOW, reward_mode="default")
        totals = [0.0] * 4
        while match.tick < match.max_ticks:
            match.begin()
            if match.tick == 10:
                tank = match.tanks[0]
                tank.shield = 30
                tank.shield_hp = 2
                match.hurt(tank, 2, 1)
                self.assertEqual(tank.hp, MAX_HP)
                self.assertEqual(tank.shield_hp, 0)
                self.assertEqual(tank.hp_lost_win, 0)
                self.assertEqual(tank.lives, 3)
            rewards, _done = match.finish({})
            for i, value in enumerate(rewards):
                totals[i] += value
        for seat, bonus in enumerate(PLACE_DEFAULT):
            self.assertAlmostEqual(totals[seat], bonus, places=8)

    def test_partial_shield_counts_only_overflow_hull(self):
        match = Match(seed=0, map_name="iron", max_ticks=5)
        tank = match.tanks[0]
        tank.shield = 10
        tank.shield_hp = 1
        match.hurt(tank, 2, None)
        self.assertEqual(tank.hp, 2)
        self.assertEqual(tank.hp_lost_win, 1)
        self.assertEqual(tank.lives, 3)

    def test_spawn_guard_ignores_damage(self):
        match = Match(seed=0, map_name="iron", max_ticks=5)
        tank = match.tanks[0]
        tank.spawn_guard = 19
        match.hurt(tank, 3, 1)
        self.assertEqual(tank.hp, MAX_HP)
        self.assertEqual(tank.lives, 3)
        self.assertEqual(tank.hp_lost_win, 0)
        self.assertEqual(match.tanks[1].kills, 0)

    def test_own_shell_misses_owner_and_hits_rival(self):
        match = Match(seed=0, map_name="iron", max_ticks=5)
        owner = match.tanks[0]
        own = Shell(owner.ux, owner.uy, 0, owner.seat, "std")
        match._resolve_shell(own)
        self.assertEqual(owner.hp, MAX_HP)
        rival = match.tanks[1]
        shell = Shell(rival.ux, rival.uy, 0, owner.seat, "std")
        match._resolve_shell(shell)
        self.assertEqual(rival.hp, MAX_HP - 1)
        self.assertEqual(rival.hp_lost_win, 1)
        self.assertEqual(rival.lives, 3)

    def test_rival_shell_kill_credits_the_shooter(self):
        match = Match(seed=0, map_name="iron", max_ticks=5)
        killer = match.tanks[0]
        victim = match.tanks[1]
        victim.hp = 1
        match._resolve_shell(Shell(victim.ux, victim.uy, 0, killer.seat, "std"))
        self.assertEqual(victim.lives, 2)
        self.assertEqual(victim.deaths, 1)
        self.assertEqual(victim.suicides, 0)
        self.assertEqual(killer.kills, 1)
        self.assertEqual(killer.suicides, 0)
        self.assertEqual(sum(t.kills for t in match.tanks), 1)
        self.assertEqual([row["type"] for row in match.highlights], ["died", "kill"])

    def test_own_bomb_death_is_a_suicide_with_no_kill_credit(self):
        match = Match(seed=0, map_name="iron", max_ticks=40)
        tank = match.tanks[0]
        tank.hp = 1
        _step(match, {0: [{"type": "bomb"}]})
        while tank.lives == 3 and match.tick < 40:
            _step(match)
        self.assertEqual(tank.lives, 2)
        self.assertEqual(tank.deaths, 1)
        self.assertEqual(tank.suicides, 1)
        self.assertEqual(sum(t.kills for t in match.tanks), 0)
        self.assertEqual(sum(t.suicides for t in match.tanks), 1)
        died = [row for row in match.highlights if row["type"] == "died"]
        self.assertEqual(len(died), 1)
        self.assertEqual(died[0]["cause"], "own_bomb")
        self.assertFalse(any(row["type"] == "kill" for row in match.highlights))

    def test_own_bomb_damages_hull_without_taking_the_life(self):
        match = Match(seed=0, map_name="iron", max_ticks=40)
        _step(match, {0: [{"type": "bomb"}]})
        self.assertEqual(match.bombs[0].fuse, 19)
        while match.tanks[0].hp == MAX_HP and match.tick < 40:
            _step(match)
        tank = match.tanks[0]
        self.assertEqual(tank.hp, MAX_HP - 1)
        self.assertEqual(tank.lives, 3)
        self.assertEqual(tank.hp_lost_win, 1)
        self.assertFalse(tank.bomb_active)

    def test_star_wave_is_one_site(self):
        match = Match(seed=3, map_name="iron", max_ticks=60)
        seen = None
        while match.tick < 50:
            match.begin()
            if match.tick == 50:
                stars = [p for p in match.pickups if p.alive and p.kind == "star"]
                seen = stars
                break
            match.finish({})
        self.assertIsNotNone(seen)
        self.assertEqual(len(seen), 1)
        self.assertIn(seen[0].cell, STAR_CELLS)

    def test_pickups_and_reload(self):
        match = Match(seed=0, map_name="iron", max_ticks=40)
        tank = match.tanks[0]
        cell = tank.cell
        tank.hp = 1
        tank.ammo = 1
        tank.stars = 0
        center = cell[0] * SIM_CELL + SIM_CELL // 2, cell[1] * SIM_CELL + SIM_CELL // 2
        match.pickups = [
            Pickup("repair", center[0], center[1]),
            Pickup("ammo", center[0], center[1]),
            Pickup("star", center[0], center[1]),
        ]
        _step(match)
        self.assertEqual(tank.hp, 2)
        self.assertEqual(tank.ammo, MAX_AMMO)
        self.assertEqual(tank.stars, 1)
        self.assertEqual(match.pickups, [])

        match.tanks[2].turret = 0
        before = match.tick
        ammo_after_shot = None
        _step(match, {2: [{"type": "fire"}]})
        shooter = match.tanks[2]
        ammo_after_shot = shooter.ammo
        self.assertEqual(ammo_after_shot, MAX_AMMO - 1)
        self.assertEqual(shooter.fire_cd, 4)
        while shooter.ammo == ammo_after_shot and match.tick < before + 20:
            _step(match)
        self.assertEqual(shooter.ammo, MAX_AMMO)
        self.assertEqual(match.tick - before, 12)

    def test_respawn_delay_and_guard_seen_as_19(self):
        match = Match(seed=0, map_name="iron", max_ticks=80)
        match.begin()
        match.hurt(match.tanks[0], MAX_HP, 1)
        died = match.tick
        match.finish({})
        self.assertEqual(match.tanks[0].respawn_at, died + 30)
        self.assertFalse(match.tanks[0].alive)
        while match.tick < died + 30:
            _step(match)
        self.assertTrue(match.tanks[0].alive)
        self.assertEqual(match.tanks[0].spawn_guard, 19)
        match.begin()
        obs = match.observation(0)
        self.assertEqual(obs["me"]["effects"]["spawn_guard"], 19)
        lost = match.tanks[0].hp_lost_win
        match.hurt(match.tanks[0], 1, 1)
        self.assertEqual(match.tanks[0].hp, MAX_HP)
        self.assertEqual(match.tanks[0].hp_lost_win, lost)

    def test_skill_countdown_matches_end_of_tick(self):
        match = Match(seed=0, map_name="iron", max_ticks=10, loadouts=["shield"] * 4)
        _step(match, {0: [{"type": "skill"}]})
        match.begin()
        obs = match.observation(0)
        self.assertEqual(obs["me"]["skillCd"], 119)
        self.assertEqual(obs["me"]["effects"]["shield"], 29)
        self.assertEqual(obs["me"]["shieldHp"], 2)


class FeatureTests(unittest.TestCase):
    def test_names_match_encoder(self):
        self.assertEqual(feature_dim(), 348)
        self.assertEqual(len(feature_names()), 348)
        match = Match(seed=1, map_name="iron", max_ticks=5)
        match.begin()
        obs = match.observation(2)
        encoded = encode_obs(obs)
        self.assertEqual(len(encoded), len(feature_names()))
        self.assertTrue(all(math_ok(v) for v in encoded))

    def test_js_feature_and_forward_parity(self):
        match = Match(seed=4, map_name="iron", max_ticks=20, loadouts=list(LOADOUTS))
        _step(match, {0: [{"type": "skill"}], 1: [{"type": "bomb"}]})
        _step(match, {2: [{"type": "fire"}]})
        obs_list = []
        match.begin()
        for seat in range(4):
            obs_list.append(match.observation(seat))
        obs_list.append(_rich_obs())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            worst = check_features(obs_list, path)
            self.assertLessEqual(worst, 1e-9)
            torch.manual_seed(7)
            net = DecisionNet(feature_dim(), 16)
            gen = random.Random(11)
            vectors = [[gen.uniform(-1, 1) for _ in range(feature_dim())] for _ in range(4)]
            vectors.append(encode_obs(obs_list[0]))
            forward = check_forward(net, vectors, path, "pierce")
            self.assertLessEqual(forward, 1e-5)
            first = weights_sha256(net)
            self.assertEqual(first, weights_sha256(net))
            self.assertEqual(len(first), 64)

    def test_js_act_waits_on_nan_and_loadout_only_on_first(self):
        torch.manual_seed(3)
        net = DecisionNet(feature_dim(), 8)
        match = Match(seed=1, map_name="iron", max_ticks=5)
        match.begin()
        obs = match.observation(0)
        obs["first"] = True
        again = copy.deepcopy(obs)
        again["first"] = False
        missing = {"tick": 1}
        thrown = copy.deepcopy(obs)
        thrown["map"] = [1]
        with tempfile.TemporaryDirectory() as tmp:
            rows = [
                {"kind": "act", "obs": obs},
                {"kind": "act", "obs": again},
                {"kind": "act", "obs": missing},
                {"kind": "act", "obs": thrown},
                {"kind": "commands", "obs": obs, "move": 0, "aim": 0, "fire": 0, "util": 0},
            ]
            got = run_js(render_module(net, "pierce"), rows, Path(tmp))
        self.assertTrue(got[0]["commands"])
        self.assertEqual(got[0]["loadout"], "pierce")
        self.assertNotIn("loadout", got[1])
        self.assertEqual(got[2]["commands"], [{"type": "wait"}])
        self.assertEqual(got[3]["commands"], [{"type": "wait"}])
        self.assertEqual(got[4], commands_from_heads(obs, 0, 0, 0, 0))
        for blob in got[:4]:
            self.assertGreaterEqual(len(blob["commands"]), 1)
            self.assertLessEqual(len(blob["commands"]), 16)

    def test_nonfinite_trunk_returns_only_wait(self):
        torch.manual_seed(0)
        net = DecisionNet(feature_dim(), 8)
        match = Match(seed=1, map_name="iron", max_ticks=5)
        match.begin()
        obs = match.observation(0)
        obs["first"] = True
        src = render_module(net, "pierce")
        with tempfile.TemporaryDirectory() as tmp:
            clean = run_js(src, [{"kind": "act", "obs": obs}], Path(tmp) / "clean")[0]
        self.assertNotEqual(clean["commands"], [{"type": "wait"}])

        def replace(key, value):
            pat = re.compile(r'("' + re.escape(key) + r'": )(\[[^\]]*\]|null)')
            nxt, n = pat.subn(lambda mo: mo.group(1) + value, src, count=1)
            self.assertEqual(n, 1, key)
            return nxt

        def bias(key, token):
            body = re.search(r'"' + re.escape(key) + r'": \[([^\]]*)\]', src)
            width = len(body.group(1).split(","))
            return replace(key, "[" + ",".join([token] * width) + "]")

        shape = re.search(r'"fc1.weight_shape": \[(\d+), ?(\d+)\]', src)
        rows, cols = shape.group(1), shape.group(2)
        poisoned = {
            "nan-fc1.bias": bias("fc1.bias", "NaN"),
            "nan-fc2.bias": bias("fc2.bias", "NaN"),
            "-inf-fc2.bias": bias("fc2.bias", "-Infinity"),
            "shape-empty": replace("fc1.weight_shape", "[]"),
            "shape-short": replace("fc1.weight_shape", f"[{rows}]"),
            "shape-zero": replace("fc1.weight_shape", "[0,0]"),
            "shape-swapped": replace("fc1.weight_shape", f"[{cols},{rows}]"),
            "shape-one": replace("fc1.weight_shape", "[1,1]"),
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, module in poisoned.items():
                got = run_js(module, [{"kind": "act", "obs": obs}], root / name)[0]
                self.assertEqual(got["commands"], [{"type": "wait"}], name)
                self.assertNotIn("loadout", got, name)
                self.assertEqual(got.get("speech"), [], name)


class FrozenTests(unittest.TestCase):
    def test_frozen_files_are_the_tipped_blobs(self):
        root = Path(__file__).resolve().parents[1] / "frozen"
        expected = {
            "v5.js": "20c1914c63ead5647cc2fddb1b4077055036f2e8e5d3aec9ee81e45dee365257",
            "v6.js": "5ad16ec5f35e1f5b61c7f4b2c0a9cfe0a6644ccb8a6f02c9e4266d9b96728e0d",
        }
        for name, digest in expected.items():
            data = (root / name).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
            self.assertIn(b"const LOADOUT = 'shield';", data)

    def test_v5_and_v6_act_on_a_sim_observation(self):
        pool = FrozenPool()
        try:
            match = Match(seed=1, map_name="iron", max_ticks=5)
            match.begin()
            for bot, loadout in ((10, "shield"), (11, "shield")):
                obs = match.observation(0, consume=False)
                obs["first"] = True
                first = pool.act(bot, obs)
                self.assertTrue(first.get("commands"))
                self.assertLessEqual(len(first["commands"]), 16)
                self.assertEqual(first.get("loadout"), loadout)
                obs["first"] = False
                second = pool.act(bot, obs)
                self.assertTrue(second.get("commands"))
                self.assertNotIn("loadout", second)
                for cmd in first["commands"] + second["commands"]:
                    self.assertIn(cmd["type"], ("go", "turn", "aim", "fire", "skill", "bomb", "wait"))
                    if cmd["type"] == "aim":
                        self.assertIn(cmd["dir"], range(8))
        finally:
            pool.close()


def math_ok(value: float) -> bool:
    return value == value and abs(value) != float("inf")


def _rich_obs() -> dict:
    return {
        "tick": 210,
        "size": 21,
        "center": [10.5, 10.5],
        "map": load_map("iron", 0),
        "me": {
            "seat": 1,
            "x": 8.5,
            "y": 6.5,
            "cell": [8, 6],
            "hull": 2,
            "turret": 5,
            "hp": 2,
            "ammo": 3,
            "fireCd": 2,
            "skillCd": 40,
            "reload": 6,
            "lives": 2,
            "moving": True,
            "skill": "cloak",
            "bombCd": 8,
            "bombActive": False,
            "shieldHp": 0,
            "pierce": True,
            "kills": 1,
            "stars": 2,
            "deaths": 1,
            "score": 9,
            "effects": {"cloak": 12, "pierce": 4, "boost": 0},
        },
        "rivals": [
            {
                "seat": 0,
                "x": 4.5,
                "y": 6.5,
                "cell": [4, 6],
                "hull": 1,
                "turret": 2,
                "hp": 3,
                "moving": False,
                "effects": {"shield": 10, "spawn_guard": 5},
            },
            {
                "seat": 3,
                "x": 12.5,
                "y": 9.5,
                "cell": [12, 9],
                "hull": 0,
                "turret": 0,
                "hp": 1,
                "moving": True,
                "effects": {},
            },
        ],
        "pickups": [
            {"kind": "star", "x": 10.5, "y": 10.5},
            ["repair", 3.5, 3.5],
            {"kind": "ammo", "x": 14.5, "y": 7.5},
        ],
        "shells": [
            {"x": 9.5, "y": 6.5, "dir": 2, "owner": 0},
            [7.5, 8.5, 4, 1],
        ],
        "bombs": [
            {"x": 11.5, "y": 8.5, "fuse": 7, "owner": 2},
            [5.5, 5.5, 3, 3],
        ],
        "board": [
            {"seat": 0, "score": 6, "lives": 3, "alive": True},
            [1, 9, 2, 1],
            {"seat": 2, "score": 4, "lives": 2, "alive": False},
            [3, 8, 3, 1],
        ],
        "events": [
            {"type": "hit_taken", "a": 1, "b": 0},
            ["pickup", "star", 0],
            ["kill", 2, 0],
        ],
    }


class TrainScheduleTests(unittest.TestCase):
    def test_full_default_is_1000_and_smoke_stays_2x100(self):
        full = parse_args(["--full"])
        apply_defaults(full)
        self.assertFalse(full.smoke)
        self.assertEqual(full.rounds, 1000)
        self.assertEqual(full.ticks, 1200)
        self.assertEqual(full.patience, 50)
        self.assertEqual(full.eval_every, 5)
        self.assertEqual(full.eval_rounds, 3)
        self.assertEqual(full.scripted_tables, 3)
        self.assertEqual(full.hidden, 256)
        self.assertEqual(full.lr, 3e-4)
        self.assertEqual(full.lr_end, 3e-5)
        self.assertEqual(full.warmup, 5)
        self.assertEqual(full.entropy, 0.01)
        self.assertEqual(full.entropy_end, 0.001)
        self.assertEqual(full.sample_every, 20)
        self.assertIsNone(full.log)
        stamped = resolve_train_log(full)
        self.assertEqual(stamped.parent, Path(full.out) / "logs")
        self.assertTrue(stamped.name.startswith("train_"))
        self.assertTrue(stamped.name.endswith("Z.txt"))
        custom = parse_args(["--full", "--log", "/tmp/v8-train.txt"])
        apply_defaults(custom)
        self.assertEqual(resolve_train_log(custom), Path("/tmp/v8-train.txt"))
        narrow = parse_args(["--full", "--hidden", "128"])
        apply_defaults(narrow)
        self.assertEqual(narrow.hidden, 128)
        self.assertIsNone(full.frozen_place_ceiling)
        plans = scripted_plans(full)
        self.assertEqual(len(plans), 3)
        self.assertEqual([bots for bots, _seed in plans], [[0, 10, 11, 1], [1, 10, 11, 2], [2, 10, 11, 3]])
        smoke = parse_args(["--smoke"])
        apply_defaults(smoke)
        self.assertTrue(smoke.smoke)
        self.assertEqual(smoke.rounds, 2)
        self.assertEqual(smoke.ticks, 100)
        self.assertEqual(smoke.eval_every, 5)
        self.assertEqual(smoke.scripted_tables, 1)
        self.assertEqual(scripted_plans(smoke), [([0, 10, 11, 4], smoke.seed + 5000)])
        wide = parse_args(["--full", "--scripted-tables", "10"])
        apply_defaults(wide)
        self.assertEqual(wide.scripted_tables, 10)
        self.assertEqual(scripted_plans(wide)[9][0], [9, 10, 11, 0])

    def test_leaderboard_lists_seats_and_marks_skipped_nets(self):
        stats = [
            {
                "bots": [0, 10, 4, 11],
                "places": [1, 0, 3, 2],
                "scores": [6, 8, 4, 6],
                "loadouts": ["shield", "shield", "cloak", "shield"],
                "seats": [
                    {
                        "bot": 0,
                        "loadout": "shield",
                        "place": 2,
                        "score": 6,
                        "kills": 0,
                        "stars": 0,
                        "lives": 3,
                        "deaths": 0,
                        "suicides": 0,
                    },
                    {
                        "bot": 10,
                        "loadout": "shield",
                        "place": 1,
                        "score": 8,
                        "kills": 0,
                        "stars": 1,
                        "lives": 3,
                        "deaths": 0,
                        "suicides": 0,
                    },
                    {
                        "bot": 4,
                        "loadout": "cloak",
                        "place": 4,
                        "score": 4,
                        "kills": 0,
                        "stars": 2,
                        "lives": 0,
                        "deaths": 3,
                        "suicides": 3,
                    },
                    {
                        "bot": 11,
                        "loadout": "shield",
                        "place": 3,
                        "score": 6,
                        "kills": 0,
                        "stars": 0,
                        "lives": 3,
                        "deaths": 0,
                        "suicides": 0,
                    },
                ],
            }
        ]
        losses = [{"loss": 1.234, "n": 10}] + [{"skipped": 1}] * 9
        text = render_leaderboard(stats, losses)
        self.assertIn("0/shield P2 6 (k0 s0 L3 d0)", text)
        self.assertIn("10/shield P1 8 (k0 s1 L3 d0)", text)
        self.assertIn("4/cloak P4 4 (k0 s2 L0 d3)", text)
        self.assertIn("11/shield P3 6 (k0 s0 L3 d0)", text)
        self.assertIn("m1 tally  kills=0 deaths=3 suicides=3", text)
        self.assertNotIn("FLAG", text)
        self.assertIn("0:1.234", text)
        self.assertIn("1:skip", text)
        self.assertIn("9:skip", text)
        wiped = {
            "bots": [1, 4, 8, 3],
            "places": [0, 2, 1, 3],
            "scores": [6, 0, 6, 0],
            "loadouts": ["boost", "pierce", "pierce", "cloak"],
            "seats": [
                {"bot": 1, "loadout": "boost", "place": 1, "score": 6, "kills": 0, "stars": 0, "lives": 3, "deaths": 0, "suicides": 0},
                {"bot": 4, "loadout": "pierce", "place": 3, "score": 0, "kills": 0, "stars": 0, "lives": 0, "deaths": 3, "suicides": 0},
                {"bot": 8, "loadout": "pierce", "place": 2, "score": 6, "kills": 0, "stars": 0, "lives": 3, "deaths": 0, "suicides": 0},
                {"bot": 3, "loadout": "cloak", "place": 4, "score": 0, "kills": 0, "stars": 0, "lives": 0, "deaths": 3, "suicides": 0},
            ],
        }
        flagged = render_leaderboard([wiped], losses)
        self.assertIn("1/boost P1 6 (k0 s0 L3 d0)", flagged)
        self.assertIn("4/pierce P3 0 (k0 s0 L0 d3)", flagged)
        self.assertIn("FLAG deaths>kills+suicides", flagged)
        self.assertTrue(metric_improved((1.0, -4.0, 3), None))
        self.assertTrue(metric_improved((1.0, -5.0, 1), (1.0, -4.0, 0)))
        self.assertFalse(metric_improved((2.0, -9.0, 0), (1.5, -4.0, 2)))

    def test_lr_cosine_and_entropy_anneal_over_the_cap(self):
        self.assertAlmostEqual(scheduled_lr(1, 2, 3e-4, 3e-5, 5), 3e-4)
        self.assertAlmostEqual(scheduled_lr(2, 2, 3e-4, 3e-5, 5), 3e-5)
        self.assertAlmostEqual(scheduled_lr(1, 1000, 3e-4, 3e-5, 5), 3e-4 / 5)
        self.assertAlmostEqual(scheduled_lr(5, 1000, 3e-4, 3e-5, 5), 3e-4)
        self.assertAlmostEqual(scheduled_lr(1000, 1000, 3e-4, 3e-5, 5), 3e-5)
        self.assertAlmostEqual(scheduled_lr(1, 1000, 3e-4, 3e-5, 0), 3e-4)
        self.assertAlmostEqual(scheduled_lr(1000, 1000, 3e-4, 3e-5, 0), 3e-5)
        self.assertGreater(scheduled_lr(500, 1000, 3e-4, 3e-5, 5), 3e-5)
        self.assertLess(scheduled_lr(500, 1000, 3e-4, 3e-5, 5), 3e-4)
        self.assertAlmostEqual(scheduled_entropy(1, 1000, 0.01, 0.001), 0.01)
        self.assertAlmostEqual(scheduled_entropy(1000, 1000, 0.01, 0.001), 0.001)
        self.assertAlmostEqual(scheduled_entropy(1, 2, 0.01, 0.001), 0.01)
        self.assertAlmostEqual(scheduled_entropy(2, 2, 0.01, 0.001), 0.001)

    def test_console_log_tees_stdout_and_stderr(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "logs" / "train.txt"
            start_train_log(path)
            try:
                print("round 1/2 start", flush=True)
                print("PARITY FAIL", file=sys.stderr, flush=True)
            finally:
                stop_train_log()
            text = path.read_text()
        self.assertIn("round 1/2 start", text)
        self.assertIn("PARITY FAIL", text)

    def test_round_sample_is_a_short_readable_dump(self):
        args = parse_args(["--full", "--sample-every", "20"])
        apply_defaults(args)
        stats = [
            {
                "bots": [4, 10, 2, 1],
                "places": [1, 0, 3, 2],
                "scores": [6, 8, 4, 6],
                "loadouts": ["boost", "shield", "pierce", "boost"],
                "match_seed": 99,
                "tick": 1200,
                "stars_truncated": True,
                "seats": [
                    {
                        "seat": 0,
                        "bot": 4,
                        "who": "net 4 free",
                        "loadout": "boost",
                        "place": 2,
                        "score": 6,
                        "kills": 0,
                        "stars": 1,
                        "lives": 3,
                        "deaths": 0,
                        "suicides": 0,
                        "hp": 2,
                        "alive": True,
                    }
                ],
                "highlights": [
                    {"tick": 50, "type": "star", "seat": 0, "bot": 4},
                    {"tick": 80, "type": "kill", "killer": 1, "victim": 2, "killer_bot": 10, "victim_bot": 2},
                    {"tick": 80, "type": "died", "seat": 2, "bot": 2, "lives": 2},
                ],
            }
        ]
        losses = [{"loss": 1.234, "n": 10}] + [{"skipped": 1}] * 9
        doc = round_sample(20, stats, losses, 3e-4, 0.0091, args)
        text = render_round_md(doc)
        self.assertIn("Round 20 / 1000", text)
        self.assertIn("4 net 4 free", text)
        self.assertIn("P2", text)
        self.assertIn("0:1.234", text)
        self.assertIn("1:skip", text)
        self.assertIn("t80 kill bot 10", text)
        self.assertIn("later star pickups omitted", text)
        self.assertIn("4/boost P2 6 (k0 s1 L3 d0)", text)
        self.assertIn("m1 tally  kills=0 deaths=0 suicides=0", text)
        self.assertEqual(doc["matches"][0]["tally"]["flag"], False)
        self.assertEqual(doc["partition"], [[4, 10, 2, 1]])
        with tempfile.TemporaryDirectory() as tmp:
            dest = write_round_sample(Path(tmp), doc)
            saved = json.loads((dest / "round.json").read_text())
            self.assertEqual(saved["seed"], args.seed)
            self.assertIn("P2", (dest / "round.md").read_text())
        match = Match(seed=1, map_name="iron", max_ticks=10)
        match.tick = 4
        match.hurt(match.tanks[0], 3, 1)
        kinds = [row["type"] for row in match.highlights]
        self.assertEqual(kinds, ["died", "kill"])
        match.hurt(match.tanks[2], 1, 1)
        self.assertEqual([row["type"] for row in match.highlights], ["died", "kill"])

    def test_patience_and_frozen_ceiling(self):
        reason, poor, _note = next_stop(10, 10, 50, None, 2.0, None)
        self.assertIsNone(reason)
        reason, poor, _note = next_stop(60, 10, 50, poor, 2.0, None)
        self.assertEqual(reason, "patience")
        reason, poor, _note = next_stop(10, 10, 50, None, 2.0, 1.0)
        self.assertIsNone(reason)
        self.assertEqual(poor, 10)
        reason, poor, note = next_stop(60, 60, 50, poor, 2.4, 1.0)
        self.assertEqual(reason, "frozen_place")
        self.assertIn("worse than ceiling", note)
        reason, poor, _note = next_stop(70, 70, 50, poor, 0.5, 1.0)
        self.assertIsNone(reason)
        self.assertIsNone(poor)
        reason, poor, note = next_stop(20, 20, 50, 10, None, 1.0)
        self.assertIsNone(reason)
        self.assertEqual(poor, 10)
        self.assertIn("unavailable", note)
        reason, _poor, _note = next_stop(60, 10, 50, 10, 2.0, 1.0)
        self.assertEqual(reason, "patience+frozen_place")

    def test_checkpoint_roundtrip(self):
        torch.manual_seed(0)
        nets = [DecisionNet(4, 4) for _ in range(10)]
        mutated = [DecisionNet(4, 4) for _ in range(10)]
        report = {
            str(i): {"mean_place": 2.0, "mean_score": 1.0, "vs_v5_v6_mean_place": None} for i in range(10)
        }
        report["3"]["mean_place"] = 0.5
        report["3"]["mean_score"] = 9.0
        with tempfile.TemporaryDirectory() as tmp:
            snap = save_checkpoint(nets, Path(tmp), 12, report)
            self.assertTrue((snap / "net_09.pt").exists())
            meta = load_checkpoint(mutated, Path(tmp) / "checkpoints" / "best", "cpu")
        self.assertEqual(meta["round"], 12)
        self.assertEqual(meta["best_net"], 3)
        self.assertEqual(meta["mean_place"], 0.5)
        self.assertEqual(meta["mean_score"], 9.0)
        for left, right in zip(nets, mutated):
            for pa, pb in zip(left.parameters(), right.parameters()):
                self.assertTrue(torch.equal(pa, pb))


if __name__ == "__main__":
    unittest.main()
