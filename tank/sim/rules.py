"""Constants of the official tank engine.

Source: https://agx.cool/docs/tank.en.md, section 4 (generated tables), retrieved
2026-11-13T06:58:34Z, sha256 805bba04174df390bc8cc67ad4d37dde871c354394c48c286c26148c41052c3b.
A copy is stored at docs/tank/official/tank.en.md. ``tests/test_rules.py`` re-reads
that copy and compares every value below with the generated tables.
"""

PARTICIPANT_COUNT = 4
TICK_HZ = 10
MAX_HP = 3
MAX_AMMO = 4
RELOAD_TICKS = 12
FIRE_COOLDOWN = 5
MOVE_TICKS = 3
BOOST_MOVE_TICKS = 2
RESPAWN_TICKS = 30
SPAWN_GUARD_TICKS = 20
BOMB_FUSE = 20
BOMB_COOLDOWN = 40
BOMB_DAMAGE = 2
BOMB_RANGE = 2
VISION = 8
REVEAL_AFTER_FIRE = 5
DECISION_GAP = 2
STAR_INTERVAL = 50
STAR_RING = 3
CRATE_INTERVAL = 150
MAX_CRATES = 8
MAX_BOUNCES = 2
HITBOX = 0.45
BRICK_HP = 2
MAX_COMMANDS = 16
SPEECH_CHARS = 40
SPEECH_LIMIT = 32
OBS_SHELLS = 12
OBS_EVENTS = 12
SHIELD_POINTS = 2

# skill -> (cooldown ticks, duration ticks)
SKILLS = {
    "shield": (120, 30),
    "boost": (100, 40),
    "cloak": (140, 40),
    "repair": (150, 0),
    "pierce": (110, 60),
}
DEFAULT_SKILL = "shield"

HULL = ((0, -1), (1, 0), (0, 1), (-1, 0))
TURRET = ((0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1))

PASSABLE = ".g"
OPAQUE = "bms"
SOLID_FOR_SHELLS = "bms"
DESTRUCTIBLE = "bm"

CONFIG_RANGES = {"map_size": (17, 25), "max_ticks": (300, 1200), "lives": (1, 5)}
DEFAULT_CONFIG = {"map_size": 21, "max_ticks": 1200, "lives": 3}

REJECT_REASONS = (
    "no_ammo",
    "fire_cooldown",
    "skill_cooldown",
    "bomb_active",
    "bomb_cooldown",
    "blocked_terrain",
    "blocked_tank",
    "out_of_bounds",
)

HULL_COMMANDS = ("go", "turn", "wait")
CREW_COMMANDS = ("aim", "fire", "skill", "bomb")

# Section 9 runtime budget (seconds / bytes). Enforced by callers that measure CPU; the
# engine itself only models the consequences (fault, forfeit).
BUDGET = {
    "init_cpu_s": 2.0,
    "act_cpu_s": 0.2,
    "seat_cpu_s": 10.0,
    "source_bytes": 4194304,
    "heap_bytes": 134217728,
    "stack_bytes": 1048576,
    "action_bytes": 65536,
}
