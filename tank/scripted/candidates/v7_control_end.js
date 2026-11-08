// agx-cool tank TEST closing control block: MAIN v7 (sha256 f3cc65aa...) bytes below, unchanged.
// v7 on the v6 shield star-farm (agx version 6, 3c5a8fb, D1-D5). Same star loop, hit table,
// shield casts, and boost tag. v7 adds: repair out to 10 route steps that will not cross a
// rival's clear line within 3 (step off that line first); at 1 hp under a close or shield/boost
// threat, leave the center ring; no unshielded shot on ticks 0-120; ammo reserve 1; one speech
// tag per call (schema: a single string, 40 chars). Plan: docs/tank/PLAN_v7.md.
// LOADOUT is emitted by the official kit on o.first.
const LOADOUT = 'shield';

const BOOST_SPEED = 0.40;      // cells/tick; every non-boost tank moves at 1/3, boost at 1/2
const IDLE_LIMIT = 30;         // ticks on one cell (lives left) before a forced move
const EARLY_TICKS = 150;       // hunters cost extra in routes before this tick
const MAX_CMDS = 14;           // the kit throws at 16
const SHIELD_RANGE = 5;
const HUNTER_ABORT = 2;
const ROUTE_CAP = 240;         // route search horizon in ticks
const STEP_TICKS = 3;          // ticks to drive one cell straight; a "route step"
const REPAIR_STEPS = 10;       // was 8. hp<=2 repair radius when the path is not under a close line
const AMMO_STEPS = 6;
const AMMO_RESERVE = 1;        // was 2: restock only when empty; a full-hp target is legal at 1 shell
const LOW_LEAD = 6;            // 2 cells (6 ticks) before every visible rival
const COVER_RING = 5;          // low-hp cover search, Chebyshev from center
const WAIT_RING = 3;           // no-star waiting cell, and the ring a 1 hp hull leaves
const CLOSE_LINE = 4;          // rival within this range with a line triggers a sidestep (D2)
const CLOSE_PATH = 3;          // a repair route may not cross a cell this rival can shoot
const THREAT_SKILL = 5;        // shield or boost rival inside this range also clears the ring
const EARLY_TRADE = 120;       // ticks 0..120: do not fire unless the shield is already up
const DIRS4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
const DIRS8 = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];

// Measured hit rate by line type, target motion and range (22 replays, 3,069 shots).
// Columns: <=2, 3-4, 5-6, 7-8 cells. A tank only drives on axes, so a moving target is
// always "across" a diagonal line.
const HIT = {
  axis: {still: [0.61, 0.26, 0.10, 0.11], along: [0.57, 0.48, 0.22, 0.12], across: [0.31, 0.18, 0.05, 0.06]},
  diag: {still: [0.58, 0.37, 0.50, 0.35], along: [0.37, 0.35, 0.25, 0.18], across: [0.37, 0.35, 0.25, 0.18]},
};
// Minimum hit chance worth a shell, by rounds in the magazine. A full magazine wastes regen.
const FIRE_FLOOR = [1, 0.30, 0.18, 0.10, 0];

let S = null;       // per-match state; reset on o.first or when the tick goes backwards
let caught = 0;     // exceptions swallowed by onIdle (the smoke test fails on any)

const key = (x, y) => x * 32 + y;
const cheb = (a, b) => Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]));
const finite = v => typeof v === 'number' && Number.isFinite(v);

function newState(tick) {
  return {
    lastTick: tick, sites: null, stage: null, stageAlt: null, center: [10, 10],
    mapRef: null, seen: {}, hunters: {}, shields: {}, lastCell: null, lastMoveTick: tick, mark: '',
  };
}

function solidTile(t) { return t === 's' || t === 'b' || t === 'm'; }
function solidAt(game, x, y) { return solidTile(game.tile(x, y)); }
function passAt(game, x, y) { const t = game.tile(x, y); return t === '.' || t === 'g'; }
function cellOf(o) { return [Math.floor(o.x), Math.floor(o.y)]; }
function sameCell(a, b) { return !!a && !!b && a[0] === b[0] && a[1] === b[1]; }

// Line-of-fire walk from cell a to cell b on the cached map: direction 0..7, or -1.
// The offset must be axis-aligned or exactly diagonal and at most 8 cells. Every cell strictly
// between a and b must not be s, b or m. A diagonal step is blocked when both side cells are
// s, b or m. Grass, water and open ground never block a shell.
function lineDir(game, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  if ((!dx && !dy) || (dx && dy && Math.abs(dx) !== Math.abs(dy))) return -1;
  const sx = Math.sign(dx), sy = Math.sign(dy), n = Math.max(Math.abs(dx), Math.abs(dy));
  if (n > 8) return -1;
  let x = a[0], y = a[1];
  for (let i = 1; i <= n; i++) {
    if (sx && sy && solidAt(game, x + sx, y) && solidAt(game, x, y + sy)) return -1;
    x += sx;
    y += sy;
    if (i < n && solidAt(game, x, y)) return -1;
  }
  for (let d = 0; d < 8; d++) if (DIRS8[d][0] === sx && DIRS8[d][1] === sy) return d;
  return -1;
}

