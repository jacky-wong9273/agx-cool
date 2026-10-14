// Tank smoke: AD hard checks from the PLAN_v6 review, still the v7 bar.
// Usage: node tank/sim/smoke.js [runscript] [training.jsonl ...]
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const {validateResponse} = require('./validate');
const {Engine} = require('./engine');

const scriptPath = process.argv[2] || path.join(__dirname, '..', 'runscript.js');
const src = fs.readFileSync(scriptPath, 'utf8');
const traces = process.argv.slice(3);
let failed = 0;

function check(ok, label, detail) {
  console.log((ok ? 'PASS ' : 'FAIL ') + label + (detail !== undefined ? ' — ' + detail : ''));
  if (!ok) failed++;
}

function context() {
  const ctx = vm.createContext({Math, JSON, Number, Array, Object, Set, Map, String, Error, Int32Array, Int16Array, console: {log() {}}});
  vm.runInContext(src + '\n;this.__act = act;', ctx, {timeout: 2000});
  return ctx;
}
const peek = (ctx, expr) => vm.runInContext(expr, ctx);

const MAP = JSON.parse(fs.readFileSync(path.join(__dirname, 'maps.json'), 'utf8'))[0].tiles;

function obs(tick, extra) {
  return Object.assign({
    tick, first: false, size: 21, center: [10.5, 10.5],
    me: {seat: 0, x: 2.5, y: 2.5, cell: [2, 2], moving: false, hull: 2, turret: 4, hp: 3, ammo: 4, fireCd: 0, reload: 0,
      skill: 'shield', skillCd: 0, effects: {}, shieldHp: 0, pierce: false, bombCd: 0, bombActive: false, lives: 3,
      score: 6, kills: 0, deaths: 0, stars: 0},
    rivals: [], board: [[0, 6, 3, 1], [1, 6, 3, 1], [2, 6, 3, 1], [3, 6, 3, 1]], shells: [], pickups: [], bombs: [], events: [],
  }, extra || {});
}

function callAll(ctx, list, times) {
  for (const o of list) {
    const t0 = process.hrtime.bigint();
    const out = ctx.__act(JSON.parse(JSON.stringify(o)));
    if (times) times.push(Number(process.hrtime.bigint() - t0) / 1e6);
    const err = validateResponse(out, o.first);
    if (err) return err;
  }
  return null;
}

// 1. Source size.
check(Buffer.byteLength(src) < 40 * 1024, 'source < 40 KB', Buffer.byteLength(src) + ' bytes');

// 2. Recorded observations: valid shape, zero swallowed exceptions, per-call CPU.
{
  let n = 0, bad = 0, thrown = 0, caught = 0, fires = 0;
  const times = [];
  for (const f of traces) {
    const ctx = context();
    const rows = fs.readFileSync(f, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)).filter(r => r.observation);
    rows.forEach((r, i) => {
      const o = r.observation;
      const t0 = process.hrtime.bigint();
      let out;
      try { out = ctx.__act(JSON.parse(JSON.stringify(o))); } catch (e) { thrown++; return; }
      if (i > 0) times.push(Number(process.hrtime.bigint() - t0) / 1e6);
      n++;
      if (validateResponse(out, o.first)) bad++;
      if (out.commands.some(c => c.type === 'fire')) fires++;
    });
    caught += peek(ctx, 'caught');
  }
  times.sort((a, b) => a - b);
  const q = p => (times.length ? times[Math.min(times.length - 1, Math.floor(p * times.length))] : 0).toFixed(3);
  check(n > 0, 'recorded observations replayed', n + ' calls from ' + traces.length + ' traces');
  check(bad === 0 && thrown === 0, 'every response is valid and nothing throws', `invalid ${bad}, thrown ${thrown}`);
  check(caught === 0, 'zero exceptions swallowed inside onIdle', 'caught ' + caught);
  check(fires > 0, 'fire commands present', fires + ' decisions with fire');
  check(Number(q(0.99)) < 2, 'per-call CPU p99 < 2 ms', `p50 ${q(0.5)} ms, p99 ${q(0.99)} ms, max ${q(1)} ms`);
}

