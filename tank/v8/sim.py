"""Lockstep rsi-tank-3.1 match.

Physics that the v3 replay measured (movement sixths, shell cells, shield
timing, score) live here. Branchy rules run per match; the trainer stacks
decisions into one CUDA (or CPU) policy batch. See docs/tank/v8/README.md
for the calibration notes and the assumptions list.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

from tank.v8.arena import SPAWN_CELLS, load_map, orbit, tile_hp_grid
from tank.v8.constants import (
    BOMB_CD,
    BOMB_DAMAGE,
    BOMB_FUSE,
    BOMB_RADIUS,
    BOOST_TIME,
    CELL_UNITS,
    CLOAK_TIME,
    FIRE_CD_MAX,
    FORFEIT_RATE,
    HEAD4,
    HEAD8,
    IDLE_NEAR,
    IDLE_PENALTY,
    LIVES,
    MAP_SIZE,
    MAX_AMMO,
    MAX_BOUNCES,
    MAX_HP,
    MAX_TICKS,
    PASSABLE,
    PIERCE_DAMAGE,
    PIERCE_TIME,
    RELOAD_TICKS,
    RESPAWN_DELAY,
    REVEAL_TICKS,
    SCORE_KILL,
    SCORE_LIFE,
    SCORE_STAR,
    SHELL_DAMAGE,
    SHELL_RANGE,
    SHIELD_HP,
    SHIELD_TIME,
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
)
from tank.v8.reward import (
    forfeit_penalty,
    official_rules,
    place_bonus,
    shared_place_bonus,
    shares_ties,
    taken_out_penalty,
    uses_dense,
    uses_forfeit,
    uses_shaping,
    uses_taken_out,
    window_center,
    window_dense,
    window_idle,
)
from tank.v8 import ricochet

REWARD_TERMS = ("dense", "taken_out", "place", "idle", "star_denied", "wasted")
# The same reward split finer for the per-seat log: dense is stars + kills
# + hp_lost + center. Both splits sum to the reward the seat was paid.
PART_TERMS = ("stars", "kills", "hp_lost", "taken_out", "place", "idle", "star_denied", "center", "wasted")
RULES = ("v8.2", "official")
# v8.2: brick and mound bounce a shell back, steel kills it, own shells pass
# through their owner. platform: the rsi-tank-3.1 rules page plus the trace
# geometry in tank/v8/ricochet.py.
SHELL_RULES = ("v8.2", "platform")


def official_score(kills: int, stars: int, lives: int) -> int:
    return SCORE_KILL * kills + SCORE_STAR * stars + SCORE_LIFE * lives


def spawn_index(seat: int) -> int:
    return (seat + 2) % 4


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
    # Per-window idle and star-denied trackers, reset when the window closes.
    alive_win: int = 0
    engaged_win: bool = False
    dealt_win: int = 0
    denied_win: int = 0
    idle_windows: int = 0
    # Official standings inputs: every rival hit, absorbed or not, and the
    # tick the last life was lost.
    damage_dealt: int = 0
    elim_tick: int | None = None
    alive_ticks: int = 0
    events: list = field(default_factory=list)
    greeted: bool = False

    @property
    def x(self) -> float:
        return self.ux / CELL_UNITS

    @property
    def y(self) -> float:
        return self.uy / CELL_UNITS

    @property
    def cell(self) -> tuple[int, int]:
        return (self.ux // CELL_UNITS, self.uy // CELL_UNITS)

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
        self.center_coef = float(center_coef)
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
        self.wasted_shot = float(wasted_shot)
        self.terms = [{k: 0.0 for k in REWARD_TERMS} for _ in range(4)]
        self.parts = [{k: 0.0 for k in PART_TERMS} for _ in range(4)]
        self.size = size
        self.rng = random.Random(seed)
        rows = load_map(map_name, seed, size)
        self.tiles = [list(row) for row in rows]
        self.hp_grid = tile_hp_grid(rows)
        self.tick = 0
        self.shells: list[Shell] = []
        self.bombs: list[Bomb] = []
        self.pickups: list[Pickup] = []
        self.deaths_this_tick: list[tuple[int, int]] = []
        self.highlights: list[dict] = []
        self.star_notes = 0
        self.stars_truncated = False
        skills = loadouts or ["shield"] * 4
        self.tanks = [self._make_tank(s, skills[s]) for s in range(4)]
        for tank in self.tanks:
            tank.center_dist_mark = self._center_dist(tank)
        self._supply = self._choose_supply_sites()
        self.finished = False

    def _make_tank(self, seat: int, skill: str) -> Tank:
        si = spawn_index(seat)
        cell = SPAWN_CELLS[si]
        hull = (si + 1) % 4
        return Tank(
            seat=seat,
            ux=cell[0] * CELL_UNITS + CELL_UNITS // 2,
            uy=cell[1] * CELL_UNITS + CELL_UNITS // 2,
            hull=hull,
            turret=(hull * 2 + 1) % 8,
            skill=skill if skill in ("shield", "boost", "pierce", "cloak") else "shield",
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
        sx, sy = SPAWN_CELLS[spawn_index(tank.seat)]
        return abs(sx - cx) + abs(sy - cy)

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.size and 0 <= y < self.size

    def solid(self, x: int, y: int) -> bool:
        if not self.in_bounds(x, y):
            return True
        return self.tiles[y][x] in SOLID

    def enterable(self, x: int, y: int, ignore: int = -1) -> bool:
        if not self.in_bounds(x, y):
            return False
        if self.tiles[y][x] not in PASSABLE:
            return False
        for t in self.tanks:
            if t.alive and t.seat != ignore and t.cell == (x, y):
                return False
        for b in self.bombs:
            if b.alive and b.cell == (x, y):
                return False
        return True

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

    def can_see(self, viewer: Tank, target: Tank) -> bool:
        if not viewer.alive or not target.alive or viewer.seat == target.seat:
            return False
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
        if consume:
            me.greeted = True
            me.events = []
        center = [self.size / 2.0, self.size / 2.0]
        return {
            "tick": self.tick,
            "first": first,
            "size": self.size,
            "center": center,
            "me": self._me_blob(me),
            "rivals": rivals,
            "board": [
                [t.seat, t.score(), t.lives, 1 if t.alive else 0] for t in self.tanks
            ],
            "shells": [
                [s.ux / CELL_UNITS, s.uy / CELL_UNITS, s.direc, s.owner]
                for s in self.shells
                if s.alive
            ],
            "pickups": [
                [p.kind, p.ux / CELL_UNITS, p.uy / CELL_UNITS] for p in self.pickups if p.alive
            ],
            "bombs": [
                [b.ux / CELL_UNITS, b.uy / CELL_UNITS, b.fuse, b.owner] for b in self.bombs if b.alive
            ],
            "map": self.map_rows(),
            "events": events,
        }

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
        return self.seats_to_act()

    def finish(self, decisions: dict | None = None) -> tuple[list[float], bool]:
        if self.finished:
            return [0.0, 0.0, 0.0, 0.0], True
        decisions = decisions or {}
        for seat in self.seats_to_act():
            cmds = decisions.get(seat) or [{"type": "wait"}]
            self.tanks[seat].queue = [dict(c) for c in cmds]
        self._execute()
        self._move_shells()
        self._collect()
        self._decrement()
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
            sites = list(STAR_CELLS)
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
        sites = list(STAR_CELLS)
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

    def _reject(self, t: Tank) -> None:
        t.events.append(["rejected", 0, 0])

    def _start_go(self, t: Tank) -> None:
        dx, dy = HEAD4[t.hull]
        nx, ny = t.cell[0] + dx, t.cell[1] + dy
        if not self.enterable(nx, ny, ignore=t.seat):
            self._reject(t)
            t.moving = False
            return
        t.go_left = CELL_UNITS
        t.moving = True
        self._slide(t)

    def _slide(self, t: Tank) -> None:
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
        if t.ammo < 1 or t.fire_cd > 0:
            self._reject(t)
            return
        t.ammo -= 1
        t.fire_cd = FIRE_CD_MAX
        t.reload = RELOAD_TICKS
        t.fired_at = self.tick
        t.cloak = 0
        t.shots += 1
        if self.platform_shells:
            self._fire_platform(t)
            return
        dx, dy = HEAD8[t.turret]
        nx, ny = t.cell[0] + dx, t.cell[1] + dy
        if not self.in_bounds(nx, ny):
            self._waste(t)
            return
        if self.solid(nx, ny):
            # Pierce keeps going through one brick or mound, including a
            # point-blank shot. Steel stops the shot and no shell is spawned.
            if t.pierce > 0 and self.tiles[ny][nx] in ("b", "m"):
                self._damage_tile(nx, ny)
                farx, fary = nx + dx, ny + dy
                if self.in_bounds(farx, fary) and not self.solid(farx, fary):
                    self._spawn_shell(t, farx, fary)
                    return
                self._waste(t)
                return
            self._damage_tile(nx, ny)
            self._waste(t)
            return
        self._spawn_shell(t, nx, ny)

    def _fire_platform(self, t: Tank) -> None:
        """The shell leaves the shooter's cell and flies its first cell on the fire tick.

        That is the v8.2 adjacent spawn's timing, but the first cell runs the
        ricochet step: a diagonal shot into a steel corner reverses inside
        the shooter's cell and hits it. Pierce is the next shell only.
        """
        kind = "pierce" if t.pierce > 0 else "std"
        t.pierce = 0
        cx, cy = t.cell
        shell = Shell(
            ux=cx * CELL_UNITS + CELL_UNITS // 2,
            uy=cy * CELL_UNITS + CELL_UNITS // 2,
            direc=t.turret,
            owner=t.seat,
            kind=kind,
        )
        self.shells.append(shell)
        self._advance_platform(shell)
        self._resolve_shell(shell)
        self._account(shell)

    def _waste(self, t: Tank) -> None:
        t.wasted += 1
        t.wasted_win += 1

    def _account(self, s: Shell) -> None:
        if s.alive or s.counted:
            return
        s.counted = True
        if not s.scored:
            self._waste(self.tanks[s.owner])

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
            self._reject(t)
            return
        t.skill_cd = SKILL_CD_MAX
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
            self._reject(t)

    def _place_bomb(self, t: Tank) -> None:
        if t.bomb_cd > 0 or t.bomb_active:
            self._reject(t)
            return
        if any(b.alive and b.cell == t.cell for b in self.bombs):
            self._reject(t)
            return
        t.bomb_active = True
        self.bombs.append(Bomb(t.ux, t.uy, BOMB_FUSE, t.seat))

    def _move_shells(self) -> None:
        for s in self.shells:
            if not s.alive:
                continue
            if s.fresh:
                s.fresh = False
                continue
            if not self.platform_shells and s.flown >= SHELL_RANGE:
                s.alive = False
                continue
            if self.platform_shells:
                self._advance_platform(s)
            else:
                self._advance_shell(s)
            if s.alive:
                self._resolve_shell(s)
        self._clash()
        for s in self.shells:
            self._account(s)
        self.shells = [s for s in self.shells if s.alive]

    def _advance_platform(self, s: Shell) -> None:
        cx, cy = s.ux // CELL_UNITS, s.uy // CELL_UNITS
        nx, ny, direc, bounces, outcome, struck = ricochet.step(self.tiles, cx, cy, s.direc, s.bounces)
        if outcome == ricochet.STOP:
            if struck is not None:
                sx, sy = struck
                # Replays: the break-through destroys the block (a full brick
                # included), and the next block stops the shell and takes 1.
                if s.kind == "pierce" and not s.pierced and self.in_bounds(sx, sy) and self.tiles[sy][sx] in ("b", "m"):
                    self._damage_tile(sx, sy, PIERCE_DAMAGE)
                    s.pierced = True
                    self._place_shell(s, sx, sy)
                    return
                self._damage_tile(sx, sy)
            else:
                for sx, sy in ricochet.squeeze_sides(self.tiles, cx, cy, s.direc):
                    self._damage_tile(sx, sy)
            s.alive = False
            return
        s.direc = direc
        s.bounces = bounces
        if (nx, ny) != (cx, cy):
            self._place_shell(s, nx, ny)

    def _place_shell(self, s: Shell, x: int, y: int) -> None:
        s.ux = x * CELL_UNITS + CELL_UNITS // 2
        s.uy = y * CELL_UNITS + CELL_UNITS // 2
        s.flown += 1

    def _advance_shell(self, s: Shell) -> None:
        dx, dy = HEAD8[s.direc]
        cx, cy = s.ux // CELL_UNITS, s.uy // CELL_UNITS
        if dx and dy and self.solid(cx + dx, cy) and self.solid(cx, cy + dy):
            s.alive = False
            return
        nx, ny = cx + dx, cy + dy
        if not self.in_bounds(nx, ny):
            s.alive = False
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
            self._damage_tile(x, y)
            farx, fary = x + dx, y + dy
            if self.in_bounds(farx, fary) and not self.solid(farx, fary):
                s.ux = farx * CELL_UNITS + CELL_UNITS // 2
                s.uy = fary * CELL_UNITS + CELL_UNITS // 2
                s.flown += 1
                return
            s.alive = False
            return
        self._damage_tile(x, y)
        if tile == "s" or s.bounces >= MAX_BOUNCES:
            s.alive = False
            return
        s.bounces += 1
        s.direc = (s.direc + 4) % 8

    def _damage_tile(self, x: int, y: int, amount: int = 1) -> None:
        if not self.in_bounds(x, y):
            return
        tile = self.tiles[y][x]
        if tile not in ("b", "m"):
            return
        self.hp_grid[y][x] -= amount
        if self.hp_grid[y][x] <= 0:
            self.tiles[y][x] = "."
            self.hp_grid[y][x] = 0

    def _resolve_shell(self, s: Shell) -> None:
        """Hit a tank in the shell's cell.

        v8.2: own shells pass through their owner and pierce passes through
        tanks. platform: a shell that has bounced hits its owner too, and
        every shell stops on the first tank it hits (ASSUME for pierce; the
        rules page lists only the 2 damage and the break-through).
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
            if t.cell != cell:
                continue
            s.hit.add(t.seat)
            if t.seat == s.owner:
                t.self_hits += 1
            else:
                s.scored = True
            self.hurt(t, damage, s.owner, cause="shell")
            if not passes:
                s.alive = False
                return

    def _clash(self) -> None:
        """Shells sharing a cell cancel. platform: only shells of different owners."""
        buckets: dict[tuple[int, int], list[Shell]] = {}
        for s in self.shells:
            if s.alive:
                buckets.setdefault((s.ux // CELL_UNITS, s.uy // CELL_UNITS), []).append(s)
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

    def hurt(self, tank: Tank, amount: int, shooter: int | None, cause: str = "shell") -> None:
        """Apply damage.

        Shield absorbs are not hull ``hp_lost``. Spawn guard ignores the hit.
        The killing blow records only the hull points removed. ``_die`` does
        not add another penalty for the life into ``hp_lost_win``.
        """
        if not tank.alive or amount <= 0:
            return
        if shooter is not None and shooter != tank.seat:
            self.tanks[shooter].damage_dealt += amount
        if tank.spawn_guard > 0:
            return
        left = amount
        if tank.shield > 0 and tank.shield_hp > 0:
            absorb = min(tank.shield_hp, left)
            tank.shield_hp -= absorb
            left -= absorb
        if left <= 0:
            return
        dealt = min(tank.hp, left)
        tank.hp -= dealt
        tank.hp_lost_win += dealt
        tank.events.append(["hit_taken", dealt, -1 if shooter is None else shooter])
        if shooter is not None and shooter != tank.seat:
            self.tanks[shooter].events.append(["hit_dealt", dealt, tank.seat])
            self.tanks[shooter].dealt_win += dealt
        if tank.hp <= 0:
            self._die(tank, shooter, cause)

    def _die(self, tank: Tank, shooter: int | None, cause: str = "shell") -> None:
        tank.alive = False
        tank.hp = 0
        tank.moving = False
        tank.queue.clear()
        tank.go_left = 0
        tank.lives -= 1
        tank.deaths += 1
        # The life itself is not hp_lost. Taken-out is the only death reward.
        tank.shield = 0
        tank.shield_hp = 0
        tank.cloak = 0
        tank.boost = 0
        tank.pierce = 0
        tank.bomb_active = False
        tank.events.append(["died", tank.lives, 0])
        # Kill credit only for a rival shooter. shooter == victim is an own
        # bomb, or under platform shell rules an own shell that bounced back.
        # shooter is None only from tests; production callers pass a seat.
        note = {"type": "died", "seat": tank.seat, "lives": tank.lives}
        if shooter is not None and shooter != tank.seat:
            killer = self.tanks[shooter]
            killer.kills += 1
            killer.events.append(["kill", tank.seat, 0])
            self._note(note)
            self._note({"type": "kill", "killer": shooter, "victim": tank.seat})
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
            if not t.alive:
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
                    self._note({"type": "star", "seat": t.seat})
                    for other in self.tanks:
                        if other.seat != t.seat and other.lives > 0:
                            other.denied_win += 1
                elif p.kind == "repair":
                    t.hp = min(MAX_HP, t.hp + 1)
                elif p.kind == "ammo":
                    # ASSUME: crate fills the rack. Repair's +1 hp is the measured step.
                    t.ammo = MAX_AMMO
                t.events.append(["pickup", 1 if p.kind == "star" else 0, 0])
                # Keep a readable kind on the event as well as the kit's (type, a, b) shape.
                t.events[-1] = ["pickup", p.kind, 0]
                p.alive = False
        self.pickups = [p for p in self.pickups if p.alive]

    def _decrement(self) -> None:
        for t in self.tanks:
            if not t.alive:
                continue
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
        for b in self.bombs:
            if not b.alive:
                continue
            b.fuse -= 1
            if b.fuse <= 0:
                self._explode(b)
        self.bombs = [b for b in self.bombs if b.alive]

    def _explode(self, bomb: Bomb) -> None:
        bomb.alive = False
        owner = self.tanks[bomb.owner]
        owner.bomb_active = False
        owner.bomb_cd = BOMB_CD
        ox, oy = bomb.cell
        cells = [(ox, oy)]
        for dx, dy in HEAD4:
            for dist in range(1, BOMB_RADIUS + 1):
                x, y = ox + dx * dist, oy + dy * dist
                if not self.in_bounds(x, y):
                    break
                tile = self.tiles[y][x]
                if tile in SOLID:
                    self._damage_tile(x, y)
                    break
                cells.append((x, y))
        for t in self.tanks:
            if t.alive and t.cell in cells:
                self.hurt(t, BOMB_DAMAGE, bomb.owner, cause="bomb")

    def _respawn_due(self) -> None:
        for t in self.tanks:
            if t.respawn_at is not None and t.respawn_at == self.tick and t.lives > 0:
                self._revive(t)

    def _revive(self, t: Tank) -> None:
        si = spawn_index(t.seat)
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

    def _track_engagement(self) -> None:
        """End-of-tick state: count alive ticks and mark contact for the idle term."""
        near = self.idle_near
        stars = [p.cell for p in self.pickups if p.alive and p.kind == "star"]
        for t in self.tanks:
            if not t.alive:
                continue
            t.alive_win += 1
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
        if shares_ties(self.reward_mode):
            return shared_place_bonus(self._order(), [self._rank_key(i) for i in range(4)], self.reward_mode)
        return [place_bonus(p, self.reward_mode) for p in self.places()]

    def _rewards(self) -> list[float]:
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
                if self.shaping:
                    if t.denied_win and self.star_denied:
                        # Rank mode charges a wave's worth of rival stars the same
                        # whether the wave is one site (full) or five (warm).
                        per_star = self.star_denied / self.stars_per_wave if self.forfeit else self.star_denied
                        add(t.seat, "star_denied", -per_star * t.denied_win)
                    if window_idle(t.alive_win, self.window, t.engaged_win, d_stars, d_kills, t.dealt_win):
                        t.idle_windows += 1
                        if self.idle_penalty:
                            add(t.seat, "idle", -self.idle_penalty)
                if self.wasted_shot and t.wasted_win:
                    add(t.seat, "wasted", -self.wasted_shot * t.wasted_win)
                t.wasted_win = 0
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
                from tank.v8.actions import fallback_act

                decisions[seat] = fallback_act()["commands"]
        rewards, done = match.finish(decisions)
        for s in range(4):
            per_seat[s].append(rewards[s])
        if done:
            break
    return per_seat
