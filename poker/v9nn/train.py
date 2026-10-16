"""poker-v9nn trainer: 6 Gaussian-init nets, 6-max tables (tip-bound), lockstep self-play.
--seats 4 is research-only and off the live rsi-poker-4.1 / poker-4-cash path.
No early stopping. Keeps best-3 snapshots per net (by fixed-deal greedy eval).
"""
import argparse, collections, copy, json, math, os, random, time
import numpy as np
import torch
from poker import play_hand, NA, ACTIONS
from features import featurize, feat_dim
from model import PokerNet, behavior_probs, masked_logits

p = argparse.ArgumentParser()
p.add_argument('--hands', type=int, default=50000, help='total table-hands (each hand = --seats seat-hands; default 6-max)')
p.add_argument('--nets', type=int, default=6)
p.add_argument('--seats', type=int, default=6, choices=(4, 5, 6),
               help='6 matches live 6-max (tip-bound). 4 and 5 are research-only, off the tip path')
p.add_argument('--hidden', type=int, default=256)
p.add_argument('--device', default='auto', help="auto|cpu|cuda|cuda:0 (update device)")
p.add_argument('--tables', type=int, default=10, help='lockstep tables per iteration (= log/eval cadence in hands)')
p.add_argument('--eval-every', type=int, default=10, help='rolling mbb/hand log cadence (hands)')
p.add_argument('--roll-window', type=int, default=2000, help='rolling window (seat-hands per net)')
p.add_argument('--accum', type=int, default=4, help='iterations of experience per optimizer update')
p.add_argument('--greedy-every', type=int, default=500, help='greedy fixed-deal eval + snapshot cadence (hands)')
p.add_argument('--greedy-hands', type=int, default=200)
p.add_argument('--keep', type=int, default=3)
p.add_argument('--lr', type=float, default=3e-4)
p.add_argument('--lr-min', type=float, default=3e-5)
p.add_argument('--warmup-frac', type=float, default=0.05)
p.add_argument('--wd', type=float, default=1e-4)
p.add_argument('--clip', type=float, default=1.0)
p.add_argument('--vcoef', type=float, default=0.5)
p.add_argument('--ent0', type=float, default=0.02); p.add_argument('--ent1', type=float, default=0.002)
p.add_argument('--temp0', type=float, default=1.3); p.add_argument('--temp1', type=float, default=1.0)
p.add_argument('--eps0', type=float, default=0.15); p.add_argument('--eps1', type=float, default=0.01)
p.add_argument('--reward-scale', type=float, default=1000.0, help='reward = chip delta / scale (=10 bb) ; mbb = delta*10')
p.add_argument('--ckpt-every', type=int, default=5000)
p.add_argument('--seed', type=int, default=20261016)
p.add_argument('--out', default='runs/run0')
p.add_argument('--resume', action='store_true')
a = p.parse_args()

