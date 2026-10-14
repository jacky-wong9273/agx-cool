// H1.0.z cloak Ambush — vision cloak, mid-ring grass, five-cell star clock.
// Shield pre-cast, shield effects, and H1.1 shield-dump fire are not in this policy.
// LOADOUT is emitted by the official kit on o.first. This file does not build a raw {commands} act.
const LOADOUT = 'cloak';
let greeted = false;

// Hull facing is me.hull, an integer 0..3. me.face(face) + me.go(n) is how the hull moves.
// Position is that hull's cell. Shell vectors are game.headings[dir] = [dx, dy] for dir 0..7.
const BURST = 4;
const STAR_RING = 3;     // axial ring around the floored center; not a map seed
const CENTER_BAN = 4;    // naked: do not step into dC <= 4
const HOME_MIN = 3;
const HOME_MAX = 7;
const REVEAL_TICKS = 5;   // grass still shows a shooter; opaque tiles still hide
const STAR_CLOCK = 50;
const SUPPLY_ORBIT = 150;
let firedAt = -1;
let castThisAct = false;
let brokeCloak = false;
let waitStreak = 0;
let lastActive = 0;
let lastStarAt = 0;
let lastTick = -1;
let seenStars = -1;
let seenDeaths = -1;
let holdKey = '';
let holdN = 0;
let arena = null;

const DIRS4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
const key = (x, y) => x + ',' + y;
const cheb = (a, b) => Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]));

function hullPose(me) {
  const face = me.hull;
  const cell = Array.isArray(me.cell) ? [me.cell[0], me.cell[1]] : [Math.floor(me.x), Math.floor(me.y)];
  return {face, cell};
}

function heading(game, dir) {
  if (!Number.isInteger(dir) || dir < 0 || dir > 7) return null;
  const h = game.headings && game.headings[dir];
  if (!h || h.length < 2) return null;
  return h;
}

function mapSize(game) {
  if (Number.isInteger(game.size) && game.size > 0) return game.size;
  return (game.map && game.map.length) || 0;
}

function solid(game, x, y) {
  const t = game.tile(x, y);
  return t === 's' || t === 'b' || t === 'm';
}

function shotClear(game, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  if ((!dx && !dy) || (dx && dy && Math.abs(dx) !== Math.abs(dy))) return false;
  const sx = Math.sign(dx), sy = Math.sign(dy), n = Math.max(Math.abs(dx), Math.abs(dy));
  for (let i = 1; i <= n; i++) {
    const x = a[0] + sx * i, y = a[1] + sy * i;
    if (i < n && solid(game, x, y)) return false;
    if (sx && sy && solid(game, x - sx, y) && solid(game, x, y - sy)) return false;
  }
  for (let d = 0; d < 8; d++) {
    const h = heading(game, d);
    if (h && h[0] === sx && h[1] === sy) return true;
  }
  return false;
}

function livesLeft(me, game) {
  if (Number.isInteger(me.lives)) return me.lives;
  const row = (game.scoreboard || []).find(b => b.seat === me.seat);
  if (row && Number.isInteger(row.lives)) return row.lives;
  return null;
}

function effectCloak(me) {
  // Same effects object as shield traces: a positive remain count means the effect is up.
  // me.skill is the loadout name, not the live effect.
  return !!(me.effects && me.effects.cloak);
}

function centerCell(game) {
  const c = game.center;
  if (!c || !Number.isFinite(c[0]) || !Number.isFinite(c[1])) return null;
  return [Math.floor(c[0]), Math.floor(c[1])];
}

function centerCheb(game, cell) {
  const c = centerCell(game);
  if (!c) return Infinity;
  return cheb(cell, c);
}

function rivalCell(r) {
  if (Array.isArray(r.cell)) return [r.cell[0], r.cell[1]];
  if (Number.isFinite(r.x) && Number.isFinite(r.y)) return [Math.floor(r.x), Math.floor(r.y)];
  return null;
}

function rivalCells(rivals) {
  const s = new Set();
  for (const r of rivals) {
    const c = rivalCell(r);
    if (c) s.add(key(c[0], c[1]));
  }
  return s;
}

