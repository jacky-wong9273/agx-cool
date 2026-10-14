// Local approximation of rsi-tank-3.1 for self-test. Built from the public rules text and
// calibrated on public replays (docs/tank/PLAN_v6.md §1.3). Not the official server.
'use strict';
const vm = require('vm');
const {validateResponse, HULL, TURRET} = require('./validate');

const DIRS4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
const DIRS8 = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];
const SKILL_CD = {shield: 120, boost: 100, cloak: 140, repair: 150, pierce: 110};
const SPAWNS = [[2, 2], [18, 2], [18, 18], [2, 18]];

function rng(seed) {
  let s = (seed >>> 0) || 1;
  return () => {
    s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0;
    return s / 4294967296;
  };
}

function loadBot(src, seed) {
  const r = rng(seed);
  const math = Object.create(Math);
  math.random = r;
  const ctx = vm.createContext({
    Math: math, JSON, Number, Array, Object, Set, Map, String, Error, Boolean, Symbol,
    Int32Array, Int16Array, Int8Array, Uint8Array, Uint16Array, Uint32Array, Float64Array, Float32Array,
    console: {log() {}},
  });
  vm.runInContext(src + '\n;this.__act = act;', ctx, {timeout: 2000});
  return ctx;
}

class Engine {
  constructor(opts) {
    this.seed = opts.seed || 1;
    this.rand = rng(this.seed * 7919 + 13);
    this.size = 21;
    this.maxTicks = opts.maxTicks || 1200;
    this.livesStart = opts.lives || 3;
    this.grid = opts.map.map(row => row.split(''));
    this.dur = this.grid.map(row => row.map(t => (t === 'b' ? 2 : t === 'm' ? 1 : 0)));
    this.mapVersion = 0;
    this.sites = [[10, 10], [10, 7], [13, 10], [10, 13], [7, 10]].filter(p => this.pass(p[0], p[1]));
    this.shells = [];
    this.bombs = [];
    this.pickups = [];
    this.nextId = 1;
    this.tick = 0;
    this.supplyFlip = 0;
    this.log = [];
    const rot = opts.spawnRot || 0;
    this.tanks = opts.bots.map((b, i) => {
      const sp = SPAWNS[(i + rot) % 4];
      return {
        seat: i, name: b.name, ctx: loadBot(b.src, this.seed * 31 + i), x: sp[0] + 0.5, y: sp[1] + 0.5,
        cellXY: [sp[0], sp[1]], spawn: sp, hull: sp[1] < 10 ? 2 : 0, turret: sp[1] < 10 ? 4 : 0,
        hp: 3, ammo: 4, fireCd: 0, reload: 0, skill: null, skillCd: 0, effects: {}, shieldHp: 0,
        pierce: 0, bombCd: 0, bombActive: false, lives: this.livesStart, kills: 0, deaths: 0, stars: 0,
        alive: true, respawnAt: -1, queue: [], lastCall: -99, first: true, move: null, firedAt: -99,
        dealt: 0, elimTick: null, events: [], mapSeen: -1, disabled: false, faults: 0, cpuMs: 0,
        maxCallMs: 0, calls: 0, decisions: [], cells: [], hp1Ticks: 0, aliveTicks: 0,
      };
    });
  }

  tile(x, y) { return (y >= 0 && y < this.size && x >= 0 && x < this.size) ? this.grid[y][x] : 's'; }
  solid(x, y) { const t = this.tile(x, y); return t === 's' || t === 'b' || t === 'm'; }
  pass(x, y) { const t = this.tile(x, y); return t === '.' || t === 'g'; }
  score(t) { return 3 * t.kills + 2 * t.stars + 2 * t.lives; }

  occupied(x, y, except) {
    for (const t of this.tanks) {
      if (!t.alive || t === except) continue;
      if (t.cellXY[0] === x && t.cellXY[1] === y) return true;
      const cx = Math.floor(t.x), cy = Math.floor(t.y);
      if (cx === x && cy === y) return true;
    }
    return false;
  }

