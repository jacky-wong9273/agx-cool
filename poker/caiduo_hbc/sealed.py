"""Locks copied from the sealed paradigm JSON.

`protocol.load_protocol` refuses to run if the JSON hash or these fields move.
The JSON is the protocol. A mismatch aborts; it does not retune the fit.
"""

from __future__ import annotations

# The job list, split, and bars stay in the v1 file. v2 is the finished
# log1p run and is not the trainer this process loads. This trainer is v3:
# the same net and the same gates, with a big-blind offset size head whose
# loss does not enter the trunk.
LINE_V1_ID = "caiduo-hbc-line-v1"
LINE_V2_ID = "caiduo-hbc-line-v2"
PARADIGM_ID = "caiduo-hbc-line-v3"
PROTOCOL_SHA256 = "1c22184fadb49eedf06930a9300d7e2a03d026ea49da6e80cac4260094eb8f70"
V2_PROTOCOL_SHA256 = "ad481220c3a837d7d94cb575534f07d5777ca9fd5ba3d172ee22ee67eb8f88e3"
V3_PROTOCOL_SHA256 = "fab0a3f77585b5220493fdb7cac05dd5390414d585511b9ab196240c20b71d4f"
DEFAULT_RUN_DIR = "$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad"
REFUSED_RUN_DIR_NAMES = ("first-fit", "size-bb-v2")
SIZE_LOSS_NAME = "mean_abs_bb_offset"

SEED = 20261114
LR_EPOCH_1 = 3e-4
LR_EPOCH_40 = 3e-5
MAX_EPOCHS = 40
BATCH_DECISIONS = 256
STEPS_PER_EPOCH = 54
MAX_TRAIN_STEPS = 2160
GRAD_CLIP = 1.0
BETAS = (0.9, 0.999)
WEIGHT_DECAY = 0.01
DROPOUT = 0.1
MEMORY_FRACTION = 0.25
WALL_SECONDS = 30 * 60
PATIENCE_EPOCHS = 5
MIN_ABSOLUTE_IMPROVEMENT = 0.005
PARAM_MIN = 70000
PARAM_MAX = 90000
PARAM_COUNT_WITHOUT_RECENT = 77415
MASKED_LOGIT = -1_000_000_000.0

TRAIN_JOBS = 29
INNER_JOBS = 8
HOLDOUT_JOBS = 17
TRAIN_ROWS = 13658
INNER_ROWS = 3877
HOLDOUT_ROWS = 7838
ORIGINAL4_ROWS = 1813

G1_EXACT = 0.70
G2_EXACT = 0.70
G2_TYPE = 0.85
G2_POSTFLOP = 0.45
G2_BOTH_RAISE = 0.50
G3_RATE = 0.9
G3_EXPANDED_MIN = 7055
G3_EXPANDED_N = 7838
G3_ORIGINAL_MIN = 1632
G3_ORIGINAL_N = 1813

TYPES = ("fold", "check", "call", "bet", "raise", "allin")
STREETS = ("preflop", "flop", "turn", "river")
POSTFLOP = ("flop", "turn", "river")
POSITIONS = ("BTN", "SB", "BB", "UTG", "HJ", "CO")
STATES = ("in", "folded", "allin")
RECENT_KEYS = frozenset({"seat", "player", "street", "type", "to", "position"})
TOKEN_MAX_LEN = 48
STATIC_WIDTH = 211
TRUNK_IN = 275
GRU_HIDDEN = 64

ORIGINAL4 = (
    "030bee54-25ce-4eaa-82e6-2d1215bccef6",
    "437cfc0a-a1df-48f6-9cac-da5224ce5c9e",
    "63b30272-66da-46fd-986d-25d28f335a97",
    "8008d0e0-739a-4ccd-8225-674d768bdad5",
)

FORBIDDEN_GPU = ("tank.v10", "poker/v10/train", "poker.v10")
API_BASE = "https://agx.cool/api/v1"
KEY_ENV = "agx_cool_api_key"
SCHEMA = "agent-tournament.training-export.v3"
RULES_VERSION = "rsi-poker-4.1"
OBSERVATION_SEMANTICS = "recorded_policy_input"
REPLAY_SCHEMA = "agx.public-replay.v1"

# Inner discovery ids under i % 5 == 0 in job-id order. Locked by the JSON.
INNER_JOBS_IDS = (
    "0a60a789-43ae-47c1-ab4e-820705ab1312",
    "19893030-539e-4465-ad03-6f5b880ab76e",
    "34382b10-80a5-48d0-820d-02f40e56236f",
    "58f84e98-9793-4aad-ac22-54356e888043",
    "76c07dc7-1cf6-4704-8abb-a052082d0ba0",
    "991e36eb-266a-4991-96db-be35a499f400",
    "c79fbea3-a1ff-40f9-989a-480eb60258e1",
    "ea5fd2e0-27d7-4e58-a6a3-2debb14aa267",
)
