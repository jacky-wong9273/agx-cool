// poker.train cash-nn act(view) runtime. `export_js.py` prepends CASHNN_META and CASHNN_BLOB.
// Each part mirrors a Python module: encoder = features.py, mask and sizes = actions.py,
// strength = equity.py, hand ranks = fasteval.py, network = model.py, float16 inputs =
// selfplay.quantize. A change there must be made here too; `export_js --check` compares the two.

const CN_F32 = typeof Float32Array === 'function' ? Float32Array : Array;
const CN_STREETS = ['preflop', 'flop', 'turn', 'river'];
const CN_TYPES = ['fold', 'check', 'call', 'bet', 'raise', 'allin'];
const CN_STATES = ['in', 'allin', 'folded'];
const CN_RANKS = '23456789TJQKA';
const CN_SUITS = 'shdc';
const CN_MAX_SEATS = 6;
const CN_MAX_OPP = 5;
const CN_SHIFT = 20;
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

// erf(x) = 2/sqrt(pi) * exp(-x^2) * sum_n (2x^2)^n x / (2n+1)!!; every term is positive.
function erf_(x) {
  const a = Math.abs(x);
  if (a >= 6) return x < 0 ? -1 : 1;
  const two = 2 * a * a;
  let term = a, sum = a;
  for (let n = 1; n < 400; n++) {
    term *= two / (2 * n + 1);
    sum += term;
    if (term <= sum * 1e-17) break;
  }
  const r = Math.min(1.1283791670955126 * Math.exp(-a * a) * sum, 1);
  return x < 0 ? -r : r;
}

function cnGelu_(x) { return 0.5 * x * (1 + erf_(x * Math.SQRT1_2)); }

function cnRoundEven_(x) {
  const f = Math.floor(x), d = x - f;
  if (d > 0.5) return f + 1;
  if (d < 0.5) return f;
  return f % 2 === 0 ? f : f + 1;
}

// ------------------------------------------------------------- weight blob

// rsi-poker-4.1 allows 2s to initialize, and a QuickJS time interrupt is not a
// catchable exception (the try around cnLoad_ does not see it). A full24h int8
// blob is about 3.6M characters. Decoding it one character at a time in
// quickjs 1.19.4 took about 0.45s here, and the whole cnLoad_ about 0.63s;
// the same package is the local side of the 3.2× rsi-quickjs-2 factor in
// tank/scripted/engine/constants.py, which puts that init over 2s. Two
// alphabet characters are one lookup. Values above 4095 are the empty-slot
// sentinel, so a character outside the alphabet still throws.
const CN_B64P = (function () {
  const t = typeof Uint16Array === 'function' ? new Uint16Array(16384) : new Array(16384);
  for (let i = 0; i < 16384; i++) t[i] = 65535;
  const s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  for (let i = 0; i < 64; i++) {
    const ca = s.charCodeAt(i);
    for (let j = 0; j < 64; j++) t[(ca << 7) | s.charCodeAt(j)] = (i << 6) | j;
  }
  return t;
})();

