"""Numbers fixed before the farm run. A probe may pass fewer cycles.

The sbatch calls `train` with these defaults. G1, G2, and G3 are not copied
here: the scorecard reads them from `poker/caiduo_hbc/sealed.py`.
"""

PARADIGM_ID = "cfr-blueprint-v1"
SEED = 20261123
N_SEATS = 6
SB = 50
BB = 100
STACK = 10000

# Request-side menu. Not a histogram of the sealed raises.
ACTIONS = ("fold", "check_call", "half", "pot", "allin")
POT_FRACTIONS = {"half": (1, 2), "pot": (1, 1)}
# After this many bet/raise actions on the current street, half and pot are off.
# All-in stays available when it ships more than the call.
MAX_AGGRESSIONS_PER_STREET = 4

# One cycle is 36 traversals: every (button, traverser) pair once.
# Weight of traversal t is t (Linear MCCFR). The wall clock stops the loop
# in time to distill. Whichever bound hits first is the run.
MAX_CYCLES = 2000
MIN_CYCLES = 1
MCCFR_WALL_SECONDS = 6 * 3600 + 30 * 60
MAX_INFOSETS = 1_500_000

DISTILL_HANDS = 4000
DISTILL_EPOCHS = 5
DISTILL_BATCH = 512
DISTILL_LR = 1e-3
DISTILL_WEIGHT_DECAY = 1e-4
HIDDEN = 64
FEAT_DIM = 119

# Quarter of a 16 GB 4080. The net is small; the cap is so this job does not
# take the card if a later allocation shares it. Hostname is not consulted.
MEMORY_FRACTION = 0.25
FORBIDDEN_GPU = ("tank.v10", "poker/v10/train", "poker.v10")

# Source cap recorded for a shipped act(). 4 MiB.
ACT_SOURCE_MAX_BYTES = 4_194_304
ACT_BUDGET_SECONDS = 0.2

DEFAULT_RUN_DIR = "$HOME/poker-cfr/runs/blueprint-v1"
