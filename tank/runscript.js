// H1.0-shield — last life and incoming shells before a free shot, then a short star burst.
// LOADOUT is emitted by the official kit on o.first. This file does not build a raw {commands} act.
const LOADOUT = 'shield';
let greeted = false;

// Hull facing is me.hull, an integer 0..3. me.face(face) + me.go(n) is how the hull moves.
// Position is that hull's cell. Shell vectors are game.headings[dir] = [dx, dy] for dir 0..7.
// Do not turn a hull facing into an 8-way index.
const BURST = 4;
const DIRS4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
const key = (x, y) => x + ',' + y;

function hullPose(me) {
  // me.hull is the facing 0..3 (official kit face() reads the same field).
  // The hull's position is its cell, not an 8-way heading.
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

function onLastLife(me, game) {
  const n = livesLeft(me, game);
  return n !== null && n <= 1;
}

function shielded(me) {
  return !!(me.effects && me.effects.shield);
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
    if (!game.passable(nx, ny) || avoid.has(key(nx, ny))) continue;
    me.face(face);
    me.go(1);
    return true;
  }
  return false;
}

function rivalCells(rivals) {
  const s = new Set();
  for (const r of rivals) {
    if (Array.isArray(r.cell)) s.add(key(r.cell[0], r.cell[1]));
    else if (Number.isFinite(r.x) && Number.isFinite(r.y)) s.add(key(Math.floor(r.x), Math.floor(r.y)));
  }
  return s;
}

function route(game, start, isGoal, avoid, limit) {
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

function burstGo(me, game, avoid, goal, start) {
  const r = route(game, start, (x, y) => x === goal[0] && y === goal[1], avoid, 600);
  if (!r || !r.dirs.length) return false;
  const face = r.dirs[0];
  if (!Number.isInteger(face) || face < 0 || face > 3) return false;
  let n = 0;
  let x = start[0], y = start[1];
  for (const d of r.dirs) {
    if (d !== face || n >= BURST) break;
    const nx = x + DIRS4[d][0], ny = y + DIRS4[d][1];
    if (!game.passable(nx, ny) || avoid.has(key(nx, ny))) break;
    x = nx;
    y = ny;
    n++;
  }
  if (n < 1 || n > BURST) return false;
  me.face(face);
  me.go(n);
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

function freeShot(me, game, rivals, cell) {
  if (me.ammo < 1 || me.fireCd > 1) return false;
  let best = null;
  for (const r of rivals) {
    const tgt = targetOf(r);
    if (!tgt || !shotClear(game, cell, tgt.cell)) continue;
    const range = Math.hypot(cell[0] - tgt.cell[0], cell[1] - tgt.cell[1]);
    if (!best || range < best.range) best = {tgt, range};
  }
  if (!best) return false;
  const tgt = best.tgt;
  me.aimAt(tgt.x, tgt.y);
  me.fire();
  return true;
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
    const d = Math.hypot(from[0] - c[0], from[1] - c[1]);
    if (!best || d < best.d) best = {c, d};
  }
  return best ? best.c : null;
}

function onIdle(me, rivals, game) {
  if (!greeted) { greeted = true; me.speak('Shield up.'); }
  const pose = hullPose(me);
  if (!Number.isInteger(pose.face) || pose.face < 0 || pose.face > 3) {
    me.wait(1);
    return;
  }
  const avoid = rivalCells(rivals);
  const threat = incoming(me, game, pose.cell);
  const last = onLastLife(me, game);
  let usedSkill = false;

  // 1–2. Last life under fire, then any incoming shell: shield only if skillCd === 0, then sidestep.
  if (threat) {
    if (!usedSkill && me.skillCd === 0 && !shielded(me)) {
      me.useSkill();
      usedSkill = true;
    }
    if (dodge(me, game, avoid, threat, pose.cell)) return;
  }

  // 3. Free shot. Aim with coordinates, then fire.
  if (freeShot(me, game, rivals, pose.cell)) return;

  // 4. Star in a straight burst of at most BURST goes. Abort when the last life is threatened.
  if (!(last && threat)) {
    const star = pickup(game, 'star')[0];
    if (star && burstGo(me, game, avoid, cellOf(star), pose.cell)) return;
  }

  // 5. Supply, otherwise wait.
  if (typeof me.hp === 'number' && me.hp <= 2) {
    const kit = nearestCell(pose.cell, pickup(game, 'repair'));
    if (kit && burstGo(me, game, avoid, kit, pose.cell)) return;
  }
  if (typeof me.ammo === 'number' && me.ammo <= 2) {
    const box = nearestCell(pose.cell, pickup(game, 'ammo'));
    if (box && burstGo(me, game, avoid, box, pose.cell)) return;
  }
  me.wait(2);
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