function hazardCells(game, rivals) {
  const s = rivalCells(rivals);
  for (const b of game.bombs || []) {
    if (Number.isFinite(b.x) && Number.isFinite(b.y)) s.add(key(Math.floor(b.x), Math.floor(b.y)));
  }
  return s;
}

function buildArena(game) {
  const c = centerCell(game);
  const size = mapSize(game);
  const dens = [];
  const stars = [];
  if (c) {
    const offs = [[0, 0], [0, -STAR_RING], [STAR_RING, 0], [0, STAR_RING], [-STAR_RING, 0]];
    for (const d of offs) {
      const p = [c[0] + d[0], c[1] + d[1]];
      if (game.passable(p[0], p[1]) && game.tile(p[0], p[1]) !== 'w') stars.push(p);
    }
    for (let y = 0; y < size; y++) {
      for (let x = 0; x < size; x++) {
        if (game.tile(x, y) !== 'g' || !game.passable(x, y)) continue;
        const d = Math.max(Math.abs(x - c[0]), Math.abs(y - c[1]));
        if (d >= HOME_MIN && d <= HOME_MAX) dens.push([x, y]);
      }
    }
  }
  arena = {dens, stars, size, c};
}

function resetMatch(tick) {
  firedAt = -1;
  castThisAct = false;
  brokeCloak = false;
  waitStreak = 0;
  lastActive = tick;
  lastStarAt = tick;
  seenStars = -1;
  seenDeaths = -1;
  holdKey = '';
  holdN = 0;
  arena = null;
  greeted = false;
}

function syncMatch(me, game) {
  if (lastTick < 0 || game.tick < lastTick || game.tick <= 1) resetMatch(game.tick);
  lastTick = game.tick;
  if (!arena) buildArena(game);
  if (seenStars < 0) seenStars = me.stars || 0;
  else if ((me.stars || 0) > seenStars) {
    seenStars = me.stars || 0;
    lastStarAt = game.tick;
  }
  if (seenDeaths < 0) seenDeaths = me.deaths || 0;
  else if ((me.deaths || 0) !== seenDeaths) {
    seenDeaths = me.deaths || 0;
    brokeCloak = false;
    firedAt = -1;
  }
  if (me.skillCd === 0) brokeCloak = false;
}

function markActive(game) {
  lastActive = game.tick;
  waitStreak = 0;
}

function idleForce(me, game) {
  const lives = livesLeft(me, game);
  if (lives !== null && lives < 1) return false;
  return waitStreak >= 8 || game.tick - lastActive >= 50;
}

function fireWindow(game) {
  return firedAt >= 0 && game.tick - firedAt <= REVEAL_TICKS;
}

function cloakedNow(me) {
  // Live cloak is me.effects.cloak (same shape as effects.shield in v3 traces).
  // A cast in this act counts too: the effect is not on the observation until the next tick.
  // Fire breaks it. Pickup does not. skillCd === 0 means the buff is down, so we may cast again.
  if (brokeCloak) return false;
  return castThisAct || effectCloak(me);
}

function incoming(me, game, cell) {
  const cx = cell[0] + 0.5, cy = cell[1] + 0.5;
  for (const s of game.shells || []) {
    if (s.owner === me.seat) continue;
    const h = heading(game, s.dir);
    if (!h) continue;
    for (let k = 0; k <= 8; k++) {
      const x = s.x + h[0] * k * 0.5, y = s.y + h[1] * k * 0.5;
      if (Math.abs(x - cx) < 0.6 && Math.abs(y - cy) < 0.6) return s;
    }
  }
  return null;
}

function dodge(me, game, avoid, shell, cell) {
  const h = heading(game, shell.dir);
  if (!h) return false;
  for (let face = 0; face < 4; face++) {
    if (DIRS4[face][0] * h[0] + DIRS4[face][1] * h[1] !== 0) continue;
    const nx = cell[0] + DIRS4[face][0], ny = cell[1] + DIRS4[face][1];
    if (!game.passable(nx, ny) || game.tile(nx, ny) === 'w' || avoid.has(key(nx, ny))) continue;
    me.face(face);
    me.go(1);
    return true;
  }
  return false;
}

