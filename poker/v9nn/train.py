"""poker-v9nn trainer: 6 Gaussian-init nets, 6-max tables (tip-bound), lockstep self-play.

Continuous raise size (4-way class + latent z). The discrete 6-way head is superseded;
do not --resume a pre-continuous latest.pt. --seats 4 is research-only and off the
live rsi-poker-4.1 / poker-4-cash path.

Reward is the seat's chip delta (pay - invested), divided by --reward-scale for the
update. Logged metric is mbb/hand = delta/100*1000. Stacks reset to 100bb every hand
inside play_hand (this script never passes a stack override).
No early stopping. Keeps best-3 snapshots per net (by fixed-deal greedy eval).
"""
import argparse, collections, copy, json, math, os, random, time
import numpy as np
import torch
from poker import play_hand, NA, RAISE
from features import featurize, feat_dim
from model import PokerNet, behavior_probs, masked_logits
from sizing import (
    EXPLORE_STD, SIZE_ENT_SCALE, behavior_size_log_prob, latent_to_chips,
    pot_fraction, size_entropy, split_size,
)

p = argparse.ArgumentParser()
p.add_argument('--hands', type=int, default=50000, help='total table-hands (each hand = --seats seat-hands; default 6-max)')
p.add_argument('--nets', type=int, default=6)
p.add_argument('--seats', type=int, default=6, choices=(4, 5, 6),
               help='6 matches live 6-max (tip-bound). 4 and 5 are research-only, off the tip path')
p.add_argument('--hidden', type=int, default=256)
p.add_argument('--device', default='auto', help="auto|cpu|cuda|cuda:0 (update device)")
p.add_argument('--tables', type=int, default=10, help='lockstep tables per iteration')
p.add_argument('--eval-every', type=int, default=None,
               help='fixed eval.csv and stdout cadence in hands. Omit for adaptive bands: '
                    '10 before 1000 hands, 100 before 10000, 1000 after')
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
p.add_argument('--reward-scale', type=float, default=1000.0, help='reward = chip delta / scale ; mbb/hand = delta/100*1000')
p.add_argument('--ckpt-every', type=int, default=5000)
p.add_argument('--seed', type=int, default=20261016)
p.add_argument('--out', default='runs/run0')
p.add_argument('--resume', action='store_true')
a = p.parse_args()
if a.eval_every is not None and a.eval_every < 1:
    raise SystemExit('--eval-every must be a positive integer; omit it for adaptive bands (10 / 100 / 1000)')

def eval_period(hands: int) -> int:
    """Hands between eval.csv rows. [0, 1000) -> 10, [1000, 10000) -> 100, else 1000."""
    if hands < 1000:
        return 10
    if hands < 10000:
        return 100
    return 1000

