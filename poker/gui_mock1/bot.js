/* GUI-MOCK-1
Tables-and-rules trace imitation of gui. Frequencies come from GUI_TABLES
(16 train jobs). Legal mask and size snap are locked. The mix hash follows
the official p4Mix idea: public cards, board, pot, toCall, me.bet, me.stack,
position, street. It is not keyed by identity or by a previous street's cards
beyond the current board.
*/

var GUI_RANKS = "23456789TJQKA";

function guiRank(card) {
  return GUI_RANKS.indexOf(card[0]);
}

function guiHand169(cards) {
  var a = cards[0];
  var b = cards[1];
  if (guiRank(a) < guiRank(b)) {
    var t = a;
    a = b;
    b = t;
  }
  if (a[0] === b[0]) return a[0] + b[0];
  return a[0] + b[0] + (a[1] === b[1] ? "s" : "o");
}

function guiHandGroup(key) {
  if (key.length === 2) {
    var r = GUI_RANKS.indexOf(key[0]);
    if (r >= 10) return "pair_premium";
    if (r >= 7) return "pair_mid";
    return "pair_low";
  }
  var hi = GUI_RANKS.indexOf(key[0]);
  var lo = GUI_RANKS.indexOf(key[1]);
  var suited = key[2] === "s";
  if (hi === 12 && lo >= 10 && suited) return "suited_ace_high";
  if (hi === 12 && suited) return "suited_ace_low";
  if (hi === 12 && lo >= 9) return "offsuit_ace_high";
  if (hi === 12) return "offsuit_ace_low";
  var broad = hi >= 10 && lo >= 8;
  if (suited && broad) return "suited_broadway";
  if (broad && hi - lo <= 2) return "offsuit_broadway";
  if (suited && hi - lo === 1 && lo >= 3) return "suited_connector";
  if (suited && hi - lo <= 3 && lo >= 4) return "suited_gapper";
  if (suited) return "suited_other";
  if (hi - lo === 1 && lo >= 6) return "offsuit_connector";
  return "trash";
}

function guiStraightHigh(present) {
  var hi;
  var r;
  for (hi = 12; hi >= 4; hi--) {
    var ok = true;
    for (r = hi - 4; r <= hi; r++) if (!present[r]) ok = false;
    if (ok) return hi;
  }
  if (present[12] && present[0] && present[1] && present[2] && present[3]) return 3;
  return -1;
}

function guiEvalCat(cards) {
  var rc = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  var sc = [[], [], [], []];
  var suitOf = "shdc";
  var i;
  for (i = 0; i < cards.length; i++) {
    var r = guiRank(cards[i]);
    rc[r] += 1;
    sc[suitOf.indexOf(cards[i][1])].push(r);
  }
  var present = rc.map(function (x) { return x > 0; });
  for (i = 0; i < 4; i++) {
    if (sc[i].length >= 5) {
      var p = [false, false, false, false, false, false, false, false, false, false, false, false, false];
      var j;
      for (j = 0; j < sc[i].length; j++) p[sc[i][j]] = true;
      if (guiStraightHigh(p) >= 0) return 8;
    }
  }
  var trips = [];
  var pairs = [];
  var quads = false;
  for (r = 12; r >= 0; r--) {
    if (rc[r] === 4) quads = true;
    else if (rc[r] === 3) trips.push(r);
    else if (rc[r] === 2) pairs.push(r);
  }
  if (quads) return 7;
  if (trips.length && (trips.length > 1 || pairs.length)) return 6;
  for (i = 0; i < 4; i++) if (sc[i].length >= 5) return 5;
  if (guiStraightHigh(present) >= 0) return 4;
  if (trips.length) return 3;
  if (pairs.length >= 2) return 2;
  if (pairs.length) return 1;
  return 0;
}

