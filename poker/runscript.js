/* METHOD
H1-v5 (dev) — job eb595415 learn. H1-v4 tip v5: −157.500 mbb/hand,
  legal 0/252, rank 6/6. Clears T30 and H1-v3, still cellar.
  See docs/poker/LEARN_H1v4_eb595415.md.
Why: After our opens the field folds ~87%. The ~9% BTN/SB blocker mix
  under-fired. Steal more from CO/BTN. No jam retune.
What: H1-v4 lines. UTG still drops 77–88. CO/BTN unopened also open
  ATs–A2s, KQo, KJs, QJs, ATo at to=clamp(300). Those extras fold from
  UTG/HJ/SB (BB checks when toCall is 0). Facing exactly one min-open
  (toCall ≤ 3×level.bb) and zero preflop calls, CO/BTN/SB blocker
  (ATs–A2s or KQo) min-raises ~21% (mix < 0.21) when canRaise; a caller
  folds/checks. Premium jam QQ+/AK. Postflop unchanged.
Locks: always {type}; to only; allin; O(1); no cross-rotation memory.
Gate: dev only. No main until Expert preferred bar / #1. No agx submit.
END */

function p4Rank(card) {
  return '23456789TJQKA'.indexOf(card[0]) + 2;
}

function handParts(cards) {
  const sorted = cards.slice().sort((x, y) => p4Rank(y) - p4Rank(x) || x[1].localeCompare(y[1]));
  const a = sorted[0], b = sorted[1];
  return { a, b, pair: a[0] === b[0], suited: a[1] === b[1] };
}

/** QQ+ or AK */
function isPremium(h) {
  if (h.pair && p4Rank(h.a) >= 12) return true; // QQ=12, KK=13, AA=14
  return !h.pair && h.a[0] === 'A' && h.b[0] === 'K';
}

/** AQ, AJs+, KQs. Shared by the full medium band and the tighter UTG band. */
function isMediumBroadway(h) {
  if (h.suited) {
    if (h.a[0] === 'A' && p4Rank(h.b) >= 11) return true; // AJs+
    if (h.a[0] === 'K' && h.b[0] === 'Q') return true; // KQs
  } else if (!h.pair && h.a[0] === 'A' && h.b[0] === 'Q') return true; // AQ
  return false;
}

/** Medium open band: 77–JJ, AQ, AJs+, KQs — not jam. */
function isOpenBand(h) {
  if (isPremium(h)) return false;
  if (h.pair && p4Rank(h.a) >= 7) return true; // 77–JJ (QQ+ is premium)
  return isMediumBroadway(h);
}

/** UTG medium: 99–JJ, AQ, AJs+, KQs. 77–88 fold. */
function isUtgOpenBand(h) {
  if (isPremium(h)) return false;
  if (h.pair && p4Rank(h.a) >= 9) return true; // 99–JJ
  return isMediumBroadway(h);
}

/** Blockers: suited ace outside premium and the medium open band (ATs–A2s), or KQo. */
function isBlocker(h) {
  if (isPremium(h) || isOpenBand(h)) return false;
  if (h.suited && h.a[0] === 'A') return true;
  return !h.pair && !h.suited && h.a[0] === 'K' && h.b[0] === 'Q';
}

/**
 * CO/BTN unopened steal extras. Not part of the medium band and not opened
 * from UTG/HJ/SB/BB: ATs–A2s, KQo, KJs, QJs, ATo.
 */
function isLateSteal(h) {
  if (isPremium(h) || isOpenBand(h)) return false;
  if (h.suited && h.a[0] === 'A') return true; // ATs–A2s
  if (h.suited && h.a[0] === 'K' && h.b[0] === 'J') return true; // KJs
  if (h.suited && h.a[0] === 'Q' && h.b[0] === 'J') return true; // QJs
  if (!h.pair && !h.suited && h.a[0] === 'K' && h.b[0] === 'Q') return true; // KQo
  if (!h.pair && !h.suited && h.a[0] === 'A' && h.b[0] === 'T') return true; // ATo
  return false;
}

