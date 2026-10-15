// Poker smoke: H1-v5.1 AD hard checks, H1-v7 HJ/UTG checks, H1-v8 BB/SB vs UTG.
// H1-v8: SB and BB 3-bet the medium band (77–JJ, AQ, AJs+, KQs) to 3× a single
// uncalled UTG min-open. BTN does not. A caller still blocks the line. HJ vs UTG
// stays on the H1-v7 path. Base runscript is jam-parity only (418d984).
// Usage: node poker/sim/smoke.js <runscript> <base runscript (418d984)> [training.jsonl ...]
'use strict';
const fs = require('fs');
const vm = require('vm');

const [heroPath, basePath, ...traces] = process.argv.slice(2);
let failed = 0;
function check(ok, label, detail) {
  console.log((ok ? 'PASS ' : 'FAIL ') + label + (detail !== undefined ? ' — ' + detail : ''));
  if (!ok) failed++;
}
function load(p, patch) {
  let src = fs.readFileSync(p, 'utf8');
  if (patch) src = patch(src);
  const ctx = vm.createContext({Math, JSON, Number, Array, Object, Set, Map, String, Error});
  vm.runInContext(src + '\n;this.__act = act;', ctx, {timeout: 2000});
  return v => ctx.__act(JSON.parse(JSON.stringify(v)));
}
const hero = load(heroPath);
const base = load(basePath);
const heroNoSb = load(heroPath, s => s.replace('const SB_STEAL = true;', 'const SB_STEAL = false;'));

const RANKS = '23456789TJQKA', SUITS = 'cdhs';
const ALL = [];
for (let i = 0; i < 52; i++) for (let j = i + 1; j < 52; j++) ALL.push([RANKS[i >> 2] + SUITS[i & 3], RANKS[j >> 2] + SUITS[j & 3]]);
const POS = ['BTN', 'SB', 'BB', 'UTG', 'HJ', 'CO'];

function legalShape(v, out) {
  if (!out || typeof out !== 'object' || typeof out.type !== 'string') return 'no type';
  const L = v.legal || [];
  if (L.length && !L.includes(out.type)) return 'type not legal: ' + out.type;
  const sized = out.type === 'bet' || out.type === 'raise';
  if (!sized && out.to !== undefined) return 'to on ' + out.type;
  if (sized) {
    if (!Number.isInteger(out.to)) return 'to not integer';
    if (out.to < v.minRaiseTo || out.to > v.maxRaiseTo) return 'to out of range';
  }
  return null;
}

// A view builder: seats ordered BTN, SB, BB, UTG, HJ, CO from seat 0.
function view(o) {
  const me = o.pos;
  const seatOf = p => POS.indexOf(p);
  const players = POS.map((p, i) => ({seat: i, player: i, stack: 10000, bet: 0, invested: 0, state: 'in', position: p}));
  const v = {
    rules: 'rsi-poker-4.0', hand: 1, rotation: 0, rotationHand: 2, handsPerRotation: 40, startingStack: 10000,
    seat: seatOf(me), player: seatOf(me), street: o.street || 'preflop', board: o.board || [], button: 0,
    pot: o.pot, level: o.level === undefined ? {sb: 50, bb: 100} : o.level,
    me: {seat: seatOf(me), player: seatOf(me), cards: o.cards, stack: o.stack === undefined ? 10000 : o.stack, bet: o.bet || 0, invested: o.bet || 0, position: me},
    players, actions: o.actions || [], recent: [], toCall: o.toCall, minRaiseTo: o.min, maxRaiseTo: o.max === undefined ? 10000 : o.max,
    canRaise: o.canRaise === undefined ? true : o.canRaise, legal: o.legal,
  };
  for (const a of v.actions) if (a.type === 'fold' && Number.isInteger(a.player)) players[a.player].state = 'folded';
  if (o.positionMissing) delete v.me.position;
  return v;
}
const A = (pos, type, to, street) => ({seat: POS.indexOf(pos), player: POS.indexOf(pos), street: street || 'preflop', type, to: to || 0});
const BLINDS = [{seat: 1, player: 1, street: 'preflop', type: 'blind', to: 50}, {seat: 2, player: 2, street: 'preflop', type: 'blind', to: 100}];
const isBlockerCombo = c => {
  const r = c.map(x => RANKS.indexOf(x[0]) + 2).sort((a, b) => b - a), suited = c[0][1] === c[1][1];
  return (suited && r[0] === 14 && r[1] <= 10) || (!suited && r[0] === 13 && r[1] === 12);
};