function onShellRay(shell, h, x, y) {
  const vx = x + 0.5 - shell.x, vy = y + 0.5 - shell.y;
  const cross = vx * h[1] - vy * h[0];
  const dot = vx * h[0] + vy * h[1];
  return dot > 0 && Math.abs(cross) < 0.75;
}

function stepOff(me, game, avoid, cell, bad) {
  for (let face = 0; face < 4; face++) {
    const nx = cell[0] + DIRS4[face][0], ny = cell[1] + DIRS4[face][1];
    if (!game.passable(nx, ny) || game.tile(nx, ny) === 'w' || avoid.has(key(nx, ny))) continue;
    if (bad(nx, ny)) continue;
    me.face(face);
    me.go(1);
    return true;
  }
  return false;
}

function route(game, start, isGoal, avoid, limit) {
  const q = [[start[0], start[1], -1, 0, -1, -1]], seen = new Set([key(start[0], start[1])]);
  for (let h = 0; h < q.length && h < (limit || 500); h++) {
    const [x, y, first, d] = q[h];
    if (d > 0 && isGoal(x, y)) {
      const dirs = [];
      for (let i = h; q[i][4] >= 0; i = q[i][4]) dirs.unshift(q[i][5]);
      return {dir: first, dist: d, cell: [x, y], dirs};
    }
    for (let k = 0; k < 4; k++) {
      const nx = x + DIRS4[k][0], ny = y + DIRS4[k][1], id = key(nx, ny);
      if (seen.has(id) || !game.passable(nx, ny) || game.tile(nx, ny) === 'w' || (avoid && avoid.has(id))) continue;
      seen.add(id);
      q.push([nx, ny, first < 0 ? k : first, d + 1, h, k]);
    }
  }
  return null;
}

function burstPlan(game, avoid, goal, start) {
  if (!goal) return null;
  const r = route(game, start, (x, y) => x === goal[0] && y === goal[1], avoid, 500);
  if (!r || !r.dirs.length) return null;
  const face = r.dirs[0];
  if (!Number.isInteger(face) || face < 0 || face > 3) return null;
  let n = 0;
  let x = start[0], y = start[1];
  const cells = [];
  for (const d of r.dirs) {
    if (d !== face || n >= BURST) break;
    const nx = x + DIRS4[d][0], ny = y + DIRS4[d][1];
    if (!game.passable(nx, ny) || game.tile(nx, ny) === 'w' || avoid.has(key(nx, ny))) break;
    x = nx;
    y = ny;
    n++;
    cells.push([x, y]);
  }
  if (n < 1 || n > BURST) return null;
  return {face, n, end: [x, y], cells, dirs: r.dirs};
}

function pathKeys(start, dirs, cap) {
  const s = new Set();
  let x = start[0], y = start[1], n = 0;
  for (const d of dirs) {
    if (n >= cap || !Number.isInteger(d) || d < 0 || d > 3) break;
    x += DIRS4[d][0];
    y += DIRS4[d][1];
    s.add(key(x, y));
    n++;
  }
  return s;
}

function shellOnKeys(me, game, keys) {
  if (!keys || !keys.size) return false;
  for (const s of game.shells || []) {
    if (s.owner === me.seat) continue;
    const h = heading(game, s.dir);
    const sx = Math.floor(s.x), sy = Math.floor(s.y);
    if (keys.has(key(sx, sy))) return true;
    if (!h) continue;
    for (let k = 1; k <= 16; k++) {
      const x = Math.floor(s.x + h[0] * k * 0.5), y = Math.floor(s.y + h[1] * k * 0.5);
      if (keys.has(key(x, y))) return true;
    }
  }
  return false;
}

