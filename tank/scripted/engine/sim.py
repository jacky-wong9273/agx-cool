"""Lockstep rsi-tank-3.1 match.

Physics that the v3 replay measured (movement sixths, shell cells, shield
timing, score) live here. Branchy rules run per match; the trainer stacks
decisions into one CUDA (or CPU) policy batch. See docs/tank/v8/README.md
for the calibration notes and the assumptions list.

``engine="platform"`` is the agx.cool executor, call cadence, vision,
observation schema, and combat details measured on 32 platform replays and
28 training.jsonl files (``python3 -m tank.scripted.engine.platform_check``). The
"Simulator parity" table in docs/tank/v8/TRAINING.md lists each rule and
its count. ``engine="v8.2"`` keeps the v8.2/v8.3 simulator.
"""

from __future__ import annotations

import random
from collections import deque
from dataclasses import dataclass, field

from tank.scripted.engine.arena import SPAWN_CELLS, load_map, orbit, tile_hp_grid
from tank.scripted.engine.constants import (
    ABILITY_HORIZON,
    ABILITY_SUCCESS,
    ABILITY_WASTE,
    BOMB_CD,
    BOMB_DAMAGE,
    BOMB_DAMAGE_V82,
    BOMB_FUSE,
    BOMB_RADIUS,
    BOOST_TIME,
    BOOST_TIME_V82,
    CELL_UNITS,
    CLOAK_TIME,
    CLOAK_TIME_V82,
    FIRE_CD_MAX,
    FORFEIT_RATE,
    HEAD4,
    HEAD8,
    IDLE_NEAR,
    IDLE_PENALTY,
    IDLE_STAR_PRESENT,
    LIVES,
    MAP_SIZE,
    MAX_AMMO,
    MAX_BOUNCES,
    MAX_HP,
    MAX_TICKS,
    MIN_ACT_GAP,
    PASSABLE,
    PATH_FAR,
    PIERCE_DAMAGE,
    PIERCE_TIME,
    PIERCE_TIME_V82,
    RELOAD_TICKS,
    REPAIR_HP,
    RESPAWN_DELAY,
    REVEAL_TICKS,
    SCORE_KILL,
    SCORE_LIFE,
    SCORE_STAR,
    SHELL_DAMAGE,
    SHELL_RANGE,
    SHIELD_HP,
    SHIELD_TIME,
    SKILL_CD,
    SKILL_CD_MAX,
    SOLID,
    SPAWN_GUARD_TIME,
    SPEED_BOOST,
    SPEED_NORMAL,
    STAR_CELLS,
    STAR_DENIED,
    STAR_PERIOD,
    SUPPLY_PERIOD,
    SUPPLY_PHASE,
    USELESS_MOVE_WALL,
    USELESS_SELF_BOMB,
    USELESS_WALL_FIRE,
    V89_ACTIVE_HIT,
    V89_ACTIVE_KILL,
    V89_ACTIVE_STAR,
    V89_MOVE_STAR,
    V89_PATH_CLOSER,
    V89_PATH_FARTHER,
    V89_PATH_WAVE_CAP,
    V89_RICOCHET,
    V89_SHOOT_BREAK,
    V89_SHOOT_HIT,
    V89_SHOOT_KILL,
    V89_UNSEEN_CANCEL,
    V89_UNSEEN_ENTER,
    V89_WAVE,
    V811_INVALID_MOVE,
    V811_MOVE_STAR,
    V811_PATH_CLOSER,
    V811_PATH_FARTHER,
    V811_RICOCHET,
    V812_MOVE_STAR,
    V812_PATH_ALPHA0,
    V812_PATH_BETA0,
    V812_SHOOT_KILL,
    V812A_ABILITY_IDLE_FLOOR,
    V812A_DITHER_NEAR,
    V812A_GRASS_FLOOR,
    V811_SHOOT_BREAK,
    V811_SHOOT_KILL,
    V811_TICK_IDLE,
    V811_WAVE,
    VISION_RANGE,
)
from tank.scripted.engine.reward import (
    BREADCRUMBS,
    PLACE_KEYS,
    ability_idle_penalty,
    dense_rank_bonus,
    forfeit_penalty,
    life_loss_penalty,
    official_rules,
    path_wave_pay,
    place_bonus,
    points_place_bonus,
    repair_pickup_bonus,
    shared_place_bonus,
    shares_ties,
    taken_out_penalty,
    uses_dense,
    uses_forfeit,
    uses_shaping,
    uses_taken_out,
    v811_ability_idle,
    v811_active,
    v811_life_loss,
    v811_path_shaping,
    v812_active,
    v812_break_pay,
    v812_enemy_in_sight,
    v812_path_shaping,
    v812a_ability_idle,
    v812a_grass_idle_pay,
    v812a_path_shaping,
    grass_idle_pay,
    repair_force_ready,
    window_center,
    window_dense,
    window_idle,
)
from tank.scripted.engine import ricochet

_V89_PARTS = (
    # Each name is one PPO payment. Idle and the effect additives are stored
    # once per role so those streams sum to the reward the trainer consumes.
    # Points-rank and the empty wave are move-only. They stay 0 unless
    # reward_mode is ``v89``.
    "rank_move",
    "wave_move",
    "idle_move",
    "idle_shoot",
    "idle_ability",
    "active_move",
    "active_shoot",
    "active_ability",
    "move_star",
    "move_life",
    "move_path",
    "move_unseen",
    "move_repair",
    "shoot_kill",
    "shoot_hit",
    "shoot_break",
    "shoot_ricochet",
)
# v8.11 parts. They stay 0 unless reward_mode is ``v811``.
_V811_PARTS = (
    "grass_move",
    "move_invalid",
)
# v8.12. The sight charge is the additional −0.02. It stays 0 on v8.11.
_V812_PARTS = ("shoot_break_sight",)
REWARD_TERMS = (
    "dense",
    "taken_out",
    "place",
    "idle",
    "star_denied",
    "wasted",
    "wall_fire",
    "move_wall",
    "self_bomb",
    "ability",
) + _V89_PARTS + _V811_PARTS + _V812_PARTS
# The same reward split finer for the per-seat log: dense is stars + kills
# + hp_lost + center. Both splits sum to the reward the seat was paid.
# wall_fire, move_wall, self_bomb, and ability are the v8.8 charges. They
# stay 0 unless the match was built with ``ability_scale``.
PART_TERMS = (
    "stars",
    "kills",
    "hp_lost",
    "taken_out",
    "place",
    "idle",
    "star_denied",
    "center",
    "wasted",
    "wall_fire",
    "move_wall",
    "self_bomb",
    "ability",
) + _V89_PARTS + _V811_PARTS + _V812_PARTS
RULES = ("v8.2", "official")
# v8.2: brick and mound bounce a shell back, steel kills it, own shells pass
# through their owner. platform: the rsi-tank-3.1 rules page plus the trace
# geometry in tank/v8/ricochet.py.
SHELL_RULES = ("v8.2", "platform")
# platform: the measured executor, cadence, vision and schema (module docstring).
ENGINES = ("v8.2", "platform")
HULL_COMMANDS = ("go", "turn", "wait")
TURRET_COMMANDS = ("aim", "fire", "skill", "bomb")
SKILLS = ("shield", "boost", "pierce", "cloak", "repair")


def official_score(kills: int, stars: int, lives: int) -> int:
    return SCORE_KILL * kills + SCORE_STAR * stars + SCORE_LIFE * lives


def spawn_index(seat: int, shift: int = 2) -> int:
    """Spawn of a seat. v8.2 fixes shift 2 (the v3 roster).

    TRACE: on the platform every one of 32 rosters is a rotation,
    spawn = (seat + k) % 4, with k drawn per match.
    """
    return (seat + shift) % 4


