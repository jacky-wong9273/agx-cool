"""Per-opponent duplicate panels + best3 selection-noise check. Evidence only; not a tip.

    POKER_V10=/tmp/pv10/poker/v10 python3 panels_and_noise.py panels 2000
    POKER_V10=/tmp/pv10/poker/v10 python3 panels_and_noise.py noise 40 200
"""
import json
import random
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import offline_rescore as R  # noqa: E402
from actors import FrozenContinuousActor, LearnableActor  # noqa: E402
from tables import play_tables  # noqa: E402

OUT = Path.cwd()


def single_panel(opp, n_deals, seed):
    r = random.Random(seed)
    return [(r.randrange(6), r.getrandbits(48), [opp] * 5) for _ in range(n_deals)]


def panels_main(n_deals):
    pop = R.build_pop()
    opps = ["v8", "discrete_v1", "esc3", "esc4", "esc5"]
    deals = {o: single_panel(o, n_deals, 91030000 + i) for i, o in enumerate(opps)}
    out_path = OUT / "single_panels.json"
    res = json.loads(out_path.read_text()) if out_path.exists() else {}
    for name, spec in R.candidates():
        if name in res:
            continue
        pop.put("frozen", "CAND", FrozenContinuousActor(R.load_cand(spec), name))
        row = {}
        for o in opps:
            ph, pd = R.run_panel(pop, deals[o])
            row[o + "x5"] = R.summarize(ph, pd)
        res[name] = row
        out_path.write_text(json.dumps(res, indent=1))
        print(name, {k: (round(v["mbb"]), round(v["se_dup"])) for k, v in row.items()}, flush=True)


def selfplay_noise(n_seeds, hands):
    """Trainer-style greedy self-play among the six end-of-run nets.

    Seed 777 with 200 hands is exactly how train.py ranks best3. Other seeds
    show how much of that ranking is the deal.
    """
    import torch

    ck = torch.load(R.RUN / "latest.pt", map_location="cpu", weights_only=False)
    from model import PokerNet
    from actors import Population

    pop = Population()
    for i, sd in enumerate(ck["nets"]):
        w = sd["gru.weight_ih_l0"]
        net = PokerNet(int(w.shape[1]), int(w.shape[0] // 3))
        net.load_state_dict(sd)
        net.eval()
        pop.put("learn", i, LearnableActor(net))

    def run(seed, n):
        r = random.Random(seed)
        seatings = []
        for _ in range(n):
            order = [("learn", i) for i in range(6)]
            r.shuffle(order)
            seatings.append(order)
        deltas = []
        for c in range(0, n, 16):
            deltas.extend(play_tables(pop, seatings[c:c + 16], r, 1.0, 0.0, True, False)["deltas"])
        tot = np.zeros(6)
        cnt = np.zeros(6)
        for s_, d_ in zip(seatings, deltas):
            for seat, (_k, ident) in enumerate(s_):
                tot[ident] += d_[seat] / 10.0
                cnt[ident] += 1
        return tot / cnt

    rows = {}
    t0 = time.time()
    seeds = [777] + [1000 + k for k in range(n_seeds - 1)]
    for sd in seeds:
        rows[sd] = run(sd, hands).tolist()
    long = run(424242, 12000).tolist()
    res = {"hands": hands, "seeds": seeds, "per_seed_trainer_mbb": rows, "long_12000": long, "sec": time.time() - t0}
    (OUT / "selfplay_noise.json").write_text(json.dumps(res, indent=1))
    arr = np.array([rows[s] for s in seeds])
    print("trainer-unit self-play (delta/10); x100 = platform mbb")
    print("seed777", np.round(arr[0], 1))
    print("mean over seeds", np.round(arr.mean(0), 1), "sd over seeds", np.round(arr.std(0, ddof=1), 1))
    print("winner count", np.bincount(arr.argmax(1), minlength=6))
    print("long 12000", np.round(long, 1))


if __name__ == "__main__":
    if sys.argv[1] == "panels":
        panels_main(int(sys.argv[2]))
    else:
        selfplay_noise(int(sys.argv[2]), int(sys.argv[3]))
