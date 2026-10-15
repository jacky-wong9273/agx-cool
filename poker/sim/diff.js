// Replay recorded observations through a hero and a base runscript and count where they differ.
// Usage: node poker/sim/diff.js <runscript> <base runscript> <training.jsonl ...>
'use strict';
const fs = require('fs');
const vm = require('vm');

function load(p) {
  const ctx = vm.createContext({Math, JSON, Number, Array, Object, Set, Map, String, Error});
  vm.runInContext(fs.readFileSync(p, 'utf8') + '\n;this.__act = act;', ctx, {timeout: 2000});
  return v => ctx.__act(JSON.parse(JSON.stringify(v)));
}

function legalErr(v, out) {
  if (!out || typeof out.type !== 'string') return 'no type';
  if ((v.legal || []).length && !v.legal.includes(out.type)) return 'illegal ' + out.type;
  const sized = out.type === 'bet' || out.type === 'raise';
  if (!sized && out.to !== undefined) return 'to on ' + out.type;
  if (sized && (!Number.isInteger(out.to) || out.to < v.minRaiseTo || out.to > v.maxRaiseTo)) return 'bad to';
  return null;
}

function opener(v) {
  const a = (v.actions || []).find(x => x && x.street === 'preflop' && (x.type === 'raise' || x.type === 'bet' || x.type === 'allin'));
  if (!a) return '-';
  const p = (v.players || []).find(q => q.player === a.player);
  return p ? p.position : '?';
}

const [heroPath, basePath, ...files] = process.argv.slice(2);
const hero = load(heroPath), base = load(basePath);
const c = {views: 0, illegal: 0, thrown: 0, differ: 0, kinds: {}, ms: []};
for (const f of files) {
  for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    let row;
    try { row = JSON.parse(line); } catch (e) { continue; }
    const v = row.observation;
    if (!v || !v.me) continue;
    c.views++;
    let h, b;
    const t0 = process.hrtime.bigint();
    try { h = hero(v); } catch (e) { c.thrown++; continue; }
    c.ms.push(Number(process.hrtime.bigint() - t0) / 1e6);
    b = base(v);
    if (legalErr(v, h)) c.illegal++;
    if (h.type === b.type && h.to === b.to) continue;
    c.differ++;
    const k = `${v.street} ${v.me.position} vs ${v.street === 'preflop' ? opener(v) : 'post'}: ${b.type}->${h.type}`;
    c.kinds[k] = (c.kinds[k] || 0) + 1;
  }
}
c.ms.sort((x, y) => x - y);
const p99 = c.ms.length ? c.ms[Math.floor(0.99 * (c.ms.length - 1))] : 0;
console.log(JSON.stringify({views: c.views, illegal: c.illegal, thrown: c.thrown, differ: c.differ, p99ms: +p99.toFixed(3), maxMs: +(c.ms[c.ms.length - 1] || 0).toFixed(3)}));
for (const [k, n] of Object.entries(c.kinds).sort((x, y) => y[1] - x[1])) console.log(String(n).padStart(6), k);