def segment_meets_box(ax: int, ay: int, bx: int, by: int, x0: int, y0: int, x1: int, y1: int) -> bool:
    """Exact test: does segment a-b touch the closed box [x0, x1] x [y0, y1]? Integer inputs."""
    if max(min(ax, bx), x0) > min(max(ax, bx), x1) or max(min(ay, by), y0) > min(max(ay, by), y1):
        return False
    dx, dy = bx - ax, by - ay
    sides = [dx * (cy - ay) - dy * (cx - ax) for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    return not (all(s > 0 for s in sides) or all(s < 0 for s in sides))


def line_of_sight(tiles, a: tuple[int, int], b: tuple[int, int]) -> bool:
    """Platform vision line: the segment between the two cell centers.

    Blocked when it touches any steel, brick or mound cell (closed box) other
    than the two end cells. Water, grass and tanks do not block. TRACE: with
    the range and grass/cloak rules, 11,830 of 11,830 rival sightings.
    """
    ax, ay = 2 * a[0] + 1, 2 * a[1] + 1
    bx, by = 2 * b[0] + 1, 2 * b[1] + 1
    size = len(tiles)
    for y in range(min(a[1], b[1]), max(a[1], b[1]) + 1):
        for x in range(min(a[0], b[0]), max(a[0], b[0]) + 1):
            if (x, y) == a or (x, y) == b:
                continue
            if 0 <= y < size and 0 <= x < len(tiles[y]) and tiles[y][x] not in SOLID:
                continue
            if segment_meets_box(ax, ay, bx, by, 2 * x, 2 * y, 2 * x + 2, 2 * y + 2):
                return False
    return True


def path_field(tiles, sources) -> list[list[int]]:
    """Walking cells from every cell to the nearest source, −1 where none is reachable.

    4-connected over passable tiles (open and grass). Tanks, bombs, and
    pickups do not block: the field is the terrain a tank can walk once
    rivals move. A source that is not passable is skipped.
    """
    size = len(tiles)
    dist = [[-1] * len(row) for row in tiles]
    queue = deque()
    for x, y in sources:
        if 0 <= y < size and 0 <= x < len(tiles[y]) and tiles[y][x] in PASSABLE and dist[y][x] < 0:
            dist[y][x] = 0
            queue.append((x, y))
    while queue:
        x, y = queue.popleft()
        step = dist[y][x] + 1
        for dx, dy in HEAD4:
            nx, ny = x + dx, y + dy
            if 0 <= ny < size and 0 <= nx < len(tiles[ny]) and dist[ny][nx] < 0 and tiles[ny][nx] in PASSABLE:
                dist[ny][nx] = step
                queue.append((nx, ny))
    return dist


@dataclass
class Shell:
    ux: int
    uy: int
    direc: int
    owner: int
    kind: str
    bounces: int = 0
    alive: bool = True
    fresh: bool = True
    flown: int = 0
    hit: set = field(default_factory=set)
    # Platform pierce breaks through one block only.
    pierced: bool = False
    # Touched a rival tank or cancelled a rival shell. A shell that ends
    # without either is a wasted shot.
    scored: bool = False
    counted: bool = False
    # Died on steel or the border. v8.8 charges that shell USELESS_WALL_FIRE
    # instead of the ordinary miss. A brick or mound is not a wall.
    wall: bool = False
    # A pierce shell that hit a rival or broke a brick or mound. The cast
    # that armed it then counts as mattering.
    useful: bool = False


@dataclass
class Bomb:
    ux: int
    uy: int
    fuse: int
    owner: int
    alive: bool = True

    @property
    def cell(self) -> tuple[int, int]:
        return (self.ux // CELL_UNITS, self.uy // CELL_UNITS)


@dataclass
class Pickup:
    kind: str
    ux: int
    uy: int
    alive: bool = True

    @property
    def cell(self) -> tuple[int, int]:
        return (self.ux // CELL_UNITS, self.uy // CELL_UNITS)


@dataclass
class Tank:
    seat: int
    ux: int
    uy: int
    hull: int
    turret: int
    skill: str
    hp: int = MAX_HP
    ammo: int = MAX_AMMO
    fire_cd: int = 0
    reload: int = 0
    skill_cd: int = 0
    lives: int = LIVES
    kills: int = 0
    deaths: int = 0
    # Own-bomb and own-shell deaths. A rival shooter is a kill, not a suicide.
    suicides: int = 0
    shots: int = 0
    wasted: int = 0
    wasted_win: int = 0
    # v8.8: steel and border deaths, counted apart from ordinary misses.
    wall_shots: int = 0
    wall_win: int = 0
    move_wall: int = 0
    move_wall_win: int = 0
    self_bombs: int = 0
    self_bomb_win: int = 0
    # Shield points absorbed, and pierce shells that hit or broke terrain.
    shield_absorbed: int = 0
    pierce_useful: int = 0
    self_hits: int = 0
    stars: int = 0
    moving: bool = False
    bomb_cd: int = 0
    bomb_active: bool = False
    shield: int = 0
    shield_hp: int = 0
    cloak: int = 0
    boost: int = 0
    spawn_guard: int = 0
    pierce: int = 0
    queue: list = field(default_factory=list)
    go_left: int = 0
    fired_at: int = -999
    alive: bool = True
    respawn_at: int | None = None
    hp_lost_win: float = 0.0
    stars_mark: int = 0
    kills_mark: int = 0
    # Manhattan cells to the floored map center at the last window boundary.
    center_dist_mark: int | None = None
    # Star-path cells at the end of the last tick (``breadcrumb="star"``).
    path_mark: int | None = None
    # Per-window idle and star-denied trackers, reset when the window closes.
    alive_win: int = 0
    engaged_win: bool = False
    dealt_win: int = 0
    denied_win: int = 0
    idle_windows: int = 0
    # v8.8 idle: a star was live during the window, and the cell the window
    # opened on (so a later star spawn is not "closing").
    star_seen_win: bool = False
    window_cell: tuple | None = None
    # Official standings inputs: every rival hit, absorbed or not, and the
    # tick the last life was lost.
    damage_dealt: int = 0
    elim_tick: int | None = None
    alive_ticks: int = 0
    events: list = field(default_factory=list)
    greeted: bool = False
    # Platform engine. ``cell`` is the destination while moving, like the
    # observation's ``me.cell``. A move's speed is fixed when it starts.
    platform: bool = False
    move_dir: int = 0
    move_speed: int = SPEED_NORMAL
    last_call: int = -999
    # Position and cells at the start of the tick, before this tick's slide.
    tick_ux: int = 0
    tick_uy: int = 0
    tick_cell: tuple | None = None
    tick_origin: tuple | None = None
    map_version: int = -1
    # Rival seats whose hits this tick took the hull to 0 or found it there.
    killers: set = field(default_factory=set)
    death_cause: str = "shell"
    # v8.9 tick buckets. Physics ignores them. _rewards_v89 consumes and clears them.
    v89_tick_kills: int = 0
    v89_tick_active_kills: int = 0
    v89_tick_hits: int = 0
    v89_tick_active_hits: int = 0
    v89_tick_breaks: int = 0
    v89_tick_ricochets: int = 0
    v89_tick_stars: int = 0
    v89_tick_active_stars: int = 0
    v89_tick_repairs: list = field(default_factory=list)
    v89_tick_lives: list = field(default_factory=list)
    v89_tick_cast: bool = False
    v89_tick_hit: bool = False
    v89_tick_star: bool = False
    v89_idle: int = 0
    # Open-path cells to the v8.9 target at the end of the last tick this
    # life. None until the first baseline, and again after a death, so a
    # respawn is not charged for the jump back to spawn.
    v89_path_mark: int | None = None
    # Running sum of move_path inside the current 50-tick wave. The cap
    # reads this; the window close resets it. The mark itself is not reset.
    v89_path_wave: float = 0.0
    v89_unseen: bool = False
    v89_converted: bool = False
    v89_unseen_paid: bool = False
    v89_cancel_paid: bool = False
    v89_opp_w: bool = False
    v89_star_w: bool = False
    v89_repair_w: bool = False
    v89_alive_w: int = 0
    # v8.11. Physics ignores them. _rewards_v811 consumes the tick counters.
    v811_invalid: int = 0
    v811_grass: int = 0
    v811_kill_w: bool = False
    v811_repair_forced: bool = False
    # Breaks this tick that had a living enemy in sight. v8.12 only.
    v812_tick_sight: int = 0
    # v8.12a path. The target key (open_version, targets) the mark was taken
    # on, and the best distance reached on that key. None with the mark.
    v812a_path_key: tuple | None = None
    v812a_path_best: int | None = None
    # The distance a step away left from, for the dither counter.
    v812a_away_from: int | None = None
    # O1 counters. Physics and rewards do not read them.
    v812a_counts: dict = field(
        default_factory=lambda: {"rebase": 0, "dither": 0, "grass_floor": 0, "ability_floor": 0}
    )

    @property
    def x(self) -> float:
        return self.ux / CELL_UNITS

    @property
    def y(self) -> float:
        return self.uy / CELL_UNITS

    @property
    def dest_cell(self) -> tuple[int, int]:
        if self.go_left > 0:
            dx, dy = HEAD4[self.move_dir]
            return ((self.ux + dx * self.go_left) // CELL_UNITS, (self.uy + dy * self.go_left) // CELL_UNITS)
        return (self.ux // CELL_UNITS, self.uy // CELL_UNITS)

    @property
    def cell(self) -> tuple[int, int]:
        if self.platform:
            return self.dest_cell
        return (self.ux // CELL_UNITS, self.uy // CELL_UNITS)

    @property
    def pos_cell(self) -> tuple[int, int]:
        """The cell holding the hull center. On a cell boundary, the cell being entered."""
        if self.go_left > 0:
            dx, dy = HEAD4[self.move_dir]
            unit = 2 * CELL_UNITS
            return ((2 * self.ux + dx) // unit, (2 * self.uy + dy) // unit)
        return (self.ux // CELL_UNITS, self.uy // CELL_UNITS)

    @property
    def origin_cell(self) -> tuple[int, int]:
        """The cell a move in progress started from, else the tank's cell."""
        if self.go_left > 0:
            dx, dy = HEAD4[self.move_dir]
            cx, cy = self.dest_cell
            return (cx - dx, cy - dy)
        return self.dest_cell

    def occupied(self) -> tuple:
        """Cells that block a rival's go: both ends of a move in progress."""
        if self.go_left > 0:
            return (self.dest_cell, self.origin_cell)
        return (self.dest_cell,)

    def covers(self, x: int, y: int, ux: int | None = None, uy: int | None = None) -> bool:
        """The hull center is strictly inside cell (x, y). A hull on a boundary is in neither cell."""
        ux = self.ux if ux is None else ux
        uy = self.uy if uy is None else uy
        half = CELL_UNITS // 2
        return 2 * abs(ux - (x * CELL_UNITS + half)) < CELL_UNITS and 2 * abs(uy - (y * CELL_UNITS + half)) < CELL_UNITS

    def score(self) -> int:
        return official_score(self.kills, self.stars, self.lives)


class Match:
    def __init__(
        self,
        seed: int = 0,
        map_name: str = "arena",
        max_ticks: int = MAX_TICKS,
        reward_mode: str = "default",
        window: int = 50,
        taken_c: float = 2.0,
        loadouts: list[str] | None = None,
        size: int = MAP_SIZE,
        idle_penalty: float = IDLE_PENALTY,
        star_denied: float = STAR_DENIED,
        idle_near: int = IDLE_NEAR,
        star_coef: float = 2.0,
        stars_per_wave: int = 1,
        center_coef: float = 0.0,
        forfeit_rate: float = FORFEIT_RATE,
        rules: str | None = None,
        shell_rules: str | None = None,
        wasted_shot: float = 0.0,
        engine: str | None = None,
        map_rows: list[str] | None = None,
        breadcrumb: str = "center",
        place_key: str = "standings",
        star_sites: tuple | None = None,
        ability_scale: bool = False,
        path_closer: float | None = None,
        path_farther: float | None = None,
        path_wave_cap: float | None = None,
        v812a: bool = False,
    ):
        self.seed = seed
        self.max_ticks = max_ticks
        self.reward_mode = reward_mode
        self.window = window
        self.taken_c = taken_c
        self.idle_penalty = float(idle_penalty)
        self.star_denied = float(star_denied)
        self.idle_near = int(idle_near)
        self.star_coef = float(star_coef)
        self.stars_per_wave = max(1, int(stars_per_wave))
        if star_sites is None:
            self.star_sites = STAR_CELLS
        else:
            sites = tuple(tuple(cell) for cell in star_sites)
            if not sites:
                raise ValueError("star_sites is empty")
            self.star_sites = sites
        self.center_coef = float(center_coef)
        if breadcrumb not in BREADCRUMBS:
            raise ValueError(f"breadcrumb {breadcrumb!r} not in {BREADCRUMBS}")
        self.breadcrumb = breadcrumb
        self.star_path = breadcrumb == "star"
        if place_key not in PLACE_KEYS:
            raise ValueError(f"place_key {place_key!r} not in {PLACE_KEYS}")
        self.place_key = place_key
        self.forfeit_rate = float(forfeit_rate)
        self.shaping = uses_shaping(reward_mode)
        self.forfeit = uses_forfeit(reward_mode)
        if rules is None:
            rules = "official" if official_rules(reward_mode) else "v8.2"
        if rules not in RULES:
            raise ValueError(f"rules {rules!r} not in {RULES}")
        self.rules = rules
        self.official = rules == "official"
        if shell_rules is None:
            shell_rules = "platform" if self.official else "v8.2"
        if shell_rules not in SHELL_RULES:
            raise ValueError(f"shell_rules {shell_rules!r} not in {SHELL_RULES}")
        self.shell_rules = shell_rules
        self.platform_shells = shell_rules == "platform"
        if engine is None:
            engine = "platform" if self.platform_shells else "v8.2"
        if engine not in ENGINES:
            raise ValueError(f"engine {engine!r} not in {ENGINES}")
        if engine == "platform" and not self.platform_shells:
            raise ValueError("the platform engine plays the platform shell rules")
        self.engine = engine
        self.platform = engine == "platform"
        self.wasted_shot = float(wasted_shot)
        # v8.8 charges. Off unless the trainer is on ``--curriculum v88``.
        # The v8.7 stages and the v8.6 bridge leave this false, so a steel
        # miss stays inside the ordinary wasted-shot count.
        self.ability_scale = bool(ability_scale)
        # v8.9 path dial unless the trainer passes the v8.10 warm pair.
        # The wave cap stays ±1 unless a caller overrides it. Warm does not.
        # v8.12 shares the v8.11 mechanics (repair force, invalid move, kill
        # wave) and replaces the path and the break/star numbers.
        self.reward_v812 = reward_mode == "v812"
        self.reward_v811 = reward_mode == "v811" or self.reward_v812
        # v8.12a is the v812 sheet with the M1/M2 floors and the M3 potential
        # path. Off, the v812 sheet is the locked one.
        if v812a and not self.reward_v812:
            raise ValueError("v812a amends the v812 sheet; pass reward_mode='v812'")
        self.v812a = bool(v812a)
        if self.reward_v812:
            # path_closer / path_farther are this block's α0 / β0. The step
            # pay is the exp formula of the length after the step. No cap.
            self.path_alpha0 = float(V812_PATH_ALPHA0 if path_closer is None else path_closer)
            self.path_beta0 = float(V812_PATH_BETA0 if path_farther is None else path_farther)
            self.path_closer = self.path_alpha0
            self.path_farther = self.path_beta0
            self.path_wave_cap = None
        elif reward_mode == "v811":
            # Flat α/β. The wave cap and the mid-zero scale are not used.
            self.path_closer = float(V811_PATH_CLOSER if path_closer is None else path_closer)
            self.path_farther = float(V811_PATH_FARTHER if path_farther is None else path_farther)
            self.path_wave_cap = None
            self.path_alpha0 = self.path_closer
            self.path_beta0 = self.path_farther
        else:
            self.path_closer = float(V89_PATH_CLOSER if path_closer is None else path_closer)
            self.path_farther = float(V89_PATH_FARTHER if path_farther is None else path_farther)
            self.path_wave_cap = float(V89_PATH_WAVE_CAP if path_wave_cap is None else path_wave_cap)
            self.path_alpha0 = self.path_closer
            self.path_beta0 = self.path_farther
        # v8.9, v8.11, and v8.12 three-role rewards. Off for rank, default, and the v8.8 charges.
        self.split_reward = reward_mode in ("v89", "v811", "v812")
        self.role_totals = [{"move": 0.0, "shoot": 0.0, "ability": 0.0} for _ in range(4)]
        self.last_roles = [{"move": 0.0, "shoot": 0.0, "ability": 0.0} for _ in range(4)]
        self.v89_kill_effect: set[tuple[int, int]] = set()
        self._v89_open = [True, True, True, True]
        self.pending_abilities: list[dict] = []
        self.terms = [{k: 0.0 for k in REWARD_TERMS} for _ in range(4)]
        self.parts = [{k: 0.0 for k in PART_TERMS} for _ in range(4)]
        self.rng = random.Random(seed)
        rows = list(map_rows) if map_rows is not None else load_map(map_name, seed, size)
        self.size = len(rows)
        self.tiles = [list(row) for row in rows]
        self.hp_grid = tile_hp_grid(rows)
        # Bumped by every tile hit; the platform sends ``map`` on the next call.
        self.terrain_version = 0
        # Bumped when a tile breaks open, which is the only change the star path sees.
        self.open_version = 0
        self._path_key: tuple | None = None
        self._path_grid: list[list[int]] = []
        # v8.9 path shaping. Separate from the v8.5 breadcrumb cache: the
        # target is the live star, else the map center, not every star site.
        self._v89_path_key: tuple | None = None
        self._v89_path_cache: list[list[int]] = []
        self._los_cache: dict = {}
        self.tick = 0
        self.shells: list[Shell] = []
        self.bombs: list[Bomb] = []
        self.pickups: list[Pickup] = []
        self.deaths_this_tick: list[tuple[int, int]] = []
        self.highlights: list[dict] = []
        self.star_notes = 0
        self.stars_truncated = False
        self._acting: list[int] | None = None
        self._held: dict[int, set] | None = None
        self._goes: list[tuple[Tank, int]] = []
        # This tick's shell and bomb outcomes with the platform event x/y, for
        # tank.scripted.engine.viewer_export: fired shells (shell, origin x/y, dir),
        # ricochets and clashes (shell(s), x/y), blocked (shell, x/y, tile),
        # explosions (bomb, cells) and hits (target, shooter, damage, shield
        # absorbed, cause, x/y or None for the hull, shell or bomb).
        self.fired: list[tuple[Shell, tuple[float, float], int]] = []
        self.ricochets: list[tuple[Shell, tuple[float, float]]] = []
        self.clashes: list[tuple[list[Shell], tuple[float, float]]] = []
        self.blocked: list[tuple[Shell, tuple[float, float], str]] = []
        self.explosions: list[tuple[Bomb, list]] = []
        self.hits: list[tuple[int, int | None, int, int, str, tuple[float, float] | None, object]] = []
        self.spawn_shift = self.rng.randrange(4) if self.platform else 2
        skills = loadouts or ["shield"] * 4
        self.tanks = [self._make_tank(s, skills[s]) for s in range(4)]
        for tank in self.tanks:
            tank.center_dist_mark = self._center_dist(tank)
        if self.star_path:
            grid = self._star_path_grid()
            for tank in self.tanks:
                tank.path_mark = self._star_path_dist(tank, grid)
        for tank in self.tanks:
            tank.window_cell = tank.cell
        self._supply = self._choose_supply_sites()
        self.finished = False

    def spawn_of(self, seat: int) -> int:
        return spawn_index(seat, self.spawn_shift)

    def _make_tank(self, seat: int, skill: str) -> Tank:
        si = self.spawn_of(seat)
        cell = SPAWN_CELLS[si]
        hull = (si + 1) % 4
        known = SKILLS if self.platform else ("shield", "boost", "pierce", "cloak")
        return Tank(
            seat=seat,
            ux=cell[0] * CELL_UNITS + CELL_UNITS // 2,
            uy=cell[1] * CELL_UNITS + CELL_UNITS // 2,
            hull=hull,
            turret=(hull * 2 + 1) % 8,
            skill=skill if skill in known else "shield",
            platform=self.platform,
        )

    def _choose_supply_sites(self) -> dict[str, list[tuple[int, int]]]:
        orbits = []
        seen = set()
        for y in range(1, self.size - 1):
            for x in range(1, self.size - 1):
                cells = tuple(sorted(orbit(x, y, self.size)))
                if cells in seen or len(cells) < 4:
                    continue
                seen.add(cells)
                if all(self.tiles[cy][cx] in PASSABLE for cx, cy in cells):
                    orbits.append(cells)
        self.rng.shuffle(orbits)
        ammo = list(orbits[0]) if orbits else []
        repair = list(orbits[1]) if len(orbits) > 1 else list(orbits[0]) if orbits else []
        return {"ammo": ammo, "repair": repair}

    # --- geometry ----------------------------------------------------------

    def _center_dist(self, tank: Tank) -> int:
        """Manhattan cells from this tank to the floored map center.

        On a 21-map that cell is (10, 10), the center star site. A corner
        spawn (2, 2) is 16. One step on either axis changes it by 1, which
        Chebyshev does not: walking east from (2, 2) stays at Chebyshev 8.
        """
        cx, cy = self.size // 2, self.size // 2
        x, y = tank.cell
        return abs(x - cx) + abs(y - cy)

    def _center_potential_dist(self, tank: Tank) -> int:
        """Rank-mode breadcrumb distance. A dead seat counts at its spawn, where it will return."""
        if tank.alive:
            return self._center_dist(tank)
        cx, cy = self.size // 2, self.size // 2
        sx, sy = SPAWN_CELLS[self.spawn_of(tank.seat)]
        return abs(sx - cx) + abs(sy - cy)

    def star_path_targets(self) -> tuple:
        """The live stars, else every passable star site, where the next star can spawn.

        A site under a tank still counts, so a seat that picks up a star
        keeps its distance 0 instead of being charged for the pickup.
        """
        stars = sorted({p.cell for p in self.pickups if p.alive and p.kind == "star"})
        if stars:
            return tuple(stars)
        return tuple(
            (x, y) for x, y in self.star_sites if self.in_bounds(x, y) and self.tiles[y][x] in PASSABLE
        )

    def _star_path_grid(self) -> list[list[int]]:
        key = (self.open_version, self.star_path_targets())
        if key != self._path_key:
            self._path_key = key
            self._path_grid = path_field(self.tiles, key[1])
        return self._path_grid

    def _star_path_dist(self, tank: Tank, grid: list[list[int]] | None = None) -> int:
        """v8.5 breadcrumb distance: walking cells to the nearest target, capped at ``PATH_FAR``.

        A dead seat counts at its spawn, where it will return, as the v8.4
        rank breadcrumb does.
        """
        grid = self._star_path_grid() if grid is None else grid
        x, y = tank.cell if tank.alive else SPAWN_CELLS[self.spawn_of(tank.seat)]
        d = grid[y][x] if 0 <= y < len(grid) and 0 <= x < len(grid[y]) else -1
        return PATH_FAR if d < 0 else min(d, PATH_FAR)

    def v89_path_targets(self) -> tuple:
        """The live star cells, or the floored map center when none is up.

        The center is ``size // 2`` — cell (10, 10) on a 21-map — the same
        cell ``_center_dist`` uses, which is the center of the 5×5 mid
        ``[8..12]²``. This is not ``star_path_targets``. That v8.5 helper
        falls back to every passable star site, the places a star might
        spawn. This term aims at the star that is live, else the mid.
        """
        stars = tuple(sorted({p.cell for p in self.pickups if p.alive and p.kind == "star"}))
        if stars:
            return stars
        return ((self.size // 2, self.size // 2),)

    def _v89_path_grid(self) -> list[list[int]]:
        """Walking cells to ``v89_path_targets``, via the v8.5 ``path_field`` BFS."""
        key = (self.open_version, self.v89_path_targets())
        if key != self._v89_path_key:
            self._v89_path_key = key
            self._v89_path_cache = path_field(self.tiles, key[1])
        return self._v89_path_cache

    def _v89_walk_dist(self, tank: Tank) -> int:
        """Open-path cells from this tank's cell to the current v8.9 target.

        Same cap as the v8.5 breadcrumb (``PATH_FAR`` when the cell cannot
        be walked). The cell is ``tank.cell``, which on the platform engine
        is the destination of a move in progress, so the step is counted
        when the go is committed.
        """
        return self._grid_dist(tank.cell, self._v89_path_grid())

    def _v89_reward_dist(self, tank: Tank) -> int:
        """Distance the path term uses after this tick's pickups.

        Collecting the last live star lands on it. The pickup is already
        gone when rewards run, so the step would otherwise be measured
        against the center. Count that arrival as 0. The next tick measures
        the center (or the next star) from this mark.
        """
        if tank.v89_tick_stars and not any(p.alive and p.kind == "star" for p in self.pickups):
            return 0
        return self._v89_walk_dist(tank)

    def v89_target_key(self) -> tuple:
        """``(open_version, v89_path_targets())``, the key ``_v89_path_grid`` caches on."""
        return (self.open_version, self.v89_path_targets())

    def _v89_note_path(self) -> None:
        """Baseline a seat that has no path mark, before this tick's slide.

        The first tick, the first tick after a death cleared the mark, and
        (v8.12a) the tick after an own pickup start from the cell the seat
        already occupies. The slide can then be paid, and the respawn itself
        is not. On v8.9 to v8.12 a mark already set is the previous tick's
        distance and is left alone, including across a star spawn. On
        v8.12a the mark carries its target key, and ``_v812a_path_pay``
        re-baselines without pay when a star spawn, another seat's pickup,
        or a wall opening has changed that key.
        """
        for t in self.tanks:
            if t.alive and t.v89_path_mark is None:
                t.v89_path_mark = self._v89_walk_dist(t)
                if self.v812a:
                    t.v812a_path_key = self.v89_target_key()
                    t.v812a_path_best = t.v89_path_mark
                    t.v812a_away_from = None

    def _v89_path_pay(self, t: Tank) -> float:
        """This tick's move-trunk path potential, after the wave cap.

        A dead seat pays 0 and drops the mark, so the jump to spawn is not
        a path event. Unchanged distance pays 0. There is no flat distance
        wage. β is 0 while this cell is inside the near-middle box, and
        scales up toward the map edge. α is not scaled. The cell is the
        one occupied when the Δ is booked.
        """
        if not t.alive:
            t.v89_path_mark = None
            return 0.0
        d_now = self._v89_reward_dist(t)
        prev = t.v89_path_mark
        t.v89_path_mark = d_now
        if prev is None:
            return 0.0
        pay, t.v89_path_wave = path_wave_pay(
            prev,
            d_now,
            t.v89_path_wave,
            closer=self.path_closer,
            farther=self.path_farther,
            cap=self.path_wave_cap,
            cell=t.cell,
        )
        return pay

    def _v811_path_pay(self, t: Tank) -> float:
        """This tick's move-trunk path potential. Δ only, no scale, no cap.

        A dead seat pays 0 and drops the mark. Unchanged distance pays 0.
        β is the full knob in the middle and on the edge.
        """
        if not t.alive:
            t.v89_path_mark = None
            return 0.0
        d_now = self._v89_reward_dist(t)
        prev = t.v89_path_mark
        t.v89_path_mark = d_now
        if prev is None:
            return 0.0
        return v811_path_shaping(prev, d_now, self.path_closer, self.path_farther)

    def _v812_path_pay(self, t: Tank) -> float:
        """This tick's move-trunk path potential. Δ only, dynamic α/β, no cap.

        α and β are the locked exp of the length after the step. α0 and β0
        are the block knobs (elevated during path-warm). A dead seat pays 0
        and drops the mark. Unchanged distance pays 0. The mid-zero scale
        is not called.
        """
        if not t.alive:
            t.v89_path_mark = None
            return 0.0
        d_now = self._v89_reward_dist(t)
        prev = t.v89_path_mark
        t.v89_path_mark = d_now
        if prev is None:
            return 0.0
        return v812_path_shaping(prev, d_now, self.path_alpha0, self.path_beta0)

    def _v812a_path_pay(self, t: Tank) -> tuple[float, bool]:
        """v8.12a move-trunk path pay ``Φ(d′) − Φ(d)`` and whether ``d′`` is a new best.

        Rules, in order:

        1. Dead: pay 0, drop the mark.
        2. Own pickup this tick: the step lands on the star, so pay
           ``Φ(0) − Φ(mark)``, count it as progress, and clear the mark.
           The next tick's ``_v89_note_path`` baselines on the new target.
           Any own pickup counts, not only the last live star.
        3. No mark, or the target key (open_version, targets) differs from
           the one the mark was taken on (a star spawn, another seat's
           pickup, a wall opening): re-baseline mark = best = d, pay 0.
        4. Otherwise pay ``Φ(d) − Φ(mark)``; progress is ``d < best``, then
           best = min(best, d).

        α0 is the block knob. β0 is not read.
        """
        if not t.alive:
            t.v89_path_mark = None
            t.v812a_path_key = None
            t.v812a_path_best = None
            t.v812a_away_from = None
            return 0.0, False
        if t.v89_tick_stars:
            prev = t.v89_path_mark
            t.v89_path_mark = None
            t.v812a_path_key = None
            t.v812a_path_best = None
            t.v812a_away_from = None
            if prev is None:
                return 0.0, True
            return v812a_path_shaping(prev, 0, self.path_alpha0), True
        key = self.v89_target_key()
        d_now = self._v89_walk_dist(t)
        prev = t.v89_path_mark
        if prev is None or t.v812a_path_key != key:
            if prev is not None:
                t.v812a_counts["rebase"] += 1
            t.v89_path_mark = d_now
            t.v812a_path_key = key
            t.v812a_path_best = d_now
            t.v812a_away_from = None
            return 0.0, False
        best = d_now if t.v812a_path_best is None else int(t.v812a_path_best)
        progressed = d_now < best
        if d_now > prev:
            t.v812a_away_from = prev
        elif d_now < prev:
            away = t.v812a_away_from
            if away is not None and d_now <= away and d_now <= int(V812A_DITHER_NEAR):
                t.v812a_counts["dither"] += 1
            t.v812a_away_from = None
        t.v89_path_mark = d_now
        t.v812a_path_best = min(best, d_now)
        return v812a_path_shaping(prev, d_now, self.path_alpha0), progressed

    def _v812_enemy_in_sight(self, shooter: Tank) -> bool:
        """Living rival at Chebyshev ≤ 3, or on a clear same-row / same-column line."""
        enemies = [t.cell for t in self.tanks if t.alive and t.seat != shooter.seat]
        return v812_enemy_in_sight(shooter.cell, enemies, self.tiles)

    def _force_repair(self, t: Tank) -> None:
        """Repair seat, hp < 3, skill ready: the env casts. Not a sampled action.

        Other loadouts are left alone. A repair seat at full hull, or one
        still on cooldown, is left alone.
        """
        if not repair_force_ready(t.skill, t.hp, t.skill_cd):
            return
        t.v811_repair_forced = True
        if not any(isinstance(c, dict) and c.get("type") == "skill" for c in t.queue):
            t.queue.insert(0, {"type": "skill"})

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.size and 0 <= y < self.size

    def solid(self, x: int, y: int) -> bool:
        if not self.in_bounds(x, y):
            return True
        return self.tiles[y][x] in SOLID

    def go_block(self, x: int, y: int, ignore: int = -1, held: dict | None = None) -> str | None:
        """Why a go into (x, y) is rejected, or None.

        TRACE (platform): 143 of 143 ``blocked_tank`` rejections are a
        stationary rival's cell or either end of a rival's move; rivals
        crossed live bomb cells 14 times, so bombs do not block. ``held``:
        the executor's cells per seat (tick start plus moves started).
        """
        if not self.in_bounds(x, y) or self.tiles[y][x] not in PASSABLE:
            return "blocked_terrain"
        if held is not None:
            if any((x, y) in cells for seat, cells in held.items() if seat != ignore):
                return "blocked_tank"
            return None
        for t in self.tanks:
            if not t.alive or t.seat == ignore:
                continue
            if (x, y) in (t.occupied() if self.platform else (t.cell,)):
                return "blocked_tank"
        if not self.platform:
            for b in self.bombs:
                if b.alive and b.cell == (x, y):
                    return "blocked_bomb"
        return None

    def enterable(self, x: int, y: int, ignore: int = -1) -> bool:
        return self.go_block(x, y, ignore) is None

    def los(self, a: tuple[int, int], b: tuple[int, int]) -> bool:
        ax, ay = a
        bx, by = b
        dx, dy = bx - ax, by - ay
        if dx == 0 and dy == 0:
            return True
        if dx and dy and abs(dx) != abs(dy):
            return False
        sx = 0 if dx == 0 else (1 if dx > 0 else -1)
        sy = 0 if dy == 0 else (1 if dy > 0 else -1)
        n = max(abs(dx), abs(dy))
        for i in range(1, n + 1):
            x = ax + sx * i
            y = ay + sy * i
            if i < n and self.solid(x, y):
                return False
            if sx and sy and self.solid(x - sx, y) and self.solid(x, y - sy):
                return False
        return True

    def sees_cell(self, a: tuple[int, int], b: tuple[int, int]) -> bool:
        """Platform range and line of sight between two cells."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        if dx * dx + dy * dy > VISION_RANGE * VISION_RANGE:
            return False
        key = (a, b) if a <= b else (b, a)
        hit = self._los_cache.get(key)
        if hit is None or hit[0] != self.terrain_version:
            hit = (self.terrain_version, line_of_sight(self.tiles, a, b))
            self._los_cache[key] = hit
        return hit[1]

    def can_see(self, viewer: Tank, target: Tank) -> bool:
        if not viewer.alive or not target.alive or viewer.seat == target.seat:
            return False
        if self.platform:
            return self._can_see_platform(viewer, target)
        if not self.los(viewer.cell, target.cell):
            return False
        cheb = max(abs(viewer.cell[0] - target.cell[0]), abs(viewer.cell[1] - target.cell[1]))
        if target.cloak > 0 and cheb > 1:
            return False
        on_grass = self.tiles[target.cell[1]][target.cell[0]] == "g"
        recent = self.tick - target.fired_at <= REVEAL_TICKS
        if on_grass and not recent and cheb > 1:
            return False
        return True

    def _can_see_platform(self, viewer: Tank, target: Tank) -> bool:
        """DOCS + TRACE: within 8 cells (Euclidean), the cell-center line clear.

        Grass hides a rival more than one cell away unless it fired within
        the last 5 ticks; a cloaked rival is hidden more than one cell away.
        The observation at tick T is the state after T - 1, so "within 5" is
        a shot at T - 6 or later. Cells use ``pos_cell``.
        """
        a, b = viewer.pos_cell, target.pos_cell
        if not self.sees_cell(a, b):
            return False
        if max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 1:
            return True
        if target.cloak > 0:
            return False
        recent = self.tick - target.fired_at <= REVEAL_TICKS + 1
        return recent or self.tiles[b[1]][b[0]] != "g"

    def _sees_shell(self, viewer: Tank, s: "Shell") -> bool:
        """TRACE: own shells always; others within range and sight. 3,917 of 3,917."""
        if s.owner == viewer.seat:
            return True
        return viewer.alive and self.sees_cell(viewer.pos_cell, (s.ux // CELL_UNITS, s.uy // CELL_UNITS))

    def _sees_bomb(self, viewer: Tank, b: "Bomb") -> bool:
        """TRACE: rival bombs within range and sight and not on grass, 463 of 463.

        Own bombs are shown (ASSUME: no own bomb in the traced seats).
        """
        if b.owner == viewer.seat:
            return True
        x, y = b.cell
        return viewer.alive and self.tiles[y][x] != "g" and self.sees_cell(viewer.pos_cell, (x, y))

    def map_rows(self) -> list[str]:
        return ["".join(row) for row in self.tiles]

    # --- platform observation ----------------------------------------------

    def observation(self, seat: int, consume: bool = True) -> dict:
        me = self.tanks[seat]
        rivals = []
        for other in self.tanks:
            if other.seat == seat or not other.alive:
                continue
            if not self.can_see(me, other):
                continue
            rivals.append(self._rival_blob(other))
        first = not me.greeted
        events = [list(e) for e in me.events]
        send_map = not self.platform or first or me.map_version != self.terrain_version
        if consume:
            me.greeted = True
            me.events = []
            me.map_version = self.terrain_version
        center = [self.size / 2.0, self.size / 2.0]
        shells = [s for s in self.shells if s.alive and (not self.platform or self._sees_shell(me, s))]
        bombs = [b for b in self.bombs if b.alive and (not self.platform or self._sees_bomb(me, b))]
        blob = self._me_blob(me)
        if self.platform and first:
            # TRACE: 28 of 28 first observations carry skill null; the loadout is the reply.
            blob["skill"] = None
        obs = {
            "tick": self.tick,
            "first": first,
            "size": self.size,
            "center": center,
            "me": blob,
            "rivals": rivals,
            "board": [
                [t.seat, t.score(), t.lives, 1 if t.alive else 0] for t in self.tanks
            ],
            "shells": [[s.ux / CELL_UNITS, s.uy / CELL_UNITS, s.direc, s.owner] for s in shells],
            "pickups": [
                [p.kind, p.ux / CELL_UNITS, p.uy / CELL_UNITS] for p in self.pickups if p.alive
            ],
            "bombs": [[b.ux / CELL_UNITS, b.uy / CELL_UNITS, b.fuse, b.owner] for b in bombs],
            "events": events,
        }
        rows = self.map_rows()
        if send_map:
            obs["map"] = rows
        # Not a platform key: the map the kit has cached (game.map). Python
        # encoders read it when ``map`` is absent; FrozenPool strips it.
        obs["_map"] = rows
        if not self.platform:
            # Not a platform key either: features and masks keep the v8.3
            # encoding on this engine (30-tick skills, bombs block a go).
            obs["_engine"] = self.engine
        return obs

    def _effects(self, t: Tank) -> dict:
        ef = {}
        if t.shield > 0:
            ef["shield"] = t.shield
        if t.cloak > 0:
            ef["cloak"] = t.cloak
        if t.boost > 0:
            ef["boost"] = t.boost
        if t.spawn_guard > 0:
            ef["spawn_guard"] = t.spawn_guard
        if t.pierce > 0:
            ef["pierce"] = t.pierce
        return ef

    def _me_blob(self, t: Tank) -> dict:
        return {
            "seat": t.seat,
            "x": t.x,
            "y": t.y,
            "cell": [t.cell[0], t.cell[1]],
            "moving": t.moving,
            "hull": t.hull,
            "turret": t.turret,
            "hp": t.hp,
            "ammo": t.ammo,
            "fireCd": t.fire_cd,
            "reload": t.reload,
            "skill": t.skill,
            "skillCd": t.skill_cd,
            "effects": self._effects(t),
            "shieldHp": t.shield_hp,
            "pierce": t.pierce > 0,
            "bombCd": t.bomb_cd,
            "bombActive": t.bomb_active,
            "lives": t.lives,
            "score": t.score(),
            "kills": t.kills,
            "deaths": t.deaths,
            "stars": t.stars,
        }

    def _rival_blob(self, t: Tank) -> dict:
        return {
            "seat": t.seat,
            "x": t.x,
            "y": t.y,
            "cell": [t.cell[0], t.cell[1]],
            "moving": t.moving,
            "hull": t.hull,
            "turret": t.turret,
            "hp": t.hp,
            "effects": self._effects(t),
        }

    def _note(self, item: dict) -> None:
        """Bounded highlights for a human sample. Hits are not recorded."""
        if item.get("type") == "star":
            if self.star_notes >= 8:
                self.stars_truncated = True
                return
            self.star_notes += 1
        row = dict(item)
        row["tick"] = int(self.tick)
        self.highlights.append(row)

    def seats_to_act(self) -> list[int]:
        """Seats the platform calls this tick.

        platform (DOCS + TRACE, 4,853 of 4,853 calls): the queue is empty and
        the last call was at least 2 ticks ago, mid-move included. v8.2:
        the queue is empty and the tank is not moving.
        """
        if self.platform:
            return [
                t.seat
                for t in self.tanks
                if t.alive and not t.queue and self.tick - t.last_call >= MIN_ACT_GAP
            ]
        return [t.seat for t in self.tanks if t.alive and not t.queue and t.go_left <= 0]

    # --- tick --------------------------------------------------------------

    def seats_with_lives(self) -> int:
        return sum(1 for t in self.tanks if t.lives > 0)

    def _contest_over(self) -> bool:
        """Tick cap, a sole survivor, or a same-tick wipe.

        Fewer than two seats with lives means the scoreboard is final.
        A seat that is dead this tick but still has lives to respawn counts.
        """
        if self.tick >= self.max_ticks:
            return True
        return self.seats_with_lives() <= 1

    def begin(self) -> list[int]:
        if self.finished or self.tick >= self.max_ticks:
            return []
        self.tick += 1
        self.deaths_this_tick = []
        self._spawn_scheduled()
        if self.split_reward:
            self._v89_note_path()
        acting = self.seats_to_act()
        for seat in acting:
            self.tanks[seat].last_call = self.tick
        self._acting = acting
        return list(acting)

    def finish(self, decisions: dict | None = None) -> tuple[list[float], bool]:
        """Run the tick. Seats called by ``begin`` take ``decisions`` or a queue already set, else wait."""
        if self.finished:
            return [0.0, 0.0, 0.0, 0.0], True
        decisions = decisions or {}
        acting = self._acting if self._acting is not None else self.seats_to_act()
        self._acting = None
        self.fired = []
        self.ricochets = []
        if self.split_reward:
            self._v89_open = [t.alive for t in self.tanks]
            self.v89_kill_effect.clear()
        self.clashes = []
        self.blocked = []
        self.explosions = []
        self.hits = []
        for seat in acting:
            tank = self.tanks[seat]
            cmds = decisions.get(seat)
            if cmds:
                tank.queue = [dict(c) for c in cmds]
            elif not tank.queue and not self.platform:
                # TRACE: no commands is not a wait. Called mid-move with none,
                # the platform calls again 2 ticks later (10 of 10); a wait
                # holds for the move to end (91 of 93 calls 3-4 ticks later).
                tank.queue = [{"type": "wait"}]
        if self.platform:
            for t in self.tanks:
                t.tick_ux, t.tick_uy = t.ux, t.uy
                t.tick_cell = t.pos_cell
                t.tick_origin = t.origin_cell
        if self.reward_v811:
            for seat in acting:
                self._force_repair(self.tanks[seat])
        self._execute()
        self._move_shells()
        self._collect()
        if self.split_reward:
            self._v89_mark_position()
        self._decrement()
        if self.platform:
            self._resolve_deaths()
        self._respawn_due()
        for t in self.tanks:
            if t.alive:
                t.alive_ticks += 1
        if self.shaping:
            self._track_engagement()
        rewards = self._rewards()
        done = self._contest_over()
        self.finished = done
        return rewards, done

    def _spawn_scheduled(self) -> None:
        if self.official:
            self._spawn_stars_official()
        elif self.tick > 0 and self.tick % STAR_PERIOD == 0:
            sites = list(self.star_sites)
            self.rng.shuffle(sites)
            spawned = 0
            for x, y in sites:
                if not self.in_bounds(x, y) or self.tiles[y][x] not in PASSABLE:
                    continue
                if any(p.alive and p.cell == (x, y) for p in self.pickups):
                    continue
                self.pickups.append(Pickup("star", x * CELL_UNITS + CELL_UNITS // 2, y * CELL_UNITS + CELL_UNITS // 2))
                spawned += 1
                if spawned >= self.stars_per_wave:
                    break
        if self.tick % SUPPLY_PERIOD == SUPPLY_PHASE:
            kind = "ammo" if (self.tick // SUPPLY_PERIOD) % 2 == 0 else "repair"
            if any(p.alive and p.kind == kind for p in self.pickups):
                return
            for x, y in self._supply.get(kind, []):
                if self.tiles[y][x] not in PASSABLE:
                    continue
                if any(p.alive and p.cell == (x, y) for p in self.pickups):
                    continue
                self.pickups.append(Pickup(kind, x * CELL_UNITS + CELL_UNITS // 2, y * CELL_UNITS + CELL_UNITS // 2))

    def _spawn_stars_official(self) -> None:
        """Platform rule: a star spawns only when none is live, on a free site.

        A site is free when it is passable and no live tank, bomb, or pickup
        is on it. The platform keeps one star live; the warm curriculum keeps
        up to ``stars_per_wave`` live with the same site rule.
        """
        if self.tick <= 0 or self.tick % STAR_PERIOD != 0:
            return
        live = sum(1 for p in self.pickups if p.alive and p.kind == "star")
        if live >= self.stars_per_wave:
            return
        taken = {t.cell for t in self.tanks if t.alive}
        taken.update(b.cell for b in self.bombs if b.alive)
        taken.update(p.cell for p in self.pickups if p.alive)
        sites = list(self.star_sites)
        self.rng.shuffle(sites)
        for x, y in sites:
            if live >= self.stars_per_wave:
                break
            if not self.in_bounds(x, y) or self.tiles[y][x] not in PASSABLE or (x, y) in taken:
                continue
            self.pickups.append(Pickup("star", x * CELL_UNITS + CELL_UNITS // 2, y * CELL_UNITS + CELL_UNITS // 2))
            taken.add((x, y))
            live += 1

    def _execute(self) -> None:
        if self.platform:
            self._execute_platform_tick()
            return
        for t in self.tanks:
            if not t.alive:
                t.queue.clear()
                t.go_left = 0
                t.moving = False
                continue
            if t.go_left > 0:
                self._slide(t)
                continue
            if not t.queue:
                t.moving = False
                continue
            cmd = t.queue.pop(0)
            self._command(t, cmd)

    def _command(self, t: Tank, cmd: dict) -> None:
        typ = cmd.get("type")
        if typ == "wait":
            t.moving = False
        elif typ == "turn":
            if cmd.get("side") == "left":
                t.hull = (t.hull + 3) % 4
            elif cmd.get("side") == "right":
                t.hull = (t.hull + 1) % 4
            else:
                self._reject(t)
            t.moving = False
        elif typ == "aim":
            d = cmd.get("dir")
            if isinstance(d, int) and 0 <= d <= 7:
                t.turret = d
            else:
                self._reject(t)
            t.moving = False
        elif typ == "fire":
            self._fire(t)
            t.moving = False
        elif typ == "skill":
            self._skill(t)
            t.moving = False
        elif typ == "bomb":
            self._place_bomb(t)
            t.moving = False
        elif typ == "go":
            self._start_go(t)
        else:
            self._reject(t)

    def _execute_platform_tick(self) -> None:
        """The platform executor: every queue in seat order, then the gos from seat ``tick % 4``.

        TRACE (32 replays): shell ids follow seat order (385 of 385 ticks
        with two or more shots); a go's rejection is logged after every
        turret event of its tick (56 of 56). Two gos into one cell on one
        tick: the seat first in the order from ``tick % 4`` takes it (25 of
        25; plain seat order 12). A go into the cell another tank leaves on
        the same tick is blocked (13 of 13), so the gos test the tick-start
        occupancy plus the moves started before them.
        """
        self._held = {t.seat: set(t.occupied()) for t in self.tanks if t.alive}
        self._goes = []
        for t in self.tanks:
            if not t.alive:
                t.queue.clear()
                t.go_left = 0
                t.moving = False
                continue
            self._execute_platform(t)
        goes = dict((t.seat, hull) for t, hull in self._goes)
        n = len(self.tanks)
        for i in range(n):
            seat = (self.tick + i) % n
            if seat in goes:
                self._start_go(self.tanks[seat], goes[seat])
        self._goes = []
        self._held = None

    def _execute_platform(self, t: Tank) -> None:
        """One tick of the platform executor for one tank.

        DOCS: at most one hull command (go/turn/wait) and one turret command
        (aim/fire/skill/bomb) per tick, in queue order; a turret command at
        the head still runs while moving. TRACE (4,853 calls, 19,835 ticks,
        0 mismatches): a move in progress slides first and holds the hull;
        the queue then runs from the head until a command finds its slot
        taken; a rejected go still uses the hull. DOCS: while boosted a
        turn does not use the hull.
        """
        hull_used = False
        turret_used = False
        if t.go_left > 0:
            self._slide(t)
            hull_used = True
        while t.queue:
            cmd = t.queue[0]
            typ = cmd.get("type") if isinstance(cmd, dict) else None
            if typ in HULL_COMMANDS:
                if hull_used:
                    break
                t.queue.pop(0)
                hull_used = self._hull_command(t, cmd)
            elif typ in TURRET_COMMANDS:
                if turret_used:
                    break
                t.queue.pop(0)
                turret_used = True
                self._turret_command(t, cmd)
            else:
                t.queue.pop(0)
                self._reject(t, str(typ), "invalid")
        if t.go_left <= 0:
            t.moving = False

    def _turret_command(self, t: Tank, cmd: dict) -> None:
        typ = cmd.get("type")
        if typ == "aim":
            d = cmd.get("dir")
            if isinstance(d, int) and not isinstance(d, bool) and 0 <= d <= 7:
                t.turret = d
            else:
                self._reject(t, "aim", "invalid")
        elif typ == "fire":
            self._fire(t)
        elif typ == "skill":
            self._skill(t)
        else:
            self._place_bomb(t)

    def _hull_command(self, t: Tank, cmd: dict) -> bool:
        """Run go / turn / wait. Returns whether the hull is used this tick."""
        typ = cmd.get("type")
        if typ == "go":
            if self._held is not None:
                self._goes.append((t, t.hull))
            else:
                self._start_go(t)
            return True
        if typ == "turn":
            side = cmd.get("side")
            if side == "left":
                t.hull = (t.hull + 3) % 4
            elif side == "right":
                t.hull = (t.hull + 1) % 4
            else:
                self._reject(t, "turn", "invalid")
                return True
            return not t.boost > 0
        return True

    def _reject(self, t: Tank, command: str = "", reason: str = "") -> None:
        """Platform event shape ``["rejected", command, reason]`` (TRACE, 60 of 60)."""
        t.events.append(["rejected", command, reason])
        if self.ability_scale and command == "go" and reason == "blocked_terrain":
            t.move_wall += 1
            t.move_wall_win += 1

    def _start_go(self, t: Tank, hull: int | None = None) -> None:
        hull = t.hull if hull is None else hull
        dx, dy = HEAD4[hull]
        nx, ny = t.cell[0] + dx, t.cell[1] + dy
        held = self._held
        why = self.go_block(nx, ny, ignore=t.seat, held=held)
        if why is not None:
            if self.reward_v811 and why == "blocked_terrain":
                # Wall is steel. Edge is off the map. Brick, mound, water, and
                # a rival hull are not this charge.
                if not self.in_bounds(nx, ny) or self.tiles[ny][nx] == "s":
                    t.v811_invalid += 1
            self._reject(t, "go", why)
            t.moving = False
            return
        if held is not None:
            held.setdefault(t.seat, set()).add((nx, ny))
        t.move_dir = hull
        # TRACE: 22,579 moves; a move keeps the speed it started with.
        t.move_speed = SPEED_BOOST if t.boost > 0 else SPEED_NORMAL
        t.go_left = CELL_UNITS
        t.moving = True
        self._slide(t)

    def _slide(self, t: Tank) -> None:
        if self.platform:
            dx, dy = HEAD4[t.move_dir]
            step = t.move_speed
        else:
            dx, dy = HEAD4[t.hull]
            step = SPEED_BOOST if t.boost > 0 else SPEED_NORMAL
        step = min(step, t.go_left)
        t.ux += dx * step
        t.uy += dy * step
        t.go_left -= step
        if t.go_left <= 0:
            cx, cy = t.cell
            t.ux = cx * CELL_UNITS + CELL_UNITS // 2
            t.uy = cy * CELL_UNITS + CELL_UNITS // 2
            t.go_left = 0
            t.moving = False
        else:
            t.moving = True

    def _fire(self, t: Tank) -> None:
        if t.fire_cd > 0:
            # ASSUME the cooldown is checked first (one no_ammo in 370 fire rejections).
            self._reject(t, "fire", "fire_cooldown")
            return
        if t.ammo < 1:
            self._reject(t, "fire", "no_ammo")
            return
        self.spend_round(t)
        t.fired_at = self.tick
        t.cloak = 0
        t.shots += 1
        if self.platform_shells:
            self._fire_platform(t)
            return
        dx, dy = HEAD8[t.turret]
        nx, ny = t.cell[0] + dx, t.cell[1] + dy
        if not self.in_bounds(nx, ny):
            self._waste(t, wall=True)
            return
        if self.solid(nx, ny):
            # Pierce keeps going through one brick or mound, including a
            # point-blank shot. Steel stops the shot and no shell is spawned.
            if t.pierce > 0 and self.tiles[ny][nx] in ("b", "m"):
                self._damage_tile(nx, ny, owner=t.seat)
                t.pierce_useful += 1
                farx, fary = nx + dx, ny + dy
                if self.in_bounds(farx, fary) and not self.solid(farx, fary):
                    self._spawn_shell(t, farx, fary)
                    return
                self._waste(t, wall=False)
                return
            wall = self.tiles[ny][nx] == "s"
            self._damage_tile(nx, ny, owner=t.seat)
            self._waste(t, wall=wall)
            return
        self._spawn_shell(t, nx, ny)

    def spend_round(self, t: Tank) -> None:
        t.ammo -= 1
        t.fire_cd = FIRE_CD_MAX
        if not self.platform or t.reload == 0:
            # TRACE (104,122 tank-ticks): a shot does not restart a running reload.
            t.reload = RELOAD_TICKS

    def _fire_platform(self, t: Tank) -> None:
        """The shell leaves the shooter's cell and flies its first cell on the fire tick.

        That is the v8.2 adjacent spawn's timing, but the first cell runs the
        ricochet step: a diagonal shot into a steel corner reverses inside
        the shooter's cell and hits it. Pierce is the next shell only.

        Platform engine: the shell starts from ``pos_cell`` at the start of
        the tick (TRACE: 4,742 of 4,742 shots) and takes its first step with
        the other shells, after every tank has run its commands.
        """
        kind = "pierce" if t.pierce > 0 else "std"
        t.pierce = 0
        cx, cy = t.tick_cell if self.platform and t.tick_cell is not None else t.cell
        shell = Shell(
            ux=cx * CELL_UNITS + CELL_UNITS // 2,
            uy=cy * CELL_UNITS + CELL_UNITS // 2,
            direc=t.turret,
            owner=t.seat,
            kind=kind,
        )
        self.shells.append(shell)
        self.fired.append((shell, (cx + 0.5, cy + 0.5), shell.direc))
        if self.platform:
            shell.fresh = False
            return
        self._advance_platform(shell)
        self._resolve_shell(shell)
        self._account(shell)

    def _waste(self, t: Tank, wall: bool = False) -> None:
        """Count a miss. v8.8 splits steel and the border out of the 0.05 miss.

        With ``ability_scale`` off, every miss stays in ``wasted``, which is
        what the v8.4 charge and the replay tests count.
        """
        if wall and self.ability_scale:
            t.wall_shots += 1
            t.wall_win += 1
            return
        t.wasted += 1
        t.wasted_win += 1

    def _account(self, s: Shell) -> None:
        if s.alive or s.counted:
            return
        s.counted = True
        owner = self.tanks[s.owner]
        if not s.scored:
            self._waste(owner, wall=bool(s.wall))
        if s.kind == "pierce" and (s.scored or s.useful):
            owner.pierce_useful += 1

    def _mark_wall(self, s: Shell, struck: tuple[int, int] | None, cx: int, cy: int) -> None:
        """True when this stop is steel or the border, not a brick or a mound."""
        cells = []
        if struck is not None:
            cells.append(struck)
        else:
            dx, dy = HEAD8[s.direc]
            cells.append((cx + dx, cy + dy))
            if dx and dy:
                cells.extend(((cx + dx, cy), (cx, cy + dy)))
        for x, y in cells:
            if not self.in_bounds(x, y) or self.tiles[y][x] == "s":
                s.wall = True
                return

    def _spawn_shell(self, t: Tank, nx: int, ny: int) -> None:
        shell = Shell(
            ux=nx * CELL_UNITS + CELL_UNITS // 2,
            uy=ny * CELL_UNITS + CELL_UNITS // 2,
            direc=t.turret,
            owner=t.seat,
            kind="pierce" if t.pierce > 0 else "std",
        )
        self.shells.append(shell)
        self._resolve_shell(shell)

    def _skill(self, t: Tank) -> None:
        if t.skill_cd > 0:
            self._reject(t, "skill", "skill_cooldown")
            return
        if self.platform:
            self._skill_platform(t)
            return
        t.skill_cd = SKILL_CD_MAX
        if t.skill == "shield":
            t.shield = SHIELD_TIME
            t.shield_hp = SHIELD_HP
        elif t.skill == "cloak":
            t.cloak = CLOAK_TIME_V82
        elif t.skill == "boost":
            t.boost = BOOST_TIME_V82
        elif t.skill == "pierce":
            t.pierce = PIERCE_TIME_V82
        else:
            self._reject(t)
            return
        self._note_ability(t)

    def _skill_platform(self, t: Tank) -> None:
        """DOCS durations and cooldowns per skill (constants.SKILL_CD)."""
        if t.skill not in SKILL_CD:
            self._reject(t, "skill", "invalid")
            return
        t.skill_cd = SKILL_CD[t.skill]
        if t.skill == "shield":
            t.shield = SHIELD_TIME
            t.shield_hp = SHIELD_HP
        elif t.skill == "cloak":
            t.cloak = CLOAK_TIME
        elif t.skill == "boost":
            t.boost = BOOST_TIME
        elif t.skill == "pierce":
            t.pierce = PIERCE_TIME
        else:
            t.hp = min(MAX_HP, t.hp + REPAIR_HP)
        self._note_ability(t)

    def _note_ability(self, t: Tank) -> None:
        """Remember one cast so it can be paid once inside the 40-tick horizon."""
        if self.split_reward:
            t.v89_tick_cast = True
            t.v89_idle = 0
        if not self.ability_scale:
            return
        self.pending_abilities.append(
            {
                "seat": t.seat,
                "skill": t.skill,
                "tick": self.tick,
                "lives": t.lives,
                "cell": t.cell,
                "dealt": t.damage_dealt,
                "stars": t.stars,
                "kills": t.kills,
                "absorbed": t.shield_absorbed,
                "pierce": t.pierce_useful,
                "hp": t.hp,
                "mattered": False,
            }
        )

    def _place_bomb(self, t: Tank) -> None:
        if t.bomb_active:
            self._reject(t, "bomb", "bomb_active")
            return
        if t.bomb_cd > 0:
            # ASSUME the reason name; no bomb cooldown rejection in the traces.
            self._reject(t, "bomb", "bomb_cooldown")
            return
        if self.platform:
            # TRACE: 115 of 115 bombs sit on a cell center: the tank's cell, or
            # while moving the cell the move started from (55 of 55).
            x, y = t.tick_origin if t.tick_origin is not None else t.origin_cell
            t.bomb_active = True
            self.bombs.append(Bomb(x * CELL_UNITS + CELL_UNITS // 2, y * CELL_UNITS + CELL_UNITS // 2, BOMB_FUSE, t.seat))
            return
        if any(b.alive and b.cell == t.cell for b in self.bombs):
            self._reject(t)
            return
        t.bomb_active = True
        self.bombs.append(Bomb(t.ux, t.uy, BOMB_FUSE, t.seat))

    def _move_shells(self) -> None:
        if self.platform:
            self._move_shells_platform()
            return
        for s in self.shells:
            if not s.alive:
                continue
            if s.fresh:
                s.fresh = False
                continue
            if not self.platform_shells and s.flown >= SHELL_RANGE:
                s.alive = False
                continue
            start = (s.ux // CELL_UNITS, s.uy // CELL_UNITS)
            if self.platform_shells:
                self._advance_platform(s)
            else:
                self._advance_shell(s)
            if s.alive:
                self._resolve_shell(s, start)
        self._clash()
        for s in self.shells:
            self._account(s)
        self.shells = [s for s in self.shells if s.alive]

    def _move_shells_platform(self) -> None:
        """Every shell steps on the tick-start blocks, then hits and clashes resolve in two halves, as the platform logs them.

        TRACE (32 replays):

        1. half step: a hull (tick end) strictly within half a cell of a
           shell's half-step point is hit there (77 of 77 such hits are
           logged at that point, ``_shell_meets``);
        2. shells of different owners whose half-step points meet cancel, a
           stopping shell included: 283 of 290 predicted, and in the other 7
           one of the pair had hit a tank at its half step. One owner's
           shells pass (17 pairs). 127 clashes had a rival hull inside a
           clashing shell's end cell, so this comes before
        3. the box hit, the hull strictly inside the end cell (1,260 of
           1,260 hits logged at the end cell's center);
        4. flying shells of different owners that end in one cell cancel
           (240 of 240 without a hit); a stopping shell does not (0 of 12);
        5. the blocks take the step's damage, except from a cancelled shell
           (1 of 1 at the half step; ASSUME the same for an end-cell clash).

        ``ricochets``, ``clashes`` and ``blocked`` keep this tick's events with
        the platform's x/y; a ricochet is logged at the half-step point of the
        incoming direction (TRACE: 92 of 92 in TEST 58ceb87b and ee749840).
        """
        self.ricochets, self.blocked = [], []
        stepped = []
        for s in self.shells:
            if not s.alive:
                continue
            if s.fresh:
                s.fresh = False
                continue
            cx, cy = s.ux // CELL_UNITS, s.uy // CELL_UNITS
            direc, bounces = s.direc, s.bounces
            dx, dy = HEAD8[direc]
            blocks: list[tuple[int, int, int]] = []
            self._advance_platform(s, blocks)
            if s.bounces > bounces:
                self.ricochets.append((s, (cx + 0.5 + dx / 2, cy + 0.5 + dy / 2)))
            stepped.append((s, (cx, cy), direc, (2 * cx + 1 + dx, 2 * cy + 1 + dy), s.alive, blocks))
        for s, start, direc, _, flying, _ in stepped:
            if flying:
                self._resolve_shell(s, start, direc, box=False)
        meet: dict[tuple[int, int], list[Shell]] = {}
        for s, _, _, mid, flying, _ in stepped:
            if s.alive or not flying:
                meet.setdefault(mid, []).append(s)
        self.clashes = []
        for (mx, my), group in meet.items():
            if len(group) < 2 or len({s.owner for s in group}) < 2:
                continue
            for s in group:
                s.alive = False
                s.scored = True
            self.clashes.append((group, (mx / 2, my / 2)))
        for s, start, direc, _, _, _ in stepped:
            self._resolve_shell(s, start, direc, half=False)
        for group in self._clash():
            cx, cy = group[0].ux // CELL_UNITS, group[0].uy // CELL_UNITS
            self.clashes.append((group, (cx + 0.5, cy + 0.5)))
        cancelled = {id(s) for group, _ in self.clashes for s in group}
        for s, _, _, _, _, blocks in stepped:
            if id(s) not in cancelled:
                for x, y, amount in blocks:
                    self._damage_tile(x, y, amount, owner=s.owner)
        for s in self.shells:
            self._account(s)
        self.shells = [s for s in self.shells if s.alive]

    def _advance_platform(self, s: Shell, blocks: list | None = None) -> None:
        """One shell step. ``blocks`` collects the block damage instead of applying it (platform engine)."""
        if blocks is None:
            damage = lambda x, y, amount=1, _owner=s.owner: self._damage_tile(x, y, amount, owner=_owner)
        else:
            damage = lambda x, y, amount=1: blocks.append((x, y, amount))
        cx, cy = s.ux // CELL_UNITS, s.uy // CELL_UNITS
        nx, ny, direc, bounces, outcome, struck = ricochet.step(self.tiles, cx, cy, s.direc, s.bounces)
        if outcome == ricochet.STOP:
            if struck is not None:
                sx, sy = struck
                # Replays: the break-through destroys the block (a full brick
                # included), and the next block stops the shell and takes 1.
                if s.kind == "pierce" and not s.pierced and self.in_bounds(sx, sy) and self.tiles[sy][sx] in ("b", "m"):
                    damage(sx, sy, PIERCE_DAMAGE)
                    s.pierced = True
                    s.useful = True
                    self._place_shell(s, sx, sy)
                    return
                damage(sx, sy)
            else:
                sides = ricochet.squeeze_sides(self.tiles, cx, cy, s.direc)
                if self.platform and s.kind == "pierce" and not s.pierced and sides:
                    # TRACE (replay cf343b16 t39, the one pierce squeeze): both
                    # sides take the break-through and the shell flies on.
                    for sx, sy in sides:
                        damage(sx, sy, PIERCE_DAMAGE)
                    s.pierced = True
                    s.useful = True
                    dx, dy = HEAD8[s.direc]
                    self._place_shell(s, cx + dx, cy + dy)
                    return
                for sx, sy in sides:
                    damage(sx, sy)
            s.alive = False
            self._mark_wall(s, struck, cx, cy)
            if self.platform:
                self._log_blocked(s, cx, cy, struck)
            return
        s.direc = direc
        s.bounces = bounces
        if (nx, ny) != (cx, cy):
            self._place_shell(s, nx, ny)

    def _log_blocked(self, s: Shell, cx: int, cy: int, struck: tuple[int, int] | None) -> None:
        """The platform's ``blocked`` event: at the half-step point, the tile stopped on or ``bounce_limit``.

        TRACE (TEST 58ceb87b, ee749840): 216 of 216 at the half-step point.
        A steel stop on a diagonal is the bounce cap; a squeeze names a side.
        """
        dx, dy = HEAD8[s.direc]
        if struck is not None:
            tile = ricochet.tile_of(self.tiles, *struck)
        else:
            sides = (ricochet.tile_of(self.tiles, cx + dx, cy), ricochet.tile_of(self.tiles, cx, cy + dy))
            tile = "s" if "s" in sides else sides[0]
        if tile == "s" and dx and dy:
            tile = "bounce_limit"
        self.blocked.append((s, (cx + 0.5 + dx / 2, cy + 0.5 + dy / 2), tile))

    def _place_shell(self, s: Shell, x: int, y: int) -> None:
        s.ux = x * CELL_UNITS + CELL_UNITS // 2
        s.uy = y * CELL_UNITS + CELL_UNITS // 2
        s.flown += 1

    def _advance_shell(self, s: Shell) -> None:
        dx, dy = HEAD8[s.direc]
        cx, cy = s.ux // CELL_UNITS, s.uy // CELL_UNITS
        if dx and dy and self.solid(cx + dx, cy) and self.solid(cx, cy + dy):
            s.alive = False
            self._mark_wall(s, None, cx, cy)
            return
        nx, ny = cx + dx, cy + dy
        if not self.in_bounds(nx, ny):
            s.alive = False
            s.wall = True
            return
        if self.solid(nx, ny):
            self._shell_terrain(s, nx, ny, dx, dy)
            return
        s.ux = nx * CELL_UNITS + CELL_UNITS // 2
        s.uy = ny * CELL_UNITS + CELL_UNITS // 2
        s.flown += 1

    def _shell_terrain(self, s: Shell, x: int, y: int, dx: int, dy: int) -> None:
        tile = self.tiles[y][x]
        if s.kind == "pierce" and tile in ("b", "m"):
            self._damage_tile(x, y, owner=s.owner)
            s.useful = True
            farx, fary = x + dx, y + dy
            if self.in_bounds(farx, fary) and not self.solid(farx, fary):
                s.ux = farx * CELL_UNITS + CELL_UNITS // 2
                s.uy = fary * CELL_UNITS + CELL_UNITS // 2
                s.flown += 1
                return
            s.alive = False
            return
        self._damage_tile(x, y, owner=s.owner)
        if tile == "s" or s.bounces >= MAX_BOUNCES:
            s.alive = False
            s.wall = tile == "s" or not self.in_bounds(x, y)
            return
        s.bounces += 1
        s.direc = (s.direc + 4) % 8

    def _damage_tile(self, x: int, y: int, amount: int = 1, owner: int | None = None) -> None:
        if not self.in_bounds(x, y):
            return
        tile = self.tiles[y][x]
        if tile not in ("b", "m"):
            return
        self.terrain_version += 1
        self.hp_grid[y][x] -= amount
        if self.hp_grid[y][x] <= 0:
            # Sight is the line before this wall opens. The brick being
            # broken still blocks axis LOS. Chebyshev does not use the wall.
            sight = False
            if self.reward_v812 and owner is not None and tile in ("b", "m"):
                sight = self._v812_enemy_in_sight(self.tanks[owner])
            self.tiles[y][x] = "."
            self.hp_grid[y][x] = 0
            self.open_version += 1
            if self.split_reward and owner is not None and tile in ("b", "m"):
                self.tanks[owner].v89_tick_breaks += 1
                if sight:
                    self.tanks[owner].v812_tick_sight += 1

    def _shell_meets(
        self, t: Tank, cell: tuple[int, int], start: tuple[int, int] | None, direc: int | None = None, box: bool = True, half: bool = True
    ) -> bool:
        """Platform engine: the hull center (tick end) is strictly within half a cell of the shell's half-step point, or strictly inside its end cell (box).

        The half-step point is the start cell's center plus half the step.
        TRACE: 77 of 77 hits logged at the half-step point have the hull
        within it, 1,260 of 1,260 logged at the end cell do not; with the box
        test, every shell step against every tank. A tank's cross-axis
        coordinate is a cell center, so a stationary hull, a hull moving
        across the shell's line and every diagonal step miss the half-step
        test: it takes a tank swapping cells with the shell, or one in the end
        cell near the shared side. A hull on a cell boundary is in neither cell.
        """
        if box and t.covers(*cell):
            return True
        if not half or start is None or direc is None:
            return False
        hx, hy = self._half_step(start, direc)
        return 2 * abs(t.ux - hx) < CELL_UNITS and 2 * abs(t.uy - hy) < CELL_UNITS

    @staticmethod
    def _half_step(start: tuple[int, int], direc: int) -> tuple[int, int]:
        """The start cell's center plus half a step along ``direc``, in units."""
        dx, dy = HEAD8[direc]
        return (
            start[0] * CELL_UNITS + CELL_UNITS // 2 + dx * (CELL_UNITS // 2),
            start[1] * CELL_UNITS + CELL_UNITS // 2 + dy * (CELL_UNITS // 2),
        )

    def _resolve_shell(
        self, s: Shell, start: tuple[int, int] | None = None, direc: int | None = None, box: bool = True, half: bool = True
    ) -> None:
        """Hit a tank in the shell's cell.

        v8.2: own shells pass through their owner and pierce passes through
        tanks. platform: a shell that has bounced hits its owner too, and
        every shell stops on the first tank it hits (TRACE for pierce: 12 of
        12 pierce hits in the 32 replays dealt 2 and ended the shell). The
        platform engine runs the half-step and box tests as separate passes
        (``_move_shells_platform``) and logs the hit at the end cell's
        center or the half-step point.
        """
        if not s.alive:
            return
        platform = self.platform_shells
        cell = (s.ux // CELL_UNITS, s.uy // CELL_UNITS)
        damage = PIERCE_DAMAGE if platform and s.kind == "pierce" else SHELL_DAMAGE
        passes = s.kind == "pierce" and not platform
        for t in self.tanks:
            if not s.alive and not passes:
                break
            if not t.alive or t.seat in s.hit:
                continue
            if t.seat == s.owner and not (platform and s.bounces > 0):
                continue
            at = None
            if self.platform:
                if not self._shell_meets(t, cell, start, direc, box, half):
                    continue
                if box and t.covers(*cell):
                    at = (cell[0] + 0.5, cell[1] + 0.5)
                else:
                    hx, hy = self._half_step(start, direc)
                    at = (hx / CELL_UNITS, hy / CELL_UNITS)
            elif t.cell != cell:
                continue
            s.hit.add(t.seat)
            if t.seat == s.owner:
                t.self_hits += 1
            else:
                s.scored = True
            self.hurt(t, damage, s.owner, cause="shell", at=at, source=s)
            if not passes:
                s.alive = False
                return

    def _clash(self) -> list[list[Shell]]:
        """Shells sharing a cell cancel. platform: only shells of different owners. Returns the cancelled groups."""
        buckets: dict[tuple[int, int], list[Shell]] = {}
        for s in self.shells:
            if s.alive:
                buckets.setdefault((s.ux // CELL_UNITS, s.uy // CELL_UNITS), []).append(s)
        out = []
        for group in buckets.values():
            if len(group) < 2:
                continue
            owners = {s.owner for s in group}
            if self.platform_shells and len(owners) < 2:
                continue
            for s in group:
                s.alive = False
                if any(o != s.owner for o in owners):
                    s.scored = True
            out.append(group)
        return out

    def hurt(
        self, tank: Tank, amount: int, shooter: int | None, cause: str = "shell", at: tuple[float, float] | None = None, source: object = None
    ) -> None:
        """Apply damage.

        Shield absorbs are not hull ``hp_lost``. Spawn guard ignores the hit
        (TRACE: 12 of 12 hits on a guarded tank keep hp and shield_hp; the
        platform logs a ``shield_block`` of the whole damage). The killing
        blow records only the hull points removed. ``_die`` does not add
        another penalty for the life into ``hp_lost_win``. ``at`` is the
        platform's hit x/y (None: the hull's position) and ``source`` the
        shell or bomb, both for ``hits`` only.
        """
        if not tank.alive or amount <= 0:
            return
        if shooter is not None and shooter != tank.seat:
            self.tanks[shooter].damage_dealt += amount
        if tank.spawn_guard > 0:
            self.hits.append((tank.seat, shooter, amount, amount, cause, at, source))
            return
        if self.split_reward and shooter is not None and shooter != tank.seat:
            who = self.tanks[shooter]
            who.v89_tick_hits += 1
            who.v89_tick_hit = True
            who.v89_opp_w = True
            if self._effect_up(who):
                who.v89_tick_active_hits += 1
        if (
            self.split_reward
            and shooter == tank.seat
            and cause == "shell"
            and getattr(source, "bounces", 0) > 0
        ):
            tank.v89_tick_ricochets += 1
        left = amount
        absorb = 0
        if tank.shield > 0 and tank.shield_hp > 0:
            absorb = min(tank.shield_hp, left)
            tank.shield_hp -= absorb
            tank.shield_absorbed += absorb
            left -= absorb
        self.hits.append((tank.seat, shooter, amount, absorb, cause, at, source))
        if left <= 0:
            return
        dealt = min(tank.hp, left)
        tank.hp -= dealt
        tank.hp_lost_win += dealt
        if dealt > 0:
            tank.events.append(["hit_taken", dealt, -1 if shooter is None else shooter])
            if shooter is not None and shooter != tank.seat:
                self.tanks[shooter].events.append(["hit_dealt", dealt, tank.seat])
                self.tanks[shooter].dealt_win += dealt
        if (
            tank.hp <= 0
            and self.split_reward
            and shooter is not None
            and shooter != tank.seat
            and self._effect_up(self.tanks[shooter])
        ):
            self.v89_kill_effect.add((shooter, tank.seat))
        if tank.hp <= 0:
            if self.platform:
                # TRACE: every rival that hits on the killing tick is credited
                # (3 two-killer kills, one of them on a tank already at 0);
                # an own shell or bomb credits nobody (16 kills).
                if shooter is not None and shooter != tank.seat:
                    tank.killers.add(shooter)
                tank.death_cause = cause
                return
            self._die(tank, shooter, cause)

    def _resolve_deaths(self) -> None:
        for tank in self.tanks:
            if not tank.alive or tank.hp > 0:
                continue
            killers = sorted(tank.killers)
            tank.killers = set()
            self._die(tank, killers[0] if killers else tank.seat, tank.death_cause, killers)

    def _die(self, tank: Tank, shooter: int | None, cause: str = "shell", killers: list[int] | None = None) -> None:
        tank.alive = False
        tank.hp = 0
        tank.moving = False
        tank.queue.clear()
        tank.go_left = 0
        tank.lives -= 1
        tank.deaths += 1
        if self.split_reward:
            tank.v89_tick_lives.append((tank.lives, self.tick))
        # The life itself is not hp_lost. Taken-out is the only death reward.
        tank.shield = 0
        tank.shield_hp = 0
        tank.cloak = 0
        tank.boost = 0
        tank.pierce = 0
        tank.bomb_active = False
        tank.events.append(["died", tank.lives])
        # Kill credit only for a rival shooter. shooter == victim is an own
        # bomb, or under platform shell rules an own shell that bounced back.
        # shooter is None only from tests; production callers pass a seat.
        note = {"type": "died", "seat": tank.seat, "lives": tank.lives}
        if killers is None:
            killers = [shooter] if shooter is not None and shooter != tank.seat else []
        if killers:
            self._note(note)
            for seat in killers:
                killer = self.tanks[seat]
                killer.kills += 1
                if self.split_reward:
                    killer.v89_tick_kills += 1
                    if (seat, tank.seat) in self.v89_kill_effect:
                        killer.v89_tick_active_kills += 1
                    if self.reward_v811:
                        killer.v811_kill_w = True
                killer.events.append(["kill", tank.seat])
                self._note({"type": "kill", "killer": seat, "victim": tank.seat})
        elif shooter == tank.seat:
            tank.suicides += 1
            note["cause"] = "own_bomb" if cause == "bomb" else "own_shell"
            self._note(note)
        else:
            note["cause"] = "unattributed"
            self._note(note)
        self.deaths_this_tick.append((tank.seat, self.tick))
        if tank.lives > 0:
            tank.respawn_at = self.tick + RESPAWN_DELAY
        else:
            tank.respawn_at = None
            tank.elim_tick = self.tick

    def _collect(self) -> None:
        for t in self.tanks:
            if not t.alive or t.hp <= 0:
                continue
            # Platform rule: only a stationary tank picks up. A slide is
            # mid-move until it lands on the cell center.
            if self.official and (t.moving or t.go_left > 0):
                continue
            for p in self.pickups:
                if not p.alive or p.cell != t.cell:
                    continue
                if p.kind == "star":
                    t.stars += 1
                    if self.split_reward:
                        t.v89_tick_stars += 1
                        t.v89_tick_star = True
                        t.v89_star_w = True
                        if self._effect_up(t):
                            t.v89_tick_active_stars += 1
                    self._note({"type": "star", "seat": t.seat})
                    for other in self.tanks:
                        if other.seat != t.seat and other.lives > 0:
                            other.denied_win += 1
                elif p.kind == "repair":
                    if self.split_reward:
                        t.v89_tick_repairs.append(t.hp)
                        t.v89_repair_w = True
                    t.hp = min(MAX_HP, t.hp + 1)
                elif p.kind == "ammo":
                    # TRACE: a crate sets 4 rounds (52 of 52 pickups at full ammo
                    # included) and, on the platform, clears the reload timer.
                    t.ammo = MAX_AMMO
                    if self.platform:
                        t.reload = 0
                # TRACE: ``["pickup", kind]``, 97 of 97.
                t.events.append(["pickup", p.kind])
                p.alive = False
        self.pickups = [p for p in self.pickups if p.alive]

    def _decrement(self) -> None:
        for t in self.tanks:
            if not t.alive:
                # TRACE: the skill cooldown keeps counting while dead (220 respawns).
                if self.platform and t.skill_cd > 0:
                    t.skill_cd -= 1
                continue
            self.tick_timers(t)
        for b in self.bombs:
            if not b.alive:
                continue
            b.fuse -= 1
            if b.fuse <= 0:
                self._explode(b)
        self.bombs = [b for b in self.bombs if b.alive]

    @staticmethod
    def tick_timers(t: Tank) -> None:
        """End-of-tick countdowns of a live tank, and one round per 12 ticks of reload."""
        for name in ("fire_cd", "skill_cd", "bomb_cd", "shield", "cloak", "boost", "spawn_guard", "pierce"):
            val = getattr(t, name)
            if val > 0:
                setattr(t, name, val - 1)
        if t.shield == 0:
            t.shield_hp = 0
        if t.reload > 0:
            t.reload -= 1
            if t.reload == 0 and t.ammo < MAX_AMMO:
                t.ammo += 1
                if t.ammo < MAX_AMMO:
                    t.reload = RELOAD_TICKS

    def blast(self, cell: tuple[int, int]) -> tuple[list, list]:
        """Cross of reach 2: (cells hit, solid tiles struck).

        DOCS + TRACE (115 explosions): steel, brick and mounds stop the arm
        and are not in it; brick and mounds take 1; water does not stop it.
        """
        ox, oy = cell
        cells = [(ox, oy)]
        struck = []
        for dx, dy in HEAD4:
            for dist in range(1, BOMB_RADIUS + 1):
                x, y = ox + dx * dist, oy + dy * dist
                if not self.in_bounds(x, y):
                    break
                if self.tiles[y][x] in SOLID:
                    struck.append((x, y))
                    break
                cells.append((x, y))
        return cells, struck

    def _explode(self, bomb: Bomb) -> None:
        bomb.alive = False
        owner = self.tanks[bomb.owner]
        owner.bomb_active = False
        owner.bomb_cd = BOMB_CD
        cells, struck = self.blast(bomb.cell)
        self.explosions.append((bomb, cells))
        for x, y in struck:
            self._damage_tile(x, y, owner=bomb.owner)
        # platform TRACE: 420 of 420 tank-explosion pairs hit exactly the tanks
        # whose cell (the destination while moving) is in the cross.
        damage = BOMB_DAMAGE if self.platform else BOMB_DAMAGE_V82
        victims = [t.seat for t in self.tanks if t.alive and t.cell in cells]
        for t in self.tanks:
            if t.alive and t.cell in cells:
                self.hurt(t, damage, bomb.owner, cause="bomb", source=bomb)
        # The blast hit the owner and nobody else. A rival in the cross,
        # even one the spawn guard saved, means the bomb was not useless.
        if self.ability_scale and victims and all(seat == bomb.owner for seat in victims):
            owner.self_bombs += 1
            owner.self_bomb_win += 1

    def _respawn_due(self) -> None:
        for t in self.tanks:
            if t.respawn_at is not None and t.respawn_at == self.tick and t.lives > 0:
                self._revive(t)

    def _revive(self, t: Tank) -> None:
        si = self.spawn_of(t.seat)
        cell = SPAWN_CELLS[si]
        # If the spawn is occupied, wait one more tick.
        if not self.enterable(cell[0], cell[1], ignore=t.seat):
            t.respawn_at = self.tick + 1
            return
        t.ux = cell[0] * CELL_UNITS + CELL_UNITS // 2
        t.uy = cell[1] * CELL_UNITS + CELL_UNITS // 2
        t.hull = (si + 1) % 4
        t.turret = (t.hull * 2 + 1) % 8
        t.hp = MAX_HP
        t.ammo = MAX_AMMO
        t.fire_cd = 0
        t.reload = 0
        if not self.platform:
            t.skill_cd = 0
        t.shield = 0
        t.shield_hp = 0
        t.cloak = 0
        t.boost = 0
        t.pierce = 0
        # The respawn tick itself consumes one guard tick, so the next
        # decision sees 19 when SPAWN_GUARD_TIME is 20 (v3 training sample).
        t.spawn_guard = max(0, SPAWN_GUARD_TIME - 1)
        t.alive = True
        t.moving = False
        t.queue.clear()
        t.go_left = 0
        t.bomb_active = False
        t.respawn_at = None
        t.events.append(["respawn", t.cell[0], t.cell[1]])

    def _grid_dist(self, cell: tuple[int, int], grid: list[list[int]]) -> int:
        x, y = cell
        d = grid[y][x] if 0 <= y < len(grid) and 0 <= x < len(grid[y]) else -1
        return PATH_FAR if d < 0 else min(d, PATH_FAR)

    def _track_engagement(self) -> None:
        """End-of-tick state: count alive ticks and mark contact for the idle term."""
        near = self.idle_near
        stars = [p.cell for p in self.pickups if p.alive and p.kind == "star"]
        for t in self.tanks:
            if not t.alive:
                continue
            t.alive_win += 1
            if stars:
                t.star_seen_win = True
            if t.window_cell is None:
                t.window_cell = t.cell
            if t.engaged_win:
                continue
            cx, cy = t.cell
            for sx, sy in stars:
                if max(abs(sx - cx), abs(sy - cy)) <= near:
                    t.engaged_win = True
                    break
            if t.engaged_win:
                continue
            for o in self.tanks:
                if o.seat != t.seat and o.alive and max(abs(o.cell[0] - cx), abs(o.cell[1] - cy)) <= near:
                    t.engaged_win = True
                    break

    def _rank_key(self, i: int) -> tuple:
        t = self.tanks[i]
        if self.official:
            # Platform standings: points, lives, alive hp, damage dealt, then a
            # later elimination. A seat never eliminated sorts after every tick.
            elim = self.max_ticks + 1 if t.elim_tick is None else t.elim_tick
            return (-t.score(), -t.lives, -(t.hp if t.alive else 0), -t.damage_dealt, -elim)
        return (-t.score(), -t.kills, -t.stars, -t.lives, t.deaths)

    def _order(self) -> list[int]:
        return sorted(range(4), key=lambda i: self._rank_key(i) + (i,))

    def places(self) -> list[int]:
        """Official-style place, 0 is first. A full tie falls to the lower seat index."""
        place = [0] * 4
        for rank, i in enumerate(self._order()):
            place[i] = rank
        return place

    def shared_places(self) -> list[float]:
        """Place with full ties sharing the mean rank, e.g. a 4-way tie is 1.5 each."""
        order = self._order()
        keys = [self._rank_key(i) for i in range(4)]
        out = [0.0] * 4
        rank = 0
        while rank < 4:
            end = rank + 1
            while end < 4 and keys[order[end]] == keys[order[rank]]:
                end += 1
            mean = (rank + end - 1) / 2.0
            for r in range(rank, end):
                out[order[r]] = mean
            rank = end
        return out

    def place_rewards(self) -> list[float]:
        """The place term paid at match end. ``places`` and ``shared_places`` stay the standings."""
        if self.place_key == "points":
            return points_place_bonus([t.score() for t in self.tanks], self.reward_mode)
        if shares_ties(self.reward_mode):
            return shared_place_bonus(self._order(), [self._rank_key(i) for i in range(4)], self.reward_mode)
        return [place_bonus(p, self.reward_mode) for p in self.places()]

    def _center_window(self, t: Tank, add) -> None:
        """The v8.4 breadcrumb, paid when a window closes: Manhattan cells to the center."""
        if self.forfeit:
            # Potential: dead counts at the spawn, so a match sums to
            # coef × (spawn distance − final distance) however often it dies.
            dist_now = self._center_potential_dist(t)
            if self.center_coef and t.center_dist_mark is not None:
                value = window_center(t.center_dist_mark, dist_now, self.center_coef)
                add(t.seat, "dense", value, {"center": value})
        else:
            dist_now = self._center_dist(t) if t.alive else None
            if (
                self.center_coef
                and t.alive_win >= self.window
                and t.center_dist_mark is not None
                and dist_now is not None
            ):
                value = window_center(t.center_dist_mark, dist_now, self.center_coef)
                add(t.seat, "dense", value, {"center": value})
        t.center_dist_mark = dist_now

    def _idle_star_charge(self, t: Tank) -> float:
        """−1 when a full idle window ignored a live star. 0 on grass, or while closing.

        Closing is a step the seat took: the cell it holds now is strictly
        nearer the current targets than the cell the window opened on.
        A star that spawns closer does not count, because both distances
        use the same targets and the same two cells. Standing on the star
        is not charged.
        """
        if not t.star_seen_win:
            return 0.0
        stars = {p.cell for p in self.pickups if p.alive and p.kind == "star"}
        if t.alive and t.cell in stars:
            return 0.0
        if self.star_path and t.window_cell is not None:
            grid = self._star_path_grid()
            end = t.cell if t.alive else SPAWN_CELLS[self.spawn_of(t.seat)]
            if self._grid_dist(end, grid) < self._grid_dist(t.window_cell, grid):
                return 0.0
        return float(IDLE_STAR_PRESENT)

    def _cloak_matters(self, t: Tank) -> bool:
        """A rival inside vision, or an enemy shell in this cell, while the cloak can hide the seat."""
        if not t.alive:
            return False
        cx, cy = t.cell
        reach = VISION_RANGE * VISION_RANGE
        for other in self.tanks:
            if other.seat == t.seat or not other.alive:
                continue
            ox, oy = other.cell
            if (ox - cx) * (ox - cx) + (oy - cy) * (oy - cy) <= reach:
                return True
        for shell in self.shells:
            if shell.alive and shell.owner != t.seat and (shell.ux // CELL_UNITS, shell.uy // CELL_UNITS) == (cx, cy):
                return True
        return False

    def _ability_mattered(self, t: Tank, cast: dict) -> bool:
        """Whether this cast has already done the thing that skill is for."""
        skill = cast["skill"]
        if skill == "shield":
            return t.shield_absorbed > cast["absorbed"]
        if skill == "boost":
            moved = t.lives == cast["lives"] and t.cell != cast["cell"]
            return moved or t.damage_dealt > cast["dealt"] or t.stars > cast["stars"] or t.kills > cast["kills"]
        if skill == "pierce":
            return t.pierce_useful > cast["pierce"]
        if skill == "cloak":
            return self._cloak_matters(t)
        return t.hp > cast["hp"]

    def _pay_v88_events(self, add) -> None:
        """Move-into-wall, self-bomb, and the one-shot ability payment, on this tick."""
        for t in self.tanks:
            if t.move_wall_win:
                add(t.seat, "move_wall", USELESS_MOVE_WALL * t.move_wall_win)
                t.move_wall_win = 0
            if t.self_bomb_win:
                add(t.seat, "self_bomb", USELESS_SELF_BOMB * t.self_bomb_win)
                t.self_bomb_win = 0
        horizon = ABILITY_HORIZON
        over = self._contest_over()
        still = []
        for cast in self.pending_abilities:
            tank = self.tanks[cast["seat"]]
            if not cast["mattered"]:
                cast["mattered"] = self._ability_mattered(tank, cast)
            age = self.tick - int(cast["tick"])
            if cast["mattered"]:
                add(cast["seat"], "ability", ABILITY_SUCCESS)
                continue
            if age >= horizon or over:
                add(cast["seat"], "ability", ABILITY_WASTE)
                continue
            still.append(cast)
        self.pending_abilities = still

    @staticmethod
    def _effect_up(t: Tank) -> bool:
        """Shield, cloak, boost, or pierce is still counting. Repair is instant."""
        return t.shield > 0 or t.cloak > 0 or t.boost > 0 or t.pierce > 0

    def _v89_mark_position(self) -> None:
        """Unseen, before the end-of-tick countdown drops a 1-tick cloak.

        The old never-mid flag lived here. Path shaping does not read a
        visit to ``[8..12]²``.
        """
        for t in self.tanks:
            if not (t.alive or self._v89_open[t.seat]):
                continue
            x, y = t.pos_cell
            grass = self.in_bounds(x, y) and self.tiles[y][x] == "g"
            if grass or t.cloak > 0:
                t.v89_unseen = True

    def _rewards_v89(self) -> list[float]:
        """Three PPO streams. Idle and effect additives are copied onto every role.

        Points-rank and the empty wave are paid once, on move.
        """
        r = [0.0] * 4
        self.last_roles = [{"move": 0.0, "shoot": 0.0, "ability": 0.0} for _ in range(4)]
        terms = self.terms
        parts = self.parts
        roles = self.last_roles
        totals = self.role_totals

        def pay(seat: int, role: str, part: str, value: float) -> None:
            value = float(value)
            if value == 0.0:
                return
            r[seat] += value
            roles[seat][role] += value
            totals[seat][role] += value
            terms[seat][part] += value
            parts[seat][part] += value

        over = self._contest_over()
        close = self.tick % self.window == 0
        rank = dense_rank_bonus([t.score() for t in self.tanks]) if close else None
        for t in self.tanks:
            seat = t.seat
            if self._v89_open[seat] or t.alive:
                t.v89_alive_w += 1
            if t.v89_unseen and (t.v89_tick_hit or t.v89_tick_star):
                t.v89_converted = True
            unseen_pay = 0.0
            if t.v89_unseen and not t.v89_unseen_paid:
                t.v89_unseen_paid = True
                unseen_pay += V89_UNSEEN_ENTER
            if over and t.v89_unseen_paid and not t.v89_converted and not t.v89_cancel_paid:
                unseen_pay += V89_UNSEEN_CANCEL
                t.v89_cancel_paid = True
            life = 0.0
            for lives_left, when in t.v89_tick_lives:
                life += life_loss_penalty(lives_left, when)
            repair = 0.0
            for hp_before in t.v89_tick_repairs:
                repair += repair_pickup_bonus(hp_before)
            if t.v89_tick_cast or not t.alive or t.skill_cd != 0 or self._effect_up(t):
                t.v89_idle = 0
                idle = 0.0
            else:
                t.v89_idle += 1
                idle = ability_idle_penalty(t.v89_idle)
            wave = 0.0
            if close and t.v89_alive_w > 0 and not (t.v89_opp_w or t.v89_star_w or t.v89_repair_w):
                wave = V89_WAVE
            rank_v = 0.0 if rank is None else rank[seat]
            active = (
                V89_ACTIVE_STAR * t.v89_tick_active_stars
                + V89_ACTIVE_HIT * t.v89_tick_active_hits
                + V89_ACTIVE_KILL * t.v89_tick_active_kills
            )
            pay(seat, "move", "rank_move", rank_v)
            pay(seat, "move", "wave_move", wave)
            for role in ("move", "shoot", "ability"):
                pay(seat, role, f"idle_{role}", idle)
                pay(seat, role, f"active_{role}", active)
            pay(seat, "move", "move_star", V89_MOVE_STAR * t.v89_tick_stars)
            pay(seat, "move", "move_life", life)
            pay(seat, "move", "move_path", self._v89_path_pay(t))
            pay(seat, "move", "move_unseen", unseen_pay)
            pay(seat, "move", "move_repair", repair)
            pay(seat, "shoot", "shoot_kill", V89_SHOOT_KILL * t.v89_tick_kills)
            pay(seat, "shoot", "shoot_hit", V89_SHOOT_HIT * t.v89_tick_hits)
            pay(seat, "shoot", "shoot_break", V89_SHOOT_BREAK * t.v89_tick_breaks)
            pay(seat, "shoot", "shoot_ricochet", V89_RICOCHET * t.v89_tick_ricochets)
            t.v89_tick_kills = 0
            t.v89_tick_active_kills = 0
            t.v89_tick_hits = 0
            t.v89_tick_active_hits = 0
            t.v89_tick_breaks = 0
            t.v89_tick_ricochets = 0
            t.v89_tick_stars = 0
            t.v89_tick_active_stars = 0
            t.v89_tick_repairs = []
            t.v89_tick_lives = []
            t.v89_tick_cast = False
            t.v89_tick_hit = False
            t.v89_tick_star = False
            if close:
                t.v89_opp_w = False
                t.v89_star_w = False
                t.v89_repair_w = False
                t.v89_alive_w = 0
                t.v89_path_wave = 0.0
        return r

    def _rewards_v811(self) -> list[float]:
        """Three PPO streams. Each term is booked on one trunk.

        No dense rank. Ability idle is ability-only. The active −2 is once
        per cast that turns an effect on. Star and kill additives fire on
        the event tick while the effect is up, and move gets half of those
        additives only. Invalid wall/edge moves, grass idle, tick idle, the
        empty wave, and the path are move-only.
        """
        r = [0.0] * 4
        self.last_roles = [{"move": 0.0, "shoot": 0.0, "ability": 0.0} for _ in range(4)]
        terms = self.terms
        parts = self.parts
        roles = self.last_roles
        totals = self.role_totals

        def pay(seat: int, role: str, part: str, value: float) -> None:
            value = float(value)
            if value == 0.0:
                return
            r[seat] += value
            roles[seat][role] += value
            totals[seat][role] += value
            terms[seat][part] += value
            parts[seat][part] += value

        close = self.tick % self.window == 0
        for t in self.tanks:
            seat = t.seat
            life = 0.0
            for lives_left, _when in t.v89_tick_lives:
                life += v811_life_loss(lives_left)
            repair = 0.0
            for hp_before in t.v89_tick_repairs:
                repair += repair_pickup_bonus(hp_before)
            if t.v89_tick_cast or not t.alive or t.skill_cd != 0 or self._effect_up(t):
                t.v89_idle = 0
                ability_idle = 0.0
            else:
                t.v89_idle += 1
                ability_idle = v811_ability_idle(t.v89_idle)
            path = self._v811_path_pay(t)
            on_grass = False
            if t.alive:
                x, y = t.cell
                on_grass = self.in_bounds(x, y) and self.tiles[y][x] == "g"
            if on_grass:
                t.v811_grass += 1
                grass = grass_idle_pay(t.v811_grass)
            else:
                t.v811_grass = 0
                grass = 0.0
            # −0.05 except grass or a path step that got closer this tick.
            if t.alive and not on_grass and path <= 0.0:
                idle = float(V811_TICK_IDLE)
            else:
                idle = 0.0
            wave = 0.0
            if close and t.alive and not (t.v811_kill_w or t.v89_star_w or t.v89_repair_w):
                wave = float(V811_WAVE)
            effect = self._effect_up(t)
            ability_active, move_share = v811_active(
                effect, t.v89_tick_cast, t.v89_tick_stars, t.v89_tick_kills
            )
            pay(seat, "move", "move_star", V811_MOVE_STAR * t.v89_tick_stars)
            pay(seat, "move", "move_life", life)
            pay(seat, "move", "move_repair", repair)
            pay(seat, "move", "move_path", path)
            pay(seat, "move", "grass_move", grass)
            pay(seat, "move", "idle_move", idle)
            pay(seat, "move", "wave_move", wave)
            pay(seat, "move", "move_invalid", V811_INVALID_MOVE * t.v811_invalid)
            pay(seat, "move", "active_move", move_share)
            pay(seat, "shoot", "shoot_kill", V811_SHOOT_KILL * t.v89_tick_kills)
            pay(seat, "shoot", "shoot_break", V811_SHOOT_BREAK * t.v89_tick_breaks)
            pay(seat, "shoot", "shoot_ricochet", V811_RICOCHET * t.v89_tick_ricochets)
            pay(seat, "ability", "idle_ability", ability_idle)
            pay(seat, "ability", "active_ability", ability_active)
            t.v89_tick_kills = 0
            t.v89_tick_active_kills = 0
            t.v89_tick_hits = 0
            t.v89_tick_active_hits = 0
            t.v89_tick_breaks = 0
            t.v89_tick_ricochets = 0
            t.v89_tick_stars = 0
            t.v89_tick_active_stars = 0
            t.v89_tick_repairs = []
            t.v89_tick_lives = []
            t.v89_tick_cast = False
            t.v89_tick_hit = False
            t.v89_tick_star = False
            t.v811_invalid = 0
            t.v811_repair_forced = False
            if close:
                t.v89_opp_w = False
                t.v89_star_w = False
                t.v89_repair_w = False
                t.v89_alive_w = 0
                t.v811_kill_w = False
                t.v89_path_wave = 0.0
        return r

    def _rewards_v812(self) -> list[float]:
        """v8.11 trunks with the v8.12 break, star, and path dials.

        Break is +0.01, plus −0.02 when the break had a living enemy in
        sight. Star pickup is +6, active star +6, move share +3. Kill
        additives stay +3 / +1.5. Path is the exp formula of the length
        after the step.

        v8.12a (``self.v812a``) keeps every term above and changes three:
        the grass streak and the ability-idle streak are floored at −0.5 a
        tick, the path is ``_v812a_path_pay``, and the open-ground idle tick
        is charged unless that pay reached a new best distance.
        """
        r = [0.0] * 4
        self.last_roles = [{"move": 0.0, "shoot": 0.0, "ability": 0.0} for _ in range(4)]
        terms = self.terms
        parts = self.parts
        roles = self.last_roles
        totals = self.role_totals

        def pay(seat: int, role: str, part: str, value: float) -> None:
            value = float(value)
            if value == 0.0:
                return
            r[seat] += value
            roles[seat][role] += value
            totals[seat][role] += value
            terms[seat][part] += value
            parts[seat][part] += value

        close = self.tick % self.window == 0
        for t in self.tanks:
            seat = t.seat
            life = 0.0
            for lives_left, _when in t.v89_tick_lives:
                life += v811_life_loss(lives_left)
            repair = 0.0
            for hp_before in t.v89_tick_repairs:
                repair += repair_pickup_bonus(hp_before)
            if t.v89_tick_cast or not t.alive or t.skill_cd != 0 or self._effect_up(t):
                t.v89_idle = 0
                ability_idle = 0.0
            elif self.v812a:
                t.v89_idle += 1
                ability_idle = v812a_ability_idle(t.v89_idle)
                if ability_idle <= float(V812A_ABILITY_IDLE_FLOOR):
                    t.v812a_counts["ability_floor"] += 1
            else:
                t.v89_idle += 1
                ability_idle = v811_ability_idle(t.v89_idle)
            if self.v812a:
                path, progressed = self._v812a_path_pay(t)
            else:
                path = self._v812_path_pay(t)
                progressed = path > 0.0
            on_grass = False
            if t.alive:
                x, y = t.cell
                on_grass = self.in_bounds(x, y) and self.tiles[y][x] == "g"
            if on_grass:
                t.v811_grass += 1
                if self.v812a:
                    grass = v812a_grass_idle_pay(t.v811_grass)
                    if grass <= float(V812A_GRASS_FLOOR):
                        t.v812a_counts["grass_floor"] += 1
                else:
                    grass = grass_idle_pay(t.v811_grass)
            else:
                t.v811_grass = 0
                grass = 0.0
            if t.alive and not on_grass and not progressed:
                idle = float(V811_TICK_IDLE)
            else:
                idle = 0.0
            wave = 0.0
            if close and t.alive and not (t.v811_kill_w or t.v89_star_w or t.v89_repair_w):
                wave = float(V811_WAVE)
            effect = self._effect_up(t)
            ability_active, move_share = v812_active(
                effect, t.v89_tick_cast, t.v89_tick_stars, t.v89_tick_kills
            )
            break_base, break_sight = v812_break_pay(t.v89_tick_breaks, t.v812_tick_sight)
            pay(seat, "move", "move_star", V812_MOVE_STAR * t.v89_tick_stars)
            pay(seat, "move", "move_life", life)
            pay(seat, "move", "move_repair", repair)
            pay(seat, "move", "move_path", path)
            pay(seat, "move", "grass_move", grass)
            pay(seat, "move", "idle_move", idle)
            pay(seat, "move", "wave_move", wave)
            pay(seat, "move", "move_invalid", V811_INVALID_MOVE * t.v811_invalid)
            pay(seat, "move", "active_move", move_share)
            pay(seat, "shoot", "shoot_kill", V812_SHOOT_KILL * t.v89_tick_kills)
            pay(seat, "shoot", "shoot_break", break_base)
            pay(seat, "shoot", "shoot_break_sight", break_sight)
            pay(seat, "shoot", "shoot_ricochet", V811_RICOCHET * t.v89_tick_ricochets)
            pay(seat, "ability", "idle_ability", ability_idle)
            pay(seat, "ability", "active_ability", ability_active)
            t.v89_tick_kills = 0
            t.v89_tick_active_kills = 0
            t.v89_tick_hits = 0
            t.v89_tick_active_hits = 0
            t.v89_tick_breaks = 0
            t.v89_tick_ricochets = 0
            t.v89_tick_stars = 0
            t.v89_tick_active_stars = 0
            t.v89_tick_repairs = []
            t.v89_tick_lives = []
            t.v89_tick_cast = False
            t.v89_tick_hit = False
            t.v89_tick_star = False
            t.v811_invalid = 0
            t.v811_repair_forced = False
            t.v812_tick_sight = 0
            if close:
                t.v89_opp_w = False
                t.v89_star_w = False
                t.v89_repair_w = False
                t.v89_alive_w = 0
                t.v811_kill_w = False
                t.v89_path_wave = 0.0
        return r

    def _rewards(self) -> list[float]:
        if self.reward_v812:
            return self._rewards_v812()
        if self.reward_v811:
            return self._rewards_v811()
        if self.split_reward:
            return self._rewards_v89()
        r = [0.0] * 4
        terms = self.terms
        parts = self.parts

        def add(seat: int, term: str, value: float, split: dict | None = None) -> None:
            r[seat] += value
            terms[seat][term] += value
            for part, amount in (split or {term: value}).items():
                parts[seat][part] += amount

        # Taken-out and forfeit stay on the scheduled length T, not the tick an early finish happens on.
        if uses_taken_out(self.reward_mode):
            for seat, when in self.deaths_this_tick:
                add(seat, "taken_out", taken_out_penalty(when, self.max_ticks, self.taken_c))
        if self.forfeit:
            for seat, when in self.deaths_this_tick:
                final = self.tanks[seat].lives <= 0
                add(
                    seat,
                    "taken_out",
                    forfeit_penalty(when, self.max_ticks, final, self.forfeit_rate, self.window),
                )
        if self.ability_scale:
            self._pay_v88_events(add)
        if self.star_path and self.center_coef and uses_dense(self.reward_mode):
            # Paid on the tick the distance changes, so a match sums to
            # coef × (start distance − end distance) whatever the route.
            grid = self._star_path_grid()
            for t in self.tanks:
                dist_now = self._star_path_dist(t, grid)
                if t.path_mark is not None and dist_now != t.path_mark:
                    value = window_center(t.path_mark, dist_now, self.center_coef)
                    add(t.seat, "dense", value, {"center": value})
                t.path_mark = dist_now
        over = self._contest_over()
        close = (self.tick % self.window == 0) or over
        if close:
            for t in self.tanks:
                d_stars = t.stars - t.stars_mark
                d_kills = t.kills - t.kills_mark
                if uses_dense(self.reward_mode):
                    split = {
                        "stars": self.star_coef * d_stars,
                        "kills": 3.0 * d_kills,
                        "hp_lost": -0.5 * t.hp_lost_win,
                    }
                    add(t.seat, "dense", window_dense(d_stars, d_kills, t.hp_lost_win, self.star_coef), split)
                    if not self.star_path:
                        self._center_window(t, add)
                if self.shaping:
                    if t.denied_win and self.star_denied:
                        # Rank mode charges a wave's worth of rival stars the same
                        # whether the wave is one site (full) or five (warm).
                        per_star = self.star_denied / self.stars_per_wave if self.forfeit else self.star_denied
                        add(t.seat, "star_denied", -per_star * t.denied_win)
                    if window_idle(t.alive_win, self.window, t.engaged_win, d_stars, d_kills, t.dealt_win):
                        t.idle_windows += 1
                        if self.ability_scale:
                            charge = self._idle_star_charge(t)
                            if charge:
                                add(t.seat, "idle", charge)
                        elif self.idle_penalty:
                            add(t.seat, "idle", -self.idle_penalty)
                if self.wasted_shot and t.wasted_win:
                    add(t.seat, "wasted", -self.wasted_shot * t.wasted_win)
                if self.ability_scale and t.wall_win:
                    add(t.seat, "wall_fire", USELESS_WALL_FIRE * t.wall_win)
                t.wasted_win = 0
                t.wall_win = 0
                t.star_seen_win = False
                t.window_cell = t.cell if t.alive else t.window_cell
                t.stars_mark = t.stars
                t.kills_mark = t.kills
                t.hp_lost_win = 0.0
                t.alive_win = 0
                t.engaged_win = False
                t.dealt_win = 0
                t.denied_win = 0
        if over:
            for seat, bonus in enumerate(self.place_rewards()):
                add(seat, "place", bonus)
        return r


def rollout(match: Match, act_fn) -> list[list[float]]:
    """Run a match. ``act_fn(seat, obs) -> commands``."""
    per_seat = [[] for _ in range(4)]
    while match.tick < match.max_ticks:
        seats = match.begin()
        decisions = {}
        for seat in seats:
            obs = match.observation(seat)
            try:
                decisions[seat] = act_fn(seat, obs)
            except Exception:
                from tank.scripted.engine.actions import fallback_act

                decisions[seat] = fallback_act()["commands"]
        rewards, done = match.finish(decisions)
        for s in range(4):
            per_seat[s].append(rewards[s])
        if done:
            break
    return per_seat
