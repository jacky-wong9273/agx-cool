"""Export a GRU+GELU snapshot to one AGX act(view) JS file with inline weights.

  python export_js.py --ckpt runs/.../net0.pt --out export/net0.js [--check]

Greedy: argmax class, raise size at z = mu (1x pot when mu is 0). Any throw
or non-finite value returns the passive action. Each act(view) rebuilds the
hero decision sequence from the hand history and replays the GRU from h = 0.
Nothing in the file asks the platform to store h.

Production budget (tip, not the train box). This tree's only written source
cap is 4096 KiB. docs/poker is not on train/poker-v11, and no tighter KiB
figure is recorded here. A ranked match is 240 hands; the old MLP smoke on
this tree was 0.176 ms/act. The act budgets below are the HARD-BLOCK CPU
gate: mean over fixture spots, and the slowest single act in that sample.
"""
import argparse, json, os, random, subprocess
import numpy as np, torch

# 4096 KiB is the source cap printed by this exporter and by export_js.py.
AGX_SOURCE_CAP_KIB = 4096
# Mean act() on the fixture sample. About 100x the MLP smoke, still a small
# slice of one seat in a 240-hand match.
AGX_ACT_MS_MEAN = 20.0
# Slowest single act() in the same sample, including a multi-decision recompute.
AGX_ACT_MS_WORST = 50.0

