"""Offline duplicate re-score of poker-v10 snapshots. Evidence only; not a tip.

Each deal is replayed 6 times with the candidate rotated through every seat
(same deck, same button, same opponent order). Every actor here is greedy and
deterministic, so the only thing that changes between candidates is the
candidate. Platform mbb/hand = chip delta * 10 (BB = 100).

Setup (read-only):
    git archive origin/train/poker-v10 poker/v10 | tar -x -C /tmp/pv10
    POKER_V10=/tmp/pv10/poker/v10 python3 offline_rescore.py 3000 "" out.json
Arguments: deals per panel, comma list of candidate-name substrings ("" = all), output JSON.
"""
import json
import math
import os
import random
import sys
import time
from pathlib import Path

V10 = Path(os.environ.get("POKER_V10", "/tmp/pv10/poker/v10"))
sys.path.insert(0, str(V10))

import numpy as np  # noqa: E402
import torch  # noqa: E402

torch.set_num_threads(1)

import bootstrap  # noqa: F401,E402
from actors import (  # noqa: E402
    FrozenContinuousActor,
    FrozenDiscreteActor,
    Population,
    RuleActor,
    load_continuous,
    load_discrete,
)
from escalators import ACT_FNS, ESCALATOR_IDS  # noqa: E402
from model import PokerNet  # noqa: E402
from tables import play_tables  # noqa: E402

RUN = V10 / "runs/full_4080_v10_rnnfold"


class FixedRng:
    """Feeds play_tables a predetermined (button, deck bits) per table."""

    def __init__(self, pairs):
        self.seq = []
        for b, bits in pairs:
            self.seq.append(("r", b))
            self.seq.append(("g", bits))
        self.i = 0

    def randrange(self, n):
        kind, v = self.seq[self.i]
        assert kind == "r"
        self.i += 1
        return v % n

    def getrandbits(self, k):
        kind, v = self.seq[self.i]
        assert kind == "g"
        self.i += 1
        return v


def build_pop():
    pop = Population()
    pop.put("frozen", "h1v7", RuleActor("h1v7"))
    for fid in ESCALATOR_IDS:
        pop.put("frozen", fid, RuleActor(fid, ACT_FNS[fid]))
    net, _ = load_continuous(V10 / "frozen/net1_h1440000_mbb+40.pt")
    pop.put("frozen", "v8", FrozenContinuousActor(net, "v8"))
    net, _ = load_discrete(V10 / "frozen/net4_h14000_mbb+232.pt")
    pop.put("frozen", "discrete_v1", FrozenDiscreteActor(net, "discrete_v1"))
    return pop


def candidates():
    out = []
    for p in sorted((RUN / "snapshots").glob("*.pt")):
        out.append((p.stem, ("pt", p)))
    ck = torch.load(RUN / "latest.pt", map_location="cpu", weights_only=False)
    for i, sd in enumerate(ck["nets"]):
        out.append((f"latest_net{i}_h20000000", ("sd", sd)))
    out.append(("gaussian_init_net0", ("pt", RUN / "gaussian_net0.pt")))
    return out


def load_cand(spec):
    kind, obj = spec
    if kind == "pt":
        net, _ = load_continuous(obj)
        return net
    w = obj["gru.weight_ih_l0"]
    net = PokerNet(int(w.shape[1]), int(w.shape[0] // 3))
    net.load_state_dict(obj)
    net.eval()
    return net


def make_deals(panel, n_deals, seed):
    r = random.Random(seed)
    pool = ["h1v7", "esc3", "esc4", "esc5", "v8", "discrete_v1"]
    deals = []
    for _ in range(n_deals):
        button = r.randrange(6)
        bits = r.getrandbits(48)
        if panel == "h1v7x5":
            opps = ["h1v7"] * 5
        else:
            opps = r.sample(pool, 5)
        deals.append((button, bits, opps))
    return deals


def run_panel(pop, deals, chunk=96):
    seatings, pairs, cand_seat = [], [], []
    for button, bits, opps in deals:
        for rot in range(6):
            slots = [("frozen", o) for o in opps]
            slots.insert(rot, ("frozen", "CAND"))
            seatings.append(slots)
            pairs.append((button, bits))
            cand_seat.append(rot)
    deltas = []
    for c in range(0, len(seatings), chunk):
        res = play_tables(pop, seatings[c:c + chunk], FixedRng(pairs[c:c + chunk]), 1.0, 0.0, True, False)
        deltas.extend(res["deltas"])
    per_hand = np.array([d[s] for d, s in zip(deltas, cand_seat)], dtype=float) * 10.0
    per_deal = per_hand.reshape(-1, 6).mean(1)
    return per_hand, per_deal


def summarize(per_hand, per_deal):
    n = len(per_deal)
    m = float(per_deal.mean())
    se = float(per_deal.std(ddof=1) / math.sqrt(n))
    big = np.abs(per_hand) >= 50000
    return {
        "hands": int(len(per_hand)),
        "deals": n,
        "mbb": m,
        "se_dup": se,
        "se_naive": float(per_hand.std(ddof=1) / math.sqrt(len(per_hand))),
        "mbb_excl_abs5k_chips": float(per_hand[~big].mean()) if (~big).any() else float("nan"),
        "frac_abs5k_chips": float(big.mean()),
    }


def main():
    n_deals = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    only = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else None
    out_path = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("out.json").resolve()
    pop = build_pop()
    panels = {p: make_deals(p, n_deals, seed) for p, seed in (("h1v7x5", 91020001), ("mixed5", 91020002))}
    results = json.loads(out_path.read_text()) if out_path.exists() else {}
    for name, spec in candidates():
        if only and not any(o in name for o in only):
            continue
        if name in results and results[name].get("deals") == n_deals:
            continue
        pop.put("frozen", "CAND", FrozenContinuousActor(load_cand(spec), name))
        row = {"deals": n_deals}
        t0 = time.time()
        for panel, deals in panels.items():
            ph, pd = run_panel(pop, deals)
            row[panel] = summarize(ph, pd)
            np.save(out_path.parent / f"hands_{name}_{panel}.npy", ph)
        row["sec"] = time.time() - t0
        results[name] = row
        out_path.write_text(json.dumps(results, indent=1))
        print(name, {k: (round(v["mbb"], 1), round(v["se_dup"], 1)) for k, v in row.items() if isinstance(v, dict)},
              f"{row['sec']:.0f}s", flush=True)


if __name__ == "__main__":
    main()