// Block stepping deeper into dC<=4. Leaving the disk is still allowed.
function blockCenter(game, start, avoid, allow) {
  if (allow) return avoid;
  const out = new Set(avoid);
  const c = centerCell(game);
  if (!c) return out;
  const d0 = cheb(start, c);
  const size = mapSize(game);
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const d = Math.max(Math.abs(x - c[0]), Math.abs(y - c[1]));
      if (d <= CENTER_BAN && (d0 > CENTER_BAN || d < d0)) out.add(key(x, y));
    }
  }
  return out;
}

function entersCenter(game, start, plan) {
  const c = centerCell(game);
  if (!c) return false;
  const d0 = cheb(start, c);
  for (const cell of plan.cells) {
    const d = cheb(cell, c);
    if (d <= CENTER_BAN && (d0 > CENTER_BAN || d < d0)) return true;
  }
  return false;
}

function tryGo(me, game, avoid, goal, start, allowCenter) {
  const blocked = blockCenter(game, start, avoid, allowCenter);
  const plan = burstPlan(game, blocked, goal, start);
  if (!plan) return false;
  if (!allowCenter && entersCenter(game, start, plan)) return false;
  if (shellOnKeys(me, game, pathKeys(start, plan.dirs, 8))) return false;
  me.face(plan.face);
  me.go(plan.n);
  return true;
}

function castCloak(me) {
  if (me.skillCd !== 0 || castThisAct || effectCloak(me) || brokeCloak) return false;
  me.useSkill();
  castThisAct = true;
  brokeCloak = false;
  return true;
}

function losTo(game, cell, rivals) {
  for (const r of rivals) {
    const c = rivalCell(r);
    if (c && shotClear(game, cell, c)) return true;
  }
  return false;
}

function contactRival(game, cell, rivals) {
  for (const r of rivals) {
    const c = rivalCell(r);
    if (!c || cheb(cell, c) > 1) continue;
    if (shotClear(game, cell, c)) return r;
  }
  return null;
}

function farEnough(cell, rivals, n) {
  for (const r of rivals) {
    const c = rivalCell(r);
    if (c && cheb(cell, c) < n) return false;
  }
  return true;
}

function besideSolid(game, x, y) {
  for (const d of DIRS4) if (solid(game, x + d[0], y + d[1])) return true;
  return false;
}

function breakContact(me, game, avoid, cell, rivals, allowCenter) {
  let best = null;
  for (let face = 0; face < 4; face++) {
    const nx = cell[0] + DIRS4[face][0], ny = cell[1] + DIRS4[face][1];
    const pos = [nx, ny];
    if (!game.passable(nx, ny) || game.tile(nx, ny) === 'w' || avoid.has(key(nx, ny))) continue;
    if (!allowCenter && entersCenter(game, cell, {cells: [pos]})) continue;
    if (contactRival(game, pos, rivals)) continue;
    let gap = 0;
    for (const r of rivals) {
      const c = rivalCell(r);
      if (c) gap += cheb(pos, c);
    }
    const grass = game.tile(nx, ny) === 'g' ? 1 : 0;
    const score = gap * 2 + grass;
    if (!best || score > best.score) best = {face, score};
  }
  if (!best) return false;
  me.face(best.face);
  me.go(1);
  return true;
}

function targetOf(r) {
  if (Number.isFinite(r.x) && Number.isFinite(r.y)) {
    const cell = Array.isArray(r.cell) ? r.cell : [Math.floor(r.x), Math.floor(r.y)];
    return {x: r.x, y: r.y, cell};
  }
  if (Array.isArray(r.cell)) return {x: r.cell[0] + 0.5, y: r.cell[1] + 0.5, cell: r.cell};
  return null;
}

function snipeTarget(game, cell, rivals) {
  let best = null;
  for (const r of rivals) {
    const tgt = targetOf(r);
    if (!tgt || !shotClear(game, cell, tgt.cell)) continue;
    const dx = tgt.cell[0] - cell[0], dy = tgt.cell[1] - cell[1];
    const angled = dx !== 0 && dy !== 0 ? 0 : 1;
    const hp = Number.isFinite(r.hp) ? r.hp : 9;
    const fin = hp <= 1 ? 0 : 1;
    const range = Math.abs(dx) + Math.abs(dy);
    const score = fin * 1000 + angled * 100 + hp * 10 + range;
    if (!best || score < best.score) best = {tgt, score};
  }
  return best && best.tgt;
}

