"""Export a continuous-size snapshot to one AGX act(view) JS file with inline weights.
  python export_js.py --ckpt runs/.../net0_h....pt --out export/net0.js [--check]
Greedy: argmax class, raise size at z = mu (1x pot when mu is 0). Any throw/NaN -> passive.
The 6-way discrete head is not exportable. No hidden state.
"""
import argparse, json, os, random, subprocess, sys
import numpy as np, torch

JS_TMPL = r'''/* METHOD
Category: Neural policy (poker-v9nn continuous-v1, MLP __D__->__H__->__H__ -> 4 class logits + size mu/log_std), greedy, weights inlined. 6-max tip-bound.
Approach: features from own cards + public state; legal-action masking; argmax class. Raise/bet size is z=mu mapped onto [minRaiseTo, maxRaiseTo-1], with z=0 a 1x pot size. all-in stays legal when chips remain even if canRaise is false.
Data & training: self-play among 6 Gaussian-init nets on 6-max (BTN/SB/BB/UTG/HJ/CO). --seats 4 is research-only, off the tip path. A2C on chip delta, no early stop; no external data. Not the tip.
END */
const W = __WEIGHTS__;
const R_ = '23456789TJQKA', S_ = 'shdc', POSN = ['BTN','SB','BB','UTG','HJ','CO'], STREETS = ['preflop','flop','turn','river'];
const POT_FRAC = 1.0, U_EPS = 1e-4, Z_CLIP = 20;
function straight_(set) { const p = new Set(set); if (p.has(14)) p.add(1); let run = 0;
  for (let r = 1; r <= 14; r++) { run = p.has(r) ? run + 1 : 0; if (run >= 5) return true; } return false; }
function made_(v) {
  const cards = v.me.cards.concat(v.board), counts = {}, suits = {};
  for (const c of cards) { const r = R_.indexOf(c[0]) + 2; counts[r] = (counts[r] || 0) + 1; (suits[c[1]] = suits[c[1]] || []).push(r); }
  const groups = Object.values(counts).sort((a, b) => b - a);
  const flush = Object.values(suits).find(x => x.length >= 5);
  const straight = straight_(Object.keys(counts).map(Number));
  let cat = 0;
  if (flush && straight_(flush)) cat = 8; else if (groups[0] === 4) cat = 7;
  else if (groups[0] === 3 && groups.length > 1 && groups[1] >= 2) cat = 6; else if (flush) cat = 5;
  else if (straight) cat = 4; else if (groups[0] === 3) cat = 3;
  else if (groups.length > 1 && groups[0] === 2 && groups[1] === 2) cat = 2; else if (groups[0] === 2) cat = 1;
  const br = v.board.map(c => R_.indexOf(c[0]) + 2), hr = v.me.cards.map(c => R_.indexOf(c[0]) + 2);
  const pocket = hr[0] === hr[1], top = br.length ? Math.max(...br) : 0;
  const uses = pocket || hr.some(r => br.includes(r));
  const tp = uses && (hr.includes(top) || (pocket && hr[0] > top));
  const fd = Object.entries(suits).some(([s, x]) => x.length === 4 && v.me.cards.some(c => c[1] === s));
  const pres = new Set(Object.keys(counts).map(Number)); if (pres.has(14)) pres.add(1);
  let sd = false; for (let a = 1; a <= 10; a++) { let h = 0; for (let r = a; r < a + 5; r++) if (pres.has(r)) h++; if (h === 4) sd = true; }
  return [cat, uses, tp, fd, sd && !straight];
}
function pre_(v) {
  const a = R_.indexOf(v.me.cards[0][0]) + 2, b = R_.indexOf(v.me.cards[1][0]) + 2, hi = Math.max(a, b), lo = Math.min(a, b);
  const base = hi === 14 ? 10 : hi === 13 ? 8 : hi === 12 ? 7 : hi === 11 ? 6 : hi / 2;
  if (a === b) return Math.max(5, base * 2);
  const gap = hi - lo - 1, pen = gap <= 0 ? 0 : gap === 1 ? 1 : gap === 2 ? 2 : gap === 3 ? 4 : 5;
  return base + (v.me.cards[0][1] === v.me.cards[1][1] ? 2 : 0) - pen + (gap <= 1 && hi < 12 ? 1 : 0);
}
function feats(v) {
  const me = v.me, f = [], a = R_.indexOf(me.cards[0][0]), b = R_.indexOf(me.cards[1][0]);
  const oh = new Array(26).fill(0); oh[Math.max(a, b)] = 1; oh[13 + Math.min(a, b)] = 1; f.push(...oh);
  f.push(me.cards[0][1] === me.cards[1][1] ? 1 : 0, a === b ? 1 : 0, pre_(v) / 20);
  const rc = new Array(13).fill(0), sc = new Array(4).fill(0);
  for (const c of v.board) { rc[R_.indexOf(c[0])] += 0.25; sc[S_.indexOf(c[1])] += 0.2; }
  f.push(...rc, ...sc);
  const m = made_(v), cf = new Array(9).fill(0); cf[m[0]] = 1; f.push(...cf, +m[1], +m[2], +m[3], +m[4]);
  const sf = [0, 0, 0, 0]; sf[STREETS.indexOf(v.street)] = 1; f.push(...sf);
  const pot = v.pot, tc = v.toCall, nact = v.players.filter(p => p.state !== 'folded').length;
  f.push(pot / 1e4, tc / 1e4, tc / Math.max(1, pot + tc), me.stack / 1e4, me.bet / 1e4, me.invested / 1e4,
    Math.min(me.stack / Math.max(1, pot), 20) / 20, v.minRaiseTo / 1e4, v.canRaise ? 1 : 0, nact / 6);
  const pf = [0, 0, 0, 0, 0, 0]; pf[POSN.indexOf(me.position)] = 1; f.push(...pf);
  const n = v.players.length;
  for (let k = 1; k < 6; k++) { if (k < n) { const p = v.players[(v.seat + k) % n];
    f.push(p.stack / 1e4, p.bet / 1e4, p.invested / 1e4, +(p.state === 'in'), +(p.state === 'folded'), +(p.state === 'allin')); }
    else f.push(0, 0, 0, 0, 0, 0); }
  const ag = [0, 0, 0, 0]; let last = -1, nthis = 0;
  for (const x of v.actions) { if (x.type === 'bet' || x.type === 'raise' || x.type === 'allin') { ag[STREETS.indexOf(x.street)] += 0.25; last = x.seat; }
    if (x.street === v.street) nthis++; }
  f.push(...ag, last === v.seat ? 1 : 0, nthis / 10);
  const lg = v.legal; f.push(+lg.includes('fold'), +lg.includes('check'), +lg.includes('call'), +(lg.includes('raise') || lg.includes('bet')), +lg.includes('allin'));
  return f;
}
function layer_(x, w, b, n, relu) { const out = new Array(n); const d = x.length;
  for (let j = 0; j < n; j++) { let s = b[j]; const o = j * d; for (let i = 0; i < d; i++) s += w[o + i] * x[i]; out[j] = relu && s < 0 ? 0 : s; } return out; }
function heads_(x) {
  const h1 = layer_(x, W.w1, W.b1, W.h, true), h2 = layer_(h1, W.w2, W.b2, W.h, true);
  return [layer_(h2, W.wp, W.bp, 4, false), layer_(h2, W.ws, W.bs, 2, false)];
}
function logits_(x) { return heads_(x)[0]; }
function potUnit_(v) {
  const lo = v.minRaiseTo, hi = v.maxRaiseTo - 1;
  if (!(hi > lo)) return {u: 0.5, lo: lo, hi: hi};
  const span = hi - lo, cur = v.me.bet + v.toCall, raw = cur + POT_FRAC * (v.pot + v.toCall);
  let u = (raw - lo) / span;
  if (u < U_EPS) u = U_EPS; else if (u > 1 - U_EPS) u = 1 - U_EPS;
  return {u: u, lo: lo, hi: hi};
}
function raiseTo_(v, z) {
  const p = potUnit_(v);
  if (!(p.hi > p.lo)) return p.lo;
  let zc = z; if (zc > Z_CLIP) zc = Z_CLIP; else if (zc < -Z_CLIP) zc = -Z_CLIP;
  const u = p.u / (p.u + (1 - p.u) * Math.exp(-zc));
  let to = Math.floor(p.lo + u * (p.hi - p.lo) + 0.5);
  if (to < p.lo) to = p.lo; if (to > p.hi) to = p.hi;
  return to;
}
function masked_(v) {
  const L = v.legal || [];
  const stack = v.me && typeof v.me.stack === 'number' ? v.me.stack : 0;
  const lo = v.minRaiseTo, hi = v.maxRaiseTo - 1;
  const m = [L.includes('fold'), true, false, L.includes('allin') || stack > 0];
  // Not gated only on canRaise: all-in is index 3. Sized raise needs a non-all-in total.
  if (v.canRaise && hi >= lo && (L.includes('raise') || L.includes('bet'))) m[2] = true;
  return m;
}
function passive_(v) {
  // Tip safeLegal order, and example p4 passive: consult legal.includes.
  // Check when it is free; else fold, call, allin. Never throw (act() calls this from catch).
  const L = v.legal || [];
  if ((v.toCall === 0 || v.toCall == null) && L.includes('check')) return {type: 'check'};
  if (L.includes('fold')) return {type: 'fold'};
  if (L.includes('call')) return {type: 'call'};
  if (L.includes('allin')) return {type: 'allin'};
  if (L.includes('check')) return {type: 'check'};
  return {type: 'check'};
}
function act(view) {
  try {
    const x = feats(view), hs = heads_(x), lg = hs[0], m = masked_(view);
    let best = -1, bv = -Infinity;
    for (let a = 0; a < 4; a++) { if (!m[a]) continue; if (!Number.isFinite(lg[a])) return passive_(view); if (lg[a] > bv) { bv = lg[a]; best = a; } }
    if (best < 0 || best === 1) return view.toCall > 0 ? {type: 'call'} : {type: 'check'};
    if (best === 0) return {type: 'fold'};
    if (best === 3) return {type: 'allin'};
    const to = raiseTo_(view, hs[1][0]);
    if (!Number.isFinite(to)) return passive_(view);
    const L = view.legal || [];
    return {type: L.includes('raise') ? 'raise' : 'bet', to: to};
  } catch (e) { return passive_(view); }
}
if (typeof module !== 'undefined') module.exports = {act, feats, logits_, heads_, masked_, passive_, raiseTo_, potUnit_};
'''