function livesOf(game, seat) {
  for (const b of game.scoreboard || []) if (b && b.seat === seat && Number.isInteger(b.lives)) return b.lives;
  return null;
}

function guarded(r) { return !!(r.effects && r.effects.spawn_guard); }
function shielded(r) { return !!(r.effects && r.effects.shield); }

// Boost hunters: effects.boost on any sighting, or > 0.40 cells/tick between two sightings
// 2-12 ticks apart in the same life. The tag is sticky for the match. Without a lives count
// on the scoreboard the speed rule is skipped (a respawn would look like a jump).
function trackRivals(rivals, game) {
  for (const r of rivals) {
    if (!Number.isInteger(r.seat)) continue;
    if (r.effects && r.effects.boost) S.hunters[r.seat] = game.tick;
    if (r.effects && r.effects.shield) S.shields[r.seat] = game.tick;
    const lv = livesOf(game, r.seat);
    const prev = S.seen[r.seat];
    if (prev && lv !== null && prev.lives === lv && !guarded(r) && !prev.guard) {
      const dt = game.tick - prev.tick;
      if (dt >= 2 && dt <= 12) {
        const v = (Math.abs(r.x - prev.x) + Math.abs(r.y - prev.y)) / dt;
        if (v > BOOST_SPEED && S.hunters[r.seat] === undefined) S.hunters[r.seat] = game.tick;
      }
    }
    S.seen[r.seat] = {x: r.x, y: r.y, tick: game.tick, lives: lv, guard: guarded(r)};
  }
}

function isHunter(r) { return S.hunters[r.seat] !== undefined; }
// Rival observations carry effects, not loadout. A shield rival is one we have seen shielded.
function isShieldTank(r) { return S.shields[r.seat] !== undefined || !!(r.effects && r.effects.shield); }
function shieldOrBoost(r) { return isHunter(r) || isShieldTank(r) || !!(r.effects && r.effects.boost); }

function blastCells(game) {
  const out = new Set();
  for (const b of game.bombs || []) {
    if (!b || !finite(b.x) || !finite(b.y)) continue;
    const bx = Math.floor(b.x), by = Math.floor(b.y);
    out.add(key(bx, by));
    for (const d of DIRS4) {
      for (let k = 1; k <= 2; k++) {
        const x = bx + d[0] * k, y = by + d[1] * k;
        if (solidAt(game, x, y)) break;
        out.add(key(x, y));
      }
    }
  }
  return out;
}

// Search buffers are reused across calls so routing does not churn the GC.
const RB = {n: 0, dist: null, prev: null, buckets: []};

// One turn-aware Dijkstra per call: 3 ticks per cell, 1 per 90-degree turn, over '.' and 'g'.
function routeField(game, start, hull, blocked, extra, cap) {
  const size = game.size || 21;
  if (RB.n !== size * size * 4) {
    RB.n = size * size * 4;
    RB.dist = new Int32Array(RB.n);
    RB.prev = new Int32Array(RB.n);
  }
  const dist = RB.dist.fill(1 << 29), prev = RB.prev.fill(-1);
  const idx = (x, y, h) => ((y * size + x) << 2) | h;
  const buckets = RB.buckets;
  for (let i = 0; i <= cap; i++) if (buckets[i]) buckets[i].length = 0;
  const push = (c, s) => { (buckets[c] || (buckets[c] = [])).push(s); };
  const s0 = idx(start[0], start[1], hull & 3);
  dist[s0] = 0;
  push(0, s0);
  for (let c = 0; c <= cap; c++) {
    const list = buckets[c];
    if (!list) continue;
    for (let li = 0; li < list.length; li++) {
      const s = list[li];
      if (dist[s] !== c) continue;
      const h = s & 3, cell = s >> 2, x = cell % size, y = (cell - x) / size;
      for (const turn of [1, 3]) {
        const ns = (s & ~3) | ((h + turn) & 3), nc = c + 1;
        if (nc < dist[ns]) { dist[ns] = nc; prev[ns] = s; push(nc, ns); }
      }
      const nx = x + DIRS4[h][0], ny = y + DIRS4[h][1];
      if (nx < 0 || ny < 0 || nx >= size || ny >= size || !passAt(game, nx, ny)) continue;
      const k = key(nx, ny);
      if (blocked && blocked.has(k)) continue;
      const ns = idx(nx, ny, h), nc = c + 3 + (extra ? (extra.get(k) || 0) : 0);
      if (nc < dist[ns]) { dist[ns] = nc; prev[ns] = s; push(nc, ns); }
    }
  }
  return {dist, prev, size, start};
}

