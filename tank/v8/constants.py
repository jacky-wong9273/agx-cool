"""rsi-tank-3.1 constants used by the v8 simulator.

Tags:
  TRACE  — read from docs/tank traces or the v3 public replay on main.
  LOCK   — AD / Jacky lock in the v8 brief.
  ASSUME — not pinned by an in-repo spec. See docs/tank/v8/README.md.
"""

RULES_VERSION = "rsi-tank-3.1"

# LOCK
LOADOUTS = ("shield", "boost", "pierce", "cloak")
LOADOUT_FALLBACK = "shield"  # platform kit default if o.first omits loadout
MAX_COMMANDS = 16
COMMAND_TYPES = ("go", "turn", "aim", "fire", "skill", "bomb", "wait")

# TRACE roster + job config
MAP_SIZE = 21
MAX_TICKS = 1200
LIVES = 3
MAX_HP = 3
MAX_AMMO = 4
FIRE_CD_MAX = 5
RELOAD_TICKS = 12
SKILL_CD_MAX = 120
TICK_HZ = 10

# LOCK speeds, in cell-sixths per tick so 1/3 and 1/2 are exact.
# 6 sixths = 1 cell. Normal 2/6 = 1/3. Boost 3/6 = 1/2.
CELL_UNITS = 6
SPEED_NORMAL = 2
SPEED_BOOST = 3

# TRACE
SHELL_SPEED_CELLS = 1
SHELL_DAMAGE = 1
MAX_BOUNCES = 2  # ricochet, then blocked tile "bounce_limit"
BRICK_HP = 2
MOUND_HP = 1
SHIELD_TIME = 30  # remain 26 with skillCd 116 ⇒ both counted down 4 from 30 and 120
SHIELD_HP = 2
SHIELD_ABSORB = 1
SPAWN_GUARD_TIME = 20  # first respawn observation showed 19
RESPAWN_DELAY = 30  # replay: dead at tick 130, alive at spawn at tick 160
STAR_PERIOD = 50
SUPPLY_PERIOD = 150
SUPPLY_PHASE = 75  # tick % 150 == 75
REVEAL_TICKS = 5  # grass does not hide a shooter for this long (MODEL.md)
BOMB_FUSE = 20  # end-of-tick fuse field was 19 on the place tick
BOMB_RADIUS = 2
BOMB_DAMAGE = 1

# ASSUME — same family as the measured shield buff
CLOAK_TIME = 30
BOOST_TIME = 30
PIERCE_TIME = 30
BOMB_CD = 40
SHELL_RANGE = 24

# LOCK score used for place, not for the dense window
SCORE_KILL = 3
SCORE_STAR = 2
SCORE_LIFE = 2

# Map
PASSABLE = (".", "g")
SOLID = ("s", "b", "m")  # water is not passable and does not block shells
TILES = (".", "g", "w", "s", "b", "m")

# Spawns are cell centers. Index order matches the v3 replay static map.
SPAWNS = ((2.5, 2.5), (18.5, 2.5), (18.5, 18.5), (2.5, 18.5))
# seat -> spawn index observed in the v3 roster
# seat 0 idx 2, seat 1 idx 3, seat 2 idx 0, seat 3 idx 1

# Star sites: floored center (10, 10) plus axial ring 3. TRACE + MODEL.md.
STAR_CELLS = ((10, 10), (10, 7), (13, 10), (10, 13), (7, 10))

# Reward (Jacky). Dense window does not include lives.
REWARD_WINDOW = 50
TAKEN_OUT_SCALE = 50.0
TAKEN_OUT_C = 2.0
PLACE_DEFAULT = (50.0, 0.0, -40.0, -60.0)  # 1st .. 4th
PLACE_JACKY = (100.0, -20.0, -80.0, -100.0)
# Default-mode shaping on top of the PR #39 lock. See docs/tank/v8/REVIEW_OPUS.md.
IDLE_PENALTY = 0.5  # per 50-tick window alive, unengaged, and with no star, kill, or hit dealt
IDLE_NEAR = 3  # Chebyshev cells to a live star or a living rival that counts as engaged
STAR_DENIED = 0.25  # per star a rival picks up while this seat still has lives

# Feature scales (denominators)
FEAT_KILLS = 10.0
FEAT_STARS = 10.0
FEAT_SCORE = 60.0

# League
N_NETS = 10
N_LOCKED = 4  # one net per loadout, remaining 6 choose freely
N_BOTS = 12  # 10 nets + frozen v5 + frozen v6

# Heads
N_MOVE = 5  # wait, face N, E, S, W
N_AIM = 8
N_FIRE = 2
N_UTIL = 3  # none, skill, bomb
N_LOADOUT = 4

HEAD4 = ((0, -1), (1, 0), (0, 1), (-1, 0))
HEAD8 = (
    (0, -1),
    (1, -1),
    (1, 0),
    (1, 1),
    (0, 1),
    (-1, 1),
    (-1, 0),
    (-1, -1),
)

EVENT_KINDS = (
    "hit_taken",
    "hit_dealt",
    "pickup",
    "died",
    "respawn",
    "kill",
    "rejected",
)

DEFAULT_SEED = 20261015
SCHEMA_VERSION = 1