def export(ckpt, out):
    ck = torch.load(ckpt, map_location='cpu', weights_only=False)
    sd = ck['state_dict']; H = ck['hidden']; D = ck['d_in']
    if sd['pi.weight'].shape[0] != 4 or 'size.weight' not in sd:
        raise SystemExit('checkpoint is not continuous-v1 (need 4-way pi and a size head)')
    r = lambda t: [float(f'{x:.6g}') for x in t.flatten().tolist()]
    W = {'h': H, 'w1': r(sd['fc1.weight']), 'b1': r(sd['fc1.bias']),
         'w2': r(sd['fc2.weight']), 'b2': r(sd['fc2.bias']),
         'wp': r(sd['pi.weight']), 'bp': r(sd['pi.bias']),
         'ws': r(sd['size.weight']), 'bs': r(sd['size.bias'])}   # value head not exported
    src = JS_TMPL.replace('__WEIGHTS__', json.dumps(W, separators=(',', ':'))).replace('__D__', str(D)).replace('__H__', str(H))
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    open(out, 'w').write(src)
    return ck, len(src.encode())


def _py_act(logits, mu, view):
    from sizing import class_mask, latent_to_chips
    m = class_mask(view)
    best, bv = -1, -1e300
    for a in range(4):
        if not m[a]:
            continue
        if float(logits[a]) > bv:
            bv = float(logits[a]); best = a
    if best < 0 or best == 1:
        return {'type': 'call' if view['toCall'] > 0 else 'check'}
    if best == 0:
        return {'type': 'fold'}
    if best == 3:
        return {'type': 'allin'}
    to = latent_to_chips(float(mu), view)
    return {'type': 'raise' if 'raise' in view['legal'] else 'bet', 'to': to}