function p4HasStraight(ranks) {
  const present = new Set(ranks);
  if (present.has(14)) present.add(1);
  let run = 0;
  for (let rank = 1; rank <= 14; rank++) {
    run = present.has(rank) ? run + 1 : 0;
    if (run >= 5) return true;
  }
  return false;
}

function p4Made(view) {
  const cards = view.me.cards.concat(view.board || []);
  const counts = {};
  const suits = {};
  for (const card of cards) {
    const rank = p4Rank(card);
    counts[rank] = (counts[rank] || 0) + 1;
    if (!suits[card[1]]) suits[card[1]] = [];
    suits[card[1]].push(rank);
  }
  const groups = Object.values(counts).sort((a, b) => b - a);
  const flushRanks = Object.values(suits).find(r => r.length >= 5);
  const straight = p4HasStraight(Object.keys(counts).map(Number));
  let category = 0;
  if (flushRanks && p4HasStraight(flushRanks)) category = 8;
  else if (groups[0] === 4) category = 7;
  else if (groups[0] === 3 && (groups[1] || 0) >= 2) category = 6;
  else if (flushRanks) category = 5;
  else if (straight) category = 4;
  else if (groups[0] === 3) category = 3;
  else if (groups[0] === 2 && (groups[1] || 0) === 2) category = 2;
  else if (groups[0] === 2) category = 1;
  const boardRanks = (view.board || []).map(p4Rank);
  const holeRanks = view.me.cards.map(p4Rank);
  const pocket = holeRanks[0] === holeRanks[1];
  const boardTop = boardRanks.length ? Math.max(...boardRanks) : 0;
  const usesHolePair = pocket || holeRanks.some(r => boardRanks.includes(r));
  const topPair = usesHolePair && (holeRanks.includes(boardTop) || (pocket && holeRanks[0] > boardTop));
  return { category, usesHolePair, topPair };
}

function shortSPR(view) {
  const pot = view.pot || 0;
  const stack = (view.me && view.me.stack != null) ? view.me.stack : 10000;
  if (pot <= 0) return false;
  return stack / pot <= 2.5;
}

function safeLegal(view) {
  const L = view.legal || [];
  for (const t of ['check', 'fold', 'call', 'allin']) if (L.includes(t)) return { type: t };
  return { type: 'check' };
}

function canType(view, t) { return (view.legal || []).includes(t); }

function clampTo(view, desired) {
  const lo = view.minRaiseTo, hi = view.maxRaiseTo;
  if (lo == null || hi == null) return null;
  return Math.max(lo, Math.min(hi, desired | 0));
}

function facingRaise(view) {
  return aggressiveCount(view) > 0;
}

function aggressiveCount(view) {
  let n = 0;
  for (const a of (view.actions || [])) {
    const t = a && a.type;
    if (t === 'raise' || t === 'bet' || t === 'allin') n++;
  }
  return n;
}

/**
 * Preflop calls and limps in view.actions. Blind posts are not call
 * actions. A missing street counts (smoke and some views omit it);
 * flop/turn/river calls do not. Any count above 0 blocks the 3bet.
 */
function preflopCallCount(view) {
  let n = 0;
  for (const a of (view.actions || [])) {
    if (!a || a.type !== 'call') continue;
    if (a.street && a.street !== 'preflop') continue;
    n++;
  }
  return n;
}

/**
 * Seat label from the observation. Traces and baselines use
 * view.me.position in {UTG, HJ, CO, BTN, SB, BB}. UTG is first to act
 * preflop. Unlabeled seats stay on the tight UTG medium band.
 */
function seatPosition(view) {
  const p = view.me && view.me.position;
  return typeof p === 'string' ? p : '';
}

function keepsSmallPairs(view) {
  const p = seatPosition(view);
  return p === 'HJ' || p === 'CO' || p === 'BTN' || p === 'SB' || p === 'BB';
}

/** CO and BTN. Trace labels are the exact strings already used by H1-v4. */
function isCoOrBtn(view) {
  const p = seatPosition(view);
  return p === 'CO' || p === 'BTN';
}

