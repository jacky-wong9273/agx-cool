// Replay what-if: run H1-v5.1 and the 418d984 base on every reconstructed decision view and
// count where each H1-v5.1 increment fires. Our own jobs use our seat only; the top-10
// matches use every seat.
// Usage: node poker/sim/whatif.js <runscript> <base> --ours <events...> --top <events...>
'use strict';
const fs = require('fs');
const vm = require('vm');
const {readEvents, walk} = require('./views');

function load(p) {
  const ctx = vm.createContext({Math, JSON, Number, Array, Object, Set, Map, String, Error});
  vm.runInContext(fs.readFileSync(p, 'utf8') + '\n;this.__act = act;', ctx, {timeout: 2000});
  return v => ctx.__act(JSON.parse(JSON.stringify(v)));
}

function main() {
  const args = process.argv.slice(2);
  const hero = load(args[0]), base = load(args[1]);
  const groups = {ours: [], top: []};
  let cur = null;
  for (const a of args.slice(2)) {
    if (a === '--ours' || a === '--top') cur = a.slice(2);
    else if (cur) groups[cur].push(a);
  }
  const ourPlayer = JSON.parse(process.env.OUR_PLAYERS || '{}');
  for (const [name, files] of Object.entries(groups)) {
    const c = {matches: files.length, decisions: 0, sbSpots: 0, sbSteals: 0, cbets: 0, cbetBelowMin: 0,
      blockerFires: 0, blockerBaseFires: 0, blockerSizes: {}, differOther: 0, illegal: 0};
    for (const f of files) {
      const job = f.split('/').pop().slice(0, 8);
      const only = name === 'ours' ? ourPlayer[job] : undefined;
      if (name === 'ours' && only === undefined) continue;
      walk(readEvents(f), v => {
        if (only !== undefined && v.me.player !== only) return;
        c.decisions++;
        const h = hero(v), b = base(v);
        if (!v.legal.includes(h.type)) c.illegal++;
        const pre = v.street === 'preflop';
        const foldedTo = pre && v.me.position === 'SB' && v.actions.every(a => a.type === 'fold');
        if (foldedTo) {
          c.sbSpots++;
          if (h.type === 'raise' && b.type !== 'raise') c.sbSteals++;
        }
        if (v.street === 'flop' && v.toCall === 0) {
          const sized = h.type === 'raise' || h.type === 'bet';
          if (sized && b.type === 'check') {
            c.cbets++;
            if (Math.floor(v.pot / 3) + v.me.bet < v.minRaiseTo) c.cbetBelowMin++;
          }
        }
        if (pre && h.type === 'raise' && b.type === 'raise' && h.to !== b.to) {
          c.blockerFires++;
          c.blockerSizes[h.to] = (c.blockerSizes[h.to] || 0) + 1;
        }
        if (pre && b.type === 'raise' && v.toCall > 0 && b.to === v.minRaiseTo) c.blockerBaseFires++;
        const known = foldedTo || (v.street === 'flop' && v.toCall === 0) || (pre && h.type === 'raise' && b.type === 'raise');
        if (!known && JSON.stringify(h) !== JSON.stringify(b)) c.differOther++;
      });
    }
    console.log(JSON.stringify({group: name, ...c}));
  }
}

main();
