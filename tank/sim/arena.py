"""The tank match state machine, written from the official text.

Primary specification: https://agx.cool/docs/tank.en.md sections 2, 3, 5, 6, 7, 10
and 13 ("Building a simulator"), copy at docs/tank/official/tank.en.md. Section
references in comments ("S2.4", "S13") point into that text.

What the text does not fix is marked ``CHOICE`` (decided here, tested, listed in
docs/tank/SIM_SPEC.md) or ``DATA`` (recovered from official replays or exports).

One tick is ``begin()`` then ``finish(packets)``:

    begin   tick += 1; freeze an observation for every due seat          (S2.1)
    finish  parse packets                                                (S2.2)
            scan queues into hull and crew slots                         (S2.3)
            skills; aim, fire, bomb by seat; hull turns; go by priority  (S2.4)
            advance movement                                             (S2.5)
            shells, two half-steps; then bombs                           (S2.6)
            damage, kills, deaths; pickups; respawns; spawn items; timers (S2.7)
            map version, visibility                                      (S2.8)
"""

from __future__ import annotations

import random
from collections import Counter

from . import rules as R
from .mapgen import generate, orbit, spawn_cells, star_sites
from .packet import PacketFault, parse_packet

_SENTINEL_TICK = 10**9
_HULL = R.HULL
_TURRET = R.TURRET


# Behaviour the official text leaves open. Each key is one decision; the first value is what
# the engine does. ``tank.sim.parity --knockouts`` re-runs the official corpus with every
# alternative and records how many ticks / observations stop matching: an alternative that
# breaks the corpus makes the default a rule recovered from data, one that does not leaves
# the default a choice the corpus cannot tell apart. Results: docs/tank/SIM_SPEC.md.
VARIANTS = {
    # ticks a shot keeps a distant grass tank visible beyond a REVEAL_AFTER_FIRE countdown
    # that would also lose one on the firing tick
    "reveal_extra": (2, 1, 0),
    # diagonal shell meeting a corner made of one steel and one destructible cell
    "mixed_corner": ("steel", "destructible"),
    # the same corner met by a pierce shell: steel contact that keeps the charge / the shell goes through
    # the destructible cell. Neither the text nor any official match decides it.
    "pierce_mixed_corner": ("steel", "destructible"),
    # a shield whose points are spent ends at once / keeps its timer
    "spent_shield_ends": (True, False),
    # brick damage that leaves the tile a brick re-sends ``map``
    "brick_damage_resends_map": (True, False),
    # a tank killed while moving is left on its nearest cell / its start cell
    "death_cell": ("nearest", "start"),
    # the fire cooldown keeps counting down while the tank is dead
    "fire_cd_runs_while_dead": (True, False),
    # reason when both no ammunition and a running cooldown apply
    "fire_reject_first": ("no_ammo", "fire_cooldown"),
    # order inside one BFS layer of the respawn search: sorted (x, y) is the official text and
    # the one official respawn away from the spawn cell (tests/test_exports.py); the others are refuted
    "respawn_order": ("xy", "yx", "insertion"),
    # redraws before a crate group is given up: not published; official matches needed up to 7
    "crate_tries": (64, 7),
    # a supply is collected only by a stationary tank / also by a moving tank's nearest cell
    "pickup_needs_stationary": (True, False),
    # rival.cell is the nearest cell (official text) / the destination (what the legacy engine did)
    "rival_cell": ("nearest", "destination"),
    # with boost, the first turn of a tick takes no hull slot (official text) / takes it
    "boost_free_turn": (True, False),
    # crate count test: at most MAX_CRATES after adding four / fewer than MAX_CRATES before adding
    "crate_cap": ("after", "before"),
}
DEFAULTS = {k: v[0] for k, v in VARIANTS.items()}