// Cheapest route in the field to any cell other than the start that satisfies isGoal.
function pathTo(field, isGoal, maxCost) {
  const {dist, prev, size, start} = field;
  let best = -1, bestCost = maxCost === undefined ? (1 << 28) : maxCost + 1;
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      if ((x === start[0] && y === start[1]) || !isGoal(x, y)) continue;
      for (let h = 0; h < 4; h++) {
        const s = ((y * size + x) << 2) | h;
        if (dist[s] < bestCost) { bestCost = dist[s]; best = s; }
      }
    }
  }
  if (best < 0) return null;
  const steps = [];
  for (let t = best; prev[t] >= 0; t = prev[t]) {
    const p = prev[t];
    steps.push((p & 3) === (t & 3) ? 'go' : ((((t & 3) - (p & 3) + 4) & 3) === 1 ? 'right' : 'left'));
  }
  steps.reverse();
  const c = best >> 2;
  return {cost: bestCost, steps, cell: [c % size, (c - (c % size)) / size]};
}

// Reused dial for the turn-weighted site sums. One search per site, buffers kept across map updates.
const TS = {n: 0, dist: null, sum: null, buckets: []};

// Min turn-aware cost from each cell to a site: reverse of the route field (1 per 90° turn,
// 3 per cell). Stored as the sum over the five sites; unreachable sites add 300.
function travelSum(game, sites) {
  const size = game.size || 21;
  const nState = size * size * 4;
  if (TS.n !== nState) {
    TS.n = nState;
    TS.dist = new Int32Array(nState);
    TS.sum = new Int32Array(size * size);
    TS.buckets = [];
  }
  const dist = TS.dist, sum = TS.sum, buckets = TS.buckets;
  const INF = 1 << 20;
  sum.fill(0);
  for (const site of sites) {
    if (!passAt(game, site[0], site[1])) continue;
    dist.fill(INF);
    for (let i = 0; i <= ROUTE_CAP; i++) if (buckets[i]) buckets[i].length = 0;
    const push = (c, s) => { (buckets[c] || (buckets[c] = [])).push(s); };
    for (let h = 0; h < 4; h++) {
      const s = ((site[1] * size + site[0]) << 2) | h;
      dist[s] = 0;
      push(0, s);
    }
    for (let c = 0; c <= ROUTE_CAP; c++) {
      const list = buckets[c];
      if (!list) continue;
      for (let li = 0; li < list.length; li++) {
        const s = list[li];
        if (dist[s] !== c) continue;
        const h = s & 3, celli = s >> 2, x = celli % size, y = (celli - x) / size;
        const base = celli << 2;
        const s1 = base | ((h + 1) & 3);
        if (c + 1 < dist[s1]) { dist[s1] = c + 1; push(c + 1, s1); }
        const s3 = base | ((h + 3) & 3);
        if (c + 1 < dist[s3]) { dist[s3] = c + 1; push(c + 1, s3); }
        const px = x - DIRS4[h][0], py = y - DIRS4[h][1];
        if (px < 0 || py < 0 || px >= size || py >= size || !passAt(game, px, py)) continue;
        const ns = ((py * size + px) << 2) | h, nc = c + 3;
        if (nc <= ROUTE_CAP && nc < dist[ns]) { dist[ns] = nc; push(nc, ns); }
      }
    }
    for (let i = 0; i < size * size; i++) {
      const b = i << 2;
      let best = dist[b];
      if (dist[b | 1] < best) best = dist[b | 1];
      if (dist[b | 2] < best) best = dist[b | 2];
      if (dist[b | 3] < best) best = dist[b | 3];
      sum[i] += best >= INF ? 300 : best;
    }
  }
  return sum;
}

// Star sites are floored center plus the axial ring of 3. The waiting cell (D3) is chosen
// each call; this only caches the turn-weighted sums those cells are ranked by.
function buildSites(game) {
  const size = game.size || 21;
  const c = Array.isArray(game.center) && finite(game.center[0]) && finite(game.center[1])
    ? [Math.floor(game.center[0]), Math.floor(game.center[1])] : [Math.floor(size / 2), Math.floor(size / 2)];
  const sites = [[0, 0], [0, -3], [3, 0], [0, 3], [-3, 0]]
    .map(d => [c[0] + d[0], c[1] + d[1]])
    .filter(p => passAt(game, p[0], p[1]));
  S.sites = sites;
  S.center = c;
  S.siteSum = travelSum(game, sites.length ? sites : [c]);
  S.mapRef = game.map;
}

// Optimistic rival arrival: Chebyshev cells × 3 ticks (non-boost moving speed). No rivals → far.
function rivalEta(rivals, target) {
  let best = 1 << 29;
  for (const rv of rivals) best = Math.min(best, cheb(cellOf(rv), target) * STEP_TICKS);
  return best;
}

// D1: a visible rival has a clear line onto the star, or a clear line onto us from within 4.
function starHot(game, rivals, starCell, us) {
  for (const r of rivals) {
    if (guarded(r)) continue;
    const rc = cellOf(r);
    if (lineDir(game, rc, starCell) >= 0) return true;
    if (cheb(rc, us) <= CLOSE_LINE && lineDir(game, rc, us) >= 0) return true;
  }
  return false;
}

