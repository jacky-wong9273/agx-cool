// v8.2 league teacher, seat 9. Not a tip candidate. Not a copy of a tipped blob.
// Kill-head hunter: chase the scoreboard leader, shoot down a clear line, boost to close.
// Boost. When the leader is hidden, sweep the outer ring the other way. Deterministic:
// no Math.random, and this file never paths toward a star or any other pickup.
// v5/v6 stay in the league as the star farmers. This seat replaces free net 9.
const LOADOUT = 'boost';
const ROLE = 'hunter';

const DIRS4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
const DIRS8 = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];
const MAX_CMDS = 14;
let S = null;

const key = (x, y) => x + ',' + y;
const cheb = (a, b) => Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]));

function cellOf(o) {
  if (o && o.cell && o.cell.length === 2) return [o.cell[0] | 0, o.cell[1] | 0];
  return [Math.floor(o.x), Math.floor(o.y)];
}

function shotDir(game, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  if ((!dx && !dy) || (dx && dy && Math.abs(dx) !== Math.abs(dy))) return -1;
  const sx = Math.sign(dx), sy = Math.sign(dy), n = Math.max(Math.abs(dx), Math.abs(dy));
  if (n > 8) return -1;
  for (let i = 1; i <= n; i++) {
    const x = a[0] + sx * i, y = a[1] + sy * i;
    if (i < n && solid(game, x, y)) return -1;
    if (sx && sy && solid(game, x - sx, y) && solid(game, x, y - sy)) return -1;
  }
  return DIRS8.findIndex(d => d[0] === sx && d[1] === sy);
}

function solid(game, x, y) {
  const t = game.tile(x, y);
  return t === 's' || t === 'b' || t === 'm';
}

function route(game, start, isGoal, avoid, limit) {
  const q = [[start[0], start[1], -1, 0]];
  const seen = new Set([key(start[0], start[1])]);
  for (let h = 0; h < q.length && h < (limit || 500); h++) {
    const [x, y, first, d] = q[h];
    if (d > 0 && isGoal(x, y)) return {dir: first, dist: d};
    for (let k = 0; k < 4; k++) {
      const nx = x + DIRS4[k][0], ny = y + DIRS4[k][1], id = key(nx, ny);
      if (seen.has(id) || !game.passable(nx, ny) || (avoid && avoid.has(id))) continue;
      seen.add(id);
      q.push([nx, ny, first < 0 ? k : first, d + 1]);
    }
  }
  return null;
}

function blastCells(game) {
  const s = new Set();
  for (const b of game.bombs || []) {
    const bx = Math.floor(b.x), by = Math.floor(b.y);
    s.add(key(bx, by));
    for (const d of DIRS4) for (let k = 1; k <= 2; k++) s.add(key(bx + d[0] * k, by + d[1] * k));
  }
  return s;
}

function incoming(me, game) {
  const cell = cellOf(me);
  for (const s of game.shells || []) {
    if (s.owner === me.seat) continue;
    const d = DIRS8[s.dir];
    if (!d) continue;
    for (let k = 0; k <= 6; k++) {
      const x = Math.floor(s.x + d[0] * k), y = Math.floor(s.y + d[1] * k);
      if (x === cell[0] && y === cell[1]) return s;
    }
  }
  return null;
}

function stepDir(me, dir) {
  me.face(dir);
  me.go(1);
}

function dodge(me, game, avoid) {
  const s = incoming(me, game);
  if (!s) return false;
  const d = DIRS8[s.dir];
  const cell = cellOf(me);
  for (let k = 0; k < 4; k++) {
    if (DIRS4[k][0] * d[0] + DIRS4[k][1] * d[1] !== 0) continue;
    const nx = cell[0] + DIRS4[k][0], ny = cell[1] + DIRS4[k][1];
    if (game.passable(nx, ny) && !avoid.has(key(nx, ny))) { stepDir(me, k); return true; }
  }
  return false;
}

function escapeBomb(me, game, avoid) {
  const danger = blastCells(game);
  const cell = cellOf(me);
  if (!danger.has(key(cell[0], cell[1]))) return false;
  const r = route(game, cell, (x, y) => !danger.has(key(x, y)), avoid, 200);
  if (!r) return false;
  stepDir(me, r.dir);
  return true;
}

function headSeat(me, game) {
  let best = null;
  for (const b of game.scoreboard || []) {
    if (!b || b.seat === me.seat || !b.alive) continue;
    const score = +b.score || 0;
    if (!best || score > best.score || (score === best.score && b.seat < best.seat)) best = {seat: b.seat, score};
  }
  return best ? best.seat : -1;
}

function pickTarget(me, rivals, game) {
  const cell = cellOf(me);
  const head = headSeat(me, game);
  const list = (rivals || []).filter(r => r && (r.cell || Number.isFinite(+r.x)));
  if (ROLE === 'hunter') {
    const led = list.find(r => r.seat === head);
    if (led) return {cell: cellOf(led), seat: led.seat, seen: true};
    if (S && S.seen[head]) return {cell: S.seen[head], seat: head, seen: false};
  }
  let best = null;
  for (const r of list) {
    const c = cellOf(r);
    const dist = cheb(cell, c);
    const headFirst = r.seat === head ? 0 : 1;
    const rank = ROLE === 'edge' ? [dist, headFirst, r.seat] : [headFirst, dist, r.seat];
    if (!best || rank[0] < best.rank[0] || (rank[0] === best.rank[0] && (rank[1] < best.rank[1] || (rank[1] === best.rank[1] && rank[2] < best.rank[2])))) {
      best = {cell: c, seat: r.seat, seen: true, rank};
    }
  }
  if (best) return best;
  if (ROLE === 'hunter' && S) {
    const seats = Object.keys(S.seen);
    if (seats.length) {
      const seat = +seats.sort((a, b) => a - b)[0];
      return {cell: S.seen[seat], seat, seen: false};
    }
  }
  return null;
}