function pickup(game, kind) {
  return (game.pickups || []).filter(p => p.kind === kind);
}

function cellOf(o) {
  if (Number.isFinite(o.x) && Number.isFinite(o.y)) return [Math.floor(o.x), Math.floor(o.y)];
  return o.cell;
}

function nearestCell(from, list) {
  let best = null;
  for (const o of list) {
    const c = cellOf(o);
    if (!c) continue;
    const d = cheb(from, c);
    if (!best || d < best.d) best = {c, d};
  }
  return best ? best.c : null;
}

function sameCell(a, b) {
  return a && b && a[0] === b[0] && a[1] === b[1];
}

function cellTaken(game, rivals, p) {
  const id = key(p[0], p[1]);
  if (rivalCells(rivals).has(id)) return true;
  for (const b of game.bombs || []) {
    if (Number.isFinite(b.x) && Number.isFinite(b.y) && key(Math.floor(b.x), Math.floor(b.y)) === id) return true;
  }
  for (const u of game.pickups || []) {
    const c = cellOf(u);
    if (c && key(c[0], c[1]) === id) return true;
  }
  return false;
}

function starGoal(me, game, rivals, cell) {
  const live = pickup(game, 'star');
  if (live.length) return nearestCell(cell, live);
  const due = game.tick - lastStarAt >= STAR_CLOCK;
  const clock = game.tick > 0 && game.tick % STAR_CLOCK === 0;
  if (!due && !clock) return null;
  const free = (arena.stars || []).filter(p => game.passable(p[0], p[1]) && !cellTaken(game, rivals, p));
  if (!free.length) return null;
  const seat = Number.isInteger(me.seat) ? me.seat : 0;
  free.sort((a, b) => cheb(cell, a) - cheb(cell, b));
  const near = free[0];
  const band = free.filter(p => cheb(cell, p) <= cheb(cell, near) + 2);
  return band[seat % band.length];
}

function onHome(game, cell, allowInner) {
  if (game.tile(cell[0], cell[1]) !== 'g') return false;
  const d = centerCheb(game, cell);
  const minD = allowInner ? HOME_MIN : CENTER_BAN + 1;
  return d >= minD && d <= HOME_MAX;
}

function pickDen(game, cell, seat, allowInner, skipHere) {
  const minD = allowInner ? HOME_MIN : CENTER_BAN + 1;
  const c = arena && arena.c;
  let list = (arena.dens || []).filter(p => {
    const d = c ? Math.max(Math.abs(p[0] - c[0]), Math.abs(p[1] - c[1])) : centerCheb(game, p);
    if (d < minD || d > HOME_MAX) return false;
    if (skipHere && p[0] === cell[0] && p[1] === cell[1]) return false;
    return true;
  });
  if (!list.length) return null;
  const origin = c || [0, 0];
  list.sort((a, b) => Math.atan2(a[1] - origin[1], a[0] - origin[0]) - Math.atan2(b[1] - origin[1], b[0] - origin[0]));
  const rot = ((seat % 4) + Math.floor(game.tick / 40)) % list.length;
  return list[rot];
}

function coverCell(game, start, rivals) {
  const size = mapSize(game);
  let grass = null;
  let block = null;
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      if ((x === start[0] && y === start[1]) || !game.passable(x, y)) continue;
      const pos = [x, y];
      const d = centerCheb(game, pos);
      if (d <= CENTER_BAN || d > HOME_MAX) continue;
      if (!farEnough(pos, rivals, 2)) continue;
      const hidden = !losTo(game, pos, rivals);
      const dist = cheb(start, pos);
      if (game.tile(x, y) === 'g' && hidden && (!grass || dist < grass.d)) grass = {pos, d: dist};
      if (hidden && besideSolid(game, x, y) && (!block || dist < block.d)) block = {pos, d: dist};
    }
  }
  if (grass) return grass.pos;
  if (block) return block.pos;
  return pickDen(game, start, 0, false, true);
}