function guiMade(hole, board) {
  var cat = board.length ? guiEvalCat(hole.concat(board)) : 0;
  var holeRanks = [guiRank(hole[0]), guiRank(hole[1])];
  var boardRanks = board.map(guiRank);
  var pocket = holeRanks[0] === holeRanks[1];
  var boardTop = boardRanks.length ? Math.max.apply(null, boardRanks) : -1;
  var holeHits = holeRanks.filter(function (r) { return boardRanks.indexOf(r) >= 0; });
  var uniq = boardRanks.filter(function (r, idx) { return boardRanks.indexOf(r) === idx; });
  uniq.sort(function (a, b) { return b - a; });
  var pairKind = "none";
  if (cat === 1) {
    if (pocket && holeRanks[0] > boardTop) pairKind = "overpair";
    else if (pocket && holeHits.length === 0) pairKind = "underpair";
    else if (holeHits.length && Math.max.apply(null, holeHits) === boardTop) pairKind = "top";
    else if (holeHits.length && uniq.length > 1 && Math.max.apply(null, holeHits) === uniq[1]) pairKind = "second";
    else if (holeHits.length) pairKind = "low";
    else pairKind = "board";
  }
  var suitCounts = {};
  var holeSuits = {};
  holeSuits[hole[0][1]] = true;
  holeSuits[hole[1][1]] = true;
  var cards = hole.concat(board);
  for (var i = 0; i < cards.length; i++) {
    suitCounts[cards[i][1]] = (suitCounts[cards[i][1]] || 0) + 1;
  }
  var flushDraw = false;
  if (cat < 5) {
    for (var s in suitCounts) {
      if (suitCounts[s] === 4 && holeSuits[s]) flushDraw = true;
    }
  }
  var present = {};
  for (i = 0; i < cards.length; i++) present[guiRank(cards[i])] = true;
  if (present[12]) present[-1] = true;
  var holeSet = {};
  holeSet[holeRanks[0]] = true;
  holeSet[holeRanks[1]] = true;
  if (holeSet[12]) holeSet[-1] = true;
  var straightDraw = false;
  if (cat !== 4 && cat !== 8) {
    for (var start = -1; start <= 8; start++) {
      var hits = 0;
      var usesHole = false;
      for (var k = 0; k < 5; k++) {
        var rank = start + k;
        if (present[rank]) {
          hits++;
          if (holeSet[rank]) usesHole = true;
        }
      }
      if (hits === 4 && usesHole) straightDraw = true;
    }
  }
  var group = "air";
  if (cat >= 2) group = "strong";
  else if (cat === 1 && pairKind !== "board") group = "pair";
  var draw = "none";
  if (flushDraw && straightDraw) draw = "fd_sd";
  else if (flushDraw) draw = "fd";
  else if (straightDraw) draw = "sd";
  return {cat: cat, pairKind: pairKind, group: group, draw: draw};
}

function guiMixU32(view) {
  var cards = view.me.cards.join(",");
  var board = view.board.join(",");
  var text = [
    cards, board, view.pot, view.toCall, view.me.bet, view.me.stack,
    view.me.position, view.street
  ].join("|");
  var hash = 2166136261;
  for (var i = 0; i < text.length; i++) {
    hash = Math.imul(hash ^ text.charCodeAt(i), 16777619) >>> 0;
  }
  return hash;
}

function guiActive(view) {
  var n = 0;
  for (var i = 0; i < view.players.length; i++) {
    if (view.players[i].state !== "folded") n++;
  }
  return n;
}

function guiPreflopCounts(view) {
  var raises = 0;
  var limps = 0;
  var actions = view.actions || [];
  for (var i = 0; i < actions.length; i++) {
    var a = actions[i];
    if (a.street !== "preflop") continue;
    if (a.type === "bet" || a.type === "raise" || a.type === "allin") raises++;
    else if (a.type === "call" && raises === 0) limps++;
  }
  return {raises: raises, limps: limps};
}

