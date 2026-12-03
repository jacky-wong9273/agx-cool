"""What a fresh critic reads before training, under three initialisations (paradigm section 13 item 4).

Rows: every third critic row of three smoke matches, four seats of a random-initialised actor in
self-play. Critic: the shipped size (32 channels, 4 blocks, 128 hidden). Five torch seeds per
initialisation. U = Phi + v, so |v| is how far a fresh critic starts from the potential.

    PYTHONPATH=. python3 docs/tank/traces/2026-12-03_knobs_selfplay/critic_init.py > docs/tank/traces/2026-12-03_knobs_selfplay/critic_init.json
"""

from __future__ import annotations

import json
import math
import sys
import tempfile

import numpy as np
import torch
from torch import nn

from tank.v10 import ppo, splits
from tank.v10.model import CRITIC_VALUE_STD, Critic
from tank.v10.rollout import Runner, concat
from tank.v10.tests import util

SEEDS = range(5)


def layers(c: Critic):
    return [m for m in c.modules() if isinstance(m, (nn.Conv2d, nn.Linear))]


def shipped(seed: int) -> Critic:
    torch.manual_seed(seed)
    return Critic(21, 32, 4, 128)


def he_normal(seed: int) -> Critic:
    c = shipped(seed)
    torch.manual_seed(seed)
    with torch.no_grad():
        for m in layers(c):
            if m is c.value:
                m.weight.normal_(0.0, CRITIC_VALUE_STD)
            else:
                nn.init.kaiming_normal_(m.weight, nonlinearity="relu")
            m.bias.zero_()
    return c


def before(seed: int) -> Critic:
    """PyTorch's default uniform layers and a zero value head: the critic before this pass."""
    c = shipped(seed)
    torch.manual_seed(seed)
    for m in layers(c):
        m.reset_parameters()
    with torch.no_grad():
        c.value.weight.zero_()
        c.value.bias.zero_()
    return c


def main() -> None:
    tmp = tempfile.TemporaryDirectory()
    w = util.weights_file(tmp.name, 2)
    r = Runner()
    data = []
    for i in range(3):
        data += r.play(splits.seed("smoke", 2100 + i), util.self_play(w, shift=i))["data"]
    r.close()
    d = concat(data)
    idx = np.arange(0, len(d["tick"]), 3)
    x = ppo.to_device(d, ppo.CRITIC_KEYS, idx, torch.device("cpu"))
    out = {"rows": int(len(idx)), "critic": {"channels": 32, "blocks": 4, "hidden": 128}, "seeds": list(SEEDS)}
    for name, make in (("shipped", shipped), ("he_normal", he_normal), ("before", before)):
        per = []
        for s in SEEDS:
            with torch.no_grad():
                v = make(s)(*x)[0].abs()
            per.append({"seed": s, "mean_abs_v": float(v.mean()), "max_abs_v": float(v.max())})
        out[name] = {"per_seed": per,
                     "mean_abs_v_range": [min(p["mean_abs_v"] for p in per), max(p["mean_abs_v"] for p in per)],
                     "max_abs_v": max(p["max_abs_v"] for p in per)}  # fmt: skip
    out["note"] = ("shipped: N(0, 1/(3 fan_in)) weights, value head N(0, %g), zero biases. he_normal: N(0, 2/fan_in), "
                   "same value head. before: torch default uniform, zero value head (v = 0 exactly). Utility lies in [-1, 1]; "
                   "Phi's sd on these rows is %.3f." % (CRITIC_VALUE_STD, float(np.std(d["phi"][idx])) if "phi" in d else math.nan))  # fmt: skip
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