function openRival(game, cell, rivals) {
  if (game.tile(cell[0], cell[1]) === 'g') return false;
  for (const r of rivals) {
    const c = rivalCell(r);
    if (!c || cheb(cell, c) > 6) continue;
    if (shotClear(game, cell, c)) return true;
  }
  return false;
}

function holdPickup(me, game, cell) {
  const id = key(cell[0], cell[1]);
  if (holdKey !== id) {
    holdKey = id;
    holdN = 0;
  }
  holdN++;
  if (holdN > 3) return false;
  me.wait(1);
  waitStreak++;
  return true;
}

function supplyGoal(me, game, cell) {
  const wantRepair = typeof me.hp === 'number' && me.hp <= 2;
  const wantAmmo = typeof me.ammo === 'number' && me.ammo <= 2;
  if (!wantRepair && !wantAmmo) return null;
  const orbitAmmo = Math.floor(game.tick / SUPPLY_ORBIT) % 2 === 0;
  let kind = wantRepair && !wantAmmo ? 'repair' : 'ammo';
  if (wantRepair && wantAmmo) kind = orbitAmmo ? 'ammo' : 'repair';
  let list = pickup(game, kind);
  if (!list.length) list = pickup(game, kind === 'ammo' ? 'repair' : 'ammo');
  return nearestCell(cell, list);
}