  losClear(a, b) {
    const ax = a[0] + 0.5, ay = a[1] + 0.5, bx = b[0] + 0.5, by = b[1] + 0.5;
    const n = Math.ceil(Math.max(Math.abs(bx - ax), Math.abs(by - ay)) * 3);
    for (let i = 1; i < n; i++) {
      const x = Math.floor(ax + (bx - ax) * i / n), y = Math.floor(ay + (by - ay) * i / n);
      if ((x !== a[0] || y !== a[1]) && (x !== b[0] || y !== b[1]) && this.solid(x, y)) return false;
    }
    return true;
  }

  visible(viewer, target) {
    if (!target.alive) return false;
    const a = [Math.floor(viewer.x), Math.floor(viewer.y)], b = [Math.floor(target.x), Math.floor(target.y)];
    const d = Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]));
    if (d > 8) return false;
    if (target.effects.cloak && d > 1) return false;
    if (this.tile(b[0], b[1]) === 'g' && d > 1 && this.tick - target.firedAt > 5) return false;
    return this.losClear(a, b);
  }

  obs(t) {
    const eff = {};
    for (const [k, v] of Object.entries(t.effects)) if (v > 0) eff[k] = v;
    const o = {
      tick: this.tick, first: t.first, size: this.size, center: [10.5, 10.5],
      me: {
        seat: t.seat, x: t.x, y: t.y, cell: [t.cellXY[0], t.cellXY[1]], moving: !!t.move, hull: t.hull,
        turret: t.turret, hp: t.hp, ammo: t.ammo, fireCd: t.fireCd, reload: t.reload, skill: t.skill,
        skillCd: t.skillCd, effects: eff, shieldHp: t.shieldHp, pierce: t.pierce > 0, bombCd: t.bombCd,
        bombActive: t.bombActive, lives: t.lives, score: this.score(t), kills: t.kills, deaths: t.deaths, stars: t.stars,
      },
      rivals: [], board: this.tanks.map(x => [x.seat, this.score(x), x.lives, x.alive ? 1 : 0]),
      shells: [], pickups: this.pickups.map(p => [p.kind, p.x + 0.5, p.y + 0.5]), bombs: [],
      events: t.events.splice(0),
    };
    for (const r of this.tanks) {
      if (r === t || !this.visible(t, r)) continue;
      const re = {};
      for (const [k, v] of Object.entries(r.effects)) if (v > 0) re[k] = v;
      o.rivals.push({seat: r.seat, x: r.x, y: r.y, cell: [r.cellXY[0], r.cellXY[1]], moving: !!r.move, hull: r.hull, turret: r.turret, hp: r.hp, effects: re});
    }
    for (const s of this.shells) {
      if (Math.max(Math.abs(s.x - t.x), Math.abs(s.y - t.y)) <= 8) o.shells.push([s.x, s.y, s.dir, s.owner]);
    }
    for (const b of this.bombs) {
      if (Math.max(Math.abs(b.x + 0.5 - t.x), Math.abs(b.y + 0.5 - t.y)) <= 8) o.bombs.push([b.x + 0.5, b.y + 0.5, b.fuse, b.owner]);
    }
    if (t.mapSeen !== this.mapVersion) { o.map = this.grid.map(r => r.join('')); t.mapSeen = this.mapVersion; }
    return o;
  }

  callAct(t) {
    const o = this.obs(t);
    const t0 = process.hrtime.bigint();
    let out;
    try {
      out = t.ctx.__act(JSON.parse(JSON.stringify(o)));
    } catch (e) {
      t.faults++; t.disabled = true; t.error = String(e && e.message || e);
      return;
    }
    const ms = Number(process.hrtime.bigint() - t0) / 1e6;
    t.cpuMs += ms; t.maxCallMs = Math.max(t.maxCallMs, ms); t.calls++;
    if (t.calls > 1) t.maxSteadyMs = Math.max(t.maxSteadyMs || 0, ms);
    (t.callMs || (t.callMs = [])).push(ms);
    if (ms > 200 || t.cpuMs > 10000) { t.faults++; t.disabled = true; t.error = 'cpu'; return; }
    const err = validateResponse(out, t.first);
    if (err) { t.faults++; t.lastInvalid = err; t.first = false; return; }
    if (t.first && out.loadout) t.skill = SKILL_CD[out.loadout] ? out.loadout : 'shield';
    if (t.first && !t.skill) t.skill = 'shield';
    t.first = false;
    t.queue.push(...out.commands.map(c => Object.assign({}, c)));
    t.decisions.push({tick: this.tick, waitOnly: out.commands.length > 0 && out.commands.every(c => c.type === 'wait'),
      fire: out.commands.some(c => c.type === 'fire'), n: out.commands.length});
  }

  reject(t, cmd, why) { t.events.push(['rejected', cmd, why]); }

  execCommands(t) {
    let hullUsed = false, turretUsed = false;
    while (t.queue.length) {
      const c = t.queue[0];
      if (HULL.has(c.type)) {
        if (t.move || hullUsed) break;
        t.queue.shift();
        if (c.type === 'go') {
          const nx = t.cellXY[0] + DIRS4[t.hull][0], ny = t.cellXY[1] + DIRS4[t.hull][1];
          if (!this.pass(nx, ny)) this.reject(t, 'go', 'blocked_terrain');
          else if (this.occupied(nx, ny, t)) this.reject(t, 'go', 'blocked_tank');
          else {
            t.move = {fx: t.cellXY[0], fy: t.cellXY[1], tx: nx, ty: ny, k: 0, n: t.effects.boost > 0 ? 2 : 3};
            t.cellXY = [nx, ny];
          }
          hullUsed = true;
        } else if (c.type === 'turn') {
          t.hull = (t.hull + (c.side === 'right' ? 1 : 3)) & 3;
          if (!(t.effects.boost > 0)) hullUsed = true;
        } else hullUsed = true;
      } else {
        if (turretUsed) break;
        t.queue.shift();
        turretUsed = true;
        if (c.type === 'aim') t.turret = c.dir;
        else if (c.type === 'fire') {
          if (t.ammo < 1) this.reject(t, 'fire', 'no_ammo');
          else if (t.fireCd > 0) this.reject(t, 'fire', 'cooldown');
          else {
            const h = DIRS8[t.turret];
            this.shells.push({id: this.nextId++, x: t.x, y: t.y, dir: t.turret, hx: h[0], hy: h[1], owner: t.seat,
              pierce: t.pierce > 0, bounces: 0, age: 0, cx: Math.floor(t.x), cy: Math.floor(t.y)});
            t.pierce = 0; t.ammo--; t.fireCd = 5; t.firedAt = this.tick;
            if (t.effects.cloak) t.effects.cloak = 0;
            t.shots = (t.shots || 0) + 1;
          }
        } else if (c.type === 'skill') {
          if (t.skillCd > 0) this.reject(t, 'skill', 'cooldown');
          else {
            t.skillCd = SKILL_CD[t.skill] || 120;
            if (t.skill === 'shield') { t.effects.shield = 30; t.shieldHp = 2; }
            else if (t.skill === 'boost') t.effects.boost = 40;
            else if (t.skill === 'cloak') t.effects.cloak = 40;
            else if (t.skill === 'repair') t.hp = Math.min(3, t.hp + 1);
            else if (t.skill === 'pierce') t.pierce = 60;
            t.skillUses = (t.skillUses || 0) + 1;
          }
        } else if (c.type === 'bomb') {
          if (t.bombActive || t.bombCd > 0) this.reject(t, 'bomb', 'cooldown');
          else { this.bombs.push({x: t.cellXY[0], y: t.cellXY[1], fuse: 20, owner: t.seat}); t.bombActive = true; }
        }
      }
    }
  }

  damage(target, amount, by, kind) {
    if (!target.alive) return;
    if (target.effects.spawn_guard > 0) return;
    let dmg = amount;
    if (target.shieldHp > 0 && target.effects.shield > 0) {
      const a = Math.min(target.shieldHp, dmg);
      target.shieldHp -= a; dmg -= a;
      if (target.shieldHp <= 0) target.effects.shield = 0;
    }
    if (dmg <= 0) return;
    target.hp -= dmg;
    target.events.push(['hit_taken', by, dmg]);
    if (by !== null && by !== target.seat) {
      const s = this.tanks[by]; s.dealt += dmg; s.events.push(['hit_dealt', target.seat, dmg]);
    }
    if (target.hp <= 0) (this.pendingKills || (this.pendingKills = [])).push({victim: target, by});
  }

  hitTile(x, y) {
    const t = this.tile(x, y);
    if (t !== 'b' && t !== 'm') return;
    this.dur[y][x]--;
    if (this.dur[y][x] <= 0) { this.grid[y][x] = '.'; this.mapVersion++; }
  }

  stepShells() {
    const dead = new Set();
    for (const s of this.shells) {
      for (let half = 0; half < 2 && !dead.has(s); half++) {
        s.x += s.hx * 0.5; s.y += s.hy * 0.5;
        const cx = Math.floor(s.x), cy = Math.floor(s.y);
        if (cx !== s.cx || cy !== s.cy) {
          const diag = s.hx && s.hy;
          let blockedAt = null;
          if (diag && cx !== s.cx && cy !== s.cy && this.solid(s.cx + s.hx, s.cy) && this.solid(s.cx, s.cy + s.hy)) blockedAt = [s.cx + s.hx, s.cy];
          else if (this.solid(cx, cy)) blockedAt = [cx, cy];
          if (blockedAt) {
            const tt = this.tile(blockedAt[0], blockedAt[1]);
            if (tt === 's' && diag && s.bounces < 2) {
              const hSolid = this.solid(s.cx + s.hx, s.cy), vSolid = this.solid(s.cx, s.cy + s.hy);
              if (hSolid && !vSolid) s.hx = -s.hx;
              else if (vSolid && !hSolid) s.hy = -s.hy;
              else { s.hx = -s.hx; s.hy = -s.hy; }
              s.bounces++;
              s.x = s.cx + 0.5; s.y = s.cy + 0.5;
              s.dir = DIRS8.findIndex(d => d[0] === s.hx && d[1] === s.hy);
              continue;
            }
            if (tt === 'b' || tt === 'm') {
              this.hitTile(blockedAt[0], blockedAt[1]);
              if (s.pierce) { s.pierce = false; s.cx = cx; s.cy = cy; continue; }
            }
            dead.add(s);
            break;
          }
          s.cx = cx; s.cy = cy;
        }
        if (cx < 0 || cy < 0 || cx >= this.size || cy >= this.size) { dead.add(s); break; }
        for (const t of this.tanks) {
          if (!t.alive || (t.seat === s.owner && s.age < 2)) continue;
          if (Math.abs(t.x - s.x) < 0.5 && Math.abs(t.y - s.y) < 0.5) {
            this.damage(t, s.pierce ? 2 : 1, s.owner, 'shell');
            if (s.owner !== t.seat) this.tanks[s.owner].hits = (this.tanks[s.owner].hits || 0) + 1;
            dead.add(s);
            break;
          }
        }
      }
      s.age++;
    }
    for (const a of this.shells) {
      if (dead.has(a)) continue;
      for (const b of this.shells) {
        if (a === b || dead.has(b) || a.owner === b.owner) continue;
        if (Math.abs(a.x - b.x) < 0.5 && Math.abs(a.y - b.y) < 0.5) { dead.add(a); dead.add(b); }
      }
    }
    this.shells = this.shells.filter(s => !dead.has(s));
  }

  stepBombs() {
    for (const b of this.bombs) b.fuse--;
    for (const b of this.bombs.filter(x => x.fuse <= 0)) {
      const cells = [[b.x, b.y]];
      for (const d of DIRS4) {
        for (let k = 1; k <= 2; k++) {
          const x = b.x + d[0] * k, y = b.y + d[1] * k;
          if (this.solid(x, y)) { this.hitTile(x, y); break; }
          cells.push([x, y]);
        }
      }
      for (const t of this.tanks) {
        if (!t.alive) continue;
        const tc = [Math.floor(t.x), Math.floor(t.y)];
        if (cells.some(c => c[0] === tc[0] && c[1] === tc[1])) this.damage(t, 2, b.owner, 'bomb');
      }
      const o = this.tanks[b.owner]; o.bombActive = false; o.bombCd = 40;
    }
    this.bombs = this.bombs.filter(x => x.fuse > 0);
  }

  resolveKills() {
    const list = this.pendingKills || [];
    this.pendingKills = [];
    const byVictim = new Map();
    for (const k of list) {
      if (!byVictim.has(k.victim)) byVictim.set(k.victim, new Set());
      if (k.by !== null && k.by !== k.victim.seat) byVictim.get(k.victim).add(k.by);
    }
    for (const [v, killers] of byVictim) {
      if (!v.alive) continue;
      v.alive = false; v.lives--; v.deaths++; v.queue = []; v.move = null;
      v.effects = {}; v.shieldHp = 0;
      v.deathTicks = (v.deathTicks || []).concat([this.tick]);
      v.events.push(['died', killers.size ? [...killers][0] : null]);
      for (const k of killers) { this.tanks[k].kills++; this.tanks[k].events.push(['kill', v.seat]); }
      if (v.lives > 0) v.respawnAt = this.tick + 30;
      else v.elimTick = this.tick;
    }
  }

  spawnPickups() {
    if (this.tick > 0 && this.tick % 50 === 0 && !this.pickups.some(p => p.kind === 'star')) {
      const free = this.sites.filter(p => !this.pickups.some(q => q.x === p[0] && q.y === p[1]));
      if (free.length) {
        const p = free[Math.floor(this.rand() * free.length)];
        this.pickups.push({id: this.nextId++, kind: 'star', x: p[0], y: p[1]});
      }
    }
    if (this.tick % 150 === 75) {
      const kind = this.supplyFlip++ % 2 === 0 ? 'ammo' : 'repair';
      this.pickups = this.pickups.filter(p => p.kind !== kind);
      for (let tries = 0; tries < 50; tries++) {
        const x = 1 + Math.floor(this.rand() * 9), y = 1 + Math.floor(this.rand() * 9);
        const pts = [[x, y], [20 - y, x], [20 - x, 20 - y], [y, 20 - x]];
        if (pts.every(p => this.pass(p[0], p[1]) && !this.pickups.some(q => q.x === p[0] && q.y === p[1]))) {
          for (const p of pts) this.pickups.push({id: this.nextId++, kind, x: p[0], y: p[1]});
          break;
        }
      }
    }
  }

  collect(t) {
    if (t.move) return;
    const cx = t.cellXY[0], cy = t.cellXY[1];
    for (const p of this.pickups) {
      if (p.x !== cx || p.y !== cy || p.taken) continue;
      if (p.kind === 'star') t.stars++;
      else if (p.kind === 'ammo') t.ammo = 4;
      else if (p.kind === 'repair') t.hp = Math.min(3, t.hp + 1);
      p.taken = true;
      t.events.push(['pickup', p.kind]);
      if (p.kind === 'star') (t.starTicks || (t.starTicks = [])).push(this.tick);
    }
    this.pickups = this.pickups.filter(p => !p.taken);
  }

  stepMoves() {
    for (const t of this.tanks) {
      if (!t.alive || !t.move) continue;
      const m = t.move;
      m.k++;
      const f = m.k / m.n;
      t.x = m.fx + 0.5 + (m.tx - m.fx) * f;
      t.y = m.fy + 0.5 + (m.ty - m.fy) * f;
      if (m.k >= m.n) { t.x = m.tx + 0.5; t.y = m.ty + 0.5; t.move = null; }
    }
  }

  cooldowns() {
    for (const t of this.tanks) {
      if (t.fireCd > 0) t.fireCd--;
      if (t.skillCd > 0) t.skillCd--;
      if (t.bombCd > 0) t.bombCd--;
      if (t.pierce > 0) t.pierce--;
      for (const k of Object.keys(t.effects)) if (t.effects[k] > 0) t.effects[k]--;
      if (!(t.effects.shield > 0)) t.shieldHp = 0;
      if (t.ammo < 4) { t.reload++; if (t.reload >= 12) { t.ammo++; t.reload = 0; } } else t.reload = 0;
    }
  }

  respawns() {
    for (const t of this.tanks) {
      if (t.alive || t.lives <= 0 || t.respawnAt !== this.tick) continue;
      t.alive = true; t.hp = 3; t.ammo = 4; t.x = t.spawn[0] + 0.5; t.y = t.spawn[1] + 0.5; t.cellXY = [t.spawn[0], t.spawn[1]];
      t.effects = {spawn_guard: 20}; t.fireCd = 0; t.queue = []; t.events.push(['respawn', t.spawn[0], t.spawn[1]]);
    }
  }

  run() {
    for (this.tick = 1; this.tick <= this.maxTicks; this.tick++) {
      this.spawnPickups();
      this.respawns();
      for (const t of this.tanks) {
        if (!t.alive || t.disabled) continue;
        if (t.queue.length === 0 && this.tick - t.lastCall >= 2) { t.lastCall = this.tick; this.callAct(t); }
      }
      for (const t of this.tanks) if (t.alive && !t.disabled) this.execCommands(t);
      this.stepMoves();
      for (const t of this.tanks) if (t.alive) this.collect(t);
      this.stepShells();
      this.stepBombs();
      this.resolveKills();
      this.cooldowns();
      for (const t of this.tanks) if (t.alive) {
        t.aliveTicks++;
        if (t.hp === 1) t.hp1Ticks++;
        t.cells.push([this.tick, t.cellXY[0], t.cellXY[1], t.lives]);
      }
      if (this.tanks.filter(t => t.lives > 0).length <= 1) break;
    }
    return this.result();
  }

  result() {
    const order = this.tanks.slice().sort((a, b) =>
      this.score(b) - this.score(a) || b.lives - a.lives || b.hp - a.hp || b.dealt - a.dealt || (b.elimTick || 1e9) - (a.elimTick || 1e9));
    const place = {};
    order.forEach((t, i) => { place[t.seat] = i + 1; });
    return this.tanks.map(t => {
      let longest = 0, runStart = null, last = null;
      for (const [tk, x, y, lv] of t.cells) {
        if (last && last[0] === x && last[1] === y && lv >= 1) { longest = Math.max(longest, tk - runStart); }
        else runStart = tk;
        last = [x, y];
      }
      const dec = t.decisions.length || 1;
      return {
        seat: t.seat, name: t.name, place: place[t.seat], score: this.score(t), kills: t.kills, stars: t.stars,
        deaths: t.deaths, lives: t.lives, early: (t.deathTicks || []).filter(x => x < 400).length,
        waitPct: 100 * t.decisions.filter(d => d.waitOnly).length / dec, fires: t.decisions.filter(d => d.fire).length,
        shots: t.shots || 0, hits: t.hits || 0, idle: longest, faults: t.faults, error: t.error, cpuMs: t.cpuMs,
        hp1Ticks: t.hp1Ticks || 0, aliveTicks: t.aliveTicks || 0,
        maxCallMs: t.maxCallMs, maxSteadyMs: t.maxSteadyMs || 0, callMs: t.callMs || [], calls: t.calls, skill: t.skill, skillUses: t.skillUses || 0,
      };
    });
  }
}

module.exports = {Engine, loadBot};
