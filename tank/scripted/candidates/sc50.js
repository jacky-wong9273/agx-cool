// agx-cool tank sc50: early cooldown line-avoid inside Chebyshev 4. Offline dig candidate; not a MAIN or TEST tip.
// Bytes are sc1 (sha256 ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf) plus speech, P.earlyCdLineAvoid, floorC, and the avoid-set reroute.
// P.speech is "sc50". P.earlyCdLineAvoid is 1. Every other P value is the sc1 value.
// When earlyCdLineAvoid is on, floor(center) is computed once at the top of onIdle as floorC. The holdR const c and the blast-cell const c stay the sc1 lines.
// After the unchanged sc1 combat prefix, and only while shield is down, skillCd > 0, tick < 400, and cheb(cell, floorC) <= 4, passable cells within cheb 6 of floorC that are lined at range 8 are added to avoid, except me.cell.
// The call then falls through the sc1 tail. It does not aimOrWait-and-return, it does not goFor a leave, and it does not skip shootIfLined. noTrade stays the sc1 test.
// dodge stays 1. oneCast stays 1. turnAware stays 1. repairSteps stays 16. ammoSteps stays 999. skillOnThreat stays 1.
// repairFirstHp stays 1. ammoAt stays 1. repairHp stays 2. earlyNoTrade stays 21. holdR stays 6. coverWait stays 1. lineStep stays 1. lowRetreatHp stays 0.
// A banked leave, an early hold, and a naked no-fire are absent. This file does not stack dodge 0, repairSteps 8, ammoSteps 16, oneCast 0, turnAware 0, or an earlyNoTrade retune.
// No aimed line-exit helper. The count assignments queue nothing. The line-exit family stays open. closes_family is false.
// See docs/tank/DIG_sc50.md.
// sc: the official controller (tank/baselines/controller.js) with every threshold named in P.
// At the defaults below it issues the same commands as controller.js on every call
// (tank/scripted/tests checks this on recorded calls). The v5-v7 pieces are modules
// that default off. Tuning passes overrides as globalThis.__SC_PARAMS; a built tip
// has its values written between the P markers and passes none.
// @@P_BEGIN
const P = {
  loadout: "shield",
  speech: "sc50",
  threatLook: 14,
  threatR: 0.449,
  skillOnThreat: 1,
  skillHp: 1,
  skillRivalD: 9.421,
  oneCast: 1,
  dodge: 1,
  dodgeShielded: 1,
  fireRange: 8.353,
  fireCdMax: 2,
  fireAmmoMin: 1,
  skipGuarded: 0,
  skipShielded: 0,
  starSteps: 27,
  repairHp: 2,
  repairSteps: 16,
  ammoAt: 1,
  ammoSteps: 999,
  approachR: 0,
  approachCenterR: 4.44,
  approachHpMin: 2,
  holdR: 6,
  waitTicks: 2,
  stride: 1,
  skillLineR: 2,
  hitFloor: 0.581,
  earlyNoTrade: 21,
  starRace: 0,
  starRaceMargin: -1,
  repairFirstHp: 1,
  turnAware: 1,
  lineStep: 1,
  lowRetreatHp: 0,
  retreatR: 3.284,
  coverWait: 1,
  earlyCdLineAvoid: 1,
};
// @@P_END
if (typeof __SC_PARAMS === 'object' && __SC_PARAMS) Object.assign(P, __SC_PARAMS);
const LOADOUT = P.loadout;
let greeted = false;
// ---- shared helpers (plain JS; copy freely) ----
const DIRS4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
const DIRS8 = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];
const key = (x, y) => x + ',' + y;
function solid(game, x, y) { const t = game.tile(x, y); return t === 's' || t === 'b' || t === 'm'; }
// Direction 0..7 of a clear straight shot from cell a to cell b, or -1.
function shotDir(game, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  if ((!dx && !dy) || (dx && dy && Math.abs(dx) !== Math.abs(dy))) return -1;
  const sx = Math.sign(dx), sy = Math.sign(dy), n = Math.max(Math.abs(dx), Math.abs(dy));
  for (let i = 1; i <= n; i++) {
    const x = a[0] + sx * i, y = a[1] + sy * i;
    if (i < n && solid(game, x, y)) return -1;
    if (sx && sy && solid(game, x - sx, y) && solid(game, x, y - sy)) return -1;
  }
  return DIRS8.findIndex(d => d[0] === sx && d[1] === sy);
}
function rivalCells(rivals) { const s = new Set(); for (const r of rivals) s.add(key(r.cell[0], r.cell[1])); return s; }
// Breadth-first search over passable tiles; returns the first hull direction and the full path.
function bfs(game, start, isGoal, avoid, limit) {
  const q = [[start[0], start[1], -1, 0, -1, -1]], seen = new Set([key(start[0], start[1])]);
  for (let h = 0; h < q.length && h < (limit || 600); h++) {
    const [x, y, first, d] = q[h];
    if (d > 0 && isGoal(x, y)) {
      const dirs = [];
      for (let i = h; q[i][4] >= 0; i = q[i][4]) dirs.unshift(q[i][5]);
      return {dir: first, dist: d, cell: [x, y], dirs};
    }
    for (let k = 0; k < 4; k++) {
      const nx = x + DIRS4[k][0], ny = y + DIRS4[k][1], id = key(nx, ny);
      if (seen.has(id) || !game.passable(nx, ny) || (avoid && avoid.has(id))) continue;
      seen.add(id); q.push([nx, ny, first < 0 ? k : first, d + 1, h, k]);
    }
  }
  return null;
}
// Turn-aware Dijkstra (3 per cell, 1 per 90-degree turn) from the current hull heading.
const TA = {n: 0, dist: null, prev: null};
function dijkstra(game, start, isGoal, avoid, hull) {
  const size = game.size || 21, n = size * size * 4;
  if (TA.n !== n) { TA.n = n; TA.dist = new Int32Array(n); TA.prev = new Int32Array(n); }
  const dist = TA.dist.fill(1 << 29), prev = TA.prev.fill(-1), buckets = [];
  const s0 = ((start[1] * size + start[0]) << 2) | (hull & 3);
  dist[s0] = 0; buckets[0] = [s0];
  const push = (s, c, p) => { if (c < dist[s]) { dist[s] = c; prev[s] = p; (buckets[c] || (buckets[c] = [])).push(s); } };
  for (let c = 0; c < buckets.length; c++) {
    const list = buckets[c];
    if (!list) continue;
    for (let i = 0; i < list.length; i++) {
      const s = list[i];
      if (dist[s] !== c) continue;
      const h = s & 3, cell = s >> 2, x = cell % size, y = (cell - x) / size;
      if ((x !== start[0] || y !== start[1]) && isGoal(x, y)) {
        const dirs = [];
        for (let t = s; prev[t] >= 0; t = prev[t]) if ((prev[t] >> 2) !== (t >> 2)) dirs.unshift(t & 3);
        return {dir: dirs[0], dist: dirs.length, cell: [x, y], dirs};
      }
      push((s & ~3) | ((h + 1) & 3), c + 1, s);
      push((s & ~3) | ((h + 3) & 3), c + 1, s);
      const nx = x + DIRS4[h][0], ny = y + DIRS4[h][1];
      if (!game.passable(nx, ny) || (avoid && avoid.has(key(nx, ny)))) continue;
      push(((ny * size + nx) << 2) | h, c + 3, s);
    }
  }
  return null;
}
function route(me, game, start, isGoal, avoid, limit) {
  return P.turnAware ? dijkstra(game, start, isGoal, avoid, me.hull) : bfs(game, start, isGoal, avoid, limit);
}
// Queue a whole path, tracking the hull heading between turns.
function follow(me, dirs) {
  let h = me.hull;
  for (const d of dirs.slice(0, 5)) {
    while (h !== d) { if ((d - h + 4) % 4 === 3) { me.turn('left'); h = (h + 3) % 4; } else { me.turn('right'); h = (h + 1) % 4; } }
    me.go(1);
  }
}
function drive(me, dir, n) { me.face(dir); me.go(n || 1); }
function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); }
function cheb(a, b) { return Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1])); }
function guarded(r) { return !!(r.effects && r.effects.spawn_guard); }
function shielded(r) { return !!(r.effects && r.effects.shield); }
// An enemy shell whose path crosses my cell within the next P.threatLook half-steps.
function incoming(me, game) {
  for (const s of game.shells) {
    if (s.owner === me.seat) continue;
    const d = DIRS8[s.dir];
    for (let k = 0; k <= P.threatLook; k++) {
      const x = s.x + d[0] * k * 0.5, y = s.y + d[1] * k * 0.5;
      if (Math.abs(x - (me.cell[0] + 0.5)) < P.threatR && Math.abs(y - (me.cell[1] + 0.5)) < P.threatR) return s;
    }
  }
  return null;
}
function dodge(me, game, avoid) {
  const s = incoming(me, game);
  if (!s) return false;
  const d = DIRS8[s.dir];
  for (const k of [0, 1, 2, 3]) {
    if (DIRS4[k][0] * d[0] + DIRS4[k][1] * d[1] !== 0) continue;
    const nx = me.cell[0] + DIRS4[k][0], ny = me.cell[1] + DIRS4[k][1];
    if (game.passable(nx, ny) && !avoid.has(key(nx, ny))) { drive(me, k); return true; }
  }
  return false;
}
// v7's measured hit rate by line type, target motion and range (<=2, 3-4, 5-6, 7+ cells).
const HIT = {
  axis: {still: [0.61, 0.26, 0.10, 0.11], along: [0.57, 0.48, 0.22, 0.12], across: [0.31, 0.18, 0.05, 0.06]},
  diag: {still: [0.58, 0.37, 0.50, 0.35], along: [0.37, 0.35, 0.25, 0.18], across: [0.37, 0.35, 0.25, 0.18]},
};
const FIRE_FLOOR = [1, 0.30, 0.18, 0.10, 0];
function hitChance(r, d, range) {
  let mv = 'still';
  if (r.moving && Number.isInteger(r.hull) && r.hull >= 0 && r.hull <= 3) {
    const hv = DIRS4[r.hull], lv = DIRS8[d];
    mv = hv[0] * lv[1] - hv[1] * lv[0] === 0 ? 'along' : 'across';
  }
  const band = range <= 2 ? 0 : range <= 4 ? 1 : range <= 6 ? 2 : 3;
  return HIT[d % 2 ? 'diag' : 'axis'][mv][band];
}
function shootIfLined(me, game, rivals) {
  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return false;
  const floor = P.hitFloor > 0 ? P.hitFloor * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;
  let best = null;
  for (const r of rivals) {
    const d = shotDir(game, me.cell, r.cell);
    if (d < 0) continue;
    if (floor > 0 && hitChance(r, d, cheb(me.cell, r.cell)) < floor) continue;
    if (!best || dist(me.cell, r.cell) < best.range) best = {dir: d, range: dist(me.cell, r.cell), r};
  }
  if (!best) return false;
  if (me.turret !== best.dir) me.aim(best.dir);
  me.fire();
  return best;
}
function nearest(me, list) {
  let best = null;
  for (const o of list) { const c = o.cell || [Math.floor(o.x), Math.floor(o.y)]; const d = dist(me.cell, c); if (!best || d < best.d) best = {o, c, d}; }
  return best;
}
// Cells covered by a live bomb's cross blast (conservative: ignores walls).
function blastCells(game) {
  const s = new Set();
  for (const b of game.bombs) {
    const bx = Math.floor(b.x), by = Math.floor(b.y);
    s.add(key(bx, by));
    for (const d of DIRS4) for (let k = 1; k <= 2; k++) s.add(key(bx + d[0] * k, by + d[1] * k));
  }
  return s;
}
function escapeBombs(me, game, avoid) {
  const danger = blastCells(game);
  if (!danger.has(key(me.cell[0], me.cell[1]))) return false;
  const r = bfs(game, me.cell, (x, y) => !danger.has(key(x, y)), avoid, 200);
  if (r) { follow(me, r.dirs); return true; }
  return false;
}
function step(me, r) {
  if (P.stride > 1) follow(me, r.dirs.slice(0, P.stride)); else drive(me, r.dir);
}
function goFor(me, game, avoid, isGoal, limit, maxDist) {
  const r = route(me, game, me.cell, isGoal, avoid, limit);
  if (!r || (maxDist !== undefined && r.dist > maxDist)) return false;
  step(me, r);
  return true;
}
function pickup(game, kind) { return game.pickups.filter(p => p.kind === kind); }
function atCell(c) { return (x, y) => x === c[0] && y === c[1]; }
function cellOf(o) { return [Math.floor(o.x), Math.floor(o.y)]; }
function lined(game, rivals, x, y, range) {
  return rivals.some(r => (range === undefined || cheb(r.cell, [x, y]) <= range) && shotDir(game, r.cell, [x, y]) >= 0);
}
function takeKit(me, game, avoid) {
  const kit = nearest(me, pickup(game, 'repair').map(p => ({cell: cellOf(p)})));
  return !!kit && goFor(me, game, avoid, atCell(kit.c), undefined, P.repairSteps);
}
function aimOrWait(me, game, t) {
  const guard = t ? shotDir(game, me.cell, t.c) : -1;
  const look = t ? game.dirTo(me.cell[0], me.cell[1], t.c[0], t.c[1]) : (me.turret + 2) % 8;
  if (me.turret !== (guard >= 0 ? guard : look)) { me.aim(guard >= 0 ? guard : look); return; }
  me.wait(P.waitTicks);
}
// ---- end helpers ----

