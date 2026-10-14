// Rebuild the policy view at every decision of a public replay events stream
// (GET /api/v1/jobs/{id}/replay/streams/public_events/chunks/0). Shape follows the
// rsi-poker-4.1 observation contract and the recorded training views.
'use strict';
const fs = require('fs');

const POS6 = ['BTN', 'SB', 'BB', 'UTG', 'HJ', 'CO'];

function readEvents(path) {
  const out = [];
  for (const line of fs.readFileSync(path, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    try { out.push(JSON.parse(line)); } catch (e) { /* chunk fragment */ }
  }
  return out;
}

// Calls fn(view, actEvent) before each act event is applied.
function walk(events, fn) {
  const bb = 100;
  let H = null;
  for (const e of events) {
    if (e.event === 'hand_start') {
      const n = e.holes.length;
      const pos = {};
      for (let k = 0; k < n; k++) pos[(e.button + k) % n] = POS6[k];
      H = {hand: e.hand, rotation: e.rotation, rotationHand: e.rotation_hand, button: e.button, A: e.A, holes: e.holes,
        stacks: e.start_stacks.slice(), bets: new Array(n).fill(0), invested: new Array(n).fill(0),
        state: new Array(n).fill('in'), actions: [], board: [], street: 'preflop', maxBet: 0, inc: bb, pos};
    } else if (!H) continue;
    else if (e.event === 'blind') {
      const s = e.seat;
      H.bets[s] += e.amount; H.invested[s] += e.amount; H.stacks[s] -= e.amount;
      H.maxBet = Math.max(H.maxBet, H.bets[s]);
    } else if (e.event === 'street') {
      H.street = e.street; H.board = e.board.slice();
      H.bets.fill(0); H.maxBet = 0; H.inc = bb;
    } else if (e.event === 'act') {
      const s = e.seat;
      const toCall = Math.min(Math.max(0, H.maxBet - H.bets[s]), H.stacks[s]);
      const legal = toCall === 0 ? ['check', 'raise', 'allin'] : H.stacks[s] > toCall ? ['fold', 'call', 'raise', 'allin'] : ['fold', 'call', 'allin'];
      const view = {
        rules: 'rsi-poker-4.0', hand: H.hand, rotation: H.rotation, rotationHand: H.rotationHand, handsPerRotation: 40,
        startingStack: 10000, seat: s, player: H.A[s], street: H.street, board: H.board.slice(), button: H.button,
        pot: H.invested.reduce((a, b) => a + b, 0), level: {sb: 50, bb},
        me: {seat: s, player: H.A[s], cards: H.holes[s].slice(), stack: H.stacks[s], bet: H.bets[s], invested: H.invested[s], position: H.pos[s]},
        players: H.A.map((p, i) => ({seat: i, player: p, stack: H.stacks[i], bet: H.bets[i], invested: H.invested[i], state: H.state[i], position: H.pos[i]})),
        actions: H.actions.map(a => Object.assign({}, a)), recent: [], toCall,
        minRaiseTo: Math.min(H.maxBet > 0 ? H.maxBet + H.inc : bb, H.stacks[s] + H.bets[s]),
        maxRaiseTo: H.stacks[s] + H.bets[s], canRaise: H.stacks[s] > toCall, legal,
      };
      fn(view, e);
      const type = e.action;
      const to = e.to || 0;
      if (type === 'fold') H.state[s] = 'folded';
      else if (type === 'call' || type === 'check') {
        const pay = Math.min(H.maxBet - H.bets[s], H.stacks[s]);
        if (pay > 0) { H.bets[s] += pay; H.invested[s] += pay; H.stacks[s] -= pay; }
      } else {
        const pay = Math.min(Math.max(0, to - H.bets[s]), H.stacks[s]);
        H.bets[s] += pay; H.invested[s] += pay; H.stacks[s] -= pay;
        if (H.bets[s] - H.maxBet >= H.inc) H.inc = H.bets[s] - H.maxBet;
        H.maxBet = Math.max(H.maxBet, H.bets[s]);
      }
      if (H.stacks[s] === 0 && H.state[s] !== 'folded') H.state[s] = 'allin';
      H.actions.push({seat: s, player: e.player, street: e.street, type, to});
    } else if (e.event === 'hand_end') H = null;
  }
}

module.exports = {readEvents, walk, POS6};
