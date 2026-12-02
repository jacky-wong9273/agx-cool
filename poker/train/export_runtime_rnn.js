// poker.train cash-rnn act(view) runtime. `export_rnn.py` prepends CASHRNN_META and CASHRNN_BLOB.
// Each part mirrors a Python module: encoder = features_rnn.py over features.py, mask and
// sizes = actions.py (with the free-check fold ban), strength = equity.postflop_strength_mc,
// hand ranks = fasteval.py, network = model_rnn.py, float16 inputs = features_rnn.quantize_v2.
// A change there must be made here too; `export_rnn` checks the two against each other.
// Stateless per decision: nothing is kept between calls, so the cost of a call is the
// cost the export gate times.

const CN_F32 = typeof Float32Array === 'function' ? Float32Array : Array;
const CN_STREETS = ['preflop', 'flop', 'turn', 'river'];
const CN_TYPES = ['fold', 'check', 'call', 'bet', 'raise', 'allin'];
const CN_STATES = ['in', 'allin', 'folded'];
const CN_RANKS = '23456789TJQKA';
const CN_SUITS = 'shdc';
const CN_MAX_SEATS = 6;
const CN_MAX_OPP = 5;
const CN_SHIFT = 20;
const CN_WEAK = {high_card: true, pair: true};
const CN_POW2 = (function () {
  const t = new Array(401);
  t[200] = 1;
  for (let e = 1; e <= 200; e++) { t[200 + e] = t[199 + e] * 2; t[200 - e] = t[201 - e] / 2; }
  return t;
})();

function cnPow2_(e) { return CN_POW2[200 + e]; }

// ---------------------------------------------------------------- numerics

// numpy float32 -> float16 (round to nearest, ties to even, subnormals kept), as a double.
function f16_(value) {
  const x = Math.fround(value);
  if (x === 0 || x !== x) return x;
  const a = Math.abs(x);
  if (a >= 65520) return x > 0 ? Infinity : -Infinity;
  let q;
  if (a < cnPow2_(-14)) q = cnPow2_(-24);
  else {
    let e = Math.floor(Math.log2(a));
    if (cnPow2_(e) > a) e -= 1;
    else if (cnPow2_(e + 1) <= a) e += 1;
    q = cnPow2_(e - 10);
  }
  const y = a / q;
  let r = Math.floor(y);
  const d = y - r;
  if (d > 0.5 || (d === 0.5 && r % 2 === 1)) r += 1;
  return x < 0 ? -r * q : r * q;
}

function cnRoundEven_(x) {
  const f = Math.floor(x), d = x - f;
  if (d > 0.5) return f + 1;
  if (d < 0.5) return f;
  return f % 2 === 0 ? f : f + 1;
}

// ------------------------------------------------------------- weight blob