// Dry read of the sc1 tail against the avoid set from before this gate. It does not step, drive, go, turn, aim, or wait.
// The count assignments below use it and queue nothing.
function __sc50DryRoute(me, game, isGoal, avoid, limit) {
  return P.turnAware ? dijkstra(game, me.cell, isGoal, avoid, me.hull) : bfs(game, me.cell, isGoal, avoid, limit);
}
function __sc50DryKit(me, game, avoid) {
  const kit = nearest(me, pickup(game, 'repair').map(p => ({cell: cellOf(p)})));
  if (!kit) return null;
  const r = __sc50DryRoute(me, game, (x, y) => x === kit.c[0] && y === kit.c[1], avoid);
  if (!r || r.dist > P.repairSteps) return null;
  return r;
}
function __sc50Sc1Move(me, game, rivals, avoid, t, shieldUp, floorC) {
  if (P.repairFirstHp > 0 && me.hp <= P.repairFirstHp) {
    const r = __sc50DryKit(me, game, avoid);
    if (r) return r;
  }
  const star = pickup(game, 'star')[0];
  if (star) {
    const sc = cellOf(star);
    const r = __sc50DryRoute(me, game, (x, y) => x === sc[0] && y === sc[1], avoid);
    let ok = !!r && r.dist <= P.starSteps;
    if (ok && P.starRace) ok = !rivals.some(rv => cheb(rv.cell, sc) + P.starRaceMargin < r.dist);
    if (ok) return r;
  }
  if (P.lineStep > 0 && !shieldUp) {
    const liners = rivals.filter(rv => cheb(rv.cell, me.cell) <= P.lineStep && shotDir(game, rv.cell, me.cell) >= 0);
    if (liners.length) {
      for (const k of [me.hull, (me.hull + 1) & 3, (me.hull + 3) & 3]) {
        const nx = me.cell[0] + DIRS4[k][0], ny = me.cell[1] + DIRS4[k][1];
        if (!game.passable(nx, ny) || avoid.has(key(nx, ny)) || liners.some(rv => shotDir(game, rv.cell, [nx, ny]) >= 0)) continue;
        return {dir: k, dist: 1, dirs: [k], cell: [nx, ny]};
      }
    }
  }
  if (me.hp <= P.repairHp) {
    const r = __sc50DryKit(me, game, avoid);
    if (r) return r;
  }
  if (me.ammo <= P.ammoAt) {
    const box = nearest(me, pickup(game, 'ammo').map(p => ({cell: cellOf(p)})));
    if (box) {
      const r = __sc50DryRoute(me, game, (x, y) => x === box.c[0] && y === box.c[1], avoid);
      if (r && r.dist <= P.ammoSteps) return r;
    }
  }
  if (t && t.d <= P.approachR && me.hp >= P.approachHpMin) {
    const goal = (x, y) => shotDir(game, [x, y], t.c) >= 0 && dist([x, y], game.center.map(Math.floor)) <= P.approachCenterR;
    const r = __sc50DryRoute(me, game, goal, avoid, 300);
    if (r) return r;
  }
  if (dist(me.cell, floorC) > P.holdR) {
    const r = __sc50DryRoute(me, game, (x, y) => dist([x, y], floorC) <= P.holdR, avoid);
    if (r) return r;
  } else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {
    const goal = (x, y) => dist([x, y], floorC) <= P.holdR && !lined(game, rivals, x, y);
    const r = __sc50DryRoute(me, game, goal, avoid, 200);
    if (r) return r;
  }
  return null;
}
function __sc50Hits(route, added, me) {
  if (!route || !route.dirs || !added) return false;
  let x = me.cell[0], y = me.cell[1];
  for (const d of route.dirs) {
    x += DIRS4[d][0];
    y += DIRS4[d][1];
    if (added.has(key(x, y))) return true;
  }
  return false;
}
function __sc50NoteMove(dir) {
  if (globalThis.__sc50Counted) return;
  globalThis.__sc50Counted = 1; // count only; queues nothing
  globalThis.__sc50Moved = 1;
  const sc1 = globalThis.__sc50Sc1;
  if (!sc1 || sc1.dir !== dir) globalThis.__sc50Reroute = (globalThis.__sc50Reroute || 0) + 1; // count only; the tail already queued this go or turn
}
function __sc50Install() {
  if (globalThis.__sc50Wrapped) return;
  const __step = step, __drive = drive, __goFor = goFor, __aim = aimOrWait;
  step = function (me, r) {
    if (globalThis.__sc50Live) __sc50NoteMove(r.dir);
    globalThis.__sc50FromStep = 1;
    const out = __step(me, r);
    globalThis.__sc50FromStep = 0;
    return out;
  };
  drive = function (me, dir, n) {
    if (globalThis.__sc50Live && !globalThis.__sc50FromStep) __sc50NoteMove(dir);
    return __drive(me, dir, n);
  };
  goFor = function (me, game, avoid, isGoal, limit, maxDist) {
    const ok = __goFor(me, game, avoid, isGoal, limit, maxDist);
    if (globalThis.__sc50InGate && ok) globalThis.__sc50Leave = (globalThis.__sc50Leave || 0) + 1; // count only; a leave branch would already have queued the step
    return ok;
  };
  aimOrWait = function (me, game, t) {
    if (globalThis.__sc50InGate) globalThis.__sc50Hold = (globalThis.__sc50Hold || 0) + 1; // count only; an early aimOrWait would already have queued
    else if (globalThis.__sc50Live && !globalThis.__sc50Moved) {
      const sc1 = globalThis.__sc50Sc1;
      if (sc1 && __sc50Hits(sc1, globalThis.__sc50Added, me)) globalThis.__sc50DeadEnd = (globalThis.__sc50DeadEnd || 0) + 1; // count only; aimOrWait below queues the aim or the wait
    }
    return __aim(me, game, t);
  };
  globalThis.__sc50Wrapped = 1;
}
function __sc50Enter(me, rivals, game, avoid, t, shieldUp, floorC) {
  globalThis.__sc50Predicate = (globalThis.__sc50Predicate || 0) + 1; // count only; queues nothing
  __sc50Install();
  globalThis.__sc50InGate = 1;
  const base = new Set(avoid);
  const added = new Set();
  for (let y = floorC[1] - 6; y <= floorC[1] + 6; y++) {
    for (let x = floorC[0] - 6; x <= floorC[0] + 6; x++) {
      if (cheb([x, y], floorC) > 6) continue;
      if (x === me.cell[0] && y === me.cell[1]) continue;
      if (!game.passable(x, y)) continue;
      if (!lined(game, rivals, x, y, 8)) continue;
      const id = key(x, y);
      if (avoid.has(id)) continue;
      avoid.add(id);
      added.add(id);
    }
  }
  globalThis.__sc50InGate = 0; // count only; queues nothing
  globalThis.__sc50Added = added;
  globalThis.__sc50Sc1 = __sc50Sc1Move(me, game, rivals, base, t, shieldUp, floorC);
  globalThis.__sc50Moved = 0;
  globalThis.__sc50Counted = 0;
  globalThis.__sc50Live = 1;
}