// 3. State persists within a match: a boost tag set at tick t still holds at t + 200.
{
  const ctx = context();
  const seq = [obs(1, {first: true, map: MAP, me: Object.assign(obs(1).me, {skill: null})})];
  const t = 40;
  seq.push(obs(t, {rivals: [{seat: 1, x: 6.5, y: 2.5, cell: [6, 2], moving: true, hull: 3, turret: 6, hp: 3, effects: {boost: 30}}]}));
  for (let k = t + 2; k <= t + 200; k += 2) seq.push(obs(k));
  const err = callAll(ctx, seq);
  check(!err, 'tag sequence responses valid', err || 'ok');
  check(peek(ctx, 'S && S.hunters[1]') === t, 'boost tag set at tick t still holds at t + 200', 'tag tick ' + peek(ctx, 'S && S.hunters[1]'));
  ctx.__act(obs(t + 202, {first: true, map: MAP}));
  check(peek(ctx, 'S && S.hunters[1]') === undefined, 'o.first resets per-match state');
  ctx.__act(obs(500));
  ctx.__act(obs(510, {rivals: [{seat: 2, x: 6.5, y: 2.5, cell: [6, 2], moving: false, hull: 0, turret: 0, hp: 3, effects: {boost: 5}}]}));
  ctx.__act(obs(100));
  check(peek(ctx, 'S && S.hunters[2]') === undefined, 'tick going backwards resets per-match state');
  // Speed rule: 6 cells in 12 ticks is 0.5 cells/tick (boost); 4 cells in 12 ticks is 1/3 (not).
  const c2 = context();
  callAll(c2, [obs(1, {first: true, map: MAP}),
    obs(20, {rivals: [{seat: 3, x: 4.5, y: 6.5, cell: [4, 6], moving: true, hull: 1, turret: 2, hp: 3, effects: {}}]}),
    obs(32, {rivals: [{seat: 3, x: 10.5, y: 6.5, cell: [10, 6], moving: true, hull: 1, turret: 2, hp: 3, effects: {}}]}),
    obs(34, {rivals: [{seat: 1, x: 4.5, y: 8.5, cell: [4, 8], moving: true, hull: 1, turret: 2, hp: 3, effects: {}}]}),
    obs(46, {rivals: [{seat: 1, x: 8.5, y: 8.5, cell: [8, 8], moving: true, hull: 1, turret: 2, hp: 3, effects: {}}]})]);
  check(peek(c2, 'S.hunters[3]') === 32 && peek(c2, 'S.hunters[1]') === undefined, 'speed tag: 0.50 cells/tick tags, 0.33 does not');
}

// 4. Missing assumed fields are skipped, not thrown.
{
  const ctx = context();
  const weird = [
    obs(1, {first: true, map: MAP}),
    obs(3, {board: [[0, 6], [1, 6]], rivals: [{seat: 1, x: 5.5, y: 2.5, cell: [5, 2], moving: false, hull: 3, turret: 6, hp: 2, effects: {}}]}),
    obs(5, {board: undefined, rivals: [{seat: 1, x: 6.5, y: 2.5, cell: [6, 2], moving: true, hull: 1, turret: 6, hp: 2}]}),
    obs(7, {shells: [[4.5, 2.5, null, 1], [3.5, 2.5, 6], ['x', 'y', 6, 1]]}),
    obs(9, {bombs: [[null, null, 10, 1]], pickups: [['star'], ['ammo', 'a', 3]]}),
    obs(11, {rivals: [{seat: 1}], me: Object.assign(obs(11).me, {hp: undefined, ammo: undefined, effects: undefined})}),
  ];
  const err = callAll(ctx, weird);
  check(!err, 'missing-field observations give valid responses', err || 'ok');
  check(peek(ctx, 'caught') === 0, 'missing fields skipped without exceptions', 'caught ' + peek(ctx, 'caught'));
}

// 5. Mirror: v6 against three copies of v6 (isolated contexts) on 8 real maps.
{
  const maps = JSON.parse(fs.readFileSync(path.join(__dirname, 'maps.json'), 'utf8'));
  let faults = 0, idle = 0, fires = Infinity, stars = 0, errors = [];
  for (let m = 0; m < 8; m++) {
    const bots = [0, 1, 2, 3].map(i => ({name: 'v6-' + i, src}));
    const res = new Engine({map: maps[m].tiles, seed: 500 + m, bots, spawnRot: m % 4}).run();
    for (const r of res) {
      faults += r.faults; idle = Math.max(idle, r.idle); fires = Math.min(fires, r.fires); stars += r.stars;
      if (r.error) errors.push(r.error);
    }
  }
  check(faults === 0 && !errors.length, 'mirror x4: zero faults', `faults ${faults}`);
  check(idle < 50, 'mirror x4: no idle span >= 50 ticks', 'longest ' + idle);
  check(fires > 0, 'mirror x4: every seat fires', 'min fire decisions ' + fires);
  check(stars > 0, 'mirror x4: stars collected', stars + ' stars in 8 matches');
}

console.log(failed ? `SMOKE FAILED (${failed})` : 'SMOKE PASSED');
process.exit(failed ? 1 : 0);
