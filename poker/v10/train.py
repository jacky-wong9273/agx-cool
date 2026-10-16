"""poker-v10 trainer. Not a tip. Does not post and does not touch poker/runscript.js.

VERSION=v10. Six learnable continuous nets, plus a frozen pool, sit as 12
slots shuffled into two 6-max tables every pair. Experience is GAE(λ) on the
learnable seats only, and the update is clipped PPO. The raise head is the
continuous-v1 latent (not 0.5/1/2 pot buckets). Stacks reset to 100bb inside
play_hand. Reward is chip delta.

--hands counts table-hands. Each pair is two table-hands and seats every
learnable bot once, so seat-hands per bot = --hands / 2 (even). The 10M
seat-hand budget is --hands 20000000.

v9 (continuous-v1 out to ~20M, same A2C self-play as v8) is a different run.
This script refuses to resume a continuous-v1 latest.pt.
"""
import argparse
import collections
import copy
import json
import math
import os
import random
import time
from pathlib import Path

import numpy as np
import torch

import bootstrap  # noqa: F401
from actors import (
    FrozenContinuousActor,
    FrozenDiscreteActor,
    LearnableActor,
    Population,
    RuleActor,
    load_continuous,
    load_discrete,
)
from features import feat_dim
from gae import behavior_logp, policy_value_loss
from league import (
    DISCRETE_CANDIDATES,
    V8_CANDIDATES,
    counter_semantics,
    even_target,
    find_checkpoint,
    global_best,
    pair_tables,
    pfsp_weights,
    spike_reason,
)
from league import observe_table
from model import PokerNet
from tables import learnable_returns, play_tables


p = argparse.ArgumentParser(description="poker-v10 league + GAE/PPO trainer (not a tip)")
p.add_argument("--hands", type=int, default=20000, help="table-hands (even). 20000000 = 10M seat-hands per learnable bot")
p.add_argument("--seats", type=int, default=6, choices=(6,), help="live 6-max; two tables of 6")
p.add_argument("--hidden", type=int, default=256)
p.add_argument("--device", default="auto", help="auto|cpu|cuda|cuda:0 (optimizer device; acting is CPU)")
p.add_argument("--tables", type=int, default=8, help="table-hands per lockstep iteration; must be even")
p.add_argument("--accum", type=int, default=4, help="iterations of experience per PPO update")
p.add_argument("--eval-every", type=int, default=10)
p.add_argument("--roll-window", type=int, default=2000, help="rolling window in seat-hands per learnable bot")
p.add_argument("--greedy-every", type=int, default=5000)
p.add_argument("--greedy-hands", type=int, default=200, help="fixed-deal greedy self-play hands (best3 key)")
p.add_argument("--baseline-hands", type=int, default=60, help="greedy hands vs each frozen baseline; 0 skips")
p.add_argument("--keep", type=int, default=3)
p.add_argument("--lr", type=float, default=3e-4)
p.add_argument("--lr-min", type=float, default=3e-5)
p.add_argument("--warmup-frac", type=float, default=0.05)
p.add_argument("--wd", type=float, default=1e-4)
p.add_argument("--clip", type=float, default=1.0, help="grad clip")
p.add_argument("--clip-eps", type=float, default=0.2, help="PPO clip ε")
p.add_argument("--gae-lambda", type=float, default=0.95, help="GAE λ")
p.add_argument("--gamma", type=float, default=1.0, help="discount; 1.0 matches one-hand chip delta")
p.add_argument("--ppo-epochs", type=int, default=3)
p.add_argument("--minibatch", type=int, default=512)
p.add_argument("--vcoef", type=float, default=0.5)
p.add_argument("--ent0", type=float, default=0.02)
p.add_argument("--ent1", type=float, default=0.002)
p.add_argument("--temp0", type=float, default=1.3)
p.add_argument("--temp1", type=float, default=1.0)
p.add_argument("--eps0", type=float, default=0.15)
p.add_argument("--eps1", type=float, default=0.01)
p.add_argument("--reward-scale", type=float, default=1000.0, help="reward = chip delta / scale")
p.add_argument("--pfsp-floor", type=float, default=0.05)
p.add_argument("--pfsp-power", type=float, default=1.0)
p.add_argument("--pfsp-mbb-scale", type=float, default=100.0, help="weight += max(0, -mean_mbb) / this")
p.add_argument("--spike-min-hands", type=int, default=50000, help="greedy scores before this are early spikes")
p.add_argument("--spike-mbb", type=float, default=80.0, help="self-play mbb above this is a spike until mature")
p.add_argument("--spike-mature-hands", type=int, default=200000)
p.add_argument("--v8-ckpt", default="", help="MAIN v8 continuous net1_h1440000 .pt or export .js; empty searches")
p.add_argument("--discrete-ckpt", default="", help="TEST v1 discrete net4_h14000 .pt; empty searches")
p.add_argument("--no-v8", action="store_true")
p.add_argument("--no-discrete", action="store_true")
p.add_argument("--no-rule", action="store_true", help="omit the H1-v7 rule opponent")
p.add_argument("--ckpt-every", type=int, default=5000)
p.add_argument("--seed", type=int, default=20261018)
p.add_argument("--out", default="runs/run0")
p.add_argument("--resume", action="store_true")
a = p.parse_args()