dev = torch.device('cuda' if (a.device == 'auto' and torch.cuda.is_available()) else ('cpu' if a.device == 'auto' else a.device))
os.makedirs(a.out + '/snapshots', exist_ok=True)
rng = random.Random(a.seed); torch.manual_seed(a.seed); np.random.seed(a.seed)
D = feat_dim()
nets = [PokerNet(D, a.hidden).to(dev) for _ in range(a.nets)]               # trained (update device)
acts = [copy.deepcopy(n).cpu().eval() for n in nets]                          # CPU copies used for acting
opts = [torch.optim.AdamW(n.parameters(), lr=a.lr, weight_decay=a.wd) for n in nets]
n_params = sum(x.numel() for x in nets[0].parameters())
iters = math.ceil(a.hands / a.tables)
total_updates = max(1, iters // a.accum)
warm = max(1, int(a.warmup_frac * total_updates))
def lr_at(u):
    if u < warm: return a.lr * (u + 1) / warm
    t = (u - warm) / max(1, total_updates - warm)
    return a.lr_min + 0.5 * (a.lr - a.lr_min) * (1 + math.cos(math.pi * min(1.0, t)))
def lin(x0, x1, frac): return x0 + (x1 - x0) * frac

roll = [collections.deque(maxlen=a.roll_window) for _ in range(a.nets)]
tops = [[] for _ in range(a.nets)]   # (score, hands, path)
st = {'hands': 0, 'it': 0, 'upd': 0, 'illegal': 0}
if a.resume and os.path.exists(a.out + '/latest.pt'):
    ck = torch.load(a.out + '/latest.pt', map_location=dev)
    for i in range(a.nets):
        nets[i].load_state_dict(ck['nets'][i]); opts[i].load_state_dict(ck['opts'][i])
        acts[i].load_state_dict({k: v.cpu() for k, v in ck['nets'][i].items()})
    st = ck['st']; tops = ck['tops']; rng.setstate(ck['rng'])
    for i, r in enumerate(ck['roll']): roll[i].extend(r)
    print('resumed', st, flush=True)

def sync(i):
    acts[i].load_state_dict({k: v.detach().cpu() for k, v in nets[i].state_dict().items()})

def run_tables(table_nets, seeds_rng, temp, eps, greedy, collect):
    """Play len(table_nets) hands in lockstep. table_nets[k] = list of net ids per seat.
    Returns per-hand deltas; if collect, also fills per-net sample lists."""
    K = len(table_nets); n = a.seats
    gens = [play_hand(n, seeds_rng.randrange(n), random.Random(seeds_rng.getrandbits(48))) for _ in range(K)]
    req = [None] * K; res = [None] * K
    traj = [[[] for _ in range(n)] for _ in range(K)]
    for k in range(K): req[k] = next(gens[k])
    live = K
    while live:
        groups = collections.defaultdict(list)
        for k in range(K):
            if req[k] is not None:
                s, v, m = req[k]
                groups[table_nets[k][s]].append((k, s, featurize(v), m))
        for ni, items in groups.items():
            x = torch.from_numpy(np.stack([it[2] for it in items]))
            m = torch.tensor([it[3] for it in items], dtype=torch.bool)
            with torch.no_grad():
                lg, _ = acts[ni](x)
                if greedy: act = masked_logits(lg, m).argmax(-1)
                else: act = torch.multinomial(behavior_probs(lg, m, temp, eps), 1).squeeze(-1)
            for j, (k, s, f, mm) in enumerate(items):
                ai = int(act[j])
                assert mm[ai]
                if collect: traj[k][s].append((f, mm, ai))
                try:
                    req[k] = gens[k].send(ai)
                except StopIteration as e:
                    res[k] = e.value; req[k] = None; live -= 1
    return res, traj

def greedy_eval():
    r = random.Random(777); tot = np.zeros(a.nets); cnt = np.zeros(a.nets)
    tn = [r.sample(range(a.nets), a.seats) for _ in range(a.greedy_hands)]
    for c in range(0, a.greedy_hands, 50):
        res, _ = run_tables(tn[c:c + 50], r, 1.0, 0.0, True, False)
        for t, d in zip(tn[c:c + 50], res):
            for s, ni in enumerate(t): tot[ni] += d[s] / 10.0; cnt[ni] += 1   # mbb = delta/100*1000
    return tot / np.maximum(cnt, 1), cnt

def snapshot(i, score):
    L = tops[i]
    if len(L) >= a.keep and score <= min(x[0] for x in L): return False
    path = f"{a.out}/snapshots/net{i}_h{st['hands']}_mbb{score:+.0f}.pt"
    torch.save({'state_dict': {k: v.cpu() for k, v in nets[i].state_dict().items()}, 'hands': st['hands'],
                'greedy_mbb': float(score), 'd_in': D, 'hidden': a.hidden, 'seats': a.seats}, path)
    L.append((float(score), st['hands'], path)); L.sort(key=lambda x: -x[0])
    while len(L) > a.keep:
        os.remove(L.pop()[2])
    return True

def update(buf):
    frac = min(1.0, st['hands'] / a.hands)
    ent_c = lin(a.ent0, a.ent1, frac)
    lr = lr_at(st['upd'])
    stats = []
    for i in range(a.nets):
        if len(buf[i]) < 2: continue
        x = torch.from_numpy(np.stack([b[0] for b in buf[i]])).to(dev)
        m = torch.tensor(np.stack([b[1] for b in buf[i]]), dtype=torch.bool, device=dev)
        ac = torch.tensor([b[2] for b in buf[i]], device=dev)
        r = torch.tensor([b[3] for b in buf[i]], dtype=torch.float32, device=dev)
        T = torch.tensor([b[4] for b in buf[i]], device=dev); E = torch.tensor([b[5] for b in buf[i]], device=dev)
        lg, v = nets[i](x)
        pb = behavior_probs(lg, m, T.unsqueeze(-1), E.unsqueeze(-1))
        logp = torch.log(pb.gather(1, ac.unsqueeze(1)).squeeze(1) + 1e-8)
        adv = (r - v.detach()); adv = (adv - adv.mean()) / (adv.std() + 1e-6)
        pol = torch.softmax(masked_logits(lg, m), -1)
        ent = -(pol * torch.log(pol + 1e-8)).sum(-1).mean()
        loss = -(logp * adv).mean() + a.vcoef * ((v - r) ** 2).mean() - ent_c * ent
        for g in opts[i].param_groups: g['lr'] = lr
        opts[i].zero_grad(); loss.backward()
        torch.nn.utils.clip_grad_norm_(nets[i].parameters(), a.clip)
        opts[i].step(); sync(i)
        stats.append(float(ent.detach()))
    st['upd'] += 1
    return lr, ent_c, (sum(stats) / len(stats) if stats else float('nan'))

def save_latest():
    torch.save({'nets': [n.state_dict() for n in nets], 'opts': [o.state_dict() for o in opts], 'st': st,
                'tops': tops, 'rng': rng.getstate(), 'roll': [list(r) for r in roll], 'args': vars(a)}, a.out + '/latest.pt')

print(f"device={dev} d_in={D} hidden={a.hidden} params/net={n_params} nets={a.nets} seats={a.seats} hands={a.hands} "
      f"iters={iters} updates={total_updates} warmup={warm}", flush=True)
logf = open(a.out + '/eval.csv', 'a')
if st['hands'] == 0: logf.write('hands,' + ','.join(f'net{i}_roll_mbb' for i in range(a.nets)) + ',lr,temp,eps,ent_c\n')
buf = [[] for _ in range(a.nets)]
t0 = time.time(); lr = a.lr; ent_c = a.ent0; last_greedy = st['hands']; last_ckpt = st['hands']
while st['hands'] < a.hands:
    frac = st['hands'] / a.hands
    temp, eps = lin(a.temp0, a.temp1, frac), lin(a.eps0, a.eps1, frac)
    K = min(a.tables, a.hands - st['hands'])
    tn = [rng.sample(range(a.nets), a.seats) for _ in range(K)]
    res, traj = run_tables(tn, rng, temp, eps, False, True)
    for k in range(K):
        for s, ni in enumerate(tn[k]):
            d = res[k][s]
            roll[ni].append(d / 10.0)                       # mbb/hand sample (delta/100*1000)
            r = d / a.reward_scale                          # normalized chip-delta reward
            for (f, mm, ai) in traj[k][s]: buf[ni].append((f, mm, ai, r, temp, eps))
    st['hands'] += K; st['it'] += 1
    if st['it'] % a.accum == 0:
        lr, ent_c, ent = update(buf); buf = [[] for _ in range(a.nets)]
    if (st['hands'] // a.eval_every) != ((st['hands'] - K) // a.eval_every) or st['hands'] >= a.hands:
        rm = [(sum(r) / len(r) if r else 0.0) for r in roll]
        logf.write(f"{st['hands']}," + ','.join(f'{x:.1f}' for x in rm) + f",{lr:.2e},{temp:.3f},{eps:.3f},{ent_c:.4f}\n"); logf.flush()
        if st['hands'] % 100 < K or st['hands'] >= a.hands:
            print(f"h={st['hands']} {time.time()-t0:.0f}s roll_mbb/hand=[" + ' '.join(f'{x:+.0f}' for x in rm) +
                  f"] lr={lr:.1e} T={temp:.2f} eps={eps:.3f} ent_c={ent_c:.4f} illegal=0", flush=True)
    if st['hands'] - last_greedy >= a.greedy_every or st['hands'] >= a.hands:
        last_greedy = st['hands']
        sc, cnt = greedy_eval()
        saved = [i for i in range(a.nets) if snapshot(i, sc[i])]
        print(f"  GREEDY h={st['hands']} mbb/hand=[" + ' '.join(f'{x:+.0f}' for x in sc) + f"] saved={saved}", flush=True)
        json.dump({str(i): tops[i] for i in range(a.nets)}, open(a.out + '/best3.json', 'w'), indent=1)
    if st['hands'] - last_ckpt >= a.ckpt_every or st['hands'] >= a.hands:
        last_ckpt = st['hands']; save_latest()
print('done', st, f'{time.time()-t0:.0f}s', flush=True)
