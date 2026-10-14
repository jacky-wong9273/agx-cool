/* METHOD
Category: Trivial blindfold 30% strength split (Jacky 2026-10-14).
Approach: Proxy "win probability" with official-style heuristics (not Monte-Carlo
equity — O(1), no RNG). Threshold 0.30:
  p <= 0.30 → fold or check only (never call/bet/raise/allin)
  p >  0.30 → allin if legal, else safeLegal
Ship on main → agx.cool BEFORE H1 TAG. Future H1 evolves into probabilistic
all-in by street/strength from this base.
Locks: always {type}; emit allin; O(1); no cross-rotation memory;
empty legal → defensive check/fold/call/allin else {type:check}.
Data & training: Own cards + public board/bets only.
END */

function p4Rank(card) {
  return '23456789TJQKA'.indexOf(card[0]) + 2;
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
  const flushDraw = Object.entries(suits).some(([suit, ranks]) => ranks.length === 4
    && view.me.cards.some(card => card[1] === suit));
  const present = new Set(cards.map(p4Rank));
  if (present.has(14)) present.add(1);
  let straightDraw = false;
  for (let start = 1; start <= 10; start++) {
    let hits = 0;
    for (let rank = start; rank < start + 5; rank++) if (present.has(rank)) hits++;
    if (hits === 4) straightDraw = true;
  }
  return { category, usesHolePair, topPair, flushDraw, straightDraw: straightDraw && !straight };
}

function postflopWinProb(view) {
  const made = p4Made(view);
  let value = [0.12, 0.42, 0.66, 0.78, 0.84, 0.88, 0.94, 0.98, 1][made.category];
  if (made.category === 1) value = !made.usesHolePair ? 0.15 : made.topPair ? 0.58 : 0.38;
  if (made.category === 2 && !made.usesHolePair) value = 0.3;
  const draw = view.street === 'river' ? 0 : (made.flushDraw ? 0.16 : 0) + (made.straightDraw ? 0.08 : 0);
  return Math.min(1, value + draw * 0.5);
}

function preflopWinProb(view) {
  const first = p4Rank(view.me.cards[0]);
  const second = p4Rank(view.me.cards[1]);
  const high = Math.max(first, second);
  const low = Math.min(first, second);
  const base = high === 14 ? 10 : high === 13 ? 8 : high === 12 ? 7 : high === 11 ? 6 : high / 2;
  let score;
  if (first === second) score = Math.max(5, base * 2);
  else {
    const gap = high - low - 1;
    const penalty = gap <= 0 ? 0 : gap === 1 ? 1 : gap === 2 ? 2 : gap === 3 ? 4 : 5;
    score = base + (view.me.cards[0][1] === view.me.cards[1][1] ? 2 : 0)
      - penalty + (gap <= 1 && high < 12 ? 1 : 0);
  }
  // Normalize official p4Preflop (~0–20+) into [0,1]; ~6/20 = 0.30 threshold zone.
  return Math.max(0, Math.min(1, score / 20));
}

function winProb(view) {
  if (!view.me || !view.me.cards || view.me.cards.length < 2) return 0;
  if (view.street === 'preflop') return preflopWinProb(view);
  return postflopWinProb(view);
}

function safeLegal(view) {
  const L = view.legal || [];
  for (const t of ['check', 'fold', 'call', 'allin']) if (L.includes(t)) return { type: t };
  return { type: 'check' };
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
    const p = winProb(view);
    if (p > 0.30) {
      if (L.includes('allin')) return { type: 'allin' };
      return safeLegal(view);
    }
    return foldOrCheck(view);
  } catch (e) {
    return safeLegal(view);
  }
}