if a.tables < 2 or a.tables % 2:
    raise SystemExit("--tables must be an even integer >= 2 (pairs of 6-max tables)")
if a.hands < 2:
    raise SystemExit("--hands must be >= 2 table-hands")
if a.ppo_epochs < 1:
    raise SystemExit("--ppo-epochs must be >= 1")
if not (0.0 < a.clip_eps < 1.0):
    raise SystemExit("--clip-eps must be in (0, 1)")
target = even_target(a.hands)
if target != a.hands:
    print(f"note: odd --hands {a.hands} rounded down to {target} even table-hands", flush=True)

dev = torch.device("cuda" if (a.device == "auto" and torch.cuda.is_available()) else ("cpu" if a.device == "auto" else a.device))
os.makedirs(a.out + "/snapshots", exist_ok=True)
rng = random.Random(a.seed)
torch.manual_seed(a.seed)
np.random.seed(a.seed)
D = feat_dim()
nets = [PokerNet(D, a.hidden).to(dev) for _ in range(6)]
opts = [torch.optim.AdamW(n.parameters(), lr=a.lr, weight_decay=a.wd) for n in nets]
n_params = sum(x.numel() for x in nets[0].parameters())
if a.hidden == 256 and (n_params != 98567 or D != 120):
    raise SystemExit(f"unexpected arch params={n_params} d_in={D}; v10 stays on the continuous-v1 trunk")

pop = Population()
learn_actors = []
for i, net in enumerate(nets):
    actor = LearnableActor(copy.deepcopy(net).cpu().eval())
    learn_actors.append(actor)
    pop.put("learn", i, actor)

base_ids = []
frozen_paths = {"v8": None, "discrete_v1": None}


def _add_v8(path):
    net, _ck = load_continuous(path)
    pop.put("frozen", "v8", FrozenContinuousActor(net, "v8"))
    frozen_paths["v8"] = str(path)
    if "v8" not in base_ids:
        base_ids.append("v8")


def _add_discrete(path):
    net, _ck = load_discrete(path)
    pop.put("frozen", "discrete_v1", FrozenDiscreteActor(net, "discrete_v1"))
    frozen_paths["discrete_v1"] = str(path)
    if "discrete_v1" not in base_ids:
        base_ids.append("discrete_v1")


if not a.no_rule:
    pop.put("frozen", "h1v7", RuleActor("h1v7"))
    base_ids.append("h1v7")
if not a.no_v8:
    found = find_checkpoint(a.v8_ckpt, V8_CANDIDATES)
    if found:
        _add_v8(found)
        print(f"frozen v8 <- {found}", flush=True)
    else:
        print("frozen v8 not found (searched .pt then export .js); pool without MAIN v8", flush=True)
if not a.no_discrete:
    found = find_checkpoint(a.discrete_ckpt, DISCRETE_CANDIDATES)
    if found:
        _add_discrete(found)
        print(f"frozen discrete v1 <- {found}", flush=True)
    else:
        print("frozen discrete v1 not found; pool without net4_h14000", flush=True)