function guiFacing(view) {
  if (view.street === "preflop") return "preflop";
  var actions = view.actions || [];
  var streetActs = 0;
  var streetBets = 0;
  var lastAgg = null;
  for (var i = 0; i < actions.length; i++) {
    var a = actions[i];
    var agg = a.type === "bet" || a.type === "raise" || a.type === "allin";
    if (a.street === view.street) {
      streetActs++;
      if (agg) streetBets++;
    } else if (agg) {
      lastAgg = a.seat;
    }
  }
  var initiative = lastAgg === view.me.seat;
  if (view.toCall > 0 && streetBets >= 2) return "vs_raise";
  if (view.toCall > 0 && streetBets === 1) return "vs_bet";
  if (view.toCall === 0 && streetActs === 0) return initiative ? "initiative_first" : "donk_first";
  if (view.toCall === 0) return "checked_to";
  return "other";
}

function guiSpot(view) {
  if (view.street !== "preflop") return guiFacing(view);
  var c = guiPreflopCounts(view);
  if (c.raises === 0 && view.me.position === "BB") return "bb_option";
  if (c.raises === 0 && c.limps === 0) return "open";
  if (c.raises === 0) return "vs_limp";
  if (c.raises === 1) return "vs1";
  if (c.raises === 2) return "vs3";
  return "vs4";
}

function guiCell(table, a, b) {
  if (!table || !table[a]) return null;
  return table[a][b] || null;
}

function guiUse(cell, minN) {
  return cell && cell.n >= minN ? cell : null;
}

function guiLookup(view, spot, hand, group) {
  var T = GUI_TABLES;
  var pos = view.me.position;
  if (spot === "open") {
    return guiUse(guiCell(T.open, pos, hand), 1)
      || guiUse(guiCell(T.open_group, pos, group), 1)
      || guiUse(T.open_seat[pos], 1);
  }
  if (spot === "vs_limp") {
    return guiUse(guiCell(T.vs_limp, pos, hand), 1)
      || guiUse(guiCell(T.vs_limp_group, pos, group), 1)
      || guiUse(T.vs_limp_seat[pos], 1);
  }
  if (spot === "bb_option") {
    return guiUse(T.bb_option[pos], 1);
  }
  if (spot === "vs1") {
    return guiUse(guiCell(T.vs1, pos, hand), 1)
      || guiUse(guiCell(T.vs1_group, pos, group), 1)
      || guiUse(T.vs1_seat[pos], 1);
  }
  if (spot === "vs3") {
    return guiUse(guiCell(T.vs3, pos, hand), 1)
      || guiUse(guiCell(T.vs3_group, pos, group), 1)
      || guiUse(T.vs3_seat[pos], 1);
  }
  if (spot === "vs4") {
    return guiUse(T.vs4_group[group], 1)
      || guiUse(T.vs4_seat[pos], 1);
  }
  var made = guiMade(view.me.cards, view.board);
  var hu = guiActive(view) === 2 ? "hu" : "mw";
  var facing = spot;
  // Exact cell (position, hand group, draw), then coarser group, then seat, then facing.
  var keys = [
    [4, [view.street, hu, facing, pos, made.group, made.draw].join("|")],
    [4, [view.street, hu, facing, pos, made.group].join("|")],
    [5, [view.street, hu, facing, made.group, made.draw].join("|")],
    [5, [view.street, hu, facing, made.group].join("|")],
    [1, [view.street, hu, facing, pos].join("|")],
    [1, [view.street, hu, facing].join("|")]
  ];
  for (var i = 0; i < keys.length; i++) {
    var cell = guiUse(T.post[keys[i][1]], keys[i][0]);
    if (cell) return cell;
  }
  return null;
}