// 1. Legal fuzz (includes blind posts in view.actions, short stacks, odd legal lists).
{
  let n = 0, bad = 0, thrown = 0, newJams = 0, sample = '';
  let seed = 7;
  const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; };
  const pick = arr => arr[Math.floor(rnd() * arr.length)];
  const LEGALS = [['fold', 'call', 'raise', 'allin'], ['check', 'raise', 'allin'], ['fold', 'call', 'allin'], ['fold', 'allin'], ['check', 'bet', 'allin'], ['check'], ['fold'], []];
  for (let i = 0; i < 40000; i++) {
    const street = pick(['preflop', 'preflop', 'flop', 'turn', 'river']);
    const cards = pick(ALL).slice();
    const deck = ALL.flat().filter(c => !cards.includes(c));
    const board = street === 'preflop' ? [] : deck.slice(0, street === 'flop' ? 3 : street === 'turn' ? 4 : 5);
    const acts = [];
    if (rnd() < 0.5) acts.push(...BLINDS);
    const k = Math.floor(rnd() * 5);
    for (let j = 0; j < k; j++) acts.push(A(pick(POS), pick(['fold', 'call', 'raise', 'check', 'allin', 'bet']), pick([0, 100, 220, 300, 900, 10000]), rnd() < 0.8 ? 'preflop' : street));
    const stack = pick([10000, 9900, 9950, 1200, 700, 300, 150]);
    const min = pick([100, 200, 340, 400, 10000]);
    const v = view({pos: pick(POS), cards, street, board, pot: pick([150, 250, 350, 650, 1200, 3000]), toCall: pick([0, 0, 50, 100, 120, 220, 9900]),
      min, max: Math.max(min, stack), stack, legal: pick(LEGALS), canRaise: rnd() < 0.85, actions: acts,
      level: rnd() < 0.05 ? undefined : {sb: 50, bb: 100}, positionMissing: rnd() < 0.05});
    if (rnd() < 0.03) delete v.level;
    n++;
    let out, ref;
    try { out = hero(v); } catch (e) { thrown++; continue; }
    const err = legalShape(v, out);
    if (err) { bad++; if (!sample) sample = err + ' ' + JSON.stringify(out); }
    if (out.type === 'allin') {
      try { ref = base(v); } catch (e) { ref = null; }
      if (!ref || ref.type !== 'allin') newJams++;
    }
  }
  check(thrown === 0 && bad === 0, 'legal fuzz: 40000 views (half with blind posts in actions), every return legal', `invalid ${bad}, thrown ${thrown}${sample ? ', e.g. ' + sample : ''}`);
  check(newJams === 0, 'no new jams: every allin is also an allin in 418d984 for the same view', 'new allins ' + newJams);
}