function remember(rivals) {
  if (!S) S = {seen: {}, greeted: false};
  for (const r of rivals || []) {
    if (r && r.seat !== undefined) S.seen[r.seat] = cellOf(r);
  }
}

function tryShoot(me, game, rivals, head) {
  if (me.ammo < 1 || me.fireCd > 1) return false;
  const cell = cellOf(me);
  let best = null;
  for (const r of rivals || []) {
    const c = cellOf(r);
    const dir = shotDir(game, cell, c);
    if (dir < 0) continue;
    const dist = cheb(cell, c);
    if (dist < 1 || dist > 8) continue;
    const rank = ROLE === 'hunter'
      ? [r.seat === head ? 0 : 1, dist, r.seat]
      : [dist, r.seat === head ? 0 : 1, r.seat];
    if (!best || rank[0] < best.rank[0] || (rank[0] === best.rank[0] && (rank[1] < best.rank[1] || (rank[1] === best.rank[1] && rank[2] < best.rank[2])))) {
      best = {dir, rank};
    }
  }
  if (!best) return false;
  if (me.turret !== best.dir) me.aim(best.dir);
  me.fire();
  return true;
}

function ring(game) {
  const s = game.size || 21;
  for (const inset of [1, 2]) {
    const acc = [];
    const x0 = inset, x1 = s - 1 - inset, y0 = inset, y1 = s - 1 - inset;
    for (let x = x0; x <= x1; x++) if (game.passable(x, y0)) acc.push([x, y0]);
    for (let y = y0 + 1; y <= y1; y++) if (game.passable(x1, y)) acc.push([x1, y]);
    for (let x = x1 - 1; x >= x0; x--) if (game.passable(x, y1)) acc.push([x, y1]);
    for (let y = y1 - 1; y > y0; y--) if (game.passable(x0, y)) acc.push([x0, y]);
    if (acc.length >= 8) return acc;
  }
  return [];
}

function patrol(me, game, avoid) {
  const cells = ring(game);
  if (!cells.length) return false;
  const cell = cellOf(me);
  let idx = 0, best = 1e9;
  for (let i = 0; i < cells.length; i++) {
    const d = cheb(cell, cells[i]);
    if (d < best) { best = d; idx = i; }
  }
  const sign = ROLE === 'edge' ? 1 : -1;
  const goal = cells[(idx + sign * 3 + cells.length * 4) % cells.length];
  const r = route(game, cell, (x, y) => x === goal[0] && y === goal[1], avoid, 400);
  if (!r) {
    const nxt = cells[(idx + sign + cells.length * 4) % cells.length];
    const step = route(game, cell, (x, y) => x === nxt[0] && y === nxt[1], avoid, 80);
    if (!step) return false;
    stepDir(me, step.dir);
    return true;
  }
  stepDir(me, r.dir);
  return true;
}

function hunt(me, game, target, avoid) {
  const cell = cellOf(me);
  const firing = route(game, cell, (x, y) => {
    if (x === target.cell[0] && y === target.cell[1]) return false;
    const dir = shotDir(game, [x, y], target.cell);
    return dir >= 0 && cheb([x, y], target.cell) <= 6;
  }, avoid, 400);
  if (firing) { stepDir(me, firing.dir); return true; }
  const closer = route(game, cell, (x, y) => cheb([x, y], target.cell) <= 1 && !(x === target.cell[0] && y === target.cell[1]), avoid, 400);
  if (closer) { stepDir(me, closer.dir); return true; }
  return false;
}

function onIdle(me, rivals, game) {
  try {
    if (!S) S = {seen: {}, greeted: false};
    if (!S.greeted) {
      S.greeted = true;
      me.speak(ROLE === 'edge' ? 'Clear edge.' : 'Kill head.');
    }
    remember(rivals);
    const avoid = new Set();
    for (const r of rivals || []) {
      const c = cellOf(r);
      avoid.add(key(c[0], c[1]));
    }
    for (const c of blastCells(game)) avoid.add(c);
    if (escapeBomb(me, game, avoid)) return;
    if (dodge(me, game, avoid)) return;
    const head = headSeat(me, game);
    const cell = cellOf(me);
    if (ROLE === 'edge' && me.skillCd === 0) {
      const near = (rivals || []).some(r => cheb(cell, cellOf(r)) <= 8);
      if (near) me.useSkill();
    }
    if (tryShoot(me, game, rivals, head)) return;
    const target = pickTarget(me, rivals, game);
    if (ROLE === 'hunter' && target && me.skillCd === 0 && cheb(cell, target.cell) > 3) me.useSkill();
    if (target && hunt(me, game, target, avoid)) return;
    if (patrol(me, game, avoid)) return;
    me.wait(1);
  } catch (e) {
    me.wait(1);
  }
}

// ==== Official tank driving kit ====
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
  function step(o, onIdleFn) {
    if (typeof onIdleFn !== 'function') throw new Error('onIdle(me, rivals, game) required');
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
        while (h !== dir && commands.length < MAX_CMDS) {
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
    onIdleFn(me, rivals, game);
    const out = {commands: commands.length ? commands : [{type: 'wait'}], speech};
    if (o.first) out.loadout = typeof LOADOUT === 'string' ? LOADOUT.slice(0, 16) : 'shield';
    return out;
  }
  return {step};
})();

function act(o) {
  if (o && o.first) S = null;
  return TankKit.step(o, onIdle);
}
