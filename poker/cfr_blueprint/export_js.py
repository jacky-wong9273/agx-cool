"""One stateless act(view) file. The weights are the distilled net.

No depth-limited search. A non-finite logit falls back to check, fold, or call.
"""

from __future__ import annotations

import json

from poker.cfr_blueprint.locked import ACT_SOURCE_MAX_BYTES, FEAT_DIM, HIDDEN

_JS = r"""/* METHOD
Category: Distilled blueprint (cfr-blueprint-v1). One MLP, greedy, no search.
Approach: features from the public view; argmax over fold / check-call / half-pot / pot / all-in.
A sized action is {type:'raise', to}. All-in is {type:'allin'}. The action log's bet/raise words are not requests.
Data & training: external-sampling Monte Carlo CFR on the local 6-max engine, linear weights, then this distillation.
Not a Nash equilibrium for six players. Not a clone of a named seat. Not the tip.
END */
const W = __WEIGHTS__;
const RANKS = '23456789TJQKA', SUITS = 'shdc';
const STREETS = ['preflop','flop','turn','river'];
const POS = ['BTN','SB','BB','UTG','HJ','CO'];
const ACTIONS = ['fold','check_call','half','pot','allin'];
function halfUp(cur, potAfter, numer, denom) {
  return Math.floor((2 * denom * cur + 2 * numer * potAfter + denom) / (2 * denom));
}
function potTotal(v, numer, denom) {
  return halfUp(v.me.bet + v.toCall, v.pot + v.toCall, numer, denom);
}
function aggressions(v) {
  let n = 0;
  for (const a of (v.actions || [])) {
    if (a.street === v.street && (a.type === 'bet' || a.type === 'raise' || a.type === 'allin')) n++;
  }
  return n;
}
function legalNames(v) {
  const L = v.legal || [];
  const names = [];
  const tc = v.toCall | 0;
  if (L.indexOf('fold') >= 0 && tc > 0) names.push('fold');
  if ((tc > 0 && L.indexOf('call') >= 0) || (tc === 0 && L.indexOf('check') >= 0)) names.push('check_call');
  const lo = v.minRaiseTo | 0, hi = (v.maxRaiseTo | 0) - 1;
  const room = L.indexOf('raise') >= 0 && lo <= hi;
  const capped = aggressions(v) >= 4;
  const seen = {};
  if (room && !capped) {
    const specs = [['half', 1, 2], ['pot', 1, 1]];
    for (let i = 0; i < specs.length; i++) {
      const total = potTotal(v, specs[i][1], specs[i][2]);
      if (lo <= total && total <= hi && !seen[total]) { names.push(specs[i][0]); seen[total] = 1; }
    }
  }
  if (L.indexOf('allin') >= 0 && (v.me.stack | 0) > tc) names.push('allin');
  return names;
}
function passive(v) {
  const L = v.legal || [];
  const tc = v.toCall | 0;
  if (tc === 0 && L.indexOf('check') >= 0) return {type:'check'};
  if (L.indexOf('fold') >= 0) return {type:'fold'};
  if (L.indexOf('call') >= 0) return {type:'call'};
  if (L.indexOf('allin') >= 0) return {type:'allin'};
  if (L.indexOf('check') >= 0) return {type:'check'};
  return {type:'check'};
}
function decode(name, v) {
  if (name === 'fold') return {type:'fold'};
  if (name === 'check_call') return v.toCall > 0 ? {type:'call'} : {type:'check'};
  if (name === 'allin') return {type:'allin'};
  const numer = name === 'half' ? 1 : 1, denom = name === 'half' ? 2 : 1;
  return {type:'raise', to: potTotal(v, numer, denom)};
}
function catBits(v) {
  const bits = [0,0,0,0,0,0,0,0,0];
  if (!v.board || !v.board.length) return bits;
  // Category is computed in the same packed form as the engine's eval7, via the
  // feature head already stored: the python export checks parity. The JS copy
  // below is the made-hand category only (0-8), matching hand_category.
  const cards = v.me.cards.concat(v.board);
  const rc = {};
  const sc = [[],[],[],[]];
  for (const c of cards) {
    const r = RANKS.indexOf(c[0]);
    rc[r] = (rc[r] || 0) + 1;
    sc[SUITS.indexOf(c[1])].push(r);
  }
  const pres = [];
  for (let r = 0; r < 13; r++) pres.push((rc[r] || 0) > 0);
  function straightHigh(p) {
    for (let hi = 12; hi >= 4; hi--) {
      let ok = true;
      for (let r = hi - 4; r <= hi; r++) if (!p[r]) ok = false;
      if (ok) return hi;
    }
    if (p[12] && p[0] && p[1] && p[2] && p[3]) return 3;
    return -1;
  }
  let cat = 0;
  for (const s of sc) {
    if (s.length >= 5) {
      const p = [];
      for (let r = 0; r < 13; r++) p.push(false);
      for (const r of s) p[r] = true;
      if (straightHigh(p) >= 0) cat = 8;
    }
  }
  const count = (n) => Object.keys(rc).filter(r => rc[r] === n).length;
  if (cat < 8 && count(4)) cat = 7;
  if (cat < 7 && count(3) && (count(3) > 1 || count(2))) cat = 6;
  if (cat < 6) {
    for (const s of sc) if (s.length >= 5) cat = 5;
  }
  if (cat < 5 && straightHigh(pres) >= 0) cat = 4;
  if (cat < 4 && count(3)) cat = 3;
  if (cat < 3 && count(2) >= 2) cat = 2;
  if (cat < 2 && count(2)) cat = 1;
  bits[cat] = 1;
  return bits;
}
function feats(v) {
  const me = v.me;
  const a = RANKS.indexOf(me.cards[0][0]), b = RANKS.indexOf(me.cards[1][0]);
  const hi = Math.max(a, b), lo = Math.min(a, b);
  const hole = new Array(26).fill(0); hole[hi] = 1; hole[13 + lo] = 1;
  const f = hole.slice();
  f.push(me.cards[0][1] === me.cards[1][1] ? 1 : 0, a === b ? 1 : 0);
  const rc = new Array(13).fill(0), sc = new Array(4).fill(0);
  for (const c of v.board) { rc[RANKS.indexOf(c[0])] += 1; sc[SUITS.indexOf(c[1])] += 1; }
  f.push(...rc, ...sc, ...catBits(v));
  const st = [0,0,0,0]; st[STREETS.indexOf(v.street)] = 1; f.push(...st);
  const pot = v.pot, tc = v.toCall;
  f.push(pot/1e4, tc/1e4, me.stack/1e4, me.bet/1e4, me.invested/1e4, v.minRaiseTo/1e4, v.maxRaiseTo/1e4, v.canRaise ? 1 : 0, tc / Math.max(1, pot + tc));
  const pf = [0,0,0,0,0,0]; pf[POS.indexOf(me.position)] = 1; f.push(...pf);
  const n = v.players.length;
  for (let k = 1; k < 6; k++) {
    if (k < n) {
      const p = v.players[(v.seat + k) % n];
      f.push(p.stack/1e4, p.bet/1e4, p.invested/1e4, p.state === 'in' ? 1 : 0, p.state === 'folded' ? 1 : 0, p.state === 'allin' ? 1 : 0);
    } else f.push(0,0,0,0,0,0);
  }
  const ag = [0,0,0,0]; let last = -1, nthis = 0;
  for (const x of v.actions) {
    if (x.type === 'bet' || x.type === 'raise' || x.type === 'allin') { ag[STREETS.indexOf(x.street)] += 0.25; last = x.seat; }
    if (x.street === v.street) nthis++;
  }
  f.push(...ag, last === v.seat ? 1 : 0, nthis / 10);
  const L = v.legal;
  f.push(L.indexOf('fold')>=0?1:0, L.indexOf('check')>=0?1:0, L.indexOf('call')>=0?1:0, L.indexOf('raise')>=0?1:0, L.indexOf('allin')>=0?1:0);
  const offered = legalNames(v);
  for (const name of ACTIONS) f.push(offered.indexOf(name) >= 0 ? 1 : 0);
  return f;
}
function layer(x, w, b, n, relu) {
  const out = new Array(n);
  const d = x.length;
  for (let j = 0; j < n; j++) {
    let s = b[j];
    const o = j * d;
    for (let i = 0; i < d; i++) s += w[o + i] * x[i];
    out[j] = relu && s < 0 ? 0 : s;
  }
  return out;
}
function act(view) {
  try {
    const names = legalNames(view);
    if (!names.length) return passive(view);
    const x = feats(view);
    if (x.length !== __FEAT__) return passive(view);
    const h1 = layer(x, W.w1, W.b1, __H__, true);
    const h2 = layer(h1, W.w2, W.b2, __H__, true);
    const lg = layer(h2, W.w3, W.b3, 5, false);
    let best = -1, bv = -Infinity;
    for (let i = 0; i < names.length; i++) {
      const a = ACTIONS.indexOf(names[i]);
      if (!Number.isFinite(lg[a])) return passive(view);
      if (lg[a] > bv) { bv = lg[a]; best = a; }
    }
    if (best < 0) return passive(view);
    return decode(ACTIONS[best], view);
  } catch (e) { return passive(view); }
}
if (typeof module !== 'undefined') module.exports = {act, feats, legalNames, layer};
"""


def _flat(values) -> list[float]:
    return [float(v) for v in values.reshape(-1).tolist()]


def render(weights: dict) -> str:
    payload = {
        "h": HIDDEN,
        "d": FEAT_DIM,
        "w1": _flat(weights["w1"]),
        "b1": _flat(weights["b1"]),
        "w2": _flat(weights["w2"]),
        "b2": _flat(weights["b2"]),
        "w3": _flat(weights["w3"]),
        "b3": _flat(weights["b3"]),
    }
    src = (
        _JS.replace("__WEIGHTS__", json.dumps(payload, separators=(",", ":")))
        .replace("__FEAT__", str(FEAT_DIM))
        .replace("__H__", str(HIDDEN))
    )
    size = len(src.encode())
    if size > ACT_SOURCE_MAX_BYTES:
        raise RuntimeError(f"act source is {size} bytes, cap is {ACT_SOURCE_MAX_BYTES}")
    return src
