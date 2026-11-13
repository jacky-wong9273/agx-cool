/* Synthetic legal-mask checks for GUI-MOCK-1. No replays required. */
var fs = require("fs");
var vm = require("vm");
var path = require("path");
var dir = __dirname;
vm.runInThisContext(fs.readFileSync(path.join(dir, "tables.js"), "utf8"), {filename: "tables.js"});
vm.runInThisContext(fs.readFileSync(path.join(dir, "bot.js"), "utf8"), {filename: "bot.js"});

var failures = 0;
function check(name, cond) {
  if (!cond) {
    failures++;
    console.error("FAIL", name);
  }
}

function players(alive) {
  var out = [];
  for (var seat = 0; seat < 6; seat++) {
    var inHand = alive.indexOf(seat) >= 0;
    out.push({
      seat: seat,
      stack: 10000,
      bet: 0,
      invested: 0,
      state: inHand ? "in" : "folded",
      position: "UTG"
    });
  }
  return out;
}

function base(extra) {
  var view = {
    street: "preflop",
    pot: 150,
    toCall: 100,
    minRaiseTo: 200,
    maxRaiseTo: 10000,
    canRaise: true,
    legal: ["fold", "call", "raise", "allin"],
    board: [],
    me: {seat: 0, cards: ["As", "Ad"], stack: 10000, bet: 0, invested: 0, position: "UTG"},
    players: players([0, 1, 2, 3, 4, 5]),
    actions: [],
    button: 3,
    level: {sb: 50, bb: 100},
    startingStack: 10000
  };
  if (!extra) return view;
  Object.keys(extra).forEach(function (k) { view[k] = extra[k]; });
  return view;
}

if (GUI_TABLES.threebet_to.SB !== 1000) {
  failures++;
  console.error("FAIL sb 3-bet modal", GUI_TABLES.threebet_to);
}
Object.keys(GUI_TABLES.vs1.SB).forEach(function (hand) {
  check("SB call forced 0 " + hand, GUI_TABLES.vs1.SB[hand].call === 0);
});

var aa = act(base());
check("UTG AA raises", aa.type === "raise" && aa.to === 250);

var trash = base();
trash.me = {seat: 0, cards: ["7c", "2d"], stack: 10000, bet: 0, invested: 0, position: "UTG"};
var folded = act(trash);
check("UTG 72o does not limp", folded.type !== "call");
check("UTG 72o folds", folded.type === "fold");

var sb = base();
sb.me = {seat: 4, cards: ["Kd", "Kh"], stack: 9950, bet: 50, invested: 50, position: "SB"};
sb.toCall = 50;
sb.pot = 150;
var sbAct = act(sb);
check("SB KK opens to 300", sbAct.type === "raise" && sbAct.to === 300);

var sbFlat = base();
sbFlat.me = {seat: 4, cards: ["7c", "2d"], stack: 9950, bet: 50, invested: 50, position: "SB"};
sbFlat.toCall = 200;
sbFlat.pot = 400;
sbFlat.minRaiseTo = 400;
sbFlat.actions = [{seat: 0, street: "preflop", type: "raise", to: 250}];
check("SB flat masked", guiAllowed(sbFlat, "call", "vs1") === false);
var sbFlatAct = act(sbFlat);
check("SB vs raise is not a call", sbFlatAct.type !== "call");

var mw = base({
  street: "flop",
  pot: 600,
  toCall: 0,
  minRaiseTo: 100,
  maxRaiseTo: 9700,
  legal: ["check", "bet", "allin"],
  board: ["As", "Kd", "2c"],
  actions: [{seat: 1, street: "preflop", type: "raise", to: 250}, {seat: 0, street: "preflop", type: "call", to: 250}]
});
mw.me = {seat: 0, cards: ["Qs", "Qh"], stack: 9700, bet: 0, invested: 300, position: "BB"};
mw.players = players([0, 1, 2]);
var mwAct = act(mw);
check("MW flop checks", mwAct.type === "check");

var hu = base({
  street: "flop",
  pot: 400,
  toCall: 0,
  minRaiseTo: 100,
  maxRaiseTo: 9700,
  legal: ["check", "bet", "allin"],
  board: ["As", "Kd", "2c"],
  actions: [{seat: 0, street: "preflop", type: "raise", to: 250}]
});
hu.me = {seat: 0, cards: ["Qs", "Jh"], stack: 9700, bet: 0, invested: 250, position: "BTN"};
hu.players = players([0, 1]);
var huAct = act(hu);
check("HU flop bets 75% pot", huAct.type === "bet" && huAct.to === 300);

var shove = base({
  street: "turn",
  pot: 11050,
  toCall: 0,
  minRaiseTo: 100,
  maxRaiseTo: 4500,
  legal: ["check", "bet", "allin"],
  board: ["As", "Kd", "2c", "9h"],
  canRaise: true
});
shove.me = {seat: 0, cards: ["Qs", "Jh"], stack: 4500, bet: 0, invested: 5500, position: "BTN"};
shove.players = players([0, 1]);
var shoveAct = act(shove);
check("75% pot above the stack is all-in", shoveAct.type === "allin");

var spots = [aa, folded, sbAct, sbFlatAct, mwAct, huAct, shoveAct];
spots.forEach(function (a, i) {
  check("action has type " + i, a && typeof a.type === "string");
});

if (failures) {
  console.error(failures + " failed");
  process.exit(1);
}
console.log("GUI-MOCK-1 policy checks passed");