class Tank:
    __slots__ = (
        "seat", "spawn_index", "spawn", "spawn_hull", "spawn_turret", "alive", "lives", "hp", "ammo",
        "reload", "fire_cd", "skill", "skill_cd", "bomb_cd", "effects", "shield_hp", "hull", "turret",
        "cx", "cy", "tx", "ty", "progress", "total", "moving", "queue", "last_call", "calls", "kills",
        "deaths", "stars", "damage", "eliminated_tick", "respawn_at", "reveal", "inbox", "map_seen",
        "faults", "left", "speech", "loadout_accepted",
    )  # fmt: skip

    def near(self) -> tuple[int, int]:
        """Nearest cell: switches to the destination when ``2*progress >= total`` (S13)."""
        if self.moving and 2 * self.progress >= self.total:
            return (self.tx, self.ty)
        return (self.cx, self.cy)

    def pos(self) -> tuple[float, float]:
        if not self.moving:
            return (self.cx + 0.5, self.cy + 0.5)
        f = self.progress / self.total
        return (self.cx + 0.5 + (self.tx - self.cx) * f, self.cy + 0.5 + (self.ty - self.cy) * f)

    def pos12(self) -> tuple[int, int]:
        """Position in twelfths of a cell: exact for progress/2 and progress/3."""
        if not self.moving:
            return (12 * self.cx + 6, 12 * self.cy + 6)
        k = self.progress * (12 // self.total)
        return (12 * self.cx + 6 + (self.tx - self.cx) * k, 12 * self.cy + 6 + (self.ty - self.cy) * k)

    def cells(self) -> tuple[tuple[int, int], ...]:
        """Cells this tank occupies: its start cell and, while moving, its destination."""
        if self.moving:
            return ((self.cx, self.cy), (self.tx, self.ty))
        return ((self.cx, self.cy),)

    def points(self) -> int:
        return 3 * self.kills + 2 * self.stars + 2 * self.lives


class Shell:
    __slots__ = ("id", "owner", "x", "y", "px", "py", "dir", "kind", "bounces", "pierce", "damage", "dead")


class SeededSupply:
    """Star and crate placement from the stream ``tank-v3:<seed>`` (S5, S13).

    The periods, sites, kinds and eligibility rules are the official text. How the stream
    is consumed is DATA, recovered from 26 seeded official matches (414 stars, 84 crate
    groups, all reproduced):

    * star: ``rng.choice(eligible)`` over the eligible sites in the order centre, north,
      east, south, west; no draw when a star already lies on the field or no site is eligible;
    * crates: draw ``x = randint(1, c-1)`` then ``y = randint(1, c-1)`` (``c`` the centre
      index) and take the orbit of ``(x, y)``; draw again while the orbit is not eligible.

    The official retry limit is not known: 242 official crate groups needed at most 7 draws.
    The limit is the variant ``crate_tries``; it only matters on a field with little free ground.
    """

    def __init__(self, seed: int):
        self.rng = random.Random(f"tank-v3:{seed}")

    def star(self, arena: "Arena", eligible: list[tuple[int, int]]) -> tuple[int, int] | None:
        return self.rng.choice(eligible) if eligible else None

    def crates(self, arena: "Arena", kind: str) -> list[tuple[int, int]] | None:
        n = arena.n
        c = n // 2
        for k in range(arena.v["crate_tries"]):
            x = self.rng.randint(1, c - 1)
            y = self.rng.randint(1, c - 1)
            orb = orbit((x, y), n)
            if arena.crate_orbit_ok(orb):
                arena.cover[f"crate.draws.{min(k + 1, 7)}"] += 1
                return orb
        arena.cover["crate.draws.exhausted"] += 1
        return None


class Arena:
    def __init__(self, seed: int, map_size: int = 21, max_ticks: int = 1200, lives: int = 3, *,
                 rows: list[str] | None = None, supply=None, record: bool = True,
                 variants: dict | None = None):  # fmt: skip
        for name, v in (("map_size", map_size), ("max_ticks", max_ticks), ("lives", lives)):
            lo, hi = R.CONFIG_RANGES[name]
            if not lo <= v <= hi:
                raise ValueError(f"{name} {v} outside {lo}..{hi}")
        if map_size % 2 == 0:
            raise ValueError("map_size must be odd")
        self.v = dict(DEFAULTS)
        for k, val in (variants or {}).items():
            if k not in VARIANTS or val not in VARIANTS[k]:
                raise ValueError(f"unknown variant {k}={val!r}")
            self.v[k] = val
        self.seed = seed
        self.n = n = map_size
        self.max_ticks = max_ticks
        self.config_lives = lives
        if rows is None:
            rows, self.map_attempt = generate(seed, n)
        else:
            self.map_attempt = None
        self.initial_rows = list(rows)
        self.grid = [list(r) for r in rows]
        self.brick_hp: dict[tuple[int, int], int] = {}
        self.map_version = 0
        self.supply = supply if supply is not None else SeededSupply(seed)
        self.record = record
        self.log: list[tuple[int, dict]] = []
        self.tick = 0
        self.next_id = 1
        self.shells: list[Shell] = []
        self.bombs: list[list] = []  # [id, owner, x, y, fuse]
        self.pickups: list[list] = []  # [id, kind, x, y]
        self.spawns = spawn_cells(n)
        self.star_sites = star_sites(n)
        self.done = False
        self.reason: str | None = None
        self._due: list[int] = []
        self.external: set[int] = set()  # seats driven through finish(forced=...), never asked to decide
        self._los: dict = {}
        self._hits: list[tuple] = []
        self.cover: Counter = Counter()  # which rule branches a run exercised
        self.terrain_changes: list[list] = []  # [x, y, tile, hp] changed in the current tick
        self.tanks: list[Tank] = []
        for s in range(4):
            t = Tank()
            t.seat = s
            t.spawn_index = si = (s + seed % 4) % 4  # S13
            t.spawn = self.spawns[si]
            t.spawn_hull = (1 + si) % 4
            t.spawn_turret = (3 + 2 * si) % 8
            t.alive = True
            t.lives = lives
            t.skill = None
            t.skill_cd = t.bomb_cd = 0
            t.queue = []
            t.last_call = -R.DECISION_GAP
            t.calls = 0
            t.kills = t.deaths = t.stars = t.damage = 0
            t.eliminated_tick = None
            t.respawn_at = None
            t.inbox = []
            t.map_seen = -1
            t.faults = 0
            t.left = False
            t.speech = 0
            t.loadout_accepted = None
            self._place(t, t.spawn)
            self.tanks.append(t)

    # ------------------------------------------------------------------ helpers

    def _place(self, t: Tank, cell: tuple[int, int]) -> None:
        t.cx, t.cy = cell
        t.tx, t.ty = cell
        t.progress = 0
        t.total = R.MOVE_TICKS
        t.moving = False
        t.hp = R.MAX_HP
        t.ammo = R.MAX_AMMO
        t.reload = 0
        t.fire_cd = 0
        t.hull = t.spawn_hull
        t.turret = t.spawn_turret
        t.effects = {}
        t.shield_hp = 0
        t.reveal = 0

    def _ev(self, ev: dict) -> None:
        if self.record:
            self.log.append((self.tick, ev))

    def _id(self) -> int:
        i = self.next_id
        self.next_id += 1
        return i

    def occupied(self, cell: tuple[int, int], skip: Tank | None = None) -> bool:
        """A living tank's current or destination cell (S3 "Queue and driving")."""
        x, y = cell
        for t in self.tanks:
            if t.alive and t is not skip:
                if (t.cx == x and t.cy == y) or (t.moving and t.tx == x and t.ty == y):
                    return True
        return False

    def crate_orbit_ok(self, orb: list[tuple[int, int]]) -> bool:
        """All four cells ground, unoccupied and outside spawn cells (S3 "Visibility, stars and supplies")."""
        g = self.grid
        for c in orb:
            if g[c[1]][c[0]] != "." or c in self.spawns or self.occupied(c):
                return False
            for p in self.pickups:
                if p[2] == c[0] and p[3] == c[1]:
                    return False
            for b in self.bombs:
                if b[2] == c[0] and b[3] == c[1]:
                    return False
        return True

    # --------------------------------------------------------------- visibility

    def los(self, a: tuple[int, int], b: tuple[int, int]) -> bool:
        """Conservative supercover between two cell centres through no opaque tile (S6, S13).

        A cell blocks when the closed segment touches its closed square, so a line through
        a corner is blocked when either cell beside that corner is opaque. Integer test.
        """
        key = (a, b)
        v = self._los.get(key)
        if v is not None:
            return v
        ax, ay = a
        bx, by = b
        g = self.grid
        # Coordinates times 4: centres at 4c+2, square [4c, 4c+4]; the midpoint stays integral.
        mx, my = 2 * (ax + bx) + 2, 2 * (ay + by) + 2
        dx, dy = 2 * (bx - ax), 2 * (by - ay)
        adx, ady = abs(dx), abs(dy)
        ok = True
        for cy in range(min(ay, by), max(ay, by) + 1):
            row = g[cy]
            for cx in range(min(ax, bx), max(ax, bx) + 1):
                if row[cx] not in R.OPAQUE or (cx, cy) == a or (cx, cy) == b:
                    continue
                ex, ey = mx - (4 * cx + 2), my - (4 * cy + 2)
                if abs(ex) > adx + 2 or abs(ey) > ady + 2:
                    continue
                if abs(dx * ey - dy * ex) > 2 * adx + 2 * ady:
                    continue
                ok = False
                break
            if not ok:
                break
        self._los[key] = ok
        self._los[(b, a)] = ok
        return ok

    def sees_cell(self, viewer: Tank, cell: tuple[int, int]) -> bool:
        o = viewer.near()
        dx, dy = cell[0] - o[0], cell[1] - o[1]
        return dx * dx + dy * dy <= R.VISION * R.VISION and self.los(o, cell)

    def sees(self, viewer: Tank, target: Tank) -> bool:
        """Whether ``viewer`` sees the tank ``target`` (S3 "Visibility", S6)."""
        if not target.alive:
            return False
        o = viewer.near()
        c = target.near()
        dx, dy = c[0] - o[0], c[1] - o[1]
        if dx * dx + dy * dy > R.VISION * R.VISION:
            return False
        if not (-1 <= dx <= 1 and -1 <= dy <= 1):
            if "cloak" in target.effects:
                return False
            if self.grid[c[1]][c[0]] == "g" and target.reveal <= 0:
                return False
        return self.los(o, c)

    # -------------------------------------------------------------- observation

    def observation(self, seat: int) -> dict:
        """The policy input for ``seat`` (S6). Reading it consumes the seat's event inbox."""
        t = self.tanks[seat]
        x, y = t.pos()
        me = {
            "seat": seat,
            "x": round(x, 4),
            "y": round(y, 4),
            "cell": [t.tx, t.ty] if t.moving else [t.cx, t.cy],
            "moving": t.moving,
            "hull": t.hull,
            "turret": t.turret,
            "hp": t.hp,
            "ammo": t.ammo,
            "fireCd": t.fire_cd,
            "reload": t.reload,
            "skill": t.skill,
            "skillCd": t.skill_cd,
            "effects": dict(t.effects),
            "shieldHp": t.shield_hp,
            "pierce": "pierce" in t.effects,
            "bombCd": t.bomb_cd,
            "bombActive": any(b[1] == seat for b in self.bombs),
            "lives": t.lives,
            "score": t.points(),
            "kills": t.kills,
            "deaths": t.deaths,
            "stars": t.stars,
        }
        rivals = []
        for r in self.tanks:
            if r is t or not self.sees(t, r):
                continue
            rx, ry = r.pos()
            rivals.append({
                "seat": r.seat,
                "x": round(rx, 4),
                "y": round(ry, 4),
                "cell": list(r.near()) if self.v["rival_cell"] == "nearest" else ([r.tx, r.ty] if r.moving else [r.cx, r.cy]),
                "moving": r.moving,
                "hull": r.hull,
                "turret": r.turret,
                "hp": r.hp,
                "effects": {k: v for k, v in r.effects.items() if k in ("shield", "boost", "spawn_guard")},
            })  # fmt: skip
        shells = []
        for sh in self.shells:
            if sh.owner != seat and not self.sees_cell(t, self.shell_cell(sh)):
                continue
            sx, sy = sh.x / 2, sh.y / 2
            shells.append(((sx - x) ** 2 + (sy - y) ** 2, sh.id, [sx, sy, sh.dir, sh.owner]))
        shells.sort(key=lambda e: (e[0], e[1]))
        if len(shells) > R.OBS_SHELLS:
            self.cover["obs.shells_over_cap"] += 1
        if len(t.inbox) > R.OBS_EVENTS:
            self.cover["obs.events_over_cap"] += 1
        bombs = []
        for b in self.bombs:
            if b[1] != seat:
                if self.grid[b[3]][b[2]] == "g" or not self.sees_cell(t, (b[2], b[3])):
                    continue
            bombs.append([b[2] + 0.5, b[3] + 0.5, b[4], b[1]])
        obs = {
            "tick": self.tick,
            "first": t.calls == 0,
            "size": self.n,
            "center": [self.n / 2, self.n / 2],
            "me": me,
            "rivals": rivals,
            "board": [[r.seat, r.points(), r.lives, 1 if r.alive else 0] for r in self.tanks],
            "shells": [e[2] for e in shells[: R.OBS_SHELLS]],
            "pickups": [[p[1], p[2] + 0.5, p[3] + 0.5] for p in self.pickups],
            "bombs": bombs,
            "events": t.inbox[-R.OBS_EVENTS:],
        }
        t.inbox = []
        if t.map_seen != self.map_version:
            obs["map"] = ["".join(row) for row in self.grid]
            t.map_seen = self.map_version
        return obs

    def shell_cell(self, sh: Shell) -> tuple[int, int]:
        """Cell whose visibility decides whether a rival shell is reported.

        Every half-step moves a shell by its direction vector and a reflection only changes
        the direction, so after the two half-steps of a tick each coordinate is odd again: a
        shell is on a cell centre whenever observations are frozen, and the cell is not in doubt.
        """
        return (sh.x // 2, sh.y // 2)

    # --------------------------------------------------------------------- tick

    def begin(self) -> dict[int, dict]:
        """Advance the tick counter and freeze an observation for every due seat (S2.1, S9)."""
        if self.done:
            raise RuntimeError("match is over")
        self.tick += 1
        tick = self.tick
        due = [
            t.seat for t in self.tanks
            if t.alive and not t.queue and tick - t.last_call >= R.DECISION_GAP and t.seat not in self.external
        ]  # fmt: skip
        obs = {s: self.observation(s) for s in due}
        for s in due:
            self.tanks[s].last_call = tick
        self._due = due
        return obs

    def forfeit(self, seat: int) -> None:
        """Latch a seat unavailable: exception, timeout or exhausted CPU budget (S2.2, S9).

        The seat stays on the field and keeps being due. DATA: every later due call of a latched
        seat is counted as a fault with an empty queue (nine official matches show this).
        """
        t = self.tanks[seat]
        if not t.left:
            t.left = True
            self.cover["seat.latched"] += 1

    def finish(self, packets: dict | None = None, forced: dict | None = None) -> bool:
        """Run the tick with the packets returned by due seats. Returns ``done``.

        ``forced`` maps an external seat to the commands it executes this tick; it is the
        replay harness's entry point and bypasses that seat's queue.
        """
        packets = packets or {}
        tanks = self.tanks
        tick = self.tick
        self._hits = []
        self.terrain_changes = []
        for s in self._due:
            self._install(tanks[s], packets.get(s))
        self._due = []

        # S2.3 scan
        skills, crew, turns, gos = [], [], [], []
        cover = self.cover
        forced = forced or {}
        for t in tanks:
            if t.seat in forced:
                # Commands that the official engine executed this tick, replayed past the queue.
                if t.alive:
                    for c in forced[t.seat]:
                        ty = c["type"]
                        if ty == "skill":
                            skills.append((t, c))
                        elif ty in R.CREW_COMMANDS:
                            crew.append((t, c))
                        elif ty == "turn":
                            turns.append((t, c))
                        elif ty == "go":
                            gos.append(t)
                continue
            q = t.queue
            if not q or not t.alive:
                continue
            hull_used = crew_used = False
            free_turn = "boost" in t.effects and self.v["boost_free_turn"]
            i = 0
            n = len(q)
            while i < n:
                c = q[i]
                ty = c["type"]
                if ty in R.CREW_COMMANDS:
                    if crew_used:
                        break
                    crew_used = True
                    if t.moving:
                        cover["queue.crew_command_while_moving"] += 1
                    (skills if ty == "skill" else crew).append((t, c))
                else:
                    if t.moving:
                        break
                    if ty == "turn" and free_turn:
                        free_turn = False
                        cover["queue.boost_free_turn"] += 1
                    elif hull_used:
                        break
                    else:
                        if not free_turn and "boost" in t.effects:
                            cover["queue.boost_free_turn_plus_hull_command"] += 1
                        hull_used = True
                    if ty == "turn":
                        turns.append((t, c))
                    elif ty == "go":
                        gos.append(t)
                i += 1
            del q[:i]

        # S2.4 effects
        for t, _ in skills:
            self._skill(t)
        for t, c in crew:
            ty = c["type"]
            if ty == "aim":
                t.turret = c["dir"]
            elif ty == "fire":
                self._fire(t)
            else:
                self._bomb(t)
        for t, c in turns:
            t.hull = (t.hull + (1 if c["side"] == "right" else 3)) % 4
        if gos:
            gos.sort(key=lambda t: (t.seat - tick) % 4)
            for t in gos:
                self._go(t)

        # S2.5 movement
        for t in tanks:
            if t.moving:
                t.progress += 1
                if t.progress >= t.total:
                    t.cx, t.cy = t.tx, t.ty
                    t.moving = False
                    t.progress = 0

        # S2.6 shells then bombs
        if self.shells:
            self._half_step()
            if self.shells:
                self._half_step()
        if self.bombs:
            self._bombs()

        # S2.7
        if self._hits:
            self._damage()
        if self.pickups:
            self._collect()
        self._respawns()
        self._spawn_items()
        self._timers()

        # S2.8 is implicit: the map version rose where terrain changed and visibility is computed on demand.
        alive = sum(1 for t in tanks if t.eliminated_tick is None)
        if alive <= 1:
            self.done, self.reason = True, "last_standing"
        elif tick >= self.max_ticks:
            self.done, self.reason = True, "time_limit"
        return self.done

    def _install(self, t: Tank, packet) -> None:
        first = t.calls == 0
        t.calls += 1
        try:
            cmds, speech, loadout = parse_packet(packet, first)
        except PacketFault as e:
            # A malformed packet, an exception, a timeout and a latched seat all count a fault here (S2.2).
            t.faults += 1
            self._ev({"type": "fault", "seat": t.seat, "error": str(e)})
            cmds, speech, loadout = [], [], None
        if first:
            ok = loadout in R.SKILLS
            t.skill = loadout if ok else R.DEFAULT_SKILL
            t.loadout_accepted = ok
            self._ev({"type": "loadout", "seat": t.seat, "skill": t.skill, "accepted": ok})
        for s in speech:
            if t.speech < R.SPEECH_LIMIT:
                t.speech += 1
                self._ev({"type": "speech", "seat": t.seat, "text": s})
        t.queue = cmds

    def _reject(self, t: Tank, command: str, reason: str) -> None:
        t.inbox.append(["rejected", command, reason])
        self.cover[f"rejected.{command}.{reason}"] += 1
        self._ev({"type": "rejected", "seat": t.seat, "command": command, "reason": reason})

    def _skill(self, t: Tank) -> None:
        if t.skill is None or t.skill_cd > 0:
            self._reject(t, "skill", "skill_cooldown")
            return
        cd, dur = R.SKILLS[t.skill]
        t.skill_cd = cd
        self.cover["skill." + t.skill] += 1
        if t.skill == "repair":
            if t.hp == R.MAX_HP:
                self.cover["skill.repair_at_full_hp"] += 1
            t.hp = min(R.MAX_HP, t.hp + 1)
        else:
            t.effects[t.skill] = dur
            if t.skill == "shield":
                t.shield_hp = R.SHIELD_POINTS
        self._ev({"type": "skill", "seat": t.seat, "kind": t.skill})

    def _fire(self, t: Tank) -> None:
        if t.ammo <= 0 and t.fire_cd > 0:
            self.cover["fire.no_ammo_and_cooldown_together"] += 1
            self._reject(t, "fire", self.v["fire_reject_first"])
            return
        if t.ammo <= 0:
            self._reject(t, "fire", "no_ammo")
            return
        if t.fire_cd > 0:
            self._reject(t, "fire", "fire_cooldown")
            return
        if t.ammo == R.MAX_AMMO:
            t.reload = R.RELOAD_TICKS
        t.ammo -= 1
        t.fire_cd = R.FIRE_COOLDOWN
        # DATA: a shot in tick T keeps a distant grass tank visible in the states after ticks T..T+5,
        # that is `tick <= T + REVEAL_AFTER_FIRE`; the countdown below loses one on tick T itself.
        t.reveal = R.REVEAL_AFTER_FIRE + self.v["reveal_extra"]
        if t.effects.pop("cloak", None) is not None:
            self.cover["fire.ends_cloak"] += 1
        if t.moving:
            self.cover["fire.while_moving"] += 1
        sh = Shell()
        sh.id = self._id()
        sh.owner = t.seat
        c = t.near()
        sh.x, sh.y = 2 * c[0] + 1, 2 * c[1] + 1
        sh.px, sh.py = sh.x, sh.y
        sh.dir = t.turret
        sh.bounces = 0
        sh.dead = False
        if "pierce" in t.effects:
            del t.effects["pierce"]
            sh.kind, sh.damage, sh.pierce = "pierce", 2, 1
            self.cover["fire.pierce_shell"] += 1
        else:
            sh.kind, sh.damage, sh.pierce = "std", 1, 0
        self.shells.append(sh)
        self._ev({"type": "shot", "seat": t.seat, "shell_id": sh.id, "x": sh.x / 2, "y": sh.y / 2, "dir": sh.dir, "kind": sh.kind})

    def _bomb(self, t: Tank) -> None:
        for b in self.bombs:
            if b[1] == t.seat:
                self._reject(t, "bomb", "bomb_active")
                return
        if t.bomb_cd > 0:
            self._reject(t, "bomb", "bomb_cooldown")
            return
        b = [self._id(), t.seat, t.cx, t.cy, R.BOMB_FUSE]  # the start cell, also while moving (S3)
        self.cover["bomb.placed_while_moving" if t.moving else "bomb.placed"] += 1
        self.bombs.append(b)
        self._ev({"type": "bomb_placed", "seat": t.seat, "bomb_id": b[0], "x": t.cx + 0.5, "y": t.cy + 0.5})

    def _go(self, t: Tank) -> None:
        dx, dy = _HULL[t.hull]
        x, y = t.cx + dx, t.cy + dy
        n = self.n
        if not (0 <= x < n and 0 <= y < n):
            self._reject(t, "go", "out_of_bounds")
        elif self.grid[y][x] not in R.PASSABLE:
            self._reject(t, "go", "blocked_terrain")
        elif self.occupied((x, y), t):
            self._reject(t, "go", "blocked_tank")
        else:
            t.tx, t.ty = x, y
            t.progress = 0
            t.total = R.BOOST_MOVE_TICKS if "boost" in t.effects else R.MOVE_TICKS
            t.moving = True
            if t.total == R.BOOST_MOVE_TICKS:
                self.cover["go.boosted"] += 1

    # ------------------------------------------------------------------- shells

    def _half_step(self) -> None:
        shells = self.shells
        tanks = self.tanks
        grid = self.grid
        solid = R.SOLID_FOR_SHELLS
        cover = self.cover
        for sh in shells:
            dx, dy = _TURRET[sh.dir]
            sh.px, sh.py = sh.x, sh.y
            sh.x += dx
            sh.y += dy
        # 1. tank hits: both differences strictly inside HITBOX (0.45 cell = 5.4 twelfths)
        pos = [(t, t.pos12()) for t in tanks if t.alive]
        for sh in shells:
            sx, sy = 6 * sh.x, 6 * sh.y
            for t, (px, py) in pos:
                if t.seat == sh.owner and sh.bounces == 0:
                    continue
                if -5 <= sx - px <= 5 and -5 <= sy - py <= 5:
                    sh.dead = True
                    if t.seat == sh.owner:
                        cover["hit.own_shell_after_ricochet"] += 1
                    if t.moving:
                        cover["hit.shell_on_moving_tank"] += 1
                    self._hits.append((t.seat, sh.owner, sh.damage, "shell", sh.id, sh.x / 2, sh.y / 2))
                    break
        # 2. same point: every shell at a point that holds shells of two or more owners is removed
        live = [sh for sh in shells if not sh.dead]
        if len(live) > 1:
            at: dict[tuple[int, int], list[Shell]] = {}
            for sh in live:
                at.setdefault((sh.x, sh.y), []).append(sh)
            for (x, y), group in at.items():
                if len(group) > 1 and len({sh.owner for sh in group}) > 1:
                    for sh in group:
                        sh.dead = True
                    cover[f"shell.clash.same_point.{len(group)}"] += 1
                    self._ev({"type": "clash", "shell_ids": sorted(sh.id for sh in group), "x": x / 2, "y": y / 2})
            # 3. swapped positions
            live = [sh for sh in live if not sh.dead]
            for i, a in enumerate(live):
                for b in live[i + 1:]:
                    if a.owner != b.owner and a.x == b.px and a.y == b.py and b.x == a.px and b.y == a.py:
                        if not (a.dead and b.dead):
                            cover["shell.clash.swapped"] += 1
                            self._ev({"type": "clash", "shell_ids": sorted((a.id, b.id)), "x": (a.x + a.px) / 4, "y": (a.y + a.py) / 4})
                        a.dead = b.dead = True
        # 4. terrain
        damage: dict[tuple[int, int], int] = {}
        for sh in shells:
            if sh.dead:
                continue
            dx, dy = _TURRET[sh.dir]
            fx, fy = (2 * sh.x + dx) // 4, (2 * sh.y + dy) // 4
            bx, by = (2 * sh.x - dx) // 4, (2 * sh.y - dy) // 4
            if fx == bx and fy == by:
                continue
            diagonal = dx != 0 and dy != 0
            if grid[fy][fx] in solid:
                contact = [(fx, fy)]
                where = "front"
            elif diagonal and grid[by][fx] in solid and grid[fy][bx] in solid:
                contact = [(fx, by), (bx, fy)]
                where = "corner"
            else:
                continue
            tiles = [grid[c[1]][c[0]] for c in contact]
            if tiles in (["s", "b"], ["s", "m"], ["b", "s"], ["m", "s"]) and (
                self.v["mixed_corner"] == "destructible" or (sh.pierce and self.v["pierce_mixed_corner"] == "destructible")
            ):
                contact = [c for c, tile in zip(contact, tiles) if tile != "s"]
                tiles = [tile for tile in tiles if tile != "s"]
            if "s" not in tiles:
                # destructible contact: one cell in front, or the two cells of a corner
                if sh.pierce:
                    sh.pierce = 0
                    for c in contact:
                        damage[c] = damage.get(c, 0) + R.BRICK_HP
                    cover[f"shell.pierce_through.{where}"] += 1
                    continue
                for c in contact:
                    damage[c] = damage.get(c, 0) + 1
                sh.dead = True
                cover[f"shell.stopped_by_destructible.{where}"] += 1
                self._ev({"type": "blocked", "shell_id": sh.id, "x": sh.x / 2, "y": sh.y / 2, "tile": tiles[0]})
                continue
            # Steel contact. DATA: a corner of one steel and one destructible cell counts as steel
            # and the destructible cell takes no damage.
            if where == "corner" and tiles != ["s", "s"]:
                cover["shell.mixed_corner." + "".join(tiles)] += 1
                if sh.pierce:
                    cover["shell.mixed_corner.pierce_shell"] += 1  # text-only case: the charge is kept
            if not diagonal:
                sh.dead = True
                cover["shell.stopped_by_steel.straight"] += 1
                self._ev({"type": "blocked", "shell_id": sh.id, "x": sh.x / 2, "y": sh.y / 2, "tile": "s"})
                continue
            if sh.bounces >= R.MAX_BOUNCES:
                sh.dead = True
                cover["shell.bounce_limit"] += 1
                self._ev({"type": "blocked", "shell_id": sh.id, "x": sh.x / 2, "y": sh.y / 2, "tile": "bounce_limit"})
                continue
            side_x = grid[by][fx] in solid
            side_y = grid[fy][bx] in solid
            if side_x and not side_y:
                dx = -dx
                cover["shell.ricochet.x"] += 1
            elif side_y and not side_x:
                dy = -dy
                cover["shell.ricochet.y"] += 1
            else:
                dx, dy = -dx, -dy
                cover["shell.ricochet.both." + ("sides_solid" if side_x else "sides_open")] += 1
            sh.dir = _TURRET.index((dx, dy))
            sh.bounces += 1
            self._ev({"type": "ricochet", "shell_id": sh.id, "x": sh.x / 2, "y": sh.y / 2, "dir": sh.dir})
        if damage:
            self._terrain(damage)
        self.shells = [sh for sh in shells if not sh.dead]

    def _terrain(self, damage: dict[tuple[int, int], int]) -> None:
        grid = self.grid
        for (x, y), d in sorted(damage.items()):
            tile = grid[y][x]
            if tile == "b":
                hp = self.brick_hp.get((x, y), R.BRICK_HP) - d
                if hp > 0:
                    self.brick_hp[(x, y)] = hp
                    if self.v["brick_damage_resends_map"]:
                        self.map_version += 1  # DATA: a damaged brick also re-sends the map, tiles unchanged
                    self.terrain_changes.append([x, y, "b", hp])
                    self._ev({"type": "terrain_damaged", "i": x, "j": y, "tile": "b", "hp": hp})
                    continue
                self.brick_hp.pop((x, y), None)
            elif tile != "m":
                continue
            grid[y][x] = "."
            self.terrain_changes.append([x, y, ".", 0])
            self.map_version += 1
            self._los.clear()
            self._ev({"type": "terrain_destroyed", "i": x, "j": y, "tile": tile})

    # -------------------------------------------------------------------- bombs

    def _bombs(self) -> None:
        grid = self.grid
        n = self.n
        blasts = []
        keep = []
        for b in self.bombs:
            b[4] -= 1
            if b[4] > 0:
                keep.append(b)
                continue
            cells = [(b[2], b[3])]
            hit_terrain = []
            for dx, dy in _HULL:
                for k in range(1, R.BOMB_RANGE + 1):
                    x, y = b[2] + dx * k, b[3] + dy * k
                    if not (0 <= x < n and 0 <= y < n):
                        break
                    tile = grid[y][x]
                    if tile == "s":
                        self.cover["bomb.ray_stopped_by_steel"] += 1
                        break
                    if tile in R.DESTRUCTIBLE:
                        self.cover["bomb.ray_stopped_by_" + ("brick" if tile == "b" else "mound")] += 1
                        hit_terrain.append((x, y))
                        break
                    cells.append((x, y))
            blasts.append((b, cells, hit_terrain))
        self.bombs = keep
        if not blasts:
            return
        if len(blasts) > 1:
            self.cover["bomb.several_blasts_same_tick"] += 1
        damage: dict[tuple[int, int], int] = {}
        for b, cells, hit_terrain in blasts:
            cs = set(cells)
            for t in self.tanks:
                if t.alive and any(c in cs for c in t.cells()):
                    if t.moving:
                        k = ((t.cx, t.cy) in cs, (t.tx, t.ty) in cs)
                        self.cover["bomb.hits_moving_tank." + {(True, True): "both_cells", (True, False): "start_cell_only", (False, True): "destination_only"}[k]] += 1
                    self.cover["bomb.hits_owner" if t.seat == b[1] else "bomb.hits_rival"] += 1
                    x, y = t.pos()
                    self._hits.append((t.seat, b[1], R.BOMB_DAMAGE, "bomb", b[0], round(x, 4), round(y, 4)))
            for c in hit_terrain:
                damage[c] = damage.get(c, 0) + 1
            self.tanks[b[1]].bomb_cd = R.BOMB_COOLDOWN
            self._ev({"type": "explosion", "bomb_id": b[0], "owner": b[1], "x": b[2] + 0.5, "y": b[3] + 0.5, "cells": [list(c) for c in cells]})
        if damage:
            self._terrain(damage)

    # ------------------------------------------------------------------- damage

    def _damage(self) -> None:
        tanks = self.tanks
        by_target: dict[int, list] = {}
        for h in self._hits:
            by_target.setdefault(h[0], []).append(h)
            self._ev({"type": "hit", "shooter": h[1], "target": h[0], "x": h[5], "y": h[6], "damage": h[2], "source": h[3], "id": h[4]})
        dead = []
        for seat in sorted(by_target):
            t = tanks[seat]
            hits = by_target[seat]
            total = 0
            dealt: dict[int, int] = {}
            for h in hits:
                total += h[2]
                t.inbox.append(["hit_taken", h[1], h[2]])
                if h[1] != seat:
                    dealt[h[1]] = dealt.get(h[1], 0) + h[2]
                    tanks[h[1]].damage += h[2]  # credited before absorption (S10)
                    tanks[h[1]].inbox.append(["hit_dealt", seat, h[2]])
            if len(hits) > 1:
                self.cover["hit.several_on_one_tank_same_tick"] += 1
            if "spawn_guard" in t.effects:
                absorbed = total
                self.cover["hit.absorbed_by_spawn_guard"] += 1
                if "shield" in t.effects:
                    self.cover["hit.spawn_guard_with_shield_up"] += 1
            elif "shield" in t.effects and t.shield_hp > 0:
                absorbed = min(total, t.shield_hp)
                self.cover["hit.absorbed_by_shield" if absorbed == total else "hit.shield_overflow"] += 1
                t.shield_hp -= absorbed
                if t.shield_hp == 0 and self.v["spent_shield_ends"]:
                    del t.effects["shield"]  # DATA: a spent shield ends at once
            else:
                absorbed = 0
            if absorbed:
                x, y = t.pos()
                self._ev({"type": "shield_block", "target": seat, "x": round(x, 4), "y": round(y, 4), "absorbed": absorbed})
            t.hp -= total - absorbed
            if t.hp <= 0:
                dead.append((t, dealt))
        for t, dealt in dead:
            x, y = t.pos()
            killers = sorted(dealt)
            killer = min(killers, key=lambda s: (-dealt[s], s)) if killers else -1
            self.cover["kill.credited_to_%d" % len(killers)] += 1
            if t.moving:
                self.cover["kill.while_moving"] += 1
            for s in killers:
                tanks[s].kills += 1
                tanks[s].inbox.append(["kill", t.seat])
            t.inbox.append(["died", killer])
            self._ev({"type": "kill", "killer": killer if killers else None, "killers": killers, "victim": t.seat, "x": round(x, 4), "y": round(y, 4)})
            t.hp = 0
            t.alive = False
            if self.v["death_cell"] == "nearest":
                t.cx, t.cy = t.near()  # DATA: a tank that dies while moving is left on its nearest cell
            t.lives -= 1
            t.deaths += 1
            t.queue = []
            t.effects = {}
            t.shield_hp = 0
            t.moving = False
            t.progress = 0
            if t.lives > 0:
                t.respawn_at = self.tick + R.RESPAWN_TICKS
            else:
                t.respawn_at = None
                t.eliminated_tick = self.tick
                self._ev({"type": "eliminated", "seat": t.seat})

    def _collect(self) -> None:
        keep = []
        stationary_only = self.v["pickup_needs_stationary"]
        for p in self.pickups:
            taker = None
            for t in self.tanks:
                if not t.alive:
                    continue
                if t.moving:
                    if stationary_only or t.near() != (p[2], p[3]):
                        continue
                elif t.cx != p[2] or t.cy != p[3]:
                    continue
                taker = t
                break
            if taker is None:
                keep.append(p)
                continue
            self.cover["pickup." + p[1]] += 1
            if p[1] == "ammo":
                if taker.ammo == R.MAX_AMMO:
                    self.cover["pickup.ammo_at_full"] += 1
                taker.ammo = R.MAX_AMMO
                taker.reload = 0
            elif p[1] == "repair":
                if taker.hp == R.MAX_HP:
                    self.cover["pickup.repair_at_full_hp"] += 1
                taker.hp = min(R.MAX_HP, taker.hp + 1)
            else:
                taker.stars += 1
            taker.inbox.append(["pickup", p[1]])
            self._ev({"type": "pickup", "seat": taker.seat, "kind": p[1], "id": p[0], "x": p[2] + 0.5, "y": p[3] + 0.5})
        self.pickups = keep

    def _respawns(self) -> None:
        for t in self.tanks:
            if t.alive or t.respawn_at is None or self.tick < t.respawn_at:
                continue
            cell = self._respawn_cell(t.spawn)
            if cell is None:
                self.cover["respawn.no_free_cell_waits"] += 1
                continue
            self.cover["respawn.at_spawn" if cell == t.spawn else "respawn.displaced"] += 1
            t.respawn_at = None
            t.alive = True
            self._place(t, cell)
            t.effects["spawn_guard"] = R.SPAWN_GUARD_TICKS
            t.inbox.append(["respawn", cell[0], cell[1]])
            self._ev({"type": "respawn", "seat": t.seat, "x": cell[0] + 0.5, "y": cell[1] + 0.5})

    def _respawn_cell(self, spawn: tuple[int, int]) -> tuple[int, int] | None:
        """Sorted-frontier BFS from the spawn through non-steel cells; first passable free cell (S3, S13)."""
        grid = self.grid
        n = self.n
        seen = {spawn}
        frontier = [spawn]
        while frontier:
            order = self.v["respawn_order"]
            if order == "xy":
                frontier.sort()
            elif order == "yx":
                frontier.sort(key=lambda c: (c[1], c[0]))
            for c in frontier:
                if grid[c[1]][c[0]] in R.PASSABLE and not self.occupied(c):
                    return c
            nxt = []
            for x, y in frontier:
                for dx, dy in _HULL:
                    q = (x + dx, y + dy)
                    if 0 <= q[0] < n and 0 <= q[1] < n and q not in seen and grid[q[1]][q[0]] != "s":
                        seen.add(q)
                        nxt.append(q)
            frontier = nxt
        return None

    def _spawn_items(self) -> None:
        tick = self.tick
        if tick % R.STAR_INTERVAL == 0 and not any(p[1] == "star" for p in self.pickups):
            taken = {(p[2], p[3]) for p in self.pickups} | {(b[2], b[3]) for b in self.bombs}
            eligible = [
                c for c in self.star_sites
                if self.grid[c[1]][c[0]] in R.PASSABLE and c not in taken and not self.occupied(c)
            ]  # fmt: skip
            c = self.supply.star(self, eligible)
            self.cover[f"star.eligible_sites.{len(eligible)}"] += 1
            if c is not None:
                self.pickups.append([self._id(), "star", c[0], c[1]])
        if tick % R.CRATE_INTERVAL == R.CRATE_INTERVAL // 2:
            have = sum(1 for p in self.pickups if p[1] != "star")
            if have + 4 <= R.MAX_CRATES if self.v["crate_cap"] == "after" else have < R.MAX_CRATES:
                kind = "ammo" if (tick // R.CRATE_INTERVAL) % 2 == 0 else "repair"
                orb = self.supply.crates(self, kind)
                if orb:
                    self.cover[f"crate.placed.with_{have}_on_field"] += 1
                    for c in orb:
                        self.pickups.append([self._id(), kind, c[0], c[1]])
            else:
                self.cover[f"crate.skipped.with_{have}_on_field"] += 1

    def _timers(self) -> None:
        for t in self.tanks:
            if t.skill_cd:
                t.skill_cd -= 1
            if t.bomb_cd:
                t.bomb_cd -= 1
            if t.fire_cd and (t.alive or self.v["fire_cd_runs_while_dead"]):
                t.fire_cd -= 1  # DATA: also while dead
            if not t.alive:
                continue
            if t.reveal:
                t.reveal -= 1
            if t.effects:
                for k in list(t.effects):
                    v = t.effects[k] - 1
                    if v > 0:
                        t.effects[k] = v
                    else:
                        del t.effects[k]
                        if k == "shield":
                            t.shield_hp = 0
            if t.ammo < R.MAX_AMMO:
                t.reload -= 1
                if t.reload <= 0:
                    t.ammo += 1
                    t.reload = R.RELOAD_TICKS if t.ammo < R.MAX_AMMO else 0

    # ------------------------------------------------------------------ results

    def rank_key(self, t: Tank) -> tuple:
        """Points, lives, living hit points, accumulated damage, elimination tick (S10)."""
        return (
            t.points(),
            t.lives,
            t.hp if t.alive else 0,
            t.damage,
            _SENTINEL_TICK if t.eliminated_tick is None else t.eliminated_tick,
        )

    def ranks(self) -> list[int]:
        """0-based rank per seat; identical keys share a rank."""
        keys = [self.rank_key(t) for t in self.tanks]
        return [sum(1 for k in keys if k > keys[s]) for s in range(4)]

    def result(self) -> dict:
        """Engine result (S10). ``ranks`` use the normal keys for every seat, also for seats that left.

        ``placement`` is the settlement view of S9: seats that stayed keep their engine order and
        every seat that left ties for last. It equals ``ranks`` when nobody left.
        """
        ranks = self.ranks()
        left = [t.left for t in self.tanks]
        stayed = [s for s in range(4) if not left[s]]
        keys = {s: self.rank_key(self.tanks[s]) for s in stayed}
        placement = [sum(1 for o in stayed if keys[o] > keys[s]) if not left[s] else len(stayed) for s in range(4)]
        return {
            "reason": self.reason,
            "ticks": self.tick,
            "ranks": ranks,
            "scores": [(3 - r) / 3 for r in ranks],
            "points": [t.points() for t in self.tanks],
            "winner": ranks.index(0),
            "calls": [t.calls for t in self.tanks],
            "faults": [t.faults for t in self.tanks],
            "left": left,
            "placement": placement,
            "void": all(left),
            "standings": [
                {"seat": t.seat, "rank": ranks[t.seat], "points": t.points(), "kills": t.kills, "deaths": t.deaths,
                 "stars": t.stars, "lives": t.lives, "hp": t.hp if t.alive else 0, "damage": t.damage,
                 "eliminated_tick": t.eliminated_tick}
                for t in self.tanks
            ],  # fmt: skip
        }

    def frame(self) -> dict:
        """Public state after the current tick, in the shape of a replay frame."""
        tanks = []
        for t in self.tanks:
            x, y = t.pos()
            row = {
                "seat": t.seat, "x": round(x, 3), "y": round(y, 3), "hull": t.hull, "turret": t.turret, "hp": t.hp,
                "ammo": t.ammo, "fire_cd": t.fire_cd, "skill_cd": t.skill_cd, "alive": t.alive, "lives": t.lives,
                "score": t.points(), "kills": t.kills, "deaths": t.deaths, "stars": t.stars,
                "visible_to_enemy": any(o is not t and o.alive and self.sees(o, t) for o in self.tanks),
                "moving": t.moving, "effects": dict(t.effects), "shield_hp": t.shield_hp, "reload": t.reload,
                "bomb_cd": t.bomb_cd,
            }  # fmt: skip
            if not t.alive and t.respawn_at is not None:
                row["respawn_in"] = t.respawn_at - self.tick
            if t.eliminated_tick is not None:
                row["eliminated"] = True
            tanks.append(row)
        return {
            "tick": self.tick,
            "tanks": tanks,
            "shells": [
                {"id": s.id, "owner": s.owner, "x": s.x / 2, "y": s.y / 2, "dir": s.dir, "kind": s.kind, "bounces": s.bounces}
                for s in self.shells
            ],
            "pickups": [{"id": p[0], "kind": p[1], "x": p[2] + 0.5, "y": p[3] + 0.5} for p in self.pickups],
            "bombs": [{"id": b[0], "owner": b[1], "x": b[2] + 0.5, "y": b[3] + 0.5, "fuse": b[4]} for b in self.bombs],
        }

    def rows(self) -> list[str]:
        return ["".join(r) for r in self.grid]