function guiAllowed(view, type, spot) {
  var legal = view.legal || [];
  if (legal.indexOf(type) < 0 && !(type === "bet" && legal.indexOf("raise") >= 0) && !(type === "raise" && legal.indexOf("bet") >= 0)) {
    return false;
  }
  if ((type === "bet" || type === "raise") && !view.canRaise) return false;
  if ((type === "bet" || type === "raise") && legal.indexOf("bet") < 0 && legal.indexOf("raise") < 0) return false;
  // Never limp or overlimp: no call when the preflop pot has not been raised.
  if (type === "call" && view.street === "preflop" && guiPreflopCounts(view).raises === 0 && view.toCall > 0) {
    return false;
  }
  // SB vs one raise: fold or 3-bet only.
  if (type === "call" && spot === "vs1" && view.me.position === "SB") return false;
  // Multiway, not facing a bet: check only.
  if ((type === "bet" || type === "raise") && view.street !== "preflop" && guiActive(view) >= 3 && view.toCall === 0) {
    return false;
  }
  return legal.indexOf(type) >= 0 || ((type === "bet" || type === "raise") && (legal.indexOf("bet") >= 0 || legal.indexOf("raise") >= 0));
}

function guiLegalAgg(view) {
  if (view.legal.indexOf("raise") >= 0) return "raise";
  if (view.legal.indexOf("bet") >= 0) return "bet";
  return null;
}

function guiCandidates(view, cell, spot) {
  var order = ["fold", "check", "call", "bet", "raise"];
  var items = [];
  var i;
  for (i = 0; i < order.length; i++) {
    var type = order[i];
    var w = cell ? (cell[type] || 0) : 0;
    if (type === "bet" || type === "raise") {
      // One aggressive bucket. Emit whichever of bet/raise is legal.
      if (type === "raise") continue;
      w = (cell.bet || 0) + (cell.raise || 0);
      type = guiLegalAgg(view) || "bet";
    }
    if (w <= 0) continue;
    if (!guiAllowed(view, type, spot)) continue;
    if (view.legal.indexOf(type) < 0) continue;
    items.push({type: type, w: w});
  }
  return items;
}

function guiSample(view, items) {
  var total = 0;
  var i;
  for (i = 0; i < items.length; i++) total += items[i].w;
  if (total <= 0) return null;
  var r = (guiMixU32(view) / 4294967296) * total;
  for (i = 0; i < items.length; i++) {
    r -= items[i].w;
    if (r < 0) return items[i].type;
  }
  return items[items.length - 1].type;
}

function guiProbs(items) {
  var total = 0;
  var i;
  var out = {fold: 0, check: 0, call: 0, bet: 0, raise: 0};
  for (i = 0; i < items.length; i++) total += items[i].w;
  if (total <= 0) return out;
  for (i = 0; i < items.length; i++) out[items[i].type] = items[i].w / total;
  return out;
}

function guiClosest(lo, hi, desired) {
  var best = lo;
  var bestD = Math.abs(desired - lo);
  for (var x = lo + 1; x <= hi; x++) {
    var d = Math.abs(desired - x);
    if (d < bestD - 1e-9) {
      best = x;
      bestD = d;
    }
  }
  return best;
}

function guiDesiredTo(view, spot) {
  var pos = view.me.position;
  if (spot === "open" || spot === "vs_limp") return pos === "SB" ? 300 : 250;
  if (spot === "vs1") return GUI_TABLES.threebet_to[pos];
  if (spot === "vs4") return view.me.bet + view.me.stack;
  if (view.toCall > 0) {
    // Pot-sized raise: call, then raise by the pot that includes the call.
    return view.me.bet + view.toCall + view.pot + view.toCall;
  }
  return view.me.bet + 0.75 * view.pot;
}

function guiSized(view, desired) {
  var allinTo = view.me.bet + view.me.stack;
  var shove = desired >= view.maxRaiseTo - 1e-6 || desired >= allinTo - 1e-6;
  var kind = guiLegalAgg(view);
  var sizedOk = !!(view.canRaise && kind);
  var lo = Math.ceil(view.minRaiseTo);
  var hi = Math.floor(view.maxRaiseTo) - 1;
  if (!sizedOk || !(lo <= hi)) {
    if (view.legal.indexOf("allin") >= 0) return {type: "allin"};
    return null;
  }
  if (shove && view.legal.indexOf("allin") >= 0) return {type: "allin"};
  return {type: kind, to: guiClosest(lo, hi, desired)};
}