/**
 * Late blocker 3bet seats. eb595415 labels are UTG/HJ/CO/BTN/SB/BB.
 * LEARN lists CO facing min-opens with BTN and SB, so CO is included.
 * Unlabeled seats are not late.
 */
function isLateBlockerSeat(view) {
  const p = seatPosition(view);
  return p === 'CO' || p === 'BTN' || p === 'SB';
}

/** Big blind from view.level.bb (this match: sb 50, bb 100). Missing bb → 0. */
function blindBb(view) {
  const bb = view.level && view.level.bb;
  return typeof bb === 'number' && bb > 0 ? bb : 0;
}

/** Min-open: still to call at most 3 big blinds. */
function isMinOpen(view) {
  const bb = blindBb(view);
  if (!bb) return false;
  return (view.toCall || 0) <= 3 * bb;
}

/** Unit mix in [0, 1). Hole cards + pot + street only — no rotation or recent. */
function mixUnit(view) {
  const cards = ((view.me && view.me.cards) || []).slice().sort().join(',');
  const text = [cards, String(view.pot), String(view.street)].join('|');
  let hash = 2166136261;
  for (let i = 0; i < text.length; i++) {
    hash = Math.imul(hash ^ text.charCodeAt(i), 16777619) >>> 0;
  }
  return hash / 4294967296;
}

function foldOrCheck(view) {
  const L = view.legal || [];
  if (L.includes('check')) return { type: 'check' };
  if (L.includes('fold')) return { type: 'fold' };
  return safeLegal(view);
}

function act(view) {
  try {
    const L = view.legal || [];
    if (!L.length) return safeLegal(view);

    const h = handParts(view.me.cards);

    // --- postflop ---
    if (view.street !== 'preflop') {
      const made = p4Made(view);
      const strong = made.category >= 3; // trips+
      const jamOk = strong || (shortSPR(view) && made.category >= 1 && made.topPair);
      if (jamOk && L.includes('allin')) return { type: 'allin' };
      if ((view.toCall || 0) > 0) {
        if (strong && canType(view, 'call')) return { type: 'call' };
        if (canType(view, 'fold')) return { type: 'fold' };
        return safeLegal(view);
      }
      if (canType(view, 'check')) return { type: 'check' };
      return safeLegal(view);
    }

    // --- preflop ---
    const facing = facingRaise(view);

    if (facing) {
      if (isPremium(h)) {
        if (L.includes('allin')) return { type: 'allin' };
        if (view.canRaise && canType(view, 'raise')) {
          const to = clampTo(view, view.minRaiseTo);
          if (to != null) return { type: 'raise', to };
        }
        if (canType(view, 'call')) return { type: 'call' };
      }
      // CO/BTN/SB vs exactly one min-open and no preflop call: blocker ~21% min-raise.
      if (aggressiveCount(view) === 1 && preflopCallCount(view) === 0
          && isLateBlockerSeat(view) && isMinOpen(view)
          && isBlocker(h) && mixUnit(view) < 0.21) {
        if (view.canRaise && canType(view, 'raise')) {
          const to = clampTo(view, view.minRaiseTo);
          if (to != null) return { type: 'raise', to };
        }
      }
      return foldOrCheck(view);
    }

    // unopened
    if (isPremium(h) && L.includes('allin')) return { type: 'allin' };
    if (isPremium(h) && view.canRaise && canType(view, 'raise')) {
      const to = clampTo(view, 300);
      if (to != null) return { type: 'raise', to };
    }
    const medium = keepsSmallPairs(view) ? isOpenBand(h) : isUtgOpenBand(h);
    const lateSteal = isCoOrBtn(view) && isLateSteal(h);
    if ((medium || lateSteal) && view.canRaise && canType(view, 'raise')) {
      const to = clampTo(view, 300);
      if (to != null) return { type: 'raise', to };
    }
    if ((view.toCall || 0) === 0 && canType(view, 'check')) return { type: 'check' };
    return foldOrCheck(view);
  } catch (e) {
    return safeLegal(view);
  }
}