JS_TMPL = r'''/* METHOD
Category: Neural policy (poker-v11, single-layer GRU __D__->__H__ then Linear->GELU -> 4 class logits + size mu/log_std), greedy, weights inlined. 6-max tip-bound. NOT A TIP.
Approach: each act(view) recomputes this seat's decision sequence from the hand action history and replays the GRU from h=0. No platform-persisted hidden state. Legal-action masking; argmax class. Raise/bet size is z=mu mapped onto [minRaiseTo, maxRaiseTo-1], with z=0 a 1x pot size. all-in stays legal when chips remain even if canRaise is false. Non-finite or thrown act returns passive.
Data & training: v11 league (6 learnable GRU nets + frozen PFSP with MAIN v10 pinned) on two 6-max tables, GAE(lambda)+clipped PPO, continuous raise; snapshots picked by a duplicate panel vs MAIN v10. v10 MAIN stays the live tip. No external data. Not the tip.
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
function erf_(x) {
  const sign = x < 0 ? -1 : 1, ax = Math.abs(x);
  const a1 = 0.254829592, a2 = -0.284496736, a3 = 1.421413741, a4 = -1.453152027, a5 = 1.061405429, p = 0.3275911;
  const t = 1 / (1 + p * ax);
  const y = 1 - (((((a5 * t + a4) * t) + a3) * t + a2) * t + a1) * t * Math.exp(-ax * ax);
  return sign * y;
}
function gelu_(v) {
  const out = new Array(v.length), s = Math.SQRT2;
  for (let i = 0; i < v.length; i++) { const x = v[i]; out[i] = 0.5 * x * (1 + erf_(x / s)); }
  return out;
}
function gemv_(w, b, x, n, d) {
  const out = new Array(n);
  for (let j = 0; j < n; j++) { let s = b[j]; const o = j * d; for (let i = 0; i < d; i++) s += w[o + i] * x[i]; out[j] = s; }
  return out;
}
function sig_(x) {
  if (x >= 0) { const z = Math.exp(-x); return 1 / (1 + z); }
  const z = Math.exp(x); return z / (1 + z);
}
function gruStep_(x, h) {
  const H = W.h, D = x.length;
  const gi = gemv_(W.w_ih, W.b_ih, x, 3 * H, D);
  const gh = gemv_(W.w_hh, W.b_hh, h, 3 * H, H);
  const nh = new Array(H), r = new Array(H), z = new Array(H);
  for (let i = 0; i < H; i++) { r[i] = sig_(gi[i] + gh[i]); z[i] = sig_(gi[H + i] + gh[H + i]); }
  for (let i = 0; i < H; i++) {
    const n = Math.tanh(gi[2 * H + i] + r[i] * gh[2 * H + i]);
    nh[i] = (1 - z[i]) * n + z[i] * h[i];
  }
  return nh;
}
function finite_(a) { for (let i = 0; i < a.length; i++) if (!Number.isFinite(a[i])) return false; return true; }
function forwardSeq_(xs) {
  let h = new Array(W.h).fill(0);
  const hs = [], lg = [], sz = [];
  for (let t = 0; t < xs.length; t++) {
    if (!finite_(xs[t])) return null;
    h = gruStep_(xs[t], h);
    if (!finite_(h)) return null;
    const y = gelu_(gemv_(W.w_proj, W.b_proj, h, W.h, W.h));
    if (!finite_(y)) return null;
    hs.push(h.slice());
    lg.push(gemv_(W.wp, W.bp, y, 4, W.h));
    sz.push(gemv_(W.ws, W.bs, y, 2, W.h));
  }
  return {h: hs, l: lg, s: sz};
}
function decisionSeq_(v) {
  const n = v.players.length, button = v.button | 0, hero = v.seat | 0;
  const sb = (v.level && v.level.sb) || 50, bb = (v.level && v.level.bb) || 100;
  const by = new Array(n);
  for (let i = 0; i < n; i++) by[v.players[i].seat] = v.players[i];
  const initial = new Array(n);
  for (let s = 0; s < n; s++) initial[s] = (by[s].stack | 0) + (by[s].invested | 0);
  const boardFull = v.board || [], hole = v.me.cards, actions = v.actions || [];
  let ai = 0;
  const names = n === 6 ? POSN : (n === 5 ? ['BTN','SB','BB','UTG','CO'] : ['BTN','SB','BB','UTG']);
  function pos(s) { return names[(s - button + n * 8) % n]; }
  const stack = initial.slice(), bet = new Array(n).fill(0), inv = new Array(n).fill(0), state = new Array(n).fill('in');
  function put(s, to) {
    to = to | 0; const amt = to - bet[s];
    if (amt < 0 || amt > stack[s]) throw new Error('chip');
    stack[s] -= amt; bet[s] = to; inv[s] += amt;
    if (stack[s] === 0) state[s] = 'allin';
  }
  const sbs = (button + 1) % n, bbs = (button + 2) % n;
  put(sbs, sb); put(bbs, bb);
  const seq = [], streets = STREETS;
  let board = [];
  for (let st = 0; st < 4; st++) {
    let live = 0; for (let s = 0; s < n; s++) if (state[s] !== 'folded') live++;
    if (live <= 1) break;
    let curbet, lastRaise, ptr;
    if (st > 0) {
      board = st === 1 ? boardFull.slice(0, 3) : (st === 2 ? boardFull.slice(0, 4) : boardFull.slice(0, 5));
      for (let s = 0; s < n; s++) bet[s] = 0;
      curbet = 0; lastRaise = bb; ptr = (button + 1) % n;
    } else { curbet = bb; lastRaise = bb; ptr = (bbs + 1) % n; board = []; }
    const raiseOk = new Array(n).fill(true), pending = {};
    for (let s = 0; s < n; s++) if (state[s] === 'in') pending[s] = 1;
    let guard = 0;
    while (Object.keys(pending).length) {
      if (++guard > 400) throw new Error('replay');
      const ins = [];
      for (let s = 0; s < n; s++) if (state[s] === 'in') ins.push(s);
      live = 0; for (let s = 0; s < n; s++) if (state[s] !== 'folded') live++;
      if (live <= 1) break;
      if (ins.length === 1 && curbet - bet[ins[0]] <= 0) break;
      if (!pending[ptr]) { ptr = (ptr + 1) % n; continue; }
      const s = ptr;
      const toCall = Math.min(curbet - bet[s], stack[s]);
      const maxTo = bet[s] + stack[s], fullMin = curbet + lastRaise;
      const canRaise = !!(raiseOk[s] && ins.length - 1 >= 1 && stack[s] > toCall && maxTo >= fullMin);
      const minTo = Math.min(fullMin, maxTo), canAllin = stack[s] > 0;
      let pot = 0; for (let q = 0; q < n; q++) pot += inv[q];
      const legal = toCall > 0 ? ['fold', 'call'] : ['check'];
      if (canRaise) legal.push(curbet > 0 ? 'raise' : 'bet');
      if (canAllin) legal.push('allin');
      const players = [];
      for (let q = 0; q < n; q++) players.push({seat: q, stack: stack[q], bet: bet[q], invested: inv[q], state: state[q], position: pos(q)});
      const snap = {seat: s, street: streets[st], button: button, pot: pot, level: {sb: sb, bb: bb},
        me: {seat: s, cards: s === hero ? hole : ['2s', '3d'], stack: stack[s], bet: bet[s], invested: inv[s], position: pos(s)},
        board: board.slice(), players: players, actions: actions.slice(0, ai),
        toCall: toCall, minRaiseTo: minTo, maxRaiseTo: maxTo, canRaise: canRaise, legal: legal};
      if (s === hero) seq.push(feats(snap));
      if (ai >= actions.length) { if (s !== hero) throw new Error('seat'); return seq; }
      const actn = actions[ai++];
      if ((actn.seat | 0) !== s) throw new Error('order');
      const typ = actn.type;
      if (typ === 'fold') state[s] = 'folded';
      else if (typ === 'check') {}
      else if (typ === 'call') put(s, actn.to | 0);
      else if (typ === 'bet' || typ === 'raise' || typ === 'allin') {
        const prev = curbet; put(s, actn.to | 0); const to = bet[s], size = to - prev;
        if (size >= lastRaise) { lastRaise = size; for (let o = 0; o < n; o++) if (o !== s) raiseOk[o] = true; }
        curbet = to;
        for (let o = 0; o < n; o++) if (o !== s && state[o] === 'in') pending[o] = 1;
      } else throw new Error('type');
      delete pending[s]; raiseOk[s] = false; ptr = (ptr + 1) % n;
    }
  }
  throw new Error('replay');
}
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
  if (v.canRaise && hi >= lo && (L.includes('raise') || L.includes('bet'))) m[2] = true;
  return m;
}
function passive_(v) {
  const L = v.legal || [];
  if ((v.toCall === 0 || v.toCall == null) && L.includes('check')) return {type: 'check'};
  if (L.includes('fold')) return {type: 'fold'};
  if (L.includes('call')) return {type: 'call'};
  if (L.includes('allin')) return {type: 'allin'};
  if (L.includes('check')) return {type: 'check'};
  return {type: 'check'};
}
function classify_(lg, sz, view) {
  const m = masked_(view);
  let best = -1, bv = -Infinity;
  for (let a = 0; a < 4; a++) {
    if (!m[a]) continue;
    if (!Number.isFinite(lg[a])) return passive_(view);
    if (lg[a] > bv) { bv = lg[a]; best = a; }
  }
  if (best < 0 || best === 1) return view.toCall > 0 ? {type: 'call'} : {type: 'check'};
  if (best === 0) return {type: 'fold'};
  if (best === 3) return {type: 'allin'};
  const to = raiseTo_(view, sz[0]);
  if (!Number.isFinite(to)) return passive_(view);
  const L = view.legal || [];
  return {type: L.includes('raise') ? 'raise' : 'bet', to: to};
}
function heads_(view) {
  const seq = decisionSeq_(view);
  const fwd = forwardSeq_(seq);
  if (!fwd) return [[NaN, NaN, NaN, NaN], [NaN, NaN]];
  const last = fwd.l.length - 1;
  return [fwd.l[last], fwd.s[last]];
}
function act(view) {
  try {
    const seq = decisionSeq_(view);
    if (!seq || !seq.length) return passive_(view);
    const fwd = forwardSeq_(seq);
    if (!fwd) return passive_(view);
    const last = fwd.l.length - 1;
    return classify_(fwd.l[last], fwd.s[last], view);
  } catch (e) {
    try { return passive_(view || {}); }
    catch (e2) { return {type: 'check'}; }
  }
}
if (typeof module !== 'undefined') module.exports = {act, feats, gelu_, erf_, gruStep_, forwardSeq_, decisionSeq_, heads_, classify_, masked_, passive_, raiseTo_, potUnit_};
'''