// D3: passable cells within Chebyshev 3 of center. Minimize open lines, then prefer grass,
// then the turn-weighted distance sum to the five star sites. Ties keep the cell we are on.
function chooseWait(game, rivals, here, avoidHere) {
  const c = S.center;
  const size = game.size || 21;
  let best = null;
  for (let y = c[1] - WAIT_RING; y <= c[1] + WAIT_RING; y++) {
    for (let x = c[0] - WAIT_RING; x <= c[0] + WAIT_RING; x++) {
      if (cheb([x, y], c) > WAIT_RING || !passAt(game, x, y)) continue;
      if (avoidHere && here && x === here[0] && y === here[1]) continue;
      let lines = 0;
      for (const r of rivals) {
        if (guarded(r)) continue;
        if (lineDir(game, cellOf(r), [x, y]) >= 0) lines++;
      }
      const grass = game.tile(x, y) === 'g' ? 0 : 1;
      const sum = S.siteSum ? S.siteSum[x + y * size] : 0;
      const cand = {p: [x, y], lines, grass, sum};
      if (!best || cand.lines < best.lines
        || (cand.lines === best.lines && cand.grass < best.grass)
        || (cand.lines === best.lines && cand.grass === best.grass && cand.sum < best.sum)
        || (cand.lines === best.lines && cand.grass === best.grass && cand.sum === best.sum
          && sameCell(cand.p, here) && !sameCell(best.p, here))) best = cand;
    }
  }
  return best ? best.p : null;
}

function Q(me) {
  let n = 0;
  return {
    n: () => n,
    room: k => n + (k || 1) <= MAX_CMDS,
    aim(d) { if (n < MAX_CMDS && Number.isInteger(d) && d >= 0 && d < 8) { me.aim(d); n++; } },
    fire() { if (n < MAX_CMDS) { me.fire(); n++; } },
    skill() { if (n < MAX_CMDS) { me.useSkill(); n++; } },
    turn(side) { if (n < MAX_CMDS && (side === 'left' || side === 'right')) { me.turn(side); n++; } },
    go() { if (n < MAX_CMDS) { me.go(1); n++; } },
    wait(k) { const m = Math.min(Math.max(1, k | 0), MAX_CMDS - n); if (m >= 1) { me.wait(m); n += m; } },
  };
}

// Queue the first `cells` moves of a route; returns the number of cells queued.
function queueSteps(q, steps, cells) {
  let moved = 0;
  for (const st of steps) {
    if (moved >= cells || !q.room(1)) break;
    if (st === 'go') { q.go(); moved++; }
    else q.turn(st);
  }
  return moved;
}

function faceAndGo(q, hull, h) {
  const d = (h - hull + 4) & 3;
  if (d === 1) q.turn('right');
  else if (d === 3) q.turn('left');
  else if (d === 2) { q.turn('right'); q.turn('right'); }
  q.go();
}

// First visible enemy shell whose path crosses our cell within 4 cells. Shells without a
// finite position or a valid direction are skipped.
function incomingShell(me, game, cell) {
  let best = null;
  for (const s of game.shells || []) {
    if (!s || s.owner === me.seat || !Number.isInteger(s.dir) || s.dir < 0 || s.dir > 7) continue;
    if (!finite(s.x) || !finite(s.y)) continue;
    const h = DIRS8[s.dir];
    for (let k = 0; k <= 8; k++) {
      const x = s.x + h[0] * k * 0.5, y = s.y + h[1] * k * 0.5;
      if (Math.abs(x - (cell[0] + 0.5)) < 0.6 && Math.abs(y - (cell[1] + 0.5)) < 0.6) {
        const eta = k * 0.5;
        if (!best || eta < best.eta) best = {s, eta, h};
        break;
      }
    }
  }
  return best;
}

// Target motion relative to our line, from the rival's own moving flag and hull direction.
function motionVsLine(r, d) {
  if (!r.moving || !Number.isInteger(r.hull) || r.hull < 0 || r.hull > 3) return 'still';
  const hv = DIRS4[r.hull], lv = DIRS8[d];
  return hv[0] * lv[1] - hv[1] * lv[0] === 0 ? 'along' : 'across';
}

function hitChance(d, dist, mv) {
  const band = dist <= 2 ? 0 : dist <= 4 ? 1 : dist <= 6 ? 2 : 3;
  return HIT[d % 2 ? 'diag' : 'axis'][mv][band];
}

// While the hull moves the shell leaves from the cell the tank is in now (at most 1/3 cell off
// center); replay shots fired on the move hit 32-36% against 41% standing.
function pickShot(me, rivals, game, src) {
  if (!(me.ammo >= 1) || !(me.fireCd <= 1)) return null;
  const floor = FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))];
  let best = null;
  for (const r of rivals) {
    if (guarded(r)) continue;
    const hp = finite(r.hp) ? r.hp : 3;
    // v6 kept the last shell (ammo >= 2) for a finisher. v7 reserve is 1: ammo >= 1 may open on 3 hp.
    if (hp >= 3 && me.ammo < AMMO_RESERVE) continue;
    const tc = cellOf(r);
    const d = lineDir(game, src, tc);
    if (d < 0) continue;
    const p = hitChance(d, cheb(src, tc), motionVsLine(r, d));
    if (p < floor - (hp <= 1 ? 0.1 : 0)) continue;
    const score = hp * 2 - p * 3 + (shielded(r) ? 1 : 0);
    if (!best || score < best.score) best = {r, d, score};
  }
  return best;
}