def due_eval_row(prev: int, hands: int, fixed: int | None) -> bool:
    """True when this step crossed an eval boundary since `prev`.

    Explicit --eval-every uses that fixed period. The default checks every
    band the step touched. A large K (bigger than the current period) still
    records a band edge it passes — 1000 and 10000 — even when it does not
    land on the new grid. The finer period is included only for a band the
    step actually leaves, so once hands are past an edge we do not keep
    logging on the old grid.
    """
    if hands <= prev:
        return False
    if fixed is not None:
        return (hands // fixed) != (prev // fixed)
    periods = {eval_period(prev), eval_period(max(hands, 0))}
    if prev < 1000 <= hands:
        periods.add(100)   # period that starts at the 1000 edge
    if prev < 10000 <= hands:
        periods.add(1000)  # period that starts at the 10000 edge
    return any((hands // p) != (prev // p) for p in periods)

def _assert_eval_cadence():
    # Three bands, edges included in the coarser period.
    assert eval_period(0) == 10 and eval_period(999) == 10
    assert eval_period(1000) == 100 and eval_period(9999) == 100
    assert eval_period(10000) == 1000 and eval_period(20_000_000) == 1000

    def rows(tables, hands, fixed):
        h = 0
        out = []
        while h < hands:
            k = min(tables, hands - h)
            prev = h
            h += k
            if due_eval_row(prev, h, fixed) or h >= hands:
                out.append(h)
        return out

    # Default tables=10: every 10 under 1k, every 100 under 10k, every 1000 after, plus a final off-grid row.
    assert rows(10, 2000, None) == list(range(10, 1001, 10)) + list(range(1100, 2001, 100))
    assert rows(10, 12000, None) == (
        list(range(10, 1001, 10)) + list(range(1100, 10001, 100)) + [11000, 12000])
    assert rows(10, 10050, None) == list(range(10, 1001, 10)) + list(range(1100, 10001, 100)) + [10050]
    assert 1010 not in rows(10, 2000, None) and 1990 not in rows(10, 2000, None)
    # Explicit --eval-every stays fixed, including past the adaptive edges.
    assert rows(10, 2000, 10) == list(range(10, 2001, 10))
    assert rows(10, 130, 50) == [50, 100, 130]
    # K > period near a band edge still logs the edge, then quiets down on the new grid.
    jumped = rows(15, 1200, None)
    assert 990 in jumped and 1005 in jumped and 1020 not in jumped and 1110 in jumped
    assert due_eval_row(900, 1050, None) and 1050 in rows(150, 1100, None)
    spanned = rows(30, 10110, None)
    assert 9900 in spanned and 9990 not in spanned and 10020 in spanned
    assert 10050 not in spanned and spanned[-1] == 10110

_assert_eval_cadence()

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
st = {'hands': 0, 'it': 0, 'upd': 0, 'illegal': 0, 'decisions': 0}
if a.resume and os.path.exists(a.out + '/latest.pt'):
    ck = torch.load(a.out + '/latest.pt', map_location=dev, weights_only=False)
    pi_w = ck['nets'][0]['pi.weight']
    if tuple(pi_w.shape) != tuple(nets[0].pi.weight.shape) or 'size.weight' not in ck['nets'][0]:
        raise SystemExit(
            f"refusing to resume {a.out}/latest.pt: found pi {tuple(pi_w.shape)}, "
            f"continuous head is {tuple(nets[0].pi.weight.shape)} plus a size head. "
            "The 6-way discrete run is superseded; start a fresh --out."
        )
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
    Returns per-hand deltas, trajectories, class counts, and raise pot-fractions."""
    K = len(table_nets); n = a.seats
    gens = [play_hand(n, seeds_rng.randrange(n), random.Random(seeds_rng.getrandbits(48))) for _ in range(K)]
    req = [None] * K; res = [None] * K
    traj = [[[] for _ in range(n)] for _ in range(K)]
    counts = [0, 0, 0, 0]
    potfracs = []
    for k in range(K): req[k] = next(gens[k])
    live = K
    while live:
        groups = collections.defaultdict(list)
        for k in range(K):
            if req[k] is not None:
                s, v, m = req[k]
                groups[table_nets[k][s]].append((k, s, featurize(v), m, v))
        for ni, items in groups.items():
            x = torch.from_numpy(np.stack([it[2] for it in items]))
            m = torch.tensor(np.stack([it[3] for it in items]), dtype=torch.bool)
            with torch.no_grad():
                lg, sz, _ = acts[ni](x)
                mu, std = split_size(sz)
                if greedy:
                    cls = masked_logits(lg, m).argmax(-1)
                    z = mu
                else:
                    cls = torch.multinomial(behavior_probs(lg, m, temp, eps), 1).squeeze(-1)
                    explore = torch.rand(cls.shape[0]) < eps
                    z_exp = torch.randn(cls.shape[0]) * EXPLORE_STD
                    z_gau = mu + std * float(temp) * torch.randn(cls.shape[0])
                    z = torch.where(explore, z_exp, z_gau)
            for j, (k, s, f, mm, v) in enumerate(items):
                ai = int(cls[j])
                if not mm[ai]:
                    st['illegal'] += 1
                    raise RuntimeError(f'illegal class {ai} mask={mm}')
                if ai == RAISE:
                    to = latent_to_chips(float(z[j]), v)
                    if not (v['minRaiseTo'] <= to <= v['maxRaiseTo'] - 1):
                        st['illegal'] += 1
                        raise RuntimeError(f'illegal raise-to {to} range {v["minRaiseTo"]}..{v["maxRaiseTo"] - 1}')
                    send = (RAISE, to)
                    zj = float(z[j])
                    potfracs.append(pot_fraction(to, v))
                else:
                    send = (ai, None)
                    zj = 0.0
                counts[ai] += 1
                st['decisions'] += 1
                if collect:
                    traj[k][s].append((f, mm, ai, zj, temp, eps))
                try:
                    req[k] = gens[k].send(send)
                except StopIteration as e:
                    res[k] = e.value; req[k] = None; live -= 1
    return res, traj, counts, potfracs

def greedy_eval():
    r = random.Random(777); tot = np.zeros(a.nets); cnt = np.zeros(a.nets)
    tn = [r.sample(range(a.nets), a.seats) for _ in range(a.greedy_hands)]
    for c in range(0, a.greedy_hands, 50):
        res, _, _, _ = run_tables(tn[c:c + 50], r, 1.0, 0.0, True, False)
        for t, d in zip(tn[c:c + 50], res):
            for s, ni in enumerate(t): tot[ni] += d[s] / 10.0; cnt[ni] += 1   # mbb = delta/100*1000
    return tot / np.maximum(cnt, 1), cnt

def snapshot(i, score):
    L = tops[i]
    if len(L) >= a.keep and score <= min(x[0] for x in L): return False
    path = f"{a.out}/snapshots/net{i}_h{st['hands']}_mbb{score:+.0f}.pt"
    torch.save({'state_dict': {k: v.cpu() for k, v in nets[i].state_dict().items()}, 'hands': st['hands'],
                'greedy_mbb': float(score), 'd_in': D, 'hidden': a.hidden, 'seats': a.seats,
                'arch': 'continuous-v1', 'n_actions': NA}, path)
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
        ac = torch.tensor([b[2] for b in buf[i]], dtype=torch.long, device=dev)
        z = torch.tensor([b[3] for b in buf[i]], dtype=torch.float32, device=dev)
        r = torch.tensor([b[4] for b in buf[i]], dtype=torch.float32, device=dev)
        T = torch.tensor([b[5] for b in buf[i]], dtype=torch.float32, device=dev)
        E = torch.tensor([b[6] for b in buf[i]], dtype=torch.float32, device=dev)
        lg, sz, v = nets[i](x)
        pb = behavior_probs(lg, m, T.unsqueeze(-1), E.unsqueeze(-1))
        logp_c = torch.log(pb.gather(1, ac.unsqueeze(1)).squeeze(1).clamp_min(1e-8))
        mu, std = split_size(sz)                       # network std, T=1
        logp_z = behavior_size_log_prob(z, mu, std * T, E)
        logp = logp_c + (ac == RAISE).float() * logp_z
        adv = (r - v.detach()); adv = (adv - adv.mean()) / (adv.std() + 1e-6)
        pol = torch.softmax(masked_logits(lg, m), -1)
        ent_d = -(pol * torch.log(pol.clamp_min(1e-8))).sum(-1)
        ent = (ent_d + SIZE_ENT_SCALE * pol[:, RAISE].detach() * size_entropy(std)).mean()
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
                'tops': tops, 'rng': rng.getstate(), 'roll': [list(r) for r in roll], 'args': vars(a),
                'arch': 'continuous-v1'}, a.out + '/latest.pt')

eval_cadence = (f"eval_every={a.eval_every}" if a.eval_every is not None
                else "eval=10/<1k,100/<10k,1000")
print(f"device={dev} arch=continuous-v1 d_in={D} hidden={a.hidden} params/net={n_params} "
      f"classes={NA} nets={a.nets} seats={a.seats} hands={a.hands} stack={10000} "
      f"iters={iters} updates={total_updates} warmup={warm} {eval_cadence}", flush=True)
logf = open(a.out + '/eval.csv', 'a')
if st['hands'] == 0:
    logf.write('hands,' + ','.join(f'net{i}_roll_mbb' for i in range(a.nets)) + ',lr,temp,eps,ent_c\n')
buf = [[] for _ in range(a.nets)]
t0 = time.time(); lr = a.lr; ent_c = a.ent0; last_greedy = st['hands']; last_ckpt = st['hands']
win_counts, win_fracs = [0, 0, 0, 0], []
while st['hands'] < a.hands:
    frac = st['hands'] / a.hands
    temp, eps = lin(a.temp0, a.temp1, frac), lin(a.eps0, a.eps1, frac)
    K = min(a.tables, a.hands - st['hands'])
    tn = [rng.sample(range(a.nets), a.seats) for _ in range(K)]
    res, traj, counts, potfracs = run_tables(tn, rng, temp, eps, False, True)
    for c in range(4):
        win_counts[c] += counts[c]
    win_fracs.extend(potfracs)
    for k in range(K):
        for s, ni in enumerate(tn[k]):
            d = res[k][s]
            roll[ni].append(d / 10.0)                       # mbb/hand sample (delta/100*1000)
            rwd = d / a.reward_scale                        # chip-delta reward
            for sample in traj[k][s]:
                f, mm, ai, zj, tp, ep = sample
                buf[ni].append((f, mm, ai, zj, rwd, tp, ep))
    st['hands'] += K; st['it'] += 1
    if st['it'] % a.accum == 0:
        lr, ent_c, ent = update(buf); buf = [[] for _ in range(a.nets)]
    # Same cadence for eval.csv and the detailed stdout line (adaptive bands, or
    # fixed --eval-every). Always one final row. Dist/raise_potx cover the hands
    # since the previous line, so they are not printed every 10 hands at 20M scale.
    if due_eval_row(st['hands'] - K, st['hands'], a.eval_every) or st['hands'] >= a.hands:
        rm = [(sum(r) / len(r) if r else 0.0) for r in roll]
        logf.write(f"{st['hands']}," + ','.join(f'{x:.1f}' for x in rm) + f",{lr:.2e},{temp:.3f},{eps:.3f},{ent_c:.4f}\n"); logf.flush()
        tot = sum(win_counts) or 1
        dist = ' '.join(f'{n / tot:.2f}' for n in win_counts)
        mf = (sum(win_fracs) / len(win_fracs)) if win_fracs else float('nan')
        print(f"h={st['hands']} {time.time()-t0:.0f}s roll_mbb/hand=[" + ' '.join(f'{x:+.0f}' for x in rm) +
              f"] lr={lr:.1e} T={temp:.2f} eps={eps:.3f} ent_c={ent_c:.4f} "
              f"dist[f,c,r,a]={dist} raise_potx={mf:.2f} illegal={st['illegal']}", flush=True)
        win_counts, win_fracs = [0, 0, 0, 0], []
    if st['hands'] - last_greedy >= a.greedy_every or st['hands'] >= a.hands:
        last_greedy = st['hands']
        sc, cnt = greedy_eval()
        saved = [i for i in range(a.nets) if snapshot(i, sc[i])]
        print(f"  GREEDY h={st['hands']} mbb/hand=[" + ' '.join(f'{x:+.0f}' for x in sc) + f"] saved={saved}", flush=True)
        json.dump({str(i): tops[i] for i in range(a.nets)}, open(a.out + '/best3.json', 'w'), indent=1)
    if st['hands'] - last_ckpt >= a.ckpt_every or st['hands'] >= a.hands:
        last_ckpt = st['hands']; save_latest()
if st['illegal'] != 0:
    raise SystemExit(f'illegal actions: {st["illegal"]}')
print('done', st, f'{time.time()-t0:.0f}s', flush=True)