def _flat(t, sig):
    vals = t.detach().float().cpu().flatten().tolist()
    if sig is None:
        return [float(x) for x in vals]
    return [float(f"{x:.{sig}g}") for x in vals]


def export(ckpt, out, sig=6):
    ck = torch.load(ckpt, map_location='cpu', weights_only=False)
    sd = ck['state_dict']
    H = int(ck['hidden'])
    D = int(ck['d_in'])
    if 'gru.weight_ih_l0' not in sd:
        raise SystemExit(
            'checkpoint is not the GRU trunk. Old ReLU MLP .pt files are not exportable '
            'as this tip. Train a fresh GRU run.'
        )
    if sd['pi.weight'].shape[0] != 4 or 'size.weight' not in sd:
        raise SystemExit('checkpoint is not continuous-v1 (need 4-way pi and a size head)')
    if sd['gru.weight_ih_l0'].shape[0] != 3 * H or sd['gru.weight_ih_l0'].shape[1] != D:
        raise SystemExit('GRU weight shape does not match checkpoint hidden/d_in')
    r = lambda t: _flat(t, sig)
    W = {
        'h': H,
        'd': D,
        'w_ih': r(sd['gru.weight_ih_l0']),
        'w_hh': r(sd['gru.weight_hh_l0']),
        'b_ih': r(sd['gru.bias_ih_l0']),
        'b_hh': r(sd['gru.bias_hh_l0']),
        'w_proj': r(sd['proj.weight']),
        'b_proj': r(sd['proj.bias']),
        'wp': r(sd['pi.weight']),
        'bp': r(sd['pi.bias']),
        'ws': r(sd['size.weight']),
        'bs': r(sd['size.bias']),
    }
    src = JS_TMPL.replace('__WEIGHTS__', json.dumps(W, separators=(',', ':')))
    src = src.replace('__D__', str(D)).replace('__H__', str(H))
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    open(out, 'w').write(src)
    size = len(src.encode())
    if size > AGX_SOURCE_CAP_KIB * 1024:
        raise SystemExit(
            f'export exceeds the AGX production source cap '
            f'({size / 1024:.0f} KiB > {AGX_SOURCE_CAP_KIB} KiB)'
        )
    return ck, size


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
    from sequence import decision_sequence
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
        "let sum=0,max=0;const o=vs.map(v=>{const t1=process.hrtime.bigint();const a=m.act(v);"
        "const dt=Number(process.hrtime.bigint()-t1)/1e6;sum+=dt;if(dt>max)max=dt;"
        "const seq=m.decisionSeq_(v);const fwd=m.forwardSeq_(seq);const last=fwd.l.length-1;"
        "return {f:m.feats(v),seq:seq,l:fwd.l[last],s:fwd.s[last],h:fwd.h,a:a,"
        "t0:m.raiseTo_(v,0),tmu:m.raiseTo_(v,fwd.s[last][0])};});"
        "console.log(JSON.stringify({o,ms:sum/vs.length,max}));")
    out = json.loads(subprocess.check_output(['node', '/tmp/_chk.js']))
    fe = le = se = he = sq = 0.0
    bad, mism, size_mism = [], 0, 0
    for v, o in zip(views, out['o']):
        f = featurize(v)
        fe = max(fe, float(np.abs(f - np.array(o['f'], dtype=np.float64)).max()))
        seq = decision_sequence(v)
        js_seq = np.array(o['seq'], dtype=np.float64)
        sq = max(sq, float(np.abs(seq - js_seq).max()))
        with torch.no_grad():
            xt = torch.from_numpy(seq).unsqueeze(0)
            lg, sz, _val, _h = net(xt)
            h = None
            hs = []
            for t in range(seq.shape[0]):
                _lg, _sz, _v, h = net(xt[:, t], h)
                hs.append(h[0].numpy())
        l = lg[0, -1].numpy(); s = sz[0, -1].numpy()
        le = max(le, float(np.abs(l - np.array(o['l'], dtype=np.float64)).max()))
        se = max(se, float(np.abs(s - np.array(o['s'], dtype=np.float64)).max()))
        he = max(he, float(np.abs(np.stack(hs) - np.array(o['h'], dtype=np.float64)).max()))
        if latent_to_chips(0.0, v) != o['t0'] or latent_to_chips(float(o['s'][0]), v) != o['tmu']:
            size_mism += 1
        py = _py_act(l, s[0], v)
        if py.get('type') != o['a'].get('type') or py.get('to') != o['a'].get('to'):
            mism += 1
        if not _legal_action(v, o['a']):
            bad.append(o['a'])
    kib = os.path.getsize(js) / 1024.0
    print(
        f'parity over {len(views)} views: feature max-abs {fe:.2e}, seq max-abs {sq:.2e}, '
        f'logit max-abs {le:.2e}, size max-abs {se:.2e}, hidden max-abs {he:.2e}, '
        f'size-map mismatches {size_mism}, action mismatches {mism}, illegal actions {len(bad)}, '
        f'JS act mean {out["ms"]:.3f} ms/call max {out["max"]:.3f} ms, source {kib:.0f} KiB '
        f'(cap {AGX_SOURCE_CAP_KIB} KiB, mean budget {AGX_ACT_MS_MEAN} ms, worst budget {AGX_ACT_MS_WORST} ms)'
    )
    if (
        not views or fe > 1e-4 or sq > 1e-4 or le > 1e-4 or se > 1e-4 or he > 1e-4
        or size_mism or mism or bad
        or kib > AGX_SOURCE_CAP_KIB
        or out['ms'] > AGX_ACT_MS_MEAN
        or out['max'] > AGX_ACT_MS_WORST
    ):
        raise SystemExit('export parity failed or AGX production budget exceeded')
    return {
        'views': len(views),
        'feature': fe,
        'sequence': sq,
        'logit': le,
        'size': se,
        'hidden': he,
        'ms_mean': out['ms'],
        'ms_max': out['max'],
        'kib': kib,
    }


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--ckpt', required=True); ap.add_argument('--out', default='export/net.js')
    ap.add_argument('--check', action='store_true'); a = ap.parse_args()
    ck, size = export(a.ckpt, a.out)
    print(f'wrote {a.out} ({size/1024:.0f} KiB, source limit {AGX_SOURCE_CAP_KIB} KiB) arch={ck.get("arch", "?")} trunk={ck.get("trunk", "gru")}')
    if a.check: check(a.ckpt, a.out)