// 2. Blocker gate (PR #17 grid): single uncalled min-open from UTG to 220.
{
  const blockers = ALL.filter(isBlockerCombo);
  const run = (pos, actsFn, extra) => {
    let raises = 0, total = 0, sizeOk = true, sizes = new Set();
    for (let pot = 150; pot <= 384; pot++) {
      for (const c of blockers) {
        const toCall = 220 - (pos === 'SB' ? 50 : pos === 'BB' ? 100 : 0);
        const v = view(Object.assign({pos, cards: c, pot, toCall, min: 340, legal: ['fold', 'call', 'raise', 'allin'], actions: actsFn()}, extra || {}));
        const out = hero(v);
        total++;
        if (out.type === 'raise') { raises++; sizes.add(out.to); if (out.to !== Math.max(v.minRaiseTo, Math.min(v.maxRaiseTo, (extra && extra.expectTo) || 660))) sizeOk = false; }
        else if (out.type === 'allin') sizeOk = false;
      }
    }
    return {raises, total, sizeOk, sizes: [...sizes]};
  };
  const open = () => [A('UTG', 'raise', 220)];
  const openBlinds = () => BLINDS.concat([A('UTG', 'raise', 220)]);
  for (const pos of ['CO', 'BTN', 'SB']) {
    const r = run(pos, open);
    check(r.raises === 2333 && r.total === 11280 && r.sizeOk, `blocker ${pos}: single uncalled min-open fires ${r.raises}/${r.total} (${(100 * r.raises / r.total).toFixed(2)}%)`, 'sizes ' + r.sizes.join(','));
    const rb = run(pos, openBlinds);
    check(rb.raises === 2333, `blocker ${pos}: same with blind posts in actions`, `${rb.raises}/${rb.total}`);
    const rc = run(pos, () => [A('UTG', 'raise', 220), A('HJ', 'call', 220)]);
    check(rc.raises === 0, `blocker ${pos}: open with a caller fires 0`, `${rc.raises}/${rc.total}`);
    const rl = run(pos, () => [A('UTG', 'call', 100), A('HJ', 'raise', 220)]);
    check(rl.raises === 0, `blocker ${pos}: limp then open fires 0`, `${rl.raises}/${rl.total}`);
  }
  for (const pos of ['UTG', 'HJ', 'BB']) {
    const r = run(pos, () => [A(pos === 'UTG' ? 'CO' : 'UTG', 'raise', 220)]);
    check(r.raises === 0, `blocker ${pos}: not a blocker seat, fires 0`, `${r.raises}/${r.total}`);
  }
  const two = run('BTN', () => [A('UTG', 'raise', 220), A('HJ', 'raise', 700)], {toCall: 700, min: 1180});
  check(two.raises === 0, 'blocker BTN: two aggressors fires 0', `${two.raises}/${two.total}`);
  const fat = run('BTN', () => [A('UTG', 'raise', 301)], {toCall: 301, min: 502});
  check(fat.raises === 0, 'blocker BTN: open above 3bb fires 0', `${fat.raises}/${fat.total}`);
  const noTo = run('BTN', () => [{seat: 3, player: 3, street: 'preflop', type: 'raise'}], {expectTo: 1020});
  check(noTo.raises === 2333 && noTo.sizeOk, 'blocker BTN: open without `to` falls back to 3 × minRaiseTo (1020)', 'sizes ' + noTo.sizes.join(','));
  const short = run('BTN', open, {stack: 800, max: 800});
  check(short.raises === 0, 'blocker BTN: target at 80%+ of our chips folds', `${short.raises}/${short.total} raises with 800 chips`);
  const noBb = run('BTN', open, {level: {}});
  check(noBb.raises === 0, 'blocker BTN: missing level.bb fires 0', `${noBb.raises}/${noBb.total}`);
}

// 3. SB first-in steal switch.
{
  const counts = {raise: 0, allin: 0, other: 0}, mismatchOff = [];
  for (const c of ALL) {
    const v = view({pos: 'SB', cards: c, pot: 150, toCall: 50, min: 200, bet: 50, stack: 9950, max: 10000,
      legal: ['fold', 'call', 'raise', 'allin'], actions: [A('UTG', 'fold'), A('HJ', 'fold'), A('CO', 'fold'), A('BTN', 'fold')]});
    const out = hero(v);
    if (out.type === 'raise' && out.to === 300) counts.raise++;
    else if (out.type === 'allin') counts.allin++;
    else counts.other++;
    const off = heroNoSb(v), b = base(v);
    if (JSON.stringify(off) !== JSON.stringify(b)) mismatchOff.push(c.join(''));
  }
  check(counts.raise === 608 && counts.allin === 34, 'SB first-in: 608 combos open to 300, 34 premium jam', JSON.stringify(counts));
  check(mismatchOff.length === 0, 'SB_STEAL=false returns exactly the 418d984 action on every SB first-in view', mismatchOff.length + ' differ');
  const limped = hero(view({pos: 'SB', cards: ['7c', '4c'], pot: 250, toCall: 50, min: 200, bet: 50, stack: 9950,
    legal: ['fold', 'call', 'raise', 'allin'], actions: [A('UTG', 'call', 100), A('HJ', 'fold'), A('CO', 'fold'), A('BTN', 'fold')]}));
  check(limped.type !== 'raise', 'SB steal does not fire over a limper', JSON.stringify(limped));
  const withBlinds = hero(view({pos: 'SB', cards: ['7c', '5c'], pot: 150, toCall: 50, min: 200, bet: 50, stack: 9950,
    legal: ['fold', 'call', 'raise', 'allin'], actions: BLINDS.concat([A('UTG', 'fold'), A('HJ', 'fold'), A('CO', 'fold'), A('BTN', 'fold')])}));
  check(withBlinds.type === 'raise' && withBlinds.to === 300, 'SB steal fires with blind posts in actions', JSON.stringify(withBlinds));
}