function nearestRival(rivals, cell) {
  let best = null;
  for (const r of rivals) {
    const d = cheb(cell, cellOf(r));
    if (!best || d < best.d) best = {r, d};
  }
  return best;
}

function lineOnto(game, rivals, target, range) {
  for (const r of rivals) {
    if (guarded(r)) continue;
    const rc = cellOf(r);
    if (cheb(rc, target) <= range && lineDir(game, rc, target) >= 0) return r;
  }
  return null;
}

function stepOff(game, cell, hull, blocked, bad) {
  for (const h of [hull, (hull + 1) & 3, (hull + 3) & 3, (hull + 2) & 3]) {
    const nx = cell[0] + DIRS4[h][0], ny = cell[1] + DIRS4[h][1];
    if (!passAt(game, nx, ny) || blocked.has(key(nx, ny)) || bad(nx, ny)) continue;
    return h;
  }
  return -1;
}

// A rival within `range` has an axis or diagonal clear line onto this cell.
function lineWithin(game, rivals, cell, range) {
  for (const r of rivals) {
    if (guarded(r)) continue;
    const rc = cellOf(r);
    if (cheb(rc, cell) <= range && lineDir(game, rc, cell) >= 0) return true;
  }
  return false;
}

// 1 hp ring threat: any rival within 3, or a shield/boost rival within 5.
function ringThreatAt(rivals, cell) {
  for (const r of rivals) {
    if (guarded(r)) continue;
    const d = cheb(cellOf(r), cell);
    if (d <= CLOSE_PATH) return true;
    if (d <= THREAT_SKILL && shieldOrBoost(r)) return true;
  }
  return false;
}

function threatLined(game, rivals, cell) {
  for (const r of rivals) {
    if (guarded(r)) continue;
    const rc = cellOf(r);
    const d = cheb(rc, cell);
    if (d > THREAT_SKILL) continue;
    if ((d <= CLOSE_PATH || (d <= THREAT_SKILL && shieldOrBoost(r))) && lineDir(game, rc, cell) >= 0) return true;
  }
  return false;
}

function routeCellsOf(cell, hull, steps) {
  const cells = [];
  let x = cell[0], y = cell[1], h = hull & 3;
  for (const st of steps) {
    if (st === 'right') h = (h + 1) & 3;
    else if (st === 'left') h = (h + 3) & 3;
    else if (st === 'go') {
      x += DIRS4[h][0];
      y += DIRS4[h][1];
      cells.push([x, y]);
    }
  }
  return cells;
}

// True when the queued prefix would newly enter Chebyshev `limit` of a rival.
function routeEnters(cell, hull, steps, rivals, limit) {
  let nearest = 1 << 20;
  for (const r of rivals) {
    if (guarded(r)) continue;
    nearest = Math.min(nearest, cheb(cell, cellOf(r)));
  }
  if (nearest <= limit) return false;
  for (const c of routeCellsOf(cell, hull, steps)) {
    for (const r of rivals) {
      if (!guarded(r) && cheb(c, cellOf(r)) <= limit) return true;
    }
  }
  return false;
}

function prefixSteps(steps, cells) {
  const out = [];
  let moved = 0;
  for (const st of steps || []) {
    if (moved >= cells) break;
    out.push(st);
    if (st === 'go') moved++;
  }
  return out;
}

// Repair goal. step: we are on a close line, so sidestep before any kit path.
// wait: we are on the kit and the cell is not under a close line.
// path: cheapest kit whose route cells are free of a rival clear line within 3.
function pickRepair(field, game, rivals, cell, hull, repairCells, steps) {
  if (!repairCells.length) return null;
  for (const k of repairCells) {
    if (k[0] === cell[0] && k[1] === cell[1]) {
      return lineWithin(game, rivals, cell, CLOSE_PATH) ? {step: true} : {wait: true};
    }
  }
  if (lineWithin(game, rivals, cell, CLOSE_PATH)) return {step: true};
  let best = null;
  for (const k of repairCells) {
    const r = pathTo(field, (x, y) => x === k[0] && y === k[1], steps * STEP_TICKS);
    if (!r || !r.steps.length) continue;
    let crossed = false;
    for (const c of routeCellsOf(cell, hull, r.steps)) {
      if (lineWithin(game, rivals, c, CLOSE_PATH)) { crossed = true; break; }
    }
    if (crossed) continue;
    if (!best || r.cost < best.cost) best = r;
  }
  return best ? {path: best} : null;
}

