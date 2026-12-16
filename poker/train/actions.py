"""Discrete action set and its mapping onto `poker.sim` actions.

Index layout for `n` raise fractions:

- 0: fold
- 1: check or call (whichever the simulator offers)
- 2 .. 2+n-1: bet or raise to `curbet + fraction * (pot + toCall)`, clamped
  into the simulator's `[minRaiseTo, maxRaiseTo)` sized range
- 2+n: all-in

`fraction * (pot + toCall)` is the usual "fraction of the pot after calling"
sizing; with nothing to call it is a plain pot-fraction bet. Everything here is
read from the acting seat's observation only.

Masking removes exact duplicates so probability mass is not split between two
indices that submit the same action:

- a sized raise whose clamped total equals a smaller fraction's total is off
- all-in is off when calling already commits the whole stack

`ban_free_fold` (the cash-rnn paradigm) also masks fold whenever checking is
free (`toCall == 0` and check or call is offered), whatever `legal` lists.
"""

from __future__ import annotations

from typing import Mapping, Sequence

import numpy as np

DEFAULT_RAISE_FRACTIONS = (0.33, 0.5, 0.75, 1.0, 1.5, 2.5)
FOLD = 0
CHECK_CALL = 1
RAISE0 = 2


def num_actions(fractions: Sequence[float]) -> int:
    return 3 + len(fractions)


def allin_index(fractions: Sequence[float]) -> int:
    return 2 + len(fractions)


def action_names(fractions: Sequence[float]) -> list[str]:
    return ["fold", "check_call"] + [f"raise_{fraction:g}" for fraction in fractions] + ["allin"]


def current_bet(obs: Mapping) -> int:
    return max(player["bet"] for player in obs["players"])


def raise_targets(obs: Mapping, fractions: Sequence[float]) -> list[int]:
    """Street totals each sized index would submit, already clamped."""
    curbet = current_bet(obs)
    pot = obs["pot"]
    to_call = obs["toCall"]
    low = obs["minRaiseTo"]
    high = obs["maxRaiseTo"] - 1
    targets = []
    for fraction in fractions:
        total = int(round(curbet + fraction * (pot + to_call)))
        targets.append(min(max(total, low), high))
    return targets


def legal_mask(obs: Mapping, fractions: Sequence[float], ban_free_fold: bool = False) -> np.ndarray:
    legal = obs["legal"]
    mask = np.zeros(num_actions(fractions), dtype=bool)
    mask[FOLD] = "fold" in legal
    mask[CHECK_CALL] = "check" in legal or "call" in legal
    if ban_free_fold and obs["toCall"] == 0 and mask[CHECK_CALL]:
        mask[FOLD] = False
    if obs["canRaise"]:
        seen: set[int] = set()
        for offset, total in enumerate(raise_targets(obs, fractions)):
            if total not in seen:
                mask[RAISE0 + offset] = True
                seen.add(total)
    if "allin" in legal and obs["me"]["stack"] > obs["toCall"]:
        mask[allin_index(fractions)] = True
    if not mask.any():
        raise RuntimeError("no legal discrete action")
    return mask


def decode(index: int, obs: Mapping, fractions: Sequence[float]) -> dict:
    """Simulator action for a discrete index. The index must be legal under `legal_mask`."""
    legal = obs["legal"]
    if index == FOLD:
        return {"type": "fold"}
    if index == CHECK_CALL:
        return {"type": "check" if "check" in legal else "call"}
    if index == allin_index(fractions):
        return {"type": "allin"}
    offset = index - RAISE0
    if not 0 <= offset < len(fractions):
        raise ValueError(f"bad action index {index}")
    kind = "raise" if "raise" in legal else "bet"
    return {"type": kind, "to": raise_targets(obs, fractions)[offset]}
