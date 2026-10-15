/* METHOD
H1-v8 (dev, prep) — H1-v7 (f8cb1d2, agx version 7) plus one cut from the
  eight-match gate miss (PR #34, docs/poker/traces/2026-10-15_h1v7_*).
Why: fold-to-open 690/728 (94.8%) clears 95%, but median mbb is -84.375
  against -60. Bleed is coolers and open-fold drift, not a LATE_3BET kill
  (4-bet 0/19). UTG faces stay 223/229 (97.4%): HJ was not dealt a medium
  versus a sized UTG open, and BB/SB folded that band by chart.
What: H1-v7 lines stay (QQ+/AK jam, HJ LATE_3BET, UTG opens JJ+/AQ+/AKs,
  SB steal, c-bet, blocker mix, BTN_WIDE, BB vs SB extras). BB and SB also
  3-bet 77–JJ, AQ, AJs+, KQs to 3x a single uncalled min-open from UTG.
  BTN and CO do not. Same guards: one raise, zero preflop callers, min-open,
  80%-of-chips fold, never an allin.
Locks: always {type}; to only on bet/raise; allin only for premium or
  made-hand jams; O(1); no cross-rotation memory.
Gate: dev only. Tip v7 stays live until Expert re-smoke PASS and Jacky go.
  No main. No agx submit.
END */

const SB_STEAL = true;     // SB first-in steal band; false restores H1-v5 SB opens
const CBET = true;         // heads-up flop c-bet as the last preflop raiser
const CBET_POT = 1 / 3;    // c-bet size as a fraction of the pot
const BLOCKER_X = 3;       // blocker 3bet target = BLOCKER_X × the open's `to`
const STACK_FOLD = 0.8;    // a blocker 3bet at 80%+ of our chips folds instead
const LATE_3BET = true;    // medium-band 3bet vs a late single open; false restores H1-v5.1
const BTN_WIDE = true;     // wider BTN first-in band; false restores H1-v5.1 BTN opens
const VOLUNTARY = ['fold', 'check', 'call', 'bet', 'raise', 'allin'];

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

/**
 * UTG and unlabeled continue: JJ and AQ (AQo/AQs). QQ+/AK jam earlier.
 * 77–TT, AJs, and KQs are late-seat mediums and fold from UTG.
 */
