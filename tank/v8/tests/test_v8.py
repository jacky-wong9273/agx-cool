"""Simulator, reward split, legal actions, and JS parity."""

from __future__ import annotations

import contextlib
import copy
import hashlib
import io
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
    BOOST_TIME,
    CELL_UNITS,
    CLOAK_TIME,
    HEAD4,
    FORFEIT_RESPAWN_TICKS,
    LIVES,
    BOT_EDGE,
    BOT_HUNTER,
    BOT_V5,
    BOT_V6,
    LOADOUTS,
    MAP_SIZE,
    N_NETS,
    SEAT_SKILLS,
    MAX_AMMO,
    MAX_BOUNCES,
    MAX_HP,
    PASSABLE,
    PATH_EDGE_CHEBYSHEV,
    PATH_FAR,
    PATH_MID_CELL,
    PATH_MID_HALF,
    PIERCE_TIME,
    PLACE_DEFAULT,
    PLACE_JACKY,
    PLACE_RANK,
    REWARD_WINDOW,
    SCORE_KILL,
    SCORE_LIFE,
    SCORE_STAR,
    SHELL_RANGE,
    STAR_CELLS,
    STAGE_B_SITES,
    TILES,
    ABILITY_HORIZON,
    ABILITY_SUCCESS,
    ABILITY_WASTE,
    IDLE_NO_STAR,
    IDLE_STAR_PRESENT,
    PLACE_SPAN,
    PLACE_STEP,
    USELESS_MOVE_WALL,
    USELESS_SELF_BOMB,
    USELESS_WALL_FIRE,
    V88_LATE_START,
    V88_REAL_ROUNDS,
    V88_REAL_START,
    V88_ROUNDS,
    V88_WARM_ROUNDS,
    V88_WARM_STEP,
    V89_ABILITY_IDLE_COEF,
    V89_ABILITY_IDLE_TAU,
    V89_ACTIVE_HIT,
    V89_ACTIVE_KILL,
    V89_ACTIVE_STAR,
    V89_LIFE_LOSS,
    V89_PATH_CLOSER,
    V89_PATH_FARTHER,
    V89_PATH_WAVE_CAP,
    V89_MOVE_STAR,
    V89_RANK_TABLE,
    V89_REPAIR_BASE,
    V89_RICOCHET,
    V89_ROUNDS,
    V89_SHOOT_BREAK,
    V89_SHOOT_HIT,
    V89_SHOOT_KILL,
    V89_UNSEEN_CANCEL,
    V89_UNSEEN_ENTER,
    V89_WAVE,
    V810_EVAL_NETS,
    V810_LATE_ROUNDS,
    V810_LATE_START,
    V810_N_NETS,
    V810_NETS_ROUNDS,
    V810_NETS_START,
    V810_PATH_CLOSER_WARM,
    V810_PATH_FARTHER_WARM,
    V810_POOL,
    V810_REWARM_EVERY,
    V810_ROUNDS,
    V811_ROUNDS,
    V812_ROUNDS,
    V810_V5,
    V810_V6,
    V810_WARM_LR,
    V810_WARM_LR_END,
    V810_WARM_ROUNDS,
    SAMPLE_EARLY_EVERY,
    SAMPLE_EARLY_ROUNDS,
    SAMPLE_LATE_EVERY,
    WASTED_SHOT,
)
from tank.v8.export_js import render_module
from tank.v8.features import encode_obs, feature_dim, feature_names, feature_ranges, split_input_ranges
from tank.v8.model import (
    POLICY_HEAD_STD,
    POLICY_HEADS,
    VALUE_HEAD_STD,
    DecisionNet,
    SplitNet,
    export_state,
    hidden_text,
    init_std,
    load_state,
    param_count,
    split_param_counts,
    weights_sha256,
)
from tank.v8.parity import check_features, check_forward, kit_view, run_js
from tank.v8.reward import (
    forfeit_penalty,
    official_rules,
    place_bonus,
    points_place_bonus,
    shared_place_bonus,
    stops_clock,
    taken_out_penalty,
    uses_dense,
    uses_forfeit,
    uses_shaping,
    shaping_budget_fits,
    shaping_budget_typical,
    uses_taken_out,
    ability_idle_penalty,
    dense_rank_bonus,
    life_loss_penalty,
    path_farther_scale,
    path_shaping,
    path_wave_pay,
    v89_role_rewards,
    repair_pickup_bonus,
    window_center,
    window_dense,
    window_idle,
)
from tank.v8.sim import (
    CELL_UNITS as SIM_CELL,
    PART_TERMS,
    REWARD_TERMS,
    Match,
    Pickup,
    Shell,
    official_score,
    path_field,
    rollout,
)
from tank.v8.train import (
    TR,
    FrozenPool,
    apply_defaults,
    apply_net_bomb_mask,
    format_seat_rewards,
    league_rate,
    mixed_partition,
    next_forfeit_rate,
    partition,
    pick_seating,
    load_stage_final,
    round_settings,
    save_stage_final,
    staged_value,
    training_groups,
    format_ppo_diag,
    gae,
    load_checkpoint,
    loadout_advantages,
    mc_returns,
    checkpoint_score,
    metric_improved,
    parse_args,
    play_round,
    ppo_update,
    render_leaderboard,
    render_round_md,
    resolve_train_log,
    reward_term_means,
    round_sample,
    sample_due,
    save_checkpoint,
    save_last,
    summarize_eval,
    start_train_log,
    stop_train_log,
    scheduled_entropy,
    scheduled_lr,
    scripted_plans,
    skill_tables,
    SEAT_REWARD_COLUMNS,
    V85,
    V86,
    V88_EARLY,
    V88_LATE,
    V89_EARLY,
    V89_LATE,
    V810_EARLY,
    V810_LATE,
    apply_skill_once_mask,
    true_copy_nets,
    v88_blocks,
    v88_eval_due,
    v88_round_settings,
    v88_seating,
    v89_blocks,
    v89_eval_due,
    v89_round_settings,
    v810_blocks,
    v810_eval_due,
    v810_late_cycle,
    v810_path_dial,
    v810_round_settings,
    v810_seating,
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
        self.assertEqual(window_dense(1, 0, 0), 2)
        self.assertEqual(window_dense(1, 0, 0, star_coef=8), 8)
        self.assertEqual(list(window_dense.__code__.co_varnames[:3]), ["delta_stars", "delta_kills", "hp_lost"])
        self.assertEqual(window_center(16, 15, 0.5), 0.5)
        self.assertEqual(window_center(8, 16, 0.5), -4.0)
        self.assertEqual(window_center(16, 8, 0.0), 0.0)

    def test_place_tables(self):
        for index, value in enumerate(PLACE_DEFAULT):
            self.assertEqual(place_bonus(index, "default"), value)
            self.assertEqual(place_bonus(index, "locked"), value)
            self.assertEqual(place_bonus(index, "place_only"), value)
        for index, value in enumerate(PLACE_JACKY):
            self.assertEqual(place_bonus(index, "place_jacky"), value)
        self.assertTrue(uses_dense("default"))
        self.assertTrue(uses_dense("locked"))
        self.assertFalse(uses_dense("place_only"))
        self.assertFalse(uses_dense("place_jacky"))
        self.assertTrue(uses_taken_out("default"))
        self.assertTrue(uses_taken_out("locked"))
        self.assertFalse(uses_taken_out("place_jacky"))
        self.assertTrue(uses_shaping("default"))
        for mode in ("locked", "place_only", "place_jacky"):
            self.assertFalse(uses_shaping(mode))

    def test_locked_mode_is_the_pr39_reward(self):
        report = reward_report("locked", damage=3, max_ticks=100)
        acc = report["accounted"]
        self.assertAlmostEqual(report["totals"][0], -109.7673, places=4)
        self.assertEqual(acc["idle"], 0.0)
        self.assertEqual(acc["star_denied"], 0.0)
        # Seats 2 and 3 tie at 6 points; the seat index still decides.
        self.assertEqual(report["places"][2:], [1, 2])
        self.assertEqual([report["terms"][s]["place"] for s in (2, 3)], [0.0, -40.0])

    def test_tied_seats_share_the_place_bonus(self):
        order = [0, 1, 2, 3]
        same = [(0,)] * 4
        self.assertEqual(shared_place_bonus(order, same, "default"), [-12.5] * 4)
        pair = [(-9,), (-6,), (-6,), (-4,)]
        self.assertEqual(shared_place_bonus(order, pair, "default"), [50.0, -20.0, -20.0, -60.0])
        bottom = [(-15,), (-6,), (0,), (0,)]
        self.assertEqual(shared_place_bonus(order, bottom, "default"), [50.0, 0.0, -50.0, -50.0])
        report = reward_report("default", damage=3, max_ticks=100)
        self.assertEqual([report["terms"][s]["place"] for s in range(4)], [-60.0, 50.0, -20.0, -20.0])
        self.assertEqual(sum(report["place_rewards"]), sum(PLACE_DEFAULT))
        match = Match(seed=0, map_name="iron", max_ticks=10)
        self.assertEqual(match.places(), [0, 1, 2, 3])
        self.assertEqual(match.shared_places(), [1.5] * 4)
        match.tanks[3].stars = 1
        self.assertEqual(match.shared_places(), [2.0, 2.0, 2.0, 0.0])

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
        for mode in ("locked", "default"):
            match = Match(seed=2, map_name="iron", max_ticks=REWARD_WINDOW, reward_mode=mode)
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
            if mode == "locked":
                # PR #39: a four-way tie is broken by seat index.
                for seat, bonus in enumerate(PLACE_DEFAULT):
                    self.assertAlmostEqual(totals[seat], bonus, places=8)
            else:
                # Tie shared (−12.5 each), and every corner seat sat one full idle window.
                for seat in range(4):
                    self.assertAlmostEqual(totals[seat], -12.5 - 0.5, places=8)
                    self.assertEqual(match.terms[seat]["dense"], 0.0)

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

    def test_warmup_wave_spawns_every_star_site(self):
        match = Match(seed=3, map_name="iron", max_ticks=60, stars_per_wave=5)
        seen = None
        while match.tick < 50 and not match.finished:
            match.begin()
            if match.tick == 50:
                seen = [p for p in match.pickups if p.alive and p.kind == "star"]
                break
            match.finish({})
        self.assertEqual(len(seen), 5)
        self.assertEqual({p.cell for p in seen}, set(STAR_CELLS))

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

    def test_documented_input_groups_sum_to_encode_obs(self):
        """TRAINING.md purpose groups are contiguous and cover encode_obs."""
        text = Path(__file__).resolve().parents[3].joinpath("docs/tank/v8/TRAINING.md").read_text(encoding="utf-8")
        section = text.split("## Net inputs", 1)[1].split("\n## ", 1)[0]
        rows = []
        for line in section.splitlines():
            if not line.startswith("| ") or line.startswith("| Range") or line.startswith("| ---"):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            start_s, end_s = re.split(r"[–-]", cells[0])
            start, end = int(start_s), int(end_s)
            rows.append((start, end, cells[1]))
        self.assertGreaterEqual(len(rows), 2)
        self.assertEqual(rows[0][0], 0)
        for prev, nxt in zip(rows, rows[1:]):
            self.assertEqual(prev[1] + 1, nxt[0])
        names = feature_names()
        self.assertEqual(rows[-1][1] + 1, len(names))
        families = {
            "Clock": ("tick",),
            "Loadout": ("loadout_",),
            "Own": ("me_", "center_"),
            "Rivals": ("rival",),
            "Pickups": ("pick",),
            "Shells": ("shell",),
            "Bombs": ("bomb",),
            "Map": ("tile_",),
            "Scoreboard": ("board",),
            "Events": ("ev_",),
        }
        for start, end, purpose in rows:
            key = next(name for name in families if purpose.startswith(name))
            prefixes = families[key]
            self.assertTrue(all(names[i].startswith(prefixes) for i in range(start, end + 1)))
        match = Match(seed=1, map_name="iron", max_ticks=5)
        match.begin()
        encoded = encode_obs(match.observation(0))
        self.assertEqual(len(encoded), len(names))
        self.assertEqual(len(encoded), feature_dim())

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

    def test_v82_engine_keeps_the_v83_encoding_and_move_mask_in_python_and_js(self):
        """6b14f13 scaled cloak, boost, and pierce by 30 and masked a go onto a bomb or a rival's cell only."""
        names = feature_names()
        cases = []
        for reward, engine in (("default", "v8.2"), ("rank", "platform")):
            match = Match(seed=4, map_name="iron", max_ticks=20, reward_mode=reward)
            self.assertEqual(match.engine, engine)
            match.begin()
            obs = match.observation(0)
            self.assertEqual(obs.get("_engine"), "v8.2" if engine == "v8.2" else None)
            obs["me"]["effects"] = {"cloak": 15, "boost": 15, "pierce": 15}
            obs["me"]["pierce"] = False
            cx, cy = obs["me"]["cell"]
            face = next(f for f in range(4) if masks(obs)["move"][f + 1])
            dx, dy = HEAD4[face]
            bomb = copy.deepcopy(obs)
            bomb["bombs"] = [[cx + dx + 0.5, cy + dy + 0.5, 10, 1]]
            rival = copy.deepcopy(obs)
            rival["rivals"] = [
                {"seat": 1, "x": cx + 2 * dx + 0.5, "y": cy + 2 * dy + 0.5, "cell": [cx + 2 * dx, cy + 2 * dy],
                 "hull": face, "turret": 0, "hp": 3, "moving": True, "effects": {}}
            ]
            cases.append((engine, obs, bomb, rival, face))
        for engine, obs, bomb, rival, face in cases:
            feat = encode_obs(obs)
            scale = 30 if engine == "v8.2" else None
            for key, platform in (("me_cloak", CLOAK_TIME), ("me_boost", BOOST_TIME), ("me_pierce", PIERCE_TIME)):
                self.assertAlmostEqual(feat[names.index(key)], 15 / (scale or platform), msg=(engine, key))
            self.assertEqual(masks(bomb)["move"][face + 1], 0 if engine == "v8.2" else 1, engine)
            self.assertEqual(masks(rival)["move"][face + 1], 1 if engine == "v8.2" else 0, engine)
        with tempfile.TemporaryDirectory() as tmp:
            self.assertLessEqual(check_features([c[1] for c in cases] + [c[2] for c in cases], Path(tmp)), 1e-12)
            for engine, obs, bomb, rival, _face in cases:
                src = render_module(DecisionNet(feature_dim(), 4), "shield", engine=engine)
                rows = [{"kind": "masks", "obs": kit_view(o)} for o in (obs, bomb, rival)]
                got = run_js(src, rows, Path(tmp) / engine)
                for o, js in zip((obs, bomb, rival), got, strict=True):
                    self.assertEqual(js, masks(o), engine)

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
            for bot, loadout in (
                (BOT_EDGE, "pierce"),
                (BOT_HUNTER, "boost"),
                (BOT_V5, "shield"),
                (BOT_V6, "shield"),
            ):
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

    def test_edge_and_hunter_shoot_and_do_not_take_the_center_star(self):
        from tank.v8.constants import CELL_UNITS
        from tank.v8.sim import Pickup

        pool = FrozenPool()
        try:
            for bot in (BOT_EDGE, BOT_HUNTER):
                pool.reset(bot)
                match = Match(seed=1, map_name="iron", max_ticks=36, loadouts=["pierce", "shield", "shield", "shield"])
                rival = match.tanks[1]
                rival.ux = 15 * CELL_UNITS + CELL_UNITS // 2
                rival.uy = 18 * CELL_UNITS + CELL_UNITS // 2
                rival.kills = 5
                for extra in match.tanks[2:]:
                    extra.alive = False
                    extra.lives = 0
                match.pickups.append(Pickup("star", 10 * CELL_UNITS + CELL_UNITS // 2, 10 * CELL_UNITS + CELL_UNITS // 2))
                while not match.finished:
                    acting = match.begin()
                    for seat in acting:
                        if seat == 0:
                            obs = match.observation(seat)
                            out = pool.act(bot, obs)
                            if obs.get("first") and out.get("loadout"):
                                match.tanks[seat].skill = out["loadout"]
                            match.tanks[seat].queue = sanitize_commands(out.get("commands"), obs)
                        else:
                            match.observation(seat)
                            match.tanks[seat].queue = [{"type": "wait"}]
                    match.finish({})
                teacher = match.tanks[0]
                self.assertEqual(teacher.stars, 0, bot)
                self.assertLess(teacher.ammo, 4, bot)
                manhattan = abs(teacher.cell[0] - 10) + abs(teacher.cell[1] - 10)
                self.assertGreaterEqual(manhattan, 10, bot)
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
    def test_full_default_is_10000_staged_rounds(self):
        full = parse_args(["--full"])
        apply_defaults(full)
        self.assertFalse(full.smoke)
        self.assertEqual(full.rounds, V812_ROUNDS)
        # --full is v8.12a: the v812 blocks and sheet with Amendment A switched on.
        self.assertEqual(full.curriculum, "v812")
        self.assertTrue(full.v812a)
        self.assertEqual(full.reward_sheet, "v812")
        locked = parse_args(["--full", "--curriculum", "v812"])
        apply_defaults(locked)
        self.assertEqual(locked.curriculum, "v812")
        self.assertFalse(locked.v812a)
        self.assertEqual(locked.rounds, V812_ROUNDS)
        self.assertEqual((locked.eval_rounds, locked.scripted_tables, locked.pick_z), (3, 3, 0.0))
        kept_v811 = parse_args(["--full", "--curriculum", "v811"])
        apply_defaults(kept_v811)
        self.assertEqual(kept_v811.curriculum, "v811")
        self.assertEqual(kept_v811.rounds, V811_ROUNDS)
        self.assertEqual(kept_v811.reward_sheet, "v811")
        self.assertTrue(kept_v811.split_reward)
        self.assertFalse(full.ability_scale)
        self.assertFalse(full.skill_once)
        self.assertTrue(full.split_reward)
        self.assertEqual(full.wasted_shot, 0.0)
        kept = parse_args(["--full", "--curriculum", "v810"])
        apply_defaults(kept)
        self.assertEqual(kept.curriculum, "v810")
        self.assertEqual(kept.rounds, V810_ROUNDS)
        self.assertEqual(kept.reward_sheet, "v89")
        self.assertTrue(kept.split_reward)
        v88 = parse_args(["--full", "--curriculum", "v88"])
        apply_defaults(v88)
        self.assertEqual(v88.rounds, V88_ROUNDS)
        self.assertEqual(v88.curriculum, "v88")
        self.assertTrue(v88.ability_scale)
        self.assertTrue(v88.skill_once)
        self.assertFalse(v88.split_reward)
        self.assertEqual(v88.wasted_shot, 0.05)
        self.assertEqual(full.stage_rounds, (1000, 5000, 4000))
        self.assertEqual(sum(full.stage_rounds), 10_000)
        self.assertEqual(full.stage_rewarm, 50)
        # The warm block is inside the 80000, not an extra 50 rounds in front.
        self.assertEqual(full.star_warmup, 0)
        v89 = parse_args(["--full", "--curriculum", "v89"])
        apply_defaults(v89)
        self.assertEqual(v89.curriculum, "v89")
        self.assertEqual(v89.rounds, V89_ROUNDS)
        self.assertTrue(v89.split_reward)
        self.assertEqual(v89.wasted_shot, 0.0)
        self.assertEqual(full.bridge, 0)
        staged = parse_args(["--full", "--curriculum", "stages"])
        apply_defaults(staged)
        self.assertEqual(staged.curriculum, "stages")
        self.assertEqual(staged.rounds, 10_000)
        self.assertEqual(staged.star_warmup, 0)
        self.assertEqual(staged.bridge, 0)
        self.assertFalse(staged.ability_scale)
        v87 = parse_args(["--full", "--curriculum", "v87"])
        apply_defaults(v87)
        self.assertEqual(v87.curriculum, "v87")
        self.assertEqual(v87.rounds, 10_000)
        self.assertEqual(v87.star_warmup, 0)
        self.assertEqual(v87.bridge, 0)
        self.assertFalse(v87.ability_scale)
        self.assertEqual(full.star_warmup_coef, 8.0)
        self.assertEqual(full.star_warmup_wave, 5)
        self.assertEqual(full.star_warmup_center, 0.5)
        self.assertEqual(full.ticks, 1200)
        self.assertEqual(full.reward, "rank")
        # v8.6 reproduce path: 50 warm rounds are the linear LR ramp, then the bridge.
        v86 = parse_args(["--full", "--curriculum", "v86"])
        apply_defaults(v86)
        self.assertEqual(v86.curriculum, "v86")
        self.assertEqual(v86.star_warmup, 50)
        self.assertEqual(v86.bridge, 200)
        self.assertAlmostEqual(v86.lr * (1 / v86.star_warmup), 2e-5)
        self.assertAlmostEqual(v86.lr * (v86.star_warmup / v86.star_warmup), v86.lr)
        self.assertEqual(full.forfeit_rate, 1.0)
        self.assertEqual(full.forfeit_ema, 0.05)
        legacy = parse_args(["--full", "--reward", "default"])
        apply_defaults(legacy)
        self.assertEqual(legacy.bridge, 0)
        self.assertEqual(full.eval_every, 20)
        self.assertEqual(full.eval_rounds, 20)
        self.assertEqual(full.scripted_tables, 80)
        self.assertAlmostEqual(full.pick_z, 1.645)
        self.assertEqual(legacy.eval_rounds, 3)
        self.assertEqual(legacy.scripted_tables, 3)
        self.assertEqual(full.hidden, 128)
        self.assertEqual((full.engine, full.map, full.shell_rules), ("platform", "platform", "platform"))
        self.assertEqual((legacy.engine, legacy.map, legacy.shell_rules), ("v8.2", "arena", "v8.2"))
        self.assertEqual(full.lr, 1e-3)
        self.assertEqual(full.lr_end, 1e-4)
        self.assertEqual(full.warmup, 20)
        self.assertEqual(full.entropy, 0.01)
        self.assertEqual(full.entropy_end, 0.001)
        self.assertIsNone(full.sample_every)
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
        self.assertEqual(parse_args(["--hidden", "256,128"]).hidden, (256, 128))
        self.assertEqual(parse_args(["--hidden", "256,256"]).hidden, 256)
        for bad in ("0", "256,0", "256,128,64", "wide"):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                parse_args(["--hidden", bad])
        self.assertFalse(hasattr(full, "patience"))
        self.assertFalse(hasattr(full, "frozen_place_ceiling"))
        self.assertEqual(full.league, "v86")
        self.assertEqual(full.farmers, 0)
        plans = scripted_plans(locked)
        self.assertEqual(len(plans), 3)
        self.assertEqual(
            [bots for bots, _seed in plans],
            [[0, V810_EARLY.v5, V810_EARLY.v6, 1], [1, V810_EARLY.v5, V810_EARLY.v6, 2], [2, V810_EARLY.v5, V810_EARLY.v6, 3]],
        )
        amended = scripted_plans(full)
        self.assertEqual(len(amended), 80)
        self.assertEqual([bots for bots, _seed in amended[:5]], [[i % 4, 6, 4, 5] for i in range(5)])
        self.assertEqual([sum(1 for bots, _ in amended if bots[0] == i) for i in range(4)], [20, 20, 20, 20])
        self.assertEqual(
            [bots for bots, _seed in scripted_plans(v89)],
            [[0, V89_EARLY.v5, V89_EARLY.v6, 1], [1, V89_EARLY.v5, V89_EARLY.v6, 2], [2, V89_EARLY.v5, V89_EARLY.v6, 3]],
        )
        self.assertEqual(
            [bots for bots, _seed in scripted_plans(v88)],
            [[0, V88_EARLY.v5, V88_EARLY.v6, 1], [1, V88_EARLY.v5, V88_EARLY.v6, 2], [2, V88_EARLY.v5, V88_EARLY.v6, 3]],
        )
        staged_plans = scripted_plans(staged)
        self.assertEqual(
            [bots for bots, _seed in staged_plans],
            [[0, BOT_V5, BOT_V6, 1], [1, BOT_V5, BOT_V6, 2], [2, BOT_V5, BOT_V6, 3]],
        )
        v85 = parse_args(["--full", "--league", "v85"])
        apply_defaults(v85)
        self.assertEqual([bots for bots, _seed in scripted_plans(v85)], [[0, 10, 11, 1], [1, 10, 11, 2], [2, 10, 11, 3]])
        smoke = parse_args(["--smoke"])
        apply_defaults(smoke)
        self.assertTrue(smoke.smoke)
        self.assertEqual(smoke.rounds, 2)
        self.assertEqual(smoke.ticks, 100)
        self.assertEqual(smoke.eval_every, 20)
        self.assertEqual(smoke.star_warmup, 0)
        self.assertEqual(smoke.bridge, 0)
        self.assertEqual(smoke.star_warmup_center, 0.5)
        self.assertEqual(smoke.scripted_tables, 1)
        self.assertEqual(scripted_plans(smoke), [([0, BOT_V5, BOT_V6, 4], smoke.seed + 5000)])
        wide = parse_args(["--full", "--curriculum", "stages", "--scripted-tables", "10"])
        apply_defaults(wide)
        self.assertEqual(wide.scripted_tables, 10)
        self.assertEqual(scripted_plans(wide)[9][0], [9, BOT_V5, BOT_V6, 10])
        with self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--curriculum", "v88", "--league", "v85"]))
        with self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--farmers", "2"]))
        with self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--league", "v85", "--farmers", "1"]))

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
        self.assertIn("7:skip", text)
        self.assertIn("11:skip", text)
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
        self.assertAlmostEqual(scheduled_lr(1, 2, 1e-3, 1e-4, 20), 1e-3)
        self.assertAlmostEqual(scheduled_lr(2, 2, 1e-3, 1e-4, 20), 1e-4)
        self.assertAlmostEqual(scheduled_lr(1, 10_000, 1e-3, 1e-4, 20), 1e-3 / 20)
        self.assertAlmostEqual(scheduled_lr(20, 10_000, 1e-3, 1e-4, 20), 1e-3)
        self.assertAlmostEqual(scheduled_lr(10_000, 10_000, 1e-3, 1e-4, 20), 1e-4)
        self.assertAlmostEqual(scheduled_lr(1, 10_000, 1e-3, 1e-4, 0), 1e-3)
        self.assertAlmostEqual(scheduled_lr(10_000, 10_000, 1e-3, 1e-4, 0), 1e-4)
        self.assertGreater(scheduled_lr(5000, 10_000, 1e-3, 1e-4, 0), 1e-4)
        self.assertLess(scheduled_lr(5000, 10_000, 1e-3, 1e-4, 0), 1e-3)
        self.assertAlmostEqual(scheduled_entropy(1, 10_000, 0.01, 0.001), 0.01)
        self.assertAlmostEqual(scheduled_entropy(10_000, 10_000, 0.01, 0.001), 0.001)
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
        self.assertIn(f"Round 20 / {args.rounds}", text)
        self.assertEqual(args.rounds, V812_ROUNDS)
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

    def test_early_stop_flags_are_rejected(self):
        for flag, value in (("--patience", "50"), ("--min-rounds", "200"), ("--frozen-place-ceiling", "1.5")):
            args = parse_args(["--full", flag, value])
            with self.assertRaises(SystemExit) as caught:
                apply_defaults(args)
            self.assertIn("no early stop", str(caught.exception))
        for flag in ("--idle-penalty", "--star-denied", "--star-warmup-center"):
            with self.assertRaises(SystemExit):
                apply_defaults(parse_args(["--full", flag, "-1"]))
        off = parse_args(["--full", "--idle-penalty", "0", "--star-denied", "0"])
        apply_defaults(off)
        self.assertEqual((off.idle_penalty, off.star_denied), (0.0, 0.0))

    def test_checkpoint_roundtrip(self):
        torch.manual_seed(0)
        nets = [DecisionNet(4, 4) for _ in range(8)]
        mutated = [DecisionNet(4, 4) for _ in range(8)]
        report = {
            str(i): {"mean_place": 2.0, "mean_score": 1.0, "mean_kills": 0.0, "vs_v5_v6_mean_place": None}
            for i in range(8)
        }
        report["3"]["mean_place"] = 0.5
        report["3"]["mean_score"] = 9.0
        report["3"]["mean_kills"] = 2.0
        with tempfile.TemporaryDirectory() as tmp:
            snap = save_checkpoint(nets, Path(tmp), 12, report)
            self.assertEqual(snap.name, "top1.pt")
            self.assertEqual(snap.parent.name, "net_03")
            self.assertFalse((Path(tmp) / "checkpoints" / "best").exists())
            self.assertFalse((Path(tmp) / "checkpoints" / "net_03" / "net_00.pt").exists())
            self.assertTrue((Path(tmp) / "checkpoints" / "net_00" / "top1.pt").exists())
            meta = load_checkpoint(mutated, Path(tmp), "cpu")
        self.assertEqual(meta["round"], 12)
        self.assertEqual(meta["net"], 3)
        self.assertEqual(meta["rank"], 1)
        self.assertEqual(meta["mean_place"], 0.5)
        self.assertEqual(meta["mean_score"], 9.0)
        self.assertEqual(meta["mean_kills"], 2.0)
        for left, right in zip(nets, mutated):
            for pa, pb in zip(left.parameters(), right.parameters()):
                self.assertTrue(torch.equal(pa, pb))

    def test_checkpoint_score_beats_idle_and_still_prefers_place(self):
        # Round-55 shape: a passive place lead with no kills loses to a killer.
        self.assertLess(checkpoint_score(1.33, 21, 5), checkpoint_score(0.83, 6, 0))
        # A real place and score lead still beats a kill-only seat.
        self.assertLess(checkpoint_score(0.40, 22, 2), checkpoint_score(1.80, 15, 5))
        # Same place: taking stars beats leaving them.
        self.assertLess(checkpoint_score(1.20, 16, 0), checkpoint_score(1.20, 6, 0))
        # 6 kills are 18 points. That does not have to beat v5's ~40 star points.
        self.assertLess(checkpoint_score(1.5, 18, 6), checkpoint_score(0.8, 6, 0))

    def test_top3_files_belong_to_one_net(self):
        torch.manual_seed(0)
        nets = [DecisionNet(4, 4) for _ in range(8)]

        def report(p0, k0, p1, k1):
            rows = {
                str(i): {"mean_place": 2.0, "mean_score": 1.0, "mean_kills": 0.0}
                for i in range(8)
            }
            rows["0"].update(mean_place=p0, mean_kills=k0, mean_score=6 + 3 * k0)
            rows["1"].update(mean_place=p1, mean_kills=k1, mean_score=6 + 3 * k1)
            return rows

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            save_checkpoint(nets, root, 20, report(0.5, 0, 1.5, 4))
            with torch.no_grad():
                nets[0].fc1.weight.add_(0.1)
            save_checkpoint(nets, root, 40, report(1.2, 5, 1.5, 4))
            save_checkpoint(nets, root, 60, report(1.2, 5, 0.4, 1))
            net0_rounds = [
                json.loads((root / "checkpoints" / "net_00" / f"top{rank}.json").read_text())["round"]
                for rank in (1, 2)
            ]
            net1 = json.loads((root / "checkpoints" / "net_01" / "top1.json").read_text())
            tip = json.loads((root / "checkpoints" / "tip.json").read_text())
            self.assertFalse((root / "checkpoints" / "best").exists())
            self.assertFalse((root / "checkpoints" / "net_00" / "net_01.pt").exists())
            self.assertTrue((root / "checkpoints" / "net_00" / "top1.pt").is_file())
            self.assertTrue((root / "checkpoints" / "net_01" / "top1.pt").is_file())
        self.assertEqual(net0_rounds, [40, 60])
        self.assertEqual(net1["round"], 60)
        self.assertEqual(tip["net"], 0)
        self.assertEqual(tip["round"], 40)
        self.assertTrue(tip["weights"].startswith("net_00/"))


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
        self.assertEqual(full.value_scale, 10.0)
        self.assertEqual(full.minibatches, 2)
        self.assertEqual(full.target_kl, 0.02)
        v82 = parse_args(["--full", "--reward", "default"])
        apply_defaults(v82)
        self.assertEqual(v82.value_scale, 50.0)
        pinned = parse_args(["--full", "--value-scale", "50"])
        apply_defaults(pinned)
        self.assertEqual(pinned.value_scale, 50.0)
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
        args = parse_args(["--full", "--curriculum", "v86", "--ticks", "40", "--skip-frozen"])
        apply_defaults(args)
        torch.manual_seed(1)
        nets = [DecisionNet(feature_dim(), 16) for _ in range(N_NETS)]
        bots, seed = scripted_plans(args)[1]
        self.assertEqual(bots, [1, BOT_V5, BOT_V6, 2])
        rest = [b for b in range(N_NETS) if b not in bots]
        random.Random(3).shuffle(rest)
        groups = [list(bots), rest[:4], rest[4:8]]
        _t, old = play_round(nets, None, random.Random(seed), args, "cpu", greedy=True, groups=groups)
        _t, new = play_round(nets, None, random.Random(seed), args, "cpu", greedy=True, groups=[list(bots)])
        self.assertEqual(len(new), 1)
        self.assertEqual(old[0]["bots"], new[0]["bots"])
        self.assertEqual(old[0]["match_seed"], new[0]["match_seed"])
        self.assertEqual(old[0]["places"], new[0]["places"])
        self.assertEqual(old[0]["scores"], new[0]["scores"])
        self.assertEqual(old[0]["seats"], new[0]["seats"])

    def test_partition_is_two_net_tables_and_one_teacher_table(self):
        """v8.5 warm seating. v8.6 does not use it; ``--league v85`` does."""
        teachers = {V85.edge, V85.hunter, V85.v5, V85.v6}
        nets = set(range(V85.n_nets))
        seen_teacher_order = set()
        for seed in range(40):
            tables = partition(random.Random(seed), V85)
            self.assertEqual(len(tables), 3)
            self.assertTrue(all(len(table) == 4 for table in tables))
            kinds = []
            for table in tables:
                seats = set(table)
                if seats == teachers:
                    kinds.append("teachers")
                    seen_teacher_order.add(tuple(table))
                elif seats <= nets:
                    kinds.append("nets")
                else:
                    kinds.append("mixed")
            self.assertEqual(sorted(kinds), ["nets", "nets", "teachers"])
            self.assertEqual(sorted(seat for table in tables for seat in table), list(range(12)))
        self.assertGreater(len(seen_teacher_order), 1)

    def test_full_training_mixes_teachers_with_nets(self):
        """v8.5 full rounds mix the four teachers in. v8.6 does not."""
        teachers = {V85.edge, V85.hunter, V85.v5, V85.v6}
        nets = set(range(V85.n_nets))
        mixed_seeds = 0
        for seed in range(80):
            warm = training_groups("warm", random.Random(seed), league=V85)
            self.assertEqual(warm, partition(random.Random(seed), V85))
            full = training_groups("full", random.Random(seed), league=V85)
            self.assertEqual(full, mixed_partition(random.Random(seed), V85))
            self.assertEqual(len(full), 3)
            self.assertTrue(all(len(table) == 4 for table in full))
            self.assertEqual(sorted(seat for table in full for seat in table), list(range(12)))
            if any(set(table) & teachers and set(table) & nets for table in full):
                mixed_seeds += 1
        # Isolating all four teachers in one slice of a 12-shuffle is 1/165.
        self.assertGreaterEqual(mixed_seeds, 70)

    def test_v86_tables_are_one_of_each_skill_and_seat_no_teacher(self):
        teachers = {BOT_EDGE, BOT_HUNTER, BOT_V5, BOT_V6}
        counts = {skill: 0 for skill in LOADOUTS}
        for bot, skill in enumerate(SEAT_SKILLS):
            counts[skill] += 1
            self.assertEqual(V86.skill_for(bot), skill)
            self.assertIsNotNone(skill)
        self.assertEqual(counts, {skill: 3 for skill in LOADOUTS})
        self.assertEqual([V86.skill_for(bot) for bot in (0, 4, 8)], ["shield", "shield", "shield"])
        self.assertEqual([V86.skill_for(bot) for bot in (1, 5, 9)], ["boost", "boost", "boost"])
        self.assertEqual([V86.skill_for(bot) for bot in (2, 6, 10)], ["pierce", "pierce", "pierce"])
        self.assertEqual([V86.skill_for(bot) for bot in (3, 7, 11)], ["cloak", "cloak", "cloak"])
        for seed in range(30):
            for phase in ("warm", "full"):
                tables = training_groups(phase, random.Random(seed))
                self.assertEqual(tables, skill_tables(random.Random(seed)))
                flat = [bot for table in tables for bot in table]
                self.assertEqual(sorted(flat), list(range(12)))
                self.assertTrue(teachers.isdisjoint(flat))
                for table in tables:
                    self.assertEqual(sorted(SEAT_SKILLS[bot] for bot in table), ["boost", "cloak", "pierce", "shield"])
            # mix does not change v8.6 seating, and it does not draw the coin.
            self.assertEqual(
                pick_seating("full", random.Random(seed), 0.0),
                pick_seating("full", random.Random(seed), 1.0),
            )

    def test_one_farmer_replaces_one_rotating_shield(self):
        shields = [0, 4, 8]
        for round_no in (1, 2, 3, 4):
            plain = skill_tables(random.Random(5), farmers=0, round_no=round_no)
            seated = skill_tables(random.Random(5), farmers=1, round_no=round_no)
            drop = shields[(round_no - 1) % 3]
            flat = [bot for table in seated for bot in table]
            self.assertEqual(flat.count(BOT_V5), 1)
            self.assertNotIn(BOT_V6, flat)
            self.assertNotIn(BOT_EDGE, flat)
            self.assertNotIn(BOT_HUNTER, flat)
            self.assertNotIn(drop, flat)
            self.assertEqual(sorted(b for b in flat if b != BOT_V5), sorted(b for b in range(12) if b != drop))
            for left, right in zip(plain, seated):
                if drop in left:
                    self.assertEqual([BOT_V5 if bot == drop else bot for bot in left], right)
                    skills = [SEAT_SKILLS[bot] for bot in right if bot != BOT_V5]
                    self.assertEqual(sorted(skills), ["boost", "cloak", "pierce"])
                else:
                    self.assertEqual(left, right)

    def test_warm_bomb_mask_blocks_net_bombs_and_not_teachers(self):
        match = Match(seed=0, map_name="iron", max_ticks=5)
        match.begin()
        obs = match.observation(0)
        legal = masks(obs)
        self.assertEqual(legal["util"][2], 1)
        masked = apply_net_bomb_mask(legal, True)
        self.assertEqual(masked["util"][2], 0)
        self.assertEqual(legal["util"][2], 1)
        self.assertIs(apply_net_bomb_mask(legal, False), legal)
        turret = int(obs["me"]["turret"])
        blocked = commands_from_heads(obs, 0, turret, 0, 2, legal=masked)
        self.assertFalse(any(cmd["type"] == "bomb" for cmd in blocked))
        allowed = commands_from_heads(obs, 0, turret, 0, 2, legal=legal)
        self.assertTrue(any(cmd["type"] == "bomb" for cmd in allowed))

        import tank.v8.train as train_mod

        args = parse_args(["--smoke", "--ticks", "2", "--skip-frozen"])
        apply_defaults(args)
        torch.manual_seed(0)
        nets = [DecisionNet(feature_dim(), 8) for _ in range(N_NETS)]
        seen_masks = []
        bomb_cmds = []
        orig_sample = train_mod.sample_heads
        orig_cmds = train_mod.commands_from_heads

        def fake_sample(net, feat, mask, device, greedy, fire_mask=None):
            seen_masks.append(list(mask["util"]))
            return {"move": 0, "aim": 0, "fire": 0, "util": 2}, 0.0, 0.0, True

        def wrap_cmds(obs, move, aim, fire, util, legal=None):
            cmds = orig_cmds(obs, move, aim, fire, util, legal=legal)
            bomb_cmds.append(any(cmd.get("type") == "bomb" for cmd in cmds))
            return cmds

        class Pool:
            def __init__(self):
                self.acted = []

            def reset(self, bot):
                return None

            def act(self, bot, obs):
                self.acted.append(bot)
                return {"commands": [{"type": "bomb"}]}

            def close(self):
                return None

        teacher_bombs = []
        orig_san = train_mod.sanitize_commands

        def wrap_san(commands, obs=None):
            out = orig_san(commands, obs)
            teacher_bombs.append(any(cmd.get("type") == "bomb" for cmd in out))
            return out

        pool = Pool()
        train_mod.sample_heads = fake_sample
        train_mod.commands_from_heads = wrap_cmds
        train_mod.sanitize_commands = wrap_san
        try:
            play_round(
                nets,
                None,
                random.Random(0),
                args,
                "cpu",
                False,
                groups=[[0, 1, 2, 3]],
                forbid_net_bomb=True,
            )
            play_round(
                nets,
                pool,
                random.Random(1),
                args,
                "cpu",
                False,
                groups=[[BOT_EDGE, BOT_HUNTER, BOT_V5, BOT_V6]],
                forbid_net_bomb=True,
            )
        finally:
            train_mod.sample_heads = orig_sample
            train_mod.commands_from_heads = orig_cmds
            train_mod.sanitize_commands = orig_san
        self.assertTrue(seen_masks)
        self.assertTrue(all(util[2] == 0 for util in seen_masks))
        self.assertTrue(bomb_cmds)
        self.assertFalse(any(bomb_cmds))
        self.assertEqual(sorted(set(pool.acted)), [BOT_EDGE, BOT_HUNTER, BOT_V5, BOT_V6])
        self.assertTrue(teacher_bombs)
        self.assertTrue(any(teacher_bombs))

    def test_teacher_table_plays_farmers_instead_of_benching_them(self):
        class Pool:
            def __init__(self):
                self.acted = []
                self.reset_bots = []

            def reset(self, bot):
                self.reset_bots.append(bot)

            def act(self, bot, obs):
                self.acted.append(bot)
                return {"commands": [{"type": "wait"}]}

            def close(self):
                return None

        args = parse_args(["--smoke", "--ticks", "4"])
        apply_defaults(args)
        torch.manual_seed(0)
        nets = [DecisionNet(feature_dim(), 8) for _ in range(V85.n_nets)]
        pool = Pool()
        teacher_table = next(table for table in partition(random.Random(2), V85) if set(table) == {8, 9, 10, 11})
        _traj, stats = play_round(
            nets,
            pool,
            random.Random(1),
            args,
            "cpu",
            False,
            groups=[teacher_table],
            star_coef=8.0,
            stars_per_wave=5,
            league=V85,
        )
        for bot in (8, 9, 10, 11):
            self.assertIn(bot, pool.acted)
            self.assertIn(bot, pool.reset_bots)
        self.assertEqual(set(stats[0]["bots"]), {8, 9, 10, 11})


def _center(cell):
    return cell[0] * CELL_UNITS + CELL_UNITS // 2, cell[1] * CELL_UNITS + CELL_UNITS // 2


def _run(match: Match, hook=None) -> list[float]:
    totals = [0.0] * 4
    while not match.finished:
        match.begin()
        if hook:
            hook(match)
        rewards, _done = match.finish({})
        totals = [a + b for a, b in zip(totals, rewards)]
    return totals


class FullBudgetRewardTests(unittest.TestCase):
    def test_idle_window_rules(self):
        self.assertTrue(window_idle(50, 50, False, 0, 0, 0))
        self.assertFalse(window_idle(49, 50, False, 0, 0, 0))
        self.assertFalse(window_idle(50, 50, True, 0, 0, 0))
        self.assertFalse(window_idle(50, 50, False, 1, 0, 0))
        self.assertFalse(window_idle(50, 50, False, 0, 1, 0))
        self.assertFalse(window_idle(50, 50, False, 0, 0, 1))

    def test_corner_campers_pay_idle_and_locked_does_not(self):
        camp = Match(seed=0, map_name="iron", max_ticks=100)
        totals = _run(camp)
        self.assertEqual([t.idle_windows for t in camp.tanks], [2, 2, 2, 2])
        for seat in range(4):
            self.assertEqual(camp.terms[seat]["idle"], -1.0)
            self.assertAlmostEqual(totals[seat], -12.5 - 1.0, places=8)
        locked = Match(seed=0, map_name="iron", max_ticks=100, reward_mode="locked")
        self.assertEqual(_run(locked), list(PLACE_DEFAULT))
        self.assertEqual([t.idle_windows for t in locked.tanks], [0, 0, 0, 0])
        off = Match(seed=0, map_name="iron", max_ticks=100, idle_penalty=0.0)
        _run(off)
        self.assertEqual([off.terms[s]["idle"] for s in range(4)], [0.0] * 4)

    def test_star_rival_hit_and_death_each_clear_idle(self):
        match = Match(seed=0, map_name="iron", max_ticks=50)
        star_seat, near_a, near_b, shooter = match.tanks[0], match.tanks[1], match.tanks[2], match.tanks[3]
        sx, sy = star_seat.cell
        match.pickups.append(Pickup("star", *_center((sx - 2, sy))))
        near_b.ux, near_b.uy = _center((near_a.cell[0] + 3, near_a.cell[1]))

        def hook(m):
            if m.tick == 20:
                m.hurt(near_a, 1, shooter.seat)

        _run(match, hook)
        self.assertEqual([t.idle_windows for t in match.tanks], [0, 0, 0, 0])
        self.assertEqual(shooter.stars + shooter.kills, 0)

        dead = Match(seed=0, map_name="iron", max_ticks=50)

        def kill(m):
            if m.tick == 10:
                m.hurt(m.tanks[0], 3, 1)

        _run(dead, kill)
        self.assertEqual([t.idle_windows for t in dead.tanks], [0, 0, 1, 1])

    def test_star_denied_charges_rivals_with_lives(self):
        match = Match(seed=0, map_name="iron", max_ticks=50)
        out = match.tanks[3]
        out.lives, out.alive, out.hp = 0, False, 0

        def hook(m):
            if m.tick == 5:
                m.pickups.append(Pickup("star", *_center(m.tanks[0].cell)))

        _run(match, hook)
        self.assertEqual(match.tanks[0].stars, 1)
        self.assertEqual(match.terms[0]["dense"], 2.0)
        self.assertEqual(match.terms[0]["star_denied"], 0.0)
        self.assertEqual([match.terms[s]["star_denied"] for s in (1, 2, 3)], [-0.25, -0.25, 0.0])
        quiet = Match(seed=0, map_name="iron", max_ticks=50, star_denied=0.0)
        _run(quiet, hook)
        self.assertEqual([quiet.terms[s]["star_denied"] for s in range(4)], [0.0] * 4)

    def test_warmup_center_breadcrumb_is_signed_and_off_by_default(self):
        """v8.1 lesson: pay the walk toward (10, 10). A trip back cancels it.

        Chebyshev from (2, 2) stays 8 after one step east. Manhattan falls
        by 1, which is the step the breadcrumb has to see.
        """
        seat = 2
        spawn = Match(seed=0, map_name="iron", max_ticks=1)
        self.assertEqual(spawn.tanks[seat].cell, (2, 2))
        self.assertEqual(spawn._center_dist(spawn.tanks[seat]), 16)
        spawn.tanks[seat].ux += CELL_UNITS
        self.assertEqual(spawn._center_dist(spawn.tanks[seat]), 15)

        def place(match, cell):
            match.tanks[seat].ux, match.tanks[seat].uy = _center(cell)

        inward = Match(seed=0, map_name="iron", max_ticks=50, center_coef=0.5)

        def closer(m):
            if m.tick == 50:
                place(m, (6, 6))

        _run(inward, closer)
        self.assertEqual(inward.tanks[seat].cell, (6, 6))
        self.assertEqual(inward.terms[seat]["dense"], 0.5 * (16 - 8))

        plain = Match(seed=0, map_name="iron", max_ticks=50)
        _run(plain, closer)
        self.assertEqual(plain.terms[seat]["dense"], 0.0)

        trip = Match(seed=0, map_name="iron", max_ticks=100, center_coef=0.5)

        def out_and_back(m):
            if m.tick == 50:
                place(m, (6, 6))
            elif m.tick == 100:
                place(m, (2, 2))

        _run(trip, out_and_back)
        self.assertEqual(trip.terms[seat]["dense"], 0.0)

        heavy = Match(
            seed=0, map_name="iron", max_ticks=50, star_coef=8.0, stars_per_wave=5, center_coef=0.5
        )

        def closer_on_star(m):
            if m.tick == 50:
                place(m, (10, 10))

        _run(heavy, closer_on_star)
        # Manhattan 16 → 0 is +8, and the center star that spawned on this tick is +8.
        self.assertEqual(heavy.tanks[seat].stars, 1)
        self.assertEqual(heavy.terms[seat]["dense"], 8.0 + 8.0)

        dead = Match(seed=0, map_name="iron", max_ticks=50, center_coef=0.5)

        def die_then_jump(m):
            if m.tick == 10:
                m.hurt(m.tanks[seat], 3, 1)
            if m.tick == 50:
                place(m, (6, 6))

        _run(dead, die_then_jump)
        # The killing blow is still hull dense. The teleport is not a step.
        self.assertEqual(dead.terms[seat]["dense"], -1.5)

    def test_held_metric_uses_shared_places_and_terms_are_logged(self):
        stats = [
            {
                "bots": [0, 1, 2, 3],
                "places": [0, 1, 2, 3],
                "shared_places": [1.5, 1.5, 1.5, 1.5],
                "scores": [6, 6, 6, 6],
                "seats": [
                    {"bot": b, "idle_windows": 2, "terms": {k: (-1.0 if k == "idle" else 0.0) for k in REWARD_TERMS}}
                    for b in (0, 1, 2, 3)
                ],
            }
        ]
        report = summarize_eval(stats)
        self.assertEqual([report[str(i)]["mean_place"] for i in range(4)], [1.5] * 4)
        means = reward_term_means(stats)
        self.assertEqual(means["idle"], -1.0)
        self.assertEqual(means["total"], -1.0)
        self.assertEqual(means["n"], 4)

    def test_full_budget_runs_every_round_with_no_improvement(self):
        import tank.v8.train as train

        fixed = {
            str(i): {
                "mean_place": 1.5,
                "mean_score": 6.0,
                "vs_v5_v6_n": 0,
                "vs_v5_v6_mean_place": None,
                "vs_v5_v6_mean_score": None,
            }
            for i in range(N_NETS)
        }
        original = train.held_league
        train.held_league = lambda *a, **k: copy.deepcopy(fixed)
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full", "--curriculum", "v86", "--rounds", "12", "--star-warmup", "0", "--ticks", "20", "--hidden", "16",
                            "--eval-every", "2", "--skip-frozen", "--sample-every", "0", "--out", tmp,
                            "--log", str(log_path),
                        ]
                    )
                finally:
                    train.held_league = original
                    stop_train_log()
            text = log_path.read_text()
            tip = json.loads((Path(tmp) / "checkpoints" / "tip.json").read_text())
            top1 = json.loads((Path(tmp) / "checkpoints" / "net_00" / "top1.json").read_text())
            top3 = json.loads((Path(tmp) / "checkpoints" / "net_00" / "top3.json").read_text())
            last = json.loads((Path(tmp) / "checkpoints" / "last" / "meta.json").read_text())
            self.assertFalse((Path(tmp) / "checkpoints" / "best").exists())
            self.assertTrue((Path(tmp) / "checkpoints" / "net_00" / "top1.pt").is_file())
            self.assertFalse(any((Path(tmp) / "checkpoints" / "net_00").glob("net_*.pt")))
        self.assertEqual(summary["rounds_ran"], 12)
        self.assertEqual(summary["star_warmup_ran"], 0)
        self.assertEqual(summary["stop_reason"], "rounds")
        self.assertFalse(summary["early_stop"])
        self.assertEqual(summary["best_round"], 2)
        self.assertEqual(summary["rounds_since_best"], 10)
        self.assertEqual((tip["round"], top1["round"], top3["round"], last["round"]), (2, 2, 6, 12))
        self.assertEqual(tip["net"], 0)
        self.assertEqual(top1["weights"], "net_00/top1.pt")
        self.assertIn("round 12/12 end", text)
        self.assertIn("since_best=10", text)
        self.assertIn("reward-terms net-seat mean", text)
        self.assertNotIn("early stop", text)
        self.assertLessEqual(summary["parity_forward_max_abs"], 1e-5)

    def test_save_last_overwrites(self):
        torch.manual_seed(0)
        nets = [DecisionNet(4, 4) for _ in range(10)]
        with tempfile.TemporaryDirectory() as tmp:
            save_last(nets, Path(tmp), 5, None)
            dest = save_last(nets, Path(tmp), 10, None)
            meta = json.loads((dest / "meta.json").read_text())
            self.assertEqual(meta["round"], 10)
            self.assertTrue((dest / "net_09.pt").exists())


class InitTests(unittest.TestCase):
    def _net(self, seed: int = 20261015, hidden=256) -> DecisionNet:
        torch.manual_seed(seed)
        return DecisionNet(feature_dim(), hidden)

    def test_every_linear_layer_is_covered(self):
        net = self._net()
        linears = {name for name, mod in net.named_modules() if isinstance(mod, torch.nn.Linear)}
        self.assertEqual(linears, {"fc1", "fc2", *POLICY_HEADS, "value"})
        self.assertEqual(set(net.state_dict()), {f"{n}.{p}" for n in linears for p in ("weight", "bias")})
        with self.assertRaises(KeyError):
            init_std("trunk", 8)

    def test_weights_are_gaussian_at_the_documented_std_and_biases_zero(self):
        self.assertAlmostEqual(init_std("fc1", 348), math.sqrt(2 / 348))
        self.assertAlmostEqual(init_std("fc2", 256), math.sqrt(2 / 256))
        self.assertAlmostEqual(init_std("fc2", 128), math.sqrt(2 / 128))
        self.assertEqual(init_std("value", 256), VALUE_HEAD_STD)
        self.assertEqual(init_std("move", 256), POLICY_HEAD_STD)
        self.assertEqual(init_std("move", 128), POLICY_HEAD_STD)
        self.assertEqual((POLICY_HEAD_STD, VALUE_HEAD_STD), (0.01, 0.01))
        for hidden in (256, (256, 128), 128):
            net = self._net(hidden=hidden)
            for name in ("fc1", "fc2", *POLICY_HEADS, "value"):
                layer = getattr(net, name)
                w = layer.weight.detach().double().reshape(-1)
                want = init_std(name, layer.in_features)
                self.assertEqual(int(torch.count_nonzero(w)), w.numel(), (hidden, name))
                self.assertLess(abs(float(w.mean())), 4 * want / math.sqrt(w.numel()), (hidden, name))
                tol = 0.02 if name in ("fc1", "fc2") else 0.2
                self.assertLess(abs(float(w.std()) / want - 1), tol, (hidden, name))
                self.assertEqual(int(torch.count_nonzero(layer.bias)), 0, (hidden, name))
            for name in ("fc1", "fc2"):
                w = getattr(net, name).weight.detach().double().reshape(-1)
                z = (w - w.mean()) / w.std()
                kurtosis = float((z**4).mean())
                self.assertGreater(kurtosis, 2.8, (hidden, name))
                self.assertLess(kurtosis, 3.2, (hidden, name))

    def test_trunk_keeps_scale_and_heads_start_near_uniform(self):
        for hidden in (256, (256, 128), 128):
            self._trunk_and_heads(self._net(hidden=hidden))

    def _trunk_and_heads(self, net):
        rows = []
        for seed in range(6):
            match = Match(seed=seed, map_name="iron", max_ticks=5, loadouts=list(LOADOUTS))
            match.begin()
            rows.extend(encode_obs(match.observation(seat)) for seat in range(4))
        x = torch.tensor(rows, dtype=torch.float32)
        with torch.no_grad():
            h1 = torch.relu(net.fc1(x))
            h2 = net.trunk(x)
            out = net(x)
        rms = lambda t: float(t.pow(2).mean().sqrt())
        self.assertGreater(rms(h1) / rms(x), 0.6)
        self.assertGreater(rms(h2) / rms(h1), 0.6)
        for name in POLICY_HEADS:
            logits = out[name]
            n = logits.shape[-1]
            entropy = torch.distributions.Categorical(logits=logits).entropy()
            self.assertGreaterEqual(float(entropy.min()), 0.99 * math.log(n), name)
            self.assertLess(float(logits.abs().max()), 0.5, name)
        self.assertLess(float(out["value"].std()), 0.1)
        self.assertLess(float(out["value"].abs().max()), 0.5)

    def test_same_seed_same_weights(self):
        self.assertEqual(weights_sha256(self._net(5, 16)), weights_sha256(self._net(5, 16)))
        self.assertNotEqual(weights_sha256(self._net(5, 16)), weights_sha256(self._net(6, 16)))


def _seat_reward_lines(text: str) -> list[list[str]]:
    rows = [line.split() for line in text.splitlines() if line.startswith("  seat-reward ")]
    return [row for row in rows if row[1] != "bot"]


class RankRewardTests(unittest.TestCase):
    """v8.3 ``--reward rank``: official points, a death priced by the time it takes out of play."""

    def test_rank_is_its_own_mode_and_the_v82_modes_keep_the_v82_sim(self):
        self.assertTrue(uses_dense("rank"))
        self.assertTrue(uses_shaping("rank"))
        self.assertTrue(uses_forfeit("rank"))
        self.assertFalse(uses_taken_out("rank"))
        self.assertTrue(official_rules("rank"))
        self.assertTrue(stops_clock("rank"))
        for mode in ("default", "locked", "place_only", "place_jacky"):
            self.assertFalse(uses_forfeit(mode))
            self.assertFalse(official_rules(mode))
            self.assertFalse(stops_clock(mode))
            self.assertEqual(Match(seed=0, map_name="iron", max_ticks=5, reward_mode=mode).rules, "v8.2")
        self.assertEqual(Match(seed=0, map_name="iron", max_ticks=5, reward_mode="rank").rules, "official")
        self.assertEqual(Match(seed=0, map_name="iron", max_ticks=5).reward_mode, "default")
        with self.assertRaises(ValueError):
            Match(seed=0, map_name="iron", max_ticks=5, rules="v9")

    def test_death_is_the_life_plus_the_ticks_out_of_play(self):
        self.assertEqual(FORFEIT_RESPAWN_TICKS, 78)
        mid = forfeit_penalty(600, 1200, False)
        self.assertAlmostEqual(mid, -(2 + 78 / 50))
        self.assertAlmostEqual(forfeit_penalty(0, 1200, True), -26.0)
        self.assertAlmostEqual(forfeit_penalty(300, 1200, True), -20.0)
        self.assertAlmostEqual(forfeit_penalty(900, 1200, True), -8.0)
        self.assertAlmostEqual(forfeit_penalty(1200, 1200, True), -2.0)
        # The respawn trip is capped by the ticks left.
        self.assertAlmostEqual(forfeit_penalty(1190, 1200, False), -2.2)
        self.assertAlmostEqual(forfeit_penalty(300, 1200, True, rate=2.0), -38.0)
        ticks = range(0, 1201, 25)
        finals = [forfeit_penalty(t, 1200, True) for t in ticks]
        self.assertEqual(finals, sorted(finals))
        for t in ticks:
            self.assertLessEqual(forfeit_penalty(t, 1200, True), forfeit_penalty(t, 1200, False))
            self.assertLessEqual(forfeit_penalty(t, 1200, False), -2.0)
        # v8.2 charged a mid-match death with lives left about ten of these.
        self.assertLess(taken_out_penalty(600, 1200), 10 * mid)

    def test_place_is_linear_zero_sum_and_ties_share(self):
        self.assertEqual(PLACE_RANK, (9.0, 3.0, -3.0, -9.0))
        self.assertEqual([place_bonus(i, "rank") for i in range(4)], list(PLACE_RANK))
        self.assertEqual([PLACE_RANK[i] - PLACE_RANK[i + 1] for i in range(3)], [6.0, 6.0, 6.0])
        self.assertEqual(sum(PLACE_RANK), 0.0)
        order = [0, 1, 2, 3]
        self.assertEqual(shared_place_bonus(order, [(0,)] * 4, "rank"), [0.0] * 4)
        self.assertEqual(shared_place_bonus(order, [(-9,), (-6,), (-6,), (-4,)], "rank"), [9.0, 0.0, 0.0, -9.0])
        camp = Match(seed=0, map_name="iron", max_ticks=100, reward_mode="rank")
        totals = _run(camp)
        self.assertEqual([camp.terms[s]["place"] for s in range(4)], [0.0] * 4)
        self.assertEqual([camp.parts[s]["idle"] for s in range(4)], [-1.0] * 4)
        self.assertEqual(totals, [-1.0] * 4)

    def test_three_deaths_pay_two_trips_and_the_rest_of_the_match(self):
        match = Match(seed=0, map_name="iron", max_ticks=1200, reward_mode="rank")

        def hook(m):
            if m.tick in (10, 100, 300):
                m.hurt(m.tanks[0], 3, 1)

        totals = _run(match, hook)
        victim, killer = match.tanks[0], match.tanks[1]
        self.assertEqual((victim.lives, victim.deaths, victim.elim_tick, killer.kills), (0, 3, 300, 3))
        expected = forfeit_penalty(10, 1200, False) + forfeit_penalty(100, 1200, False) + forfeit_penalty(300, 1200, True)
        self.assertAlmostEqual(expected, -27.12, places=9)
        self.assertAlmostEqual(match.parts[0]["taken_out"], expected, places=9)
        self.assertEqual(match.parts[0]["hp_lost"], -4.5)
        self.assertEqual(match.parts[1]["kills"], 9.0)
        self.assertEqual(match.parts[0]["idle"], -0.5 * victim.idle_windows)
        self.assertEqual([match.terms[s]["place"] for s in range(4)], [-9.0, 9.0, 0.0, 0.0])
        for seat in range(4):
            self.assertAlmostEqual(sum(match.parts[seat].values()), totals[seat], places=9)
            self.assertAlmostEqual(sum(match.terms[seat].values()), totals[seat], places=9)
        self.assertEqual(match.terms[0]["dense"], match.parts[0]["hp_lost"])

    def test_one_live_star_never_under_a_tank_and_stationary_pickup(self):
        def live(m):
            return [p for p in m.pickups if p.alive and p.kind == "star"]

        rank = Match(seed=3, map_name="iron", max_ticks=200, reward_mode="rank")
        legacy = Match(seed=3, map_name="iron", max_ticks=200)
        for m in (rank, legacy):
            while m.tick < 100:
                _step(m)
        self.assertEqual(len(live(rank)), 1)
        self.assertEqual(len(live(legacy)), 2)

        sites = list(STAR_CELLS)
        parked = Match(seed=3, map_name="iron", max_ticks=60, reward_mode="rank")
        for seat, cell in enumerate(sites[:4]):
            parked.tanks[seat].ux, parked.tanks[seat].uy = _center(cell)
        while parked.tick < 50:
            _step(parked)
        self.assertEqual([p.cell for p in live(parked)], [sites[4]])
        self.assertEqual([t.stars for t in parked.tanks], [0, 0, 0, 0])
        handed = 0
        for seed in range(10):
            old = Match(seed=seed, map_name="iron", max_ticks=60)
            for seat, cell in enumerate(sites[:4]):
                old.tanks[seat].ux, old.tanks[seat].uy = _center(cell)
            while old.tick < 50:
                _step(old)
            handed += sum(t.stars for t in old.tanks)
        self.assertGreater(handed, 0)

        for mode, mid_slide in (("rank", 0), ("default", 1)):
            m = Match(seed=0, map_name="iron", max_ticks=10, reward_mode=mode)
            tank = next(t for t in m.tanks if m.spawn_of(t.seat) == 0)
            self.assertEqual((tank.cell, tank.hull), ((2, 2), 1))
            m.pickups.append(Pickup("star", *_center((3, 2))))
            _step(m, {tank.seat: [{"type": "go"}]})
            _step(m)
            self.assertEqual(tank.cell, (3, 2))
            self.assertTrue(tank.moving)
            self.assertEqual(tank.stars, mid_slide, mode)
            _step(m)
            self.assertFalse(tank.moving)
            self.assertEqual(tank.stars, 1, mode)

    def test_standings_follow_the_platform_order(self):
        rank = Match(seed=0, map_name="iron", max_ticks=100, reward_mode="rank")
        legacy = Match(seed=0, map_name="iron", max_ticks=100)
        for match in (rank, legacy):
            a, b, c, d = match.tanks
            a.lives, a.stars = 3, 0
            b.lives, b.stars = 2, 1
            c.lives, c.stars, c.hp = 2, 1, 2
            d.lives, d.stars, d.hp, d.damage_dealt = 2, 1, 2, 1
        self.assertEqual([t.score() for t in rank.tanks], [6, 6, 6, 6])
        # Lives, then alive hp, then damage dealt.
        self.assertEqual(rank.places(), [0, 1, 3, 2])
        # v8.2 sorts stars ahead of lives, so the seat with the most lives was last.
        self.assertEqual(legacy.places(), [3, 0, 1, 2])

        out = Match(seed=0, map_name="iron", max_ticks=100, reward_mode="rank")
        for seat, tick in ((0, 20), (1, 60)):
            tank = out.tanks[seat]
            tank.lives, tank.alive, tank.hp, tank.elim_tick = 0, False, 0, tick
        self.assertEqual(out.places(), [3, 2, 0, 1])
        self.assertEqual(out.shared_places(), [3.0, 2.0, 0.5, 0.5])

        hits = Match(seed=0, map_name="iron", max_ticks=10, reward_mode="rank")
        hits.begin()
        hits.tanks[0].shield, hits.tanks[0].shield_hp = 30, 2
        hits.hurt(hits.tanks[0], 1, 1)
        self.assertEqual(hits.tanks[0].hp, MAX_HP)
        hits.tanks[2].spawn_guard = 5
        hits.hurt(hits.tanks[2], 1, 1)
        self.assertEqual(hits.tanks[2].hp, MAX_HP)
        hits.hurt(hits.tanks[1], 1, 1)
        self.assertEqual(hits.tanks[1].damage_dealt, 2)

    def test_breadcrumb_is_a_potential_so_a_respawn_does_not_pay_the_walk_twice(self):
        seat = 2

        def script(m):
            if m.tick in (50, 150):
                m.tanks[seat].ux, m.tanks[seat].uy = _center((6, 6))
            if m.tick == 60:
                m.hurt(m.tanks[seat], 3, 1)

        rank = Match(seed=0, map_name="iron", max_ticks=150, reward_mode="rank", center_coef=0.5)
        legacy = Match(seed=0, map_name="iron", max_ticks=150, center_coef=0.5)
        _run(rank, script)
        _run(legacy, script)
        self.assertEqual(rank.tanks[seat].deaths, 1)
        # Walk in, die (back at the spawn), walk in again: the net walk is 16 → 8 once.
        self.assertEqual(rank.parts[seat]["center"], 0.5 * (16 - 8))
        self.assertEqual(legacy.parts[seat]["center"], 2 * 0.5 * (16 - 8))
        for match in (rank, legacy):
            self.assertAlmostEqual(
                match.terms[seat]["dense"],
                sum(match.parts[seat][k] for k in ("stars", "kills", "hp_lost", "center")),
                places=9,
            )

    def test_star_denied_is_charged_per_wave_in_rank(self):
        def hook(m):
            if m.tick == 5:
                m.pickups.append(Pickup("star", *_center(m.tanks[0].cell)))

        for wave, per_star in ((1, 0.25), (5, 0.05)):
            match = Match(seed=0, map_name="iron", max_ticks=50, reward_mode="rank", stars_per_wave=wave)
            _run(match, hook)
            self.assertEqual(match.tanks[0].stars, 1)
            self.assertEqual(match.parts[0]["stars"], 2.0)
            for s in (1, 2, 3):
                self.assertAlmostEqual(match.parts[s]["star_denied"], -per_star)

    def test_taken_out_seat_feels_its_place_undiscounted(self):
        import tank.v8.train as train_mod

        torch.manual_seed(0)
        nets = [DecisionNet(feature_dim(), 8) for _ in range(8)]

        def fake_sample(net, feat, mask, device, greedy, fire_mask=None):
            return {"move": 0, "aim": 0, "fire": 0, "util": 2 if net is nets[0] else 0}, 0.0, 0.0, True

        def last_transition(mode, ticks):
            args = parse_args(["--smoke", "--reward", mode, "--ticks", str(ticks), "--skip-frozen"])
            apply_defaults(args)
            traj, stats = play_round(nets, None, random.Random(0), args, "cpu", False, groups=[[0, 1, 2, 3]])
            row = stats[0]["seats"][stats[0]["bots"].index(0)]
            self.assertEqual((row["lives"], row["suicides"]), (0, 3))
            return traj[0][-1]

        original = train_mod.sample_heads
        train_mod.sample_heads = fake_sample
        try:
            rank = [last_transition("rank", t) for t in (900, 1100)]
            legacy = [last_transition("default", t) for t in (900, 1100)]
        finally:
            train_mod.sample_heads = original
        self.assertTrue(all(tr.done for tr in rank + legacy))
        # Rank: the clock stopped at elimination, so a longer match does not shrink the place.
        self.assertEqual(rank[0].gamma_next, rank[1].gamma_next)
        self.assertAlmostEqual(legacy[1].gamma_next / legacy[0].gamma_next, 0.999**200, places=9)

    def test_logged_seat_totals_equal_the_reward_fed_to_ppo(self):
        for mode in ("rank", "default"):
            args = parse_args(["--smoke", "--reward", mode, "--ticks", "150", "--skip-frozen", "--gamma", "1"])
            apply_defaults(args)
            torch.manual_seed(1)
            nets = [DecisionNet(feature_dim(), 8) for _ in range(N_NETS)]
            rng = random.Random(4)
            traj, stats = play_round(
                nets,
                None,
                rng,
                args,
                "cpu",
                False,
                groups=skill_tables(rng),
                star_coef=8.0,
                stars_per_wave=5,
                center_coef=0.5,
            )
            lines = _seat_reward_lines(format_seat_rewards(stats))
            self.assertEqual(len(lines), 12, mode)
            logged = {int(row[1]): row for row in lines}
            self.assertEqual(sorted(logged), list(range(12)))
            deaths = 0
            for st in stats:
                for row in st["seats"]:
                    bot = row["bot"]
                    deaths += row["deaths"]
                    self.assertEqual(set(row["parts"]), set(PART_TERMS))
                    self.assertAlmostEqual(sum(row["parts"].values()), row["reward"], places=9)
                    self.assertAlmostEqual(sum(row["terms"].values()), row["reward"], places=9)
                    cells = logged[bot]
                    self.assertAlmostEqual(float(cells[-1]), row["reward"], delta=0.005)
                    names = tuple(part for part, _head in SEAT_REWARD_COLUMNS)
                    self.assertEqual(names, tuple(PART_TERMS))
                    for value, part in zip(cells[-(len(names) + 1) : -1], names):
                        self.assertAlmostEqual(float(value), row["parts"][part], delta=0.005)
                    fed = sum(tr.reward for tr in traj[bot])
                    self.assertAlmostEqual(fed, row["reward"], places=9)
                    self.assertAlmostEqual(float(cells[-1]), fed, delta=0.005)
            self.assertGreater(sum(abs(v) for st in stats for r in st["seats"] for v in r["parts"].values()), 0)

    def test_bridge_has_no_jump_at_the_handoff(self):
        args = parse_args(["--full", "--curriculum", "v86"])
        apply_defaults(args)
        warm = round_settings("warm", 50, args)
        self.assertEqual(warm, round_settings("full", 1, args))
        self.assertEqual((warm["star_coef"], warm["stars_per_wave"], warm["center_coef"]), (8.0, 5, 0.5))
        self.assertEqual((warm["net_bomb_ok"], warm["mix"]), (0.0, 0.0))
        mid = round_settings("full", 101, args)
        self.assertAlmostEqual(mid["star_coef"], 5.0)
        self.assertEqual(mid["stars_per_wave"], 3)
        # v8.5: the breadcrumb lands on --breadcrumb-full (0.1), not 0.
        self.assertAlmostEqual(mid["center_coef"], 0.3)
        self.assertAlmostEqual(mid["net_bomb_ok"], 0.5)
        full = {"star_coef": 2.0, "stars_per_wave": 1, "center_coef": 0.1, "net_bomb_ok": 1.0, "mix": 1.0, "bridge_p": 1.0}
        self.assertEqual(round_settings("full", 201, args), full)
        self.assertEqual(round_settings("full", 9000, args), full)
        steps = [round_settings("full", r, args) for r in range(1, 202)]
        for a, b in zip(steps, steps[1:]):
            self.assertLessEqual(abs(a["star_coef"] - b["star_coef"]), 6 / 200 + 1e-12)
            self.assertLessEqual(abs(a["center_coef"] - b["center_coef"]), 0.4 / 200 + 1e-12)
            self.assertLessEqual(abs(a["stars_per_wave"] - b["stars_per_wave"]), 1)
        self.assertEqual(sorted({s["stars_per_wave"] for s in steps}), [1, 2, 3, 4, 5])
        v84 = parse_args(
            ["--full", "--curriculum", "v86", "--breadcrumb", "center", "--breadcrumb-full", "0", "--place-key", "standings"]
        )
        apply_defaults(v84)
        self.assertEqual(round_settings("full", 101, v84)["center_coef"], 0.5 * (1.0 - 0.5))
        for r in range(1, 202):
            p = (r - 1) / 200
            self.assertEqual(round_settings("full", r, v84)["center_coef"], 0.5 * (1.0 - p))
        full_v84 = dict(full, center_coef=0.0)
        self.assertEqual(round_settings("full", 201, v84), full_v84)
        legacy = parse_args(["--full", "--reward", "default"])
        apply_defaults(legacy)
        self.assertEqual(round_settings("full", 1, legacy), full_v84)
        for seed in range(20):
            self.assertEqual(
                pick_seating("full", random.Random(seed), 1.0, league=V85),
                ("mixed", mixed_partition(random.Random(seed), V85)),
            )
            self.assertEqual(
                pick_seating("full", random.Random(seed), 0.0, league=V85),
                ("teacher-table", partition(random.Random(seed), V85)),
            )
            self.assertEqual(
                training_groups("full", random.Random(seed), league=V85),
                mixed_partition(random.Random(seed), V85),
            )
        kinds = {pick_seating("full", random.Random(seed), 0.5, league=V85)[0] for seed in range(40)}
        self.assertEqual(kinds, {"mixed", "teacher-table"})

    def test_forfeit_rate_tracks_the_league_inside_its_band(self):
        self.assertAlmostEqual(next_forfeit_rate(1.0, 0.6, 0.05), 0.98)
        self.assertEqual(next_forfeit_rate(1.0, None, 0.05), 1.0)
        self.assertEqual(next_forfeit_rate(1.0, 0.6, 0.0), 1.0)
        self.assertEqual(next_forfeit_rate(0.5, 0.0, 1.0), 0.5)
        self.assertEqual(next_forfeit_rate(2.0, 9.0, 1.0), 2.0)
        stats = [{"seats": [{"stars": 3, "kills": 1, "alive_ticks": 1200}, {"stars": 0, "kills": 0, "alive_ticks": 600}]}]
        self.assertAlmostEqual(league_rate(stats, 50), 9 * 50 / 1800)
        self.assertIsNone(league_rate([{"seats": []}], 50))
        for flags in (["--forfeit-rate", "3"], ["--forfeit-ema", "-0.1"], ["--bridge", "-1"]):
            with self.assertRaises(SystemExit):
                apply_defaults(parse_args(["--full", *flags]))

    def test_training_log_prints_every_seat_every_round(self):
        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full", "--curriculum", "v86", "--star-warmup", "2", "--rounds", "3", "--bridge", "2", "--ticks", "60",
                            "--hidden", "16", "--skip-frozen", "--skip-eval", "--sample-every", "1", "--out", tmp,
                            "--log", str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
            sample = (Path(tmp) / "samples" / "r0001" / "round.md").read_text()
        blocks = re.split(r"^(?:warm|round) \d+/\d+ start", text, flags=re.M)[1:]
        self.assertEqual(len(blocks), 5)
        for block in blocks:
            self.assertEqual(len(_seat_reward_lines(block)), 12)
            self.assertEqual(sorted(int(row[1]) for row in _seat_reward_lines(block)), list(range(12)))
            self.assertIn("  forfeit-rate used=", block)
        self.assertIn("seat-reward bot who", text)
        self.assertIn("round 1/3 start", text)
        self.assertIn("bridge=1/2 p=0.000", text)
        self.assertIn("bridge=2/2 p=0.500", text)
        self.assertNotIn("bridge=3/2", text)
        self.assertIn(
            "| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | sh_see | Total |",
            sample,
        )
        self.assertEqual((summary["cut"], summary["reward"], summary["bridge"]), ("v8.6", "rank", 2))
        self.assertEqual((summary["league"], summary["farmers"]), ("v86", 0))
        self.assertEqual(summary["teachers_in_training"], [])
        self.assertEqual(
            summary["skill_map"],
            {str(i): skill for i, skill in enumerate(SEAT_SKILLS)},
        )
        self.assertEqual(summary["teacher_ids"], {"edge": BOT_EDGE, "hunter": BOT_HUNTER, "v5": BOT_V5, "v6": BOT_V6})
        self.assertEqual((summary["shell_rules"], summary["fire_guard"], summary["wasted_shot"]), ("platform", True, 0.05))
        self.assertEqual((summary["breadcrumb"], summary["breadcrumb_full"], summary["place_key"]), ("star", 0.1, "points"))
        self.assertIn("tank v8.6", text)
        self.assertIn("league=v86 farmers=0", text)
        self.assertIn("skill-map 0=shield 1=boost 2=pierce 3=cloak", text)
        self.assertIn("farmers=none", text)
        self.assertIn("seating=skill-tables", text)
        self.assertNotIn("seating=mixed", text)
        self.assertNotIn("seating=teacher-table", text)
        self.assertIn("breadcrumb=star breadcrumb_full=0.1 place_key=points", text)
        self.assertIn("Breadcrumb star (full 0.1). Place key points.", sample)
        self.assertIn("P is the official standings. The place bonus ranks on points alone", sample)
        self.assertIn("round 3/3 start  lr=", text)
        self.assertRegex(text, r"round 3/3 start .*center_coef=0\.1 ")


def _open_match(**kw) -> Match:
    """21×21 with a steel border and nothing inside. Tanks parked in the four inner corners."""
    kw.setdefault("max_ticks", 200)
    match = Match(seed=0, map_name="iron", **kw)
    for y in range(match.size):
        for x in range(match.size):
            edge = x in (0, match.size - 1) or y in (0, match.size - 1)
            match.tiles[y][x] = "s" if edge else "."
            match.hp_grid[y][x] = 0
    for tank, (x, y) in zip(match.tanks, ((1, 1), (19, 1), (19, 19), (1, 19))):
        _put(tank, x, y)
    return match


def _put(tank, x: int, y: int) -> None:
    tank.ux = x * CELL_UNITS + CELL_UNITS // 2
    tank.uy = y * CELL_UNITS + CELL_UNITS // 2


def _set_tile(match: Match, x: int, y: int, ch: str) -> None:
    match.tiles[y][x] = ch
    match.hp_grid[y][x] = {"b": 2, "m": 1}.get(ch, 0)


class ShellRuleTests(unittest.TestCase):
    """v8.4 platform shell rules: rules page plus the trace geometry in tank/v8/ricochet.py."""

    def test_step_matches_the_trace_geometry(self):
        from tank.v8 import ricochet as R

        ne, e = 1, 2
        cases = [
            # (rows around (1, 1), direction, bounces) -> (x, y, dir, bounces, outcome, struck)
            (["...", "..s", "..."], e, 0, (1, 1, e, 0, R.STOP, (2, 1))),
            (["...", "..b", "..."], e, 0, (1, 1, e, 0, R.STOP, (2, 1))),
            (["...", "...", "..."], e, 0, (2, 1, e, 0, R.FLY, None)),
            (["..b", "...", "..."], ne, 0, (1, 1, ne, 0, R.STOP, (2, 0))),
            (["..m", "...", "..."], ne, 0, (1, 1, ne, 0, R.STOP, (2, 0))),
            # Convex steel corner: reverse, stay in the cell.
            (["..s", "...", "..."], ne, 0, (1, 1, 5, 1, R.BOUNCE, None)),
            # Steel ahead and east (a wall to the east): mirror x, move north.
            (["..s", "..s", "..."], ne, 0, (1, 0, 7, 1, R.BOUNCE, None)),
            (["..s", "..b", "..."], ne, 1, (1, 0, 7, 2, R.BOUNCE, None)),
            # Steel ahead and north (a wall to the north): mirror y, move east.
            ([".ss", "...", "..."], ne, 0, (2, 1, 3, 1, R.BOUNCE, None)),
            # Both sides solid with steel among them: reverse in place.
            ([".b.", "..s", "..."], ne, 0, (1, 1, 5, 1, R.BOUNCE, None)),
            (["sss", "..s", "..."], ne, 0, (1, 1, 5, 1, R.BOUNCE, None)),
            # Both sides brick, diagonal open: gone, no tile struck (squeeze_sides damages both).
            ([".b.", "..b", "..."], ne, 0, (1, 1, ne, 0, R.STOP, None)),
            # One solid side deflects nothing.
            (["...", "..s", "..."], ne, 0, (2, 0, ne, 0, R.FLY, None)),
            ([".s.", "...", "..."], ne, 0, (2, 0, ne, 0, R.FLY, None)),
            # Third steel contact: the cap of 2 bounces.
            (["..s", "...", "..."], ne, 2, (1, 1, ne, 2, R.STOP, (2, 0))),
        ]
        for rows, direc, bounces, want in cases:
            rows = [row.ljust(3, ".") for row in rows]
            self.assertEqual(R.step(rows, 1, 1, direc, bounces), want, (rows, direc, bounces))
        self.assertEqual(R.tile_of(["..."], 5, 0), "s")
        self.assertEqual(R.tile_of(["..."], 0, -1), "s")

    def test_rank_plays_platform_shells_and_v82_modes_keep_v82(self):
        self.assertEqual(Match(seed=0, map_name="iron", max_ticks=5, reward_mode="rank").shell_rules, "platform")
        for mode in ("default", "locked", "place_only", "place_jacky"):
            self.assertEqual(Match(seed=0, map_name="iron", max_ticks=5, reward_mode=mode).shell_rules, "v8.2")
        self.assertEqual(
            Match(seed=0, map_name="iron", max_ticks=5, reward_mode="rank", shell_rules="v8.2").shell_rules, "v8.2"
        )
        with self.assertRaises(ValueError):
            Match(seed=0, map_name="iron", max_ticks=5, shell_rules="v9")

    def test_point_blank_diagonal_into_a_steel_corner_hits_the_shooter(self):
        for rules, hp_after in (("platform", MAX_HP - 1), ("v8.2", MAX_HP)):
            match = _open_match(shell_rules=rules)
            shooter = match.tanks[0]
            _put(shooter, 10, 10)
            _set_tile(match, 11, 9, "s")
            shooter.turret = 1
            _step(match, {0: [{"type": "fire"}]})
            self.assertEqual(shooter.hp, hp_after, rules)
            self.assertEqual(shooter.self_hits, 1 if rules == "platform" else 0, rules)
            self.assertEqual((shooter.shots, shooter.wasted), (1, 1), rules)
            self.assertTrue(any(e[0] == "hit_taken" for e in shooter.events) == (rules == "platform"), rules)
        match = _open_match(shell_rules="platform")
        shooter = match.tanks[0]
        _put(shooter, 10, 10)
        _set_tile(match, 11, 9, "s")
        shooter.turret = 1
        shooter.hp = 1
        _step(match, {0: [{"type": "fire"}]})
        self.assertEqual((shooter.alive, shooter.lives, shooter.suicides), (False, LIVES - 1, 1))
        self.assertEqual(sum(t.kills for t in match.tanks), 0)
        died = [h for h in match.highlights if h["type"] == "died"]
        self.assertEqual(died[0]["cause"], "own_shell")

    def test_steel_mirrors_diagonals_stops_straight_shots_and_brick_absorbs(self):
        match = _open_match(shell_rules="platform")
        shooter = match.tanks[0]
        _put(shooter, 5, 10)
        for y in range(1, 20):
            _set_tile(match, 9, y, "s")
        shooter.turret = 1
        _step(match, {0: [{"type": "fire"}]})
        shell = match.shells[0]
        self.assertEqual((shell.ux // CELL_UNITS, shell.uy // CELL_UNITS), (6, 9))
        for _ in range(3):
            _step(match)
        self.assertEqual((shell.ux // CELL_UNITS, shell.uy // CELL_UNITS, shell.direc, shell.bounces), (8, 6, 7, 1))

        for rules in ("platform", "v8.2"):
            match = _open_match(shell_rules=rules)
            shooter = match.tanks[0]
            _put(shooter, 5, 10)
            _set_tile(match, 9, 10, "b")
            shooter.turret = 2
            _step(match, {0: [{"type": "fire"}]})
            for _ in range(3):
                _step(match)
            self.assertEqual(match.hp_grid[10][9], 1, rules)
            if rules == "platform":
                self.assertEqual(match.shells, [])
                self.assertEqual(shooter.wasted, 1)
            else:
                self.assertEqual(match.shells[0].direc, 6)
                self.assertEqual(match.shells[0].bounces, 1)
            _set_tile(match, 9, 10, "s")
            match.shells.clear()
            shooter.fire_cd = 0
            _step(match, {0: [{"type": "fire"}]})
            for _ in range(3):
                _step(match)
            self.assertEqual(match.shells, [], rules)

    def test_platform_own_shell_hits_owner_only_after_a_bounce(self):
        match = _open_match(shell_rules="platform")
        owner = match.tanks[0]
        _put(owner, 10, 10)
        match._resolve_shell(Shell(owner.ux, owner.uy, 0, owner.seat, "std"))
        self.assertEqual(owner.hp, MAX_HP)
        match._resolve_shell(Shell(owner.ux, owner.uy, 0, owner.seat, "std", bounces=1))
        self.assertEqual(owner.hp, MAX_HP - 1)
        self.assertEqual(owner.hp_lost_win, 1)

    def test_clash_needs_two_owners_on_platform(self):
        for rules, survive in (("platform", True), ("v8.2", False)):
            match = _open_match(shell_rules=rules)
            a = Shell(10 * CELL_UNITS + 3, 10 * CELL_UNITS + 3, 2, 0, "std", fresh=False)
            b = Shell(10 * CELL_UNITS + 3, 10 * CELL_UNITS + 3, 6, 0, "std", fresh=False)
            match.shells = [a, b]
            match._clash()
            self.assertEqual((a.alive, b.alive), (survive, survive), rules)
            match = _open_match(shell_rules=rules)
            a = Shell(10 * CELL_UNITS + 3, 10 * CELL_UNITS + 3, 2, 0, "std", fresh=False)
            b = Shell(10 * CELL_UNITS + 3, 10 * CELL_UNITS + 3, 6, 1, "std", fresh=False)
            match.shells = [a, b]
            match._clash()
            self.assertEqual((a.alive, b.alive, a.scored, b.scored), (False, False, True, True), rules)

    def test_platform_pierce_is_the_next_shell_two_damage_one_block(self):
        match = _open_match(shell_rules="platform", loadouts=["pierce"] * 4)
        shooter, rival = match.tanks[0], match.tanks[1]
        _put(shooter, 5, 10)
        _put(rival, 9, 10)
        _set_tile(match, 7, 10, "b")
        shooter.pierce = 30
        shooter.turret = 2
        _step(match, {0: [{"type": "fire"}]})
        self.assertEqual(shooter.pierce, 0)
        for _ in range(3):
            _step(match)
        # Replay ee749840 t194: the break-through destroys a full brick.
        self.assertEqual((match.tiles[10][7], match.hp_grid[10][7]), (".", 0))
        self.assertEqual(rival.hp, MAX_HP - 2)
        self.assertEqual(shooter.wasted, 0)

        # Replay ee749840 t381 and t496: after the break-through, the next
        # block stops the shell and takes 1, as from a normal shell.
        for second, left in (("m", (".", 0)), ("b", ("b", 1))):
            match = _open_match(shell_rules="platform", loadouts=["pierce"] * 4)
            shooter, rival = match.tanks[0], match.tanks[1]
            _put(shooter, 5, 10)
            _put(rival, 9, 10)
            _set_tile(match, 7, 10, "m")
            _set_tile(match, 8, 10, second)
            shooter.pierce = 30
            shooter.turret = 2
            _step(match, {0: [{"type": "fire"}]})
            for _ in range(3):
                _step(match)
            self.assertEqual(match.tiles[10][7], ".", second)
            self.assertEqual((match.tiles[10][8], match.hp_grid[10][8]), left, second)
            self.assertEqual(rival.hp, MAX_HP, second)
            self.assertEqual(match.shells, [], second)

    def test_a_squeeze_between_two_breakables_takes_one_off_each(self):
        from tank.v8 import ricochet as R

        # Replays 58ceb87b t463 and ee749840 t6: a diagonal between two brick
        # sides stops, and both lose 1. With steel on a side neither is hurt.
        self.assertEqual(R.squeeze_sides([".b.", "..b", "..."], 1, 1, 1), [(2, 1), (1, 0)])
        self.assertEqual(R.squeeze_sides([".bw", "..m", "..."], 1, 1, 1), [(2, 1), (1, 0)])
        self.assertEqual(R.squeeze_sides([".s.", "..b", "..."], 1, 1, 1), [])
        self.assertEqual(R.squeeze_sides([".bb", "..b", "..."], 1, 1, 1), [])
        self.assertEqual(R.squeeze_sides([".b.", ".bb", "..."], 1, 1, 0), [])
        for rules, left in (("platform", (1, ".", 0)), ("v8.2", (2, "m", 1))):
            match = _open_match(shell_rules=rules)
            shooter = match.tanks[0]
            _put(shooter, 10, 10)
            _set_tile(match, 12, 9, "b")
            _set_tile(match, 11, 8, "m")
            _set_tile(match, 12, 8, "w")
            shooter.turret = 1
            _step(match, {0: [{"type": "fire"}]})
            for _ in range(3):
                _step(match)
            self.assertEqual((match.hp_grid[9][12], match.tiles[8][11], match.hp_grid[8][11]), left, rules)
            self.assertEqual(match.shells, [], rules)
            self.assertEqual((shooter.hp, shooter.wasted), (MAX_HP, 1), rules)

    def test_platform_shells_have_no_range(self):
        # Replays 58ceb87b and ee749840: four shells flew 25 to 32 cells.
        # On an open arena a diagonal ends at the third steel contact.
        from tank.v8 import ricochet as R

        match = _open_match(shell_rules="platform")
        shooter = match.tanks[0]
        _put(shooter, 1, 2)
        shooter.turret = 3
        path = {(x, y) for x, y, _ in R.trace(match.tiles, 1, 2, 3)}
        for tank, cell in zip(match.tanks[1:], ((10, 2), (2, 10), (15, 3))):
            self.assertNotIn(cell, path)
            _put(tank, *cell)
        _step(match, {0: [{"type": "fire"}]})
        shell = match.shells[0]
        ticks = 1
        while shell.alive:
            _step(match)
            ticks += 1
            self.assertLess(ticks, R.GUARD_STEPS)
        self.assertEqual(shell.flown, 36)
        self.assertGreater(shell.flown, SHELL_RANGE)
        self.assertEqual(shell.bounces, MAX_BOUNCES)
        self.assertEqual([t.hp for t in match.tanks], [MAX_HP] * 4)
        # The trace lists the ticks the shell is still flying; it stops on the next.
        self.assertEqual(len(R.trace(match.tiles, 1, 2, 3)) + 1, ticks)

    def test_wasted_shot_is_charged_at_the_window_close(self):
        match = _open_match(reward_mode="rank", wasted_shot=0.05, window=20, max_ticks=40)
        shooter, rival = match.tanks[0], match.tanks[1]
        _put(shooter, 5, 10)
        _put(rival, 8, 10)
        shooter.turret = 2
        _step(match, {0: [{"type": "fire"}]})
        for _ in range(3):
            _step(match)
        self.assertEqual(rival.hp, MAX_HP - 1)
        shooter.fire_cd = 0
        shooter.turret = 6
        _step(match, {0: [{"type": "fire"}]})
        # The platform calls a seat at most every MIN_ACT_GAP ticks.
        _step(match)
        shooter.fire_cd = 0
        # North: the shell reaches the wall before the window closes at 20.
        shooter.turret = 0
        _put(rival, 15, 3)
        _step(match, {0: [{"type": "fire"}]})
        while match.tick < 20:
            _step(match)
        self.assertEqual((shooter.shots, shooter.wasted), (3, 2))
        self.assertAlmostEqual(match.terms[0]["wasted"], -0.10)
        self.assertAlmostEqual(match.parts[0]["wasted"], -0.10)
        for seat in range(4):
            self.assertAlmostEqual(sum(match.terms[seat].values()), sum(match.parts[seat].values()), places=12)
        quiet = _open_match(reward_mode="rank", window=20, max_ticks=40)
        quiet.tanks[0].turret = 2
        _put(quiet.tanks[0], 5, 10)
        _step(quiet, {0: [{"type": "fire"}]})
        while quiet.tick < 20:
            _step(quiet)
        self.assertEqual(quiet.tanks[0].wasted, 1)
        self.assertEqual(quiet.terms[0]["wasted"], 0.0)


def _guard_obs(steel: list[tuple[int, int]], at=(10, 10), turret: int = 0) -> dict:
    match = _open_match(reward_mode="rank")
    shooter = match.tanks[0]
    _put(shooter, *at)
    shooter.turret = turret
    for x, y in steel:
        _set_tile(match, x, y, "s")
    match.begin()
    return match.observation(0)


def _random_obs(gen: random.Random) -> dict:
    match = _open_match(reward_mode="rank")
    density = gen.choice((0.1, 0.25, 0.4))
    for y in range(1, 20):
        for x in range(1, 20):
            if gen.random() < density:
                _set_tile(match, x, y, gen.choice("sssbmwg"))
    x, y = gen.randrange(1, 20), gen.randrange(1, 20)
    _set_tile(match, x, y, ".")
    _put(match.tanks[0], x, y)
    match.tanks[0].turret = gen.randrange(8)
    match.tanks[0].hull = gen.randrange(4)
    match.begin()
    return match.observation(0)


def _moving_obs(obs: dict, src, dest, frac: float, hull: int) -> dict:
    """``obs`` with the tank part way from ``src`` to ``dest``, as the platform reports it."""
    out = copy.deepcopy(obs)
    me = out["me"]
    me.update(moving=True, hull=hull, cell=list(dest))
    me["x"] = src[0] + 0.5 + (dest[0] - src[0]) * frac
    me["y"] = src[1] + 0.5 + (dest[1] - src[1]) * frac
    return out


TRACES = Path(__file__).resolve().parents[3] / "docs" / "tank" / "traces"


def _need_trace(path: Path) -> None:
    """Platform replay blobs live outside this train tree. Skip rather than fail closed."""
    if not Path(path).is_file():
        raise unittest.SkipTest(f"trace fixture is not in this tree: {Path(path).name}")


class PlatformReplayTests(unittest.TestCase):
    """The TEST-account matches of 2026-10-16 at 10:25 and 10:30 HKT (tip 2e509701829d)."""

    REPLAYS = {
        "58ceb87b-24ec-4b04-9d61-94549681742a": {"seat": 0, "steps": 948, "blocked": 132, "ricochets": 48, "pierce": 0},
        "ee749840-e787-4053-a34c-e6ad8f7d9b56": {"seat": 3, "steps": 753, "blocked": 84, "ricochets": 44, "pierce": 3},
    }

    def _check(self, job: str) -> dict:
        from tank.v8.replay_check import check, load

        path = TRACES / f"2026-10-16_test_v2_2e509701829d_{job}_replay.json"
        _need_trace(path)
        return check(load(path))

    def test_every_shell_tick_matches_the_simulator_step(self):
        for job, want in self.REPLAYS.items():
            out = self._check(job)
            c = out["counts"]
            self.assertEqual(out["mismatches"], [], job)
            self.assertEqual((out["rules_version"], out["simulation_version"]), ("rsi-tank-3.1", "rsi-tank-3.0"))
            self.assertEqual(c["step_match"], want["steps"], job)
            self.assertEqual(c["blocked_match"], want["blocked"], job)
            self.assertEqual(c.get("pierce_through", 0), want["pierce"], job)
            # Only diagonal shells reflect, and only with steel among A, X, Y.
            self.assertEqual(c["ricochet"], want["ricochets"], job)
            self.assertEqual(c["ricochet_straight"], 0, job)
            self.assertEqual(c["ricochet_steel_among_AXY"], c["ricochet"], job)
            self.assertNotIn("blocked_s_diagonal", c, job)
            self.assertEqual(c.get("clash_events_same_owner", 0), 0, job)
            self.assertEqual(c.get("hit_elsewhere", 0), 0, job)
            self.assertNotIn("vanished", c, job)
            for hit in out["self_hits"]:
                self.assertTrue(hit["bounces_before"] > 0 or hit["bounced_this_tick"], (job, hit))

    def test_blocks_lose_one_and_a_pierce_break_through_destroys(self):
        c = self._check("ee749840-e787-4053-a34c-e6ad8f7d9b56")["counts"]
        self.assertEqual(c["terrain_match_damage2"], 3)
        self.assertEqual((c["pierce_through_b_hp2"], c["pierce_through_m_hp1"]), (1, 2))
        self.assertEqual(c["ricochet_pierce"], 1)
        self.assertEqual(c["hit_pierce_damage2"], 1)
        self.assertEqual(c["pierce_blocked_b"], 2)
        # 47 struck blocks and the two sides of one squeeze; every terrain event is predicted.
        self.assertEqual((c["terrain_match_damage1"], c["squeeze"]), (49, 1))
        first = self._check("58ceb87b-24ec-4b04-9d61-94549681742a")["counts"]
        self.assertEqual((first["terrain_match_damage1"], first["squeeze"]), (47, 1))
        for counts in (c, first):
            events = sum(v for k, v in counts.items() if k.startswith(("terrain_damaged_", "terrain_destroyed_")))
            self.assertEqual(events, counts["terrain_match_damage1"] + counts.get("terrain_match_damage2", 0))
            self.assertNotIn("squeeze_mismatch", counts)

    def test_the_tip_wasted_its_shells_and_the_guard_masks_every_self_hit(self):
        for job, want in self.REPLAYS.items():
            out = self._check(job)
            mine = out["seats"][want["seat"]]
            self.assertLessEqual(mine.get("rival", 0), 2, job)
            self.assertGreater(mine["self"], 0, job)
            self.assertEqual(mine["self_masked_by_guard"], mine["self"], job)
            for seat, v in out["seats"].items():
                self.assertEqual(v.get("self_masked_by_guard", 0), v.get("self", 0), (job, seat))
            forfeit = out["result"]["forfeits"] or json.loads((TRACES / f"2026-10-16_test_v2_2e509701829d_{job}_job.json").read_text())["result"]["forfeits"]
            self.assertEqual([(f["seat"], f["reason"]) for f in forfeit], [(want["seat"], "budget_exhausted")], job)


def _shell_at(x: int, y: int, direc: int, owner: int, kind: str = "std") -> Shell:
    shell = Shell(x * CELL_UNITS + CELL_UNITS // 2, y * CELL_UNITS + CELL_UNITS // 2, direc, owner, kind)
    shell.fresh = False
    return shell


def _cell(obj) -> tuple[int, int]:
    return (obj.ux // CELL_UNITS, obj.uy // CELL_UNITS)


class PlatformEngineTests(unittest.TestCase):
    """Platform engine rules fitted on the 32 replays in docs/tank/traces (tank.v8.platform_check)."""

    def _shells(self, shells, tanks=()):
        match = _open_match(shell_rules="platform")
        self.assertTrue(match.platform)
        for tank, (x, y) in zip(match.tanks, ((1, 1), (19, 1), (19, 19), (1, 19))):
            _put(tank, x, y)
        for seat, ux, uy in tanks:
            match.tanks[seat].ux, match.tanks[seat].uy = ux, uy
        for t in match.tanks:
            t.tick_ux, t.tick_uy = t.ux, t.uy
        match.shells = list(shells)
        match._move_shells_platform()
        return match

    def test_rival_shells_meeting_at_the_half_step_cancel_before_the_box_hit(self):
        south, north = 4, 0
        a, b = _shell_at(10, 10, south, 0), _shell_at(10, 11, north, 1)
        match = self._shells([a, b], tanks=[(1, 10 * CELL_UNITS + 3, 11 * CELL_UNITS + 3)])
        self.assertEqual((a.alive, b.alive, match.tanks[1].hp), (False, False, MAX_HP))
        self.assertEqual([(sorted(s.owner for s in g), at) for g, at in match.clashes], [([0, 1], (10.5, 11.0))])
        # One owner's shells pass each other.
        a, b = _shell_at(10, 10, south, 0), _shell_at(10, 11, north, 0)
        match = self._shells([a, b])
        self.assertEqual((a.alive, b.alive, _cell(a), _cell(b), match.clashes), (True, True, (10, 11), (10, 10), []))

    def test_a_hull_within_half_a_cell_of_the_half_step_is_hit_before_the_clash(self):
        # Seat 1 at y = 11 + 1/6, just inside the end cell by the shared side (replay d7a5f7fb t780).
        south, north = 4, 0
        a, b = _shell_at(10, 10, south, 0), _shell_at(10, 11, north, 1)
        match = self._shells([a, b], tanks=[(1, 10 * CELL_UNITS + 3, 11 * CELL_UNITS + 1)])
        self.assertEqual((a.alive, a.hit, b.alive, _cell(b)), (False, {1}, True, (10, 10)))
        self.assertEqual(match.tanks[1].hp, MAX_HP - 1)
        self.assertEqual(match.clashes, [])
        # A tank swapping cells with the shell is hit at the half step too.
        a, b = _shell_at(10, 10, south, 0), _shell_at(10, 11, north, 1)
        match = self._shells([a, b], tanks=[(1, 10 * CELL_UNITS + 3, 10 * CELL_UNITS + 5)])
        self.assertEqual((a.hit, b.alive), ({1}, True))
        # A stationary hull is half a cell from the half-step point: no half-step hit.
        hull = match.tanks[1]
        _put(hull, 12, 12)
        for direc in range(8):
            self.assertFalse(match._shell_meets(hull, (13, 13), (12, 12), direc, box=False), direc)

    def test_end_cell_clash_is_for_flying_shells_and_cancelled_shells_spare_the_blocks(self):
        east, west, se, nw = 2, 6, 3, 7
        a, b = _shell_at(9, 10, east, 0), _shell_at(11, 10, west, 1)
        match = self._shells([a, b])
        self.assertEqual((a.alive, b.alive), (False, False))
        self.assertEqual([at for _, at in match.clashes], [(10.5, 10.5)])
        # A shell stopping in (10, 10) does not clash with one flying into it.
        a, b = _shell_at(10, 10, east, 0), _shell_at(9, 10, east, 1)
        match = _open_match(shell_rules="platform")
        _set_tile(match, 11, 10, "s")
        match.shells = [a, b]
        match._move_shells_platform()
        self.assertEqual((a.alive, b.alive, _cell(b), match.clashes), (False, True, (10, 10), []))
        # Two diagonals squeezed between the same two bricks meet at the corner:
        # rivals cancel there and the bricks keep their hp; one owner's both hit.
        for owners, hp in (((0, 1), 2), ((0, 0), 0)):
            match = _open_match(shell_rules="platform")
            _set_tile(match, 11, 10, "b")
            _set_tile(match, 10, 11, "b")
            match.shells = [_shell_at(10, 10, se, owners[0]), _shell_at(11, 11, nw, owners[1])]
            match._move_shells_platform()
            self.assertEqual((match.hp_grid[10][11], match.hp_grid[11][10]), (hp, hp), owners)
            self.assertEqual(len(match.clashes), owners[0] != owners[1])

    def test_the_tick_start_blocks_stop_every_shell_of_the_tick(self):
        # Two shells into one brick (hp 2) on one tick: both stop, the brick breaks.
        east, west = 2, 6
        match = _open_match(shell_rules="platform")
        _set_tile(match, 10, 10, "b")
        a, b = _shell_at(9, 10, east, 0), _shell_at(11, 10, west, 1)
        match.shells = [a, b]
        match._move_shells_platform()
        self.assertEqual((a.alive, b.alive, match.tiles[10][10]), (False, False, "."))

    def _goes(self, tick, cells, hulls, moving=()):
        match = _open_match(shell_rules="platform")
        match.tick = tick
        for seat, (x, y) in cells.items():
            _put(match.tanks[seat], x, y)
            match.tanks[seat].hull = hulls[seat]
            match.tanks[seat].queue = [{"type": "go"}]
        for seat, (x, y), direc in moving:
            t = match.tanks[seat]
            _put(t, x, y)
            t.move_dir = t.hull = direc
            t.move_speed = 2
            t.go_left = 2
            t.moving = True
            dx, dy = HEAD4[direc]
            t.ux -= dx * 2
            t.uy -= dy * 2
        match._execute()
        return match

    def test_two_gos_into_one_cell_go_in_seat_order_from_tick_mod_4(self):
        north, west = 0, 3
        for tick, winner in ((8, 0), (9, 1), (10, 0), (11, 0), (13, 1)):
            match = self._goes(tick, {0: (10, 11), 1: (11, 10)}, {0: north, 1: west})
            moved = [t.seat for t in match.tanks[:2] if t.go_left > 0]
            self.assertEqual(moved, [winner], tick)
            loser = match.tanks[1 - winner]
            self.assertEqual(loser.events, [["rejected", "go", "blocked_tank"]], tick)

    def test_a_go_into_the_cell_a_tank_leaves_this_tick_is_blocked(self):
        north = 0
        for tick in range(8, 12):
            match = self._goes(tick, {1: (10, 11)}, {1: north}, moving=[(0, (10, 9), north)])
            self.assertEqual((match.tanks[0].go_left, _cell(match.tanks[0])), (0, (10, 9)), tick)
            self.assertEqual(match.tanks[1].events, [["rejected", "go", "blocked_tank"]], tick)
        match = self._goes(8, {1: (10, 11)}, {1: north})
        self.assertGreater(match.tanks[1].go_left, 0)

    def test_an_empty_act_is_not_a_wait(self):
        """Called mid-move with no commands, the next call is 2 ticks on; a wait holds the hull to the move's end."""
        for reply, gap in (([], 2), ([{"type": "wait"}], 3)):
            match = _open_match(shell_rules="platform")
            _put(match.tanks[0], 10, 10)
            match.tanks[0].hull = 2
            calls = []
            while len(calls) < 3 and match.tick < 40:
                acting = match.begin()
                cmds = {}
                if 0 in acting:
                    calls.append((match.tick, match.tanks[0].go_left))
                    cmds = {0: [{"type": "go"}, {"type": "go"}] if len(calls) == 1 else reply}
                match.finish(cmds)
            (_, _), (second, left), (third, _) = calls
            self.assertGreaterEqual(left, 2 * 2, reply)
            self.assertEqual(third - second, gap, reply)

    def test_platform_check_has_no_mismatch_on_the_test_matches(self):
        from collections import Counter

        from tank.v8 import platform_check as pc

        for job in PlatformReplayTests.REPLAYS:
            stem = TRACES / f"2026-10-16_test_v2_2e509701829d_{job}"
            _need_trace(Path(f"{stem}_replay.json"))
            rep = pc.load_replay(Path(f"{stem}_replay.json"))
            tr = pc.load_training(Path(f"{stem}_training.jsonl"))
            c, bad = Counter(), []
            pc.check_shell_phase(rep, c, bad)
            pc.check_moves(rep, c, bad)
            pc.check_executor(rep, tr, c, bad)
            self.assertEqual(bad, [], job)
            self.assertFalse([k for k in c if k.endswith("_mismatch")], job)
            self.assertGreater(c["shell_phase_clash_ticks"], 10, job)
            self.assertGreater(c["move_ok"], 500, job)


def _outcomes(frame: dict) -> list:
    """A frame's shell and bomb events, as the viewer compares them across panes."""
    out = []
    for e in frame["events"]:
        t = e["type"]
        at = (round(float(e["x"]), 3), round(float(e["y"]), 3)) if e.get("x") is not None else None
        if t in ("shot", "ricochet", "blocked"):
            out.append((t, e["shell_id"], at, e.get("dir"), e.get("tile")))
        elif t == "clash":
            out.append((t, tuple(sorted(e["shell_ids"])), at))
        elif t == "hit":
            out.append((t, e.get("id"), e["target"], e["shooter"], e["damage"], e["source"], at))
        elif t == "shield_block":
            out.append((t, e["target"], e["absorbed"], at))
        elif t in ("bomb_placed", "explosion"):
            out.append((t, e["bomb_id"], at))
        elif t == "kill":
            out.append((t, e["victim"], tuple(e["killers"])))
    return sorted(out, key=repr)


class ViewerExportTests(unittest.TestCase):
    """tank.v8.viewer_export and tank/v8/viewer/index.html."""

    def test_the_shadow_matches_both_test_replays_frame_for_frame(self):
        from tank.v8 import viewer_export as ve

        for job in PlatformReplayTests.REPLAYS:
            path = TRACES / f"2026-10-16_test_v2_2e509701829d_{job}_replay.json"
            _need_trace(path)
            plat, shadow = ve.from_replay(path), ve.shadow(path)
            totals = shadow["result"]["totals"]
            self.assertEqual((totals["frames"], totals["diff_frames"], totals["call_mismatch"]), (len(plat["frames"]) - 1, 0, 0), job)
            self.assertGreater(totals["calls"], 300, job)
            for a, b in zip(plat["frames"], shadow["frames"], strict=True):
                self.assertEqual(a["tick"], b["tick"])
                self.assertEqual(sorted((s["id"], s["owner"], s["dir"], s.get("bounces") or 0) for s in a["shells"]), sorted((s["id"], s["owner"], s["dir"], s["bounces"]) for s in b["shells"]), (job, a["tick"]))
                self.assertEqual(_outcomes(a), _outcomes(b), (job, a["tick"]))

    def test_a_simulator_match_logs_every_shell_outcome_and_reads_back(self):
        import gzip

        from tank.v8 import viewer_export as ve

        doc = ve.from_sim(3, ["random", "random", "wait", "random"], ticks=200)
        self.assertEqual(doc["format"], ve.FORMAT)
        self.assertEqual([f["tick"] for f in doc["frames"]], list(range(201)))
        types = {e["type"] for f in doc["frames"] for e in f["events"]}
        self.assertTrue({"shot", "blocked"} <= types, types)
        self.assertNotIn("shell_end", types)
        for before, after in zip(doc["frames"], doc["frames"][1:]):
            launched = {s["id"] for s in before["shells"]} | {e["shell_id"] for e in after["events"] if e["type"] == "shot"}
            gone = launched - {s["id"] for s in after["shells"]}
            ended = {e["shell_id"] for e in after["events"] if e["type"] == "blocked"}
            ended |= {e["id"] for e in after["events"] if e["type"] == "hit"}
            ended |= {i for e in after["events"] if e["type"] == "clash" for i in e["shell_ids"]}
            self.assertEqual(gone - ended, set(), after["tick"])
        with tempfile.TemporaryDirectory() as tmp:
            path = ve.write(doc, "seed3", Path(tmp))
            back = json.loads(gzip.decompress(path.read_bytes()))
            index = json.loads((Path(tmp) / "index.json").read_text())
        self.assertEqual(back, json.loads(json.dumps(doc)))
        self.assertEqual([(e["file"], e["source"], e["frames"]) for e in index["traces"]], [("seed3.json.gz", "sim", 201)])

    def test_the_committed_viewer_data_is_listed_and_in_the_page_format(self):
        from tank.v8 import viewer_export as ve

        page = (ve.VIEWER / "index.html").read_text()
        self.assertIn(f'"{ve.FORMAT}"', page)
        _need_trace(ve.DATA / "index.json")
        index = json.loads((ve.DATA / "index.json").read_text())
        for entry in index["traces"]:
            self.assertTrue((ve.DATA / entry["file"]).exists(), entry["file"])
            if entry["source"] == "shadow":
                self.assertEqual((entry["totals"]["diff_frames"], entry["totals"]["call_mismatch"]), (0, 0), entry["file"])
        self.assertEqual(sorted(e["source"] for e in index["traces"]), ["platform", "platform", "shadow", "shadow", "sim"])


class FireGuardTests(unittest.TestCase):
    """v8.4 fire guard: no steel dud, no shot whose bounce comes back to this cell or the move's cell."""

    def test_guard_blocks_duds_and_bounce_backs_only(self):
        from tank.v8.actions import guarded_fire

        corner = _guard_obs([(11, 9)])
        self.assertEqual(guarded_fire(corner, 0, 1), [1, 0])
        self.assertEqual(guarded_fire(corner, 0, 2), [1, 1])
        # From the centre a diagonal runs into the map corner, reverses, and
        # comes back in 19 ticks; one row lower it mirrors twice and misses.
        self.assertEqual(guarded_fire(corner, 0, 3), [1, 0])
        self.assertEqual(guarded_fire(_guard_obs([], at=(10, 12)), 0, 3), [1, 1])
        dud = _guard_obs([(11, 10)])
        self.assertEqual(guarded_fire(dud, 0, 2), [1, 0])
        far = _guard_obs([(14, 10)])
        self.assertEqual(guarded_fire(far, 0, 2), [1, 1])
        far_corner = _guard_obs([(12, 8)])
        self.assertEqual(guarded_fire(far_corner, 0, 1), [1, 0])
        brick = _guard_obs([])
        brick["map"] = [row[:11] + "b" + row[12:] if i == 10 else row for i, row in enumerate(brick["map"])]
        self.assertEqual(guarded_fire(brick, 0, 2), [1, 1])
        # A pierce shell breaks through the brick at (11, 9), reverses off the
        # steel corner at (12, 8), and comes back through the opened cell.
        pierce = _guard_obs([(12, 8)])
        pierce["map"] = [row[:11] + "b" + row[12:] if i == 9 else row for i, row in enumerate(pierce["map"])]
        self.assertEqual(guarded_fire(pierce, 0, 1), [1, 1])
        pierce["me"]["pierce"] = True
        self.assertEqual(guarded_fire(pierce, 0, 1), [1, 0])
        # Steel at (9, 9) and (9, 10): a north-west shot mirrors into (10, 9),
        # the cell a move north heads to, and never re-enters (10, 10).
        mirror = _guard_obs([(9, 9), (9, 10)])
        self.assertEqual(guarded_fire(mirror, 0, 7), [1, 1])
        self.assertEqual(guarded_fire(mirror, 1, 7), [1, 0])
        self.assertEqual(guarded_fire(mirror, 3, 7), [1, 1])
        # Mid-move the shell leaves the cell holding the hull's center at the
        # fire tick, not me.cell. A third of the way east with the turret
        # already north-east, the fire runs this tick from (10, 10), hits the
        # (11, 9) corner and comes back. Behind an aim it runs a tick later,
        # past halfway, from (11, 10), and misses the corner.
        early = _moving_obs(corner, (10, 10), (11, 10), 1 / 3, 1)
        late = _moving_obs(corner, (10, 10), (11, 10), 2 / 3, 1)
        self.assertEqual(guarded_fire(early, 0, 1), [1, 1])
        self.assertEqual(guarded_fire(late, 0, 1), [1, 1])
        early["me"]["turret"] = 1
        self.assertEqual(guarded_fire(early, 0, 1), [1, 0])
        late["me"]["turret"] = 1
        self.assertEqual(guarded_fire(late, 0, 1), [1, 1])
        cooling = _guard_obs([])
        cooling["me"]["fireCd"] = 3
        self.assertEqual(guarded_fire(cooling, 0, 2), [1, 0])
        blind = {k: v for k, v in corner.items() if k != "_map"}
        self.assertEqual(guarded_fire(dict(blind, map=None), 0, 1), [1, 1])
        turret = int(corner["me"]["turret"])
        self.assertNotIn({"type": "fire"}, commands_from_heads(corner, 0, 1, 1, 0, fire_guard=True))
        self.assertIn({"type": "fire"}, commands_from_heads(corner, 0, 1, 1, 0))
        self.assertIn({"type": "fire"}, commands_from_heads(corner, 0, 2, 1, 0, fire_guard=True))
        self.assertEqual(turret, 0)

    def test_v82_decisions_are_stationary_so_the_shot_cell_is_me_cell(self):
        from tank.v8.actions import _cell_of_me, _shot_cell

        gen = random.Random(4)
        match = Match(seed=4, max_ticks=300, reward_mode="default")
        self.assertEqual(match.engine, "v8.2")
        seen = 0
        while not match.finished and match.tick < match.max_ticks:
            decisions = {}
            for seat in match.begin():
                obs = match.observation(seat)
                self.assertFalse(obs["me"]["moving"])
                self.assertEqual(_shot_cell(obs), _cell_of_me(obs))
                seen += 1
                decisions[seat] = [gen.choice(({"type": "go"}, {"type": "turn", "side": "left"}, {"type": "fire"}))]
            match.finish(decisions)
        self.assertGreater(seen, 100)

    def test_platform_calls_come_mid_move_and_every_shot_leaves_from_a_predicted_cell(self):
        from tank.v8.actions import _shot_cells

        gen = random.Random(4)
        match = Match(seed=4, max_ticks=600, reward_mode="rank")
        self.assertEqual(match.engine, "platform")
        moving = fired = 0
        pending = {}
        while not match.finished and match.tick < match.max_ticks:
            decisions = {}
            for seat in match.begin():
                obs = match.observation(seat)
                tank = match.tanks[seat]
                moving += bool(obs["me"]["moving"])
                aim = gen.randrange(8)
                plan = [{"type": "skill"}] if gen.random() < 0.3 else []
                if aim != obs["me"]["turret"]:
                    plan.append({"type": "aim", "dir": aim})
                plan.append({"type": "fire"})
                plan += [{"type": "turn", "side": gen.choice(("left", "right"))}] * gen.randrange(3) + [{"type": "go"}]
                pending[seat] = (set(_shot_cells(obs, aim)), tank.shots)
                decisions[seat] = plan
            match.finish(decisions)
            for seat, (cells, shots) in list(pending.items()):
                tank = match.tanks[seat]
                if tank.shots > shots:
                    self.assertIn(tank.tick_cell, cells, (match.tick, seat))
                    fired += 1
                    del pending[seat]
        self.assertGreater(moving, 100)
        self.assertGreater(fired, 100)

    def test_js_guard_step_and_commands_match_python(self):
        from tank.v8 import ricochet as R
        from tank.v8.actions import guarded_fire

        gen = random.Random(20261016)
        obs_list = [_random_obs(gen) for _ in range(40)]
        obs_list += [_guard_obs([(11, 9)]), _guard_obs([(9, 9), (9, 10)]), _guard_obs([(11, 10)])]
        for obs in obs_list[:12]:
            cx, cy = obs["me"]["cell"]
            hull = gen.randrange(4)
            dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[hull]
            obs_list.append(_moving_obs(obs, (cx, cy), (cx + dx, cy + dy), gen.choice((1 / 3, 2 / 3)), hull))
        plain = len(obs_list)
        for obs in obs_list[:24]:
            obs = copy.deepcopy(obs)
            obs["me"]["pierce"] = True
            obs_list.append(obs)
        rows, want = [], []
        for obs in obs_list:
            for move in range(5):
                for aim in range(8):
                    rows.append({"kind": "guard", "obs": obs, "move": move, "aim": aim})
                    want.append(guarded_fire(obs, move, aim))
        steps, step_want = [], []
        for obs in obs_list[:20]:
            for _ in range(10):
                x, y, d, b = gen.randrange(21), gen.randrange(21), gen.randrange(8), gen.randrange(3)
                steps.append({"kind": "step", "rows": obs["map"], "x": x, "y": y, "d": d, "b": b})
                nx, ny, nd, nb, out, struck = R.step(obs["map"], x, y, d, b)
                code = {R.FLY: 0, R.BOUNCE: 1, R.STOP: 2}[out]
                step_want.append([nx, ny, nd, nb, code] + (list(struck) if struck else []))
        cmd_rows, cmd_want = [], []
        for obs in obs_list:
            for _ in range(6):
                heads = (gen.randrange(5), gen.randrange(8), gen.randrange(2), gen.randrange(3))
                cmd_rows.append({"kind": "commands", "obs": obs, "move": heads[0], "aim": heads[1], "fire": heads[2], "util": heads[3]})
                cmd_want.append(commands_from_heads(obs, *heads, fire_guard=True))
        torch.manual_seed(0)
        src = render_module(DecisionNet(feature_dim(), 4), "shield", fire_guard=True)
        with tempfile.TemporaryDirectory() as tmp:
            got = run_js(src, rows + steps + cmd_rows, Path(tmp))
        self.assertEqual(got[: len(rows)], want)
        self.assertEqual(got[len(rows) : len(rows) + len(steps)], step_want)
        self.assertEqual(got[len(rows) + len(steps) :], cmd_want)
        self.assertGreater(sum(1 for w in want if w == [1, 0]), 20)
        self.assertGreater(sum(1 for w in want if w == [1, 1]), 200)
        per_obs = 5 * 8
        pierce_flips = sum(
            want[i * per_obs + k] != want[(plain + i) * per_obs + k] for i in range(24) for k in range(per_obs)
        )
        self.assertGreater(pierce_flips, 0)

    def test_js_act_does_not_fire_into_a_bounce_back(self):
        torch.manual_seed(1)
        net = DecisionNet(feature_dim(), 8)
        with torch.no_grad():
            net.aim.bias.zero_()
            net.aim.bias[1] = 50.0
            net.fire.bias.copy_(torch.tensor([0.0, 50.0]))
        obs = _guard_obs([(11, 9)])
        with tempfile.TemporaryDirectory() as tmp:
            on = run_js(render_module(net, "shield", fire_guard=True), [{"kind": "act", "obs": obs}], Path(tmp) / "on")[0]
            off = run_js(render_module(net, "shield"), [{"kind": "act", "obs": obs}], Path(tmp) / "off")[0]
        self.assertIn({"type": "aim", "dir": 1}, on["commands"])
        self.assertNotIn({"type": "fire"}, on["commands"])
        self.assertIn({"type": "fire"}, off["commands"])

    def test_fire_is_drawn_after_move_and_aim_and_the_stored_mask_is_exact(self):
        from tank.v8.model import head_logp
        from tank.v8.train import sample_heads

        torch.manual_seed(2)
        net = DecisionNet(feature_dim(), 8)
        with torch.no_grad():
            net.fire.bias.copy_(torch.tensor([0.0, 3.0]))
        obs = _guard_obs([(11, 9)])
        feat = encode_obs(obs)
        seen = []

        def never(move, aim):
            seen.append((move, aim))
            return [1, 0]

        for _ in range(30):
            actions, logp, _value, ok = sample_heads(net, feat, masks(obs), "cpu", False, fire_mask=never)
            self.assertTrue(ok)
            self.assertEqual(actions["fire"], 0)
            self.assertEqual(seen[-1], (actions["move"], actions["aim"]))
            stored = dict(masks(obs), fire=[1, 0])
            with torch.no_grad():
                out = net(torch.tensor([feat], dtype=torch.float32))
                want = sum(
                    float(head_logp(out[h], torch.tensor([stored[h]], dtype=torch.float32), torch.tensor([actions[h]]))[0])
                    for h in ("move", "aim", "fire", "util")
                )
            self.assertAlmostEqual(logp, want, places=5)
        fired = [sample_heads(net, feat, masks(obs), "cpu", False)[0]["fire"] for _ in range(30)]
        self.assertGreater(sum(fired), 15)

        import tank.v8.train as train_mod

        args = parse_args(["--smoke", "--ticks", "120", "--skip-frozen"])
        apply_defaults(args)
        self.assertTrue(args.fire_guard)
        nets = [DecisionNet(feature_dim(), 8) for _ in range(8)]
        for n in nets:
            with torch.no_grad():
                n.fire.bias.copy_(torch.tensor([0.0, 3.0]))
        calls = []
        orig_guard = train_mod.guarded_fire

        def spy(obs, move, aim, fire=None):
            out = orig_guard(obs, move, aim, fire)
            calls.append((move, aim, out))
            return out

        train_mod.guarded_fire = spy
        try:
            traj, _stats = play_round(nets, None, random.Random(3), args, "cpu", False, groups=[[0, 1, 2, 3]])
        finally:
            train_mod.guarded_fire = orig_guard
        trs = [tr for i in range(4) for tr in traj[i]]
        self.assertTrue(trs)
        self.assertTrue(calls)
        self.assertTrue(any(out == [1, 0] for _m, _a, out in calls))
        for tr in trs:
            if tr.mask_fire[1] == 0:
                self.assertEqual(tr.fire, 0)
        for i in range(4):
            for tr in traj[i]:
                with torch.no_grad():
                    out = nets[i](torch.tensor([tr.feat], dtype=torch.float32))
                total = 0.0
                for head, act, mask in (
                    ("move", tr.move, tr.mask_move),
                    ("aim", tr.aim, tr.mask_aim),
                    ("fire", tr.fire, tr.mask_fire),
                    ("util", tr.util, tr.mask_util),
                ):
                    lp, _ = head_logp(out[head], torch.tensor([mask], dtype=torch.float32), torch.tensor([act]))
                    total += float(lp[0])
                self.assertAlmostEqual(total, tr.logp, places=4)

    def test_flags_default_by_reward_and_reproduce_v83(self):
        rank = parse_args(["--full"])
        apply_defaults(rank)
        self.assertEqual((rank.shell_rules, rank.fire_guard, rank.wasted_shot), ("platform", True, 0.0))
        v88 = parse_args(["--full", "--curriculum", "v88"])
        apply_defaults(v88)
        self.assertEqual(v88.wasted_shot, 0.05)
        legacy = parse_args(["--full", "--reward", "default"])
        apply_defaults(legacy)
        self.assertEqual((legacy.shell_rules, legacy.fire_guard, legacy.wasted_shot), ("v8.2", False, 0.0))
        v83 = parse_args(["--full", "--shell-rules", "v8.2", "--fire-guard", "off", "--wasted-shot", "0", "--hidden", "256"])
        apply_defaults(v83)
        self.assertEqual((v83.shell_rules, v83.fire_guard, v83.wasted_shot, v83.hidden), ("v8.2", False, 0.0, 256))
        on = parse_args(["--full", "--shell-rules", "v8.2", "--fire-guard", "on"])
        apply_defaults(on)
        self.assertTrue(on.fire_guard)
        with self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--wasted-shot", "-1"]))


class RuntimeTests(unittest.TestCase):
    """v8.4 export: typed-array forward, shortest float32 weights."""

    def test_compact_weights_are_the_exact_float32_parameters(self):
        from tank.v8.export_js import float32_decimal, to_float32

        torch.manual_seed(5)
        net = DecisionNet(feature_dim(), 24)
        full = render_module(net, "boost", compact=False)
        compact = render_module(net, "boost")
        self.assertLess(len(compact), 0.7 * len(full))
        body = re.search(r'"fc1.weight": \[([^\]]*)\]', compact).group(1).split(",")
        want = net.fc1.weight.detach().reshape(-1).tolist()
        self.assertEqual(len(body), len(want))
        self.assertTrue(all(to_float32(float(text)) == value for text, value in zip(body, want)))
        for v in (0.0, -0.0, 1e-30, 3.4e38, to_float32(0.1), to_float32(-0.0123456789)):
            v = to_float32(v)
            self.assertEqual(to_float32(float(float32_decimal(v))), v)
            self.assertEqual(math.copysign(1.0, to_float32(float(float32_decimal(v)))), math.copysign(1.0, v))
        self.assertEqual(float32_decimal(float("nan")), "NaN")
        self.assertEqual(float32_decimal(float("-inf")), "-Infinity")
        gen = random.Random(2)
        vectors = [[gen.uniform(-1, 1) for _ in range(feature_dim())] for _ in range(3)]
        rows = [{"kind": "forward", "x": vec} for vec in vectors]
        with tempfile.TemporaryDirectory() as tmp:
            a = run_js(full, rows, Path(tmp) / "full")
            b = run_js(compact, rows, Path(tmp) / "compact")
        self.assertEqual(a, b)

    def test_a_nan_weight_loads_and_waits(self):
        torch.manual_seed(0)
        net = DecisionNet(feature_dim(), 8)
        with torch.no_grad():
            net.fc2.weight[1, 2] = float("nan")
        match = Match(seed=1, map_name="iron", max_ticks=5)
        match.begin()
        obs = match.observation(0)
        obs["first"] = True
        with tempfile.TemporaryDirectory() as tmp:
            got = run_js(render_module(net, "pierce"), [{"kind": "act", "obs": obs}], Path(tmp))[0]
        self.assertEqual(got["commands"], [{"type": "wait"}])
        self.assertNotIn("loadout", got)

    def test_tapered_and_square_trunks_forward_parity_and_round_trip(self):
        match = Match(seed=3, map_name="arena", max_ticks=5, reward_mode="rank")
        match.begin()
        gen = random.Random(9)
        vectors = [[gen.uniform(-1, 1) for _ in range(feature_dim())] for _ in range(3)]
        vectors.append(encode_obs(match.observation(0)))
        for hidden, stored in (((256, 128), [256, 128]), (128, 128), ((96, 96), 96)):
            torch.manual_seed(20261015)
            net = DecisionNet(feature_dim(), hidden)
            with tempfile.TemporaryDirectory() as tmp:
                self.assertLessEqual(check_forward(net, vectors, Path(tmp)), 1e-5, hidden)
            blobs = json.loads(json.dumps(export_state(net)))
            self.assertEqual(blobs["hidden"], stored)
            back = load_state(blobs)
            self.assertEqual(back.hidden, net.hidden)
            for name, tensor in net.state_dict().items():
                self.assertTrue(torch.equal(back.state_dict()[name], tensor), (hidden, name))


DENSE_LINEAR = r"""function linear(x, L) {
  if (!L || !x || x.length !== L.cols) return null;
  var rows = L.rows, cols = L.cols, w = L.w, b = L.b;
  var y = new Array(rows);
  for (var i = 0, base = 0; i < rows; i++, base += cols) {
    var s = b[i];
    for (var j = 0; j < cols; j++) s += w[base + j] * x[j];
    if (s - s !== 0) return null;
    y[i] = s;
  }
  return y;
}
"""
TIP_REF = "origin/cursor/tank-v8-2-best-tip-hold-6e1a:tank/runscript.js"
TIP_SHA256 = "2e509701829d66febd1656030c1eafd9cff029724718f69e2195f9bb6bdb57e2"


def _dense_runtime(src: str) -> str:
    out = re.sub(r"function linear\(x, L\) \{.*?\n\}\n", lambda _: DENSE_LINEAR, src, count=1, flags=re.S)
    assert out != src
    return out


def _tip_source() -> str | None:
    import subprocess

    proc = subprocess.run(["git", "show", TIP_REF], cwd=TRACES.parents[2], capture_output=True)
    if proc.returncode != 0 or hashlib.sha256(proc.stdout).hexdigest() != TIP_SHA256:
        return None
    return proc.stdout.decode("utf-8")


class BudgetTests(unittest.TestCase):
    """v8.4 size cut: the 348 -> 128 -> 128 trunk, the zero-skipping runtime, and the seat CPU projection."""

    def test_default_trunk_and_parameter_count(self):
        from tank.v8.constants import HIDDEN

        self.assertEqual(feature_dim(), 348)
        self.assertEqual(HIDDEN, (128, 128))
        net = DecisionNet(feature_dim())
        self.assertEqual(net.hidden, 128)
        self.assertEqual((tuple(net.fc1.weight.shape), tuple(net.fc2.weight.shape)), ((128, 348), (128, 128)))
        self.assertEqual(tuple(net.move.weight.shape), (5, 128))
        self.assertEqual(param_count(348, HIDDEN), 64_151)
        self.assertEqual(param_count(348, (160, 128)), 79_415)
        self.assertEqual(param_count(348, (256, 128)), 125_207)
        self.assertEqual(param_count(348, 256), 161_047)
        self.assertLess(param_count(348, HIDDEN), param_count(348, 256) / 2)
        for hidden in (64, 128, 256, (256, 128), (192, 96)):
            params = sum(p.numel() for p in DecisionNet(feature_dim(), hidden).parameters())
            self.assertEqual(params, param_count(feature_dim(), hidden), hidden)
        for h in (64, 128, 256):
            self.assertEqual(param_count(348, h), h * h + 373 * h + 23)
        self.assertEqual((hidden_text(HIDDEN), hidden_text(256), hidden_text((256, 128))), ("128", "256", "256,128"))

    def test_verdict_scales_every_limit_by_the_platform_factor_and_load(self):
        from tank.v8.budget import SCALE, verdict
        from tank.v8.constants import LOAD_FACTOR, MAX_ACTS, PLATFORM_QUICKJS_FACTOR, SEAT_CPU_S, SOURCE_BYTES

        self.assertEqual(MAX_ACTS, 600)
        self.assertAlmostEqual(SCALE, PLATFORM_QUICKJS_FACTOR * LOAD_FACTOR)
        self.assertEqual((PLATFORM_QUICKJS_FACTOR, LOAD_FACTOR), (3.2, 1.5))
        ok = verdict(2**20, 50.0, 1.0, 5.0)
        self.assertTrue(ok["ok"])
        self.assertAlmostEqual(ok["seat_s"], (50.0 + 1.0 * 600) * SCALE / 1000.0)
        edge_ms = SEAT_CPU_S * 1000.0 / SCALE / MAX_ACTS
        self.assertTrue(verdict(0, 0.0, edge_ms * 0.99, 1.0)["checks"]["seat"])
        self.assertFalse(verdict(0, 0.0, edge_ms * 1.01, 1.0)["checks"]["seat"])
        self.assertFalse(verdict(SOURCE_BYTES + 1, 0.0, 0.0, 0.0)["checks"]["source"])
        self.assertFalse(verdict(0, 420.0, 0.0, 0.0)["checks"]["init"])
        self.assertFalse(verdict(0, 0.0, 0.0, 42.0)["checks"]["act"])
        self.assertTrue(verdict(0, 0.0, 0.0, 42.0, scale=1.0)["checks"]["act"])

    def test_measure_runs_a_module_and_counts_its_weights(self):
        from tank.v8.budget import measure, observations

        torch.manual_seed(0)
        net = DecisionNet(feature_dim(), 8)
        src = render_module(net, "shield", fire_guard=True)
        r = measure(src, observations(6), engines=("node",), label="h8")
        self.assertEqual(r["params"], sum(p.numel() for p in net.parameters()))
        self.assertEqual(r["source_bytes"], len(src.encode("utf-8")))
        self.assertEqual((r["engine"], r["calibrated"], r["obs"]), ("node", False, 6))
        self.assertTrue(r["ok"])
        self.assertGreater(r["engines"]["node"]["mean_act_ms"], 0.0)

    def test_recorded_calls_are_the_tip_inputs_before_the_budget_ran_out(self):
        from tank.v8.budget import recorded_observations, recorded_traces

        _need_trace(TRACES / "2026-10-16_test_v2_2e509701829d_58ceb87b-24ec-4b04-9d61-94549681742a_training.jsonl")
        traces = recorded_traces(TRACES)
        self.assertEqual([t["job_id"][:8] for t in traces], ["58ceb87b", "ee749840"])
        self.assertEqual([len(t["calls"]) for t in traces], [171, 142])
        self.assertEqual([t["seat"] for t in traces], [0, 3])
        self.assertEqual({t["source_hash"] for t in traces}, {TIP_SHA256})
        self.assertEqual([(t["forfeit"]["reason"], t["forfeit"]["tick"]) for t in traces], [("budget_exhausted", 785), ("budget_exhausted", 663)])
        self.assertEqual(len(recorded_observations(TRACES)), 313)

    def test_zero_skipping_runtime_picks_the_dense_actions_and_saturation_fills_the_trunk(self):
        from tank.v8.budget import recorded_observations, saturate

        _need_trace(TRACES / "2026-10-16_test_v2_2e509701829d_58ceb87b-24ec-4b04-9d61-94549681742a_training.jsonl")
        calls = recorded_observations(TRACES)
        rows = [{"kind": "act", "obs": o} for o in calls]
        x = []
        seen = None
        for o in calls:
            seen = o.get("map") or seen
            x.append(encode_obs(o if o.get("map") else dict(o, map=seen)))
        x = torch.tensor(x)
        nonzero = (x != 0).sum(1)
        self.assertLess(float(nonzero.float().mean()), 0.25 * feature_dim())
        self.assertLessEqual(int(nonzero.max()), 110)
        for saturated in (False, True):
            torch.manual_seed(20261015)
            net = DecisionNet(feature_dim())
            if saturated:
                saturate(net)
            with torch.no_grad():
                # Random heads rarely pick fire; the fire path must run.
                net.fire.weight[1].copy_(net.fire.weight[0])
                net.fire.bias.copy_(torch.tensor([0.0, 4.0]))
            with torch.no_grad():
                h1 = torch.relu(net.fc1(x))
                h2 = net.trunk(x)
            if saturated:
                self.assertTrue(bool((h1 > 0).all()) and bool((h2 > 0).all()))
            else:
                self.assertLess(float((h2 > 0).float().mean()), 0.75)
            src = render_module(net, "shield", fire_guard=True)
            with tempfile.TemporaryDirectory() as tmp:
                sparse = run_js(src, rows, Path(tmp) / "sparse")
                dense = run_js(_dense_runtime(src), rows, Path(tmp) / "dense")
            self.assertEqual(sparse, dense, saturated)
            self.assertTrue(any({"type": "fire"} in r["commands"] for r in sparse))

    def test_tip_weights_on_this_runtime_replay_every_recorded_action(self):
        import subprocess

        from tank.v8.budget import recorded_traces

        tip = _tip_source()
        if tip is None:
            self.skipTest(f"{TIP_REF} is not fetched")
        dump = "const vm = require('vm'); const ctx = vm.createContext({}); vm.runInContext(require('fs').readFileSync(0, 'utf8'), ctx); process.stdout.write(vm.runInContext('JSON.stringify(WEIGHTS)', ctx));"
        weights = json.loads(subprocess.run(["node", "-e", dump], input=tip, capture_output=True, text=True, check=True).stdout)
        net = DecisionNet(feature_dim(), 256)
        net.load_state_dict({k: torch.tensor(weights[k]).reshape(weights[k + "_shape"]) for k in net.state_dict()})
        src = render_module(net, "shield")
        self.assertLess(len(src.encode("utf-8")), 0.6 * len(tip.encode("utf-8")))
        for trace, path in zip(recorded_traces(TRACES), sorted(TRACES.glob("*_training.jsonl"))):
            recorded = [json.loads(line) for line in path.read_text().splitlines()]
            want = [r["action"] for r in recorded if "step" in r and not r["fault"]]
            with tempfile.TemporaryDirectory() as tmp:
                got = run_js(src, [{"kind": "act", "obs": o} for o in trace["calls"]], Path(tmp))
            self.assertEqual(got, want, trace["job_id"])

    def test_calibration_reproduces_the_platform_factor(self):
        try:
            import quickjs  # noqa: F401
        except ImportError:
            self.skipTest("quickjs is not installed")
        from tank.v8.budget import calibrate
        from tank.v8.constants import PLATFORM_QUICKJS_FACTOR

        tip = _tip_source()
        if tip is None:
            self.skipTest(f"{TIP_REF} is not fetched")
        _need_trace(TRACES / "2026-10-16_test_v2_2e509701829d_58ceb87b-24ec-4b04-9d61-94549681742a_training.jsonl")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tip.js"
            path.write_text(tip)
            rows = calibrate(path, TRACES, reps=1)
            with self.assertRaises(SystemExit):
                stranger = Path(tmp) / "other.js"
                stranger.write_text(tip + "\n")
                calibrate(stranger, TRACES, reps=1)
        self.assertEqual([r["calls"] for r in rows], [171, 142])
        factors = [r["factor"] for r in rows]
        # CPU timing on a shared runner; the recorded factors are 2.65 and 3.17.
        for f in factors:
            self.assertGreater(f, 1.5)
            self.assertLess(f, 6.0)
        self.assertLess(max(factors), PLATFORM_QUICKJS_FACTOR * 1.6)


def _rearm_star_path(match: Match) -> None:
    """After a test edits tiles or teleports tanks, restart the breadcrumb from here."""
    match.open_version += 1
    grid = match._star_path_grid()
    for tank in match.tanks:
        tank.path_mark = match._star_path_dist(tank, grid)


def _greedy_walk(rows, start, dist) -> int | None:
    """Steps a walker takes always stepping to a neighbour with a smaller ``dist``. None when stuck."""
    cur, steps = start, 0
    while dist(cur) > 0:
        nxt = None
        for dx, dy in HEAD4:
            cell = (cur[0] + dx, cur[1] + dy)
            d = dist(cell)
            if rows[cell[1]][cell[0]] in PASSABLE and d is not None and d < dist(cur):
                nxt = cell
                break
        if nxt is None:
            return None
        cur, steps = nxt, steps + 1
    return steps


class StarContestTests(unittest.TestCase):
    """v8.5: the star-path breadcrumb and the points-only place reward."""

    def test_path_breadcrumb_has_no_dead_end_on_the_platform_maps(self):
        """A Manhattan walk to (10, 10) sticks from 208 of 256 spawns. Every path step closes a cell."""
        from tank.v8.arena import platform_maps, transpose

        maps = [m for rows in platform_maps() for m in (list(rows), transpose(list(rows)))]
        stuck_manhattan = 0
        detours = 0
        for rows in maps:
            sites = [c for c in STAR_CELLS if rows[c[1]][c[0]] in PASSABLE]
            field = path_field(rows, sites)
            for x, y in sites:
                self.assertTrue(all(path_field(rows, [(x, y)])[sy][sx] >= 0 for sx, sy in SPAWN_CELLS))
            for sx, sy in SPAWN_CELLS:
                d = field[sy][sx]
                self.assertGreater(d, 0)
                self.assertLessEqual(d, PATH_FAR)
                self.assertEqual(_greedy_walk(rows, (sx, sy), lambda c: field[c[1]][c[0]] if field[c[1]][c[0]] >= 0 else None), d)
                if _greedy_walk(rows, (sx, sy), lambda c: abs(c[0] - 10) + abs(c[1] - 10)) is None:
                    stuck_manhattan += 1
                if d > min(abs(sx - x) + abs(sy - y) for x, y in sites):
                    detours += 1
        self.assertEqual(len(maps) * len(SPAWN_CELLS), 256)
        self.assertEqual(stuck_manhattan, 208)
        self.assertEqual(detours, 56)

    def test_path_field_walks_open_tiles_only(self):
        rows = ["sssss", "s...s", "s.s.s", "s.w.s", "sssss"]
        field = path_field(rows, [(1, 1)])
        self.assertEqual(field[3][3], 4)
        self.assertEqual(field[2][2], -1)
        self.assertEqual(field[3][2], -1)
        self.assertEqual(path_field(rows, [(2, 2)]), [[-1] * 5 for _ in range(5)])
        self.assertEqual(path_field(["s.gs"], [(1, 0)])[0], [-1, 0, 1, -1])

    def test_star_path_pays_the_detour_not_the_manhattan_step(self):
        """In a pocket the step toward the star is away from it on foot."""
        m = _open_match(max_ticks=30, reward_mode="rank", breadcrumb="star", center_coef=0.5)
        for x in range(7, 14):
            _set_tile(m, x, 4, "s")
        for y in range(4, 7):
            _set_tile(m, 7, y, "s")
            _set_tile(m, 13, y, "s")
        m.pickups.append(Pickup("star", *_center((10, 2))))
        seat = 0
        _put(m.tanks[seat], 10, 6)
        _rearm_star_path(m)
        self.assertEqual(m.star_path_targets(), ((10, 2),))
        self.assertEqual(m._star_path_dist(m.tanks[seat]), 14)
        moves = {3: (10, 5), 6: (10, 7)}
        paid = {}
        while not m.finished:
            m.begin()
            if m.tick in moves:
                _put(m.tanks[seat], *moves[m.tick])
            rewards, _done = m.finish({})
            if m.tick in moves:
                paid[m.tick] = rewards[seat]
        # Manhattan to the star 4 → 3 → 5. On foot 14 → 15 → 13, paid on the tick it changes.
        self.assertEqual(paid, {3: -0.5, 6: 1.0})
        self.assertEqual(m.parts[seat]["center"], 0.5 * (14 - 13))
        self.assertEqual(m.parts[1]["center"], 0.0)

    def test_star_path_targets_the_live_star_and_a_pickup_is_not_charged(self):
        m = _open_match(max_ticks=40, reward_mode="rank", breadcrumb="star", center_coef=0.5)
        seat = 0
        _put(m.tanks[seat], 10, 9)
        _rearm_star_path(m)
        self.assertEqual(m.star_path_targets(), tuple(STAR_CELLS))
        self.assertEqual(m._star_path_dist(m.tanks[seat]), 1)
        m.pickups.append(Pickup("star", *_center((10, 7))))
        _rearm_star_path(m)
        # The live star, not the empty center site one cell away.
        self.assertEqual(m.star_path_targets(), ((10, 7),))
        self.assertEqual(m._star_path_dist(m.tanks[seat]), 2)

        def walk(match):
            if match.tick == 5:
                _put(match.tanks[seat], 10, 8)
            elif match.tick == 10:
                _put(match.tanks[seat], 10, 7)

        _run(m, walk)
        self.assertEqual(m.tanks[seat].stars, 1)
        self.assertEqual(m.star_path_targets(), tuple(STAR_CELLS))
        self.assertEqual(m._star_path_dist(m.tanks[seat]), 0)
        self.assertEqual(m.parts[seat]["center"], 1.0)
        self.assertEqual(m.parts[seat]["stars"], 2.0)

    def test_star_path_is_a_potential_under_random_play(self):
        """Deaths, broken walls, spawned and taken stars: each seat's breadcrumb is coef × (first − last)."""
        moved = deaths = opened = stars = 0
        for seed in range(3):
            gen = random.Random(seed)
            m = Match(
                seed=seed,
                map_name="platform",
                max_ticks=600,
                reward_mode="rank",
                breadcrumb="star",
                center_coef=0.5,
                stars_per_wave=5,
                loadouts=["pierce"] * 4,
            )
            first = [t.path_mark for t in m.tanks]

            def act(_seat, obs):
                legal = masks(obs)
                pick = lambda xs: gen.choice([i for i, ok in enumerate(xs) if ok])
                return commands_from_heads(obs, pick(legal["move"]), pick(legal["aim"]), pick(legal["fire"]), 0, legal)

            rollout(m, act)
            for t in m.tanks:
                last = m._star_path_dist(t)
                self.assertAlmostEqual(m.parts[t.seat]["center"], 0.5 * (first[t.seat] - last), places=9)
                moved += abs(m.parts[t.seat]["center"]) > 0
                deaths += t.deaths
                stars += t.stars
            opened += m.open_version
        self.assertGreater(moved, 0)
        self.assertGreater(deaths, 0)
        self.assertGreater(opened, 0)
        self.assertGreater(stars, 0)

    def test_star_path_is_off_at_coef_zero_and_under_the_v84_breadcrumb(self):
        def walk(match):
            if match.tick == 5:
                _put(match.tanks[0], 10, 9)

        off = _open_match(max_ticks=50, reward_mode="rank", breadcrumb="star", center_coef=0.0)
        _rearm_star_path(off)
        _run(off, walk)
        self.assertEqual(off.parts[0]["center"], 0.0)
        # v8.4: Manhattan (1, 1) → (10, 9) is 18 → 1, paid when the window closes.
        v84 = _open_match(max_ticks=50, reward_mode="rank", breadcrumb="center", center_coef=0.5)
        v84.tanks[0].center_dist_mark = v84._center_dist(v84.tanks[0])
        _run(v84, walk)
        self.assertEqual(v84.parts[0]["center"], 0.5 * (18 - 1))
        with self.assertRaises(ValueError):
            Match(seed=0, map_name="iron", breadcrumb="manhattan")
        with self.assertRaises(ValueError):
            Match(seed=0, map_name="iron", place_key="hp")

    def test_points_place_shares_every_points_tie(self):
        self.assertEqual(points_place_bonus([6, 6, 6, 6], "rank"), [0.0] * 4)
        self.assertEqual(points_place_bonus([8, 6, 6, 6], "rank"), [9.0, -3.0, -3.0, -3.0])
        self.assertEqual(points_place_bonus([6, 8, 2, 8], "rank"), [-3.0, 6.0, -9.0, 6.0])
        self.assertEqual(points_place_bonus([0, 3, 9, 4], "rank"), [-9.0, -3.0, 9.0, 3.0])
        self.assertAlmostEqual(sum(points_place_bonus([5, 5, 1, 0], "rank")), 0.0)

    def test_a_hull_chip_in_a_points_tie_moves_no_place_reward(self):
        """Four seats on 6 points. The official standings still rank the chip and the hit; the reward does not."""
        out = {}
        for key in ("points", "standings"):
            m = _open_match(max_ticks=30, reward_mode="rank", place_key=key)

            def chip(match):
                if match.tick == 5:
                    match.hurt(match.tanks[1], 1, 0)

            _run(m, chip)
            self.assertEqual([t.score() for t in m.tanks], [6, 6, 6, 6])
            self.assertEqual(m.tanks[1].hp, MAX_HP - 1)
            out[key] = m
        self.assertEqual([out["points"].parts[s]["place"] for s in range(4)], [0.0, 0.0, 0.0, 0.0])
        self.assertEqual([out["standings"].parts[s]["place"] for s in range(4)], [9.0, -9.0, 0.0, 0.0])
        for key in ("points", "standings"):
            # Logs and the held league read the official standings either way.
            self.assertEqual(out[key].places(), [0, 3, 1, 2])
            self.assertEqual(out[key].shared_places(), [0.0, 3.0, 1.5, 1.5])

    def test_v85_defaults_and_the_v84_replay_flags(self):
        args = parse_args(["--full"])
        apply_defaults(args)
        self.assertEqual((args.breadcrumb, args.breadcrumb_full, args.place_key), ("star", 0.1, "points"))
        legacy = parse_args(["--full", "--reward", "default"])
        apply_defaults(legacy)
        self.assertEqual((legacy.breadcrumb, legacy.breadcrumb_full, legacy.place_key), ("center", 0.0, "standings"))
        v84 = parse_args(["--full", "--breadcrumb", "center", "--breadcrumb-full", "0", "--place-key", "standings"])
        apply_defaults(v84)
        self.assertEqual((v84.breadcrumb, v84.breadcrumb_full, v84.place_key), ("center", 0.0, "standings"))
        for flags in (["--breadcrumb-full", "-0.1"], ["--breadcrumb-full", "nan"], ["--breadcrumb", "bfs"], ["--place-key", "hp"]):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                apply_defaults(parse_args(["--full", *flags]))

    def test_play_round_passes_the_v85_reward_to_every_match(self):
        args = parse_args(["--smoke", "--ticks", "60", "--skip-frozen"])
        apply_defaults(args)
        torch.manual_seed(0)
        nets = [DecisionNet(feature_dim(), 8) for _ in range(8)]
        seen = []
        original = Match.__init__

        def spy(self, *a, **kw):
            original(self, *a, **kw)
            seen.append((self.breadcrumb, self.place_key, self.center_coef))

        Match.__init__ = spy
        try:
            play_round(nets, None, random.Random(0), args, "cpu", False, groups=[[0, 1, 2, 3]], center_coef=0.1)
        finally:
            Match.__init__ = original
        self.assertEqual(seen, [("star", "points", 0.1)])


def _adam_steps(path: Path) -> int:
    state = torch.load(path, map_location="cpu", weights_only=True)
    total = 0
    for slot in state["state"].values():
        total += int(slot["step"])
    return total


class StageCurriculumTests(unittest.TestCase):
    def test_stage_lengths_waves_and_sites(self):
        args = parse_args(["--full", "--curriculum", "stages"])
        apply_defaults(args)
        v87 = parse_args(["--full", "--curriculum", "v87"])
        apply_defaults(v87)
        self.assertEqual(
            [round_settings("full", r, args)["stage"] for r in (1, 1000, 1001, 6000, 6001, 10000)],
            ["A", "A", "B", "B", "C", "C"],
        )
        self.assertEqual(
            [round_settings("full", r, v87)["stage"] for r in (1, 1000, 1001, 6000, 6001, 10000)],
            ["A", "A", "B", "B", "C", "C"],
        )
        ends = {
            1000: ("A", 1000, 5, 8.0, STAR_CELLS, 0.5, 0.0),
            1001: ("B", 1, 3, 5.0, STAGE_B_SITES, 0.3, 1.0),
            6000: ("B", 5000, 3, 5.0, STAGE_B_SITES, 0.3, 1.0),
            6001: ("C", 1, 1, 2.0, STAR_CELLS, 0.1, 1.0),
            8000: ("C", 2000, 1, 2.0, STAR_CELLS, 0.1, 1.0),
            10000: ("C", 4000, 1, 2.0, STAR_CELLS, 0.1, 1.0),
        }
        for rnd, (name, local, wave, coef, sites, center, bombs) in ends.items():
            row = round_settings("full", rnd, args)
            self.assertEqual(row["stage"], name, rnd)
            self.assertEqual(row["local"], local, rnd)
            self.assertEqual(row["stars_per_wave"], wave, rnd)
            self.assertEqual(row["star_coef"], coef, rnd)
            self.assertEqual(row["star_sites"], sites, rnd)
            self.assertAlmostEqual(row["center_coef"], center, places=9, msg=rnd)
            self.assertEqual(row["net_bomb_ok"], bombs, rnd)
        # Stage C is the platform one-star game for every one of its 4000 rounds.
        for rnd in (6001, 7000, 10000):
            row = round_settings("full", rnd, args)
            self.assertEqual(row["stars_per_wave"], 1)
            self.assertEqual(row["star_coef"], 2.0)
            self.assertEqual(row["star_sites"], STAR_CELLS)
            self.assertEqual(row["bridge_p"], 1.0)
        self.assertEqual(round_settings("full", 1, args)["bridge_p"], 0.0)
        self.assertEqual(round_settings("full", 6000, args)["bridge_p"], 0.0)
        self.assertEqual(set(STAGE_B_SITES), {(10, 10), (10, 7), (10, 13)})
        self.assertEqual(len(STAGE_B_SITES), 3)
        self.assertIn((10, 10), STAGE_B_SITES)
        with self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--stage-rounds", "1000,0,4000"]))
        with self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--stage-rewarm", "-1"]))

    def test_lr_and_entropy_rewarm_between_stages_without_a_full_reset(self):
        args = parse_args(["--full", "--curriculum", "v87"])
        apply_defaults(args)
        a1 = round_settings("full", 1, args)
        a_warm = round_settings("full", 50, args)
        a_end = round_settings("full", 1000, args)
        b1 = round_settings("full", 1001, args)
        b_peak = round_settings("full", 1050, args)
        b_end = round_settings("full", 6000, args)
        c1 = round_settings("full", 6001, args)
        c_peak = round_settings("full", 6050, args)
        c_end = round_settings("full", 10000, args)
        self.assertAlmostEqual(a1["lr"], 1e-3 / 50)
        self.assertAlmostEqual(a_warm["lr"], 1e-3)
        self.assertAlmostEqual(a_end["lr"], 1e-4)
        # The re-warm starts on the first round of the new stage and peaks
        # at the re-warm length. It does not return to the original 1e-3.
        self.assertGreater(b1["lr"], a_end["lr"])
        self.assertGreater(b_peak["lr"], b1["lr"])
        self.assertAlmostEqual(b_peak["lr"], 1e-4 + 0.5 * (1e-3 - 1e-4))
        self.assertLess(b_peak["lr"], 1e-3)
        self.assertAlmostEqual(b_end["lr"], 1e-4)
        self.assertGreater(c1["lr"], b_end["lr"])
        self.assertAlmostEqual(c_peak["lr"], 1e-4 + 0.25 * (1e-3 - 1e-4))
        self.assertLess(c_peak["lr"], b_peak["lr"])
        self.assertAlmostEqual(c_end["lr"], 1e-4)
        # Entropy is on the same re-warm. Stage A holds 0.01 through the
        # ramp, then anneals. Later stages climb part of the way back.
        self.assertAlmostEqual(a1["entropy"], 0.01)
        self.assertAlmostEqual(a_warm["entropy"], 0.01)
        self.assertAlmostEqual(a_end["entropy"], 0.001)
        self.assertGreater(b_peak["entropy"], a_end["entropy"])
        self.assertAlmostEqual(b_peak["entropy"], 0.001 + 0.5 * (0.01 - 0.001))
        self.assertLess(b_peak["entropy"], 0.01)
        self.assertAlmostEqual(c_peak["entropy"], 0.001 + 0.25 * (0.01 - 0.001))
        self.assertLess(c_peak["entropy"], b_peak["entropy"])
        self.assertAlmostEqual(c_end["entropy"], 0.001)
        # The ramp and the cosine meet at the re-warm boundary.
        self.assertAlmostEqual(
            staged_value(50, 1000, 1e-3, 1e-4, 50, 1.0, 0.0),
            staged_value(50, 1000, 1e-3, 1e-4, 50, 1.0, 0.0),
        )
        torch.manual_seed(0)
        net = DecisionNet(8, 8)
        opt = torch.optim.Adam(net.parameters(), lr=1e-3)
        net.fc1.weight.sum().backward()
        opt.step()
        moment = opt.state[net.fc1.weight]["exp_avg"].clone()
        step = int(opt.state[net.fc1.weight]["step"])
        opt_id = id(opt)
        for group in opt.param_groups:
            group["lr"] = b_peak["lr"]
        self.assertEqual(id(opt), opt_id)
        self.assertEqual(opt.param_groups[0]["lr"], b_peak["lr"])
        self.assertTrue(torch.equal(opt.state[net.fc1.weight]["exp_avg"], moment))
        self.assertEqual(int(opt.state[net.fc1.weight]["step"]), step)

    def test_stage_b_spawns_three_sites_and_stage_c_stays_one_star(self):
        stage_b = Match(
            seed=3,
            map_name="iron",
            max_ticks=120,
            reward_mode="rank",
            stars_per_wave=3,
            star_sites=STAGE_B_SITES,
            breadcrumb="star",
        )
        self.assertEqual(set(stage_b.star_path_targets()), set(STAGE_B_SITES))
        seen = None
        later = None
        while stage_b.tick < 50 and not stage_b.finished:
            stage_b.begin()
            if stage_b.tick == 50:
                seen = [p for p in stage_b.pickups if p.alive and p.kind == "star"]
                break
            stage_b.finish({})
        self.assertEqual({p.cell for p in seen}, set(STAGE_B_SITES))
        while stage_b.tick < 100 and not stage_b.finished:
            stage_b.begin()
            if stage_b.tick == 100:
                later = [p for p in stage_b.pickups if p.alive and p.kind == "star"]
                break
            stage_b.finish({})
        self.assertEqual({p.cell for p in later}, set(STAGE_B_SITES))
        self.assertNotIn((13, 10), {p.cell for p in later})
        self.assertNotIn((7, 10), {p.cell for p in later})

        stage_c = Match(
            seed=3,
            map_name="iron",
            max_ticks=120,
            reward_mode="rank",
            stars_per_wave=1,
            star_sites=STAR_CELLS,
        )
        one = None
        still = None
        while stage_c.tick < 50 and not stage_c.finished:
            stage_c.begin()
            if stage_c.tick == 50:
                one = [p for p in stage_c.pickups if p.alive and p.kind == "star"]
                break
            stage_c.finish({})
        self.assertEqual(len(one), 1)
        self.assertIn(one[0].cell, STAR_CELLS)
        while stage_c.tick < 100 and not stage_c.finished:
            stage_c.begin()
            if stage_c.tick == 100:
                still = [p for p in stage_c.pickups if p.alive and p.kind == "star"]
                break
            stage_c.finish({})
        self.assertEqual(len(still), 1)
        self.assertEqual(still[0].cell, one[0].cell)
        with self.assertRaises(ValueError):
            Match(seed=0, map_name="iron", star_sites=())

    def test_stage_finals_do_not_overwrite_earlier_stages(self):
        torch.manual_seed(0)
        nets = [DecisionNet(4, 4) for _ in range(N_NETS)]
        opts = [torch.optim.Adam(net.parameters(), lr=1e-3) for net in nets]
        for net, opt in zip(nets, opts):
            net.fc1.weight.sum().backward()
            opt.step()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            save_stage_final(nets, opts, root, "A", 1000, {"stars_per_wave": 5, "star_coef": 8.0})
            digest = {
                path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (root / "checkpoints" / "stageA").rglob("*")
                if path.is_file()
            }
            with torch.no_grad():
                nets[0].fc1.weight.add_(0.25)
            nets[0].fc1.weight.sum().backward()
            opts[0].step()
            save_stage_final(nets, opts, root, "B", 6000, {"stars_per_wave": 3, "star_coef": 5.0})
            save_stage_final(nets, opts, root, "C", 10000, {"stars_per_wave": 1, "star_coef": 2.0})
            later = {
                path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (root / "checkpoints" / "stageA").rglob("*")
                if path.is_file()
            }
            self.assertEqual(later, digest)
            self.assertTrue((root / "checkpoints" / "stageB" / "net_00.pt").is_file())
            self.assertTrue((root / "checkpoints" / "stageC" / "opt_11.pt").is_file())
            self.assertFalse((root / "checkpoints" / "stageB" / "net_00.pt").samefile(root / "checkpoints" / "stageA" / "net_00.pt"))
            meta_c = json.loads((root / "checkpoints" / "stageC" / "meta.json").read_text())
            self.assertEqual(meta_c["kind"], "stage_final")
            self.assertEqual(meta_c["round"], 10000)
            self.assertEqual(meta_c["stars_per_wave"], 1)
            restored = [DecisionNet(4, 4) for _ in range(N_NETS)]
            restored_opts = [torch.optim.Adam(net.parameters(), lr=1e-3) for net in restored]
            load_stage_final(restored, root, "A", "cpu", restored_opts)
            for left, right in zip(torch.load(root / "checkpoints" / "stageA" / "net_00.pt", map_location="cpu", weights_only=True).values(), restored[0].state_dict().values()):
                self.assertTrue(torch.equal(left, right))
            self.assertFalse(torch.equal(restored[0].fc1.weight, nets[0].fc1.weight))
            self.assertGreater(_adam_steps(root / "checkpoints" / "stageA" / "opt_00.pt"), 0)

    def test_short_run_writes_each_stage_final(self):
        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full",
                            "--curriculum",
                            "stages",
                            "--stage-rounds",
                            "1,1,1",
                            "--rounds",
                            "3",
                            "--ticks",
                            "20",
                            "--hidden",
                            "8",
                            "--skip-frozen",
                            "--skip-eval",
                            "--sample-every",
                            "0",
                            "--out",
                            tmp,
                            "--log",
                            str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
            root = Path(tmp) / "checkpoints"
            metas = {}
            for name in ("A", "B", "C"):
                dest = root / f"stage{name}"
                metas[name] = json.loads((dest / "meta.json").read_text())
                for i in range(N_NETS):
                    self.assertTrue((dest / f"net_{i:02d}.pt").is_file(), name)
                    self.assertTrue((dest / f"opt_{i:02d}.pt").is_file(), name)
            self.assertEqual(summary["cut"], "v8.7")
            self.assertEqual(summary["curriculum"], "stages")
            self.assertEqual([metas[name]["round"] for name in ("A", "B", "C")], [1, 2, 3])
            self.assertEqual([metas[name]["stars_per_wave"] for name in ("A", "B", "C")], [5, 3, 1])
            self.assertEqual([metas[name]["star_coef"] for name in ("A", "B", "C")], [8.0, 5.0, 2.0])
            self.assertEqual(metas["B"]["star_sites"], [list(cell) for cell in STAGE_B_SITES])
            self.assertEqual(metas["C"]["star_sites"], [list(cell) for cell in STAR_CELLS])
            self.assertEqual(metas["C"]["stars_per_wave"], 1)
            self.assertGreater(
                _adam_steps(root / "stageC" / "opt_00.pt"),
                _adam_steps(root / "stageA" / "opt_00.pt"),
            )
            a_weights = torch.load(root / "stageA" / "net_00.pt", map_location="cpu", weights_only=True)
            c_weights = torch.load(root / "stageC" / "net_00.pt", map_location="cpu", weights_only=True)
            self.assertFalse(torch.equal(a_weights["fc1.weight"], c_weights["fc1.weight"]))
            self.assertIn("tank v8.7", text)
            self.assertIn("curriculum=stages", text)
            self.assertIn("stage=A 1/1 star_sites=all", text)
            self.assertIn("stage=B 1/1 star_sites=10:10,10:7,10:13", text)
            self.assertIn("stage=C 1/1 star_sites=all", text)
            self.assertRegex(text, r"round 3/3 start .*star_coef=2 stars_per_wave=1 ")
            self.assertIn("stage C final", text)
            self.assertIn("stage A final", text)


def _drive(match: Match, n: int, decide=None):
    for _ in range(n):
        if match.finished or match.tick >= match.max_ticks:
            break
        acting = match.begin()
        decisions = decide(match, acting) if decide else {}
        match.finish(decisions or {})


class AbilityScaleTests(unittest.TestCase):
    """v8.8 charges, the 50000-round plan, and the late-only tip."""

    def test_constants_and_shaping_budget(self):
        self.assertEqual(
            (
                IDLE_STAR_PRESENT,
                IDLE_NO_STAR,
                USELESS_WALL_FIRE,
                USELESS_MOVE_WALL,
                USELESS_SELF_BOMB,
                ABILITY_SUCCESS,
                ABILITY_WASTE,
                ABILITY_HORIZON,
                WASTED_SHOT,
            ),
            (-1.0, 0.0, -0.15, -0.10, -0.5, 2.0, -3.0, 40, 0.05),
        )
        self.assertAlmostEqual(shaping_budget_typical(), -5.5)
        self.assertTrue(shaping_budget_fits())
        self.assertLess(abs(shaping_budget_typical()), PLACE_STEP)
        self.assertLess(PLACE_STEP, PLACE_SPAN)
        self.assertEqual((PLACE_STEP, PLACE_SPAN), (6.0, 18.0))
        # One waste, one idle-with-star, two wall fires, two blocked moves,
        # one self-bomb, ten ordinary misses.
        pile = -3.0 + -1.0 + 2 * -0.15 + 2 * -0.10 + -0.5 + 10 * -0.05
        self.assertAlmostEqual(pile, shaping_budget_typical())

    def test_feature_ranges_tile_the_348_inputs(self):
        ranges = feature_ranges()
        self.assertEqual(feature_dim(), 348)
        self.assertEqual(ranges[0][:3], ("tick", 0, 1))
        self.assertEqual(ranges[-1][:3], ("events", 341, 348))
        self.assertEqual(
            [row[0] for row in ranges],
            ["tick", "loadout", "self", "rivals", "pickups", "shells", "bombs", "tiles", "board", "events"],
        )
        self.assertEqual(
            [(start, end) for _name, start, end, _what in ranges],
            [(0, 1), (1, 5), (5, 30), (30, 69), (69, 117), (117, 159), (159, 175), (175, 325), (325, 341), (341, 348)],
        )

    def test_v88_blocks_waves_and_full_peak_rewarm(self):
        blocks = v88_blocks()
        self.assertEqual(blocks[0]["start"], 1)
        self.assertEqual(blocks[-1]["end"], V88_ROUNDS)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in blocks), V88_ROUNDS)
        for left, right in zip(blocks, blocks[1:]):
            self.assertEqual(left["end"] + 1, right["start"])
        warm = [block for block in blocks if block["block"] == "warm"]
        real = [block for block in blocks if block["block"] == "real"]
        late = [block for block in blocks if block["block"] == "late"]
        self.assertEqual([block["wave"] for block in warm], [5, 4, 3, 2])
        self.assertEqual([block["end"] - block["start"] + 1 for block in warm], [V88_WARM_STEP] * 4)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in warm), V88_WARM_ROUNDS)
        self.assertEqual(real[0]["start"], V88_REAL_START)
        self.assertEqual(real[-1]["end"], V88_LATE_START - 1)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in real), V88_REAL_ROUNDS)
        self.assertEqual([block["end"] - block["start"] + 1 for block in real[:-1]], [5000] * (len(real) - 1))
        self.assertEqual(real[-1]["end"] - real[-1]["start"] + 1, 3000)
        self.assertEqual(len(late), 2)
        self.assertEqual(late[0]["start"], V88_LATE_START)
        self.assertTrue(late[0]["copy"])
        self.assertFalse(late[1]["copy"])
        self.assertTrue(all(not block["copy"] for block in warm + real))

        args = parse_args(["--full"])
        apply_defaults(args)
        row = v88_round_settings
        self.assertAlmostEqual(row(1, args)["lr"], 1e-3 / 50)
        self.assertAlmostEqual(row(50, args)["lr"], 1e-3)
        self.assertAlmostEqual(row(500, args)["lr"], 1e-4)
        self.assertGreater(row(501, args)["lr"], 1e-4)
        self.assertAlmostEqual(row(550, args)["lr"], 1e-3)
        self.assertAlmostEqual(row(1, args)["entropy"], 0.01)
        self.assertAlmostEqual(row(50, args)["entropy"], 0.01)
        self.assertAlmostEqual(row(500, args)["entropy"], 0.001)
        self.assertAlmostEqual(row(550, args)["entropy"], 0.01)
        for rnd, wave in ((1, 5), (500, 5), (501, 4), (1000, 4), (1001, 3), (1500, 3), (1501, 2), (2000, 2)):
            got = row(rnd, args)
            self.assertEqual(got["block"], "warm", rnd)
            self.assertEqual(got["stars_per_wave"], wave, rnd)
            self.assertEqual(got["net_bomb_ok"], 0.0, rnd)
            self.assertEqual(got["star_coef"], 8.0, rnd)
            self.assertAlmostEqual(got["center_coef"], 0.5, msg=rnd)
            self.assertEqual(got["bridge_p"], 0.0, rnd)
            self.assertFalse(got["copy"], rnd)
            self.assertEqual(got["star_sites"], STAR_CELLS, rnd)
        real_row = row(2001, args)
        self.assertEqual(real_row["block"], "real")
        self.assertEqual((real_row["stars_per_wave"], real_row["star_coef"], real_row["net_bomb_ok"]), (1, 2.0, 1.0))
        self.assertAlmostEqual(real_row["center_coef"], 0.1)
        self.assertEqual(real_row["bridge_p"], 1.0)
        self.assertEqual(real_row["star_sites"], STAR_CELLS)
        self.assertAlmostEqual(row(2050, args)["lr"], 1e-3)
        self.assertAlmostEqual(row(7000, args)["lr"], 1e-4)
        self.assertAlmostEqual(row(7050, args)["lr"], 1e-3)
        self.assertEqual(row(40000, args)["block"], "real")
        self.assertFalse(row(40000, args)["copy"])
        self.assertEqual(row(40001, args)["block"], "late")
        self.assertTrue(row(40001, args)["copy"])
        self.assertAlmostEqual(row(40050, args)["lr"], 1e-3)
        self.assertFalse(row(45001, args)["copy"])
        self.assertEqual(row(45001, args)["block"], "late")
        self.assertAlmostEqual(row(45050, args)["lr"], 1e-3)
        self.assertFalse(any(v88_eval_due(rnd) for rnd in range(1, V88_WARM_ROUNDS + 1)))
        self.assertTrue(v88_eval_due(2500))
        self.assertTrue(v88_eval_due(40000))
        self.assertFalse(v88_eval_due(2400))
        self.assertFalse(v88_eval_due(40001))
        self.assertFalse(v88_eval_due(40100))
        self.assertTrue(v88_eval_due(40200))
        self.assertTrue(v88_eval_due(50000))
        self.assertEqual(row(2500, args)["block"], "real")
        self.assertEqual(row(40000, args)["block"], "real")
        self.assertEqual(row(40200, args)["block"], "late")

    def test_late_shuffle_seats_twelve_and_two_nets_per_skill(self):
        self.assertEqual(v88_seating(random.Random(1), V88_EARLY), ("quad", [[0, 1, 2, 3]]))
        self.assertEqual(V88_EARLY.skills, ("shield", "boost", "pierce", "cloak"))
        self.assertEqual(V88_EARLY.n_nets, 4)
        self.assertEqual(V88_LATE.skills, V88_EARLY.skills + V88_EARLY.skills)
        self.assertEqual([V88_LATE.skills.count(skill) for skill in LOADOUTS], [2, 2, 2, 2])
        self.assertEqual(V88_LATE.n_nets, 8)
        self.assertEqual(V88_LATE.n_bots, 12)
        self.assertEqual(V88_LATE.teachers[8][0], "edge-cleaner")
        self.assertEqual(V88_LATE.teachers[9][0], "kill-focus")
        self.assertEqual(V88_LATE.teachers[8][2], "edge.js")
        self.assertEqual(V88_LATE.teachers[9][2], "hunter.js")
        name, groups = v88_seating(random.Random(2), V88_LATE)
        other = v88_seating(random.Random(3), V88_LATE)[1]
        self.assertEqual(name, "shuffle-12")
        self.assertEqual(len(groups), 3)
        self.assertTrue(all(len(group) == 4 for group in groups))
        self.assertEqual(sorted(bot for group in groups for bot in group), list(range(12)))
        self.assertNotEqual(groups, other)

    def test_true_copy_matches_weights_and_splits_adam(self):
        torch.manual_seed(0)
        nets = [DecisionNet(8, 8)]
        opts = [torch.optim.Adam(nets[0].parameters(), lr=1e-3)]
        nets[0].fc1.weight.sum().backward()
        opts[0].step()
        parent_w = nets[0].fc1.weight.detach().clone()
        parent_m = opts[0].state[nets[0].fc1.weight]["exp_avg"].detach().clone()
        parent_ptr = opts[0].state[nets[0].fc1.weight]["exp_avg"].data_ptr()
        true_copy_nets(nets, opts, 8, 8, "cpu")
        self.assertEqual(len(nets), 2)
        self.assertEqual(len(opts), 2)
        self.assertIsNot(opts[0], opts[1])
        self.assertTrue(torch.equal(nets[1].fc1.weight, parent_w))
        twin_m = opts[1].state[nets[1].fc1.weight]["exp_avg"]
        self.assertTrue(torch.equal(twin_m, parent_m))
        self.assertNotEqual(twin_m.data_ptr(), parent_ptr)
        nets[1].fc1.weight.sum().backward()
        opts[1].step()
        self.assertTrue(torch.equal(opts[0].state[nets[0].fc1.weight]["exp_avg"], parent_m))
        self.assertFalse(torch.equal(nets[1].fc1.weight, nets[0].fc1.weight))

    def test_idle_star_grass_and_closing(self):
        star = _open_match(
            reward_mode="rank",
            ability_scale=True,
            breadcrumb="star",
            wasted_shot=0.05,
            window=50,
            max_ticks=50,
            idle_penalty=0.5,
        )
        for tank in star.tanks:
            tank.window_cell = tank.cell
        _drive(star, 50)
        self.assertEqual([tank.idle_windows for tank in star.tanks], [1, 1, 1, 1])
        self.assertEqual([star.parts[seat]["idle"] for seat in range(4)], [IDLE_STAR_PRESENT] * 4)

        closing = _open_match(
            reward_mode="rank",
            ability_scale=True,
            breadcrumb="star",
            window=50,
            max_ticks=50,
        )
        for tank in closing.tanks:
            tank.window_cell = tank.cell
        closing.tanks[0].hull = 1

        def walk_east(match, acting):
            if 0 in acting and match.tanks[0].cell[0] < 4:
                return {0: [{"type": "go"}]}
            return {}

        _drive(closing, 50, walk_east)
        self.assertGreater(closing.tanks[0].cell[0], 1)
        self.assertEqual(closing.parts[0]["idle"], IDLE_NO_STAR)
        self.assertEqual(closing.parts[1]["idle"], IDLE_STAR_PRESENT)

        grass = _open_match(reward_mode="rank", ability_scale=True, window=20, max_ticks=20, idle_penalty=0.5)
        for tank in grass.tanks:
            tank.window_cell = tank.cell
        _drive(grass, 20)
        self.assertEqual([tank.idle_windows for tank in grass.tanks], [1, 1, 1, 1])
        self.assertEqual([grass.parts[seat]["idle"] for seat in range(4)], [IDLE_NO_STAR] * 4)
        old = _open_match(reward_mode="rank", window=20, max_ticks=20, idle_penalty=0.5)
        _drive(old, 20)
        self.assertEqual([old.parts[seat]["idle"] for seat in range(4)], [-0.5] * 4)

    def test_wall_fire_replaces_the_ordinary_miss_and_a_brick_does_not(self):
        wall = _open_match(reward_mode="rank", ability_scale=True, wasted_shot=0.05, window=20, max_ticks=20)
        shooter = wall.tanks[0]
        _put(shooter, 10, 10)
        _set_tile(wall, 11, 10, "s")
        shooter.turret = 2
        _step(wall, {0: [{"type": "fire"}]})
        _drive(wall, 20)
        self.assertEqual((shooter.wall_shots, shooter.wasted), (1, 0))
        self.assertAlmostEqual(wall.parts[0]["wall_fire"], USELESS_WALL_FIRE)
        self.assertAlmostEqual(wall.parts[0]["wasted"], 0.0)

        brick = _open_match(reward_mode="rank", ability_scale=True, wasted_shot=0.05, window=20, max_ticks=20)
        shooter = brick.tanks[0]
        _put(shooter, 10, 10)
        _set_tile(brick, 11, 10, "b")
        shooter.turret = 2
        _step(brick, {0: [{"type": "fire"}]})
        _drive(brick, 20)
        self.assertEqual((shooter.wall_shots, shooter.wasted), (0, 1))
        self.assertAlmostEqual(brick.parts[0]["wasted"], -WASTED_SHOT)
        self.assertAlmostEqual(brick.parts[0]["wall_fire"], 0.0)

        legacy = _open_match(reward_mode="rank", wasted_shot=0.05, window=20, max_ticks=20)
        shooter = legacy.tanks[0]
        _put(shooter, 10, 10)
        _set_tile(legacy, 11, 10, "s")
        shooter.turret = 2
        _step(legacy, {0: [{"type": "fire"}]})
        _drive(legacy, 20)
        self.assertEqual(shooter.wasted, 1)
        self.assertAlmostEqual(legacy.parts[0]["wasted"], -WASTED_SHOT)
        self.assertAlmostEqual(legacy.parts[0]["wall_fire"], 0.0)

    def test_blocked_terrain_and_self_bomb(self):
        blocked = _open_match(reward_mode="rank", ability_scale=True, max_ticks=5)
        tank = blocked.tanks[0]
        _put(tank, 10, 10)
        tank.hull = 1
        _set_tile(blocked, 11, 10, "s")
        _step(blocked, {0: [{"type": "go"}]})
        self.assertEqual(tank.move_wall, 1)
        self.assertAlmostEqual(blocked.parts[0]["move_wall"], USELESS_MOVE_WALL)

        rival = _open_match(reward_mode="rank", ability_scale=True, max_ticks=5)
        tank = rival.tanks[0]
        _put(tank, 10, 10)
        _put(rival.tanks[1], 11, 10)
        tank.hull = 1
        _step(rival, {0: [{"type": "go"}]})
        self.assertEqual(tank.move_wall, 0)
        self.assertEqual(rival.parts[0]["move_wall"], 0.0)

        alone = _open_match(reward_mode="rank", ability_scale=True, max_ticks=40)
        _put(alone.tanks[0], 10, 10)
        _step(alone, {0: [{"type": "bomb"}]})
        _drive(alone, 40)
        self.assertAlmostEqual(alone.parts[0]["self_bomb"], USELESS_SELF_BOMB)
        self.assertEqual(alone.tanks[0].self_bombs, 1)

        shared = _open_match(reward_mode="rank", ability_scale=True, max_ticks=40)
        _put(shared.tanks[0], 10, 10)
        _put(shared.tanks[1], 11, 10)
        _step(shared, {0: [{"type": "bomb"}]})
        _drive(shared, 40)
        self.assertEqual(shared.parts[0]["self_bomb"], 0.0)
        self.assertLess(shared.tanks[1].hp, MAX_HP)

    def test_ability_success_and_waste_pay_once(self):
        shield = _open_match(
            reward_mode="rank",
            ability_scale=True,
            max_ticks=20,
            loadouts=["shield", "shield", "shield", "shield"],
        )
        _put(shield.tanks[0], 10, 10)
        _put(shield.tanks[1], 14, 10)
        shield.tanks[1].turret = 6
        _step(shield, {0: [{"type": "skill"}], 1: [{"type": "fire"}]})
        _drive(shield, 15)
        self.assertGreater(shield.tanks[0].shield_absorbed, 0)
        self.assertAlmostEqual(shield.parts[0]["ability"], ABILITY_SUCCESS)

        waste = _open_match(
            reward_mode="rank",
            ability_scale=True,
            max_ticks=80,
            loadouts=["shield", "shield", "shield", "shield"],
        )
        _step(waste, {0: [{"type": "skill"}]})
        _drive(waste, 60)
        self.assertEqual(waste.tanks[0].shield_absorbed, 0)
        self.assertAlmostEqual(waste.parts[0]["ability"], ABILITY_WASTE)

        boost = _open_match(
            reward_mode="rank",
            ability_scale=True,
            max_ticks=20,
            loadouts=["boost", "boost", "boost", "boost"],
        )
        _put(boost.tanks[0], 10, 10)
        boost.tanks[0].hull = 1
        skilled = {"done": False}

        def cast_then_go(match, acting):
            if 0 not in acting:
                return {}
            if not skilled["done"]:
                skilled["done"] = True
                return {0: [{"type": "skill"}]}
            return {0: [{"type": "go"}]}

        _drive(boost, 20, cast_then_go)
        self.assertNotEqual(boost.tanks[0].cell, (10, 10))
        self.assertAlmostEqual(boost.parts[0]["ability"], ABILITY_SUCCESS)

        pierce = _open_match(
            reward_mode="rank",
            ability_scale=True,
            max_ticks=20,
            loadouts=["pierce", "pierce", "pierce", "pierce"],
        )
        _put(pierce.tanks[0], 10, 10)
        _set_tile(pierce, 11, 10, "b")
        pierce.tanks[0].turret = 2
        armed = {"done": False}

        def cast_then_fire(match, acting):
            if 0 not in acting:
                return {}
            if not armed["done"]:
                armed["done"] = True
                return {0: [{"type": "skill"}]}
            return {0: [{"type": "fire"}]}

        _drive(pierce, 20, cast_then_fire)
        self.assertGreater(pierce.tanks[0].pierce_useful, 0)
        self.assertAlmostEqual(pierce.parts[0]["ability"], ABILITY_SUCCESS)

        cloak = _open_match(
            reward_mode="rank",
            ability_scale=True,
            max_ticks=10,
            loadouts=["cloak", "cloak", "cloak", "cloak"],
        )
        _put(cloak.tanks[0], 10, 10)
        _put(cloak.tanks[1], 12, 10)
        _step(cloak, {0: [{"type": "skill"}]})
        self.assertAlmostEqual(cloak.parts[0]["ability"], ABILITY_SUCCESS)

        hidden = _open_match(
            reward_mode="rank",
            ability_scale=True,
            max_ticks=80,
            loadouts=["cloak", "cloak", "cloak", "cloak"],
        )
        _step(hidden, {0: [{"type": "skill"}]})
        _drive(hidden, 60)
        self.assertAlmostEqual(hidden.parts[0]["ability"], ABILITY_WASTE)

    def test_skill_once_mask_and_ppo_parts_match(self):
        legal = {"util": [1, 1, 1], "move": [1, 1, 1, 1, 1]}
        self.assertIs(apply_skill_once_mask(legal, False), legal)
        masked = apply_skill_once_mask(legal, True)
        self.assertEqual(masked["util"], [1, 0, 1])
        self.assertEqual(legal["util"][1], 1)

        import tank.v8.train as train_mod

        args = parse_args(["--full", "--curriculum", "v88", "--rounds", "1", "--ticks", "8", "--skip-frozen", "--hidden", "8"])
        apply_defaults(args)
        self.assertTrue(args.skill_once)
        torch.manual_seed(0)
        nets = [DecisionNet(feature_dim(), 8) for _ in range(4)]
        seen = {}
        orig_sample = train_mod.sample_heads
        orig_masks = train_mod.masks

        def open_skill(obs):
            out = dict(orig_masks(obs))
            util = list(out["util"])
            util[1] = 1
            out["util"] = util
            return out

        def fake_sample(net, feat, mask, device, greedy, fire_mask=None):
            calls = seen.setdefault(id(net), [])
            calls.append(list(mask["util"]))
            util = 1 if len(calls) == 1 else 0
            return {"move": 0, "aim": 0, "fire": 0, "util": util}, 0.0, 0.0, True

        train_mod.sample_heads = fake_sample
        train_mod.masks = open_skill
        try:
            play_round(
                nets, None, random.Random(0), args, "cpu", False, groups=[[0, 1, 2, 3]], league=V88_EARLY
            )
        finally:
            train_mod.sample_heads = orig_sample
            train_mod.masks = orig_masks
        self.assertEqual(len(seen), 4)
        for calls in seen.values():
            self.assertGreaterEqual(len(calls), 2)
            self.assertEqual(calls[0][1], 1)
            self.assertEqual(calls[1][1], 0)

        ppo_args = parse_args(
            ["--full", "--curriculum", "v88", "--rounds", "1", "--ticks", "40", "--skip-frozen", "--gamma", "1", "--hidden", "8"]
        )
        apply_defaults(ppo_args)
        self.assertTrue(ppo_args.ability_scale)
        torch.manual_seed(1)
        nets = [DecisionNet(feature_dim(), 8) for _ in range(4)]
        traj, stats = play_round(
            nets, None, random.Random(1), ppo_args, "cpu", False, groups=[[0, 1, 2, 3]], league=V88_EARLY
        )
        text = format_seat_rewards(stats)
        for head in ("wall", "move", "bomb", "ability"):
            self.assertIn(head, text.splitlines()[0])
        for st in stats:
            for row in st["seats"]:
                self.assertAlmostEqual(sum(row["parts"].values()), row["reward"], places=9)
                self.assertAlmostEqual(sum(row["terms"].values()), row["reward"], places=9)
                bot = int(row["bot"])
                if bot < 4:
                    self.assertAlmostEqual(sum(tr.reward for tr in traj[bot]), row["reward"], places=9)

    def test_warm_run_writes_no_tip_and_real_eval_does_not_tip(self):
        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full",
                            "--curriculum",
                            "v88",
                            "--rounds",
                            "2",
                            "--ticks",
                            "20",
                            "--hidden",
                            "8",
                            "--skip-frozen",
                            "--sample-every",
                            "0",
                            "--out",
                            tmp,
                            "--log",
                            str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
            root = Path(tmp)
        self.assertEqual(summary["cut"], "v8.8")
        self.assertEqual(summary["curriculum"], "v88")
        self.assertEqual(summary["rounds_ran"], 2)
        self.assertEqual(summary["star_warmup_ran"], 2)
        self.assertIsNone(summary["best_round"])
        self.assertEqual(summary["stages"], [])
        self.assertEqual(summary["teachers_in_training"], ["edge-cleaner", "kill-focus", "v5", "v6"])
        self.assertIn("tank v8.8", text)
        self.assertIn("block=warm", text)
        self.assertIn("stars_per_wave=5", text)
        self.assertIn("warm block writes no checkpoint and no eval", text)
        self.assertIn("idle_star_present=-1", text)
        self.assertIn("useless_wall_fire=-0.15", text)
        self.assertIn("useless_move_wall=-0.1", text)
        self.assertIn("useless_self_bomb=-0.5", text)
        self.assertIn("ability_success=2", text)
        self.assertIn("ability_waste=-3", text)
        self.assertFalse((root / "checkpoints" / "tip.json").exists())
        self.assertFalse((root / "checkpoints" / "stageA").exists())
        self.assertNotIn("held round", text)

        real_settings = train.v88_round_settings
        real_due = train.v88_eval_due
        real_held = train.held_league
        real_warm = train.V88_WARM_ROUNDS
        report = {
            str(i): {"mean_place": 1.2, "mean_score": 4.0, "mean_kills": 0.0, "n": 1} for i in range(4)
        }

        def as_block(name):
            def wrapped(number, args):
                row = real_settings(number, args)
                row["block"] = name
                row["copy"] = False
                return row

            return wrapped

        def run(block):
            train.v88_round_settings = as_block(block)
            train.v88_eval_due = lambda _number: True
            train.held_league = lambda *a, **k: copy.deepcopy(report)
            train.V88_WARM_ROUNDS = 0
            with tempfile.TemporaryDirectory() as tmp:
                log_path = Path(tmp) / "train.txt"
                with contextlib.redirect_stdout(io.StringIO()):
                    try:
                        train.main(
                            [
                                "--full",
                                "--curriculum",
                                "v88",
                                "--rounds",
                                "1",
                                "--ticks",
                                "15",
                                "--hidden",
                                "8",
                                "--skip-frozen",
                                "--eval-every",
                                "1",
                                "--eval-rounds",
                                "1",
                                "--scripted-tables",
                                "0",
                                "--sample-every",
                                "0",
                                "--out",
                                tmp,
                                "--log",
                                str(log_path),
                            ]
                        )
                    finally:
                        stop_train_log()
                text = log_path.read_text()
                return text, (Path(tmp) / "checkpoints" / "tip.json").exists()

        try:
            observed, tipped = run("real")
            self.assertIn("not a tip", observed)
            self.assertFalse(tipped)
            late, tipped_late = run("late")
            self.assertTrue(tipped_late)
            self.assertIn("improved", late)
        finally:
            train.v88_round_settings = real_settings
            train.v88_eval_due = real_due
            train.held_league = real_held
            train.V88_WARM_ROUNDS = real_warm


class V89Tests(unittest.TestCase):
    """Three trunks, the no-warm curriculum, and the locked v8.9 reward."""

    def test_three_trunks_share_about_64k_at_60_30_10(self):
        counts = split_param_counts(348)
        self.assertEqual(counts, {"move": 38439, "shoot": 19255, "ability": 6415, "total": 64109})
        self.assertEqual(sum(p.numel() for p in SplitNet(348).parameters()), counts["total"])
        self.assertLess(abs(counts["total"] - 64151), 100)
        self.assertAlmostEqual(counts["move"] / counts["total"], 0.60, places=2)
        self.assertAlmostEqual(counts["shoot"] / counts["total"], 0.30, places=2)
        self.assertAlmostEqual(counts["ability"] / counts["total"], 0.10, places=2)
        self.assertEqual(feature_dim(), 348)
        extra = split_input_ranges()
        self.assertEqual(extra[-2][:3], ("ability_gate", 348, 349))
        self.assertEqual(extra[-1][:3], ("ability_logit", 349, 350))
        self.assertEqual(feature_ranges()[-1][2], 348)

    def test_split_weights_are_gaussian_and_the_gate_is_strict(self):
        torch.manual_seed(20261018)
        net = SplitNet(348)
        for name, layer in net.named_modules():
            if not isinstance(layer, torch.nn.Linear):
                continue
            w = layer.weight.detach().double().reshape(-1)
            want = init_std(name, layer.in_features)
            self.assertEqual(int(torch.count_nonzero(w)), w.numel(), name)
            self.assertEqual(int(torch.count_nonzero(layer.bias)), 0, name)
            tol = 0.05 if w.numel() > 1000 else 0.25
            self.assertLess(abs(float(w.std()) / want - 1), tol, name)
        x = torch.zeros(1, 348)
        with torch.no_grad():
            net.cast.weight.zero_()
            net.cast.bias.copy_(torch.tensor([0.0, 2.0]))
        ready = net(x, torch.ones(1))
        self.assertEqual(float(ready["gate"]), 1.0)
        self.assertGreater(float(torch.sigmoid(ready["raw_logit"])), 0.5)
        blocked = net(x, torch.zeros(1))
        self.assertEqual(float(blocked["gate"]), 0.0)
        with torch.no_grad():
            net.cast.bias.zero_()
        tied = net(x, torch.ones(1))
        self.assertEqual(float(tied["gate"]), 0.0)
        extra = torch.tensor([[0.0, -4.0]])
        replay = net(x, torch.ones(1), extra)
        self.assertEqual(float(replay["gate"]), 0.0)
        self.assertAlmostEqual(float(replay["raw_logit"]), -4.0)
        net.zero_grad()
        moved = net(x, torch.ones(1))
        (moved["move"].sum() + moved["aim"].sum()).backward()
        self.assertIsNone(net.ability_fc1.weight.grad)
        self.assertIsNotNone(net.move_fc1.weight.grad)

    def test_dense_rank_ties_and_the_locked_curves(self):
        self.assertEqual(V89_RANK_TABLE, (0.15, 0.05, 0.0, 0.0))
        self.assertEqual(dense_rank_bonus([9, 4, 2, 0]), [0.15, 0.05, 0.0, 0.0])
        self.assertEqual(dense_rank_bonus([5, 5, 1, 0]), [0.10, 0.10, 0.0, 0.0])
        self.assertTrue(all(abs(v - 0.05) < 1e-12 for v in dense_rank_bonus([3, 3, 3, 3])))
        self.assertEqual(V89_LIFE_LOSS, -2.0)
        self.assertEqual((V89_PATH_CLOSER, V89_PATH_FARTHER, V89_PATH_WAVE_CAP), (0.05, 0.02, 1.0))
        self.assertEqual(V89_SHOOT_BREAK, 0.05)
        self.assertEqual(V89_WAVE, -0.5)
        self.assertAlmostEqual(path_shaping(10, 7), 0.05 * 3)
        self.assertAlmostEqual(path_shaping(7, 10), -0.02 * 3)
        self.assertEqual(path_shaping(4, 4), 0.0)
        self.assertEqual(path_shaping(0, 0), 0.0)
        capped, wave_sum = path_wave_pay(PATH_FAR, 0, 0.0)
        self.assertAlmostEqual(path_shaping(PATH_FAR, 0), 0.05 * PATH_FAR)
        self.assertGreater(0.05 * PATH_FAR, V89_MOVE_STAR)
        self.assertAlmostEqual(capped, V89_PATH_WAVE_CAP)
        self.assertAlmostEqual(wave_sum, V89_PATH_WAVE_CAP)
        self.assertLess(V89_PATH_WAVE_CAP, V89_MOVE_STAR)
        self.assertLess(V89_PATH_WAVE_CAP, V89_SHOOT_KILL)
        held, held_sum = path_wave_pay(0, 1, wave_sum)
        self.assertAlmostEqual(held, -V89_PATH_FARTHER)
        self.assertAlmostEqual(held_sum, V89_PATH_WAVE_CAP - V89_PATH_FARTHER)
        stopped, stopped_sum = path_wave_pay(1, 0, V89_PATH_WAVE_CAP)
        self.assertEqual(stopped, 0.0)
        self.assertAlmostEqual(stopped_sum, V89_PATH_WAVE_CAP)
        self.assertEqual(path_wave_pay(3, 3, 0.4), (0.0, 0.4))
        for lives_left, tick in ((2, 10), (1, 400), (0, 0), (0, 600), (0, 1200)):
            self.assertEqual(life_loss_penalty(lives_left, tick), -2.0)
        self.assertEqual(ability_idle_penalty(0), 0.0)
        self.assertAlmostEqual(ability_idle_penalty(1), V89_ABILITY_IDLE_COEF * math.exp(1 / V89_ABILITY_IDLE_TAU))
        self.assertAlmostEqual(ability_idle_penalty(80), V89_ABILITY_IDLE_COEF * math.e)
        self.assertAlmostEqual(ability_idle_penalty(160), V89_ABILITY_IDLE_COEF * math.exp(2))
        self.assertLess(ability_idle_penalty(160), ability_idle_penalty(1))
        self.assertAlmostEqual(repair_pickup_bonus(3), V89_REPAIR_BASE - 3)
        self.assertAlmostEqual(repair_pickup_bonus(1), 1.5)

    def test_sim_pays_rank_ties_life3_idle_and_unseen(self):
        tied = _open_match(reward_mode="v89", max_ticks=50)
        tied.tick = 50
        for tank in tied.tanks:
            tank.v89_opp_w = True
            tank.skill_cd = 1
        paid = tied._rewards_v89()
        for seat in range(4):
            self.assertAlmostEqual(tied.parts[seat]["rank_move"], 0.05)
            self.assertNotIn("rank_shoot", tied.parts[seat])
            self.assertNotIn("rank_ability", tied.parts[seat])
            self.assertNotIn("wave_shoot", tied.parts[seat])
            self.assertNotIn("wave_ability", tied.parts[seat])
            self.assertEqual(tied.parts[seat]["place"], 0.0)
            self.assertAlmostEqual(tied.last_roles[seat]["move"], 0.05)
            self.assertEqual(tied.last_roles[seat]["shoot"], 0.0)
            self.assertEqual(tied.last_roles[seat]["ability"], 0.0)
            self.assertAlmostEqual(sum(tied.last_roles[seat].values()), paid[seat])
        ahead = _open_match(reward_mode="v89", max_ticks=50)
        ahead.tick = 50
        ahead.tanks[0].kills = 1
        for tank in ahead.tanks:
            tank.v89_opp_w = True
            tank.skill_cd = 1
        ahead._rewards_v89()
        share = (0.05 + 0.0 + 0.0) / 3
        self.assertAlmostEqual(ahead.parts[0]["rank_move"], 0.15)
        self.assertAlmostEqual(ahead.last_roles[0]["move"], 0.15)
        self.assertEqual(ahead.last_roles[0]["shoot"], 0.0)
        self.assertEqual(ahead.last_roles[0]["ability"], 0.0)
        for seat in (1, 2, 3):
            self.assertAlmostEqual(ahead.parts[seat]["rank_move"], share)
            self.assertAlmostEqual(ahead.last_roles[seat]["move"], share)
            self.assertEqual(ahead.last_roles[seat]["shoot"], 0.0)
            self.assertEqual(ahead.last_roles[seat]["ability"], 0.0)

        dead = _open_match(reward_mode="v89", max_ticks=5, loadouts=["shield"] * 4)
        victim = dead.tanks[0]
        victim.lives = 1
        victim.hp = 1
        victim.spawn_guard = 0
        dead.begin()
        dead.hurt(victim, 1, shooter=1, cause="shell")
        dead.finish({})
        self.assertEqual(victim.lives, 0)
        self.assertAlmostEqual(dead.parts[0]["move_life"], -2.0)
        self.assertAlmostEqual(dead.parts[1]["shoot_kill"], V89_SHOOT_KILL)
        self.assertAlmostEqual(dead.parts[1]["shoot_hit"], V89_SHOOT_HIT)
        self.assertEqual(dead.parts[1]["ability"], 0.0)

        idle = _open_match(reward_mode="v89", max_ticks=4, loadouts=["shield"] * 4)
        _step(idle)
        _step(idle)
        self.assertAlmostEqual(idle.parts[0]["idle_move"], ability_idle_penalty(1) + ability_idle_penalty(2))
        self.assertAlmostEqual(idle.parts[0]["idle_shoot"], idle.parts[0]["idle_move"])
        self.assertAlmostEqual(idle.parts[0]["idle_ability"], idle.parts[0]["idle_move"])
        _step(idle, {0: [{"type": "skill"}]})
        self.assertEqual(idle.tanks[0].v89_idle, 0)
        self.assertAlmostEqual(idle.parts[0]["idle_ability"], ability_idle_penalty(1) + ability_idle_penalty(2))

        stood = _open_match(reward_mode="v89", max_ticks=1)
        _put(stood.tanks[0], 10, 10)
        _put(stood.tanks[1], 8, 12)
        _step(stood)
        self.assertEqual(stood.parts[0]["move_path"], 0.0)
        self.assertEqual(stood.parts[1]["move_path"], 0.0)
        self.assertEqual(stood.last_roles[0]["shoot"], stood.last_roles[0]["ability"])

        missed = _open_match(reward_mode="v89", max_ticks=1)
        _set_tile(missed, 1, 1, "g")
        _step(missed)
        self.assertTrue(missed.tanks[0].v89_unseen)
        self.assertTrue(missed.tanks[0].v89_cancel_paid)
        self.assertFalse(missed.tanks[0].v89_converted)
        self.assertAlmostEqual(missed.parts[0]["move_unseen"], V89_UNSEEN_ENTER + V89_UNSEEN_CANCEL)
        kept = _open_match(reward_mode="v89", max_ticks=1)
        _set_tile(kept, 1, 1, "g")
        kept.pickups.append(Pickup("star", kept.tanks[0].ux, kept.tanks[0].uy))
        _step(kept)
        self.assertTrue(kept.tanks[0].v89_converted)
        self.assertFalse(kept.tanks[0].v89_cancel_paid)
        self.assertAlmostEqual(kept.parts[0]["move_unseen"], V89_UNSEEN_ENTER)
        self.assertAlmostEqual(kept.parts[0]["move_star"], V89_MOVE_STAR)

    def test_dial_life_break_rank_and_move_only_wave(self):
        """Locked #83 dial, minus the never-mid tax: flat −2 lives, +0.05 break, rank/wave on move."""
        self.assertEqual((V89_LIFE_LOSS, V89_SHOOT_BREAK, V89_WAVE), (-2.0, 0.05, -0.5))
        self.assertEqual((V89_PATH_CLOSER, V89_PATH_FARTHER, V89_PATH_WAVE_CAP), (0.05, 0.02, 1.0))
        for start, left in ((3, 2), (2, 1), (1, 0)):
            match = _open_match(reward_mode="v89", max_ticks=5, loadouts=["shield"] * 4)
            victim = match.tanks[0]
            victim.lives = start
            victim.hp = 1
            victim.spawn_guard = 0
            match.begin()
            match.hurt(victim, 1, shooter=1, cause="shell")
            match.finish({})
            self.assertEqual(victim.lives, left)
            self.assertAlmostEqual(match.parts[0]["move_life"], -2.0)
            self.assertEqual(match.parts[0]["move_path"], 0.0)

        early = _open_match(reward_mode="v89", max_ticks=49)
        while not early.finished:
            _step(early)
        self.assertEqual(early.tick, 49)
        for seat in range(4):
            self.assertEqual(early.parts[seat]["move_path"], 0.0)
            self.assertEqual(early.parts[seat]["rank_move"], 0.0)
            self.assertEqual(early.parts[seat]["wave_move"], 0.0)

        gone = _open_match(reward_mode="v89", max_ticks=50)
        gone.tanks[0].alive = False
        gone.tanks[0].lives = 0
        gone.tanks[0].hp = 0
        for _ in range(50):
            _step(gone)
        self.assertEqual(gone.parts[0]["move_path"], 0.0)
        self.assertGreater(gone.parts[1]["move_path"], -1.0)

        def star_jump(match: Match, cell: tuple[int, int]) -> float:
            stars = tuple(sorted({p.cell for p in match.pickups if p.alive and p.kind == "star"}))
            self.assertEqual(len(stars), 1)
            center = ((match.size // 2, match.size // 2),)

            def dist(sources) -> int:
                d = path_field(match.tiles, sources)[cell[1]][cell[0]]
                return PATH_FAR if d < 0 else min(d, PATH_FAR)

            pay, _total = path_wave_pay(dist(center), dist(stars), 0.0, cell=cell)
            return pay

        self.assertAlmostEqual(gone.parts[1]["move_path"], star_jump(gone, gone.tanks[1].cell))

        wave = _open_match(reward_mode="v89", max_ticks=100)
        _put(wave.tanks[0], 8, 12)
        _put(wave.tanks[1], 7, 8)
        for _ in range(50):
            _step(wave)
        self.assertEqual(wave.tick, 50)
        for seat in range(4):
            jump = star_jump(wave, wave.tanks[seat].cell)
            self.assertAlmostEqual(wave.parts[seat]["move_path"], jump)
            self.assertGreater(wave.parts[seat]["move_path"], -1.0)
            self.assertNotIn("rank_shoot", wave.parts[seat])
            self.assertNotIn("rank_ability", wave.parts[seat])
            self.assertNotIn("wave_shoot", wave.parts[seat])
            self.assertNotIn("wave_ability", wave.parts[seat])
            self.assertAlmostEqual(wave.parts[seat]["rank_move"], 0.05)
            self.assertAlmostEqual(wave.parts[seat]["wave_move"], V89_WAVE)
            self.assertAlmostEqual(
                wave.last_roles[seat]["move"] - wave.last_roles[seat]["shoot"],
                0.05 + V89_WAVE + jump,
            )
            self.assertAlmostEqual(wave.last_roles[seat]["shoot"], wave.last_roles[seat]["ability"])
        self.assertLess(wave.parts[0]["idle_ability"], 0.0)
        self.assertAlmostEqual(wave.parts[0]["idle_move"], wave.parts[0]["idle_shoot"])
        self.assertAlmostEqual(wave.parts[0]["idle_shoot"], wave.parts[0]["idle_ability"])
        # Seat 0 stood inside the old [8..12]² box. That visit is not −1.
        self.assertNotEqual(wave.parts[0]["move_path"], -1.0)

        _put(wave.tanks[0], 1, 1)
        wave.tanks[0].v89_path_mark = wave._v89_walk_dist(wave.tanks[0])
        held = [wave.parts[seat]["move_path"] for seat in range(4)]
        for _ in range(50):
            _step(wave)
        self.assertEqual(wave.tick, 100)
        for seat in range(4):
            self.assertAlmostEqual(wave.parts[seat]["move_path"], held[seat])
            self.assertAlmostEqual(wave.parts[seat]["rank_move"], 0.10)
            self.assertAlmostEqual(wave.parts[seat]["wave_move"], 2 * V89_WAVE)
        self.assertAlmostEqual(wave.last_roles[0]["move"] - wave.last_roles[0]["shoot"], 0.05 + V89_WAVE)
        self.assertAlmostEqual(wave.last_roles[0]["shoot"], wave.last_roles[0]["ability"])

        booked = v89_role_rewards(
            {"rank": 0.15, "wave": -0.5, "idle": -0.1, "breaks": 2, "active_stars": 1, "path": 0.05}
        )
        self.assertAlmostEqual(booked["move"], 0.15 - 0.5 - 0.1 + V89_ACTIVE_STAR + 0.05)
        self.assertAlmostEqual(booked["shoot"], -0.1 + V89_ACTIVE_STAR + 2 * 0.05)
        self.assertAlmostEqual(booked["ability"], -0.1 + V89_ACTIVE_STAR)

    def test_path_pays_closer_positive_and_farther_negative(self):
        """One cell closer is +α, one cell farther at the map edge is −β, an unchanged cell is 0.

        The step is on the border, where the β scale is 1. Move trunk only.
        """
        m = _open_match(reward_mode="v89", max_ticks=20)
        self.assertEqual(m.v89_path_targets(), ((10, 10),))
        self.assertEqual(m.star_path_targets(), tuple(STAR_CELLS))
        _set_tile(m, 0, 10, ".")
        _set_tile(m, 0, 11, ".")
        _put(m.tanks[0], 0, 11)
        self.assertEqual(path_farther_scale(0, 11), 1.0)
        self.assertEqual(m._v89_walk_dist(m.tanks[0]), 11)
        self.assertNotEqual(m._v89_walk_dist(m.tanks[0]), m._star_path_dist(m.tanks[0]))
        _step(m)
        self.assertEqual(m.tanks[0].v89_path_mark, 11)
        self.assertEqual(m.parts[0]["move_path"], 0.0)
        self.assertEqual(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], 0.0)

        m.begin()
        _put(m.tanks[0], 0, 10)
        m.finish({})
        self.assertEqual(m._v89_walk_dist(m.tanks[0]), 10)
        self.assertAlmostEqual(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], V89_PATH_CLOSER)
        self.assertGreater(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], 0.0)
        self.assertAlmostEqual(m.last_roles[0]["shoot"], m.last_roles[0]["ability"])

        m.begin()
        _put(m.tanks[0], 0, 11)
        m.finish({})
        self.assertAlmostEqual(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], -V89_PATH_FARTHER)
        self.assertLess(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], 0.0)
        self.assertAlmostEqual(m.parts[0]["move_path"], V89_PATH_CLOSER - V89_PATH_FARTHER)
        self.assertAlmostEqual(m.last_roles[0]["shoot"], m.last_roles[0]["ability"])

        m.begin()
        m.finish({})
        self.assertEqual(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], 0.0)
        self.assertAlmostEqual(m.parts[0]["move_path"], V89_PATH_CLOSER - V89_PATH_FARTHER)

    def test_path_distance_is_the_open_walk_not_manhattan_through_steel(self):
        """A step toward the star through a steel wall lengthens the walk and pays −β × scale.

        The pocket sits outside the near-middle box, so the farther step is
        not the mid zero. α on the walk back is the full closer knob.
        """
        m = _open_match(reward_mode="v89", max_ticks=20)
        for x in range(7, 14):
            _set_tile(m, x, 16, "s")
        for y in range(16, 19):
            _set_tile(m, 7, y, "s")
            _set_tile(m, 13, y, "s")
        m.pickups.append(Pickup("star", *_center((10, 14))))
        _put(m.tanks[0], 10, 18)
        self.assertEqual(m.v89_path_targets(), ((10, 14),))
        self.assertEqual(m._v89_walk_dist(m.tanks[0]), 14)
        self.assertEqual(abs(10 - 10) + abs(18 - 14), 4)
        self.assertGreater(m._v89_walk_dist(m.tanks[0]), 4)
        self.assertGreater(path_farther_scale(10, 18), 0.0)
        _step(m)
        self.assertEqual(m.tanks[0].v89_path_mark, 14)
        self.assertEqual(m.parts[0]["move_path"], 0.0)

        m.begin()
        _put(m.tanks[0], 10, 17)
        m.finish({})
        self.assertEqual(m._v89_walk_dist(m.tanks[0]), 15)
        self.assertEqual(abs(17 - 14), 3)
        self.assertGreater(path_farther_scale(10, 17), 0.0)
        self.assertAlmostEqual(
            m.last_roles[0]["move"] - m.last_roles[0]["shoot"],
            -path_farther_scale(10, 17) * V89_PATH_FARTHER,
        )
        self.assertLess(m.parts[0]["move_path"], 0.0)
        self.assertAlmostEqual(m.last_roles[0]["shoot"], m.last_roles[0]["ability"])

        m.begin()
        _put(m.tanks[0], 10, 19)
        m.finish({})
        self.assertEqual(m._v89_walk_dist(m.tanks[0]), 13)
        self.assertEqual(abs(19 - 14), 5)
        self.assertAlmostEqual(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], 2 * V89_PATH_CLOSER)
        self.assertGreater(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], 0.0)
        self.assertAlmostEqual(m.last_roles[0]["shoot"], m.last_roles[0]["ability"])

    def test_standing_in_the_mid_is_not_a_path_penalty(self):
        """Standing in the mid, or walking farther while still inside it, pays 0 on β.

        The old [8..12]² visit tax is still gone. An edgeward step that stays
        inside Chebyshev ≤ PATH_MID_HALF of (10, 10) does not pay β.
        """
        held = _open_match(reward_mode="v89", max_ticks=49)
        _put(held.tanks[0], 10, 10)
        _put(held.tanks[1], 8, 12)
        _put(held.tanks[2], 12, 8)
        while not held.finished:
            _step(held)
        self.assertEqual(held.tick, 49)
        for seat in range(4):
            self.assertEqual(held.parts[seat]["move_path"], 0.0)

        step = _open_match(reward_mode="v89", max_ticks=20)
        _put(step.tanks[0], 10, 10)
        _step(step)
        self.assertEqual(step.parts[0]["move_path"], 0.0)
        step.begin()
        _put(step.tanks[0], 10, 12)
        step.finish({})
        self.assertEqual(step.tick, 2)
        self.assertEqual(step._v89_walk_dist(step.tanks[0]), 2)
        self.assertEqual(path_farther_scale(10, 12), 0.0)
        self.assertEqual(step.last_roles[0]["move"] - step.last_roles[0]["shoot"], 0.0)
        self.assertEqual(step.parts[0]["move_path"], 0.0)
        self.assertAlmostEqual(step.last_roles[0]["shoot"], step.last_roles[0]["ability"])

    def test_path_wave_cap_is_move_only_and_under_a_star(self):
        m = _open_match(reward_mode="v89", max_ticks=5)
        _put(m.tanks[0], 10, 10)
        m.tanks[0].v89_path_mark = PATH_FAR
        m.tanks[0].v89_path_wave = 0.0
        _step(m)
        self.assertAlmostEqual(path_shaping(PATH_FAR, 0), 0.05 * PATH_FAR)
        self.assertGreater(0.05 * PATH_FAR, V89_MOVE_STAR)
        self.assertAlmostEqual(m.parts[0]["move_path"], V89_PATH_WAVE_CAP)
        self.assertAlmostEqual(m.last_roles[0]["move"] - m.last_roles[0]["shoot"], V89_PATH_WAVE_CAP)
        self.assertAlmostEqual(m.last_roles[0]["shoot"], m.last_roles[0]["ability"])
        self.assertLess(m.parts[0]["move_path"], V89_MOVE_STAR)
        self.assertLess(m.parts[0]["move_path"], V89_SHOOT_KILL)

    def test_repair_break_ricochet_and_active_effect(self):
        repair = _open_match(reward_mode="v89", max_ticks=1)
        repair.tanks[0].hp = 1
        repair.pickups.append(Pickup("repair", repair.tanks[0].ux, repair.tanks[0].uy))
        _step(repair)
        self.assertEqual(repair.tanks[0].hp, 2)
        self.assertAlmostEqual(repair.parts[0]["move_repair"], repair_pickup_bonus(1))
        self.assertEqual(repair.parts[0]["shoot_break"], 0.0)

        brick = _open_match(reward_mode="v89", max_ticks=1)
        _set_tile(brick, 5, 5, "b")
        brick.begin()
        brick._damage_tile(5, 5, owner=0)
        self.assertEqual(brick.tanks[0].v89_tick_breaks, 0)
        brick._damage_tile(5, 5, owner=0)
        self.assertEqual(brick.tanks[0].v89_tick_breaks, 1)
        brick.finish({})
        self.assertAlmostEqual(brick.parts[0]["shoot_break"], 0.05)
        self.assertEqual(V89_SHOOT_BREAK, 0.05)

        bounce = _open_match(reward_mode="v89", max_ticks=1)
        bounce.tanks[0].spawn_guard = 0

        class _Shell:
            bounces = 1

        bounce.begin()
        bounce.hurt(bounce.tanks[0], 1, bounce.tanks[0].seat, "shell", source=_Shell())
        bounce.finish({})
        self.assertAlmostEqual(bounce.parts[0]["shoot_ricochet"], V89_RICOCHET)
        self.assertEqual(bounce.parts[0]["shoot_kill"], 0.0)

        active = _open_match(reward_mode="v89", max_ticks=1, loadouts=["shield"] * 4)
        active.tanks[0].shield = 4
        active.tanks[0].shield_hp = 2
        active.pickups.append(Pickup("star", active.tanks[0].ux, active.tanks[0].uy))
        _step(active)
        for role in ("move", "shoot", "ability"):
            self.assertAlmostEqual(active.parts[0][f"active_{role}"], V89_ACTIVE_STAR)
        self.assertAlmostEqual(active.parts[0]["move_star"], V89_MOVE_STAR)
        self.assertEqual(active.parts[0]["move_path"], 0.0)
        self.assertEqual(active.parts[0]["ability"], 0.0)

    def test_ppo_role_rewards_match_the_seat_total(self):
        args = parse_args(
            ["--full", "--curriculum", "v89", "--rounds", "1", "--ticks", "24", "--skip-frozen", "--gamma", "1"]
        )
        apply_defaults(args)
        self.assertTrue(args.split_reward)
        self.assertEqual(args.wasted_shot, 0.0)
        self.assertFalse(args.ability_scale)
        torch.manual_seed(3)
        nets = [SplitNet(feature_dim()) for _ in range(4)]
        traj, stats = play_round(
            nets, None, random.Random(3), args, "cpu", False, groups=[[0, 1, 2, 3]], league=V89_EARLY
        )
        for st in stats:
            for row in st["seats"]:
                self.assertAlmostEqual(sum(row["parts"].values()), row["reward"], places=6)
                self.assertAlmostEqual(sum(row["terms"].values()), row["reward"], places=6)
                roles = row["role_rewards"]
                self.assertAlmostEqual(sum(roles.values()), row["reward"], places=6)
                self.assertEqual(row["parts"]["place"], 0.0)
                self.assertEqual(row["parts"]["ability"], 0.0)
                bot = int(row["bot"])
                if bot < 4:
                    self.assertAlmostEqual(sum(tr.reward for tr in traj[bot]), row["reward"], places=6)
                    self.assertAlmostEqual(sum(tr.reward_move for tr in traj[bot]), roles["move"], places=6)
                    self.assertAlmostEqual(sum(tr.reward_shoot for tr in traj[bot]), roles["shoot"], places=6)
                    self.assertAlmostEqual(sum(tr.reward_ability for tr in traj[bot]), roles["ability"], places=6)
                    self.assertTrue(all(tr.mask_cast is not None for tr in traj[bot]))
        opt = torch.optim.Adam(nets[0].parameters(), lr=1e-4)
        info = ppo_update(nets[0], opt, traj[0], args, "cpu", entropy=0.01)
        self.assertGreater(info.get("steps", 0), 0)
        self.assertTrue(math.isfinite(info["kl"]))

    def test_curriculum_has_no_warm_and_tips_only_the_late_block(self):
        blocks = v89_blocks()
        self.assertEqual(blocks[0]["start"], 1)
        self.assertEqual(blocks[-1]["end"], V89_ROUNDS)
        self.assertFalse(any(block["block"] == "warm" for block in blocks))
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in blocks), V89_ROUNDS)
        early = [block for block in blocks if block["block"] == "early"]
        late = [block for block in blocks if block["block"] == "late"]
        self.assertEqual(len(early), 8)
        self.assertEqual(len(late), 2)
        self.assertTrue(all(block["wave"] == 1 and not block["copy"] for block in early))
        self.assertEqual(late[0]["start"], 40001)
        self.assertTrue(late[0]["copy"])
        self.assertFalse(late[1]["copy"])
        args = parse_args(["--full"])
        apply_defaults(args)
        self.assertAlmostEqual(v89_round_settings(1, args)["lr"], 1e-3 / 50)
        self.assertAlmostEqual(v89_round_settings(50, args)["lr"], 1e-3)
        self.assertAlmostEqual(v89_round_settings(5000, args)["lr"], 1e-4)
        self.assertGreater(v89_round_settings(5001, args)["lr"], 1e-4)
        self.assertGreater(v89_round_settings(5001, args)["lr"], v89_round_settings(1, args)["lr"])
        self.assertEqual(v89_round_settings(1, args)["stars_per_wave"], 1)
        self.assertEqual(v89_round_settings(1, args)["center_coef"], 0.0)
        self.assertEqual(v89_round_settings(1, args)["block"], "early")
        self.assertFalse(v89_round_settings(40000, args)["copy"])
        self.assertTrue(v89_round_settings(40001, args)["copy"])
        self.assertEqual(v89_round_settings(40001, args)["block"], "late")
        self.assertFalse(v89_round_settings(40002, args)["copy"])
        self.assertTrue(v89_eval_due(500))
        self.assertTrue(v89_eval_due(40000))
        self.assertFalse(v89_eval_due(40001))
        self.assertFalse(v89_eval_due(40100))
        self.assertTrue(v89_eval_due(40200))
        self.assertTrue(v89_eval_due(50000))
        torch.manual_seed(1)
        nets = [SplitNet(8) for _ in range(4)]
        opts = [torch.optim.Adam(net.parameters(), lr=1e-3) for net in nets]
        parent = nets[0].move_fc1.weight.detach().clone()
        true_copy_nets(nets, opts, 8, 8, "cpu")
        self.assertEqual(len(nets), 8)
        self.assertTrue(torch.equal(nets[4].move_fc1.weight, parent))
        self.assertIsNot(opts[0], opts[4])

    def test_short_run_writes_no_tip_and_js_matches(self):
        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full",
                            "--curriculum",
                            "v89",
                            "--rounds",
                            "2",
                            "--ticks",
                            "12",
                            "--skip-frozen",
                            "--skip-eval",
                            "--sample-every",
                            "0",
                            "--out",
                            tmp,
                            "--log",
                            str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
            root = Path(tmp)
        self.assertEqual(summary["cut"], "v8.9")
        self.assertEqual(summary["curriculum"], "v89")
        self.assertEqual(summary["rounds_ran"], 2)
        self.assertEqual(summary["star_warmup_ran"], 0)
        self.assertIsNone(summary["best_round"])
        self.assertEqual(summary["params"], 64109)
        self.assertEqual(summary["params_by_trunk"]["move"], 38439)
        self.assertIn("tank v8.9", text)
        self.assertIn("block=early", text)
        self.assertIn("stars_per_wave=1", text)
        self.assertIn("split=on", text)
        self.assertNotIn("block=warm", text)
        self.assertFalse((root / "checkpoints" / "tip.json").exists())
        self.assertLessEqual(summary["parity_forward_max_abs"], 1e-5)
        torch.manual_seed(9)
        net = SplitNet(feature_dim())
        gen = random.Random(4)
        vectors = [[gen.uniform(-1, 1) for _ in range(feature_dim())] for _ in range(2)]
        with tempfile.TemporaryDirectory() as tmp:
            worst = check_forward(net, vectors, Path(tmp), "shield")
        self.assertLessEqual(worst, 1e-5)
        back = load_state(export_state(net))
        self.assertIsInstance(back, SplitNet)
        for name, tensor in net.state_dict().items():
            self.assertTrue(torch.equal(back.state_dict()[name], tensor), name)


class V810Tests(unittest.TestCase):
    """v8.10 curriculum: 10k warm, 60k nets-only, 10k late. v8.9 reward stays."""

    def _args(self, extra=None):
        flags = ["--full", "--curriculum", "v810"]
        if extra:
            flags.extend(extra)
        args = parse_args(flags)
        apply_defaults(args)
        return args

    def test_schedule_lengths_are_10k_60k_10k(self):
        blocks = v810_blocks()
        self.assertEqual(blocks[0]["start"], 1)
        self.assertEqual(blocks[-1]["end"], V810_ROUNDS)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in blocks), 80_000)
        for left, right in zip(blocks, blocks[1:]):
            self.assertEqual(left["end"] + 1, right["start"])
        warm = [block for block in blocks if block["block"] == "warm"]
        nets = [block for block in blocks if block["block"] == "nets"]
        late = [block for block in blocks if block["block"] == "late"]
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in warm), V810_WARM_ROUNDS)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in nets), V810_NETS_ROUNDS)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in late), V810_LATE_ROUNDS)
        self.assertEqual(V810_WARM_ROUNDS + V810_NETS_ROUNDS + V810_LATE_ROUNDS, V810_ROUNDS)
        self.assertEqual(warm[0]["start"], 1)
        self.assertEqual(warm[-1]["end"], V810_NETS_START - 1)
        self.assertEqual(nets[0]["start"], V810_NETS_START)
        self.assertEqual(nets[-1]["end"], V810_LATE_START - 1)
        self.assertEqual(late[0]["start"], V810_LATE_START)
        self.assertEqual(late[-1]["end"], 80_000)
        self.assertTrue(all(block["end"] - block["start"] + 1 == V810_REWARM_EVERY for block in blocks))
        self.assertTrue(all(block["wave"] == 1 for block in blocks))
        self.assertFalse(any(block["copy"] for block in blocks))
        self.assertTrue(all(block["schedule"] == "warm" for block in warm))
        self.assertTrue(all(block["schedule"] == "train" for block in nets + late))
        self.assertTrue(warm[0]["reset"])
        self.assertFalse(warm[1]["reset"])
        self.assertTrue(nets[0]["reset"])
        self.assertFalse(any(block["reset"] for block in nets[1:] + late))
        full = self._args()
        self.assertEqual(full.rounds, 80_000)
        self.assertEqual(full.star_warmup, 0)
        self.assertEqual(v810_round_settings(1, full)["stars_per_wave"], 1)
        self.assertEqual(v810_round_settings(1, full)["block"], "warm")
        self.assertNotEqual(v810_round_settings(1, full)["stars_per_wave"], 5)
        self.assertEqual(v810_round_settings(V810_NETS_START, full)["block"], "nets")
        self.assertEqual(v810_round_settings(V810_LATE_START, full)["block"], "late")
        self.assertFalse(v810_round_settings(V810_LATE_START, full)["copy"])

    def test_late_pool_is_v5_v6_and_four_nets(self):
        names = {row[0] for row in V810_LATE.teachers.values()}
        files = {row[2] for row in V810_LATE.teachers.values()}
        self.assertEqual(names, {"v5", "v6"})
        self.assertEqual(files, {"v5.js", "v6.js"})
        self.assertNotIn("edge-cleaner", names)
        self.assertNotIn("kill-focus", names)
        self.assertNotIn("edge", names)
        self.assertNotIn("hunter", names)
        self.assertNotIn("edge.js", files)
        self.assertNotIn("hunter.js", files)
        self.assertEqual(V810_LATE.n_nets, 4)
        self.assertEqual(V810_LATE.n_bots, 6)
        self.assertEqual(set(V810_LATE.teachers), {V810_V5, V810_V6})
        self.assertEqual(V810_POOL, (0, 1, 2, 3, V810_V5, V810_V6))
        self.assertNotIn(V810_LATE.edge, V810_LATE.teachers)
        self.assertNotIn(V810_LATE.hunter, V810_LATE.teachers)
        early_names = {row[0] for row in V810_EARLY.teachers.values()}
        self.assertEqual(early_names, {"v5", "v6"})
        self.assertEqual(V810_N_NETS, 4)

    def test_late_seating_is_four_of_six_balanced_and_one_match(self):
        cycle = v810_late_cycle(V810_LATE)
        self.assertEqual(len(cycle), 15)
        self.assertEqual(len(set(cycle)), 15)
        counts = [0, 0, 0, 0]
        with_farmer = [0, 0, 0, 0]
        farmers = {V810_V5, V810_V6}
        for step, combo in enumerate(cycle):
            name, groups = v810_seating(step + 1, V810_LATE)
            self.assertEqual(name, "balanced-4of6")
            self.assertEqual(len(groups), 1)
            seats = groups[0]
            self.assertEqual(len(seats), 4)
            self.assertEqual(len(set(seats)), 4)
            self.assertEqual(tuple(sorted(seats)), combo)
            self.assertTrue(set(seats) <= set(V810_POOL))
            for bot in seats:
                self.assertNotIn(bot, (-1, 8, 9, 10, 11))
            for net in range(4):
                if net in seats:
                    counts[net] += 1
                    if farmers & set(seats):
                        with_farmer[net] += 1
            again, again_groups = v810_seating(step + 1, V810_LATE)
            self.assertEqual(again, name)
            self.assertEqual(again_groups, groups)
        self.assertEqual(counts, [10, 10, 10, 10])
        self.assertEqual(with_farmer, [9, 9, 9, 9])
        # Four cycles. A pure shuffle of 4-of-6 does not land on this count.
        many = [0, 0, 0, 0]
        for step in range(60):
            _name, groups = v810_seating(step + 1, V810_LATE)
            self.assertEqual(len(groups), 1)
            self.assertEqual(len(set(groups[0])), 4)
            for net in range(4):
                if net in groups[0]:
                    many[net] += 1
        self.assertEqual(many, [40, 40, 40, 40])
        # The late block itself starts the cycle over, still one match.
        _name, opened = v810_seating(V810_LATE_START, V810_LATE)
        self.assertEqual(len(opened), 1)
        self.assertEqual(tuple(sorted(opened[0])), cycle[0])
        quad_name, quad = v810_seating(1, V810_EARLY)
        self.assertEqual(quad_name, "quad")
        self.assertEqual(quad, [[0, 1, 2, 3]])
        self.assertEqual(v810_seating(V810_NETS_START, V810_EARLY)[1], [[0, 1, 2, 3]])

    def test_warm_path_anneals_and_the_wave_cap_stays_one(self):
        start = v810_path_dial(1)
        mid = v810_path_dial(5_000)
        end = v810_path_dial(V810_WARM_ROUNDS)
        after = v810_path_dial(V810_NETS_START)
        late = v810_path_dial(V810_LATE_START)
        self.assertEqual(start, (V810_PATH_CLOSER_WARM, V810_PATH_FARTHER_WARM, 1.0))
        self.assertGreater(start[0], V89_PATH_CLOSER)
        self.assertGreater(start[1], V89_PATH_FARTHER)
        self.assertGreater(start[0], mid[0])
        self.assertGreater(mid[0], end[0])
        self.assertGreater(start[1], mid[1])
        self.assertGreater(mid[1], end[1])
        self.assertEqual(end, (V89_PATH_CLOSER, V89_PATH_FARTHER, V89_PATH_WAVE_CAP))
        self.assertEqual(after, end)
        self.assertEqual(late, end)
        for dial in (start, mid, end, after, late):
            self.assertEqual(dial[2], 1.0)
            self.assertNotEqual(dial[2], 1.5)
            self.assertLess(dial[2], abs(V89_LIFE_LOSS))
        args = self._args()
        for rnd in (1, 5_000, V810_WARM_ROUNDS, V810_NETS_START, V810_LATE_START):
            row = v810_round_settings(rnd, args)
            closer, farther, cap = v810_path_dial(rnd)
            self.assertEqual((row["path_closer"], row["path_farther"], row["path_wave_cap"]), (closer, farther, cap))
            self.assertEqual(row["stars_per_wave"], 1)
        # The elevated step is what the match pays. The cap does not become 1.5.
        warm = _open_match(
            reward_mode="v89",
            max_ticks=20,
            path_closer=V810_PATH_CLOSER_WARM,
            path_farther=V810_PATH_FARTHER_WARM,
            path_wave_cap=1.0,
        )
        self.assertEqual(warm.path_wave_cap, 1.0)
        self.assertNotEqual(warm.path_wave_cap, 1.5)
        _put(warm.tanks[0], 10, 14)
        _step(warm)
        warm.begin()
        _put(warm.tanks[0], 10, 13)
        warm.finish({})
        self.assertAlmostEqual(warm.last_roles[0]["move"] - warm.last_roles[0]["shoot"], V810_PATH_CLOSER_WARM)
        self.assertGreater(warm.last_roles[0]["move"] - warm.last_roles[0]["shoot"], V89_PATH_CLOSER)
        jump = _open_match(
            reward_mode="v89",
            max_ticks=5,
            path_closer=V810_PATH_CLOSER_WARM,
            path_farther=V810_PATH_FARTHER_WARM,
            path_wave_cap=1.0,
        )
        _put(jump.tanks[0], 10, 10)
        jump.tanks[0].v89_path_mark = PATH_FAR
        jump.tanks[0].v89_path_wave = 0.0
        _step(jump)
        self.assertGreater(path_shaping(PATH_FAR, 0, V810_PATH_CLOSER_WARM, V810_PATH_FARTHER_WARM), 1.5)
        self.assertAlmostEqual(jump.parts[0]["move_path"], 1.0)
        self.assertNotAlmostEqual(jump.parts[0]["move_path"], 1.5)
        self.assertLess(jump.parts[0]["move_path"], abs(V89_LIFE_LOSS))

    def test_dual_lr_warm_5e3_rewarm_and_separate_train_schedule(self):
        args = self._args()
        row = v810_round_settings
        self.assertAlmostEqual(row(1, args)["lr"], V810_WARM_LR / 50)
        self.assertAlmostEqual(row(50, args)["lr"], V810_WARM_LR)
        self.assertAlmostEqual(row(50, args)["lr"], 5e-3)
        self.assertAlmostEqual(row(5_000, args)["lr"], V810_WARM_LR_END)
        self.assertAlmostEqual(row(5_000, args)["lr"], 5e-4)
        self.assertGreater(row(5_001, args)["lr"], row(5_000, args)["lr"])
        self.assertAlmostEqual(row(5_050, args)["lr"], 5e-3)
        self.assertAlmostEqual(row(10_000, args)["lr"], 5e-4)
        self.assertAlmostEqual(row(1, args)["entropy"], 0.01)
        self.assertAlmostEqual(row(5_000, args)["entropy"], 0.001)
        self.assertAlmostEqual(row(5_050, args)["entropy"], 0.01)
        self.assertAlmostEqual(row(10_000, args)["entropy"], 0.001)
        # Train+real cold-starts. It does not keep the warm peak or the warm floor.
        self.assertAlmostEqual(row(V810_NETS_START, args)["lr"], 1e-3 / 50)
        self.assertAlmostEqual(row(V810_NETS_START, args)["entropy"], 0.01)
        self.assertAlmostEqual(row(10_050, args)["lr"], 1e-3)
        self.assertNotAlmostEqual(row(10_050, args)["lr"], 5e-3)
        self.assertAlmostEqual(row(15_000, args)["lr"], 1e-4)
        self.assertGreater(row(15_001, args)["lr"], 1e-4)
        self.assertAlmostEqual(row(15_050, args)["lr"], 1e-3)
        # Late continues that schedule. It does not cold-start and it does not return to 5e-3.
        self.assertGreater(row(V810_LATE_START, args)["lr"], 1e-4)
        self.assertLess(row(V810_LATE_START, args)["lr"], 1e-3)
        self.assertAlmostEqual(row(V810_LATE_START + 49, args)["lr"], 1e-3)
        self.assertLess(row(V810_LATE_START, args)["entropy"], 0.01)
        self.assertGreater(row(V810_LATE_START, args)["entropy"], 0.001)
        custom = self._args(["--lr", "3e-4", "--lr-end", "3e-5"])
        self.assertAlmostEqual(row(50, custom)["lr"], 5e-3)
        self.assertAlmostEqual(row(10_050, custom)["lr"], 3e-4)
        self.assertFalse(v810_eval_due(1))
        self.assertFalse(v810_eval_due(V810_WARM_ROUNDS))
        self.assertTrue(v810_eval_due(V810_WARM_ROUNDS + V810_EVAL_NETS))
        self.assertFalse(v810_eval_due(V810_LATE_START))
        self.assertTrue(v810_eval_due(V810_LATE_START + 199))
        self.assertTrue(v810_eval_due(V810_ROUNDS))

    def test_v89_reward_invariants_still_hold(self):
        self.assertEqual(V89_LIFE_LOSS, -2.0)
        self.assertEqual(V89_RANK_TABLE, (0.15, 0.05, 0.0, 0.0))
        self.assertEqual((V89_PATH_CLOSER, V89_PATH_FARTHER, V89_PATH_WAVE_CAP), (0.05, 0.02, 1.0))
        self.assertAlmostEqual(path_shaping(10, 7), 0.15)
        self.assertGreater(path_shaping(10, 7), 0.0)
        self.assertAlmostEqual(path_shaping(7, 10), -0.06)
        self.assertLess(path_shaping(7, 10), 0.0)
        self.assertEqual(path_shaping(4, 4), 0.0)
        for lives_left, tick in ((2, 10), (1, 400), (0, 1200)):
            self.assertEqual(life_loss_penalty(lives_left, tick), -2.0)
        booked = v89_role_rewards({"rank": 0.15, "wave": -0.5, "breaks": 1, "path": 0.05})
        self.assertAlmostEqual(booked["move"], 0.15 - 0.5 + 0.05)
        self.assertAlmostEqual(booked["shoot"], V89_SHOOT_BREAK)
        self.assertEqual(booked["ability"], 0.0)
        args = self._args()
        self.assertTrue(args.split_reward)
        self.assertEqual(args.wasted_shot, 0.0)
        self.assertFalse(args.ability_scale)
        root = Path(__file__).resolve().parents[1]
        self.assertTrue(root.is_dir())
        self.assertFalse(root.is_symlink())
        self.assertFalse((root / "train.py").is_symlink())
        torch.manual_seed(0)
        net = SplitNet(feature_dim())
        out = net(torch.zeros(1, feature_dim()), torch.ones(1))
        self.assertIn("bomb", out)
        self.assertEqual(tuple(out["bomb"].shape), (1, 2))
        self.assertEqual((V89_ABILITY_IDLE_COEF, V89_ABILITY_IDLE_TAU), (-0.1, 80.0))
        self.assertEqual((V89_ACTIVE_STAR, V89_ACTIVE_HIT, V89_ACTIVE_KILL), (2.0, 0.5, 3.0))

    def test_short_run_writes_no_tip_during_warm(self):
        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full",
                            "--curriculum",
                            "v810",
                            "--rounds",
                            "2",
                            "--ticks",
                            "12",
                            "--skip-frozen",
                            "--skip-eval",
                            "--sample-every",
                            "0",
                            "--out",
                            tmp,
                            "--log",
                            str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
            root = Path(tmp)
        self.assertEqual(summary["cut"], "v8.10")
        self.assertEqual(summary["curriculum"], "v810")
        self.assertEqual(summary["rounds_ran"], 2)
        self.assertEqual(summary["star_warmup_ran"], 2)
        self.assertIsNone(summary["best_round"])
        self.assertEqual(summary["teachers_in_training"], ["v5", "v6"])
        self.assertNotIn("edge-cleaner", summary["teachers_in_training"])
        self.assertNotIn("kill-focus", summary["teachers_in_training"])
        self.assertEqual(summary["wasted_shot"], 0.0)
        self.assertEqual(summary["params"], 64109)
        self.assertIn("tank v8.10", text)
        self.assertIn("block=warm", text)
        self.assertIn("stars_per_wave=1", text)
        self.assertIn("seating=quad", text)
        self.assertIn("farmers=none", text)
        self.assertIn("cap=±1", text)
        self.assertNotIn("block=late", text)
        self.assertNotIn("stars_per_wave=5", text)
        self.assertFalse((root / "checkpoints" / "tip.json").exists())
        self.assertFalse(any(root.rglob("tip.json")))


class PathFartherDialTests(unittest.TestCase):
    """HARD-BLOCK: β scale, wave +1 cap, Δ-only pay. Sign, trigger, and opposite.

    Mid window is Chebyshev ≤ PATH_MID_HALF of (PATH_MID_CELL, PATH_MID_CELL):
    the centered box [5, 15] × [5, 15]. α is not scaled. The warm anneal
    still moves the base knobs; the window and the cap sit on top.
    """

    def test_mid_window_constants_are_the_centered_box(self):
        self.assertEqual(PATH_MID_CELL, 10)
        self.assertEqual(PATH_MID_HALF, 5)
        self.assertEqual(PATH_EDGE_CHEBYSHEV, 10)
        self.assertEqual(PATH_MID_CELL, MAP_SIZE // 2)
        self.assertEqual(PATH_EDGE_CHEBYSHEV, MAP_SIZE // 2)
        lo = PATH_MID_CELL - PATH_MID_HALF
        hi = PATH_MID_CELL + PATH_MID_HALF
        self.assertEqual((lo, hi), (5, 15))
        self.assertEqual(hi - lo + 1, 11)

    def test_farther_is_zero_inside_the_mid_and_positive_outside(self):
        lo = PATH_MID_CELL - PATH_MID_HALF
        hi = PATH_MID_CELL + PATH_MID_HALF
        for x in range(lo, hi + 1):
            for y in range(lo, hi + 1):
                self.assertEqual(path_farther_scale(x, y), 0.0, (x, y))
                self.assertEqual(path_shaping(4, 7, cell=(x, y)), 0.0, (x, y))
                self.assertEqual(path_wave_pay(4, 7, 0.0, cell=(x, y)), (0.0, 0.0), (x, y))
        # Edgeward step that stays inside the box: walk lengthens, β stays 0.
        self.assertEqual(path_shaping(0, 2, cell=(10, 12)), 0.0)
        self.assertEqual(path_shaping(2, 4, cell=(15, 15)), 0.0)
        self.assertEqual(path_shaping(1, 2, cell=(5, 5)), 0.0)
        # Opposite: just outside the box, the scale is positive and the term is negative.
        outside = (
            (lo - 1, PATH_MID_CELL),
            (hi + 1, PATH_MID_CELL),
            (PATH_MID_CELL, lo - 1),
            (PATH_MID_CELL, hi + 1),
            (4, 4),
            (16, 16),
        )
        for cell in outside:
            self.assertGreater(path_farther_scale(*cell), 0.0, cell)
            self.assertLess(path_shaping(3, 5, cell=cell), 0.0, cell)

    def test_edge_scale_is_monotone_and_full_on_the_border(self):
        previous = -1.0
        for dist in range(0, PATH_EDGE_CHEBYSHEV + 1):
            scale = path_farther_scale(PATH_MID_CELL, PATH_MID_CELL + dist)
            self.assertGreaterEqual(scale, previous)
            if dist <= PATH_MID_HALF:
                self.assertEqual(scale, 0.0)
            else:
                self.assertGreater(scale, previous)
                self.assertAlmostEqual(scale, (dist - PATH_MID_HALF) / (PATH_EDGE_CHEBYSHEV - PATH_MID_HALF))
            previous = scale
        self.assertAlmostEqual(path_farther_scale(0, 0), 1.0)
        self.assertAlmostEqual(path_farther_scale(0, PATH_MID_CELL), 1.0)
        self.assertAlmostEqual(path_farther_scale(MAP_SIZE - 1, MAP_SIZE - 1), 1.0)
        self.assertAlmostEqual(path_farther_scale(PATH_MID_CELL, 0), 1.0)
        self.assertAlmostEqual(path_farther_scale(10, 16), path_farther_scale(16, 10))
        self.assertLess(path_farther_scale(10, 16), path_farther_scale(10, 19))
        self.assertLess(path_farther_scale(10, 19), path_farther_scale(0, 10))
        self.assertAlmostEqual(
            path_shaping(8, 9, cell=(0, 10)),
            -V89_PATH_FARTHER,
        )
        self.assertAlmostEqual(
            path_shaping(8, 11, cell=(0, PATH_MID_CELL)),
            -3 * V89_PATH_FARTHER,
        )

    def test_wave_of_path_gains_is_capped_at_plus_one(self):
        wave = 0.0
        total = 0.0
        for _ in range(40):
            pay, wave = path_wave_pay(12, 11, wave, cell=(1, 1))
            total += pay
            self.assertLessEqual(wave, 1.0)
        self.assertAlmostEqual(total, V89_PATH_WAVE_CAP)
        self.assertAlmostEqual(wave, 1.0)
        self.assertLessEqual(total, 1.0)
        stopped, stopped_sum = path_wave_pay(11, 10, wave, cell=(1, 1))
        self.assertEqual(stopped, 0.0)
        self.assertAlmostEqual(stopped_sum, 1.0)
        # Warm α is louder. The cap is still +1, not 1.5.
        warm = 0.0
        warm_sum = 0.0
        for _ in range(20):
            pay, warm_sum = path_wave_pay(
                9,
                8,
                warm_sum,
                closer=V810_PATH_CLOSER_WARM,
                farther=V810_PATH_FARTHER_WARM,
                cell=(0, 0),
            )
            warm += pay
        self.assertAlmostEqual(warm, 1.0)
        self.assertNotAlmostEqual(warm, 1.5)
        self.assertGreater(path_shaping(9, 8, closer=V810_PATH_CLOSER_WARM, farther=V810_PATH_FARTHER_WARM), 0.15)

    def test_life_and_star_dominate_the_path_cap(self):
        self.assertEqual(V89_LIFE_LOSS, -2.0)
        self.assertEqual(V89_MOVE_STAR, 2.0)
        self.assertEqual(V89_PATH_WAVE_CAP, 1.0)
        self.assertLess(V89_PATH_WAVE_CAP, abs(V89_LIFE_LOSS))
        self.assertLess(V89_PATH_WAVE_CAP, V89_MOVE_STAR)
        self.assertLess(V89_PATH_WAVE_CAP, V89_SHOOT_KILL)
        match = _open_match(
            reward_mode="v89",
            max_ticks=20,
            path_closer=V810_PATH_CLOSER_WARM,
            path_farther=V810_PATH_FARTHER_WARM,
            path_wave_cap=1.0,
        )
        _put(match.tanks[0], 1, 10)
        _step(match)
        for step in range(1, 9):
            match.begin()
            _put(match.tanks[0], 1 + step, 10)
            match.finish({})
        self.assertAlmostEqual(match.parts[0]["move_path"], 1.0)
        self.assertLess(match.parts[0]["move_path"], abs(V89_LIFE_LOSS))
        self.assertLess(match.parts[0]["move_path"], V89_MOVE_STAR)

    def test_path_pays_only_on_a_true_distance_delta(self):
        for level in (0, 1, 5, 10, 21, PATH_FAR):
            self.assertEqual(path_shaping(level, level, cell=(1, 1)), 0.0)
            self.assertEqual(path_shaping(level, level, cell=(10, 10)), 0.0)
            self.assertEqual(path_wave_pay(level, level, 0.4, cell=(0, 0)), (0.0, 0.4))
        # The level is not a wage. A one-cell close pays α at every level.
        self.assertAlmostEqual(path_shaping(21, 20, cell=(1, 1)), path_shaping(3, 2, cell=(1, 1)))
        self.assertAlmostEqual(path_shaping(3, 2, cell=(1, 1)), V89_PATH_CLOSER)
        self.assertAlmostEqual(path_shaping(3, 2, cell=(10, 10)), V89_PATH_CLOSER)
        stood = _open_match(reward_mode="v89", max_ticks=4)
        _put(stood.tanks[0], 1, 1)
        for _ in range(4):
            _step(stood)
        self.assertEqual(stood.parts[0]["move_path"], 0.0)
        self.assertGreater(stood._v89_walk_dist(stood.tanks[0]), 0)

    def test_alpha_is_unscaled_and_warm_beta_still_anneals_under_the_window(self):
        self.assertEqual(V89_PATH_CLOSER, 0.05)
        self.assertEqual(V810_PATH_CLOSER_WARM, 0.20)
        self.assertEqual(V89_PATH_FARTHER, 0.02)
        self.assertEqual(V810_PATH_FARTHER_WARM, 0.08)
        self.assertAlmostEqual(path_shaping(6, 4, cell=(10, 10)), 2 * V89_PATH_CLOSER)
        self.assertAlmostEqual(path_shaping(6, 4, cell=(0, 0)), 2 * V89_PATH_CLOSER)
        self.assertAlmostEqual(
            path_shaping(6, 4, closer=V810_PATH_CLOSER_WARM, farther=V810_PATH_FARTHER_WARM, cell=(10, 12)),
            2 * V810_PATH_CLOSER_WARM,
        )
        self.assertEqual(
            path_shaping(4, 6, closer=V810_PATH_CLOSER_WARM, farther=V810_PATH_FARTHER_WARM, cell=(10, 10)),
            0.0,
        )
        self.assertAlmostEqual(
            path_shaping(4, 5, closer=V810_PATH_CLOSER_WARM, farther=V810_PATH_FARTHER_WARM, cell=(0, 10)),
            -V810_PATH_FARTHER_WARM,
        )
        # Omitting the cell is the raw knob. The match passes the cell.
        self.assertAlmostEqual(path_shaping(7, 10), -3 * V89_PATH_FARTHER)
        self.assertEqual(path_shaping(7, 10, cell=(10, 10)), 0.0)

    def test_match_zeroes_farther_in_the_mid_and_pays_it_outside(self):
        mid = _open_match(reward_mode="v89", max_ticks=20)
        _put(mid.tanks[0], 10, 10)
        _step(mid)
        mid.begin()
        _put(mid.tanks[0], 12, 14)
        mid.finish({})
        self.assertLessEqual(path_farther_scale(12, 14), 0.0)
        self.assertGreater(mid._v89_walk_dist(mid.tanks[0]), 0)
        self.assertEqual(mid.last_roles[0]["move"] - mid.last_roles[0]["shoot"], 0.0)
        self.assertEqual(mid.parts[0]["move_path"], 0.0)

        edge = _open_match(reward_mode="v89", max_ticks=20)
        _set_tile(edge, 0, 10, ".")
        _set_tile(edge, 0, 11, ".")
        _put(edge.tanks[0], 0, 10)
        _step(edge)
        edge.begin()
        _put(edge.tanks[0], 0, 11)
        edge.finish({})
        self.assertGreater(path_farther_scale(0, 11), 0.0)
        self.assertAlmostEqual(edge.last_roles[0]["move"] - edge.last_roles[0]["shoot"], -V89_PATH_FARTHER)
        self.assertLess(edge.parts[0]["move_path"], 0.0)

    def test_tip_gate_constants_are_untouched(self):
        self.assertFalse(v810_eval_due(1))
        self.assertFalse(v810_eval_due(V810_WARM_ROUNDS))
        self.assertTrue(v810_eval_due(V810_WARM_ROUNDS + V810_EVAL_NETS))
        self.assertFalse(v810_eval_due(V810_LATE_START))
        self.assertTrue(v810_eval_due(V810_LATE_START + 199))
        self.assertTrue(v810_eval_due(V810_ROUNDS))
        self.assertEqual(v810_path_dial(1)[2], 1.0)
        self.assertEqual(v810_path_dial(V810_LATE_START), (V89_PATH_CLOSER, V89_PATH_FARTHER, V89_PATH_WAVE_CAP))


class StandingOpsTests(unittest.TestCase):
    """Jacky 2026-10-21 sample cadence and train.sbatch.

    Fail closed on the opposite: a flat every-20 default, a schedule that
    samples more often than the staged windows, ``--sample-every 0`` still
    writing a dump, or ``tank/v8/train.sbatch`` missing or a symlink.
    """

    def test_default_staged_windows_are_not_flat_every_20(self):
        self.assertEqual((SAMPLE_EARLY_ROUNDS, SAMPLE_EARLY_EVERY, SAMPLE_LATE_EVERY), (1000, 100, 1000))
        for flags in ([], ["--full"], ["--smoke"], ["--full", "--curriculum", "v810"]):
            args = parse_args(flags)
            apply_defaults(args)
            self.assertIsNone(args.sample_every)
            self.assertNotEqual(args.sample_every, 20)
        early = [rnd for rnd in range(1, 1001) if sample_due(rnd, None)]
        flat_20 = [rnd for rnd in range(1, 1001) if rnd % 20 == 0]
        self.assertNotEqual(early, flat_20)
        self.assertEqual(early, list(range(100, 1001, 100)))
        self.assertLessEqual(len(early), 10)
        for left, right in zip(early, early[1:]):
            self.assertGreaterEqual(right - left, 100)
        for rnd in range(1, 1001):
            self.assertEqual(sample_due(rnd, None), rnd % 100 == 0, rnd)
        for rnd in (1, 20, 40, 50, 99, 101, 150, 999):
            self.assertFalse(sample_due(rnd, None), rnd)
        late = [rnd for rnd in range(1001, 5001) if sample_due(rnd, None)]
        self.assertEqual(late, [2000, 3000, 4000, 5000])
        for rnd in range(1001, 8001):
            self.assertEqual(sample_due(rnd, None), rnd % 1000 == 0, rnd)
        for rnd in (1100, 1200, 1500, 1900, 2001, 2500, 7100):
            self.assertFalse(sample_due(rnd, None), rnd)
        self.assertTrue(sample_due(7000, None))
        self.assertTrue(sample_due(1000, None))
        self.assertTrue(sample_due(2000, None))
        self.assertTrue(sample_due(80000, None))
        self.assertFalse(sample_due(0, None))
        self.assertFalse(sample_due(20, None))
        # A positive flag is the flat override. It is not what omit-the-flag does.
        self.assertTrue(sample_due(20, 20))
        self.assertTrue(sample_due(1100, 100))
        self.assertFalse(sample_due(1100, None))
        override = parse_args(["--full", "--sample-every", "20"])
        apply_defaults(override)
        self.assertEqual(override.sample_every, 20)
        self.assertNotEqual(
            [rnd for rnd in range(1, 2001) if sample_due(rnd, None)],
            [rnd for rnd in range(1, 2001) if sample_due(rnd, override.sample_every)],
        )

    def test_sample_every_zero_disables_and_writes_none(self):
        import tank.v8.train as train

        for rnd in (1, 20, 100, 1000, 1100, 2000, 80000):
            self.assertFalse(sample_due(rnd, 0), rnd)
            self.assertFalse(train.sample_due(rnd, 0), rnd)
        self.assertFalse(any(sample_due(rnd, 0) for rnd in range(1, 8001)))
        off = parse_args(["--full", "--sample-every", "0"])
        apply_defaults(off)
        self.assertEqual(off.sample_every, 0)
        self.assertEqual(train.sample_cadence_text(0), "off")
        self.assertEqual(train.sample_cadence_text(None), "staged(100 through 1000, then 1000)")
        body = Path(train.__file__).read_text()
        self.assertIn("if sample_due(phase_round, args.sample_every):", body)
        self.assertNotIn("phase_round % args.sample_every", body)
        self.assertNotIn("phase_round % 20", body)

        calls = []
        real_due = train.sample_due

        def wrapped(round_no, sample_every):
            calls.append((int(round_no), sample_every))
            return real_due(round_no, sample_every)

        train.sample_due = wrapped
        try:
            with tempfile.TemporaryDirectory() as tmp:
                log_path = Path(tmp) / "train.txt"
                with contextlib.redirect_stdout(io.StringIO()):
                    try:
                        summary = train.main(
                            [
                                "--full",
                                "--curriculum",
                                "v810",
                                "--rounds",
                                "2",
                                "--ticks",
                                "12",
                                "--skip-frozen",
                                "--skip-eval",
                                "--sample-every",
                                "0",
                                "--out",
                                tmp,
                                "--log",
                                str(log_path),
                            ]
                        )
                    finally:
                        stop_train_log()
                root = Path(tmp)
                self.assertEqual(calls, [(1, 0), (2, 0)])
                self.assertEqual(summary["sample_every"], 0)
                self.assertEqual(summary["sample_cadence"], "off")
                self.assertFalse(root.joinpath("samples").exists())
                self.assertEqual(list(root.rglob("round.md")), [])
                self.assertEqual(list(root.rglob("round.json")), [])
                self.assertNotIn("sample round", log_path.read_text())
        finally:
            train.sample_due = real_due

    def test_train_sbatch_exists_and_is_not_a_symlink(self):
        path = Path(__file__).resolve().parents[1] / "train.sbatch"
        self.assertEqual(path.parent.name, "v8")
        self.assertTrue(path.exists() or path.is_symlink())
        self.assertFalse(path.is_symlink())
        self.assertTrue(path.is_file())
        self.assertGreater(path.stat().st_size, 0)
        self.assertIn("run.sh", path.read_text())

    def test_sbatch_launchers_use_the_locked_gpu_node_header(self):
        """Jacky 2026-11-02: partition batch and conda base. Never EDIT_PARTITION."""
        root = Path(__file__).resolve().parents[1]
        locked = "#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL"
        conda = ". $HOME/anaconda3/etc/profile.d/conda.sh\nconda activate base\n"
        names = ("pilot.sbatch", "train.sbatch", "gate.sbatch")
        found = sorted(p.name for p in root.glob("*.sbatch"))
        self.assertEqual(found, sorted(names))
        for name in names:
            path = root / name
            self.assertFalse(path.is_symlink(), name)
            text = path.read_text()
            self.assertTrue(text.startswith("#!/bin/bash\n"), name)
            self.assertIn(locked, text, name)
            self.assertIn(conda, text, name)
            self.assertIn('cd "$HOME/tank"', text, name)
            self.assertIn("run.sh", text, name)
            self.assertNotIn("EDIT_PARTITION", text, name)
            self.assertNotIn("--partition=", text, name)
            self.assertNotIn("module load", text, name)
            self.assertNotIn("venv", text, name)


class V811Tests(unittest.TestCase):
    """HARD-BLOCK: v8.11 terms, parallel trunks, repair force, three advantages, late tip.

    Each new payment has a sign, the event that books it, and the opposite
    event that does not. v8.9 and v8.10 stay on their own curricula.
    """

    def _v811(self, **kw) -> Match:
        kw.setdefault("reward_mode", "v811")
        kw.setdefault("max_ticks", 8)
        return _open_match(**kw)

    def test_life_invalid_kit_grass_idle_and_empty_wave(self):
        from tank.v8.constants import V811_INVALID_MOVE, V811_TICK_IDLE, V811_WAVE
        from tank.v8.reward import grass_idle_pay, repair_pickup_bonus, v811_ability_idle, v811_life_loss

        self.assertEqual((v811_life_loss(2), v811_life_loss(1), v811_life_loss(0)), (-0.25, -0.75, -1.0))
        self.assertEqual(v811_life_loss(3), 0.0)
        self.assertAlmostEqual(v811_life_loss(2) + v811_life_loss(1) + v811_life_loss(0), -2.0)
        for start, left, pay in ((3, 2, -0.25), (2, 1, -0.75), (1, 0, -1.0)):
            match = self._v811(loadouts=["shield"] * 4)
            victim = match.tanks[0]
            victim.lives = start
            victim.hp = 1
            victim.spawn_guard = 0
            match.begin()
            match.hurt(victim, 1, shooter=1, cause="shell")
            match.finish({})
            self.assertEqual(victim.lives, left)
            self.assertAlmostEqual(match.parts[0]["move_life"], pay)
            self.assertEqual(match.parts[0]["idle_shoot"], 0.0)
            self.assertNotIn("move_life_shoot", match.parts[0])

        wall = self._v811()
        wall.tanks[0].hull = 0
        wall.begin()
        wall.finish({0: [{"type": "go"}]})
        self.assertAlmostEqual(wall.parts[0]["move_invalid"], V811_INVALID_MOVE)
        self.assertLess(wall.parts[0]["move_invalid"], 0.0)
        self.assertEqual(wall.parts[0]["idle_shoot"], 0.0)

        edge = self._v811()
        _set_tile(edge, 0, 10, ".")
        _put(edge.tanks[0], 0, 10)
        edge.tanks[0].hull = 3
        edge.begin()
        edge.finish({0: [{"type": "go"}]})
        self.assertAlmostEqual(edge.parts[0]["move_invalid"], V811_INVALID_MOVE)

        brick = self._v811()
        _set_tile(brick, 2, 1, "b")
        brick.tanks[0].hull = 1
        brick.begin()
        brick.finish({0: [{"type": "go"}]})
        self.assertEqual(brick.parts[0]["move_invalid"], 0.0)
        water = self._v811()
        _set_tile(water, 2, 1, "w")
        water.tanks[0].hull = 1
        water.begin()
        water.finish({0: [{"type": "go"}]})
        self.assertEqual(water.parts[0]["move_invalid"], 0.0)
        rival = self._v811()
        _put(rival.tanks[1], 2, 1)
        rival.tanks[0].hull = 1
        rival.begin()
        rival.finish({0: [{"type": "go"}]})
        self.assertEqual(rival.parts[0]["move_invalid"], 0.0)

        kit = self._v811()
        kit.tanks[0].hp = 1
        kit.pickups.append(Pickup("repair", kit.tanks[0].ux, kit.tanks[0].uy))
        _step(kit)
        self.assertEqual(kit.tanks[0].hp, 2)
        self.assertAlmostEqual(kit.parts[0]["move_repair"], repair_pickup_bonus(1))
        self.assertGreater(kit.parts[0]["move_repair"], 0.0)
        ability_heal = self._v811(loadouts=["repair"] * 4)
        ability_heal.tanks[0].hp = 1
        _step(ability_heal)
        self.assertEqual(ability_heal.tanks[0].hp, 2)
        self.assertEqual(ability_heal.parts[0]["move_repair"], 0.0)

        grass = self._v811()
        _set_tile(grass, 1, 1, "g")
        _step(grass)
        self.assertAlmostEqual(grass.parts[0]["grass_move"], grass_idle_pay(1))
        self.assertLess(grass.parts[0]["grass_move"], 0.0)
        self.assertGreater(grass.parts[0]["grass_move"], V811_TICK_IDLE)
        self.assertEqual(grass.parts[0]["idle_move"], 0.0)
        self.assertEqual(grass.parts[0]["idle_shoot"], 0.0)
        self.assertAlmostEqual(grass.parts[0]["idle_ability"], v811_ability_idle(1))
        self.assertNotAlmostEqual(grass.parts[0]["idle_ability"], grass.parts[0]["grass_move"])

        stood = self._v811()
        _step(stood)
        self.assertEqual(stood.parts[0]["grass_move"], 0.0)
        self.assertAlmostEqual(stood.parts[0]["idle_move"], V811_TICK_IDLE)
        self.assertLess(stood.parts[0]["idle_move"], 0.0)
        self.assertEqual(stood.parts[0]["idle_shoot"], 0.0)
        self.assertAlmostEqual(stood.parts[0]["idle_ability"], v811_ability_idle(1))
        self.assertNotAlmostEqual(stood.parts[0]["idle_move"], stood.parts[0]["idle_ability"])
        self.assertEqual(stood.parts[0]["rank_move"], 0.0)

        closer = self._v811(max_ticks=20)
        _set_tile(closer, 0, 10, ".")
        _set_tile(closer, 0, 11, ".")
        _put(closer.tanks[0], 0, 11)
        _step(closer)
        idle_at_mark = closer.parts[0]["idle_move"]
        closer.begin()
        _put(closer.tanks[0], 0, 10)
        closer.finish({})
        self.assertGreater(closer.last_roles[0]["move"], 0.0)
        self.assertAlmostEqual(closer.parts[0]["idle_move"], idle_at_mark)
        farther = self._v811(max_ticks=20)
        _set_tile(farther, 0, 10, ".")
        _set_tile(farther, 0, 11, ".")
        _put(farther.tanks[0], 0, 10)
        _step(farther)
        held_idle = farther.parts[0]["idle_move"]
        farther.begin()
        _put(farther.tanks[0], 0, 11)
        farther.finish({})
        self.assertAlmostEqual(farther.parts[0]["idle_move"] - held_idle, V811_TICK_IDLE)

        empty = self._v811(max_ticks=50)
        for _ in range(49):
            _step(empty)
        self.assertEqual(empty.tick, 49)
        self.assertEqual(empty.parts[0]["wave_move"], 0.0)
        _step(empty)
        self.assertEqual(empty.tick, 50)
        self.assertAlmostEqual(empty.parts[0]["wave_move"], V811_WAVE)
        self.assertLess(empty.parts[0]["wave_move"], 0.0)
        self.assertEqual(empty.parts[0]["rank_move"], 0.0)
        self.assertNotIn("wave_shoot", empty.parts[0])
        self.assertNotIn("wave_ability", empty.parts[0])

        hit = self._v811(max_ticks=50)
        hit.tanks[1].hp = 3
        hit.tanks[1].spawn_guard = 0
        hit.begin()
        hit.hurt(hit.tanks[1], 1, shooter=0, cause="shell")
        hit.finish({})
        while hit.tick < 50:
            _step(hit)
        self.assertAlmostEqual(hit.parts[0]["wave_move"], V811_WAVE)
        self.assertEqual(hit.parts[0]["shoot_hit"], 0.0)

        killed = self._v811(max_ticks=50)
        killed.tanks[1].hp = 1
        killed.tanks[1].lives = 1
        killed.tanks[1].spawn_guard = 0
        killed.begin()
        killed.hurt(killed.tanks[1], 1, shooter=0, cause="shell")
        killed.finish({})
        while killed.tick < 50:
            _step(killed)
        self.assertEqual(killed.parts[0]["wave_move"], 0.0)
        self.assertEqual(killed.parts[1]["wave_move"], 0.0)

        starred = self._v811(max_ticks=50)
        starred.pickups.append(Pickup("star", starred.tanks[0].ux, starred.tanks[0].uy))
        _step(starred)
        while starred.tick < 50:
            _step(starred)
        self.assertEqual(starred.parts[0]["wave_move"], 0.0)
        self.assertGreater(starred.parts[0]["move_star"], 0.0)

        kitted = self._v811(max_ticks=50)
        kitted.tanks[0].hp = 2
        kitted.pickups.append(Pickup("repair", kitted.tanks[0].ux, kitted.tanks[0].uy))
        _step(kitted)
        while kitted.tick < 50:
            _step(kitted)
        self.assertEqual(kitted.parts[0]["wave_move"], 0.0)
        self.assertGreater(kitted.parts[0]["move_repair"], 0.0)

        dead = self._v811(max_ticks=50)
        dead.tanks[0].alive = False
        dead.tanks[0].lives = 0
        dead.tanks[0].hp = 0
        for _ in range(50):
            _step(dead)
        self.assertEqual(dead.parts[0]["wave_move"], 0.0)

    def test_path_is_delta_only_flat_and_uncapped(self):
        import tank.v8.reward as reward_mod
        import tank.v8.sim as sim_mod
        from tank.v8.constants import V811_PATH_CLOSER, V811_PATH_FARTHER
        from tank.v8.reward import v811_path_shaping

        self.assertEqual((V811_PATH_CLOSER, V811_PATH_FARTHER), (0.04, 0.06))
        self.assertAlmostEqual(v811_path_shaping(4, 3), V811_PATH_CLOSER)
        self.assertGreater(v811_path_shaping(4, 3), 0.0)
        self.assertAlmostEqual(v811_path_shaping(4, 6), -2 * V811_PATH_FARTHER)
        self.assertLess(v811_path_shaping(4, 6), 0.0)
        self.assertEqual(v811_path_shaping(4, 4), 0.0)
        self.assertAlmostEqual(v811_path_shaping(80, 0), 80 * V811_PATH_CLOSER)
        self.assertGreater(v811_path_shaping(80, 0), 1.0)

        mid = self._v811(max_ticks=20)
        _put(mid.tanks[0], 10, 10)
        _step(mid)
        mid.begin()
        _put(mid.tanks[0], 10, 11)
        mid.finish({})
        self.assertAlmostEqual(mid.parts[0]["move_path"], -V811_PATH_FARTHER)

        edge = self._v811(max_ticks=20)
        _set_tile(edge, 0, 10, ".")
        _set_tile(edge, 0, 11, ".")
        _put(edge.tanks[0], 0, 10)
        _step(edge)
        edge.begin()
        _put(edge.tanks[0], 0, 11)
        edge.finish({})
        self.assertAlmostEqual(edge.parts[0]["move_path"], -V811_PATH_FARTHER)
        self.assertAlmostEqual(mid.parts[0]["move_path"], edge.parts[0]["move_path"])

        fat = self._v811(max_ticks=20)
        _step(fat)
        fat.tanks[0].v89_path_mark = 80
        _step(fat)
        self.assertGreater(fat.parts[0]["move_path"], 1.0)

        probed = self._v811(max_ticks=20)

        def boom(*_a, **_k):
            raise AssertionError("v811 path called the v8.10 dial")

        with unittest.mock.patch.object(reward_mod, "path_farther_scale", boom), unittest.mock.patch.object(
            sim_mod, "path_wave_pay", boom
        ):
            _step(probed)
            probed.tanks[0].v89_path_mark = 12
            _step(probed)
        self.assertNotEqual(probed.parts[0]["move_path"], 0.0)

    def test_shoot_and_ability_book_one_trunk(self):
        from tank.v8.constants import (
            V811_ACTIVE_BASE,
            V811_ACTIVE_KILL,
            V811_ACTIVE_STAR,
            V811_MOVE_KILL_SHARE,
            V811_MOVE_STAR,
            V811_MOVE_STAR_SHARE,
            V811_RICOCHET,
            V811_SHOOT_BREAK,
            V811_SHOOT_KILL,
        )
        from tank.v8.reward import v811_active, v811_role_rewards

        quiet = v811_role_rewards({"rank": 0.15, "stars": 1, "kills": 1, "hits": 4, "breaks": 1, "ricochets": 1})
        self.assertAlmostEqual(quiet["move"], V811_MOVE_STAR)
        self.assertAlmostEqual(quiet["shoot"], V811_SHOOT_KILL + V811_SHOOT_BREAK + V811_RICOCHET)
        self.assertEqual(quiet["ability"], 0.0)
        loud = v811_role_rewards(
            {"stars": 1, "kills": 1, "effect": True, "cast": True, "ability_idle": -0.2}
        )
        ability, share = v811_active(True, True, 1, 1)
        self.assertAlmostEqual(ability, V811_ACTIVE_BASE + V811_ACTIVE_STAR + V811_ACTIVE_KILL)
        self.assertAlmostEqual(share, V811_MOVE_STAR_SHARE + V811_MOVE_KILL_SHARE)
        self.assertAlmostEqual(loud["ability"], ability - 0.2)
        self.assertAlmostEqual(loud["move"], V811_MOVE_STAR + share)
        self.assertEqual(v811_active(False, True, 1, 1), (0.0, 0.0))
        later, later_share = v811_active(True, False, 1, 0)
        self.assertAlmostEqual(later, V811_ACTIVE_STAR)
        self.assertAlmostEqual(later_share, V811_MOVE_STAR_SHARE)
        self.assertNotAlmostEqual(later, V811_ACTIVE_BASE + V811_ACTIVE_STAR)

        brick = self._v811()
        _set_tile(brick, 5, 5, "b")
        brick.begin()
        brick._damage_tile(5, 5, owner=0)
        brick._damage_tile(5, 5, owner=0)
        brick.finish({})
        self.assertAlmostEqual(brick.parts[0]["shoot_break"], V811_SHOOT_BREAK)
        self.assertGreater(brick.parts[0]["shoot_break"], 0.0)
        self.assertEqual(brick.parts[0]["shoot_kill"], 0.0)

        bounce = self._v811()
        bounce.tanks[0].spawn_guard = 0

        class _Shell:
            bounces = 1

        bounce.begin()
        bounce.hurt(bounce.tanks[0], 1, bounce.tanks[0].seat, "shell", source=_Shell())
        bounce.finish({})
        self.assertAlmostEqual(bounce.parts[0]["shoot_ricochet"], V811_RICOCHET)
        self.assertLess(bounce.parts[0]["shoot_ricochet"], 0.0)
        self.assertEqual(bounce.parts[0]["shoot_kill"], 0.0)

        bomb = self._v811()
        bomb.tanks[0].spawn_guard = 0
        bomb.begin()
        bomb.hurt(bomb.tanks[0], 1, bomb.tanks[0].seat, "bomb")
        bomb.finish({})
        self.assertEqual(bomb.parts[0]["shoot_ricochet"], 0.0)
        self.assertEqual(bomb.parts[0]["shoot_kill"], 0.0)

        chip = self._v811()
        chip.tanks[1].spawn_guard = 0
        chip.begin()
        chip.hurt(chip.tanks[1], 1, shooter=0, cause="shell")
        chip.finish({})
        self.assertEqual(chip.parts[0]["shoot_hit"], 0.0)
        self.assertEqual(chip.parts[0]["shoot_kill"], 0.0)

        bare = self._v811(loadouts=["shield"] * 4)
        bare.tanks[1].hp = 1
        bare.tanks[1].spawn_guard = 0
        bare.begin()
        bare.hurt(bare.tanks[1], 1, shooter=0, cause="shell")
        bare.finish({})
        self.assertAlmostEqual(bare.parts[0]["shoot_kill"], V811_SHOOT_KILL)
        self.assertGreater(bare.parts[0]["shoot_kill"], 0.0)
        self.assertEqual(bare.parts[0]["active_ability"], 0.0)
        self.assertEqual(bare.parts[0]["active_move"], 0.0)

        live = self._v811(loadouts=["shield"] * 4)
        live.tanks[0].shield = 5
        live.tanks[0].shield_hp = 3
        live.tanks[1].hp = 1
        live.tanks[1].spawn_guard = 0
        live.begin()
        live.hurt(live.tanks[1], 1, shooter=0, cause="shell")
        live.finish({})
        self.assertAlmostEqual(live.parts[0]["shoot_kill"], V811_SHOOT_KILL)
        self.assertAlmostEqual(live.parts[0]["active_ability"], V811_ACTIVE_KILL)
        self.assertAlmostEqual(live.parts[0]["active_move"], V811_MOVE_KILL_SHARE)
        self.assertEqual(live.parts[0]["active_shoot"], 0.0)

        cast = self._v811(loadouts=["shield"] * 4)
        cast.begin()
        cast.finish({0: [{"type": "skill"}]})
        self.assertGreater(cast.tanks[0].shield, 0)
        self.assertAlmostEqual(cast.parts[0]["active_ability"], V811_ACTIVE_BASE)
        self.assertLess(cast.parts[0]["active_ability"], 0.0)
        self.assertEqual(cast.parts[0]["active_move"], 0.0)
        self.assertEqual(cast.parts[0]["idle_ability"], 0.0)
        held = cast.parts[0]["active_ability"]
        _step(cast)
        self.assertGreater(cast.tanks[0].shield, 0)
        self.assertAlmostEqual(cast.parts[0]["active_ability"], held)
        cast.pickups.append(Pickup("star", cast.tanks[0].ux, cast.tanks[0].uy))
        _step(cast)
        self.assertAlmostEqual(cast.parts[0]["move_star"], V811_MOVE_STAR)
        self.assertAlmostEqual(cast.parts[0]["active_move"], V811_MOVE_STAR_SHARE)
        self.assertAlmostEqual(cast.parts[0]["active_ability"], held + V811_ACTIVE_STAR)

        down = self._v811()
        down.pickups.append(Pickup("star", down.tanks[0].ux, down.tanks[0].uy))
        _step(down)
        self.assertAlmostEqual(down.parts[0]["move_star"], V811_MOVE_STAR)
        self.assertEqual(down.parts[0]["active_ability"], 0.0)
        self.assertEqual(down.parts[0]["active_move"], 0.0)
        self.assertEqual(down.parts[0]["rank_move"], 0.0)

    def test_repair_force_is_repair_loadout_only(self):
        from tank.v8.reward import repair_force_ready

        self.assertTrue(repair_force_ready("repair", 1, 0))
        self.assertTrue(repair_force_ready("repair", 2, 0))
        self.assertFalse(repair_force_ready("repair", 3, 0))
        self.assertFalse(repair_force_ready("repair", 1, 4))
        for skill in ("shield", "boost", "pierce", "cloak"):
            self.assertFalse(repair_force_ready(skill, 1, 0))

        forced = self._v811(loadouts=["repair", "shield", "pierce", "cloak"])
        forced.tanks[0].hp = 1
        forced.tanks[1].hp = 1
        _step(forced)
        self.assertEqual(forced.tanks[0].hp, 2)
        self.assertGreater(forced.tanks[0].skill_cd, 0)
        self.assertEqual(forced.parts[0]["move_repair"], 0.0)
        self.assertEqual(forced.tanks[1].hp, 1)
        self.assertEqual(forced.tanks[1].skill_cd, 0)

        full = self._v811(loadouts=["repair"] * 4)
        full.tanks[0].hp = 3
        _step(full)
        self.assertEqual(full.tanks[0].hp, 3)
        self.assertEqual(full.tanks[0].skill_cd, 0)

        cooling = self._v811(loadouts=["repair"] * 4)
        cooling.tanks[0].hp = 1
        cooling.tanks[0].skill_cd = 10
        _step(cooling)
        self.assertEqual(cooling.tanks[0].hp, 1)
        self.assertEqual(cooling.tanks[0].skill_cd, 9)

        old = _open_match(reward_mode="v89", max_ticks=5, loadouts=["repair"] * 4)
        old.tanks[0].hp = 1
        _step(old)
        self.assertEqual(old.tanks[0].hp, 1)
        self.assertEqual(old.tanks[0].skill_cd, 0)

    def test_parallel_trunks_skip_ability_on_cooldown(self):
        from tank.v8.features import ABILITY_ON_INDEX, ability_on_from_obs
        from tank.v8.model import ParallelNet, parallel_param_counts
        from tank.v8.train import sample_parallel

        counts = parallel_param_counts()
        self.assertEqual(counts["total"], 57394)
        self.assertEqual(sum(p.numel() for p in ParallelNet().parameters()), 57394)
        self.assertEqual(ABILITY_ON_INDEX, 348)
        self.assertEqual(ability_on_from_obs({"me": {"effects": {"shield": 4}}}), 1.0)
        self.assertEqual(ability_on_from_obs({"me": {"effects": {}, "pierce": True}}), 1.0)
        self.assertEqual(ability_on_from_obs({"me": {"effects": {"spawn_guard": 3}}}), 0.0)
        self.assertEqual(ability_on_from_obs({"me": {}}), 0.0)

        torch.manual_seed(0)
        net = ParallelNet()
        x = torch.zeros(1, 348)
        ready = torch.ones(1)
        off = torch.zeros(1, 1)
        on = torch.ones(1, 1)
        move_before = net(x, ready, off)["move"].detach().clone()
        with torch.no_grad():
            net.cast.bias.add_(3)
        move_after = net(x, ready, off)["move"]
        self.assertTrue(torch.equal(move_before, move_after))
        cast_off = net(x, ready, off)["cast"].detach().clone()
        with torch.no_grad():
            net.move_fc1.weight[:, -1] = 1
        moved = net(x, ready, on)
        self.assertFalse(torch.allclose(moved["move"], move_after))
        self.assertTrue(torch.allclose(moved["cast"], cast_off))

        with torch.no_grad():
            for name in ("enc_fc1", "enc_fc2", "move_fc1", "move_fc2", "ability_fc1", "ability_fc2"):
                getattr(net, name).bias.fill_(0.25)
        x_live = torch.ones(1, 348)
        net.zero_grad()
        net(x_live, ready, off)["move"].sum().backward()
        self.assertGreater(float(net.enc_fc1.weight.grad.abs().sum()), 0.0)
        self.assertGreater(float(net.move_fc1.weight.grad.abs().sum()), 0.0)
        self.assertIsNone(net.ability_fc1.weight.grad)

        net.zero_grad()
        net(x_live, ready, off)["cast"].sum().backward()
        self.assertGreater(float(net.enc_fc1.weight.grad.abs().sum()), 0.0)
        self.assertGreater(float(net.ability_fc1.weight.grad.abs().sum()), 0.0)
        move_grad = net.move_fc1.weight.grad
        self.assertTrue(move_grad is None or float(move_grad.abs().sum()) == 0.0)

        calls = []
        hook = net.ability_fc1.register_forward_hook(lambda *_a: calls.append(1))
        stale = net(x, ready, off)["cast"].detach().clone()
        self.assertEqual(len(calls), 1)
        skipped = net(x, torch.zeros(1), off)
        self.assertEqual(len(calls), 1)
        self.assertTrue(torch.equal(skipped["cast"], torch.zeros_like(skipped["cast"])))
        self.assertFalse(torch.equal(skipped["cast"], stale))
        hook.remove()

        mask = {"move": [1] * 5, "aim": [1] * 8, "fire": [1, 1], "bomb": [1, 1], "cast": [1, 1]}
        with torch.no_grad():
            net.cast.bias.zero_()
            net.cast.bias[1] = 20
        actions, logps, _values, flags, ok = sample_parallel(
            net, [0.0] * 348, mask, "cpu", False, 0.0, 0.0, False
        )
        self.assertTrue(ok)
        self.assertEqual(actions["cast"], 0)
        self.assertEqual(logps["ability"], 0.0)
        self.assertEqual(flags, {"policy": 0, "value": 0})
        with torch.no_grad():
            net.cast.bias.zero_()
            net.cast.bias[0] = 30
            net.cast.bias[1] = -30
        forced, flog, _fv, fflags, fok = sample_parallel(
            net, [0.0] * 348, mask, "cpu", False, 1.0, 0.0, True
        )
        self.assertTrue(fok)
        self.assertEqual(forced["cast"], 1)
        self.assertEqual(flog["ability"], 0.0)
        self.assertEqual(fflags, {"policy": 0, "value": 1})

    def test_three_advantage_streams_and_no_shared_value(self):
        from tank.v8.model import ParallelNet
        from tank.v8.train import role_gae

        args = parse_args(["--full", "--curriculum", "v811", "--rounds", "2", "--epochs", "1", "--entropy", "0"])
        apply_defaults(args)
        rows = []
        for rewards, done in (((1.0, 0.0, 0.0), False), ((0.0, 4.0, 0.0), False), ((0.0, 0.0, 7.0), True)):
            rows.append(
                TR(
                    feat=[0.0],
                    mask_move=[1],
                    mask_aim=[1],
                    mask_fire=[1],
                    mask_util=[1],
                    move=0,
                    aim=0,
                    fire=0,
                    util=0,
                    logp=0.0,
                    value=0.0,
                    reward_move=rewards[0],
                    reward_shoot=rewards[1],
                    reward_ability=rewards[2],
                    value_move=0.0,
                    value_shoot=0.1,
                    value_ability=0.2,
                    done=done,
                    gamma_next=1.0,
                )
            )
        adv, _ret, _load, _mc = role_gae(rows, args)
        self.assertNotEqual(adv["move"], adv["shoot"])
        self.assertNotEqual(adv["shoot"], adv["ability"])
        for row in rows:
            row.reward = row.reward_move + row.reward_shoot + row.reward_ability
            row.value = row.value_move
        summed, _ = gae(rows, args.lam, args.value_scale)
        self.assertNotEqual(adv["move"], summed)
        self.assertNotEqual(adv["shoot"], summed)
        self.assertNotEqual(adv["ability"], summed)

        torch.manual_seed(1)
        net = ParallelNet()
        before_move = net.value_move.bias.detach().clone()
        before_ability = net.value_ability.bias.detach().clone()
        batch = []
        for i in range(4):
            batch.append(
                TR(
                    feat=[0.0] * 348,
                    mask_move=[1, 1, 1, 1, 1],
                    mask_aim=[1] * 8,
                    mask_fire=[1, 1],
                    mask_util=[1, 1, 1],
                    mask_bomb=[1, 1],
                    mask_cast=[1, 0],
                    move=0,
                    aim=0,
                    fire=0,
                    util=0,
                    bomb=0,
                    cast=0,
                    logp=0.0,
                    logp_move=0.0,
                    logp_shoot=0.0,
                    logp_ability=0.0,
                    value=0.0,
                    value_move=0.0,
                    value_shoot=0.0,
                    value_ability=0.0,
                    reward_move=8.0,
                    reward_shoot=0.0,
                    reward_ability=8.0,
                    ability_on=0.0,
                    ability_policy=0,
                    ability_value=0,
                    done=(i == 3),
                    gamma_next=1.0,
                )
            )
        opt = torch.optim.Adam(net.parameters(), lr=1e-2)
        info = ppo_update(net, opt, batch, args, "cpu", entropy=0.0)
        self.assertGreater(info.get("steps", 0), 0)
        self.assertFalse(torch.equal(net.value_move.bias, before_move))
        self.assertTrue(torch.equal(net.value_ability.bias, before_ability))

    def test_tip_stays_late_and_full_default_is_v811(self):
        from tank.v8.constants import V810_EVAL_NETS, V810_LATE_START, V810_ROUNDS, V810_WARM_ROUNDS
        from tank.v8.train import V811_EARLY, v811_eval_due, v811_round_settings

        for rnd in (1, V810_WARM_ROUNDS, V810_WARM_ROUNDS + V810_EVAL_NETS, V810_LATE_START, V810_LATE_START + 199, V810_ROUNDS):
            self.assertEqual(v811_eval_due(rnd), v810_eval_due(rnd))
        self.assertFalse(v811_eval_due(1))
        self.assertFalse(v811_eval_due(V810_WARM_ROUNDS))
        self.assertTrue(v811_eval_due(V810_WARM_ROUNDS + V810_EVAL_NETS))
        self.assertFalse(v811_eval_due(V810_LATE_START))
        self.assertTrue(v811_eval_due(V810_LATE_START + 199))
        args = parse_args(["--full", "--curriculum", "v811"])
        apply_defaults(args)
        for rnd in (1, V810_WARM_ROUNDS, V810_LATE_START, V810_ROUNDS):
            row = v811_round_settings(rnd, args)
            self.assertEqual(row["path_closer"], 0.04)
            self.assertEqual(row["path_farther"], 0.06)
            self.assertIsNone(row["path_wave_cap"])
            self.assertEqual(row["sheet"], "v811")
        self.assertNotEqual(v810_round_settings(1, args)["path_closer"], 0.04)
        self.assertEqual(V811_EARLY.name, "v811")

        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full",
                            "--curriculum",
                            "v811",
                            "--rounds",
                            "2",
                            "--ticks",
                            "12",
                            "--skip-frozen",
                            "--skip-eval",
                            "--sample-every",
                            "0",
                            "--out",
                            tmp,
                            "--log",
                            str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
            root = Path(tmp)
        self.assertEqual(summary["cut"], "v8.11")
        self.assertEqual(summary["curriculum"], "v811")
        self.assertEqual(summary["rounds_ran"], 2)
        self.assertEqual(summary["star_warmup_ran"], 2)
        self.assertIsNone(summary["best_round"])
        self.assertEqual(summary["tip"], {})
        self.assertEqual(summary["params"], 57394)
        self.assertEqual(summary["params_by_trunk"]["total"], 57394)
        self.assertIn("encoder", summary["params_by_trunk"])
        self.assertIn("tank v8.11", text)
        self.assertIn("cap=off", text)
        self.assertIn("path=+0.0400/-0.0600", text)
        self.assertIn("ability_on=348", text)
        self.assertIn("block=warm", text)
        self.assertNotIn("block=late", text)
        self.assertFalse((root / "checkpoints" / "tip.json").exists())
        self.assertFalse(any(root.rglob("tip.json")))
        self.assertLessEqual(summary["parity_forward_max_abs"], 1e-5)


class V812Tests(unittest.TestCase):
    """HARD-BLOCK: break dial, star scale, dynamic path, 40k curriculum. v8.11 stays."""

    def _v812(self, **kw) -> Match:
        kw.setdefault("reward_mode", "v812")
        return _open_match(**kw)

    def _silence(self, match: Match, *keep: int) -> None:
        kept = set(keep)
        for tank in match.tanks:
            if tank.seat not in kept:
                tank.alive = False
                tank.lives = 0

    def test_break_sign_trigger_and_opposite(self):
        from tank.v8.constants import V812_BREAK_SIGHT, V812_SHOOT_BREAK
        from tank.v8.reward import axis_los_clear, v812_break_pay, v812_enemy_in_sight

        self.assertEqual(V812_SHOOT_BREAK, 0.01)
        self.assertEqual(V812_BREAK_SIGHT, -0.02)
        alone_base, alone_sight = v812_break_pay(1, 0)
        self.assertAlmostEqual(alone_base, 0.01)
        self.assertEqual(alone_sight, 0.0)
        self.assertGreater(alone_base, 0.0)
        seen_base, seen_sight = v812_break_pay(1, 1)
        self.assertAlmostEqual(seen_base, 0.01)
        self.assertAlmostEqual(seen_sight, -0.02)
        self.assertLess(seen_base + seen_sight, 0.0)
        self.assertAlmostEqual(seen_base + seen_sight, -0.01)
        self.assertEqual(v812_break_pay(0, 1), (0.0, 0.0))

        tiles = [["."] * 21 for _ in range(21)]
        self.assertFalse(v812_enemy_in_sight((5, 10), [], tiles))
        self.assertTrue(v812_enemy_in_sight((5, 10), [(8, 10)], tiles))
        self.assertTrue(v812_enemy_in_sight((5, 10), [(12, 10)], tiles))
        self.assertTrue(axis_los_clear(tiles, (5, 10), (12, 10)))
        self.assertFalse(v812_enemy_in_sight((5, 10), [(12, 16)], tiles))
        blocked = [row[:] for row in tiles]
        blocked[10][8] = "b"
        self.assertFalse(axis_los_clear(blocked, (5, 10), (12, 10)))
        self.assertFalse(v812_enemy_in_sight((5, 10), [(12, 10)], blocked))
        blocked[10][8] = "s"
        self.assertFalse(v812_enemy_in_sight((5, 10), [(12, 10)], blocked))
        blocked[10][8] = "m"
        self.assertFalse(v812_enemy_in_sight((5, 10), [(12, 10)], blocked))
        water = [row[:] for row in tiles]
        water[10][8] = "w"
        self.assertTrue(v812_enemy_in_sight((5, 10), [(12, 10)], water))
        walled = [row[:] for row in tiles]
        walled[10][6] = "s"
        self.assertTrue(v812_enemy_in_sight((5, 10), [(8, 10)], walled))

        quiet = self._v812()
        self._silence(quiet, 0)
        _put(quiet.tanks[0], 5, 10)
        _set_tile(quiet, 5, 8, "m")
        quiet.begin()
        quiet._damage_tile(5, 8, owner=0)
        quiet.finish({})
        self.assertAlmostEqual(quiet.parts[0]["shoot_break"], V812_SHOOT_BREAK)
        self.assertEqual(quiet.parts[0]["shoot_break_sight"], 0.0)
        self.assertGreater(quiet.parts[0]["shoot_break"], 0.0)

        near = self._v812()
        self._silence(near, 0, 1)
        _put(near.tanks[0], 5, 10)
        _put(near.tanks[1], 8, 10)
        _set_tile(near, 5, 8, "m")
        near.begin()
        near._damage_tile(5, 8, owner=0)
        near.finish({})
        self.assertAlmostEqual(near.parts[0]["shoot_break"], V812_SHOOT_BREAK)
        self.assertAlmostEqual(near.parts[0]["shoot_break_sight"], V812_BREAK_SIGHT)
        self.assertLess(near.parts[0]["shoot_break"] + near.parts[0]["shoot_break_sight"], 0.0)

        los = self._v812()
        self._silence(los, 0, 1)
        _put(los.tanks[0], 5, 10)
        _put(los.tanks[1], 12, 10)
        _set_tile(los, 5, 8, "m")
        los.begin()
        los._damage_tile(5, 8, owner=0)
        los.finish({})
        self.assertAlmostEqual(los.parts[0]["shoot_break_sight"], V812_BREAK_SIGHT)
        self.assertGreater(max(abs(5 - 12), abs(10 - 10)), 3)

        opposite = self._v812()
        self._silence(opposite, 0, 1)
        _put(opposite.tanks[0], 5, 10)
        _put(opposite.tanks[1], 12, 10)
        _set_tile(opposite, 8, 10, "b")
        _set_tile(opposite, 5, 8, "m")
        opposite.begin()
        opposite._damage_tile(5, 8, owner=0)
        opposite.finish({})
        self.assertAlmostEqual(opposite.parts[0]["shoot_break"], V812_SHOOT_BREAK)
        self.assertEqual(opposite.parts[0]["shoot_break_sight"], 0.0)
        self.assertGreater(opposite.parts[0]["shoot_break"], 0.0)

        dead = self._v812()
        self._silence(dead, 0)
        _put(dead.tanks[0], 5, 10)
        _put(dead.tanks[1], 6, 10)
        dead.tanks[1].alive = False
        dead.tanks[1].lives = 0
        _set_tile(dead, 5, 8, "m")
        dead.begin()
        dead._damage_tile(5, 8, owner=0)
        dead.finish({})
        self.assertEqual(dead.parts[0]["shoot_break_sight"], 0.0)

    def test_star_scale_and_unchanged_kills(self):
        from tank.v8.constants import (
            V811_ACTIVE_KILL,
            V811_MOVE_KILL_SHARE,
            V811_SHOOT_KILL,
            V812_ACTIVE_BASE,
            V812_ACTIVE_KILL,
            V812_ACTIVE_STAR,
            V812_MOVE_KILL_SHARE,
            V812_MOVE_STAR,
            V812_MOVE_STAR_SHARE,
            V812_SHOOT_BREAK,
            V812_SHOOT_KILL,
        )
        from tank.v8.reward import v812_active, v812_role_rewards

        self.assertEqual((V812_MOVE_STAR, V812_ACTIVE_STAR, V812_MOVE_STAR_SHARE), (6.0, 6.0, 3.0))
        self.assertEqual(V812_SHOOT_KILL, V811_SHOOT_KILL)
        self.assertEqual(V812_ACTIVE_KILL, V811_ACTIVE_KILL)
        self.assertEqual(V812_MOVE_KILL_SHARE, V811_MOVE_KILL_SHARE)
        self.assertEqual(V812_SHOOT_KILL, 3.0)
        self.assertEqual(V812_MOVE_KILL_SHARE, 1.5)

        quiet = v812_role_rewards({"stars": 1, "kills": 1, "breaks": 1, "ricochets": 0, "hits": 4})
        self.assertAlmostEqual(quiet["move"], V812_MOVE_STAR)
        self.assertAlmostEqual(quiet["shoot"], V812_SHOOT_KILL + V812_SHOOT_BREAK)
        self.assertEqual(quiet["ability"], 0.0)
        self.assertGreater(quiet["move"], 2.0)

        loud = v812_role_rewards({"stars": 1, "kills": 1, "effect": True, "cast": True})
        ability, share = v812_active(True, True, 1, 1)
        self.assertAlmostEqual(ability, V812_ACTIVE_BASE + V812_ACTIVE_STAR + V812_ACTIVE_KILL)
        self.assertAlmostEqual(share, V812_MOVE_STAR_SHARE + V812_MOVE_KILL_SHARE)
        self.assertAlmostEqual(loud["ability"], ability)
        self.assertAlmostEqual(loud["move"], V812_MOVE_STAR + share)
        self.assertEqual(v812_active(False, True, 1, 1), (0.0, 0.0))
        later, later_share = v812_active(True, False, 1, 0)
        self.assertAlmostEqual(later, V812_ACTIVE_STAR)
        self.assertAlmostEqual(later_share, V812_MOVE_STAR_SHARE)
        self.assertNotAlmostEqual(later, V812_ACTIVE_BASE + V812_ACTIVE_STAR)

        picked = self._v812(max_ticks=20)
        picked.begin()
        picked.tanks[0].v89_tick_stars = 1
        picked.finish({})
        self.assertAlmostEqual(picked.parts[0]["move_star"], V812_MOVE_STAR)
        self.assertGreater(picked.parts[0]["move_star"], 2.0)

        live = self._v812(loadouts=["shield"] * 4, max_ticks=20)
        live.tanks[0].shield = 5
        live.tanks[0].shield_hp = 3
        live.begin()
        live.tanks[0].v89_tick_cast = True
        live.tanks[0].v89_tick_stars = 1
        live.tanks[0].v89_tick_kills = 1
        live.finish({})
        self.assertAlmostEqual(live.parts[0]["active_ability"], V812_ACTIVE_BASE + V812_ACTIVE_STAR + V812_ACTIVE_KILL)
        self.assertAlmostEqual(live.parts[0]["active_move"], V812_MOVE_STAR_SHARE + V812_MOVE_KILL_SHARE)
        self.assertAlmostEqual(live.parts[0]["move_star"], V812_MOVE_STAR)
        self.assertAlmostEqual(live.parts[0]["shoot_kill"], V812_SHOOT_KILL)

        forced = self._v812(loadouts=["repair"] * 4)
        forced.tanks[0].hp = 1
        _step(forced)
        self.assertEqual(forced.tanks[0].hp, 2)
        self.assertEqual(forced.parts[0]["move_repair"], 0.0)
        shield = self._v812(loadouts=["shield"] * 4)
        shield.tanks[0].hp = 1
        _step(shield)
        self.assertEqual(shield.tanks[0].hp, 1)

    def test_path_is_delta_only_and_alpha_rises_as_d_falls(self):
        import math

        import tank.v8.reward as reward_mod
        import tank.v8.sim as sim_mod
        from tank.v8.constants import V812_PATH_ALPHA0, V812_PATH_BETA0, V812_PATH_D_MAX, V812_PATH_GAMMA
        from tank.v8.reward import v812_path_alpha_beta, v812_path_shaping

        self.assertEqual((V812_PATH_ALPHA0, V812_PATH_BETA0, V812_PATH_GAMMA, V812_PATH_D_MAX), (0.04, 0.06, 1.0, 40))
        near_a, near_b = v812_path_alpha_beta(0)
        far_a, far_b = v812_path_alpha_beta(V812_PATH_D_MAX)
        mid_a, mid_b = v812_path_alpha_beta(V812_PATH_D_MAX / 2)
        self.assertAlmostEqual(near_a, 0.04 * math.e)
        self.assertAlmostEqual(near_b, 0.06)
        self.assertAlmostEqual(far_a, 0.04)
        self.assertAlmostEqual(far_b, 0.06 * math.e)
        self.assertGreater(near_a, mid_a)
        self.assertGreater(mid_a, far_a)
        self.assertLess(near_b, mid_b)
        self.assertLess(mid_b, far_b)
        self.assertGreater(v812_path_shaping(5, 4), 0.0)
        self.assertLess(v812_path_shaping(4, 6), 0.0)
        self.assertEqual(v812_path_shaping(4, 4), 0.0)
        self.assertAlmostEqual(v812_path_shaping(5, 4), v812_path_alpha_beta(4)[0])
        self.assertAlmostEqual(v812_path_shaping(4, 6), -2 * v812_path_alpha_beta(6)[1])
        self.assertGreater(v812_path_shaping(1, 0), v812_path_shaping(20, 19))
        self.assertLess(abs(v812_path_shaping(0, 1)), abs(v812_path_shaping(19, 20)))
        self.assertGreater(v812_path_shaping(40, 0), 1.0)

        closer = self._v812(max_ticks=20)
        _put(closer.tanks[0], 10, 14)
        _step(closer)
        closer.begin()
        _put(closer.tanks[0], 10, 13)
        closer.finish({})
        self.assertGreater(closer.parts[0]["move_path"], 0.0)
        self.assertAlmostEqual(closer.parts[0]["move_path"], v812_path_shaping(4, 3))

        farther = self._v812(max_ticks=20)
        _put(farther.tanks[0], 10, 10)
        _step(farther)
        farther.begin()
        _put(farther.tanks[0], 10, 11)
        farther.finish({})
        self.assertLess(farther.parts[0]["move_path"], 0.0)
        self.assertAlmostEqual(farther.parts[0]["move_path"], v812_path_shaping(0, 1))

        still = self._v812(max_ticks=20)
        _put(still.tanks[0], 10, 12)
        _step(still)
        still.begin()
        still.finish({})
        self.assertEqual(still.parts[0]["move_path"], 0.0)

        probed = self._v812(max_ticks=20)

        def boom(*_a, **_k):
            raise AssertionError("v812 path called the mid-zero dial or the wave cap")

        with unittest.mock.patch.object(reward_mod, "path_farther_scale", boom), unittest.mock.patch.object(
            sim_mod, "path_wave_pay", boom
        ):
            _put(probed.tanks[0], 10, 12)
            _step(probed)
            probed.begin()
            _put(probed.tanks[0], 10, 11)
            probed.finish({})
        self.assertGreater(probed.parts[0]["move_path"], 0.0)

    def test_curriculum_40k_rewarm_and_late_tip(self):
        import inspect

        from tank.v8.constants import V810_WARM_LR, V810_WARM_LR_END, V812_LATE_START, V812_ROUNDS, V812_WARM_ROUNDS
        from tank.v8.train import V812_EARLY, v812_blocks, v812_eval_due, v812_path_knobs, v812_round_settings

        blocks = v812_blocks()
        self.assertEqual(blocks[0]["start"], 1)
        self.assertEqual(blocks[-1]["end"], V812_ROUNDS)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in blocks), V812_ROUNDS)
        warm = [block for block in blocks if block["block"] == "warm"]
        nets = [block for block in blocks if block["block"] == "nets"]
        late = [block for block in blocks if block["block"] == "late"]
        self.assertEqual(len(warm), 1)
        self.assertEqual(warm[0]["end"], V812_WARM_ROUNDS)
        self.assertEqual(len(nets), 7)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in nets), 28_000)
        self.assertEqual(len(late), 2)
        self.assertEqual(late[0]["start"], V812_LATE_START)
        self.assertEqual(sum(block["end"] - block["start"] + 1 for block in late), 8_000)
        self.assertTrue(all(block["end"] - block["start"] + 1 == 4_000 for block in blocks))
        self.assertTrue(warm[0]["reset"])
        self.assertTrue(nets[0]["reset"])
        self.assertFalse(late[0]["reset"])
        self.assertTrue(all(not block["copy"] for block in blocks))
        self.assertFalse(any(block.get("reset_weights") for block in blocks))

        args = parse_args(["--full", "--curriculum", "v812"])
        apply_defaults(args)
        self.assertEqual(args.rounds, 40_000)
        self.assertEqual(args.reward_sheet, "v812")
        row = v812_round_settings
        self.assertEqual(row(1, args)["block"], "warm")
        self.assertEqual(row(1, args)["sheet"], "v812")
        self.assertIsNone(row(1, args)["path_wave_cap"])
        self.assertFalse(row(1, args)["reset_weights"])
        self.assertFalse(row(1, args)["reset_optimizer"])
        self.assertEqual(v812_path_knobs(1), (0.16, 0.24))
        self.assertEqual(row(V812_WARM_ROUNDS, args)["path_alpha0"], 0.04)
        self.assertEqual(row(V812_WARM_ROUNDS, args)["path_beta0"], 0.06)
        self.assertEqual(row(V812_LATE_START, args)["block"], "late")
        self.assertEqual(row(V812_ROUNDS, args)["block"], "late")
        self.assertAlmostEqual(row(1, args)["lr"], V810_WARM_LR / 50)
        self.assertAlmostEqual(row(4_000, args)["lr"], V810_WARM_LR_END)
        self.assertAlmostEqual(row(4_001, args)["lr"], args.lr / 50)
        self.assertAlmostEqual(row(8_000, args)["lr"], args.lr_end)
        rewarm = row(8_001, args)["lr"]
        self.assertGreater(rewarm, row(8_000, args)["lr"])
        self.assertNotAlmostEqual(rewarm, args.lr / 50)
        self.assertAlmostEqual(rewarm, args.lr_end + (args.lr - args.lr_end) / 50)
        self.assertFalse(v812_eval_due(1))
        self.assertFalse(v812_eval_due(V812_WARM_ROUNDS))
        self.assertTrue(v812_eval_due(V812_WARM_ROUNDS + 500))
        self.assertFalse(v812_eval_due(V812_LATE_START))
        self.assertTrue(v812_eval_due(V812_LATE_START + 199))
        self.assertEqual(V812_EARLY.name, "v812")

        import tank.v8.train as train_mod

        src = inspect.getsource(train_mod.main)
        self.assertIn("The same Adam objects for the whole run", src)
        self.assertNotIn("opt.state.clear", src)
        self.assertNotIn(".reset_parameters()", src)

        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full",
                            "--curriculum",
                            "v812",
                            "--rounds",
                            "2",
                            "--ticks",
                            "12",
                            "--skip-frozen",
                            "--skip-eval",
                            "--sample-every",
                            "0",
                            "--out",
                            tmp,
                            "--log",
                            str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
            root = Path(tmp)
        self.assertEqual(summary["cut"], "v8.12")
        self.assertEqual(summary["curriculum"], "v812")
        self.assertEqual(summary["rounds_ran"], 2)
        self.assertEqual(summary["star_warmup_ran"], 2)
        self.assertIsNone(summary["best_round"])
        self.assertEqual(summary["tip"], {})
        self.assertEqual(summary["params"], 57394)
        self.assertIn("encoder", summary["params_by_trunk"])
        self.assertIn("tank v8.12", text)
        self.assertIn("cap=off", text)
        self.assertIn("path_a0=+0.1600/-0.2400", text)
        self.assertIn("ability_on=348", text)
        self.assertIn("block=warm", text)
        self.assertNotIn("block=late", text)
        self.assertFalse((root / "checkpoints" / "tip.json").exists())
        self.assertFalse(any(root.rglob("tip.json")))
        self.assertLessEqual(summary["parity_forward_max_abs"], 1e-5)

        kept = parse_args(["--full", "--curriculum", "v811"])
        apply_defaults(kept)
        self.assertEqual(kept.rounds, V811_ROUNDS)
        self.assertEqual(kept.reward_sheet, "v811")


class V812ATests(unittest.TestCase):
    """TK-M4 (Amendment A): floors, potential path, v7 teacher, seating, held pick, BC hooks. v812 stays locked.

    The other seats stay parked in the corners: two or more seats with lives
    keep the match running.
    """

    def _v812a(self, **kw) -> Match:
        kw.setdefault("reward_mode", "v812")
        kw.setdefault("v812a", True)
        return _open_match(**kw)

    def _locked(self, **kw) -> Match:
        kw.setdefault("reward_mode", "v812")
        return _open_match(**kw)

    def _tick(self, match: Match, seat: int = 0, move_to=None, between=None) -> tuple[float, float]:
        """One tick. Returns this tick's (move_path, idle_move) for ``seat``."""
        path0 = match.parts[seat]["move_path"]
        idle0 = match.parts[seat]["idle_move"]
        match.begin()
        if move_to is not None:
            _put(match.tanks[seat], *move_to)
        if between is not None:
            between(match)
        match.finish({})
        return match.parts[seat]["move_path"] - path0, match.parts[seat]["idle_move"] - idle0

    @staticmethod
    def _star(match: Match, x: int, y: int) -> None:
        from tank.v8.sim import Pickup

        match.pickups.append(Pickup("star", x * CELL_UNITS + CELL_UNITS // 2, y * CELL_UNITS + CELL_UNITS // 2))

    def test_m4_1_2_floors_bind_at_35_and_46_and_stay_finite(self):
        from tank.v8.constants import (
            V812A_ABILITY_IDLE_BIND,
            V812A_ABILITY_IDLE_FLOOR,
            V812A_GRASS_BIND,
            V812A_GRASS_FLOOR,
        )
        from tank.v8.reward import grass_idle_pay, v811_ability_idle, v812a_ability_idle, v812a_grass_idle_pay

        self.assertEqual((V812A_GRASS_FLOOR, V812A_ABILITY_IDLE_FLOOR), (-0.5, -0.5))
        self.assertEqual((V812A_GRASS_BIND, V812A_ABILITY_IDLE_BIND), (35, 46))
        self.assertEqual(v812a_grass_idle_pay(0), 0.0)
        self.assertEqual(v812a_ability_idle(0), 0.0)
        for t in range(1, 100_001):
            grass = v812a_grass_idle_pay(t)
            ability = v812a_ability_idle(t)
            self.assertTrue(math.isfinite(grass) and grass >= -0.5)
            self.assertTrue(math.isfinite(ability) and ability >= -0.5)
        for t in range(1, 35):
            self.assertEqual(v812a_grass_idle_pay(t), grass_idle_pay(t))
        self.assertGreater(grass_idle_pay(34), -0.5)
        self.assertLess(grass_idle_pay(35), -0.5)
        self.assertEqual(v812a_grass_idle_pay(35), -0.5)
        for t in range(1, 46):
            self.assertEqual(v812a_ability_idle(t), v811_ability_idle(t))
        self.assertGreater(v811_ability_idle(45), -0.5)
        self.assertLess(v811_ability_idle(46), -0.5)
        self.assertEqual(v812a_ability_idle(46), -0.5)
        # Past the bind no exp is evaluated, so a streak that would overflow is the floor.
        self.assertEqual(v812a_grass_idle_pay(10**9), -0.5)
        self.assertEqual(v812a_ability_idle(10**9), -0.5)

        on_grass = self._v812a(max_ticks=80)
        _put(on_grass.tanks[0], 10, 14)
        _set_tile(on_grass, 10, 14, "g")
        for _ in range(40):
            _step(on_grass)
        self.assertEqual(on_grass.tanks[0].v811_grass, 40)
        self.assertEqual(on_grass.tanks[0].v812a_counts["grass_floor"], 40 - 34)
        locked = self._locked(max_ticks=80)
        _put(locked.tanks[0], 10, 14)
        _set_tile(locked, 10, 14, "g")
        for _ in range(40):
            _step(locked)
        self.assertLess(locked.parts[0]["grass_move"], on_grass.parts[0]["grass_move"])
        self.assertAlmostEqual(
            on_grass.parts[0]["grass_move"], sum(v812a_grass_idle_pay(t) for t in range(1, 41)), places=9
        )

    def test_m4_3_phi_step_and_reverse_sum_to_zero(self):
        from tank.v8.reward import v812a_path_phi, v812a_path_shaping

        for alpha0 in (0.04, 0.16):
            self.assertEqual(v812a_path_phi(0, alpha0), 0.0)
            for d in range(0, 42):
                there = v812a_path_shaping(d, d + 1, alpha0)
                back = v812a_path_shaping(d + 1, d, alpha0)
                self.assertLess(there, 0.0)
                self.assertGreater(back, 0.0)
                self.assertAlmostEqual(there + back, 0.0, places=12)
            loop = [7, 8, 9, 8, 9, 10, 9, 8, 7]
            self.assertAlmostEqual(sum(v812a_path_shaping(a, b, alpha0) for a, b in zip(loop, loop[1:])), 0.0, places=12)
        self.assertTrue(math.isfinite(v812a_path_phi(42)))

    def test_m4_7_approach_within_2pct_of_shipped_alpha_sum(self):
        from tank.v8.reward import v812_path_shaping, v812a_path_shaping

        for alpha0 in (0.04, 0.16):
            for far in (5, 10, 20, 40):
                shipped = sum(v812_path_shaping(d, d - 1, alpha0, 0.06) for d in range(far, 0, -1))
                potential = sum(v812a_path_shaping(d, d - 1, alpha0) for d in range(far, 0, -1))
                self.assertGreater(potential, 0.0)
                self.assertLess(abs(potential - shipped) / shipped, 0.02)

    def test_m4_4_spawn_other_pickup_and_break_rebaseline_to_zero(self):
        from tank.v8.constants import V811_TICK_IDLE

        # Star spawn: d to the target drops 4 -> 2 for a tank that did not move.
        for match, amended in ((self._v812a(), True), (self._locked(), False)):
            _put(match.tanks[0], 10, 14)
            self.assertEqual(self._tick(match)[0], 0.0)
            path, idle = self._tick(match, between=lambda m: self._star(m, 10, 16))
            if amended:
                self.assertEqual(path, 0.0)
                self.assertAlmostEqual(idle, V811_TICK_IDLE)
                self.assertEqual(match.tanks[0].v812a_counts["rebase"], 1)
            else:
                self.assertGreater(path, 0.0)

        # Another seat takes the star tank 0 was nearest to; the target jumps far away.
        for match, amended in ((self._v812a(), True), (self._locked(), False)):
            _put(match.tanks[0], 10, 14)
            _put(match.tanks[1], 15, 16)
            self._star(match, 10, 16)
            self._star(match, 10, 3)
            self._tick(match)
            path, _idle = self._tick(match, between=lambda m: _put(m.tanks[1], 10, 16))
            self.assertEqual(match.tanks[1].stars, 1)
            self.assertEqual(match.tanks[0].stars, 0)
            if amended:
                self.assertEqual(path, 0.0)
                self.assertEqual(match.tanks[0].v812a_counts["rebase"], 1)
            else:
                self.assertLess(path, 0.0)

        # A wall opening a shortcut: unreachable (PATH_FAR) -> 4 cells, tank 0 stationary.
        for match, amended in ((self._v812a(), True), (self._locked(), False)):
            for x in range(1, 20):
                _set_tile(match, x, 12, "s")
            _set_tile(match, 10, 12, "m")
            _put(match.tanks[0], 10, 14)
            self._tick(match)
            path, _idle = self._tick(match, between=lambda m: m._damage_tile(10, 12, owner=1))
            self.assertEqual(match.tiles[12][10], ".")
            if amended:
                self.assertEqual(path, 0.0)
            else:
                self.assertGreater(path, 1.0)

    def test_m4_5_own_pickup_pays_minus_phi_then_zero(self):
        from tank.v8.reward import v812a_path_phi

        match = self._v812a()
        _put(match.tanks[0], 10, 14)
        self._star(match, 10, 12)
        self.assertEqual(self._tick(match)[0], 0.0)
        path, idle = self._tick(match, move_to=(10, 13))
        self.assertAlmostEqual(path, v812a_path_phi(1, match.path_alpha0) - v812a_path_phi(2, match.path_alpha0))
        self.assertEqual(idle, 0.0)
        path, idle = self._tick(match, move_to=(10, 12))
        self.assertEqual(match.tanks[0].stars, 1)
        self.assertAlmostEqual(path, -v812a_path_phi(1, match.path_alpha0), places=12)
        self.assertGreater(path, 0.0)
        self.assertEqual(idle, 0.0)
        path, _idle = self._tick(match)
        self.assertEqual(path, 0.0)
        self.assertIsNotNone(match.tanks[0].v89_path_mark)

    def test_m4_6_two_tick_dither_costs_two_idle_ticks(self):
        from tank.v8.constants import V811_TICK_IDLE

        def run(match, moves):
            _put(match.tanks[0], 10, 14)
            self._tick(match)
            total = 0.0
            for cell in moves:
                path, idle = self._tick(match, move_to=cell)
                total += path + idle
            return total

        still = run(self._v812a(), [(10, 14), (10, 14)])
        dither_match = self._v812a()
        dither = run(dither_match, [(10, 15), (10, 14)])
        self.assertAlmostEqual(still, 2 * V811_TICK_IDLE)
        self.assertAlmostEqual(dither, -0.10)
        self.assertAlmostEqual(dither, still)
        self.assertEqual(dither_match.tanks[0].v812a_counts["dither"], 1)
        locked_still = run(self._locked(), [(10, 14), (10, 14)])
        locked_dither = run(self._locked(), [(10, 15), (10, 14)])
        self.assertAlmostEqual(locked_still, -0.10)
        self.assertGreater(locked_dither, locked_still)

        approach = self._v812a()
        _put(approach.tanks[0], 10, 14)
        self._tick(approach)
        _path, idle = self._tick(approach, move_to=(10, 13))
        self.assertEqual(idle, 0.0)

    def test_m4_8_v7_teacher_bytes_and_league(self):
        from tank.v8.constants import V812A_POOL, V812A_V7, V812A_V7_SHA256
        from tank.v8.train import FROZEN, V812A

        data = (FROZEN / "v7.js").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), V812A_V7_SHA256)
        blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        self.assertEqual(blob, "023fa6331b9e9e60757872064ca9b2305a032056")
        self.assertEqual(V812A_V7, 6)
        self.assertEqual(V812A_POOL, (0, 1, 2, 3, 4, 5, 6))
        self.assertEqual(V812A.teachers[V812A_V7], ("v7", "shield", "v7.js"))
        self.assertEqual(set(V812A.teachers), {4, 5, 6})
        self.assertEqual((V812A.n_nets, V812A.v5, V812A.v6, V812A.v7), (4, 4, 5, 6))
        prov = (FROZEN / "PROVENANCE.md").read_text()
        self.assertIn(V812A_V7_SHA256, prov)
        self.assertIn("023fa6331b9e9e60757872064ca9b2305a032056", prov)

    def test_r2_seating_teachers_from_round_1(self):
        from collections import Counter

        from tank.v8.constants import V812_LATE_START
        from tank.v8.train import V812A, v812a_cycle, v812a_seating

        cycle = v812a_cycle(V812A)
        self.assertEqual(len(cycle), 35)
        self.assertEqual(len(set(cycle)), 35)
        self.assertEqual(Counter(b for combo in cycle for b in combo), {b: 20 for b in range(7)})
        self.assertEqual(v812a_seating(2, V812A), ("quad", [[0, 1, 2, 3]]))
        self.assertEqual(v812a_seating(4_000, V812A)[0], "quad")
        seen = Counter()
        for rnd in range(1, 141, 2):
            name, groups = v812a_seating(rnd, V812A)
            self.assertEqual(name, "teachers-4of7")
            self.assertEqual(len(groups), 1)
            seats = groups[0]
            self.assertEqual(len(set(seats)), 4)
            seen[tuple(sorted(seats))] += 1
        self.assertEqual(set(seen.values()), {2})
        self.assertEqual(len(seen), 35)
        teacher_odd = sum(1 for rnd in range(1, 8_001, 2) if any(b >= 4 for b in v812a_seating(rnd, V812A)[1][0]))
        self.assertGreater(teacher_odd, 3_000)
        for rnd in (V812_LATE_START, V812_LATE_START + 1, 40_000):
            self.assertEqual(v812a_seating(rnd, V812A)[0], "teachers-4of7")
        late = Counter(tuple(sorted(v812a_seating(r, V812A)[1][0])) for r in range(V812_LATE_START, V812_LATE_START + 140))
        self.assertEqual(set(late.values()), {4})

    def test_m7_eval_size_pick_on_upper_bound_and_locked_defaults(self):
        from tank.v8.train import V812A, checkpoint_score, choose_best, pick_score, summarize_eval

        args = parse_args(["--full"])
        apply_defaults(args)
        self.assertTrue(args.v812a)
        self.assertEqual((args.eval_rounds, args.scripted_tables), (20, 80))
        self.assertAlmostEqual(args.pick_z, 1.645)
        per_net = args.eval_rounds + args.scripted_tables // V812A.n_nets
        self.assertEqual(per_net, 40)
        locked = parse_args(["--full", "--curriculum", "v812"])
        apply_defaults(locked)
        self.assertFalse(locked.v812a)
        self.assertEqual((locked.eval_rounds, locked.scripted_tables, locked.pick_z), (3, 3, 0.0))
        explicit = parse_args(["--full", "--pick-z", "0"])
        apply_defaults(explicit)
        self.assertEqual(explicit.pick_z, 0.0)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--pick-z", "-1"]))

        row = {"mean_place": 1.0, "mean_score": 0.0, "mean_kills": 0.0, "se_place": 0.2}
        base = checkpoint_score(1.0, 0.0, 0.0)
        self.assertEqual(pick_score(row), base)
        self.assertAlmostEqual(pick_score(row, 1.645), base + 1.645 * 0.2)
        self.assertAlmostEqual(pick_score(dict(row, se_place=None), 1.645), base + 1.645 * 0.5)
        self.assertIsNone(pick_score({"mean_place": None}, 1.645))
        lucky = {"mean_place": 0.9, "mean_score": 0.0, "mean_kills": 0.0, "se_place": 0.4, "n": 5}
        steady = {"mean_place": 1.0, "mean_score": 0.0, "mean_kills": 0.0, "se_place": 0.05, "n": 40}
        report = {"0": lucky, "1": steady, "2": {"mean_place": None}, "3": {"mean_place": None}}
        self.assertEqual(choose_best(report, V812A), 0)
        self.assertEqual(choose_best(report, V812A, 1.645), 1)

        stats = [
            {"bots": [0, 1, 2, 3], "places": [0, 1, 2, 3], "shared_places": [0.0, 1.0, 2.0, 3.0], "scores": [3, 2, 1, 0], "seats": []},
            {"bots": [0, 1, 2, 3], "places": [2, 1, 0, 3], "shared_places": [2.0, 1.0, 0.0, 3.0], "scores": [1, 2, 3, 0], "seats": []},
        ]
        out = summarize_eval(stats, V812A)
        self.assertEqual(out["0"]["n"], 2)
        self.assertAlmostEqual(out["0"]["se_place"], 1.0)
        self.assertEqual(out["3"]["se_place"], 0.0)

    def test_m7_fresh_rescore_writes_selection_and_fresh_once(self):
        import unittest.mock

        import tank.v8.train as train
        from tank.v8.constants import V812A_FRESH_SEED_OFFSET

        args = parse_args(["--full"])
        apply_defaults(args)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            root = out / "checkpoints"
            (root / "net_01").mkdir(parents=True)
            meta = {"net": 1, "round": 9, "checkpoint_score": 0.8, "pick_score": 0.9, "mean_place": 0.8, "se_place": 0.06, "n": 40}
            (root / "tip.json").write_text(json.dumps(meta))
            (root / "net_01" / "top1.json").write_text(json.dumps(meta))
            fresh_row = {"n": 40, "mean_place": 1.3, "se_place": 0.1, "mean_score": 0.0, "mean_kills": 0.0}
            calls = []

            def fake(nets, pool, a, device, prefix="", league=None, seed_offset=0):
                calls.append(seed_offset)
                return {"1": fresh_row}

            with unittest.mock.patch.object(train, "held_league", fake):
                self.assertIsNone(train.fresh_rescore_tip([], None, args, "cpu", out, 8, train.V812A))
                fresh = train.fresh_rescore_tip([], None, args, "cpu", out, 9, train.V812A)
                again = train.fresh_rescore_tip([], None, args, "cpu", out, 9, train.V812A)
            self.assertIsNone(again)
            self.assertEqual(calls, [V812A_FRESH_SEED_OFFSET + 9])
            tip = json.loads((root / "tip.json").read_text())
            top = json.loads((root / "net_01" / "top1.json").read_text())
            self.assertEqual(tip["selection"]["checkpoint_score"], 0.8)
            self.assertEqual(tip["fresh"], fresh)
            self.assertEqual(top["fresh"], fresh)
            self.assertAlmostEqual(fresh["drift"], train.checkpoint_score(1.3, 0.0, 0.0) - 0.8)
            self.assertEqual(fresh["n"], 40)

    def test_r1_bc_kl_schedule_and_ppo_term(self):
        from tank.v8.model import ParallelNet
        from tank.v8.train import TR, bc_beta_at, masked_kl, ppo_update

        off = parse_args(["--full"])
        apply_defaults(off)
        self.assertEqual(off.bc_kl0, 0.0)
        self.assertEqual(bc_beta_at(1, off), 0.0)
        on = parse_args(["--full", "--bc-init", "bc.pt"])
        apply_defaults(on)
        self.assertEqual((on.bc_kl0, on.bc_kl_rounds), (0.1, 8_000))
        self.assertAlmostEqual(bc_beta_at(1, on), 0.1)
        self.assertAlmostEqual(bc_beta_at(4_001, on), 0.05)
        self.assertEqual(bc_beta_at(8_001, on), 0.0)
        self.assertEqual(bc_beta_at(30_000, on), 0.0)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            apply_defaults(parse_args(["--full", "--curriculum", "v810", "--bc-init", "bc.pt"]))

        p = torch.tensor([[1.0, 0.0, -1.0]])
        mask = torch.tensor([[1.0, 1.0, 0.0]])
        self.assertAlmostEqual(float(masked_kl(p, p, mask)), 0.0, places=7)
        self.assertGreater(float(masked_kl(p, torch.tensor([[0.0, 1.0, 5.0]]), mask)), 0.0)
        self.assertAlmostEqual(
            float(masked_kl(p, torch.tensor([[1.0, 0.0, 50.0]]), mask)), 0.0, places=6
        )

        torch.manual_seed(3)
        net = ParallelNet()
        ref = copy.deepcopy(net)
        batch = [
            TR(
                feat=[0.01 * i] * 348,
                mask_move=[1, 1, 1, 1, 1],
                mask_aim=[1] * 8,
                mask_fire=[1, 1],
                mask_util=[1, 1, 1],
                mask_bomb=[1, 1],
                mask_cast=[1, 1],
                move=i % 5,
                aim=i % 8,
                fire=i % 2,
                util=0,
                bomb=0,
                cast=i % 2,
                logp=0.0,
                value=0.0,
                reward_move=1.0,
                reward_shoot=0.0,
                reward_ability=0.0,
                ability_policy=1,
                ability_value=1,
                done=(i == 5),
            )
            for i in range(6)
        ]
        opt = torch.optim.Adam(net.parameters(), lr=1e-3)
        info = ppo_update(net, opt, batch, on, "cpu", entropy=0.0, bc_ref=ref, bc_beta=0.1)
        self.assertIn("bc_kl", info)
        self.assertAlmostEqual(info["bc_beta"], 0.1)
        self.assertTrue(math.isfinite(info["bc_kl"]))
        plain_net = copy.deepcopy(ref)
        plain = ppo_update(plain_net, torch.optim.Adam(plain_net.parameters(), lr=1e-3), batch, off, "cpu", entropy=0.0)
        self.assertNotIn("bc_kl", plain)

    def test_r1_heads_from_realised_round_trip(self):
        from tank.v8.actions import commands_from_split, heads_from_realised, plan_intent

        match = self._v812a()
        _put(match.tanks[0], 10, 10)
        match.tanks[0].hull = 0
        match.tanks[0].turret = 3
        obs = match.observation(0, consume=False)
        legal = masks(obs)
        self.assertEqual(legal["move"], [1, 1, 1, 1, 1])
        for go_dir in (None, 0, 1, 2, 3):
            for turret in (0, 3, 7):
                for fired in (False, True):
                    for cast in (False, True):
                        heads = heads_from_realised(go_dir, turret, fired, cast, False)
                        cmds = commands_from_split(
                            obs, heads["move"], heads["aim"], heads["fire"], heads["bomb"], heads["cast"], legal=legal
                        )
                        want = {"go_dir": go_dir, "turret": turret, "fired": fired and bool(legal["fire"][1]), "cast": cast and bool(legal["cast"][1]), "bombed": False}
                        self.assertEqual(plan_intent(obs, cmds), want)
        self.assertEqual(heads_from_realised(None, 11, False, False, True), {"move": 0, "aim": 3, "fire": 0, "bomb": 1, "cast": 0})

    def test_r1_rec_match_logs_realised_steps(self):
        from tank.v8.bc import RecMatch, label_row, realised

        match = RecMatch(
            seed=0,
            map_name="iron",
            max_ticks=50,
            reward_mode="v812",
            v812a=True,
            loadouts=["shield"] * 4,
            shell_rules="platform",
            engine="platform",
        )
        for y in range(match.size):
            for x in range(match.size):
                match.tiles[y][x] = "s" if x in (0, match.size - 1) or y in (0, match.size - 1) else "."
                match.hp_grid[y][x] = 0
        for tank, (x, y) in zip(match.tanks, ((10, 10), (19, 1), (19, 19), (1, 19))):
            _put(tank, x, y)
        match.tanks[0].hull = 1
        start = {"rec": 0, "shots": int(match.tanks[0].shots)}
        match.begin()
        obs = match.observation(0, consume=False)
        match.tanks[0].queue = [{"type": "skill"}, {"type": "aim", "dir": 5}, {"type": "go"}]
        match.finish({})
        match.begin()
        match.finish({})
        step = realised(match, 0, start)
        self.assertEqual(step["go_dir"], 1)
        self.assertTrue(step["cast"])
        self.assertEqual(step["turret"], 5)
        self.assertFalse(step["fired"])
        heads, legal, ok = label_row(obs, step, fire_guard=True)
        self.assertEqual((heads["move"], heads["aim"], heads["cast"]), (2, 5, 1))
        self.assertTrue(all(ok.values()))
        self.assertEqual(copy.deepcopy(match).rec, match.rec)

    def test_m6_gate_rotation_and_summary(self):
        from tank.v8.gate_v7 import rotate, summarize_gate

        self.assertEqual(rotate([9, 6, 4, 5], 0), [9, 6, 4, 5])
        self.assertEqual(rotate([9, 6, 4, 5], 1), [5, 9, 6, 4])
        for r in range(4):
            self.assertEqual(rotate([9, 6, 4, 5], r)[r], 9)

        def res(seed, deltas):
            rows = [
                {"seed": seed, "rot": r, "delta": d, "cand": {"place": 2.0 + d, "stars": 1, "kills": 0}, "v7_same_seat": {"place": 2.0, "stars": 3, "kills": 1}}
                for r, d in enumerate(deltas)
            ]
            return {"seed": seed, "rows": rows, "trio": []}

        better = [res(s, [-0.5, -0.25, -0.5, -0.75]) for s in range(200)]
        out = summarize_gate(better, 1.645, 200)
        self.assertTrue(out["pass"])
        self.assertAlmostEqual(out["mean_delta"], -0.5)
        thin = summarize_gate(better[:50], 1.645, 200)
        self.assertFalse(thin["pass"])
        mixed = [res(s, [(-1.0) ** s] * 4) for s in range(200)]
        self.assertFalse(summarize_gate(mixed, 1.645, 200)["pass"])
        same = [res(s, [0.0] * 4) for s in range(200)]
        self.assertFalse(summarize_gate(same, 1.645, 200)["pass"])

    def test_m6_gate_v7_against_itself_is_zero(self):
        from tank.v8.gate_v7 import main as gate_main

        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            path = Path(tmp) / "gate.json"
            code = gate_main(["--cand", "v7", "--seeds", "1", "--min-seeds", "1", "--one-v-three", "0", "--ticks", "120", "--out", str(path)])
            report = json.loads(path.read_text())
        self.assertEqual(code, 1)
        self.assertEqual(report["summary"]["mean_delta"], 0.0)
        self.assertEqual(report["summary"]["n_pairs"], 4)
        self.assertEqual(report["cand_sha256"], report["v7_sha256"])
        self.assertTrue(all(row["delta"] == 0.0 for res in report["rows"] for row in res["rows"]))

    def test_full_v812a_smoke_logs_version_and_counters(self):
        import tank.v8.train as train

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "train.txt"
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    summary = train.main(
                        [
                            "--full",
                            "--rounds",
                            "2",
                            "--ticks",
                            "12",
                            "--skip-frozen",
                            "--skip-eval",
                            "--sample-every",
                            "0",
                            "--out",
                            tmp,
                            "--log",
                            str(log_path),
                        ]
                    )
                finally:
                    stop_train_log()
            text = log_path.read_text()
        self.assertEqual(summary["cut"], "v8.12a")
        self.assertEqual(summary["curriculum"], "v812a")
        self.assertTrue(summary["v812a"])
        self.assertEqual(summary["teachers_in_training"], ["v5", "v6", "v7"])
        self.assertIn("VERSION tank-v8.12a", text)
        self.assertIn("sheet=v812a", text)
        self.assertIn("grass_floor=-0.5 ability_idle_floor=-0.5", text)
        self.assertIn("v812a-counters", text)
        self.assertIn("teachers-4of7", text)


if __name__ == "__main__":
    unittest.main()
