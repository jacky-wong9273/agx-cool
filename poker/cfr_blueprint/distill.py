"""Play the average blueprint and fit the small net to that distribution.

The sealed traces are not in this set. Opponent and hero both follow the
average strategy, which is the blueprint, not a clone target.
"""

from __future__ import annotations

import numpy as np

from poker.cfr_blueprint.abstraction import engine_action, legal_names
from poker.cfr_blueprint.buckets import infoset_key
from poker.cfr_blueprint.features import featurize
from poker.cfr_blueprint.locked import ACTIONS, N_SEATS
from poker.cfr_blueprint.mccfr import Blueprint, _sample


def collect(engine, blueprint: Blueprint, hands: int, rng) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    features = []
    target = []
    legal = []
    for hand_index in range(hands):
        button = hand_index % N_SEATS
        deck = engine.new_deck(rng)
        hand = engine.Hand(N_SEATS, button, rng, deck=deck)
        history: tuple[str, ...] = ()
        while True:
            node = hand.decision()
            if node is None:
                break
            _seat, view, _mask = node
            names = legal_names(view)
            if not names:
                raise RuntimeError("abstract menu is empty during distillation")
            key = infoset_key(engine, view, history)
            probs = blueprint.average(key, names)
            row_y = np.zeros(len(ACTIONS), dtype=np.float64)
            row_m = np.zeros(len(ACTIONS), dtype=np.float64)
            for name in names:
                row_y[ACTIONS.index(name)] = probs[name]
                row_m[ACTIONS.index(name)] = 1.0
            features.append(featurize(engine, view))
            target.append(row_y)
            legal.append(row_m)
            choice = _sample(probs, rng)
            hand.apply(engine_action(choice, view, engine))
            history = history + (choice,)
    if not features:
        raise RuntimeError("distillation collected no decisions")
    return (
        np.asarray(features, dtype=np.float64),
        np.asarray(target, dtype=np.float64),
        np.asarray(legal, dtype=np.float64),
    )