function cnBytes_(text) {
  const n = text.length;
  let pad = 0;
  if (n > 0 && text.charCodeAt(n - 1) === 61) pad = n > 1 && text.charCodeAt(n - 2) === 61 ? 2 : 1;
  const size = ((n - pad) * 3) >> 2;
  const out = typeof Uint8Array === 'function' ? new Uint8Array(size) : new Array(size).fill(0);
  const stop = pad ? n - 4 : n;
  let o = 0;
  for (let i = 0; i < stop; i += 4) {
    const c0 = text.charCodeAt(i), c1 = text.charCodeAt(i + 1), c2 = text.charCodeAt(i + 2), c3 = text.charCodeAt(i + 3);
    const ab = c0 < 128 && c1 < 128 ? CN_B64P[(c0 << 7) | c1] : 65535;
    const cd = c2 < 128 && c3 < 128 ? CN_B64P[(c2 << 7) | c3] : 65535;
    if ((ab | cd) > 4095) throw new Error('blob');
    out[o++] = ab >>> 4;
    out[o++] = ((ab & 15) << 4) | (cd >>> 8);
    out[o++] = cd & 255;
  }
  if (pad === 1) {
    const c0 = text.charCodeAt(stop), c1 = text.charCodeAt(stop + 1), c2 = text.charCodeAt(stop + 2);
    const ab = c0 < 128 && c1 < 128 ? CN_B64P[(c0 << 7) | c1] : 65535;
    const c = c2 < 128 ? CN_B64P[(c2 << 7) | 65] : 65535;
    if (ab > 4095 || c > 4095) throw new Error('blob');
    out[o++] = ab >>> 4;
    out[o++] = ((ab & 15) << 4) | (c >>> 8);
  } else if (pad === 2) {
    const c0 = text.charCodeAt(stop), c1 = text.charCodeAt(stop + 1);
    const ab = c0 < 128 && c1 < 128 ? CN_B64P[(c0 << 7) | c1] : 65535;
    if (ab > 4095) throw new Error('blob');
    out[o++] = ab >>> 4;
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

// Manifest rows are [name, kind, shape, byteOffset] plus the scale offset for 'i8'
// (one float32 scale per output row; value = fround(q * scale), as torch does in float32).
function cnLoad_() {
  const bytes = cnBytes_(CASHNN_BLOB), out = {};
  for (const t of CASHNN_META.tensors) {
    const name = t[0], kind = t[1], shape = t[2], off = t[3];
    let n = 1;
    for (const d of shape) n *= d;
    let arr;
    if (kind === 'u8') {
      arr = new Array(n);
      for (let i = 0; i < n; i++) arr[i] = bytes[off + i];
    } else if (kind === 'f32') {
      arr = new CN_F32(n);
      for (let i = 0; i < n; i++) arr[i] = cnReadF32_(bytes, off + 4 * i);
    } else if (kind === 'f16') {
      arr = new CN_F32(n);
      for (let i = 0; i < n; i++) arr[i] = cnReadF16_(bytes, off + 2 * i);
    } else if (kind === 'i8') {
      // Same value as fround((q > 127 ? q - 256 : q) * scale). One scale builds
      // 256 entries, then each weight is a lookup. The per-byte fround made
      // this loop another ~0.2s of init on a full24h blob.
      arr = new CN_F32(n);
      const rows = shape[0], cols = n / rows, scales = t[4], lut = new CN_F32(256);
      for (let r = 0; r < rows; r++) {
        const s = cnReadF32_(bytes, scales + 4 * r);
        for (let q = 0; q < 256; q++) lut[q] = Math.fround((q < 128 ? q : q - 256) * s);
        const base = off + r * cols, dst = r * cols;
        for (let c = 0; c < cols; c++) arr[dst + c] = lut[bytes[base + c]];
      }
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

// [hs, eq1, eqn] as float32, equal to equity.postflop_strength (common random numbers:
// row s of table.perm is the trainer's priority order of all 52 cards for sample s).
function strength_(hole, board, opponents) {
  const seen = new Array(52).fill(false);
  for (const c of hole) seen[c] = true;
  for (const c of board) seen[c] = true;
  const remaining = [];
  for (let c = 0; c < 52; c++) if (!seen[c]) remaining.push(c);
  const b = board.length, mine = rank_(hole.concat(board));
  const cards = new Array(2 + b);
  for (let i = 0; i < b; i++) cards[2 + i] = board[i];
  let wins = 0, combos = 0;
  for (let i = 0; i < remaining.length; i++) {
    cards[0] = remaining[i];
    for (let j = i + 1; j < remaining.length; j++) {
      cards[1] = remaining[j];
      const v = rank_(cards);
      wins += v < mine ? 1 : (v === mine ? 0.5 : 0);
      combos++;
    }
  }
  const runout = 5 - b, need = runout + 2 * CN_MAX_OPP, samples = CASHNN_META.mc_samples;
  const perm = CN_W['table.perm'], opp = Math.min(Math.max(opponents, 1), CN_MAX_OPP);
  const draw = new Array(need), mineCards = new Array(7), oppCards = new Array(7), values = new Array(CN_MAX_OPP);
  mineCards[0] = hole[0];
  mineCards[1] = hole[1];
  let e1 = 0, en = 0;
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
      oppCards[0] = draw[runout + 2 * o];
      oppCards[1] = draw[runout + 2 * o + 1];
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
  return [Math.fround(wins / combos), Math.fround(e1 / samples), Math.fround(en / samples)];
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

// poker.sim views carry `seats`, `level`, and `startingStack`; the fallbacks are the
// training table (players.length seats, blinds 100/200, 10000 stacks).
function cnTable_(v) {
  const n = v.seats != null ? v.seats : v.players.length;
  const players = new Array(n);
  for (let i = 0; i < v.players.length; i++) {
    const p = v.players[i];
    players[p.seat != null ? p.seat : i] = p;
  }
  for (let s = 0; s < n; s++) if (!players[s]) throw new Error('players');
  const level = v.level || {sb: 100, bb: 200};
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
      // poker.sim always logs `to`; a log without it gets the street total that action implies.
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
  for (const f of CASHNN_META.fractions) {
    const total = cnRoundEven_(curbet + f * (v.pot + v.toCall));
    out.push(Math.min(Math.max(total, low), high));
  }
  return out;
}

function cnLegal_(v, targets) {
  const L = v.legal || [], count = CASHNN_META.fractions.length + 3, m = new Array(count).fill(false);
  m[0] = L.indexOf('fold') >= 0;
  m[1] = L.indexOf('check') >= 0 || L.indexOf('call') >= 0;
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

// Network inputs for one view: float16 scalars, hand class, float16 tokens, legal mask.
function encode_(v) {
  const D = CASHNN_META.dims, T = cnTable_(v), n = T.n, P = T.players, me = v.seat, button = v.button;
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

  const g = [];
  cnOneHot_(g, n - 4, 3);
  cnOneHot_(g, sid, 4);
  cnOneHot_(g, myPos, CN_MAX_SEATS);
  g.push(myPos / (n - 1), myOrder === n - 1 ? 1 : 0, behind / 5);
  g.push(live.length / 6, oppLive.length / 5, active.length / 6, (live.length - active.length) / 5);
  g.push(
    pot / su, Math.log1p(pot / bb) / 6, toCall / su, toCall / Math.max(pot + toCall, 1), cnLogRatio_(toCall, pot),
    myStack / su, v.me.bet / su, v.me.invested / su, Math.min(myStack / Math.max(pot, 1), 20) / 20,
    effective / su, Math.min(effective / Math.max(pot, 1), 20) / 20, curbet / su, v.minRaiseTo / su,
    cnLogRatio_(v.minRaiseTo - curbet, pot), v.canRaise ? 1 : 0, lastIncrease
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

  const tokens = [];
  for (let i = Math.max(0, H.tokens.length - D.max_tokens); i < H.tokens.length; i++) {
    const t = H.tokens[i], pb = Math.max(t.potBefore, 1);
    tokens.push([
      cnMod_(t.seat - me, n), cnMod_(t.seat - button, n), t.street, t.type, t.to / su, t.added / su,
      Math.log1p(t.added / pb), Math.log1p(t.increase / pb), t.potBefore / su, t.allinAfter ? 1 : 0,
    ].map(f16_));
  }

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
  const raw = g.concat(seats, strength, planes);
  if (raw.length !== D.scalar) throw new Error('scalar width');
  const targets = cnTargets_(v, curbet);
  return {scalars: raw.map(f16_), cls: cls, tokens: tokens, legal: cnLegal_(v, targets), targets: targets};
}

// ----------------------------------------------------------------- network

function cnLinear_(w, b, x, rows, cols) {
  const out = new Array(rows);
  for (let r = 0; r < rows; r++) {
    let s0 = 0, s1 = 0, s2 = 0, s3 = 0, k = r * cols, c = 0;
    for (; c + 3 < cols; c += 4, k += 4) {
      s0 += w[k] * x[c]; s1 += w[k + 1] * x[c + 1]; s2 += w[k + 2] * x[c + 2]; s3 += w[k + 3] * x[c + 3];
    }
    for (; c < cols; c++, k++) s0 += w[k] * x[c];
    out[r] = b[r] + ((s0 + s1) + (s2 + s3));
  }
  return out;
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

function cnGeluAll_(x) { for (let i = 0; i < x.length; i++) x[i] = cnGelu_(x[i]); return x; }

// PolicyValueNet.forward policy logits (before the legal mask) for one encoded view.
function logits_(enc) {
  const C = CASHNN_META.model, W = CN_W, width = C.width, tw = C.token_width, half = width >> 1;
  const ncodes = CASHNN_META.dims.token_codes.length, E = C.class_embedding;
  const inp = enc.scalars.slice(), emb = W['class_embedding.weight'];
  for (let i = 0; i < E; i++) inp.push(emb[enc.cls * E + i]);
  const x = cnGeluAll_(cnLinear_(W['scalar_in.0.weight'], W['scalar_in.0.bias'], inp, width, inp.length));

  const L = enc.tokens.length, pos = W['positions'], start = W['start_token'], seq = [];
  const first = new Array(tw);
  for (let i = 0; i < tw; i++) first[i] = start[i] + pos[i];
  seq.push(first);
  for (let t = 0; t < L; t++) {
    const row = enc.tokens[t];
    const h = cnLinear_(W['token_in.weight'], W['token_in.bias'], row.slice(ncodes), tw, row.length - ncodes);
    for (let c = 0; c < ncodes; c++) {
      const e = W['token_codes.' + c + '.weight'], code = row[c];
      for (let i = 0; i < tw; i++) h[i] += e[code * tw + i];
    }
    for (let i = 0; i < tw; i++) h[i] += pos[(t + 1) * tw + i];
    seq.push(h);
  }
  const heads = C.token_heads, hd = tw / heads, scale = 1 / Math.sqrt(hd), N = L + 1;
  for (let l = 0; l < C.token_layers; l++) {
    const p = 'token_encoder.layers.' + l + '.';
    const qkv = seq.map(r => cnLinear_(W[p + 'self_attn.in_proj_weight'], W[p + 'self_attn.in_proj_bias'],
      cnLayerNorm_(r, W[p + 'norm1.weight'], W[p + 'norm1.bias']), 3 * tw, tw));
    const attn = [];
    for (let i = 0; i < N; i++) {
      const o = new Array(tw).fill(0), q = qkv[i], scores = new Array(N);
      for (let h = 0; h < heads; h++) {
        const qo = h * hd, ko = tw + h * hd, vo = 2 * tw + h * hd;
        let mx = -Infinity;
        for (let j = 0; j < N; j++) {
          let d = 0;
          const k = qkv[j];
          for (let c = 0; c < hd; c++) d += q[qo + c] * k[ko + c];
          scores[j] = d * scale;
          if (scores[j] > mx) mx = scores[j];
        }
        let z = 0;
        for (let j = 0; j < N; j++) { scores[j] = Math.exp(scores[j] - mx); z += scores[j]; }
        for (let j = 0; j < N; j++) {
          const a = scores[j] / z, vv = qkv[j];
          for (let c = 0; c < hd; c++) o[qo + c] += a * vv[vo + c];
        }
      }
      attn.push(o);
    }
    for (let i = 0; i < N; i++) {
      const r = seq[i];
      const proj = cnLinear_(W[p + 'self_attn.out_proj.weight'], W[p + 'self_attn.out_proj.bias'], attn[i], tw, tw);
      for (let c = 0; c < tw; c++) r[c] += proj[c];
      const inner = cnGeluAll_(cnLinear_(W[p + 'linear1.weight'], W[p + 'linear1.bias'],
        cnLayerNorm_(r, W[p + 'norm2.weight'], W[p + 'norm2.bias']), 2 * tw, tw));
      const ff = cnLinear_(W[p + 'linear2.weight'], W[p + 'linear2.bias'], inner, tw, 2 * tw);
      for (let c = 0; c < tw; c++) r[c] += ff[c];
    }
  }
  const mean = new Array(tw).fill(0);
  for (let t = 1; t <= L; t++) for (let c = 0; c < tw; c++) mean[c] += seq[t][c];
  for (let c = 0; c < tw; c++) mean[c] /= Math.max(L, 1);
  const history = cnGeluAll_(cnLinear_(W['token_out.1.weight'], W['token_out.1.bias'],
    cnLayerNorm_(seq[0].concat(mean), W['token_out.0.weight'], W['token_out.0.bias']), half, 2 * tw));

  let z = cnLinear_(W['fuse.weight'], W['fuse.bias'], x.concat(history), width, width + half);
  for (let b = 0; b < C.blocks; b++) {
    const p = 'blocks.' + b + '.';
    const inner = cnGeluAll_(cnLinear_(W[p + 'fc1.weight'], W[p + 'fc1.bias'],
      cnLayerNorm_(z, W[p + 'norm.weight'], W[p + 'norm.bias']), width, width));
    const f = cnLinear_(W[p + 'fc2.weight'], W[p + 'fc2.bias'], inner, width, width);
    for (let c = 0; c < width; c++) z[c] += f[c];
  }
  z = cnLayerNorm_(z, W['norm.weight'], W['norm.bias']);
  const hidden = cnGeluAll_(cnLinear_(W['policy_head.0.weight'], W['policy_head.0.bias'], z, half, width));
  return cnLinear_(W['policy_head.2.weight'], W['policy_head.2.bias'], hidden, C.num_actions, half);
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
  const L = v.legal || [], n = CASHNN_META.fractions.length;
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
    return decide_(view, CASHNN_META.policy === 'greedy' ? -1 : Math.random()).action;
  } catch (e) {
    try { return cnPassive_(view || {}); } catch (e2) { return {type: 'check'}; }
  }
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    act, decide_, encode_, logits_, probs_, pick_, decode_, rank_, strength_, f16_, erf_,
    ready_: () => CN_W !== null, loadError_: () => CN_ERR, META: CASHNN_META,
  };
}