// 4. Heads-up flop c-bet.
{
  const flopActs = (pfr) => [A('UTG', 'fold'), A('HJ', 'fold'), A(pfr, 'raise', 300), A(pfr === 'CO' ? 'BTN' : 'CO', 'fold'),
    A('SB', 'fold'), A('BB', 'call', 300)];
  const board = ['2c', '7d', 'Jh'];
  const base1 = {pos: 'CO', cards: ['9s', '8s'], street: 'flop', board, pot: 650, toCall: 0, min: 100, stack: 9700, max: 9700, legal: ['check', 'raise', 'allin']};
  const cb = hero(view(Object.assign({}, base1, {actions: flopActs('CO').concat([A('BB', 'check', 0, 'flop')])})));
  check(cb.type === 'raise' && cb.to === 216, 'c-bet: last preflop raiser, heads-up, checked to → raise to 1/3 pot', JSON.stringify(cb));
  const legalBet = hero(view(Object.assign({}, base1, {legal: ['check', 'bet', 'allin'], actions: flopActs('CO')})));
  check(legalBet.type === 'bet' && legalBet.to === 216, "c-bet uses 'bet' when that is the legal type", JSON.stringify(legalBet));
  const notPfr = hero(view(Object.assign({}, base1, {pos: 'BB', actions: flopActs('CO')})));
  check(notPfr.type === 'check', 'c-bet: not the last preflop raiser → H1 check', JSON.stringify(notPfr));
  const threeWay = [A('UTG', 'fold'), A('HJ', 'fold'), A('CO', 'raise', 300), A('BTN', 'call', 300), A('SB', 'fold'), A('BB', 'call', 300), A('BB', 'check', 0, 'flop'), A('BTN', 'fold', 0, 'flop')];
  const tw = hero(view(Object.assign({}, base1, {pot: 950, actions: threeWay})));
  check(tw.type === 'check', 'c-bet: three in at the end of preflop, one folded on the flop → no c-bet', JSON.stringify(tw));
  const noHist = hero(view(Object.assign({}, base1, {actions: [A('BB', 'check', 0, 'flop')]})));
  check(noHist.type === 'check', 'c-bet: no preflop-tagged history → no c-bet', JSON.stringify(noHist));
  const untagged = hero(view(Object.assign({}, base1, {actions: flopActs('CO').map(a => Object.assign({}, a, {street: undefined}))})));
  check(untagged.type === 'check', 'c-bet: untagged history is not read as preflop', JSON.stringify(untagged));
  const bet = hero(view(Object.assign({}, base1, {toCall: 216, min: 432, legal: ['fold', 'call', 'raise', 'allin'], actions: flopActs('CO').concat([A('BB', 'raise', 216, 'flop')])})));
  check(bet.type === 'fold', 'c-bet: facing a flop bet → H1 fold', JSON.stringify(bet));
  const trips = hero(view(Object.assign({}, base1, {cards: ['Jc', 'Js'], actions: flopActs('CO')})));
  check(trips.type === 'allin', 'c-bet: made trips keep the H1 jam', JSON.stringify(trips));
  const blindHist = hero(view(Object.assign({}, base1, {actions: BLINDS.concat(flopActs('CO'))})));
  check(blindHist.type === 'raise' && blindHist.to === 216, 'c-bet: blind posts in history do not change the spot', JSON.stringify(blindHist));
  let below = 0, spots = 0;
  for (let pot = 200; pot <= 3000; pot += 50) {
    const out = hero(view(Object.assign({}, base1, {pot, actions: flopActs('CO')})));
    if (out.type === 'raise') { spots++; if (Math.floor(pot / 3) < 100) below++; }
  }
  console.log(`INFO c-bet target below minRaiseTo on the pot grid 200..3000: ${below}/${spots}`);
}