def _legal_action(view, act):
    t = act.get('type')
    L = view['legal']
    if t == 'allin':
        return t in L or view['me']['stack'] > 0
    if t in ('bet', 'raise'):
        to = act.get('to')
        return t in L and isinstance(to, int) and not isinstance(to, bool) and view['minRaiseTo'] <= to <= view['maxRaiseTo'] - 1
    return t in L


def check(ckpt, js, n=300):
    from poker import play_hand, sample_action
    from features import featurize
    from model import PokerNet
    from sizing import latent_to_chips
    ck = torch.load(ckpt, map_location='cpu', weights_only=False)
    net = PokerNet(ck['d_in'], ck['hidden']); net.load_state_dict(ck['state_dict']); net.eval()
    rng = random.Random(5); views = []
    for i in range(n):
        nseats = int(ck.get('seats', 6))
        g = play_hand(nseats, i % nseats, rng)
        try:
            s, v, m = next(g)
            while True:
                if rng.random() < 0.3:
                    views.append(json.loads(json.dumps(v)))
                s, v, m = g.send(sample_action(rng, v, m))
        except StopIteration:
            pass
    open('/tmp/_views.json', 'w').write(json.dumps(views))
    open('/tmp/_chk.js', 'w').write(
        f"const m=require('{os.path.abspath(js)}');const vs=require('/tmp/_views.json');"
        "let t=process.hrtime.bigint();const o=vs.map(v=>{const h=m.heads_(m.feats(v));"
        "return {f:m.feats(v),l:h[0],s:h[1],a:m.act(v),t0:m.raiseTo_(v,0),tmu:m.raiseTo_(v,h[1][0])};});"
        "const dt=Number(process.hrtime.bigint()-t)/1e6/vs.length;console.log(JSON.stringify({o,ms:dt}));")
    out = json.loads(subprocess.check_output(['node', '/tmp/_chk.js']))
    fe = le = se = 0.0
    bad, mism, size_mism = [], 0, 0
    for v, o in zip(views, out['o']):
        f = featurize(v)
        fe = max(fe, float(np.abs(f - np.array(o['f'], dtype=np.float64)).max()))
        with torch.no_grad():
            lg, sz, _ = net(torch.from_numpy(f)[None])
        l = lg[0].numpy(); s = sz[0].numpy()
        le = max(le, float(np.abs(l - np.array(o['l'], dtype=np.float64)).max()))
        se = max(se, float(np.abs(s - np.array(o['s'], dtype=np.float64)).max()))
        if latent_to_chips(0.0, v) != o['t0'] or latent_to_chips(float(o['s'][0]), v) != o['tmu']:
            size_mism += 1
        py = _py_act(l, s[0], v)
        if py.get('type') != o['a'].get('type') or py.get('to') != o['a'].get('to'):
            mism += 1
        if not _legal_action(v, o['a']):
            bad.append(o['a'])
    print(f'parity over {len(views)} views: feature max-abs {fe:.2e}, logit max-abs {le:.2e}, '
          f'size max-abs {se:.2e}, size-map mismatches {size_mism}, action mismatches {mism}, '
          f'illegal actions {len(bad)}, JS act+feats avg {out["ms"]:.3f} ms/call')
    if not views or fe > 1e-4 or le > 1e-4 or se > 1e-4 or size_mism or mism or bad:
        raise SystemExit('export parity failed')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--ckpt', required=True); ap.add_argument('--out', default='export/net.js')
    ap.add_argument('--check', action='store_true'); a = ap.parse_args()
    ck, size = export(a.ckpt, a.out)
    print(f'wrote {a.out} ({size/1024:.0f} KiB, source limit 4096 KiB) arch={ck.get("arch", "?")}')
    if a.check: check(a.ckpt, a.out)
