/* Score GUI-MOCK-1 against extracted decisions.
   node eval.js /path/decisions.jsonl train|holdout|all
   Prints action agreement, locked cells, size calibration, faults.
   Does not fit anything.
*/
var fs = require("fs");
var vm = require("vm");
var path = require("path");

var dir = __dirname;
vm.runInThisContext(fs.readFileSync(path.join(dir, "tables.js"), "utf8"), {filename: "tables.js"});
vm.runInThisContext(fs.readFileSync(path.join(dir, "bot.js"), "utf8"), {filename: "bot.js"});

function viewOf(d) {
  return {
    street: d.street,
    pot: d.pot,
    toCall: d.toCall,
    minRaiseTo: d.minRaiseTo,
    maxRaiseTo: d.maxRaiseTo,
    canRaise: d.canRaise,
    legal: d.legal,
    board: d.board,
    me: d.me,
    players: d.players,
    actions: d.actions,
    button: d.button,
    level: d.level,
    startingStack: d.startingStack
  };
}

function expectedSpot(d) {
  if (d.street !== "preflop") return d.facing;
  if (d.n_raises === 0 && d.position === "BB") return "bb_option";
  if (d.n_raises === 0 && d.n_limps === 0) return "open";
  if (d.n_raises === 0) return "vs_limp";
  if (d.n_raises === 1) return "vs1";
  if (d.n_raises === 2) return "vs3";
  return "vs4";
}

function recordedClass(d, action) {
  if (!action || action.type !== "allin") return action ? action.type : "none";
  var curbet = 0;
  for (var i = 0; i < d.players.length; i++) {
    if (d.players[i].bet > curbet) curbet = d.players[i].bet;
  }
  var maxTo = d.me.bet + d.me.stack;
  if (maxTo <= curbet) return d.toCall > 0 ? "call" : "check";
  return curbet > 0 ? "raise" : "bet";
}

function inRange(view, action) {
  if (!action || !action.type) return false;
  var legal = view.legal || [];
  if (action.type === "allin") return legal.indexOf("allin") >= 0;
  if (legal.indexOf(action.type) < 0) return false;
  if (action.type === "bet" || action.type === "raise") {
    if (!view.canRaise) return false;
    if (typeof action.to !== "number" || !isFinite(action.to)) return false;
    var lo = Math.ceil(view.minRaiseTo);
    var hi = Math.floor(view.maxRaiseTo) - 1;
    if (!(lo <= hi)) return false;
    if (action.to < lo || action.to > hi) return false;
    if (Math.floor(action.to) !== action.to) return false;
  }
  return true;
}

function closest(lo, hi, desired) {
  var best = lo;
  var bestD = Math.abs(desired - lo);
  for (var x = lo + 1; x <= hi; x++) {
    var dist = Math.abs(desired - x);
    if (dist < bestD - 1e-9) {
      best = x;
      bestD = dist;
    }
  }
  return best;
}

function snapTarget(view, desired) {
  var lo = Math.ceil(view.minRaiseTo);
  var hi = Math.floor(view.maxRaiseTo) - 1;
  if (!(lo <= hi)) return null;
  return closest(lo, hi, desired);
}

function emptyCounts() {
  return {n: 0, hit: 0, exp: 0};
}

function addStreet(book, street) {
  if (!book[street]) book[street] = emptyCounts();
  return book[street];
}