// 5. Recorded flop views carry preflop-tagged history (else the c-bet cannot be judged).
{
  let flops = 0, missing = 0, fires = 0, belowMin = 0;
  for (const f of traces) {
    for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      const v = r.observation;
      if (!v || v.street !== 'flop') continue;
      flops++;
      if (!(v.actions || []).some(a => a && a.street === 'preflop')) missing++;
      const out = hero(v);
      if (legalShape(v, out)) failed++;
      if ((out.type === 'raise' || out.type === 'bet') && v.toCall === 0) {
        fires++;
        if (Math.floor(v.pot / 3) + (v.me.bet || 0) < v.minRaiseTo) belowMin++;
      }
    }
  }
  if (traces.length) {
    check(flops > 0 && missing === 0, 'recorded flop views all carry preflop-tagged actions', `${flops} flop views, ${missing} without history`);
  } else {
    console.log('INFO no training.jsonl passed; recorded-flop history check skipped');
  }
  console.log(`INFO recorded flop views: c-bet fires ${fires}, target below minRaiseTo ${belowMin}/${fires}`);
}

// 6. H1-v7: HJ joins LATE_3BET; UTG opens and 3-bets only JJ+, AQ+, AKs.
//    H1-v8: SB and BB use that same medium band versus a sized UTG min-open.
//    BTN and CO still do not. A caller still blocks every medium 3-bet.
{
  const rank = c => RANKS.indexOf(c[0]) + 2;
  const parts = c => {
    const s = c.slice().sort((x, y) => rank(y) - rank(x));
    return {pair: s[0][0] === s[1][0], suited: s[0][1] === s[1][1], hi: rank(s[0]), lo: rank(s[1]), a: s[0], b: s[1]};
  };
  const premium = h => (h.pair && h.hi >= 12) || (!h.pair && h.a[0] === 'A' && h.b[0] === 'K');
  const medium = c => {
    const h = parts(c);
    if (premium(h)) return false;
    if (h.pair && h.hi >= 7 && h.hi <= 11) return true;
    if (h.suited && h.a[0] === 'A' && h.lo >= 11) return true;
    if (h.suited && h.a[0] === 'K' && h.b[0] === 'Q') return true;
    return !h.pair && !h.suited && h.a[0] === 'A' && h.b[0] === 'Q';
  };
  const utgFold = c => {
    const h = parts(c);
    if (premium(h)) return false;
    if (h.pair && h.hi >= 7 && h.hi <= 10) return true; // 77–TT
    if (h.suited && h.a[0] === 'A' && h.b[0] === 'J') return true; // AJs
    return h.suited && h.a[0] === 'K' && h.b[0] === 'Q'; // KQs
  };
  const MED = ALL.filter(medium);
  const UTG_FOLD = ALL.filter(utgFold);
  check(MED.length === 54, 'medium band is 54 combos (77–JJ, AQ, AJs, KQs)', String(MED.length));
  check(UTG_FOLD.length === 32, 'UTG late-medium fold class is 32 combos (77–TT, AJs, KQs)', String(UTG_FOLD.length));

  const openFrom = (pos, to) => [A(pos, 'raise', to)];
  let hjRaises = 0, hjSizeBad = 0;
  for (const c of MED) {
    const v = view({pos: 'HJ', cards: c, pot: 350, toCall: 220, min: 340, legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('UTG', 220)});
    const out = hero(v);
    if (out.type === 'raise') {
      hjRaises++;
      if (out.to !== 660) hjSizeBad++;
    }
  }
  check(hjRaises === MED.length && hjSizeBad === 0, 'HJ medium band 3-bets a single UTG min-open to 3×', `${hjRaises}/${MED.length}, bad size ${hjSizeBad}`);

  for (const pos of ['BTN', 'SB', 'BB']) {
    let n = 0, bad = 0;
    for (const c of MED) {
      const toCall = 220 - (pos === 'SB' ? 50 : pos === 'BB' ? 100 : 0);
      const v = view({pos, cards: c, pot: 370, toCall, min: 340, bet: pos === 'SB' ? 50 : pos === 'BB' ? 100 : 0,
        stack: pos === 'SB' ? 9950 : pos === 'BB' ? 9900 : 10000,
        legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('HJ', 220)});
      const out = hero(v);
      if (out.type === 'raise' && out.to === 660) n++;
      else bad++;
    }
    check(n === MED.length && bad === 0, `${pos} medium band 3-bets a single HJ min-open to 3×`, `${n}/${MED.length}`);
  }

  for (const pos of ['SB', 'BB']) {
    let n = 0, bad = 0;
    for (const c of MED) {
      const toCall = 220 - (pos === 'SB' ? 50 : 100);
      const v = view({pos, cards: c, pot: 370, toCall, min: 340, bet: pos === 'SB' ? 50 : 100,
        stack: pos === 'SB' ? 9950 : 9900,
        legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('UTG', 220)});
      const out = hero(v);
      if (out.type === 'raise' && out.to === 660) n++;
      else bad++;
    }
    check(n === MED.length && bad === 0, `${pos} medium band 3-bets a single UTG min-open to 3×`, `${n}/${MED.length}`);
  }

  for (const pos of ['CO', 'BTN']) {
    let n = 0;
    for (const c of MED) {
      const v = view({pos, cards: c, pot: 370, toCall: 220, min: 340,
        legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('UTG', 220)});
      const out = hero(v);
      if (out.type === 'raise' || out.type === 'allin') n++;
    }
    check(n === 0, `${pos} medium band does not LATE_3BET a single UTG min-open`, `${n} raises`);
  }

  const bbExtras = [['2c', '2d'], ['Ac', '9d'], ['Kc', 'Jd'], ['Ac', 'Td'], ['Kd', 'Qc']];
  let extraUtg = 0, extraSb = 0;
  for (const c of bbExtras) {
    const vsUtg = hero(view({pos: 'BB', cards: c, pot: 370, toCall: 120, min: 340, bet: 100, stack: 9900,
      legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('UTG', 220)}));
    if (vsUtg.type === 'raise' || vsUtg.type === 'allin') extraUtg++;
    const vsSb = hero(view({pos: 'BB', cards: c, pot: 370, toCall: 120, min: 340, bet: 100, stack: 9900,
      legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('SB', 220)}));
    if (vsSb.type === 'raise' && vsSb.to === 660) extraSb++;
  }
  check(extraUtg === 0 && extraSb === bbExtras.length, 'BB vs SB extras stay versus SB and do not extend to a UTG open', `${extraSb}/${bbExtras.length} vs SB, ${extraUtg} vs UTG`);

  const bbCap = hero(view({pos: 'BB', cards: ['Tc', 'Td'], pot: 350, toCall: 120, min: 340, bet: 100, stack: 700, max: 800,
    legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('UTG', 220)}));
  check(bbCap.type === 'fold', 'BB 3-bet versus UTG at 80%+ of our chips folds', JSON.stringify(bbCap));

  // Caller in the pot: large sample, blocker seats and LATE_3BET seats, 0 raises.
  // The UTG-open-plus-caller pattern covers the H1-v8 SB/BB medium band.
  let callerSpots = 0, callerRaises = 0;
  const callerPatterns = [
    () => [A('UTG', 'raise', 220), A('HJ', 'call', 220)],
    () => [A('UTG', 'call', 100), A('HJ', 'raise', 220)],
    () => [A('HJ', 'raise', 220), A('CO', 'call', 220)],
    () => [A('UTG', 'call', 100), A('CO', 'raise', 220)],
  ];
  for (let pot = 150; pot <= 384; pot++) {
    for (const pos of ['HJ', 'CO', 'BTN', 'SB', 'BB']) {
      for (const c of MED) {
        for (const actsFn of callerPatterns) {
          const v = view({pos, cards: c, pot, toCall: 220, min: 340, legal: ['fold', 'call', 'raise', 'allin'], actions: actsFn()});
          callerSpots++;
          if (hero(v).type === 'raise' || hero(v).type === 'allin') callerRaises++;
        }
      }
    }
  }
  check(callerRaises === 0 && callerSpots > 100000, 'LATE_3BET/medium never fires with a caller in the pot', `${callerRaises} raises / ${callerSpots} spots`);

  let utgOpenFold = 0, utgFaceFold = 0;
  for (const c of UTG_FOLD) {
    const unopened = hero(view({pos: 'UTG', cards: c, pot: 150, toCall: 100, min: 200, legal: ['fold', 'call', 'raise', 'allin'], actions: []}));
    if (unopened.type === 'fold') utgOpenFold++;
    const facing = hero(view({pos: 'UTG', cards: c, pot: 450, toCall: 300, min: 500, legal: ['fold', 'call', 'raise', 'allin'], actions: [A('CO', 'raise', 300)]}));
    if (facing.type === 'fold') utgFaceFold++;
  }
  check(utgOpenFold === UTG_FOLD.length, 'UTG folds 77–TT / AJs / KQs unopened', `${utgOpenFold}/${UTG_FOLD.length}`);
  check(utgFaceFold === UTG_FOLD.length, 'UTG does not 3-bet 77–TT / AJs / KQs', `${utgFaceFold}/${UTG_FOLD.length}`);

  const jj = hero(view({pos: 'UTG', cards: ['Jc', 'Jd'], pot: 150, toCall: 100, min: 200, legal: ['fold', 'call', 'raise', 'allin'], actions: []}));
  const aq = hero(view({pos: 'UTG', cards: ['Ac', 'Qd'], pot: 150, toCall: 100, min: 200, legal: ['fold', 'call', 'raise', 'allin'], actions: []}));
  const aqs = hero(view({pos: 'UTG', cards: ['As', 'Qs'], pot: 150, toCall: 100, min: 200, legal: ['fold', 'call', 'raise', 'allin'], actions: []}));
  const aks = hero(view({pos: 'UTG', cards: ['As', 'Ks'], pot: 150, toCall: 100, min: 200, legal: ['fold', 'call', 'raise', 'allin'], actions: []}));
  check(jj.type === 'raise' && jj.to === 300 && aq.type === 'raise' && aq.to === 300 && aqs.type === 'raise' && aqs.to === 300,
    'UTG still opens JJ and AQ to 300', JSON.stringify({jj, aq, aqs}));
  check(aks.type === 'allin', 'UTG AKs still jams', JSON.stringify(aks));

  const hj77 = hero(view({pos: 'HJ', cards: ['7c', '7d'], pot: 150, toCall: 100, min: 200, legal: ['fold', 'call', 'raise', 'allin'], actions: [A('UTG', 'fold')]}));
  const coAjs = hero(view({pos: 'CO', cards: ['Ac', 'Jc'], pot: 150, toCall: 100, min: 200, legal: ['fold', 'call', 'raise', 'allin'], actions: [A('UTG', 'fold'), A('HJ', 'fold')]}));
  check(hj77.type === 'raise' && hj77.to === 300 && coAjs.type === 'raise' && coAjs.to === 300,
    'HJ/CO still open the late mediums UTG now folds', JSON.stringify({hj77, coAjs}));

  const capped = hero(view({pos: 'HJ', cards: ['Tc', 'Td'], pot: 350, toCall: 220, min: 340, stack: 800, max: 800,
    legal: ['fold', 'call', 'raise', 'allin'], actions: openFrom('UTG', 220)}));
  check(capped.type === 'fold', 'HJ 3-bet at 80%+ of our chips folds', JSON.stringify(capped));
  const fatOpen = hero(view({pos: 'BTN', cards: ['Jc', 'Jd'], pot: 500, toCall: 301, min: 502,
    legal: ['fold', 'call', 'raise', 'allin'], actions: [A('HJ', 'raise', 301)]}));
  check(fatOpen.type === 'fold', 'medium band does not 3-bet an open above 3bb', JSON.stringify(fatOpen));
  const withBlinds = hero(view({pos: 'HJ', cards: ['Ac', 'Jc'], pot: 350, toCall: 220, min: 340,
    legal: ['fold', 'call', 'raise', 'allin'], actions: BLINDS.concat(openFrom('UTG', 220))}));
  check(withBlinds.type === 'raise' && withBlinds.to === 660, 'HJ 3-bet ignores blind posts', JSON.stringify(withBlinds));
}

console.log(failed ? `SMOKE FAILED (${failed})` : 'SMOKE PASSED');
process.exit(failed ? 1 : 0);
