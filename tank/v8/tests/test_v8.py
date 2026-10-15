"""Simulator, reward split, legal actions, and JS parity."""

from __future__ import annotations

import copy
import hashlib
import json
import math
import random
import sys
import re
import tempfile
import unittest
from pathlib import Path

import torch

from tank.v8.actions import commands_from_heads, fallback_act, masks, sanitize_commands
from tank.v8.arena import SPAWN_CELLS, generate_arena, load_map, rotate90, symmetric
from tank.v8.calibrate import reward_report, taken_out_anchors
from tank.v8.constants import (
    CELL_UNITS,
    LIVES,
    LOADOUTS,
    MAP_SIZE,
    MAX_AMMO,
    MAX_HP,
    PLACE_DEFAULT,
    PLACE_JACKY,
    REWARD_WINDOW,
    SCORE_KILL,
    SCORE_LIFE,
    SCORE_STAR,
    STAR_CELLS,
    TILES,
)
from tank.v8.export_js import render_module
from tank.v8.features import encode_obs, feature_dim, feature_names
from tank.v8.model import DecisionNet, weights_sha256
from tank.v8.parity import check_features, check_forward, run_js
from tank.v8.reward import place_bonus, taken_out_penalty, uses_dense, uses_taken_out, window_dense
from tank.v8.sim import CELL_UNITS as SIM_CELL, Match, Pickup, Shell, official_score
from tank.v8.train import (
    TR,
    FrozenPool,
    apply_defaults,
    forced_order,
    format_ppo_diag,
    gae,
    load_checkpoint,
    loadout_advantages,
    mc_returns,
    metric_improved,
    next_stop,
    parse_args,
    play_round,
    ppo_update,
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

    def test_arena_is_21_with_the_rules_charset_spawns_and_stars(self):
        self.assertEqual(MAP_SIZE, 21)
        self.assertEqual(TILES, (".", "g", "w", "s", "b", "m"))
        self.assertEqual(LIVES, 3)
        self.assertEqual(MAX_HP, 3)
        self.assertEqual((SCORE_LIFE, SCORE_KILL, SCORE_STAR), (2, 3, 2))
        center = MAP_SIZE // 2
        ring = {(center, center), (center, center - 3), (center + 3, center), (center, center + 3), (center - 3, center)}
        self.assertEqual(set(STAR_CELLS), ring)
        spawned = []
        x, y = 2, 2
        for _ in range(4):
            spawned.append((x, y))
            x, y = rotate90(x, y, MAP_SIZE)
        self.assertEqual(set(SPAWN_CELLS), set(spawned))
        match = Match(seed=20261015, map_name="arena")
        self.assertEqual(match.size, 21)
        obs = match.observation(0, consume=False)
        self.assertEqual(obs["size"], 21)
        self.assertEqual(obs["center"], [10.5, 10.5])
        self.assertEqual(len(obs["map"]), 21)
        for rows in (load_map("iron", 0), generate_arena(0), generate_arena(1), generate_arena(20261015), obs["map"]):
            self.assertEqual(len(rows), 21)
            for row in rows:
                self.assertEqual(len(row), 21)
                self.assertTrue(set(row) <= set(TILES))
            self.assertTrue(all(row[0] == "s" and row[-1] == "s" for row in rows))
            self.assertTrue(set(rows[0]) == {"s"} and set(rows[-1]) == {"s"})
            for x, y in list(SPAWN_CELLS) + list(STAR_CELLS):
                self.assertIn(rows[y][x], (".", "g"))
        for seat, tank in enumerate(match.tanks):
            self.assertEqual(tank.lives, LIVES)
            self.assertEqual(tank.hp, MAX_HP)
            self.assertEqual(tank.score(), 6)
            self.assertEqual(tank.cell, SPAWN_CELLS[(seat + 2) % 4])

    def test_score_counts_a_life_a_kill_and_a_star(self):
        self.assertEqual(official_score(0, 0, 3), 6)
        match = Match(seed=0, map_name="iron", max_ticks=5)
        victim = match.tanks[1]
        killer = match.tanks[0]
        match.begin()
        match.hurt(victim, 1, killer.seat)
        self.assertEqual(victim.hp, 2)
        self.assertEqual(victim.lives, 3)
        self.assertEqual(killer.kills, 0)
        match.hurt(victim, 1, killer.seat)
        self.assertEqual(victim.hp, 1)
        self.assertEqual(killer.kills, 0)
        match.hurt(victim, 1, killer.seat)
        self.assertEqual(victim.lives, 2)
        self.assertEqual(victim.deaths, 1)
        self.assertEqual(killer.kills, 1)
        self.assertEqual(victim.score(), 4)
        self.assertEqual(killer.score(), 9)
        _rewards, done = match.finish({})
        self.assertFalse(done)

    def test_match_ends_when_one_seat_still_has_lives(self):
        match = Match(seed=0, map_name="iron", max_ticks=80, reward_mode="default")
        for _ in range(10):
            _step(match)
        for seat in (1, 2, 3):
            tank = match.tanks[seat]
            tank.lives = 1
            tank.hp = 1
        match.begin()
        for seat in (1, 2, 3):
            match.hurt(match.tanks[seat], 1, 0)
        rewards, done = match.finish({})
        self.assertTrue(done)
        self.assertEqual(match.tick, 11)
        self.assertEqual(match.seats_with_lives(), 1)
        self.assertEqual(match.tanks[0].kills, 3)
        self.assertEqual(match.tanks[0].lives, 3)
        self.assertEqual(match.tanks[0].score(), 15)
        self.assertEqual([t.lives for t in match.tanks[1:]], [0, 0, 0])
        self.assertAlmostEqual(rewards[0], 59.0)
        self.assertEqual(match.places()[0], 0)
        frozen = match.tick
        self.assertEqual(match.begin(), [])
        self.assertEqual(match.tick, frozen)
        again, still = match.finish({})
        self.assertTrue(still)
        self.assertEqual(again, [0.0, 0.0, 0.0, 0.0])

        two = Match(seed=0, map_name="iron", max_ticks=30, reward_mode="place_only")
        for _ in range(3):
            _step(two)
        for seat in (2, 3):
            two.tanks[seat].lives = 1
            two.tanks[seat].hp = 1
        two.begin()
        two.hurt(two.tanks[2], 1, 0)
        two.hurt(two.tanks[3], 1, 0)
        _rewards, done = two.finish({})
        self.assertFalse(done)
        self.assertEqual(two.seats_with_lives(), 2)
        tick = two.tick
        _step(two)
        self.assertEqual(two.tick, tick + 1)

        wiped = Match(seed=0, map_name="iron", max_ticks=40, reward_mode="place_only")
        for tank in wiped.tanks:
            tank.lives = 1
            tank.hp = 1
        wiped.begin()
        for tank in wiped.tanks:
            wiped.hurt(tank, 1, None)
        rewards, done = wiped.finish({})
        self.assertTrue(done)
        self.assertEqual(wiped.seats_with_lives(), 0)
        self.assertEqual(wiped.places(), [0, 1, 2, 3])
        self.assertEqual(rewards, [50.0, 0.0, -40.0, -60.0])

        capped = Match(seed=0, map_name="iron", max_ticks=4, reward_mode="place_only")
        done = False
        last = None
        while not done:
            capped.begin()
            last, done = capped.finish({})
        self.assertEqual(capped.tick, 4)
        self.assertEqual(last, [50.0, 0.0, -40.0, -60.0])

    def test_water_blocks_hulls_not_shots_and_pierce_crosses_brick(self):
        match = Match(seed=0, map_name="iron", max_ticks=8)
        shooter = match.tanks[2]
        rival = match.tanks[0]
        rival.ux = 4 * CELL_UNITS + CELL_UNITS // 2
        rival.uy = 2 * CELL_UNITS + CELL_UNITS // 2
        match.tiles[2][3] = "w"
        self.assertFalse(match.solid(3, 2))
        self.assertFalse(match.enterable(3, 2))
        self.assertTrue(match.los(shooter.cell, rival.cell))
        shooter.turret = 2
        _step(match, {2: [{"type": "fire"}]})
        self.assertTrue(any(shell.alive and shell.ux // CELL_UNITS == 3 and shell.uy // CELL_UNITS == 2 for shell in match.shells))
        self.assertEqual(rival.hp, MAX_HP)
        _step(match)
        self.assertEqual(rival.hp, MAX_HP - 1)
        match.tiles[2][3] = "s"
        self.assertFalse(match.los((2, 2), (4, 2)))

        brick = Match(seed=0, map_name="iron", max_ticks=8, loadouts=["pierce"] * 4)
        shooter = brick.tanks[2]
        shooter.pierce = 30
        shooter.turret = 2
        brick.tiles[2][3] = "b"
        brick.hp_grid[2][3] = 2
        rival = brick.tanks[0]
        rival.ux = 4 * CELL_UNITS + CELL_UNITS // 2
        rival.uy = 2 * CELL_UNITS + CELL_UNITS // 2
        _step(brick, {2: [{"type": "fire"}]})
        self.assertEqual(rival.hp, MAX_HP - 1)
        self.assertEqual(brick.tiles[2][3], "b")
        self.assertEqual(brick.hp_grid[2][3], 1)
        brick.shells.clear()
        shooter.pierce = 0
        shooter.ammo = MAX_AMMO
        shooter.fire_cd = 0
        rival.hp = MAX_HP
        brick.tiles[2][3] = "b"
        brick.hp_grid[2][3] = 2
        _step(brick, {2: [{"type": "fire"}]})
        self.assertEqual(rival.hp, MAX_HP)
        self.assertEqual(brick.hp_grid[2][3], 1)
        self.assertFalse(any(shell.alive for shell in brick.shells))
        shooter.pierce = 30
        shooter.ammo = MAX_AMMO
        shooter.fire_cd = 0
        brick.tiles[2][3] = "s"
        rival.hp = MAX_HP
        _step(brick, {2: [{"type": "fire"}]})
        self.assertEqual(rival.hp, MAX_HP)
        self.assertFalse(any(shell.alive for shell in brick.shells))

    def test_cloak_hides_past_one_cell_and_each_loadout_buffs(self):
        match = Match(seed=0, map_name="iron", max_ticks=8, loadouts=list(LOADOUTS))
        viewer = match.tanks[2]
        target = match.tanks[0]
        target.ux = 4 * CELL_UNITS + CELL_UNITS // 2
        target.uy = 2 * CELL_UNITS + CELL_UNITS // 2
        target.cloak = 10
        self.assertFalse(match.can_see(viewer, target))
        target.ux = 3 * CELL_UNITS + CELL_UNITS // 2
        self.assertTrue(match.can_see(viewer, target))
        target.ux = 4 * CELL_UNITS + CELL_UNITS // 2
        viewer.turret = 2
        viewer.cloak = 10
        _step(match, {2: [{"type": "fire"}]})
        self.assertEqual(viewer.cloak, 0)

        buffs = Match(seed=1, map_name="iron", max_ticks=6, loadouts=list(LOADOUTS))
        _step(buffs, {seat: [{"type": "skill"}] for seat in range(4)})
        buffs.begin()
        effects = [buffs.observation(seat)["me"]["effects"] for seat in range(4)]
        self.assertEqual(effects[0]["shield"], 29)
        self.assertEqual(buffs.tanks[0].shield_hp, 2)
        self.assertEqual(effects[1]["boost"], 29)
        self.assertEqual(effects[2]["pierce"], 29)
        self.assertEqual(effects[3]["cloak"], 29)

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
            rewards, done = match.finish({})
            for i, value in enumerate(rewards):
                totals[i] += value
            if done:
                break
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
        while match.tick < 50 and not match.finished:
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
        self.assertEqual(tank.score(), 8)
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
        self.assertEqual(1 + 4 + 25 + 3 * 13 + 8 * 6 + 6 * 7 + 4 * 4 + 5 * 5 * 6 + 4 * 4 + 7, 348)
        self.assertEqual(feature_dim(), 348)
        self.assertEqual(len(feature_names()), 348)
        self.assertEqual([name for name in feature_names() if name.startswith("tile_0_0_")], [f"tile_0_0_{ch}" for ch in TILES])
        match = Match(seed=1, map_name="iron", max_ticks=5)
        match.begin()
        obs = match.observation(2)
        encoded = encode_obs(obs)
        self.assertEqual(len(encoded), len(feature_names()))
        self.assertTrue(all(math_ok(v) for v in encoded))
        cell = obs["me"]["cell"]
        here = obs["map"][cell[1]][cell[0]]
        self.assertEqual(_tile_hot(encoded, 0, 0), _one_hot(here))
        edge = copy.deepcopy(obs)
        edge["me"]["cell"] = [0, 0]
        edge["me"]["x"] = 0.5
        edge["me"]["y"] = 0.5
        outside = encode_obs(edge)
        self.assertEqual(_tile_hot(outside, -1, 0), _one_hot("s"))
        odd = copy.deepcopy(obs)
        rows = [list(row) for row in odd["map"]]
        rows[cell[1]][cell[0]] = "x"
        odd["map"] = ["".join(row) for row in rows]
        self.assertEqual(_tile_hot(encode_obs(odd), 0, 0), _one_hot("s"))

    def test_js_feature_and_forward_parity(self):
        match = Match(seed=4, map_name="iron", max_ticks=20, loadouts=list(LOADOUTS))
        _step(match, {0: [{"type": "skill"}], 1: [{"type": "bomb"}]})
        _step(match, {2: [{"type": "fire"}]})
        obs_list = []
        match.begin()
        for seat in range(4):
            obs_list.append(match.observation(seat))
        obs_list.append(_rich_obs())
        odd = copy.deepcopy(obs_list[0])
        cell = odd["me"]["cell"]
        rows = [list(row) for row in odd["map"]]
        rows[cell[1]][cell[0]] = "x"
        odd["map"] = ["".join(row) for row in rows]
        obs_list.append(odd)
        edge = copy.deepcopy(obs_list[0])
        edge["me"]["cell"] = [0, 0]
        edge["me"]["x"] = 0.5
        edge["me"]["y"] = 0.5
        obs_list.append(edge)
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


def _one_hot(ch: str) -> list[float]:
    idx = TILES.index(ch) if ch in TILES else TILES.index("s")
    return [1.0 if i == idx else 0.0 for i in range(len(TILES))]


def _tile_hot(encoded: list[float], dx: int, dy: int) -> list[float]:
    names = feature_names()
    return [encoded[names.index(f"tile_{dx}_{dy}_{ch}")] for ch in TILES]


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


def _tr(reward: float, value: float = 0.0, done: bool = False) -> TR:
    return TR(
        feat=[0.0] * feature_dim(),
        mask_move=[1, 1, 1, 1, 1],
        mask_aim=[1] * 8,
        mask_fire=[1, 1],
        mask_util=[1, 1, 1],
        move=0,
        aim=0,
        fire=0,
        util=0,
        logp=0.0,
        value=value,
        reward=reward,
        gamma_next=0.999,
        done=done,
    )


class ReviewOpusTests(unittest.TestCase):
    def test_new_defaults(self):
        full = parse_args(["--full"])
        apply_defaults(full)
        self.assertEqual(full.value_scale, 50.0)
        self.assertEqual(full.min_rounds, 200)
        self.assertEqual(full.minibatches, 2)
        self.assertEqual(full.target_kl, 0.02)
        with self.assertRaises(SystemExit):
            bad = parse_args(["--full", "--value-scale", "0"])
            apply_defaults(bad)

    def test_value_scale_divides_rewards_only(self):
        trs = [_tr(2.0), _tr(-1.5), _tr(50.0, done=True)]
        adv1, ret1 = gae(trs, 0.95, 1.0)
        adv50, ret50 = gae(trs, 0.95, 50.0)
        for a, b in zip(adv1, adv50):
            self.assertAlmostEqual(a / 50.0, b, places=12)
        for a, b in zip(ret1, ret50):
            self.assertAlmostEqual(a / 50.0, b, places=12)
        self.assertEqual([t.reward for t in trs], [2.0, -1.5, 50.0])

    def test_min_rounds_blocks_early_stop(self):
        reason, poor, _note = next_stop(60, 10, 50, None, 2.0, 1.0, 200)
        self.assertIsNone(reason)
        self.assertEqual(poor, 60)
        reason, _poor, _note = next_stop(195, 10, 50, poor, 2.0, 1.0, 200)
        self.assertIsNone(reason)
        reason, _poor, _note = next_stop(200, 10, 50, poor, 2.0, 1.0, 200)
        self.assertEqual(reason, "patience+frozen_place")
        reason, _poor, _note = next_stop(200, 10, 50, None, 2.0, None, 200)
        self.assertEqual(reason, "patience")
        reason, _poor, _note = next_stop(60, 10, 50, None, 2.0, None, 0)
        self.assertEqual(reason, "patience")

    def test_nonfinite_ppo_step_is_dropped(self):
        torch.manual_seed(0)
        net = DecisionNet(feature_dim(), 16)
        opt = torch.optim.Adam(net.parameters(), lr=1e-3)
        before = [p.detach().clone() for p in net.parameters()]
        args = parse_args(["--full"])
        apply_defaults(args)
        info = ppo_update(net, opt, [_tr(float("nan")), _tr(1.0, done=True)], args, "cpu", entropy=0.01)
        self.assertTrue(info.get("skipped"))
        self.assertEqual(info["nonfinite"], args.epochs)
        for pa, pb in zip(before, net.parameters()):
            self.assertTrue(torch.equal(pa, pb))
        ok = ppo_update(net, opt, [_tr(1.0), _tr(-1.0), _tr(2.0, done=True)], args, "cpu", entropy=0.01)
        self.assertEqual(ok["nonfinite"], 0)
        for key in ("loss", "kl", "clipfrac", "ev", "v_loss", "gnorm", "entropy"):
            self.assertTrue(math.isfinite(ok[key]), key)
        line = format_ppo_diag([ok, {"skipped": 1}])
        self.assertIn("kl=", line)
        self.assertIn("nonfinite=0", line)

    def test_loadout_advantage_is_match_return_minus_pre_choice_value(self):
        first = _tr(1.0)
        first.loadout_feat = [0.0] * feature_dim()
        first.loadout_index = 2
        first.loadout_logp = math.log(0.25)
        first.loadout_value = 0.5
        first.value = 9.0
        trs = [first, _tr(-2.0), _tr(50.0, done=True)]
        g = mc_returns(trs, 50.0)
        expected0 = (1.0 + 0.999 * (-2.0 + 0.999 * 50.0)) / 50.0
        self.assertAlmostEqual(g[0], expected0, places=12)
        self.assertAlmostEqual(g[2], 1.0, places=12)
        adv = loadout_advantages(trs, 50.0)
        self.assertEqual(list(adv), [0])
        self.assertAlmostEqual(adv[0], expected0 - 0.5, places=12)
        # V(s0) = 9 is not the baseline.
        self.assertNotAlmostEqual(adv[0], expected0 - 9.0)
        torch.manual_seed(0)
        net = DecisionNet(feature_dim(), 16)
        opt = torch.optim.Adam(net.parameters(), lr=1e-3)
        args = parse_args(["--full"])
        apply_defaults(args)
        info = ppo_update(net, opt, trs, args, "cpu", entropy=0.01)
        self.assertEqual(info["nonfinite"], 0)
        self.assertGreater(info["steps"], 0)

    def test_scripted_table_alone_matches_forced_partition(self):
        args = parse_args(["--full", "--ticks", "40", "--skip-frozen"])
        apply_defaults(args)
        torch.manual_seed(1)
        nets = [DecisionNet(feature_dim(), 16) for _ in range(10)]
        bots, seed = scripted_plans(args)[1]
        rest = [b for b in range(12) if b not in bots]
        random.Random(3).shuffle(rest)
        _t, old = play_round(nets, None, forced_order(bots + rest, seed), args, "cpu", greedy=True)
        _t, new = play_round(nets, None, random.Random(seed), args, "cpu", greedy=True, groups=[list(bots)])
        self.assertEqual(len(new), 1)
        self.assertEqual(old[0]["bots"], new[0]["bots"])
        self.assertEqual(old[0]["match_seed"], new[0]["match_seed"])
        self.assertEqual(old[0]["places"], new[0]["places"])
        self.assertEqual(old[0]["scores"], new[0]["scores"])
        self.assertEqual(old[0]["seats"], new[0]["seats"])


if __name__ == "__main__":
    unittest.main()