function guiPassive(view) {
  if (view.toCall > 0 && view.legal.indexOf("fold") >= 0) return {type: "fold"};
  if (view.legal.indexOf("check") >= 0) return {type: "check"};
  if (view.legal.indexOf("call") >= 0) return {type: "call"};
  if (view.legal.indexOf("fold") >= 0) return {type: "fold"};
  if (view.legal.indexOf("allin") >= 0) return {type: "allin"};
  return {type: "check"};
}

function guiRealize(view, type, spot) {
  if (type === "fold" || type === "check" || type === "call") return {type: type};
  var sized = guiSized(view, guiDesiredTo(view, spot));
  if (sized) return sized;
  return guiPassive(view);
}

function guiForce(view, type, spot) {
  if (view.legal.indexOf(type) < 0) return null;
  return guiRealize(view, type, spot);
}

function guiDecide(view) {
  var spot = guiSpot(view);
  var hand = guiHand169(view.me.cards);
  var group = guiHandGroup(hand);
  var hu = guiActive(view) === 2;
  // Locked: HU flop, not facing a bet, always bets and snaps to 75% pot.
  if (view.street === "flop" && hu && view.toCall === 0) {
    var bet = guiForce(view, "bet", spot);
    if (bet) return {action: bet, probs: {fold: 0, check: 0, call: 0, bet: 1, raise: 0}, spot: spot, hand: hand, group: group};
  }
  // Locked: multiway and not facing a bet is check only.
  if (view.street !== "preflop" && !hu && view.toCall === 0) {
    var chk = guiForce(view, "check", spot);
    if (chk) return {action: chk, probs: {fold: 0, check: 1, call: 0, bet: 0, raise: 0}, spot: spot, hand: hand, group: group};
  }
  var cell = guiLookup(view, spot, hand, group);
  var items = cell ? guiCandidates(view, cell, spot) : [];
  var picked = items.length ? guiSample(view, items) : null;
  if (!picked) {
    // Locked skeleton for an empty preflop cell: 4-bet-or-fold, no limp.
    if (spot === "vs3" || spot === "vs4") {
      var premium = group === "pair_premium";
      picked = premium && guiLegalAgg(view) ? guiLegalAgg(view) : (view.toCall > 0 ? "fold" : "check");
      if (picked !== "fold" && picked !== "check" && !guiAllowed(view, picked, spot)) {
        picked = view.toCall > 0 ? "fold" : "check";
      }
    } else if (spot === "open" || spot === "vs_limp") {
      var openGroups = {pair_premium: 1, pair_mid: 1, suited_ace_high: 1, offsuit_ace_high: 1};
      picked = openGroups[group] && guiLegalAgg(view) ? guiLegalAgg(view) : (view.toCall > 0 ? "fold" : "check");
    } else if (spot === "vs1" && view.me.position === "SB") {
      var sb3 = group === "pair_premium" || group === "suited_ace_high" || hand === "AKo";
      picked = sb3 && guiLegalAgg(view) ? guiLegalAgg(view) : "fold";
    } else if (spot === "bb_option") {
      picked = view.toCall > 0 ? "fold" : "check";
    } else {
      picked = view.toCall > 0 && view.legal.indexOf("fold") >= 0 ? "fold" : "check";
    }
    if (view.legal.indexOf(picked) < 0) picked = null;
  }
  var action = picked ? guiRealize(view, picked, spot) : guiPassive(view);
  var probs = items.length ? guiProbs(items) : {fold: 0, check: 0, call: 0, bet: 0, raise: 0};
  if (!items.length) probs[action.type === "allin" ? "raise" : action.type] = 1;
  return {action: action, probs: probs, spot: spot, hand: hand, group: group};
}

function act(view) {
  return guiDecide(view).action;
}