function decide(me, rivals, game, q) {
  const tick = game.tick;
  const cell = Array.isArray(me.cell) && Number.isInteger(me.cell[0]) ? [me.cell[0], me.cell[1]] : cellOf(me);
  const src = me.moving ? cellOf(me) : cell;
  const hull = Number.isInteger(me.hull) ? me.hull & 3 : 0;
  const hp = finite(me.hp) ? me.hp : 3;
  const shieldUp = !!(me.effects && me.effects.shield);
  const ready = me.skillCd === 0 && !shieldUp;
  const early = tick <= EARLY_TRADE;
  S.mark = '';

  if (!sameCell(S.lastCell, cell)) { S.lastCell = cell; S.lastMoveTick = tick; }
  const idle = tick - S.lastMoveTick;

  const blast = blastCells(game);
  const blocked = new Set(blast);
  for (const r of rivals) {
    blocked.add(key(...cellOf(r)));
    if (Array.isArray(r.cell)) blocked.add(key(r.cell[0], r.cell[1]));
  }
  for (const b of game.bombs || []) if (b && finite(b.x) && finite(b.y)) blocked.add(key(Math.floor(b.x), Math.floor(b.y)));

  const extra = new Map();
  const hunters = rivals.filter(isHunter);
  if (tick < EARLY_TICKS) {
    for (const r of hunters) {
      const rc = cellOf(r);
      for (let dy = -3; dy <= 3; dy++) for (let dx = -3; dx <= 3; dx++) extra.set(key(rc[0] + dx, rc[1] + dy), 6);
    }
  }

  // One cell per call while anyone is in sight keeps the turret deciding every move.
  const stride = rivals.length ? 1 : 2;
  const shell = incomingShell(me, game, cell);
  const imminent = !!shell && shell.eta <= 3;
  const star = (game.pickups || []).find(p => p && p.kind === 'star' && finite(p.x) && finite(p.y));
  const starCell = star ? cellOf(star) : null;
  const near = nearestRival(rivals, cell);
  const hunterNear = hunters.find(r => cheb(cellOf(r), cell) <= HUNTER_ABORT);
  const threat = lineOnto(game, rivals, cell, SHIELD_RANGE);
  const contestedStar = !!starCell && cheb(cell, starCell) <= 1 && !!near && near.d <= SHIELD_RANGE;

  // Turret: shield first when a shell is about to land, otherwise shoot first.
  // Ticks 0-120 with the shield down are not a trade: the shot is dropped. A ready shield
  // still casts before we walk into 4 cells of a rival (holdEarly, below).
  const rawShot = pickShot(me, rivals, game, src);
  const shot = early && !shieldUp ? null : rawShot;
  if (early && !shieldUp && rawShot) S.mark = '+E0';
  const rivalClose4 = rivals.some(r => !guarded(r) && cheb(cellOf(r), cell) <= CLOSE_LINE);
  const wantShield = ready && (imminent || !!threat || contestedStar || !!hunterNear || (hp <= 2 && !!near && near.d <= 6) || (early && rivalClose4));
  let castQueued = false;
  if (wantShield && imminent) { q.skill(); castQueued = true; }
  if (shot) {
    if (me.turret !== shot.d) q.aim(shot.d);
    q.fire();
  } else if (near && near.d <= 8) {
    const look = game.dirTo(me.x, me.y, near.r.x, near.r.y);
    if (Number.isInteger(look) && look !== me.turret) q.aim(look);
  }
  if (wantShield && !imminent && !castQueued) { q.skill(); castQueued = true; }

  // Cast instead of the next step when that step would enter 4 cells of a rival before tick 121.
  const holdEarly = steps => {
    if (!(early && ready && !shieldUp)) return false;
    if (!routeEnters(cell, hull, prefixSteps(steps, stride), rivals, CLOSE_LINE)) return false;
    if (!castQueued) { q.skill(); castQueued = true; }
    return true;
  };

  // Hull.
  if (blast.has(key(cell[0], cell[1]))) {
    const open = new Set([...blocked].filter(k => !blast.has(k)));
    const r = pathTo(routeField(game, cell, hull, open, null, 60), (x, y) => !blast.has(key(x, y)));
    if (r && queueSteps(q, r.steps, 3)) return 'escape';
  }

  if (imminent && !shieldUp && !(wantShield && imminent) && !me.moving) {
    const h = shell.h;
    const off = stepOff(game, cell, hull, blocked, (x, y) => {
      const vx = x + 0.5 - shell.s.x, vy = y + 0.5 - shell.s.y;
      return Math.abs(vx * h[1] - vy * h[0]) < 0.75 && vx * h[0] + vy * h[1] > 0;
    });
    if (off >= 0 && (off === hull || shell.eta >= 2)) { faceAndGo(q, hull, off); return 'dodge'; }
  }

  if (hunterNear && !shot) {
    const rc = cellOf(hunterNear);
    const off = stepOff(game, cell, hull, blocked, (x, y) => lineDir(game, rc, [x, y]) >= 0);
    if (off >= 0) { faceAndGo(q, hull, off); return 'hunter'; }
  }

  // hp <= 1 and the shield is neither up nor ready. While the shield is up, or ready to cast, the star loop is unchanged.
  const low = hp <= 1 && !shieldUp && me.skillCd > 0;
  const field = routeField(game, cell, hull, blocked, extra, ROUTE_CAP);
  const repairCells = (game.pickups || []).filter(p => p && p.kind === 'repair' && finite(p.x) && finite(p.y)).map(cellOf);
  const takeRepair = (kit, tag) => {
    if (!kit) return null;
    if (kit.step) {
      const off = stepOff(game, cell, hull, blocked, (x, y) => lineWithin(game, rivals, [x, y], CLOSE_PATH));
      if (off >= 0) { faceAndGo(q, hull, off); return 'D2'; }
      return null;
    }
    if (kit.wait) {
      if (idle < IDLE_LIMIT) { q.wait(2); return tag; }
      return null;
    }
    if (kit.path) {
      if (holdEarly(kit.path.steps)) return 'E0';
      if (queueSteps(q, kit.path.steps, stride)) return tag;
    }
    return null;
  };
  // Outside the center ring, not on the threat's line. Grass still counts against a longer shot.
  const ringNest = (x, y) => {
    const d = cheb([x, y], S.center);
    if (d <= WAIT_RING || d > COVER_RING || !passAt(game, x, y)) return false;
    if (starCell && x === starCell[0] && y === starCell[1]) return false;
    if (threatLined(game, rivals, [x, y])) return false;
    if (game.tile(x, y) === 'g') return true;
    for (const r of rivals) {
      if (!guarded(r) && lineDir(game, cellOf(r), [x, y]) >= 0) return false;
    }
    return true;
  };

  // 1 hp, shield down and on cooldown, a rival within 3 or a shield/boost rival within 5:
  // step off that line, take a safe kit within 10 (star or no star), otherwise leave the ring.
  // A blanket exit with nobody nearby would drop the early presence that scores. This does not.
  const leaveRing = low && ringThreatAt(rivals, cell);
  if (leaveRing) {
    if (threatLined(game, rivals, cell)) {
      const off = stepOff(game, cell, hull, blocked, (x, y) => threatLined(game, rivals, [x, y]));
      if (off >= 0) { faceAndGo(q, hull, off); return 'D2'; }
    }
    const took = takeRepair(pickRepair(field, game, rivals, cell, hull, repairCells, REPAIR_STEPS), 'D4');
    if (took) return took;
    if (cheb(cell, S.center) > WAIT_RING && ringNest(cell[0], cell[1]) && idle < IDLE_LIMIT) {
      q.wait(2);
      return 'D5';
    }
    const nest = pathTo(field, ringNest, 90);
    if (nest) {
      if (holdEarly(nest.steps)) return 'E0';
      if (queueSteps(q, nest.steps, stride)) return 'R1';
    }
    let outward = -1, outwardD = cheb(cell, S.center);
    for (const h of [hull, (hull + 1) & 3, (hull + 3) & 3, (hull + 2) & 3]) {
      const nx = cell[0] + DIRS4[h][0], ny = cell[1] + DIRS4[h][1];
      if (!passAt(game, nx, ny) || blocked.has(key(nx, ny)) || threatLined(game, rivals, [nx, ny])) continue;
      const d = cheb([nx, ny], S.center);
      if (d > outwardD) { outwardD = d; outward = h; }
    }
    if (outward >= 0) { faceAndGo(q, hull, outward); return 'R1'; }
  }

  let starRoute = null, hot = false, lead = false;
  if (starCell) {
    hot = cheb(starCell, S.center) <= WAIT_RING && starHot(game, rivals, starCell, cell);
    if (!hunterNear) {
      const onStar = sameCell(cell, starCell);
      starRoute = onStar ? {cost: 0, steps: []} : pathTo(field, (x, y) => x === starCell[0] && y === starCell[1]);
      // Exception to D1: arrive >= 2 cells (6 ticks) before every visible rival, and nobody has a line onto the star.
      lead = !!starRoute && starRoute.cost + LOW_LEAD <= rivalEta(rivals, starCell) && !lineOnto(game, rivals, starCell, 8);
      // Ring exit already refused this star. D1 still bans a hot center star when we are not leaving for a threat.
      let go = !!starRoute && !leaveRing;
      if (go && low && hot) go = lead;
      if (go && starRoute.steps.length && holdEarly(starRoute.steps)) return 'E0';
      if (go && (!starRoute.steps.length || queueSteps(q, starRoute.steps, stride))) return 'star';
    }
  }

  // D2. Shield just expired or still down, a rival within 4 has a clear line, and we are not shooting that rival this tick.
  // Prefer a straight step (stepOff tries the current hull first). After the star, before repair, ammo, cover, and the waiting cell.
  // It stays behind a star we are still taking: early presence correlates with score, and top seats contest early stars.
  if (!shieldUp && !wantShield) {
    const liners = [];
    for (const r of rivals) {
      if (guarded(r)) continue;
      const rc = cellOf(r);
      if (cheb(rc, cell) <= CLOSE_LINE && lineDir(game, rc, cell) >= 0) liners.push(r);
    }
    if (liners.length && !(shot && liners.some(r => r === shot.r))) {
      const off = stepOff(game, cell, hull, blocked, (x, y) => liners.some(r => lineDir(game, cellOf(r), [x, y]) >= 0));
      if (off >= 0) { faceAndGo(q, hull, off); return 'D2'; }
    }
  }

  // D1 retreat: do not path to or hold the threatened center star. Safe repair within 10, else covered wait.
  const refused = low && !!starCell && hot && !lead;
  const covered = (x, y) => {
    if (starCell && x === starCell[0] && y === starCell[1]) return false;
    if (cheb([x, y], S.center) > COVER_RING) return false;
    if (leaveRing && cheb([x, y], S.center) <= WAIT_RING) return false;
    if (game.tile(x, y) === 'g') return true;
    for (const r of rivals) {
      if (!guarded(r) && lineDir(game, cellOf(r), [x, y]) >= 0) return false;
    }
    return true;
  };
  if (refused) {
    const took = takeRepair(pickRepair(field, game, rivals, cell, hull, repairCells, REPAIR_STEPS), 'D4');
    if (took) return took;
    if (covered(cell[0], cell[1]) && idle < IDLE_LIMIT) { q.wait(2); return 'D1'; }
    const nest = pathTo(field, covered, 90);
    if (nest) {
      if (holdEarly(nest.steps)) return 'E0';
      if (queueSteps(q, nest.steps, stride)) return 'D1';
    }
  }

  // D4. Repair radius is 10 route steps (was 8). The path must not cross a rival clear line within 3;
  // if we are already on that line, step off first. Skip it when a live star is ours by a strict eta lead,
  // unless the ring-exit block above already took the kit (that block ignores the lead: star or no star).
  const ours = !!(starCell && starRoute && starRoute.cost < rivalEta(rivals, starCell));
  if (hp <= 2 && !ours) {
    const took = takeRepair(pickRepair(field, game, rivals, cell, hull, repairCells, REPAIR_STEPS), 'D4');
    if (took) return took;
  }
  if (me.ammo < AMMO_RESERVE) {
    const boxes = (game.pickups || []).filter(p => p && p.kind === 'ammo' && finite(p.x) && finite(p.y)).map(cellOf);
    if (boxes.some(k => k[0] === cell[0] && k[1] === cell[1]) && !lineWithin(game, rivals, cell, CLOSE_PATH) && idle < IDLE_LIMIT) {
      q.wait(2);
      return 'ammo';
    }
    const r = boxes.length ? pathTo(field, (x, y) => boxes.some(k => k[0] === x && k[1] === y), AMMO_STEPS * STEP_TICKS) : null;
    if (r && holdEarly(r.steps)) return 'E0';
    if (r && queueSteps(q, r.steps, stride)) return 'ammo';
  }

  // D5. Low hull, no live star, a rival in sight: hold a covered cell inside Chebyshev 5.
  // While the ring threat holds, that cell is outside Chebyshev 3 (covered() above).
  if (low && !starCell && rivals.length && idle < IDLE_LIMIT) {
    if (covered(cell[0], cell[1])) { q.wait(2); return 'D5'; }
    const nest = pathTo(field, covered, 90);
    if (nest) {
      if (holdEarly(nest.steps)) return 'E0';
      if (queueSteps(q, nest.steps, stride)) return 'D5';
    }
  }

  // D3. No live star: waiting cell within Chebyshev 3. Not used while a 1 hp ring exit is in progress.
  if (!starCell && !leaveRing) {
    const goal = chooseWait(game, rivals, cell, idle >= IDLE_LIMIT);
    if (goal && !sameCell(goal, cell)) {
      const r = pathTo(field, (x, y) => x === goal[0] && y === goal[1]);
      if (r && holdEarly(r.steps)) return 'E0';
      if (r && queueSteps(q, r.steps, stride)) return 'D3';
    }
  }
  if (idle >= IDLE_LIMIT) {
    const off = stepOff(game, cell, hull, blocked, () => false);
    if (off >= 0) { faceAndGo(q, hull, off); return 'unstick'; }
  }

  if (q.n() === 0) {
    const look = game.dirTo(me.x, me.y, S.center[0] + 0.5, S.center[1] + 0.5);
    if (Number.isInteger(look) && look !== me.turret) q.aim(look);
  }
  q.wait(Number.isInteger(me.lives) && me.lives < 1 ? 1 : 2);
  return 'hold';
}

function onIdle(me, rivals, game) {
  const q = Q(me);
  try {
    if (!S || !finite(game.tick) || game.tick < S.lastTick) S = newState(game.tick);
    S.lastTick = game.tick;
    if (!S.sites || S.mapRef !== game.map) buildSites(game);
    const seen = (rivals || []).filter(r => r && finite(r.x) && finite(r.y));
    trackRivals(seen, game);
    const tag = decide(me, seen, game, q) || 'hold';
    // One speech string, 40 characters: the hull tag, plus +E0 when an early shot was withheld.
    me.speak(('v7:' + tag + (S && S.mark ? S.mark : '')).slice(0, 40));
  } catch (e) {
    caught++;
  }
  if (q.n() === 0) q.wait(1);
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

// o.first does not reach onIdle through the kit, so the per-match reset hooks the kit entry.
const kitStep = TankKit.step;
TankKit.step = (o, idle) => {
  if (o && o.first) S = null;
  return kitStep(o, idle);
};
