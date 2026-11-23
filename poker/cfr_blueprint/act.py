"""Greedy act(view) over the abstract menu. No search. No carried state."""

from __future__ import annotations

import numpy as np

from poker.cfr_blueprint.abstraction import decode_request, legal_names, passive_request, request_is_legal
from poker.cfr_blueprint.features import featurize
from poker.cfr_blueprint.net import forward, greedy_index


def act(engine, weights: dict, view: dict) -> tuple[dict, bool]:
    names = legal_names(view)
    if not names:
        action = passive_request(view)
        return action, request_is_legal(action, view)
    features = np.asarray(featurize(engine, view), dtype=np.float64)
    logits = forward(weights, features)
    if not np.all(np.isfinite(logits)):
        action = passive_request(view)
        return action, request_is_legal(action, view)
    name = greedy_index(logits, names)
    action = decode_request(name, view)
    return action, request_is_legal(action, view)
