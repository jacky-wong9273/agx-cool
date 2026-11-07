"""rsi-tank-3.1 constants used by the v8 simulator.

Tags:
  TRACE  — read from docs/tank traces or the v3 public replay on main.
  LOCK   — AD / Jacky lock in the v8 brief.
  DOCS   — the rsi-tank-3.1 rules page (agx.cool/docs/tank). See docs/tank/v8/TRAINING.md.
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
# DOCS: diagonal shells bounce off steel at most twice. TRACE: the replays of
# jobs 58ceb87b and ee749840 end the third steel contact as blocked "bounce_limit".
MAX_BOUNCES = 2
# DOCS and TRACE (replay ee749840): 2 to a tank, and the one break-through
# destroys the block. Platform shell rules only.
PIERCE_DAMAGE = 2
# DOCS "brick (2 durability), earth mound (1 durability)". TRACE: 32 replays,
# every brick fell on its second hit and every mound on its first.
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
# DOCS "dealing 2 damage (including to yourself)". TRACE: 115 explosions,
# every bomb hit was 2, six of them on the bomb's owner.
BOMB_DAMAGE = 2
BOMB_DAMAGE_V82 = 1
BOMB_CD = 40  # DOCS; TRACE: 41 ticks from an explosion to the next placement at the soonest

# Durations count the tick the skill runs, like SHIELD_TIME. DOCS 40 / 40 / 60.
# TRACE: boosted go starts end 40 ticks after the skill; 52 of 52 next shots
# within 59 ticks of pierce were pierce. Cloak 39–41 all fit the vision check.
CLOAK_TIME = 40
BOOST_TIME = 40
PIERCE_TIME = 60
# v8.2 engine values, kept so --engine v8.2 replays v8.3.
CLOAK_TIME_V82 = 30
BOOST_TIME_V82 = 30
PIERCE_TIME_V82 = 30
# DOCS cooldowns. TRACE: the smallest gap between two uses of one skill by
# one seat over 32 replays is exactly these (shield 365 gaps, boost 87,
# pierce 42, cloak 33, repair 6).
SKILL_CD = {"shield": 120, "boost": 100, "pierce": 110, "cloak": 140, "repair": 150}
REPAIR_HP = 1

# TRACE (replays + training.jsonl pairs). Platform engine only.
VISION_RANGE = 8  # DOCS "within 8 cells"; Euclidean between cells, 11,830 of 11,830 rival sightings
MIN_ACT_GAP = 2  # DOCS "at least 2 ticks apart"; 4,853 of 4,853 call ticks
# v8.2 shell rules only. TRACE: platform shells have no range. In the replays
# of jobs 58ceb87b and ee749840, four shells flew 25 to 32 cells and every
# shell ended on a tile, a tank, a rival shell, or the bounce cap.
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
# v8.4 (``--wasted-shot``): per shell that ends without touching a rival tank
# or cancelling a rival shell. A fortieth of a star. v8.8 keeps this for a
# miss that is not steel or the border; those pay USELESS_WALL_FIRE instead.
WASTED_SHOT = 0.05

# LOCK — AD hard-block. v8.8 shaping charges. They are not command-line
# flags. ``--curriculum v88`` (the ``--full`` default) uses them as written.
# ``--curriculum v87`` / ``stages`` and ``v86`` keep the v8.5 idle penalty
# and one wasted-shot charge for every miss.
# A full idle window with a live star, while the seat is not standing on
# that star and did not walk closer to it, costs IDLE_STAR_PRESENT. Grass
# with no live star costs IDLE_NO_STAR (0): idling there is fine.
IDLE_STAR_PRESENT = -1.0
IDLE_NO_STAR = 0.0
# A shell that dies on steel or the border. Replaces WASTED_SHOT for that
# shell. A brick or mound that absorbs the shell stays an ordinary miss.
USELESS_WALL_FIRE = -0.15
# A go the executor rejects as blocked_terrain.
USELESS_MOVE_WALL = -0.10
# A bomb whose blast damages the owner and no rival.
USELESS_SELF_BOMB = -0.5
# One payment per skill cast. Success if the cast matters inside
# ABILITY_HORIZON ticks, otherwise the waste charge at the horizon.
ABILITY_SUCCESS = 2.0
ABILITY_WASTE = -3.0
ABILITY_HORIZON = 40
# Place table is +9 / +3 / −3 / −9. The span is 18. One step is 6.
# A typical shaping pile (see reward.shaping_budget_typical) is −5.5,
# under one place step, so the place table stays dominant.
PLACE_STEP = 6.0
PLACE_SPAN = 18.0

# v8.3 rank reward (``--reward rank``). Every term is in official points.
# A death costs its life (SCORE_LIFE) plus what a live seat earns in the
# time this seat is out of play, at FORFEIT_RATE points per 50-tick window.
# Platform traces (OVERNIGHT_2026-10-15): winners earn 1.26 points of stars
# and kills per window, the mean seat 0.6. See docs/tank/v8/TRAINING.md.
FORFEIT_RATE = 1.0
FORFEIT_RATE_MIN = 0.5
FORFEIT_RATE_MAX = 2.0
FORFEIT_EMA = 0.05  # per full round, after the bridge
# A non-final death: the 30-tick respawn plus 16 cells at 3 ticks a cell from
# a corner spawn back to (10, 10). The final death forfeits every tick left.
FORFEIT_RESPAWN_TICKS = 78
# Linear and zero-sum, like the platform's (3 - rank) / 3. One step is three stars.
PLACE_RANK = (9.0, 3.0, -3.0, -9.0)
# Full rounds that anneal the warm star coefficient, wave size, breadcrumb,
# net bomb mask, and teacher-table seating into the full-phase values.
BRIDGE_ROUNDS = 200
# Critic targets are return / scale. The 0.01 value head starts at about
# 0.04 output std, which is noise unless the targets are of order 1. v8.2
# returns are about five times larger than rank returns, hence two scales.
VALUE_SCALE = 50.0
VALUE_SCALE_RANK = 10.0

# Feature scales (denominators)
FEAT_KILLS = 10.0
FEAT_STARS = 10.0
FEAT_SCORE = 60.0

# League (v8.6). Twelve locked nets, three of each loadout. Seat i plays
# LOADOUTS[i % 4], so the copies are:
#   shield  0, 4, 8
#   boost   1, 5, 9
#   pierce  2, 6, 10
#   cloak   3, 7, 11
# A training table takes one copy of each. The free loadout head is not
# used: under v8.5 it collapsed onto shield.
# Teachers are not training seats. Their ids sit above the nets. v8.5
# seated them at 8–11; those ids are nets here. ``--league v85`` restores
# that roster (see V85_* below). Repair is a platform skill (SKILL_CD)
# and is not a fifth training seat: the loadout head is these four strings.
N_NETS = 12
N_LOCKED = 12
N_FREE = 0
N_BOTS = 12
SKILL_COPIES = 3
SEAT_SKILLS = tuple(LOADOUTS[i % len(LOADOUTS)] for i in range(N_NETS))
BOT_EDGE = 12
BOT_HUNTER = 13
BOT_V5 = 14
BOT_V6 = 15

# v8.5 roster, ``--league v85``. Eight nets: 0–3 locked one of each
# loadout, 4–7 free. Teachers sit at 8–11 inside the 12-seat shuffle.
V85_N_NETS = 8
V85_N_LOCKED = 4
V85_N_FREE = 4
V85_N_BOTS = 12
V85_SKILLS = ("shield", "boost", "pierce", "cloak", None, None, None, None)
V85_EDGE = 8
V85_HUNTER = 9
V85_V5 = 10
V85_V6 = 11

# v8.4 trunk (fc1, fc2): 128 channels read the 348 features, then 128.
# v8.3 was 256, 256 (161,047 parameters); this is 64,151. 160,128 is
# 79,415, the "about 80k" half. See "v8.4 size cut" in docs/tank/v8/TRAINING.md.
HIDDEN = (128, 128)

# DOCS compute budget per seat.
SOURCE_BYTES = 4 * 2**20  # kit included
INIT_MS = 2000.0
ACT_MS = 200.0  # per act callback
SEAT_CPU_S = 10.0  # whole match, initialization included
HEAP_BYTES = 128 * 2**20
LOAD_FACTOR = 1.5  # "CPU time under load ... may be about 1.5 times"
MAX_ACTS = MAX_TICKS // 2  # act is called at least 2 ticks apart
# TRACE: job records name the runner rsi-quickjs-2. Tip 2e509701829d ran out
# of seat CPU after 171 and 142 calls (jobs 58ceb87b, ee749840). The same calls
# cost about 3.75 s and 3.15 s on the quickjs 1.19.4 pip package here, so the
# platform charged about 2.65x and 3.2x that (python3 -m tank.scripted.engine.budget
# --calibrate). The larger is the projection factor.
PLATFORM_QUICKJS_FACTOR = 3.2

# v8.2 budget, still the length of --full. v8.7 spends all of these rounds
# on the three stages (1000 + 5000 + 4000). v8.6 (--curriculum v86) plays
# 50 star-curriculum rounds and then this many full rounds.
FULL_ROUNDS = 10_000
STAR_WARMUP_ROUNDS = 50
# Dense star coefficient. The full run keeps +2. The curriculum uses +8 so
# one star is a louder training signal than one kill (+3) without reaching
# a place step (20).
STAR_COEF = 2.0
STAR_WARMUP_COEF = 8.0
STARS_PER_WAVE = 1
STAR_WARMUP_PER_WAVE = 5  # every traced star site, not one pickup a farmer can take
# Curriculum dense breadcrumb, per cell closed toward the target: v8.5
# walks the shortest open path to the nearest live star (``--breadcrumb
# star``), v8.4 the Manhattan cells to (10, 10). See TRAINING.md.
# 16 cells from a corner spawn is +8, the same as one heavy star, and a
# trip back out cancels it.
STAR_WARMUP_CENTER = 0.5
# v8.5 (``--breadcrumb-full``): the star-path breadcrumb kept after the
# bridge, per cell (v8.4 annealed it to 0). A 16-cell walk is +1.6, under
# one star, and a potential pays nothing for pacing.
BREADCRUMB_FULL = 0.1
# Star-path distance cap. A cell with no open path to any target counts
# this far, so a broken wall that opens one pays at most the cap.
PATH_FAR = 2 * MAP_SIZE

# v8.7 staged star curriculum over the 10000 full rounds. There is no
# separate 50-round warm phase and no 200-round bridge. Stage B keeps the
# center and the two sites three cells north and south of it. On the 32
# platform maps, both orientations, every star site is reachable from every
# spawn (256 pairs); east and west are the same distances, and the x=10
# column is the documented three. See docs/tank/v8/TRAINING.md.
STAGE_ROUNDS = (1000, 5000, 4000)
STAGE_WAVES = (5, 3, 1)
STAGE_REWARM_FRAC = (1.0, 0.5, 0.25)
STAGE_REWARM_ROUNDS = 50
STAGE_B_SITES = ((10, 10), (10, 7), (10, 13))

# LOCK — AD hard-block. v8.8 lengths. ``--full`` is this plan: 50000 rounds.
# Warm is the first 2000 (stars 5, 4, 3, 2, dropping one every 500). Real
# is the next 38000, platform one-star, from round 2001. Late is the last
# 10000, from round 40001. Learning rate re-warms at each warm boundary
# and every 5000 rounds after that. Weights and Adam moments are not reset.
# The tip is chosen only from late-block held checks.
V88_ROUNDS = 50_000
V88_WARM_ROUNDS = 2_000
V88_WARM_STEP = 500
V88_WARM_WAVES = (5, 4, 3, 2)
V88_REAL_ROUNDS = 38_000
V88_LATE_ROUNDS = 10_000
V88_REAL_START = V88_WARM_ROUNDS + 1  # 2001
V88_LATE_START = V88_WARM_ROUNDS + V88_REAL_ROUNDS + 1  # 40001
V88_REWARM_EVERY = 5_000
V88_EVAL_REAL = 500
V88_EVAL_LATE = 200
V88_N_EARLY = 4
V88_N_LATE = 8
# Teacher ids sit above the eight late nets. edge.js is the edge clearer.
# hunter.js is the kill-focus bot. v5 and v6 stay the star farmers.
V88_EDGE = 8
V88_HUNTER = 9
V88_V5 = 10
V88_V6 = 11
V88_SKILLS = ("shield", "boost", "pierce", "cloak")

# LOCK — AD hard-block. v8.9 lengths. ``--full`` is this plan: 50000 rounds
# and no warm block. Rounds 1–40000 are the platform's one star, four nets,
# one match. The learning rate re-warms every 5000 rounds. Weights and Adam
# moments are not reset. Rounds 40001–50000 true-copy 4→8, seat the same
# teachers as v8.8, and play three matches a round. Held checks are every
# 500 rounds in the first 40000 (observe only) and every 200 in the last
# 10000 (the only block that can tip).
V89_ROUNDS = 50_000
V89_EARLY_ROUNDS = 40_000
V89_LATE_ROUNDS = 10_000
V89_LATE_START = V89_EARLY_ROUNDS + 1  # 40001
V89_REWARM_EVERY = 5_000
V89_EVAL_EARLY = 500
V89_EVAL_LATE = 200
V89_N_EARLY = 4
V89_N_LATE = 8
V89_SKILLS = V88_SKILLS

# LOCK — AD hard-block. v8.9 reward magnitudes. Not command-line flags.
# Dense points-rank, every 50 ticks, on official score. Ties share.
# Booked once, on the move trunk. Not copied onto shoot or ability.
V89_RANK_TABLE = (0.15, 0.05, 0.0, 0.0)
# Once per full 50-tick wave with no rival hit, no star, and no repair kit.
# Move trunk only, same as the points-rank.
V89_WAVE = -0.5
# Consecutive ticks with skillCd == 0 and the effect down: −0.1 · exp(t/80).
# t is the streak length and starts at 1. A cast resets it.
V89_ABILITY_IDLE_COEF = -0.1
V89_ABILITY_IDLE_TAU = 80.0
# Extra, on every net, while that seat's ability effect is up.
V89_ACTIVE_STAR = 2.0
V89_ACTIVE_HIT = 0.5
V89_ACTIVE_KILL = 3.0
# Move net only.
V89_MOVE_STAR = 2.0
# Life 1, life 2, and the eliminating death. Flat. No (1200 − t) / 50 curve.
V89_LIFE_LOSS = -2.0
# LOCK (soft). Path-distance shaping on the move trunk. Not command-line flags.
# α per cell the true open-tile walk shortens. β per cell it lengthens,
# then multiplied by ``path_farther_scale`` (0 in the near-middle box, 1
# at the map edge). α is not scaled. The never-mid wave tax is gone.
# |sum| of this term over one 50-tick wave. α × PATH_FAR = 0.05 × 42 = 2.1
# would match a star; the cap stays under +2 star / −2 life.
V89_PATH_CLOSER = 0.05
V89_PATH_FARTHER = 0.02
V89_PATH_WAVE_CAP = 1.0
# Near-middle window for β only. Map mid is cell (PATH_MID_CELL, PATH_MID_CELL)
# which is (10, 10) on the 21-map. β scale is 0 when Chebyshev distance to
# that cell is <= PATH_MID_HALF: the centered box [5, 15] × [5, 15], 11×11.
# A 10×10 box cannot sit on one cell; this is the ~10×10 window. Outside,
# the scale rises linearly with that same distance and is 1 at Chebyshev
# PATH_EDGE_CHEBYSHEV (the map border, cell 0 or 20). The two 10s are
# different jobs: the mid coordinate, and the border radius.
PATH_MID_CELL = MAP_SIZE // 2
PATH_MID_HALF = 5
PATH_EDGE_CHEBYSHEV = MAP_SIZE // 2
V89_UNSEEN_ENTER = 1.0
V89_UNSEEN_CANCEL = -1.0  # cancels the +1 when unseen never converts
V89_REPAIR_BASE = 2.5  # +(2.5 − hp_before), MAX_HP is 3
# Shoot net only.
V89_SHOOT_KILL = 3.0
V89_SHOOT_HIT = 1.0
V89_SHOOT_BREAK = 0.05  # a brick or mound that reaches 0; kept small so it cannot farm past a star
V89_RICOCHET = -3.0
# Trunk widths that land near 60% / 30% / 10% of ~64k. See model.split_param_counts.
V89_MOVE_HIDDEN = (87, 84)
V89_SHOOT_HIDDEN = (47, 45)
V89_ABILITY_HIDDEN = (17, 19)

# LOCK — AD hard-block. v8.10 lengths. ``--full`` is this plan: 80000 rounds.
# Warm is the first 10000. It still plays the platform's one star (not a
# multi-star populate). Nets-only is the next 60000, four nets, one match,
# path at the v8.9 dial. Late is the last 10000, from round 70001. The late
# pool is v5, v6, and the four nets. Edge-cleaner and kill-focus are not in
# it. Each late round seats 4 of those 6, one match. The tip is still only
# the late block.
V810_ROUNDS = 80_000
V810_WARM_ROUNDS = 10_000
V810_NETS_ROUNDS = 60_000
V810_LATE_ROUNDS = 10_000
V810_NETS_START = V810_WARM_ROUNDS + 1  # 10001
V810_LATE_START = V810_WARM_ROUNDS + V810_NETS_ROUNDS + 1  # 70001
V810_REWARM_EVERY = 5_000
V810_EVAL_NETS = 500
V810_EVAL_LATE = 200
V810_N_NETS = 4
# Teacher ids sit just above the four nets. There is no edge slot and no
# kill-focus slot. v5 and v6 are the only farmers.
V810_V5 = 4
V810_V6 = 5
V810_POOL = (0, 1, 2, 3, V810_V5, V810_V6)
# Warm learning rate. Separate from ``--lr`` (the train+real peak, 1e-3).
# The floor is 10× under the peak, the same ratio as 1e-3 to 1e-4.
# Re-warm every 5000 warm rounds. Train+real (nets-only then late) does
# not inherit this peak or this floor.
V810_WARM_LR = 5e-3
V810_WARM_LR_END = 5e-4
# Warm path dial. Round 1 is this pair. It anneals linearly to
# ``V89_PATH_CLOSER`` / ``V89_PATH_FARTHER`` by the last warm round, and
# stays there. Four times the v8.9 step: five cells of closing fill the
# ±1 wave cap (0.20 × 5 = 1), so the opening of a walk is louder than
# 0.05 × 16 ≈ 0.80. β stays at the same ratio (0.08 / 0.20 = 0.02 / 0.05).
# The wave cap is NOT raised. ±1.5 was rejected: one wave of path must
# stay under the flat −2 life. The mid-zero scale and that ±1 cap sit on
# top of these annealed knobs. α is not scaled by the mid window.
V810_PATH_CLOSER_WARM = 0.20
V810_PATH_FARTHER_WARM = 0.08

# LOCK — AD hard-block. v8.11 reward sheet (Jacky GO 2026-10-23). Not flags.
# Trunk-isolated. No dense points-rank. No copy of one term onto every trunk.
# The v8.10 schedule (10k/60k/10k, late tip only) stays. The path dial does not:
# flat α/β, delta only, no mid-zero scale, no wave cap.
# Life is stepped and sums to −2: the first life lost (lives_left 2) is −0.25,
# the second (lives_left 1) is −0.75, the third (lives_left 0) is −1.
V811_LIFE_1 = -0.25
V811_LIFE_2 = -0.75
V811_LIFE_3 = -1.0
V811_INVALID_MOVE = -0.5
V811_MOVE_STAR = 2.0
V811_REPAIR_BASE = V89_REPAIR_BASE  # +(2.5 − hp_before); ability-forced repair is not a kit
V811_TICK_IDLE = -0.05
V811_GRASS_BASE = 0.5  # +0.5 − 0.5·exp(t/50) on grass; replaces the −0.05 tick
V811_IDLE_TAU = 50.0
V811_WAVE = -1.0  # full 50-tick wave, alive, no kill and no star and no kit
V811_PATH_CLOSER = 0.04
V811_PATH_FARTHER = 0.06
# Ability trunk only. −0.2·exp(t/50), t starts at 1. Not copied onto move or shoot.
V811_ABILITY_IDLE_COEF = -0.2
V811_ABILITY_IDLE_TAU = 50.0
# −2 once, on the cast tick that turns the effect on. +2/star and +3/kill on
# the tick they happen while that effect is still up. Not per tick of the
# duration: a 30-tick shield would otherwise be −60 and could not pay for itself.
V811_ACTIVE_BASE = -2.0
V811_ACTIVE_STAR = 2.0
V811_ACTIVE_KILL = 3.0
# Move's half of the active additives, same tick, effect up. Not half of −2.
# The move trunk still books its own +2 star. Shoot still books its own +3 kill.
V811_MOVE_STAR_SHARE = 1.0
V811_MOVE_KILL_SHARE = 1.5
V811_SHOOT_KILL = 3.0
V811_SHOOT_BREAK = 0.05
V811_SHOOT_HIT = 0.0  # no rival-hit chip
V811_RICOCHET = -3.0  # own bounced shell only
# Shared encoder, then three trunks. Move and shoot read one extra number
# (ability-on) after the encoder, not a cast logit. Widths are the encoder,
# then move, shoot, ability. See model.parallel_param_counts.
V811_ENC_HIDDEN = (96, 64)
V811_MOVE_HIDDEN = (72, 64)
V811_SHOOT_HIDDEN = (48, 40)
V811_ABILITY_HIDDEN = (24, 20)
# Same lengths and the same late tip gate as v8.10. Path is not annealed.
V811_ROUNDS = V810_ROUNDS
V811_WARM_ROUNDS = V810_WARM_ROUNDS
V811_NETS_ROUNDS = V810_NETS_ROUNDS
V811_LATE_ROUNDS = V810_LATE_ROUNDS
V811_NETS_START = V810_NETS_START
V811_LATE_START = V810_LATE_START
V811_REWARM_EVERY = V810_REWARM_EVERY
V811_EVAL_NETS = V810_EVAL_NETS
V811_EVAL_LATE = V810_EVAL_LATE

# LOCK — AD hard-block. v8.12 dial (Jacky GO 2026-10-26). v8.11 constants stay
# so ``--curriculum v811`` is the previous sheet. Not flags.
# Break is +0.01, and an extra −0.02 on that break when a living enemy is in
# sight (Chebyshev ≤ 3, or a clear same-row / same-column line). Net −0.01
# with someone in sight, +0.01 with nobody.
V812_SHOOT_BREAK = 0.01
V812_BREAK_SIGHT = -0.02
V812_SIGHT_CHEB = 3
# Star scale. Kill additives stay the v8.11 numbers (+3 active, +1.5 move share).
V812_MOVE_STAR = 6.0
V812_ACTIVE_STAR = 6.0
V812_MOVE_STAR_SHARE = 3.0
V812_ACTIVE_KILL = V811_ACTIVE_KILL
V812_MOVE_KILL_SHARE = V811_MOVE_KILL_SHARE
V812_SHOOT_KILL = V811_SHOOT_KILL
V812_ACTIVE_BASE = V811_ACTIVE_BASE
# Dynamic path. d is the open-tile length AFTER the step. u = clip(d / d_max, 0, 1).
# α = α0 · exp(γ · (1 − u)), β = β0 · exp(γ · u). No mid-zero, no wave cap.
# There is no named map-path diameter. The 21-map corner-to-corner Manhattan
# span is 40, which is the locked fallback. PATH_FAR (42) is the unreachable
# sentinel, not this bound.
V812_PATH_ALPHA0 = 0.04
V812_PATH_BETA0 = 0.06
V812_PATH_GAMMA = 1.0
V812_PATH_D_MAX = 40
# Path-warm elevates α0 and β0 only, four times the locked pair (the same
# multiple v8.10 used on its flat dial). They anneal to α0/β0 across the
# 4000 warm rounds. γ and d_max do not move. The exp formula stays.
V812_PATH_ALPHA0_WARM = 0.16
V812_PATH_BETA0_WARM = 0.24
# 4000 path-warm, 28000 nets-only, 8000 teachers. LR re-warm every 4000.
# Weights and Adam moments are not reset.
V812_ROUNDS = 40_000
V812_WARM_ROUNDS = 4_000
V812_NETS_ROUNDS = 28_000
V812_LATE_ROUNDS = 8_000
V812_NETS_START = V812_WARM_ROUNDS + 1  # 4001
V812_LATE_START = V812_WARM_ROUNDS + V812_NETS_ROUNDS + 1  # 32001
V812_REWARM_EVERY = 4_000
V812_EVAL_NETS = V810_EVAL_NETS
V812_EVAL_LATE = V810_EVAL_LATE

# v8.12a (Jacky GO 2026-11-01, Amendment A of INTENT_v8_12). ``--curriculum
# v812a``. The v812 constants above stay the locked ablation.
# M1/M2: per-tick floors on the two exp terms. The grass streak first binds
# at t = 35 (50·ln 2 = 34.7) and the ability-idle streak at t = 46
# (50·ln 2.5 = 45.8). At and past the binding tick the floor is returned
# without evaluating exp, so a long streak cannot overflow.
V812A_GRASS_FLOOR = -0.5
V812A_GRASS_BIND = 35
V812A_ABILITY_IDLE_FLOOR = -0.5
V812A_ABILITY_IDLE_BIND = 46
# M3: the path term is Φ(d′) − Φ(d) with Φ(d) = −∫0^d α(x) dx, α the locked
# α0·exp(γ(1 − d/d_max)), continued with slope α0 past d_max. α0 is the block
# knob (warm 0.16 → 0.04). β0 is not read. The idle tick is charged unless d′
# is a new best distance for the current target key.
V812A_DITHER_NEAR = 11  # O1 counter: away-then-back pairs at d ≤ 11
# M5: MAIN v7 (git blob 023fa633, sha256 f3cc65aa…) as a frozen teacher.
V812A_V7 = 6
V812A_POOL = (0, 1, 2, 3, V810_V5, V810_V6, V812A_V7)
V812A_V7_SHA256 = "f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719"
# M7: 20 four-net matches + 80 scripted [net, v7, v5, v6] tables = 40 matches
# per net per reading. The pick is the lowest checkpoint_score + z·SE(place).
V812A_EVAL_ROUNDS = 20
V812A_SCRIPTED_TABLES = 80
V812A_PICK_Z = 1.645
V812A_FRESH_SEED_OFFSET = 900_001
# R1: KL(π_θ ‖ π_BC) per trunk, β annealed linearly to 0 by round 8000.
V812A_BC_KL0 = 0.1
V812A_BC_KL_ROUNDS = 8_000

# Jacky 2026-10-21 standing sample cadence. Not a flat --sample-every 20.
# Rounds 1-1000: at most one sample per 100 rounds (due on multiples of 100,
# including round 1000). After round 1000: one sample per 1000 rounds (due
# on 2000, 3000, ...). --sample-every 0 writes nothing. A positive
# --sample-every N is a flat override and is not the default.
SAMPLE_EARLY_ROUNDS = 1000
SAMPLE_EARLY_EVERY = 100
SAMPLE_LATE_EVERY = 1000

# Heads
N_MOVE = 5  # wait, face N, E, S, W
N_AIM = 8
N_FIRE = 2
N_UTIL = 3  # none, skill, bomb — the v8.8 single trunk
N_BOMB = 2  # v8.9 shoot head: no, bomb
N_CAST = 2  # v8.9 ability head: no, skill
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