function isUtgOpenBand(h) {
  if (isPremium(h)) return false;
  if (h.pair && p4Rank(h.a) >= 11) return true; // JJ
  return !h.pair && h.a[0] === 'A' && h.b[0] === 'Q'; // AQ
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

/**
 * SB first-in steal band, 642 of 1326 combos (608 once QQ+/AK jam first):
 * any pair; suited A/K any, Q4s+, J6s+, T6s+, 96s+, 85s+, 75s+, 64s+, 54s;
 * offsuit A2o+, K5o+, Q8o+, J8o+, T8o+, 98o.
 */
function isSbStealBand(h) {
  const hi = p4Rank(h.a), lo = p4Rank(h.b);
  if (h.pair) return true;
  if (h.suited) {
    if (hi >= 13) return true;
    const minLo = {12: 4, 11: 6, 10: 6, 9: 6, 8: 5, 7: 5, 6: 4, 5: 4}[hi];
    return minLo !== undefined && lo >= minLo;
  }
  if (hi === 14) return true;
  const minLo = {13: 5, 12: 8, 11: 8, 10: 8, 9: 8}[hi];
  return minLo !== undefined && lo >= minLo;
}

/** BTN first-in extras on top of the medium band and isLateSteal: 22–66, KTs, QTs, JTs, KJo, A9o. */
function isBtnWide(h) {
  const hi = p4Rank(h.a), lo = p4Rank(h.b);
  if (h.pair) return hi <= 6;
  if (h.suited) return lo === 10 && hi >= 11;
  return (hi === 13 && lo === 11) || (hi === 14 && lo === 9);
}

/** BB vs the SB open: CO/BTN steal extras and the BTN wide extras on top of the medium band. */
function isBbVsSbExtra(h) {
  return isLateSteal(h) || isBtnWide(h);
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

/** Preflop raise/bet/allin count; a missing street counts like preflopCallCount. */
function preflopRaiseCount(view) {
  let n = 0;
  for (const a of (view.actions || [])) {
    if (!a || (a.street && a.street !== 'preflop')) continue;
    if (a.type === 'raise' || a.type === 'bet' || a.type === 'allin') n++;
  }
  return n;
}

/**
 * The blocker gate: exactly one preflop raise, zero preflop calls (no limp,
 * no caller), and a min-open (toCall ≤ 3 × level.bb). Blind posts are not
 * voluntary actions and do not count either way.
 */
function singleUncalledMinOpen(view) {
  return view.street === 'preflop' && preflopRaiseCount(view) === 1
    && preflopCallCount(view) === 0 && isMinOpen(view);
}

/** `to` of the single preflop raise; minRaiseTo when it is missing. */
function singleOpenTo(view) {
  for (const a of (view.actions || [])) {
    if (!a || (a.street && a.street !== 'preflop')) continue;
    if ((a.type === 'raise' || a.type === 'bet' || a.type === 'allin') && typeof a.to === 'number' && a.to > 0) return a.to;
  }
  return view.minRaiseTo;
}

/** Position label of the single preflop raiser, from view.players; '' when unknown. */
function openerPosition(view) {
  for (const a of (view.actions || [])) {
    if (!a || (a.street && a.street !== 'preflop')) continue;
    if (a.type !== 'raise' && a.type !== 'bet' && a.type !== 'allin') continue;
    for (const p of (view.players || [])) {
      if (!p || typeof p.position !== 'string') continue;
      if (Number.isInteger(a.player) && p.player === a.player) return p.position;
      if (!Number.isInteger(a.player) && Number.isInteger(a.seat) && p.seat === a.seat) return p.position;
    }
    return '';
  }
  return '';
}

/** Everyone before us folded preflop (no raise, bet, allin, call or check). */
function foldedToUs(view) {
  for (const a of (view.actions || [])) {
    if (!a || (a.street && a.street !== 'preflop')) continue;
    if (VOLUNTARY.includes(a.type) && a.type !== 'fold') return false;
  }
  return true;
}

function chips(view) {
  const me = view.me || {};
  return (typeof me.stack === 'number' ? me.stack : 0) + (typeof me.bet === 'number' ? me.bet : 0);
}

/** Opening bets are type 'raise' in this engine's legal list; 'bet' if that is what is legal. */
function raiseKind(view) {
  if (canType(view, 'raise')) return 'raise';
  if (canType(view, 'bet')) return 'bet';
  return null;
}

function isMe(view, a) {
  const me = view.me || {};
  if (Number.isInteger(a.player) && Number.isInteger(me.player)) return a.player === me.player;
  if (Number.isInteger(a.seat) && Number.isInteger(me.seat)) return a.seat === me.seat;
  return false;
}

/**
 * Heads-up flop c-bet spot, read only from actions tagged street 'preflop':
 * our action was the last preflop raise/bet/allin, exactly two players were
 * still in at the end of preflop (all players minus distinct preflop
 * folders, not players live now), and nobody has bet the flop. A view with
 * no preflop-tagged history is not a c-bet spot.
 */
function cbetSpot(view) {
  const acts = view.actions || [];
  const pre = acts.filter(a => a && a.street === 'preflop');
  if (!pre.length) return false;
  let last = null;
  for (const a of pre) if (a.type === 'raise' || a.type === 'bet' || a.type === 'allin') last = a;
  if (!last || !isMe(view, last)) return false;
  const folded = new Set();
  for (const a of pre) if (a.type === 'fold') folded.add(Number.isInteger(a.player) ? 'p' + a.player : 's' + a.seat);
  const total = (view.players || []).length || 6;
  if (total - folded.size !== 2) return false;
  return !acts.some(a => a && a.street === 'flop' && (a.type === 'raise' || a.type === 'bet' || a.type === 'allin'));
}

/**
 * Seat label from the observation. Traces and baselines use
 * view.me.position in {UTG, HJ, CO, BTN, SB, BB}. UTG is first to act
 * preflop. Unlabeled seats stay on the tight UTG band (JJ and AQ only).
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
      if (CBET && view.street === 'flop' && (view.toCall || 0) === 0 && view.canRaise && cbetSpot(view)) {
        const kind = raiseKind(view);
        const bet = (view.me.bet || 0) + Math.floor((view.pot || 0) * CBET_POT);
        const to = kind ? clampTo(view, bet) : null;
        if (to != null && to < view.maxRaiseTo && to < STACK_FOLD * chips(view)) return { type: kind, to };
      }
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
      // Medium band 3bet to 3× a single uncalled min-open.
      // H1-v6: BTN/SB/BB versus CO/BTN/SB. H1-v7 adds HJ as an opener on that
      // same band, and HJ itself 3-bets the band versus the open in front of it.
      // H1-v8: SB and BB also 3-bet the medium band versus UTG. BTN and CO do
      // not. BB versus SB extras stay on the SB open only.
      // A caller, a second raise, or a bigger-than-min open never reaches here.
      // A target at 80%+ of our chips, or at maxRaiseTo, folds. Never an allin.
      if (LATE_3BET && singleUncalledMinOpen(view)) {
        const me = seatPosition(view), opener = openerPosition(view);
        const lateOpen = opener === 'HJ' || opener === 'CO' || opener === 'BTN' || opener === 'SB';
        const behind = me === 'BTN' || me === 'SB' || me === 'BB';
        const hjThree = me === 'HJ' && opener !== me;
        const sbBbVsUtg = opener === 'UTG' && (me === 'SB' || me === 'BB');
        const band = isOpenBand(h) || (me === 'BB' && opener === 'SB' && isBbVsSbExtra(h));
        if (opener !== me && band && (hjThree || (lateOpen && behind) || sbBbVsUtg) && view.canRaise && canType(view, 'raise')) {
          const to = clampTo(view, BLOCKER_X * singleOpenTo(view));
          if (to != null && to < view.maxRaiseTo && to < STACK_FOLD * chips(view)) return { type: 'raise', to };
        }
      }
      // CO/BTN/SB vs a single uncalled min-open: blocker ~21% 3bet to 3× the open.
      // A target at 80%+ of our chips, or at maxRaiseTo, folds: never an allin.
      if (singleUncalledMinOpen(view) && isLateBlockerSeat(view)
          && isBlocker(h) && mixUnit(view) < 0.21) {
        if (view.canRaise && canType(view, 'raise')) {
          const to = clampTo(view, BLOCKER_X * singleOpenTo(view));
          if (to != null && to < view.maxRaiseTo && to < STACK_FOLD * chips(view)) return { type: 'raise', to };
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
    const lateSteal = isCoOrBtn(view) && (isLateSteal(h) || (BTN_WIDE && seatPosition(view) === 'BTN' && foldedToUs(view) && isBtnWide(h)));
    const sbSteal = SB_STEAL && seatPosition(view) === 'SB' && foldedToUs(view) && isSbStealBand(h);
    if ((medium || lateSteal || sbSteal) && view.canRaise && canType(view, 'raise')) {
      const to = clampTo(view, 300);
      if (to != null) return { type: 'raise', to };
    }
    if ((view.toCall || 0) === 0 && canType(view, 'check')) return { type: 'check' };
    return foldOrCheck(view);
  } catch (e) {
    return safeLegal(view);
  }
}