// One base85 pass plus typed-array views, as in export_runtime.js: a QuickJS time
// interrupt during the top-level load is not catchable, so the load stays short.
const CN_Z85 = (function () {
  const t = new Float64Array(128).fill(NaN);
  const s = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-:+=^!/*?&<>()[]{}@%$#';
  for (let i = 0; i < 85; i++) t[s.charCodeAt(i)] = i;
  return t;
})();
const CN_LE = new Uint8Array(new Uint32Array([1]).buffer)[0] === 1;

function cnBytes_(text) {
  const n = text.length, T = CN_Z85;
  if (n % 5) throw new Error('blob');
  const words = new Uint32Array(n / 5);
  let check = 0, i = 0, j = 0;
  for (; i + 9 < n; i += 10, j += 2) {
    const a = (((T[text.charCodeAt(i)] * 85 + T[text.charCodeAt(i + 1)]) * 85 + T[text.charCodeAt(i + 2)]) * 85
      + T[text.charCodeAt(i + 3)]) * 85 + T[text.charCodeAt(i + 4)];
    const b = (((T[text.charCodeAt(i + 5)] * 85 + T[text.charCodeAt(i + 6)]) * 85 + T[text.charCodeAt(i + 7)]) * 85
      + T[text.charCodeAt(i + 8)]) * 85 + T[text.charCodeAt(i + 9)];
    check += a + b;
    words[j] = a;
    words[j + 1] = b;
  }
  if (i < n) {
    const a = (((T[text.charCodeAt(i)] * 85 + T[text.charCodeAt(i + 1)]) * 85 + T[text.charCodeAt(i + 2)]) * 85
      + T[text.charCodeAt(i + 3)]) * 85 + T[text.charCodeAt(i + 4)];
    check += a;
    words[j] = a;
  }
  if (check !== check) throw new Error('blob');
  if (CN_LE) return new Uint8Array(words.buffer);
  const out = new Uint8Array(4 * words.length);
  for (let k = 0, o = 0; k < words.length; k++, o += 4) {
    const w = words[k];
    out[o] = w & 255; out[o + 1] = (w >>> 8) & 255; out[o + 2] = (w >>> 16) & 255; out[o + 3] = w >>> 24;
  }
  return out;
}

function cnReadF32_(b, o) {
  const bits = (b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)) >>> 0;
  const sign = bits >>> 31 ? -1 : 1, e = (bits >>> 23) & 255, m = bits & 0x7fffff;
  if (e === 255) return m ? NaN : sign * Infinity;
  if (e === 0) return sign * m * cnPow2_(-149);
  return sign * (m + 8388608) * cnPow2_(e - 150);
}

function cnReadF16_(b, o) {
  const h = b[o] | (b[o + 1] << 8);
  const sign = h & 0x8000 ? -1 : 1, e = (h >> 10) & 31, m = h & 1023;
  if (e === 31) return m ? NaN : sign * Infinity;
  if (e === 0) return sign * m * cnPow2_(-24);
  return sign * (m + 1024) * cnPow2_(e - 25);
}

function cnF32_(bytes, off, n) {
  if (CN_LE && off % 4 === 0) return new Float32Array(bytes.buffer, bytes.byteOffset + off, n);
  const arr = new Float32Array(n);
  for (let i = 0; i < n; i++) arr[i] = cnReadF32_(bytes, off + 4 * i);
  return arr;
}

// Manifest rows are [name, kind, shape, byteOffset] plus, for 'i8', the scale offset and
// the scale length. An 'i8' matrix loads as {q, scale}; `trunk_in.weight` is stored
// transposed (input-major) for the sparse first layer, so its scale has shape[1] entries.
function cnLoad_() {
  const bytes = cnBytes_(CASHRNN_BLOB), out = {};
  for (const t of CASHRNN_META.tensors) {
    const name = t[0], kind = t[1], shape = t[2], off = t[3];
    let n = 1;
    for (const d of shape) n *= d;
    let arr;
    if (kind === 'u8') {
      arr = bytes.subarray(off, off + n);
    } else if (kind === 'f32') {
      arr = cnF32_(bytes, off, n);
    } else if (kind === 'f16') {
      arr = new CN_F32(n);
      for (let i = 0; i < n; i++) arr[i] = cnReadF16_(bytes, off + 2 * i);
    } else if (kind === 'i8') {
      arr = {q: new Float32Array(new Int8Array(bytes.buffer, bytes.byteOffset + off, n)), scale: cnF32_(bytes, t[4], t[5])};
    } else throw new Error('tensor kind ' + kind);
    out[name] = arr;
  }
  return out;
}

let CN_W = null, CN_ERR = null;
try { CN_W = cnLoad_(); } catch (e) { CN_W = null; CN_ERR = String((e && e.message) || e); }

// ------------------------------------------------------------ hand ranking

function cnPack_(category, kickers) {
  let v = category << CN_SHIFT;
  for (let i = 0; i < kickers.length; i++) v |= kickers[i] << (16 - 4 * i);
  return v;
}

function cnStraightHigh_(mask) {
  for (let high = 12; high >= 4; high--) {
    const w = 31 << (high - 4);
    if ((mask & w) === w) return high;
  }
  return (mask & 0x100f) === 0x100f ? 3 : -1;
}

function cnPopcount_(m) { let c = 0; while (m) { m &= m - 1; c++; } return c; }

function cnFlush_(mask) {
  if (cnPopcount_(mask) < 5) return 0;
  const high = cnStraightHigh_(mask);
  if (high >= 0) return cnPack_(8, [high]);
  const k = [];
  for (let r = 12; r >= 0 && k.length < 5; r--) if (mask & (1 << r)) k.push(r);
  return cnPack_(5, k);
}

function cnNonflush_(counts) {
  const desc = [], quads = [], trips = [], pairs = [];
  let mask = 0;
  for (let r = 12; r >= 0; r--) {
    const c = counts[r];
    if (!c) continue;
    desc.push(r);
    mask |= 1 << r;
    if (c === 4) quads.push(r);
    else if (c === 3) trips.push(r);
    else if (c === 2) pairs.push(r);
  }
  if (quads.length) {
    for (const r of desc) if (r !== quads[0]) return cnPack_(7, [quads[0], r]);
  }
  if (trips.length && (trips.length >= 2 || pairs.length)) {
    const second = Math.max(trips.length > 1 ? trips[1] : -1, pairs.length ? pairs[0] : -1);
    return cnPack_(6, [trips[0], second]);
  }
  const high = cnStraightHigh_(mask);
  if (high >= 0) return cnPack_(4, [high]);
  if (trips.length) return cnPack_(3, [trips[0]].concat(desc.filter(r => r !== trips[0]).slice(0, 2)));
  if (pairs.length >= 2) {
    const kicker = desc.find(r => r !== pairs[0] && r !== pairs[1]);
    return cnPack_(2, [pairs[0], pairs[1], kicker]);
  }
  if (pairs.length) return cnPack_(1, [pairs[0]].concat(desc.filter(r => r !== pairs[0]).slice(0, 3)));
  return cnPack_(0, desc.slice(0, 5));
}

const CN_COUNTS = new Array(13).fill(0);

// Packed value of 5 to 7 cards (0..51), equal to fasteval.rank_hands.
function rank_(cards) {
  const counts = CN_COUNTS;
  for (let r = 0; r < 13; r++) counts[r] = 0;
  const masks = [0, 0, 0, 0];
  for (let i = 0; i < cards.length; i++) {
    const c = cards[i], r = c % 13;
    counts[r]++;
    masks[(c - r) / 13] |= 1 << r;
  }
  let best = cnNonflush_(counts);
  for (let s = 0; s < 4; s++) {
    const f = cnFlush_(masks[s]);
    if (f > best) best = f;
  }
  return best;
}

// [hs_mc, eq1, eqn] as float32, equal to equity.postflop_strength_mc: one pass over the
// common-random-number draws (row s of table.perm is the trainer's card order for sample s).
function strength_(hole, board, opponents) {
  const seen = new Array(52).fill(false);
  for (const c of hole) seen[c] = true;
  for (const c of board) seen[c] = true;
  const b = board.length, mineNow = rank_(hole.concat(board));
  const runout = 5 - b, need = runout + 2 * CN_MAX_OPP, samples = CASHRNN_META.mc_samples;
  const perm = CN_W['table.perm'], opp = Math.min(Math.max(opponents, 1), CN_MAX_OPP);
  const draw = new Array(need), mineCards = new Array(7), oppCards = new Array(7), values = new Array(CN_MAX_OPP);
  const nowCards = new Array(2 + b);
  for (let i = 0; i < b; i++) nowCards[2 + i] = board[i];
  mineCards[0] = hole[0];
  mineCards[1] = hole[1];
  let hs = 0, e1 = 0, en = 0;
  for (let s = 0; s < samples; s++) {
    let k = 0;
    for (let p = s * 52; k < need; p++) { const c = perm[p]; if (!seen[c]) draw[k++] = c; }
    for (let i = 0; i < 5; i++) {
      const c = i < b ? board[i] : draw[i - b];
      mineCards[2 + i] = c;
      oppCards[2 + i] = c;
    }
    const m = rank_(mineCards);
    for (let o = 0; o < CN_MAX_OPP; o++) {
      const x = draw[runout + 2 * o], y = draw[runout + 2 * o + 1];
      nowCards[0] = x; nowCards[1] = y;
      const now = rank_(nowCards);
      hs += mineNow > now ? 1 : (mineNow === now ? 0.5 : 0);
      oppCards[0] = x; oppCards[1] = y;
      values[o] = rank_(oppCards);
    }
    e1 += m > values[0] ? 1 : (m === values[0] ? 0.5 : 0);
    let best = -1, ties = 0;
    for (let o = 0; o < opp; o++) {
      if (values[o] > best) best = values[o];
      if (values[o] === m) ties++;
    }
    en += m > best ? 1 : (m === best ? 1 / (1 + ties) : 0);
  }
  return [Math.fround(hs / (samples * CN_MAX_OPP)), Math.fround(e1 / samples), Math.fround(en / samples)];
}

// ----------------------------------------------------------------- encoder

function cnCard_(c) {
  if (typeof c === 'number' && c >= 0 && c < 52 && c === Math.floor(c)) return c;
  if (typeof c !== 'string' || c.length !== 2) throw new Error('card');
  const r = CN_RANKS.indexOf(c[0]), s = CN_SUITS.indexOf(c[1]);
  if (r < 0 || s < 0) throw new Error('card');
  return s * 13 + r;
}

function cnMod_(a, n) { return ((a % n) + n) % n; }

function cnOneHot_(out, index, size) { for (let k = 0; k < size; k++) out.push(k === index ? 1 : 0); }

function cnLogRatio_(value, base) { return Math.log1p(Math.max(value, 0) / Math.max(base, 1)); }

function cnHandClass_(a, b) {
  const ra = a % 13, rb = b % 13, high = Math.max(ra, rb), low = Math.min(ra, rb);
  if (high === low) return high * 13 + high;
  if ((a - ra) / 13 === (b - rb) / 13) return high * 13 + low;
  return low * 13 + high;
}

// The published view has no `seats` key: six `players` rows ordered by seat.
function cnTable_(v) {
  const n = v.seats != null ? v.seats : v.players.length;
  const players = new Array(n);
  for (let i = 0; i < v.players.length; i++) {
    const p = v.players[i];
    players[p.seat != null ? p.seat : i] = p;
  }
  for (let s = 0; s < n; s++) if (!players[s]) throw new Error('players');
  const level = v.level || {sb: 50, bb: 100};
  return {n: n, players: players, sb: level.sb, bb: level.bb, stackUnit: v.startingStack != null ? v.startingStack : 10000};
}

function cnReplay_(v, T) {
  const n = T.n, P = T.players, button = v.button;
  const start = [], invested = [], bet = [], aggressive = [], calls = [], vpip = [], lastType = [];
  for (let s = 0; s < n; s++) {
    start.push(P[s].stack + P[s].invested);
    invested.push(0); bet.push(0); aggressive.push([0, 0, 0, 0]); calls.push(0); vpip.push(false); lastType.push(-1);
  }
  const blinds = [[(button + 1) % n, T.sb], [(button + 2) % n, T.bb]];
  for (const [seat, blind] of blinds) {
    const posted = Math.min(blind, start[seat]);
    invested[seat] += posted;
    bet[seat] += posted;
  }
  let curbet = Math.max.apply(null, bet), street = 'preflop';
  const tokens = [], raises = [0, 0, 0, 0], streetCalls = [0, 0, 0, 0], checks = [0, 0, 0, 0], lastAggr = [-1, -1, -1, -1];
  for (const a of v.actions || []) {
    if (a.street !== street) {
      street = a.street;
      for (let s = 0; s < n; s++) bet[s] = 0;
      curbet = 0;
    }
    const seat = a.seat, kind = a.type, sid = CN_STREETS.indexOf(street), type = CN_TYPES.indexOf(kind);
    if (sid < 0 || type < 0 || !(seat >= 0 && seat < n)) throw new Error('action');
    let total = a.to;
    if (typeof total !== 'number') {
      const left = start[seat] - invested[seat];
      if (kind === 'fold' || kind === 'check') total = bet[seat];
      else if (kind === 'call') total = Math.min(curbet, bet[seat] + left);
      else if (kind === 'allin') total = bet[seat] + left;
      else throw new Error('action to');
    }
    let potBefore = 0;
    for (let s = 0; s < n; s++) potBefore += invested[s];
    const added = Math.max(total - bet[seat], 0), increase = Math.max(total - curbet, 0);
    tokens.push({
      seat: seat, street: sid, type: type, to: total, added: added, increase: increase, potBefore: potBefore,
      allinAfter: start[seat] - (invested[seat] + added) <= 0 && kind !== 'fold',
    });
    invested[seat] += added;
    bet[seat] = Math.max(bet[seat], total);
    if (kind === 'bet' || kind === 'raise' || (kind === 'allin' && increase > 0)) {
      aggressive[seat][sid]++;
      raises[sid]++;
      lastAggr[sid] = seat;
    } else if (kind === 'call' || kind === 'allin') {
      calls[seat]++;
      streetCalls[sid]++;
    } else if (kind === 'check') checks[sid]++;
    if (sid === 0 && (kind === 'call' || kind === 'bet' || kind === 'raise' || kind === 'allin')) vpip[seat] = true;
    lastType[seat] = type;
    curbet = Math.max(curbet, total);
  }
  for (let s = 0; s < n; s++) if (invested[s] !== P[s].invested) throw new Error('public replay does not match the view');
  return {
    tokens: tokens, aggressive: aggressive, calls: calls, vpip: vpip, lastType: lastType,
    raises: raises, streetCalls: streetCalls, checks: checks, lastAggr: lastAggr,
  };
}

const CN_WINDOWS = (function () {
  const w = [];
  for (let high = 12; high >= 4; high--) w.push(31 << (high - 4));
  w.push((1 << 12) | 15);
  return w;
})();

function cnRankMask_(ranks) { let m = 0; for (const r of ranks) m |= 1 << r; return m; }

function cnStraightIn_(mask) { for (const w of CN_WINDOWS) if ((mask & w) === w) return true; return false; }

function cnWindowMax_(mask) { let best = 0; for (const w of CN_WINDOWS) best = Math.max(best, cnPopcount_(mask & w)); return best; }

function cnBoardCategory_(ranks) {
  if (!ranks.length) return 0;
  const tally = {};
  for (const r of ranks) tally[r] = (tally[r] || 0) + 1;
  const c = Object.keys(tally).map(k => tally[k]).sort((x, y) => y - x);
  if (c[0] >= 4 || (c[0] === 3 && c.length > 1 && c[1] >= 2)) return 4;
  if (c[0] === 3) return 3;
  if (c[0] === 2 && c.length > 1 && c[1] === 2) return 2;
  if (c[0] === 2) return 1;
  return 0;
}

function cnCount_(list, value) { let c = 0; for (const x of list) if (x === value) c++; return c; }

function cnCardFeatures_(hole, board, made) {
  const hr = hole.map(c => c % 13), hsu = hole.map(c => (c - (c % 13)) / 13);
  const br = board.map(c => c % 13), bsu = board.map(c => (c - (c % 13)) / 13);
  const high = Math.max(hr[0], hr[1]), low = Math.min(hr[0], hr[1]);
  const out = [];
  cnOneHot_(out, high, 13);
  cnOneHot_(out, low, 13);
  out.push(hsu[0] === hsu[1] ? 1 : 0, high === low ? 1 : 0);
  if (!board.length) { for (let i = 0; i < 12; i++) out.push(0); return out; }
  const category = made >> CN_SHIFT, boardCat = cnBoardCategory_(br), top = Math.max.apply(null, br);
  const distinct = Array.from(new Set(br)).sort((x, y) => y - x);
  const open = board.length < 5;
  let flushDraw = 0, nutFlushDraw = 0, backdoor = 0;
  for (let s = 0; s < 4; s++) {
    const mine = [];
    for (let i = 0; i < 2; i++) if (hsu[i] === s) mine.push(hr[i]);
    if (!mine.length) continue;
    const suitAll = cnCount_(hsu, s) + cnCount_(bsu, s);
    if (open && suitAll === 4) {
      flushDraw = 1;
      const inSuit = new Set();
      for (let i = 0; i < br.length; i++) if (bsu[i] === s) inSuit.add(br[i]);
      let nut = -1;
      for (let r = 0; r < 13; r++) if (!inSuit.has(r)) nut = r;
      if (Math.max.apply(null, mine) === nut) nutFlushDraw = 1;
    }
    if (board.length === 3 && suitAll === 3) backdoor = 1;
  }
  let outs = 0;
  const allMask = cnRankMask_(hr) | cnRankMask_(br);
  if (open && !cnStraightIn_(allMask)) {
    const boardMask = cnRankMask_(br);
    for (let r = 0; r < 13; r++) {
      const bit = 1 << r;
      if (allMask & bit) continue;
      if (cnStraightIn_(allMask | bit) && !cnStraightIn_(boardMask | bit)) outs++;
    }
  }
  let overpair = 0, topPair = 0, middlePair = 0, weakPair = 0, underpair = 0, kicker = 0;
  if (high === low) {
    if (high > top) overpair = 1;
    else if (high < top && br.indexOf(high) < 0) underpair = 1;
  }
  for (const [rank, other] of [[hr[0], hr[1]], [hr[1], hr[0]]]) {
    if (br.indexOf(rank) >= 0 && high !== low) {
      if (rank === top) { topPair = 1; kicker = Math.max(kicker, other / 12); }
      else if (distinct.length > 1 && rank === distinct[1]) middlePair = 1;
      else weakPair = 1;
    }
  }
  let over = 0;
  for (const r of hr) if (r > top) over++;
  out.push(
    category > boardCat || (category >= 1 && boardCat === 0) ? 1 : 0, flushDraw, nutFlushDraw, backdoor,
    Math.min(outs, 2) / 2, over / 2, overpair, topPair, kicker, middlePair, weakPair, underpair
  );
  return out;
}

function cnTexture_(board) {
  if (!board.length) return [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  const ranks = board.map(c => c % 13), suits = board.map(c => (c - (c % 13)) / 13);
  let maxSuit = 0;
  for (let s = 0; s < 4; s++) maxSuit = Math.max(maxSuit, cnCount_(suits, s));
  const w = cnWindowMax_(cnRankMask_(ranks));
  const out = [Math.max.apply(null, ranks) / 12, new Set(ranks).size / 5];
  cnOneHot_(out, cnBoardCategory_(ranks), 5);
  out.push(maxSuit >= 3 ? 1 : 0, maxSuit >= 4 ? 1 : 0, (w >= 3 ? 1 : 0) + (w >= 4 ? 1 : 0));
  return out;
}

function cnTargets_(v, curbet) {
  const low = v.minRaiseTo, high = v.maxRaiseTo - 1, out = [];
  for (const f of CASHRNN_META.fractions) {
    const total = cnRoundEven_(curbet + f * (v.pot + v.toCall));
    out.push(Math.min(Math.max(total, low), high));
  }
  return out;
}

// actions.legal_mask(..., ban_free_fold=True): fold is off whenever checking is free.
function cnLegal_(v, targets) {
  const L = v.legal || [], count = CASHRNN_META.fractions.length + 3, m = new Array(count).fill(false);
  m[0] = L.indexOf('fold') >= 0;
  m[1] = L.indexOf('check') >= 0 || L.indexOf('call') >= 0;
  if (CASHRNN_META.ban_free_fold && v.toCall === 0 && m[1]) m[0] = false;
  if (v.canRaise) {
    const seen = {};
    for (let i = 0; i < targets.length; i++) {
      if (!seen[targets[i]]) { m[2 + i] = true; seen[targets[i]] = true; }
    }
  }
  if (L.indexOf('allin') >= 0 && v.me.stack > v.toCall) m[count - 1] = true;
  if (m.indexOf(true) < 0) throw new Error('no legal discrete action');
  return m;
}

// features_rnn.official_type: a simulator 'allin' token as the published vocabulary logs it.
function cnOfficialType_(t) {
  if (t.type !== 5) return t.type;
  if (t.increase <= 0) return 2;
  return t.to - t.increase === 0 ? 3 : 4;
}

function cnReads_(player, recent, su) {
  let won = 0, uncontested = 0, showed = 0, weak = 0, amount = 0, pct = 0, shownCount = 0;
  const table = CN_W['table.percentile'];
  for (const e of recent) {
    let paid = 0, hit = false;
    for (const w of e.winners) if (w.player === player) { paid += w.amount; hit = true; }
    if (hit) {
      won++;
      amount += paid;
      if (!e.shown.length) uncontested++;
    }
    for (const s of e.shown) {
      if (s.player !== player) continue;
      showed++;
      if (CN_WEAK[s.rank]) weak++;
      const a = cnCard_(s.cards[0]), b = cnCard_(s.cards[1]);
      pct += table[cnHandClass_(a, b)];
      shownCount++;
    }
  }
  return [won / 3, uncontested / 3, showed / 3, Math.min(amount / su, 3) / 3, shownCount ? pct / shownCount : 0, weak / 3];
}

// Network inputs for one view: float16 scalars, hand class, street, float16 tokens, legal mask.
function encode_(v) {
  const D = CASHRNN_META.dims, T = cnTable_(v), n = T.n, P = T.players, me = v.seat, button = v.button;
  const su = T.stackUnit, bb = T.bb;
  const hole = v.me.cards.map(cnCard_), board = (v.board || []).map(cnCard_);
  const H = cnReplay_(v, T);
  const sid = CN_STREETS.indexOf(v.street);
  if (sid < 0) throw new Error('street');
  const pot = v.pot, toCall = v.toCall, myStack = v.me.stack;
  let curbet = -Infinity;
  for (const p of v.players) curbet = Math.max(curbet, p.bet);
  const live = [], active = [];
  for (let s = 0; s < n; s++) {
    if (P[s].state !== 'folded') live.push(s);
    if (P[s].state === 'in') active.push(s);
  }
  const oppLive = live.filter(s => s !== me);
  const myPos = cnMod_(me - button, n);
  const order = [];
  for (let k = 0; k < n; k++) order.push((button + (sid === 0 ? 3 : 1) + k) % n);
  const myOrder = order.indexOf(me);
  let behind = 0;
  for (let k = myOrder + 1; k < n; k++) if (active.indexOf(order[k]) >= 0) behind++;
  let maxOpp = 0;
  for (const s of oppLive) maxOpp = Math.max(maxOpp, P[s].stack + P[s].bet);
  const effective = Math.min(myStack + v.me.bet, maxOpp);
  const R = H.raises, LA = H.lastAggr, prevAggr = sid > 0 ? LA[sid - 1] : -1;
  let lastIncrease = 0;
  for (let i = H.tokens.length - 1; i >= 0; i--) {
    const t = H.tokens[i];
    if (t.street !== sid) break;
    if (t.increase > 0) { lastIncrease = cnLogRatio_(t.increase, t.potBefore); break; }
  }
  const raiseOk = !!v.canRaise;

  const g = [];
  cnOneHot_(g, n - 4, 3);
  cnOneHot_(g, sid, 4);
  cnOneHot_(g, myPos, CN_MAX_SEATS);
  g.push(myPos / (n - 1), myOrder === n - 1 ? 1 : 0, behind / 5);
  g.push(live.length / 6, oppLive.length / 5, active.length / 6, (live.length - active.length) / 5);
  g.push(
    pot / su, Math.log1p(pot / bb) / 6, toCall / su, toCall / Math.max(pot + toCall, 1), cnLogRatio_(toCall, pot),
    myStack / su, v.me.bet / su, v.me.invested / su, Math.min(myStack / Math.max(pot, 1), 20) / 20,
    effective / su, Math.min(effective / Math.max(pot, 1), 20) / 20, curbet / su,
    raiseOk ? v.minRaiseTo / su : 0, raiseOk ? cnLogRatio_(v.minRaiseTo - curbet, pot) : 0, raiseOk ? 1 : 0, lastIncrease
  );
  for (let s = 0; s < 4; s++) g.push(Math.min(R[s], 4) / 4, Math.min(H.streetCalls[s], 6) / 6, Math.min(H.checks[s], 6) / 6);
  cnOneHot_(g, Math.min(R[sid], 4), 5);
  let vpipOthers = 0;
  for (let s = 0; s < n; s++) if (H.vpip[s] && s !== me) vpipOthers++;
  g.push(LA[0] === me ? 1 : 0, prevAggr === me ? 1 : 0, prevAggr >= 0 && prevAggr !== me ? 1 : 0,
    LA[sid] === me ? 1 : 0, H.vpip[me] ? 1 : 0, vpipOthers / 5);
  if (g.length !== D.global) throw new Error('global width');

  const seats = [];
  for (let off = 0; off < CN_MAX_SEATS; off++) {
    if (off >= n) { for (let i = 0; i < D.seat; i++) seats.push(0); continue; }
    const s = (me + off) % n, p = P[s], ag = H.aggressive[s];
    seats.push(1);
    cnOneHot_(seats, CN_STATES.indexOf(p.state), 3);
    cnOneHot_(seats, cnMod_(s - button, n), CN_MAX_SEATS);
    seats.push(p.stack / su, p.bet / su, p.invested / su, H.vpip[s] ? 1 : 0, Math.min(ag[sid], 3) / 3,
      Math.min(ag[0] + ag[1] + ag[2] + ag[3], 6) / 6, Math.min(H.calls[s], 6) / 6);
    cnOneHot_(seats, H.lastType[s] + 1, 7);
  }

  const all = [], streetCount = [0, 0, 0, 0];
  for (let i = 0; i < H.tokens.length; i++) {
    const t = H.tokens[i], pb = Math.max(t.potBefore, 1);
    all.push([
      cnMod_(t.seat - me, n), cnMod_(t.seat - button, n), t.street, cnOfficialType_(t), t.to / su, t.added / su,
      Math.log1p(t.added / pb), Math.log1p(t.increase / pb), t.potBefore / su, t.allinAfter ? 1 : 0,
      Math.min(i, D.max_tokens) / D.max_tokens, Math.min(streetCount[t.street], 16) / 16, Math.log1p(t.to / bb) / 6,
    ].map(f16_));
    streetCount[t.street]++;
  }
  const tokens = all.slice(Math.max(0, all.length - D.max_tokens));

  const cls = cnHandClass_(hole[0], hole[1]);
  const opponents = Math.max(oppLive.length, 1);
  const table = CN_W['table.preflop'], pre = [];
  for (let k = 0; k < CN_MAX_OPP; k++) pre.push(table[cls * CN_MAX_OPP + k]);
  const preNow = pre[Math.min(opponents, CN_MAX_OPP) - 1];
  let made = -1, hs = 0, eq1 = 0, eqn = 0;
  if (board.length) {
    made = rank_(hole.concat(board));
    const st = strength_(hole, board, opponents);
    hs = st[0]; eq1 = st[1]; eqn = st[2];
  }
  const odds = toCall / Math.max(pot + toCall, 1);
  const strength = pre.slice();
  strength.push(preNow, CN_W['table.percentile'][cls], board.length ? 1 : 0, hs, eq1, eqn, (board.length ? eqn : preNow) - odds);
  cnOneHot_(strength, board.length ? made >> CN_SHIFT : -1, 9);
  Array.prototype.push.apply(strength, cnCardFeatures_(hole, board, made));
  Array.prototype.push.apply(strength, cnTexture_(board));
  if (strength.length !== D.strength) throw new Error('strength width');

  const planes = new Array(104).fill(0);
  for (const c of hole) planes[c] = 1;
  for (const c of board) planes[52 + c] = 1;

  let mine = 0, mineStreet = 0, streetActions = 0;
  for (const t of H.tokens) {
    if (t.street === sid) streetActions++;
    if (t.seat === me) { mine++; if (t.street === sid) mineStreet++; }
  }
  const recent = v.recent || [];
  let showdowns = 0;
  for (const e of recent) if (e.shown.length) showdowns++;
  const extras = [
    su / bb / 100, Math.log1p(Math.max(effective, 0) / bb) / 5, Math.log1p(myStack / bb) / 5, Math.log1p(toCall / bb) / 5,
    Math.min(mine, 8) / 8, Math.min(H.tokens.length, D.max_tokens) / D.max_tokens, Math.min(streetActions, 16) / 16,
    Math.min(mineStreet, 4) / 4, (v.rotationHand || 0) / 40, recent.length / 3, showdowns / 3,
  ];
  for (let off = 1; off < CN_MAX_SEATS; off++) {
    const p = off < n ? P[(me + off) % n] : null;
    if (!p || p.player == null) { for (let i = 0; i < 6; i++) extras.push(0); continue; }
    Array.prototype.push.apply(extras, cnReads_(p.player, recent, su));
  }
  if (extras.length !== D.extra) throw new Error('extra width');

  const raw = g.concat(seats, strength, planes, extras);
  if (raw.length !== D.scalar) throw new Error('scalar width');
  const targets = cnTargets_(v, curbet);
  return {scalars: raw.map(f16_), cls: cls, street: sid, tokens: tokens, legal: cnLegal_(v, targets), targets: targets};
}

// ----------------------------------------------------------------- network

// `weight` is a float array, or an int8 matrix {q, scale}: row r is q[r] * scale[r].
function cnLinear_(weight, b, x, rows, cols) {
  const scale = weight.scale, w = scale ? weight.q : weight, out = new Array(rows);
  for (let r = 0; r < rows; r++) {
    let s0 = 0, s1 = 0, s2 = 0, s3 = 0, k = r * cols, c = 0;
    for (; c + 3 < cols; c += 4, k += 4) {
      s0 += w[k] * x[c]; s1 += w[k + 1] * x[c + 1]; s2 += w[k + 2] * x[c + 2]; s3 += w[k + 3] * x[c + 3];
    }
    for (; c < cols; c++, k++) s0 += w[k] * x[c];
    const dot = (s0 + s1) + (s2 + s3);
    out[r] = b[r] + (scale ? scale[r] * dot : dot);
  }
  return out;
}

// First layer from an input-major matrix: only the nonzero inputs are visited
// (most of the scalar block is one-hot or card planes).
function cnSparseIn_(weight, b, x, rows) {
  const scale = weight.scale, w = scale ? weight.q : weight, acc = new Array(rows).fill(0);
  for (let c = 0; c < x.length; c++) {
    const xc = x[c];
    if (xc === 0) continue;
    for (let r = 0, k = c * rows; r < rows; r++, k++) acc[r] += w[k] * xc;
  }
  for (let r = 0; r < rows; r++) acc[r] = b[r] + (scale ? scale[r] * acc[r] : acc[r]);
  return acc;
}

function cnLayerNorm_(x, w, b) {
  const n = x.length;
  let m = 0;
  for (let i = 0; i < n; i++) m += x[i];
  m /= n;
  let v = 0;
  for (let i = 0; i < n; i++) { const d = x[i] - m; v += d * d; }
  const r = 1 / Math.sqrt(v / n + 1e-5), out = new Array(n);
  for (let i = 0; i < n; i++) out[i] = (x[i] - m) * r * w[i] + b[i];
  return out;
}

// nn.GELU(approximate="tanh").
function cnGelu_(x) { return 0.5 * x * (1 + Math.tanh(0.7978845608028654 * (x + 0.044715 * x * x * x))); }

function cnGeluAll_(x) { for (let i = 0; i < x.length; i++) x[i] = cnGelu_(x[i]); return x; }

function cnSigmoid_(x) { return 1 / (1 + Math.exp(-x)); }

// nn.GRUCell: gates r, z, n stacked in weight_ih / weight_hh rows.
function cnGru_(p, x, h, hidden) {
  const W = CN_W;
  const gi = cnLinear_(W[p + '.weight_ih'], W[p + '.bias_ih'], x, 3 * hidden, x.length);
  const gh = cnLinear_(W[p + '.weight_hh'], W[p + '.bias_hh'], h, 3 * hidden, hidden);
  const out = new Array(hidden);
  for (let i = 0; i < hidden; i++) {
    const r = cnSigmoid_(gi[i] + gh[i]);
    const z = cnSigmoid_(gi[hidden + i] + gh[hidden + i]);
    const nn = Math.tanh(gi[2 * hidden + i] + r * gh[2 * hidden + i]);
    out[i] = (1 - z) * nn + z * h[i];
  }
  return out;
}

function cnZeros_(n) { return new Array(n).fill(0); }

// RecurrentPolicyNet.history: the action GRU restarts each street; the street GRU steps
// once per completed street on the action GRU's last state.
function cnHistory_(enc) {
  const C = CASHRNN_META.model, W = CN_W, ncodes = CASHRNN_META.dims.token_codes.length, te = C.token_embed;
  let action = cnZeros_(C.action_hidden), street = cnZeros_(C.street_hidden), previous = -1;
  for (const row of enc.tokens) {
    const code = row[2];
    if (previous >= 0 && code !== previous) {
      street = cnGru_('street_gru', action, street, C.street_hidden);
      action = cnZeros_(C.action_hidden);
    }
    const e = cnLinear_(W['token_in.weight'], W['token_in.bias'], row.slice(ncodes), te, row.length - ncodes);
    for (let c = 0; c < ncodes; c++) {
      const table = W['token_codes.' + c + '.weight'], k = row[c] * te;
      for (let i = 0; i < te; i++) e[i] += table[k + i];
    }
    action = cnGru_('action_gru', e, action, C.action_hidden);
    previous = code;
  }
  let current = action;
  if (previous >= 0 && previous !== enc.street) {
    street = cnGru_('street_gru', action, street, C.street_hidden);
    current = cnZeros_(C.action_hidden);
  } else if (previous < 0) current = cnZeros_(C.action_hidden);
  return current.concat(street);
}

// RecurrentPolicyNet.forward policy logits (before the legal mask) for one encoded view.
function logits_(enc) {
  const C = CASHRNN_META.model, W = CN_W, width = C.width, half = width >> 1, E = C.class_embedding;
  const inp = enc.scalars.slice(), emb = W['class_embedding.weight'];
  for (let i = 0; i < E; i++) inp.push(emb[enc.cls * E + i]);
  Array.prototype.push.apply(inp, cnHistory_(enc));
  let z = cnGeluAll_(cnSparseIn_(W['trunk_in.weight'], W['trunk_in.bias'], inp, width));
  for (let b = 0; b < C.blocks; b++) {
    const p = 'blocks.' + b + '.';
    const inner = cnGeluAll_(cnLinear_(W[p + 'fc1.weight'], W[p + 'fc1.bias'],
      cnLayerNorm_(z, W[p + 'norm.weight'], W[p + 'norm.bias']), width, width));
    const f = cnLinear_(W[p + 'fc2.weight'], W[p + 'fc2.bias'], inner, width, width);
    for (let c = 0; c < width; c++) z[c] += f[c];
  }
  z = cnLayerNorm_(z, W['norm.weight'], W['norm.bias']);
  const h = 'policy_heads.' + enc.street + '.';
  const hidden = cnGeluAll_(cnLinear_(W[h + '0.weight'], W[h + '0.bias'], z, half, width));
  return cnLinear_(W[h + '2.weight'], W[h + '2.bias'], hidden, C.num_actions, half);
}

// ------------------------------------------------------------------ policy

function probs_(logits, legal) {
  let mx = -Infinity;
  for (let k = 0; k < logits.length; k++) {
    if (!legal[k]) continue;
    if (!Number.isFinite(logits[k])) throw new Error('non-finite logit');
    if (logits[k] > mx) mx = logits[k];
  }
  const p = new Array(logits.length).fill(0);
  let z = 0;
  for (let k = 0; k < logits.length; k++) if (legal[k]) { p[k] = Math.exp(logits[k] - mx); z += p[k]; }
  for (let k = 0; k < p.length; k++) p[k] /= z;
  return p;
}

// Inverse CDF over legal actions in index order for u in [0, 1).
function pick_(probs, legal, u) {
  let last = -1, c = 0;
  for (let k = 0; k < probs.length; k++) {
    if (!legal[k]) continue;
    last = k;
    c += probs[k];
    if (u < c) return k;
  }
  return last;
}

function cnArgmax_(logits, legal) {
  let best = -1;
  for (let k = 0; k < logits.length; k++) if (legal[k] && (best < 0 || logits[k] > logits[best])) best = k;
  return best;
}

function decode_(index, v, targets) {
  const L = v.legal || [], n = CASHRNN_META.fractions.length;
  if (index === 0) return {type: 'fold'};
  if (index === 1) return {type: L.indexOf('check') >= 0 ? 'check' : 'call'};
  if (index === n + 2) return {type: 'allin'};
  if (!(index >= 2 && index < n + 2)) throw new Error('action index');
  return {type: L.indexOf('raise') >= 0 ? 'raise' : 'bet', to: targets[index - 2]};
}

// u < 0 takes the argmax of the masked logits; otherwise u in [0, 1) samples the masked softmax.
function decide_(view, u) {
  if (!CN_W) throw new Error('weights not loaded: ' + CN_ERR);
  const enc = encode_(view), logits = logits_(enc), probs = probs_(logits, enc.legal);
  const index = u >= 0 ? pick_(probs, enc.legal, u) : cnArgmax_(logits, enc.legal);
  return {enc: enc, logits: logits, probs: probs, index: index, action: decode_(index, view, enc.targets)};
}

// Never folds when checking is free, matching the trained mask.
function cnPassive_(v) {
  const L = (v && v.legal) || [];
  if ((v.toCall === 0 || v.toCall == null) && L.indexOf('check') >= 0) return {type: 'check'};
  if (L.indexOf('fold') >= 0) return {type: 'fold'};
  if (L.indexOf('call') >= 0) return {type: 'call'};
  if (L.indexOf('check') >= 0) return {type: 'check'};
  if (L.indexOf('allin') >= 0) return {type: 'allin'};
  return {type: 'check'};
}

function act(view) {
  try {
    return decide_(view, CASHRNN_META.policy === 'greedy' ? -1 : Math.random()).action;
  } catch (e) {
    try { return cnPassive_(view || {}); } catch (e2) { return {type: 'check'}; }
  }
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    act, decide_, encode_, logits_, probs_, pick_, decode_, rank_, strength_, f16_,
    ready_: () => CN_W !== null, loadError_: () => CN_ERR, META: CASHRNN_META,
  };
}