function onIdle(me, rivals, game) {
  if (!greeted) { greeted = true; me.speak(P.speech); }
  const floorC = [Math.floor(game.center[0]), Math.floor(game.center[1])];
  globalThis.__sc50Live = 0; // count only; queues nothing
  globalThis.__sc50InGate = 0;
  globalThis.__sc50Moved = 0;
  globalThis.__sc50Counted = 0;
  const avoid = rivalCells(rivals);
  const shieldUp = !!(me.effects && me.effects.shield);
  let cast = false;
  const castSkill = () => { if (!(P.oneCast && cast)) me.useSkill(); cast = true; };
  const threat = incoming(me, game);
  if (P.skillOnThreat && threat && me.skillCd === 0) castSkill();
  if (escapeBombs(me, game, avoid)) return;
  for (const c of blastCells(game)) avoid.add(c); // never path through a live blast cross
  if (P.dodge && (P.dodgeShielded || !shieldUp) && dodge(me, game, avoid)) return;
  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;
  const targets = rivals.filter(r => dist(me.cell, r.cell) <= P.fireRange
    && !(P.skipGuarded && guarded(r)) && !(P.skipShielded && shielded(r)));
  if (!noTrade && shootIfLined(me, game, targets)) return;
  const t = nearest(me, rivals);
  if (P.skillHp > 0 && rivals.length && me.hp <= P.skillHp && me.skillCd === 0 && t.d <= P.skillRivalD) castSkill();
  if (P.skillLineR > 0 && me.skillCd === 0 && !shieldUp && lined(game, rivals, me.cell[0], me.cell[1], P.skillLineR)) castSkill();
  if (P.lowRetreatHp > 0 && me.hp <= P.lowRetreatHp && !shieldUp && me.skillCd > 0 && t && t.d <= P.retreatR) {
    if (takeKit(me, game, avoid)) return;
    const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];
    const safe = (x, y) => cheb([x, y], c) > 3 && !lined(game, rivals, x, y, 8);
    if (safe(me.cell[0], me.cell[1])) { aimOrWait(me, game, t); return; }
    if (goFor(me, game, avoid, safe, 300)) return;
  }
  if (P.earlyCdLineAvoid && !shieldUp && me.skillCd > 0 && game.tick < 400 && cheb(me.cell, floorC) <= 4) {
    __sc50Enter(me, rivals, game, avoid, t, shieldUp, floorC);
  }
  if (P.repairFirstHp > 0 && me.hp <= P.repairFirstHp && takeKit(me, game, avoid)) return;
  const star = pickup(game, 'star')[0];
  if (star) {
    const sc = cellOf(star);
    const r = route(me, game, me.cell, atCell(sc), avoid);
    let ok = !!r && r.dist <= P.starSteps;
    if (ok && P.starRace) ok = !rivals.some(rv => cheb(rv.cell, sc) + P.starRaceMargin < r.dist);
    if (ok) { step(me, r); return; }
  }
  if (P.lineStep > 0 && !shieldUp) {
    const liners = rivals.filter(r => cheb(r.cell, me.cell) <= P.lineStep && shotDir(game, r.cell, me.cell) >= 0);
    if (liners.length) {
      for (const k of [me.hull, (me.hull + 1) & 3, (me.hull + 3) & 3]) {
        const nx = me.cell[0] + DIRS4[k][0], ny = me.cell[1] + DIRS4[k][1];
        if (!game.passable(nx, ny) || avoid.has(key(nx, ny)) || liners.some(r => shotDir(game, r.cell, [nx, ny]) >= 0)) continue;
        drive(me, k);
        return;
      }
    }
  }
  if (me.hp <= P.repairHp && takeKit(me, game, avoid)) return;
  if (me.ammo <= P.ammoAt) {
    const box = nearest(me, pickup(game, 'ammo').map(p => ({cell: cellOf(p)})));
    if (box && goFor(me, game, avoid, atCell(box.c), undefined, P.ammoSteps)) return;
  }
  if (t && t.d <= P.approachR && me.hp >= P.approachHpMin && goFor(me, game, avoid, (x, y) => shotDir(game, [x, y], t.c) >= 0 && dist([x, y], game.center.map(Math.floor)) <= P.approachCenterR, 300)) return;
  const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];
  if (dist(me.cell, c) > P.holdR) { if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR)) return; }
  else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {
    if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR && !lined(game, rivals, x, y), 200)) return;
  }
  aimOrWait(me, game, t);
}

