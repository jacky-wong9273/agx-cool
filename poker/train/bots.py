"""Scripted opponents and yardsticks.

Bots decide from the encoder's `aux` row (street, pot, toCall, stack,
raises this street, preflop percentile, postflop equity against random hands)
and the discrete legal mask. They read nothing the learner cannot read.

They are deliberately simple and fixed. They give the league stable styles to
play against early, and give evaluation an external reference whose numbers
mean the same thing at hour 1 and hour 24. Beating them is not a strength
claim.

- random: uniform over legal discrete actions
- station: always check or call
- folder: check when free, otherwise fold (used by the learning smoke test)
- tag: tight-aggressive ranges preflop, equity-threshold value betting postflop
- lag: wider ranges, more bets and bluffs
- nit: shoves a narrow range preflop, otherwise gives up
- maniac: raises or shoves most decisions regardless of cards
"""

from __future__ import annotations

from typing import Callable, Sequence

import numpy as np

from poker.train import actions as act
from poker.train.features import AUX

BOT_NAMES = ("random", "station", "folder", "tag", "lag", "nit", "maniac")


def _legal_raises(legal: np.ndarray, fractions: Sequence[float]) -> list[int]:
    return [act.RAISE0 + k for k in range(len(fractions)) if legal[act.RAISE0 + k]]


def _raise(legal: np.ndarray, fractions: Sequence[float], target: float, shove_ok: bool = True) -> int:
    options = _legal_raises(legal, fractions)
    if options:
        return min(options, key=lambda index: abs(fractions[index - act.RAISE0] - target))
    if shove_ok and legal[act.allin_index(fractions)]:
        return act.allin_index(fractions)
    return act.CHECK_CALL


def _passive(legal: np.ndarray, call: bool) -> int:
    if call or not legal[act.FOLD]:
        return act.CHECK_CALL
    return act.FOLD


def _shove(legal: np.ndarray, fractions: Sequence[float]) -> int:
    index = act.allin_index(fractions)
    if legal[index]:
        return index
    return act.CHECK_CALL


def _pot_odds(aux: np.ndarray) -> float:
    to_call = aux[AUX["to_call"]]
    return float(to_call / max(aux[AUX["pot"]] + to_call, 1.0))


def _ranged(aux, legal, fractions, rng, open_pct, three_pct, call_pct, four_pct, call3_pct, open_size):
    pct = aux[AUX["percentile"]]
    raises = int(aux[AUX["raises_now"]])
    if raises == 0:
        if pct <= open_pct:
            return _raise(legal, fractions, open_size)
        return _passive(legal, call=False)
    if raises == 1:
        if pct <= three_pct:
            return _raise(legal, fractions, 1.0)
        return _passive(legal, call=pct <= call_pct)
    if pct <= four_pct:
        return _shove(legal, fractions)
    return _passive(legal, call=pct <= call3_pct)


def _postflop(aux, legal, fractions, rng, value_eq, bet_eq, bluff, call_margin, size):
    eqn = float(aux[AUX["eqn"]])
    free = aux[AUX["to_call"]] == 0
    if eqn >= value_eq:
        return _raise(legal, fractions, size)
    if free:
        if eqn >= bet_eq or rng.random() < bluff:
            return _raise(legal, fractions, 0.5, shove_ok=False)
        return act.CHECK_CALL
    return _passive(legal, call=eqn >= _pot_odds(aux) + call_margin)


def bot_random(aux, legal, fractions, rng):
    return int(rng.choice(np.flatnonzero(legal)))


def bot_station(aux, legal, fractions, rng):
    return act.CHECK_CALL


def bot_folder(aux, legal, fractions, rng):
    return _passive(legal, call=False)


def bot_tag(aux, legal, fractions, rng):
    if aux[AUX["street"]] == 0:
        return _ranged(aux, legal, fractions, rng, 0.18, 0.05, 0.12, 0.025, 0.05, 0.75)
    return _postflop(aux, legal, fractions, rng, value_eq=0.75, bet_eq=0.55, bluff=0.1, call_margin=0.08, size=0.75)


def bot_lag(aux, legal, fractions, rng):
    if aux[AUX["street"]] == 0:
        return _ranged(aux, legal, fractions, rng, 0.35, 0.12, 0.25, 0.05, 0.12, 0.75)
    return _postflop(aux, legal, fractions, rng, value_eq=0.62, bet_eq=0.45, bluff=0.35, call_margin=0.02, size=1.0)


def bot_nit(aux, legal, fractions, rng):
    if aux[AUX["street"]] == 0:
        if aux[AUX["percentile"]] <= 0.06:
            return _shove(legal, fractions)
        return _passive(legal, call=False)
    return _passive(legal, call=aux[AUX["eqn"]] >= 0.5)


def bot_maniac(aux, legal, fractions, rng):
    roll = rng.random()
    if roll < 0.15:
        return _shove(legal, fractions)
    if roll < 0.65:
        return _raise(legal, fractions, 1.0)
    return act.CHECK_CALL


BOTS: dict[str, Callable] = {
    "random": bot_random,
    "station": bot_station,
    "folder": bot_folder,
    "tag": bot_tag,
    "lag": bot_lag,
    "nit": bot_nit,
    "maniac": bot_maniac,
}


def choose(name: str, aux: np.ndarray, legal: np.ndarray, fractions: Sequence[float], rng: np.random.Generator) -> int:
    index = int(BOTS[name](aux, legal, fractions, rng))
    if not legal[index]:
        index = act.CHECK_CALL
    return index