function onIdle(me, rivals, game) {
  syncMatch(me, game);
  if (!greeted) {
    greeted = true;
    me.speak('In the grass.');
  }
  const pose = hullPose(me);
  if (!Number.isInteger(pose.face) || pose.face < 0 || pose.face > 3) {
    me.wait(1);
    waitStreak++;
    return;
  }
  const cell = pose.cell;
  const avoid = hazardCells(game, rivals);
  const threat = incoming(me, game, cell);
  const critical = typeof me.hp === 'number' && me.hp <= 1;
  castThisAct = false;
  const cloaked = cloakedNow(me);
  const ready = me.skillCd === 0 && !cloaked;
  const seat = Number.isInteger(me.seat) ? me.seat : 0;
  const force = idleForce(me, game);

  // 1. Survive. Cloak does not absorb a shell.
  if (threat) {
    if (ready) castCloak(me);
    if (dodge(me, game, avoid, threat, cell)) {
      markActive(game);
      return;
    }
    const h = heading(game, threat.dir);
    if (h && stepOff(me, game, avoid, cell, (nx, ny) => onShellRay(threat, h, nx, ny))) {
      markActive(game);
      return;
    }
    me.wait(1);
    waitStreak++;
    return;
  }

  // hp <= 1: cloak or break line of sight. No star, no center, no snipe.
  if (critical) {
    if (me.skillCd === 0 && !cloakedNow(me)) castCloak(me);
    const kit = nearestCell(cell, pickup(game, 'repair'));
    if (kit && centerCheb(game, kit) > CENTER_BAN && tryGo(me, game, avoid, kit, cell, false)) {
      markActive(game);
      return;
    }
    if (contactRival(game, cell, rivals) && breakContact(me, game, avoid, cell, rivals, false)) {
      markActive(game);
      return;
    }
    if (losTo(game, cell, rivals)) {
      const cover = coverCell(game, cell, rivals);
      if (cover && tryGo(me, game, avoid, cover, cell, false)) {
        markActive(game);
        return;
      }
    }
    if (!onHome(game, cell, false) || force) {
      const den = pickDen(game, cell, seat, false, onHome(game, cell, false));
      if (den && tryGo(me, game, avoid, den, cell, false)) {
        markActive(game);
        return;
      }
    }
    me.wait(1);
    waitStreak++;
    return;
  }

  // Under cloak, Chebyshev-1 reveals only when the rival still has a clear shot.
  if (contactRival(game, cell, rivals)) {
    if (ready) castCloak(me);
    if (breakContact(me, game, avoid, cell, rivals, cloakedNow(me) && !critical)) {
      markActive(game);
      return;
    }
    const den = pickDen(game, cell, seat, false, true);
    if (den && tryGo(me, game, avoid, den, cell, false)) {
      markActive(game);
      return;
    }
  }

  const goal = starGoal(me, game, rivals, cell);
  const nearCenter = centerCheb(game, cell) <= 5;

  // 2. Cloak when ready, before a star, inside dC<=5, in the open within 6, or under fire.
  //    Never fire in a decision that still has skillCd === 0.
  if (ready && (goal || nearCenter || openRival(game, cell, rivals))) castCloak(me);
  const hidden = cloakedNow(me);

  // 3. Star. A pickup only counts when we are stationary on its cell.
  //    Naked hulls do not step into dC<=4; a cloak cast earlier in this act allows it.
  if (goal && sameCell(cell, goal)) {
    const starsHere = pickup(game, 'star').some(p => sameCell(cellOf(p), cell));
    const waitingOnSpawn = !pickup(game, 'star').length && (arena.stars || []).some(p => sameCell(p, cell));
    if ((starsHere || waitingOnSpawn || me.moving) && holdPickup(me, game, cell)) return;
  } else if (goal && hidden && tryGo(me, game, avoid, goal, cell, true)) {
    markActive(game);
    return;
  } else if (goal && !hidden && me.skillCd !== 0 && tryGo(me, game, avoid, goal, cell, false)) {
    markActive(game);
    return;
  }

  // 4. One shot at the lowest hp rival we can see. Angled shots beat a brick-blocked cardinal.
  //    Fire is the cloak break. Do not shoot while the skill is ready.
  if (hidden && me.skillCd !== 0 && !fireWindow(game) && me.ammo >= 1 && !(me.fireCd > 1) && !goal) {
    const tgt = snipeTarget(game, cell, rivals);
    if (tgt && me.aimAt(tgt.x, tgt.y) !== null) {
      me.fire();
      brokeCloak = true;
      firedAt = game.tick;
      markActive(game);
      const cover = coverCell(game, cell, rivals);
      if (cover) tryGo(me, game, avoid, cover, cell, false);
      return;
    }
  }

  // 5. After a shot, grass does not hide a clear line. Break it, then sit the reveal window.
  if (fireWindow(game)) {
    if (losTo(game, cell, rivals) || !onHome(game, cell, false)) {
      const cover = coverCell(game, cell, rivals) || pickDen(game, cell, seat, false, true);
      if (cover && !sameCell(cover, cell) && tryGo(me, game, avoid, cover, cell, false)) {
        markActive(game);
        return;
      }
    }
    me.wait(1);
    waitStreak++;
    return;
  }

  // 6. Home is mid-ring grass. No center camp, no edge tile.
  if (!onHome(game, cell, hidden) || force) {
    const den = pickDen(game, cell, seat, hidden, onHome(game, cell, hidden));
    if (den && !sameCell(den, cell) && tryGo(me, game, avoid, den, cell, hidden)) {
      markActive(game);
      return;
    }
  }

  // 7. Supplies orbit every 150 ticks at +75, ammo then repair. Stand still on the crate.
  const crate = supplyGoal(me, game, cell);
  if (crate) {
    if (sameCell(cell, crate)) {
      if (holdPickup(me, game, cell)) return;
    } else if (tryGo(me, game, avoid, crate, cell, hidden)) {
      markActive(game);
      return;
    }
  }

  if (force) {
    const den = pickDen(game, cell, seat + 1, hidden, true);
    if (den && tryGo(me, game, avoid, den, cell, hidden)) {
      markActive(game);
      return;
    }
  }

  me.wait(1);
  waitStreak++;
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
    if (o.first) out.loadout = typeof LOADOUT === 'string' ? LOADOUT.slice(0, 16) : 'cloak';
    return out;
  }
  return {step, dirTo, tile};
})();
function act(o) { return TankKit.step(o, typeof onIdle === 'function' ? onIdle : null); }
// ==== End of official tank driving kit ====