// ==== Official tank driving kit (copy at the start or end of a strategy) ====
// The platform calls the standard act(o) entry and receives {commands, speech, loadout?}.
// This adapter exposes onIdle(me, rivals, game) and calls it when the queue is empty.
// me.go()/turn()/aim()/fire()... queue commands for this response; the kit caches the map between terrain updates.
// Remove this block if you prefer to handle the raw observation and write act(o) yourself.
const TankKit = (() => {
  const HEADINGS = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];
  const QUEUE = 16;
  let map = null;
  function dirTo(fx, fy, tx, ty) {
    const dx = tx - fx, dy = ty - fy;
    if (dx === 0 && dy === 0) return null;
    let a = Math.atan2(dx, -dy);
    if (a < 0) a += 2 * Math.PI;
    return Math.round(a / (Math.PI / 4)) % 8;
  }
  function tile(x, y) {
    return (map && y >= 0 && y < map.length && x >= 0 && x < map[y].length) ? map[y][x] : 's';
  }
  function times(n, name) {
    n = n === undefined ? 1 : n;
    if (!Number.isInteger(n) || n < 1 || n > QUEUE) throw new Error(name + '(n): n = 1..16');
    return n;
  }
  function step(o, onIdle) {
    if (typeof onIdle !== 'function') throw new Error('onIdle(me, rivals, game) required');
    if (o.map) map = o.map;
    const commands = [], speech = [];
    const push = (type, extra) => {
      if (commands.length >= QUEUE) throw new Error('queue full (16)');
      commands.push(Object.assign({type}, extra || {}));
    };
    const m = o.me;
    const me = Object.assign({}, m, {
      events: (o.events || []).map(e => ({type: e[0], a: e[1], b: e[2]})),
      go(n) { n = times(n, 'go'); for (let i = 0; i < n; i++) push('go'); },
      turn(side) {
        if (side !== 'left' && side !== 'right') throw new Error("turn('left' | 'right')");
        push('turn', {side});
      },
      face(dir) {
        if (!Number.isInteger(dir) || dir < 0 || dir > 3) throw new Error('face(0..3)');
        let h = m.hull;
        while (h !== dir) {
          if ((dir - h + 4) % 4 === 3) { push('turn', {side: 'left'}); h = (h + 3) % 4; }
          else { push('turn', {side: 'right'}); h = (h + 1) % 4; }
        }
      },
      aim(dir) {
        if (!Number.isInteger(dir) || dir < 0 || dir > 7) throw new Error('aim(0..7)');
        push('aim', {dir});
      },
      aimAt(x, y) { const d = dirTo(m.x, m.y, x, y); if (d !== null) push('aim', {dir: d}); return d; },
      fire() { push('fire'); },
      useSkill() { push('skill'); },
      bomb() { push('bomb'); },
      wait(n) { n = times(n, 'wait'); for (let i = 0; i < n; i++) push('wait'); },
      speak(text) { if (!speech.length) speech.push(String(text).trim().slice(0, 40)); },
    });
    const rivals = (o.rivals || []).map(r => Object.assign({}, r));
    const game = {
      tick: o.tick, size: o.size, center: o.center, map, tile, dirTo, headings: HEADINGS,
      passable(x, y) { const t = tile(x, y); return t === '.' || t === 'g'; },
      pickups: (o.pickups || []).map(p => ({kind: p[0], x: p[1], y: p[2]})),
      shells: (o.shells || []).map(s => ({x: s[0], y: s[1], dir: s[2], owner: s[3]})),
      bombs: (o.bombs || []).map(b => ({x: b[0], y: b[1], fuse: b[2], owner: b[3]})),
      scoreboard: (o.board || []).map(b => ({seat: b[0], score: b[1], lives: b[2], alive: !!b[3]})),
    };
    onIdle(me, rivals, game);
    const out = {commands, speech};
    if (o.first) out.loadout = typeof LOADOUT === 'string' ? LOADOUT.slice(0, 16) : 'shield';
    return out;
  }
  return {step, dirTo, tile};
})();
function act(o) { return TankKit.step(o, typeof onIdle === 'function' ? onIdle : null); }
// ==== End of official tank driving kit ====
