"""Cash-game multiplayer Hold'em simulator.

Public player API: `CashTable.observation` and `Hand.observation`.
Operator-only API: `operator_record`. This package does not train a policy.
"""

from poker.sim.cards import evaluate
from poker.sim.holdem import (
    BB,
    SB,
    STACK,
    SUPPORTED_SEATS,
    CashTable,
    Hand,
    HandStateError,
    IllegalAction,
)

__all__ = [
    "BB",
    "SB",
    "STACK",
    "SUPPORTED_SEATS",
    "CashTable",
    "Hand",
    "HandStateError",
    "IllegalAction",
    "evaluate",
]