function main() {
  var file = process.argv[2];
  var split = process.argv[3] || "holdout";
  var text = fs.readFileSync(file, "utf8").split("\n");
  var parity = {n: 0, hand: 0, group: 0, made: 0, spot: 0};
  var streets = {};
  var overall = emptyCounts();
  var faults = 0;
  var illegal = 0;
  var locked = {
    openN: 0, limp: 0, openRaise: 0, openSizeOk: 0,
    sbN: 0, sbCall: 0,
    huFlopN: 0, huFlopBet: 0, huFlopSizeOk: 0, huFlopBetN: 0,
    mwFlopN: 0, mwFlopCheck: 0,
    bbN: 0, bbCall: 0, bbFold: 0, bbRaise: 0
  };
  var size = {
    openN: 0, openMatch: 0,
    threeN: 0, threeMatch: 0, threeAbs: 0,
    huBetN: 0, huBetSnap: 0, labelInBucket: 0,
    raiseN: 0, raiseAbs: 0
  };
  var seen = 0;
  for (var i = 0; i < text.length; i++) {
    if (!text[i]) continue;
    var d = JSON.parse(text[i]);
    if (split !== "all" && d.split !== split) continue;
    seen++;
    var view = viewOf(d);
    var hand = guiHand169(d.cards);
    var group = guiHandGroup(hand);
    var made = d.street === "preflop" ? null : guiMade(d.cards, d.board);
    var spot = guiSpot(view);
    parity.n++;
    if (hand === d.hand169) parity.hand++;
    if (group === d.group169) parity.group++;
    if (d.street === "preflop" || (made && made.group === d.pgroup && made.draw === d.draw)) parity.made++;
    if (spot === expectedSpot(d)) parity.spot++;
    var decided = guiDecide(view);
    var action = decided.action;
    var cls = recordedClass(d, action);
    var ok = cls === d.action;
    overall.n++;
    if (ok) overall.hit++;
    var p = decided.probs[d.action] || 0;
    overall.exp += p;
    var st = addStreet(streets, d.street);
    st.n++;
    if (ok) st.hit++;
    st.exp += p;
    if (!inRange(view, action)) {
      faults++;
      illegal++;
    }
    var unopened = d.street === "preflop" && d.n_raises === 0 && d.n_limps === 0 && d.toCall > 0;
    if (unopened) {
      locked.openN++;
      if (cls === "call" || action.type === "call") locked.limp++;
      if (cls === "raise" || action.type === "allin") {
        locked.openRaise++;
        var want = d.position === "SB" ? 300 : 250;
        var snapped = snapTarget(view, want);
        var got = action.type === "allin" ? (d.me.bet + d.me.stack) : action.to;
        if (snapped !== null && got === snapped) locked.openSizeOk++;
        else if (action.type === "allin" && want >= view.maxRaiseTo - 1e-6) locked.openSizeOk++;
        size.openN++;
        if (got === d.to && d.action === "raise") size.openMatch++;
      }
    }
    if (d.street === "preflop" && d.n_raises === 1 && d.position === "SB") {
      locked.sbN++;
      if (cls === "call" || action.type === "call") locked.sbCall++;
      if (cls === "raise" || action.type === "allin") {
        size.threeN++;
        var got3 = action.type === "allin" ? (d.me.bet + d.me.stack) : action.to;
        if (d.action === "raise" && got3 === d.to) size.threeMatch++;
        if (d.action === "raise") size.threeAbs += Math.abs(got3 - d.to);
      }
    }
    if (d.street === "flop" && d.hu && d.toCall === 0) {
      locked.huFlopN++;
      if (cls === "bet" || cls === "raise") {
        locked.huFlopBet++;
        locked.huFlopBetN++;
        var desired = d.me.bet + 0.75 * d.pot;
        var snap = snapTarget(view, desired);
        var gotb = action.type === "allin" ? (d.me.bet + d.me.stack) : action.to;
        var shove = desired >= view.maxRaiseTo - 1e-6;
        if ((snap !== null && gotb === snap) || (shove && action.type === "allin")) locked.huFlopSizeOk++;
      }
    }
    if ((d.street === "flop" || d.street === "turn") && d.hu && d.toCall === 0 && (cls === "bet" || cls === "raise")) {
      size.huBetN++;
      var desired2 = d.me.bet + 0.75 * d.pot;
      var snap2 = snapTarget(view, desired2);
      var got2 = action.type === "allin" ? (d.me.bet + d.me.stack) : action.to;
      if (snap2 !== null && got2 === snap2) size.huBetSnap++;
      if (d.action === "bet" || d.action === "raise") {
        var frac = d.pot ? d.amount / d.pot : 0;
        if (frac >= 0.6 && frac <= 0.85) size.labelInBucket++;
      }
    }
    if (d.street === "flop" && !d.hu && d.toCall === 0) {
      locked.mwFlopN++;
      if (cls === "check") locked.mwFlopCheck++;
    }
    if (d.street === "preflop" && d.n_raises === 1 && d.position === "BB") {
      locked.bbN++;
      if (cls === "call") locked.bbCall++;
      else if (cls === "fold") locked.bbFold++;
      else locked.bbRaise++;
    }
    if (d.toCall > 0 && (cls === "raise" || action.type === "allin") && d.action === "raise") {
      size.raiseN++;
      var gotr = action.type === "allin" ? (d.me.bet + d.me.stack) : action.to;
      size.raiseAbs += Math.abs(gotr - d.to);
    }
  }
  function rate(h, n) { return n ? h / n : null; }
  var report = {
    split: split,
    seen: seen,
    parity: parity,
    faults: faults,
    illegal: illegal,
    agreement: {
      overall: rate(overall.hit, overall.n),
      expected: rate(overall.exp, overall.n),
      hit: overall.hit,
      n: overall.n,
      byStreet: {}
    },
    locked: {
      limp: locked.limp,
      openN: locked.openN,
      openSizeOk: locked.openSizeOk,
      openRaise: locked.openRaise,
      sbCall: locked.sbCall,
      sbN: locked.sbN,
      huFlopBetRate: rate(locked.huFlopBet, locked.huFlopN),
      huFlopBet: locked.huFlopBet,
      huFlopN: locked.huFlopN,
      huFlopSizeOk: locked.huFlopSizeOk,
      mwFlopCheckRate: rate(locked.mwFlopCheck, locked.mwFlopN),
      mwFlopCheck: locked.mwFlopCheck,
      mwFlopN: locked.mwFlopN,
      bbCallShare: rate(locked.bbCall, locked.bbN),
      bbCall: locked.bbCall,
      bbFold: locked.bbFold,
      bbRaise: locked.bbRaise,
      bbN: locked.bbN,
      bbCallGtFold: locked.bbCall > locked.bbFold
    },
    size: {
      openMatch: rate(size.openMatch, size.openN),
      openN: size.openN,
      threeMatch: rate(size.threeMatch, size.threeN),
      threeN: size.threeN,
      threeMeanAbs: size.threeN ? size.threeAbs / size.threeN : null,
      huFlopTurnSnap: rate(size.huBetSnap, size.huBetN),
      huBetN: size.huBetN,
      labelInBucket: size.labelInBucket,
      raiseMeanAbs: size.raiseN ? size.raiseAbs / size.raiseN : null,
      raiseN: size.raiseN
    }
  };
  for (var k in streets) {
    report.agreement.byStreet[k] = {
      agreement: rate(streets[k].hit, streets[k].n),
      expected: rate(streets[k].exp, streets[k].n),
      hit: streets[k].hit,
      n: streets[k].n
    };
  }
  console.log(JSON.stringify(report, null, 2));
  if (parity.hand !== parity.n || parity.group !== parity.n || parity.made !== parity.n || parity.spot !== parity.n) {
    process.exitCode = 2;
  }
}

main();