best_ids = []
iters = math.ceil(target / a.tables)
total_updates = max(1, iters // a.accum)
warm = max(1, int(a.warmup_frac * total_updates))


def lr_at(u):
    if u < warm:
        return a.lr * (u + 1) / warm
    t = (u - warm) / max(1, total_updates - warm)
    return a.lr_min + 0.5 * (a.lr - a.lr_min) * (1 + math.cos(math.pi * min(1.0, t)))


def lin(x0, x1, frac):
    return x0 + (x1 - x0) * frac


roll = [collections.deque(maxlen=a.roll_window) for _ in range(6)]
tops = [[] for _ in range(6)]
flagged = []
pfsp = {}
st = {"hands": 0, "it": 0, "upd": 0, "illegal": 0, "decisions": 0, "learn_decisions": 0}


def pool_ids():
    return list(base_ids) + list(best_ids)


def refresh_best():
    global best_ids
    for key in list(pop.actors):
        if key[0] == "frozen" and str(key[1]).startswith("best:"):
            del pop.actors[key]
    rows = global_best(tops, a.keep)
    ids = []
    for row in rows:
        fid = "best:" + Path(row["path"]).name
        net, _ck = load_continuous(row["path"])
        pop.put("frozen", fid, FrozenContinuousActor(net, fid))
        ids.append(fid)
    best_ids = ids


def pack_net(net, hands, score, eligible, extra=None):
    body = {
        "state_dict": {k: v.detach().cpu() for k, v in net.state_dict().items()},
        "hands": int(hands),
        "greedy_mbb": None if score is None else float(score),
        "d_in": D,
        "hidden": a.hidden,
        "seats": 6,
        "arch": "poker-v10",
        "version": "v10",
        "n_actions": 4,
        "pick_eligible": bool(eligible),
    }
    if extra:
        body.update(extra)
    return body


def save_torch(path, payload):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    torch.save(payload, path)


if a.resume and os.path.exists(a.out + "/latest.pt"):
    ck = torch.load(a.out + "/latest.pt", map_location=dev, weights_only=False)
    if ck.get("arch") != "poker-v10" or ck.get("version") != "v10":
        raise SystemExit(
            f"refusing to resume {a.out}/latest.pt arch={ck.get('arch')!r}. "
            "v9 is the continuous-v1 20M run and is not this trainer. Start a fresh --out."
        )
    pi = ck["nets"][0]["pi.weight"]
    if tuple(pi.shape) != tuple(nets[0].pi.weight.shape) or "size.weight" not in ck["nets"][0]:
        raise SystemExit("refusing to resume: learnable head is not the continuous 4-way + size head")
    for i in range(6):
        nets[i].load_state_dict(ck["nets"][i])
        opts[i].load_state_dict(ck["opts"][i])
        learn_actors[i].sync_from(nets[i])
    st = ck["st"]
    tops = ck["tops"]
    flagged = ck.get("flagged", [])
    pfsp = ck.get("pfsp", {})
    rng.setstate(ck["rng"])
    if ck.get("np_rng") is not None:
        np.random.set_state(ck["np_rng"])
    if ck.get("torch_rng") is not None:
        torch.set_rng_state(ck["torch_rng"])
    for i, r in enumerate(ck["roll"]):
        roll[i].extend(r)
    refresh_best()
    print("resumed", st, "pool", pool_ids(), flush=True)
else:
    save_torch(a.out + "/gaussian_net0.pt", pack_net(nets[0], 0, None, False, {"note": "gaussian init, not a pick"}))

if not pool_ids():
    raise SystemExit("frozen pool is empty; leave H1-v7 on, or pass a v8 / discrete checkpoint")


def update(buf):
    frac = min(1.0, st["hands"] / target)
    ent_c = lin(a.ent0, a.ent1, frac)
    lr = lr_at(st["upd"])
    infos = []
    for i in range(6):
        rows = buf[i]
        if len(rows) < 2:
            continue
        x = torch.from_numpy(np.stack([r[0] for r in rows])).to(dev)
        msk = torch.tensor(np.asarray([r[1] for r in rows], dtype=bool), device=dev)
        ac = torch.tensor([r[2] for r in rows], dtype=torch.long, device=dev)
        z = torch.tensor([r[3] for r in rows], dtype=torch.float32, device=dev)
        logp_old = torch.tensor([r[4] for r in rows], dtype=torch.float32, device=dev)
        temp_t = torch.tensor([r[5] for r in rows], dtype=torch.float32, device=dev)
        eps_t = torch.tensor([r[6] for r in rows], dtype=torch.float32, device=dev)
        adv = torch.tensor([r[7] for r in rows], dtype=torch.float32, device=dev)
        ret = torch.tensor([r[8] for r in rows], dtype=torch.float32, device=dev)
        adv = (adv - adv.mean()) / (adv.std() + 1e-6)
        n = x.shape[0]
        mb = max(1, min(a.minibatch, n))
        last = None
        nets[i].train()
        for _epoch in range(a.ppo_epochs):
            perm = torch.randperm(n, device=dev)
            for start in range(0, n, mb):
                idx = perm[start:start + mb]
                lg, sz, v = nets[i](x[idx])
                logp = behavior_logp(lg, sz, msk[idx], ac[idx], z[idx], temp_t[idx], eps_t[idx])
                loss, info = policy_value_loss(
                    logp, logp_old[idx], v, ret[idx], adv[idx], lg, sz, msk[idx],
                    a.clip_eps, a.vcoef, ent_c,
                )
                for g in opts[i].param_groups:
                    g["lr"] = lr
                opts[i].zero_grad()
                loss.backward()
                torch.nn.utils.clip_grad_norm_(nets[i].parameters(), a.clip)
                opts[i].step()
                last = info
        learn_actors[i].sync_from(nets[i])
        nets[i].eval()
        if last:
            infos.append(last)
    st["upd"] += 1
    return lr, ent_c, infos


def save_latest():
    torch.save({
        "nets": [n.state_dict() for n in nets],
        "opts": [o.state_dict() for o in opts],
        "st": st,
        "tops": tops,
        "flagged": flagged,
        "pfsp": pfsp,
        "rng": rng.getstate(),
        "np_rng": np.random.get_state(),
        "torch_rng": torch.get_rng_state(),
        "roll": [list(r) for r in roll],
        "args": vars(a),
        "arch": "poker-v10",
        "version": "v10",
        "frozen_paths": frozen_paths,
        "counters": counter_semantics(st["hands"]) if st["hands"] % 2 == 0 else None,
    }, a.out + "/latest.pt")


def play_seatings(seatings, seeds, greedy):
    deltas = []
    chunk = 16
    for c in range(0, len(seatings), chunk):
        part = play_tables(pop, seatings[c:c + chunk], seeds, 1.0, 0.0, greedy, False)
        deltas.extend(part["deltas"])
    return deltas


def scores_from(seatings, deltas):
    tot = np.zeros(6)
    cnt = np.zeros(6)
    for seating, delta in zip(seatings, deltas):
        for s, (kind, ident) in enumerate(seating):
            if kind == "learn":
                tot[ident] += delta[s] / 10.0
                cnt[ident] += 1
    per = [(float(tot[i] / cnt[i]) if cnt[i] else float("nan")) for i in range(6)]
    mean = float(tot.sum() / cnt.sum()) if cnt.sum() else float("nan")
    return mean, per


def greedy_selfplay():
    r = random.Random(777)
    seatings = []
    for _ in range(a.greedy_hands):
        order = [("learn", i) for i in range(6)]
        r.shuffle(order)
        seatings.append(order)
    deltas = play_seatings(seatings, r, True)
    return scores_from(seatings, deltas)


def greedy_baseline(fid, n_hands, seed):
    if ("frozen", fid) not in pop.actors or n_hands < 2:
        return None
    n_hands = n_hands - (n_hands % 2)
    r = random.Random(seed)
    seatings = []
    for _ in range(n_hands // 2):
        t0, t1 = pair_tables(r, [fid], [1.0])
        seatings.append(t0)
        seatings.append(t1)
    deltas = play_seatings(seatings, r, True)
    mean, per = scores_from(seatings, deltas)
    return {"mean": mean, "per_net": per, "hands": n_hands}


def consider(i, score, vs_means):
    reason = spike_reason(st["hands"], float(score), a.spike_min_hands, a.spike_mbb, a.spike_mature_hands)
    if reason:
        flagged.append({
            "net": i, "hands": st["hands"], "score": float(score), "reason": reason, "vs": vs_means,
        })
        del flagged[:-200]
        return False
    rowset = tops[i]
    if len(rowset) >= a.keep and score <= min(row["score"] for row in rowset):
        return False
    path = f"{a.out}/snapshots/net{i}_h{st['hands']}_mbb{score:+.0f}.pt"
    save_torch(path, pack_net(nets[i], st["hands"], score, True, {"vs": vs_means}))
    rowset.append({"score": float(score), "hands": st["hands"], "path": path, "vs": vs_means})
    rowset.sort(key=lambda row: -row["score"])
    while len(rowset) > a.keep:
        old = rowset.pop()
        if os.path.exists(old["path"]):
            os.remove(old["path"])
    return True


def write_best3(vs_means):
    payload = {
        "version": "v10",
        "arch": "poker-v10",
        "table_hands": st["hands"],
        "seat_hands_per_bot": st["hands"] // 2,
        "note": (
            "best3 ranked by greedy fixed-deal self-play mbb. "
            "flagged_spikes are not frozen opponents. "
            "vs_* are greedy mbb of learnable seats against that baseline at this eval."
        ),
        "baselines": vs_means,
        "nets": {str(i): tops[i] for i in range(6)},
        "league_best": global_best(tops, a.keep),
        "flagged_spikes": flagged,
    }
    json.dump(payload, open(a.out + "/best3.json", "w"), indent=1)


counts_sem = counter_semantics(target)
print(
    f"VERSION=v10 arch=poker-v10 device={dev} d_in={D} hidden={a.hidden} params/net={n_params} "
    f"seats=6 tables/iter={a.tables} hands={target} "
    f"seat_hands_per_bot={counts_sem['seat_hands_per_bot']} "
    f"learnable_seat_hands={counts_sem['learnable_seat_hands']} "
    f"pool={pool_ids()} clip_eps={a.clip_eps} gae_lambda={a.gae_lambda} gamma={a.gamma} "
    f"ppo_epochs={a.ppo_epochs} updates≈{total_updates} stack=10000 reward=chip-delta",
    flush=True,
)
if target != 20000000:
    print(
        "note: Jacky's 10M seat-hands/bot budget is --hands 20000000 "
        f"(this process is --hands {target}, seat-hands/bot={counts_sem['seat_hands_per_bot']}). "
        "Annealing uses hands/target, so a short run is not a prefix of the 20M schedule.",
        flush=True,
    )

logf = open(a.out + "/eval.csv", "a")
if st["hands"] == 0:
    logf.write(
        "table_hands,seat_hands_per_bot,"
        + ",".join(f"net{i}_roll_mbb" for i in range(6))
        + ",lr,temp,eps,ent_c,clip_eps,gae_lambda,gamma\n"
    )
buf = [[] for _ in range(6)]
t0 = time.time()
lr = a.lr
ent_c = a.ent0
last_greedy = st["hands"]
last_ckpt = st["hands"]
win_counts, win_fracs = [0, 0, 0, 0], []
while st["hands"] < target:
    frac = st["hands"] / target
    temp, eps = lin(a.temp0, a.temp1, frac), lin(a.eps0, a.eps1, frac)
    k_tables = min(a.tables, target - st["hands"])
    ids = pool_ids()
    weights = pfsp_weights(pfsp, ids, a.pfsp_floor, a.pfsp_power, a.pfsp_mbb_scale)
    seatings = []
    for _ in range(k_tables // 2):
        t0s, t1s = pair_tables(rng, ids, weights)
        seatings.append(t0s)
        seatings.append(t1s)
    result = play_tables(pop, seatings, rng, temp, eps, False, True)
    st["decisions"] += result["decisions"]
    st["learn_decisions"] += result["learn_decisions"]
    for c in range(4):
        win_counts[c] += result["counts"][c]
    win_fracs.extend([x for x in result["potfracs"] if x is not None])
    for k, seating in enumerate(seatings):
        observe_table(pfsp, seating, result["deltas"][k])
        for s, (kind, ident) in enumerate(seating):
            if kind != "learn":
                continue
            d = result["deltas"][k][s]
            roll[ident].append(d / 10.0)
            for row in learnable_returns(result["traj"][k][s], d, a.reward_scale, a.gamma, a.gae_lambda):
                buf[ident].append(row)
    st["hands"] += k_tables
    st["it"] += 1
    if st["it"] % a.accum == 0:
        lr, ent_c, _infos = update(buf)
        buf = [[] for _ in range(6)]
    boundary = (st["hands"] // a.eval_every) != ((st["hands"] - k_tables) // a.eval_every) or st["hands"] >= target
    if boundary:
        rm = [(sum(r) / len(r) if r else 0.0) for r in roll]
        logf.write(
            f"{st['hands']},{st['hands'] // 2},"
            + ",".join(f"{x:.1f}" for x in rm)
            + f",{lr:.2e},{temp:.3f},{eps:.3f},{ent_c:.4f},{a.clip_eps:.3f},{a.gae_lambda:.3f},{a.gamma:.3f}\n"
        )
        logf.flush()
        if st["hands"] % 100 < k_tables or st["hands"] >= target:
            tot = sum(win_counts) or 1
            dist = " ".join(f"{n / tot:.2f}" for n in win_counts)
            mf = (sum(win_fracs) / len(win_fracs)) if win_fracs else float("nan")
            wsum = sum(weights) or 1.0
            pf = " ".join(f"{fid}:{w / wsum:.2f}" for fid, w in zip(ids, weights))
            print(
                f"h={st['hands']} table={st['hands']} seat/bot={st['hands'] // 2} {time.time() - t0:.0f}s "
                f"roll_mbb=[" + " ".join(f"{x:+.0f}" for x in rm) + "] "
                f"lr={lr:.1e} T={temp:.2f} eps={eps:.3f} ent_c={ent_c:.4f} "
                f"clip={a.clip_eps:.2f} lam={a.gae_lambda:.2f} g={a.gamma:.2f} "
                f"dist[f,c,r,a]={dist} raise_potx={mf:.2f} illegal={st['illegal']} pfsp=[{pf}]",
                flush=True,
            )
            win_counts, win_fracs = [0, 0, 0, 0], []
    if st["hands"] - last_greedy >= a.greedy_every or st["hands"] >= target:
        last_greedy = st["hands"]
        _mean, per = greedy_selfplay()
        vs = {
            "v8": greedy_baseline("v8", a.baseline_hands, 9101),
            "h1v7": greedy_baseline("h1v7", a.baseline_hands, 9102),
            "discrete_v1": greedy_baseline("discrete_v1", a.baseline_hands, 9103),
        }
        vs_means = {k: (None if v is None else v["mean"]) for k, v in vs.items()}
        saved, flagged_now = [], []
        for i in range(6):
            if math.isnan(per[i]):
                continue
            if consider(i, per[i], vs_means):
                saved.append(i)
            else:
                reason = spike_reason(st["hands"], per[i], a.spike_min_hands, a.spike_mbb, a.spike_mature_hands)
                if reason:
                    flagged_now.append(i)
        refresh_best()
        write_best3(vs_means)

        def fmt(v):
            return "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:+.0f}"

        print(
            f"  GREEDY h={st['hands']} self=[" + " ".join(f"{x:+.0f}" for x in per) + "] "
            f"vs_v8={fmt(vs_means['v8'])} vs_h1v7={fmt(vs_means['h1v7'])} "
            f"vs_discrete={fmt(vs_means['discrete_v1'])} saved={saved} flagged={flagged_now} "
            f"league_best={len(best_ids)}",
            flush=True,
        )
    if st["hands"] - last_ckpt >= a.ckpt_every or st["hands"] >= target:
        last_ckpt = st["hands"]
        save_latest()

if any(buf):
    update(buf)
    buf = [[] for _ in range(6)]
    save_latest()

save_torch(
    a.out + "/export_net0.pt",
    pack_net(nets[0], st["hands"], None, False, {"note": "end-of-run net0 for export --check; not a pick gate winner"}),
)
if st["illegal"] != 0:
    raise SystemExit(f"illegal actions: {st['illegal']}")
done = counter_semantics(st["hands"])
print(
    "done", st, f"{time.time() - t0:.0f}s",
    f"table_hands={done['table_hands']} seat_hands_per_bot={done['seat_hands_per_bot']} "
    f"learnable_seat_hands={done['learnable_seat_hands']} illegal=0",
    flush=True,
)
