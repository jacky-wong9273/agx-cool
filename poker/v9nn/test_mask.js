/* All-in stays selectable when canRaise is false. Passive fallback consults legal. */
const {masked_, passive_} = require('./export/smoke_net0.js');

function assert(cond, msg) {
  if (!cond) {
    console.error(msg);
    process.exit(1);
  }
}

const jam = {
  legal: ['fold', 'call', 'allin'],
  canRaise: false,
  toCall: 9900,
  pot: 10150,
  minRaiseTo: 10000,
  maxRaiseTo: 10000,
  me: {bet: 100, stack: 9900},
};
const jamMask = masked_(jam);
assert(jamMask[5] === true, 'cover jam must allow allin');
assert(jamMask[2] === false && jamMask[3] === false && jamMask[4] === false, 'canRaise false has no sized raise');
assert(passive_(jam).type === 'fold', 'fold before call before allin');

const chipsOnly = {
  legal: ['fold', 'call'],
  canRaise: false,
  toCall: 4000,
  pot: 8000,
  minRaiseTo: 12000,
  maxRaiseTo: 10000,
  me: {bet: 6000, stack: 4000},
};
assert(masked_(chipsOnly)[5] === true, 'chips remaining allow allin even if the string was omitted');

const open = {
  legal: ['fold', 'call', 'raise', 'allin'],
  canRaise: true,
  toCall: 100,
  pot: 150,
  minRaiseTo: 200,
  maxRaiseTo: 10000,
  me: {bet: 0, stack: 10000},
};
const openMask = masked_(open);
assert(openMask[5] === true, 'open can all-in');
assert(openMask[2] === 225 && openMask[3] === 350 && openMask[4] === 600, 'sized raises stay on canRaise');

assert(passive_({legal: ['check', 'raise', 'allin'], toCall: 0}).type === 'check', 'free check');
assert(passive_({legal: ['call', 'allin'], toCall: 100}).type === 'call', 'call before allin');
assert(passive_({legal: ['allin'], toCall: 5000, me: {stack: 5000}}).type === 'allin', 'allin is a passive legal action');

console.log('mask ok: allin without canRaise, passive consults legal');
