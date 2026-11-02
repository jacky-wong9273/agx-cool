"""Is the best3 key a property of the net or of the slot index under Random(777)?

Replays train.py's greedy_selfplay (200 hands, Random(777), six learnable
slots) with the six end-of-run nets permuted across slot indices.

    POKER_V10=/tmp/pv10/poker/v10 python3 slot_luck.py
"""
import itertools
import json
import random
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import offline_rescore as R  # noqa: E402
from actors import LearnableActor, Population  # noqa: E402
from model import PokerNet  # noqa: E402
from tables import play_tables  # noqa: E402

ck = torch.load(R.RUN / "latest.pt", map_location="cpu", weights_only=False)
nets = []
for sd in ck["nets"]:
    w = sd["gru.weight_ih_l0"]
    net = PokerNet(int(w.shape[1]), int(w.shape[0] // 3))
    net.load_state_dict(sd)
    net.eval()
    nets.append(net)


def run777(perm, hands=200):
    pop = Population()
    for slot, net_id in enumerate(perm):
        pop.put("learn", slot, LearnableActor(nets[net_id]))
    r = random.Random(777)
    seatings = []
    for _ in range(hands):
        order = [("learn", i) for i in range(6)]
        r.shuffle(order)
        seatings.append(order)
    deltas = []
    for c in range(0, hands, 16):
        deltas.extend(play_tables(pop, seatings[c:c + 16], r, 1.0, 0.0, True, False)["deltas"])
    tot = np.zeros(6)
    cnt = np.zeros(6)
    for s_, d_ in zip(seatings, deltas):
        for seat, (_k, slot) in enumerate(s_):
            tot[slot] += d_[seat] / 10.0
            cnt[slot] += 1
    return tot / cnt


rng = random.Random(5)
perms = [tuple(range(6))]
allp = list(itertools.permutations(range(6)))
rng.shuffle(allp)
perms += [p for p in allp if p != tuple(range(6))][:59]
by_slot = np.zeros((len(perms), 6))
by_net = np.zeros((len(perms), 6))
for k, p in enumerate(perms):
    s = run777(p)
    by_slot[k] = s
    for slot, net_id in enumerate(p):
        by_net[k, net_id] = s[slot]
res = {
    "perms": len(perms),
    "slot_mean": by_slot.mean(0).tolist(),
    "slot_sd": by_slot.std(0, ddof=1).tolist(),
    "net_mean": by_net.mean(0).tolist(),
    "net_sd": by_net.std(0, ddof=1).tolist(),
    "slot_winner_count": np.bincount(by_slot.argmax(1), minlength=6).tolist(),
    "net_winner_count": np.bincount(by_net.argmax(1), minlength=6).tolist(),
}
(R.Path.cwd() / "slot_luck.json").write_text(json.dumps(res, indent=1))
for k, v in res.items():
    print(k, np.round(v, 1) if isinstance(v, list) else v)
