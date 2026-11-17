// tank v10 front end: observation -> belief -> features and options -> scores -> commands.
//
// One file, no imports. Training runs it under Node (tank/sim/host.js), deployment under
// QuickJS with the weights embedded by tank/v10/export.py. Everything between the official
// observation and the returned packet is here, so what is trained is what is shipped.
// The dimensions in SPEC are read by the Python side; tank/v10/spec.json is a checked copy.
//
// All work is done in a canonical frame: the map is rotated so that the own spawn corner is
// corner 0 (top left). Only `aim` carries an absolute direction and is rotated back.
var TankV10 = (function () {
  "use strict";

  var WIN = 9, WR = 4, NCELL = 81, TERR = 7, OVER = 6;
  var ROW_OVER = NCELL * TERR, ROW_CAT = ROW_OVER + NCELL * OVER;
  var C_HULL = 0, C_TURRET = 4, C_LOADOUT = 12, C_HP = 17, C_LIVES = 21, C_AMMO = 27, C_MOVE = 32, C_SKILL = 35, C_BOMB = 38, C_GUARD = 41, C_SHIELD = 43;
  var ROWS = ROW_CAT + 46;
  var DENSE = 80, F = 26, G = 24, HMAX = 12, TMAX = 12, H = 64, MAXA = 128;
  var REC = 2 + MAXA + DENSE + 1 + HMAX * F + 1 + TMAX * F + 7;
  var LAB = 3;  // per labelled decision: hull option bit mask, turret option bit mask, flags
  var SKILLS = ["shield", "boost", "cloak", "repair", "pierce"];
  var LABELS = ["star", "ammo", "repair", "rival", "away", "safe", "dodge"];
  var LAYOUT = [
    ["E", ROWS * H], ["Wd", H * DENSE], ["b0", H], ["W1", H * H], ["b1", H],
    ["Wh", G * H], ["bh", G], ["Wt", G * H], ["bt", G],
    ["Woh", G * F], ["Wot", G * F], ["wh", G], ["wt", G], ["Wu", 2 * H], ["bu", 2]
  ];
  var NPARAM = 0, OFF = {};
  for (var li = 0; li < LAYOUT.length; li++) { OFF[LAYOUT[li][0]] = NPARAM; NPARAM += LAYOUT[li][1]; }
  var O_E = OFF.E, O_WD = OFF.Wd, O_B0 = OFF.b0, O_W1 = OFF.W1, O_B1 = OFF.b1, O_WH = OFF.Wh, O_BH = OFF.bh, O_WT = OFF.Wt, O_BT = OFF.bt;
  var O_WOH = OFF.Woh, O_WOT = OFF.Wot, O_WHS = OFF.wh, O_WTS = OFF.wt, O_WU = OFF.Wu, O_BU = OFF.bu;

  var SPEC = {
    version: "tank-v10.0", rows: ROWS, dense: DENSE, optF: F, optG: G, hullMax: HMAX, turMax: TMAX, hidden: H,
    maxActive: MAXA, rec: REC, layout: LAYOUT, params: NPARAM, skills: SKILLS, labels: LABELS, window: WIN,
    labelCols: LAB, labelFlags: { hull: 1, aim: 2, beyond: 4, unavailable: 8, turnOnly: 16, fireDropped: 32, fireUnavailable: 64 }
  };

  var HDX = [0, 1, 0, -1], HDY = [-1, 0, 1, 0];
  var TDX = [0, 1, 1, 1, 0, -1, -1, -1], TDY = [-1, -1, 0, 1, 1, 1, 0, -1];
  var STEEL = 6, MEMORY = 40, RAY_HALF = 48, SHELL_HALF = 24;

  function tileCode(ch) {
    return ch === "." ? 1 : ch === "g" ? 2 : ch === "w" ? 3 : ch === "b" ? 4 : ch === "m" ? 5 : 6;
  }

  function decode(b64) {
    var T = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", lut = {}, i;
    for (i = 0; i < 64; i++) lut[T.charAt(i)] = i;
    var len = b64.length;
    while (len > 0 && b64.charAt(len - 1) === "=") len--;
    var nb = Math.floor(len * 3 / 4), bytes = new Uint8Array(nb), acc = 0, bits = 0, p = 0;
    for (i = 0; i < len; i++) {
      acc = ((acc << 6) | lut[b64.charAt(i)]) & 0xffff; bits += 6;
      if (bits >= 8) { bits -= 8; bytes[p++] = (acc >> bits) & 255; }
    }
    return new Float32Array(bytes.buffer, 0, nb >> 2);
  }

  function mulberry32(a) {
    return function () {
      a = (a + 0x6d2b79f5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function clip(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }
  function turnsTo(hull, d) { var t = (d - hull) & 3; return t === 3 ? 1 : t; }
  function wx(S, x, y) { var k = S.k; return k === 0 ? x : k === 1 ? y : k === 2 ? S.n - 1 - x : S.n - 1 - y; }
  function wy(S, x, y) { var k = S.k; return k === 0 ? y : k === 1 ? S.n - 1 - x : k === 2 ? S.n - 1 - y : x; }

  function Rival() {
    this.seen = -1000; this.x = 0; this.y = 0; this.dx = 0; this.dy = 0; this.hp = 3; this.tur = 0; this.moving = 0;
    this.shield = 0; this.boost = 0; this.guard = 0; this.alive = 1; this.deadAt = -1000; this.vis = 0; this.known = 0;
    this.points = 0; this.lives = 0;
  }

  function State(W, opts) {
    this.W = W;
    this.sample = opts.mode === "sample";
    this.temp = opts.temperature || 1;
    this.maxTicks = opts.maxTicks || 1200;
    this.loadout = SKILLS.indexOf(opts.loadout) >= 0 ? opts.loadout : "shield";
    this.rand = opts.seed === undefined || opts.seed === null ? null : mulberry32(opts.seed >>> 0);
    this.n = 0; this.k = 0; this.seat = -1; this.ready = false;
    this.grid = null; this.dMe = null; this.dStar = null; this.dAmmo = null; this.dRep = null; this.dRiv = null; this.dSafe = null;
    this.queue = null; this.shellT = null; this.bombT = null; this.aimable = null; this.aimed = null;
    this.mem = [new Rival(), new Rival(), new Rival()];
    this.aimedBy = new Int32Array(3);
    this.lastHit = -1000; this.lastHitSlot = -1;
    this.rayCell = new Int32Array(RAY_HALF); this.rayStep = new Int32Array(RAY_HALF); this.rayB = new Int32Array(RAY_HALF);
    this.rayEnd = 0; this.rayBounces = 0; this.rayLen = 0;
    this.active = new Int32Array(MAXA); this.nActive = 0;
    this.dense = new Float32Array(DENSE);
    this.hf = new Float32Array(HMAX * F); this.tf = new Float32Array(TMAX * F); this.rayF = new Float32Array(8 * F);
    this.hDir = new Int32Array(HMAX); this.tKind = new Int32Array(TMAX); this.tDir = new Int32Array(TMAX);
    this.base = new Int32Array(4); this.prio = new Float64Array(8); this.order = new Int32Array(8);
    this.nH = 0; this.nT = 0;
    this.h0 = new Float64Array(H); this.h1 = new Float64Array(H); this.ctx = new Float64Array(G); this.gsel = new Float64Array(G);
    this.score = new Float64Array(HMAX > TMAX ? HMAX : TMAX);
    this.logp = 0;
    this.mx = 0; this.my = 0; this.mc = 0; this.hull = 0; this.tur = 0; this.moving = 0; this.frac = 0; this.tick = 0;
    this.star = -1; this.starD = -1; this.race = 0; this.nVis = 0; this.nAmmo = 0; this.nRep = 0; this.nForeign = 0;
    this.rec = opts.trace ? new Float32Array(REC * 256) : null; this.nRec = 0;
    this.lab = opts.trace ? new Float32Array(LAB * 256) : null; this.nLab = 0;
    // Scratch for one option score, and the column copies used by the forward pass.
    this.lin = new Float64Array(G);
    this.C = packColumns(W);
  }

  function initSeat(S, o) {
    var n = o.size, c = o.me.cell, half = n / 2, m = n * n;
    S.n = n; S.seat = o.me.seat;
    S.k = c[0] < half ? (c[1] < half ? 0 : 3) : (c[1] < half ? 1 : 2);
    S.grid = new Uint8Array(m);
    S.dMe = new Int16Array(m); S.dStar = new Int16Array(m); S.dAmmo = new Int16Array(m); S.dRep = new Int16Array(m);
    S.dRiv = new Int16Array(m); S.dSafe = new Int16Array(m); S.queue = new Int32Array(m);
    S.shellT = new Int16Array(m); S.bombT = new Int16Array(m); S.aimable = new Uint8Array(m); S.aimed = new Uint8Array(m);
    S.ready = true;
  }

  function loadMap(S, rows) {
    var n = S.n, grid = S.grid;
    for (var y = 0; y < n; y++) {
      var row = rows[y];
      for (var x = 0; x < n; x++) grid[wy(S, x, y) * n + wx(S, x, y)] = tileCode(row.charAt(x));
    }
  }

  function bfs(grid, n, D, queue, count) {
    var head = 0, tail = count, last = n * n - n;
    while (head < tail) {
      var c = queue[head++], d = D[c] + 1, x = c % n, nb;
      if (x > 0) { nb = c - 1; if (D[nb] < 0 && grid[nb] <= 2) { D[nb] = d; queue[tail++] = nb; } }
      if (x < n - 1) { nb = c + 1; if (D[nb] < 0 && grid[nb] <= 2) { D[nb] = d; queue[tail++] = nb; } }
      if (c >= n) { nb = c - n; if (D[nb] < 0 && grid[nb] <= 2) { D[nb] = d; queue[tail++] = nb; } }
      if (c < last) { nb = c + n; if (D[nb] < 0 && grid[nb] <= 2) { D[nb] = d; queue[tail++] = nb; } }
    }
  }

  function multiSource(S, D) {
    var m = S.n * S.n, q = 0, queue = S.queue;
    for (var i = 0; i < m; i++) if (D[i] === 0) queue[q++] = i;
    if (q) bfs(S.grid, S.n, D, queue, q);
  }

  // A shell path in doubled coordinates with the terrain rules of the official text (section 13):
  // cell centres passed, the half-step and the ricochet count at each.
  function trace(S, X, Y, d, maxHalf) {
    var grid = S.grid, n = S.n, rayCell = S.rayCell, rayStep = S.rayStep, rayB = S.rayB;
    var dx = TDX[d], dy = TDY[d], b = 0, cnt = 0, s, end = 0;
    for (s = 1; s <= maxHalf; s++) {
      X += dx; Y += dy;
      if ((X & 1) && (Y & 1)) { rayCell[cnt] = (Y >> 1) * n + (X >> 1); rayStep[cnt] = s; rayB[cnt] = b; cnt++; }
      var fx = (2 * X + dx) >> 2, fy = (2 * Y + dy) >> 2, bx = (2 * X - dx) >> 2, by = (2 * Y - dy) >> 2;
      if (fx === bx && fy === by) continue;
      var diag = dx !== 0 && dy !== 0, t1, t2 = 0;
      if (grid[fy * n + fx] >= 4) t1 = grid[fy * n + fx];
      else if (diag && grid[by * n + fx] >= 4 && grid[fy * n + bx] >= 4) { t1 = grid[by * n + fx]; t2 = grid[fy * n + bx]; }
      else continue;
      if (t1 !== STEEL && t2 !== STEEL) { end = 1; break; }
      if (!diag || b >= 2) { end = 2; break; }
      var sx = grid[by * n + fx] >= 4, sy = grid[fy * n + bx] >= 4;
      if (sx && !sy) dx = -dx; else if (sy && !sx) dy = -dy; else { dx = -dx; dy = -dy; }
      b++;
    }
    S.rayEnd = end; S.rayBounces = b; S.rayLen = s > maxHalf ? maxHalf : s;
    return cnt;
  }

  function overlay(S, cell, kind) {
    var n = S.n, ox = cell % n - S.mx + WR, oy = ((cell / n) | 0) - S.my + WR;
    if (ox >= 0 && ox < WIN && oy >= 0 && oy < WIN && S.nActive < MAXA - 12) S.active[S.nActive++] = ROW_OVER + (oy * WIN + ox) * OVER + kind;
  }

  function shellDanger(S, cell) { var t = S.shellT[cell]; return t ? clip(1 - (t - 1) / 8, 0.05, 1) : 0; }
  function bombDanger(S, cell) { var t = S.bombT[cell]; return t ? (21 - t) / 21 : 0; }

  function step(S, D, wantLess) {
    var grid = S.grid, n = S.n, me = S.mc, best = -1, bt = 99, here = D[me];
    if (here < 0) return -1;
    for (var d = 0; d < 4; d++) {
      var nb = me + HDX[d] + HDY[d] * n;
      if (grid[nb] > 2 || D[nb] < 0) continue;
      if (wantLess ? D[nb] !== here - 1 : D[nb] <= here) continue;
      var t = turnsTo(S.hull, d);
      if (t < bt) { bt = t; best = d; }
    }
    return best;
  }

  // Belief update, distance fields, sparse rows and dense values.
  function observe(S, o) {
    var n = S.n, m = n * n, me = o.me, tick = o.tick, grid = S.grid, mem = S.mem, seat = S.seat, k = S.k;
    var i, j, d, s, c, r;
    var mx = wx(S, me.cell[0], me.cell[1]), my = wy(S, me.cell[0], me.cell[1]), mc = my * n + mx;
    var hull = (me.hull - k) & 3, tur = (me.turret - 2 * k) & 7, moving = me.moving ? 1 : 0;
    var eff = me.effects || {};
    S.mx = mx; S.my = my; S.mc = mc; S.hull = hull; S.tur = tur; S.moving = moving; S.tick = tick;
    S.frac = Math.abs(me.x - 0.5 - me.cell[0]) + Math.abs(me.y - 0.5 - me.cell[1]);

    var board = o.board;
    for (i = 0; i < 4; i++) {
      var row = board[i];
      if (row[0] === seat) continue;
      r = mem[((row[0] - seat) & 3) - 1];
      if (r.alive && !row[3]) { r.deadAt = tick; r.seen = -1000; }
      r.alive = row[3] ? 1 : 0; r.points = row[1]; r.lives = row[2]; r.vis = 0;
    }
    var rivals = o.rivals, nVis = 0;
    for (i = 0; i < rivals.length; i++) {
      var rv = rivals[i];
      r = mem[((rv.seat - seat) & 3) - 1];
      r.vis = 1; r.seen = tick; nVis++;
      r.x = wx(S, rv.cell[0], rv.cell[1]); r.y = wy(S, rv.cell[0], rv.cell[1]);
      r.hp = rv.hp; r.tur = (rv.turret - 2 * k) & 7; r.moving = rv.moving ? 1 : 0;
      var re = rv.effects || {};
      r.shield = re.shield ? 1 : 0; r.boost = re.boost ? 1 : 0; r.guard = re.spawn_guard ? 1 : 0;
      r.dx = r.x; r.dy = r.y;
      if (rv.moving) {
        var rh = (rv.hull - k) & 3;
        var ahead = (rv.x - 0.5 - rv.cell[0]) * HDX[rv.hull] + (rv.y - 0.5 - rv.cell[1]) * HDY[rv.hull];
        if (ahead > 1e-6) { r.dx = r.x + HDX[rh]; r.dy = r.y + HDY[rh]; }
      }
    }
    S.nVis = nVis;
    var ev = o.events || [];
    for (i = 0; i < ev.length; i++) {
      if (ev[i][0] === "hit_taken") { S.lastHit = tick; S.lastHitSlot = ev[i][1] === seat ? -1 : ((ev[i][1] - seat) & 3) - 1; }
    }

    var dMe = S.dMe, dStar = S.dStar, dAmmo = S.dAmmo, dRep = S.dRep, dRiv = S.dRiv, dSafe = S.dSafe;
    var shellT = S.shellT, bombT = S.bombT, aimable = S.aimable, aimed = S.aimed, active = S.active, queue = S.queue;
    dMe.fill(-1); dStar.fill(-1); dAmmo.fill(-1); dRep.fill(-1); dRiv.fill(-1); dSafe.fill(-1);
    shellT.fill(0); bombT.fill(0); aimable.fill(0); aimed.fill(0);

    var na = 0;
    for (j = 0; j < WIN; j++) for (i = 0; i < WIN; i++) {
      var gx = mx - WR + i, gy = my - WR + j;
      active[na++] = (j * WIN + i) * TERR + (gx >= 0 && gx < n && gy >= 0 && gy < n ? grid[gy * n + gx] : 0);
    }
    S.nActive = na;

    var star = -1, nAmmo = 0, nRep = 0, pk = o.pickups;
    for (i = 0; i < pk.length; i++) {
      var px = Math.floor(pk[i][1]), py = Math.floor(pk[i][2]);
      c = wy(S, px, py) * n + wx(S, px, py);
      if (pk[i][0] === "star") { star = c; overlay(S, c, 0); }
      else if (pk[i][0] === "ammo") { dAmmo[c] = 0; nAmmo++; overlay(S, c, 1); }
      else { dRep[c] = 0; nRep++; overlay(S, c, 2); }
    }
    S.star = star; S.nAmmo = nAmmo; S.nRep = nRep;
    dMe[mc] = 0; queue[0] = mc; bfs(grid, n, dMe, queue, 1);
    if (star >= 0) { dStar[star] = 0; queue[0] = star; bfs(grid, n, dStar, queue, 1); }
    if (nAmmo) multiSource(S, dAmmo);
    if (nRep) multiSource(S, dRep);

    var bombs = o.bombs;
    for (i = 0; i < bombs.length; i++) {
      var bx = Math.floor(bombs[i][0]), by = Math.floor(bombs[i][1]), fuse = bombs[i][2];
      var bcx = wx(S, bx, by), bcy = wy(S, bx, by);
      c = bcy * n + bcx; overlay(S, c, 3);
      if (!bombT[c] || fuse < bombT[c]) bombT[c] = fuse;
      for (d = 0; d < 4; d++) for (s = 1; s <= 2; s++) {
        c = (bcy + HDY[d] * s) * n + bcx + HDX[d] * s;
        if (grid[c] >= 4) break;
        if (!bombT[c] || fuse < bombT[c]) bombT[c] = fuse;
      }
    }
    var shells = o.shells, nForeign = 0, rayCell = S.rayCell, rayStep = S.rayStep;
    for (i = 0; i < shells.length; i++) {
      var sh = shells[i];
      if (sh[3] === seat) continue;
      nForeign++;
      var SX = Math.round(2 * sh[0]), SY = Math.round(2 * sh[1]);
      var X = k === 0 ? SX : k === 1 ? SY : k === 2 ? 2 * n - SX : 2 * n - SY;
      var Y = k === 0 ? SY : k === 1 ? 2 * n - SX : k === 2 ? 2 * n - SY : SX;
      if ((X & 1) && (Y & 1)) shellT[(Y >> 1) * n + (X >> 1)] = 1;
      var cnt = trace(S, X, Y, (sh[2] - 2 * k) & 7, SHELL_HALF);
      for (j = 0; j < cnt; j++) { var tt = (rayStep[j] + 1) >> 1; c = rayCell[j]; if (!shellT[c] || tt < shellT[c]) shellT[c] = tt; }
    }
    S.nForeign = nForeign;

    var aimedBy = S.aimedBy, q = 0;
    aimedBy[0] = 0; aimedBy[1] = 0; aimedBy[2] = 0;
    for (s = 0; s < 3; s++) {
      r = mem[s];
      r.known = r.alive && tick - r.seen <= MEMORY ? 1 : 0;
      if (!r.known) continue;
      c = r.y * n + r.x;
      overlay(S, c, r.vis ? 4 : 5);
      if (dRiv[c] < 0) { dRiv[c] = 0; queue[q++] = c; }
      if (!r.vis) continue;
      for (d = 0; d < 8; d++) {
        var ax = r.x, ay = r.y;
        for (;;) {
          ax += TDX[d]; ay += TDY[d];
          // the border is steel on every official map; the bounds keep a context that never saw a map from looping
          if (ax < 0 || ay < 0 || ax >= n || ay >= n) break;
          c = ay * n + ax;
          if (grid[c] >= 4) break;
          aimable[c]++;
          if (d === r.tur) { aimed[c]++; if (c === mc) aimedBy[s] = 1; }
        }
      }
    }
    if (q) bfs(grid, n, dRiv, queue, q);
    if (nVis && aimable[mc]) {
      for (i = 0; i < m; i++) if (grid[i] <= 2 && !aimable[i]) dSafe[i] = 0;
      multiSource(S, dSafe);
    }

    var skill = me.skill || S.loadout, skillIdx = SKILLS.indexOf(skill);
    na = S.nActive;
    active[na++] = ROW_CAT + C_HULL + hull;
    active[na++] = ROW_CAT + C_TURRET + tur;
    active[na++] = ROW_CAT + C_LOADOUT + (skillIdx < 0 ? 0 : skillIdx);
    active[na++] = ROW_CAT + C_HP + clip(me.hp, 0, 3);
    active[na++] = ROW_CAT + C_LIVES + clip(me.lives, 0, 5);
    active[na++] = ROW_CAT + C_AMMO + clip(me.ammo, 0, 4);
    active[na++] = ROW_CAT + C_MOVE + (moving ? (S.frac > 0.5 ? 1 : 2) : 0);
    active[na++] = ROW_CAT + C_SKILL + (eff[skill] ? 2 : me.skillCd > 0 ? 1 : 0);
    active[na++] = ROW_CAT + C_BOMB + (me.bombActive ? 1 : me.bombCd > 0 ? 2 : 0);
    active[na++] = ROW_CAT + C_GUARD + (eff.spawn_guard ? 1 : 0);
    active[na++] = ROW_CAT + C_SHIELD + clip(me.shieldHp || 0, 0, 2);
    S.nActive = na;

    var dense = S.dense, maxTicks = S.maxTicks, half = (n - 1) / 2, best = -1e9, sum = 0, rank = 0, myPts = me.score, myLives = me.lives;
    dense[0] = tick / maxTicks; dense[1] = (maxTicks - tick) / maxTicks;
    dense[2] = (tick % 50) / 50; dense[3] = (tick % 150) / 150;
    dense[4] = mx / (n - 1); dense[5] = my / (n - 1); dense[6] = (Math.abs(mx - half) + Math.abs(my - half)) / n;
    dense[7] = me.fireCd / 5; dense[8] = me.reload / 12; dense[9] = me.skillCd / 150; dense[10] = me.bombCd / 40;
    dense[11] = (eff.shield || 0) / 30; dense[12] = (eff.boost || 0) / 40; dense[13] = (eff.cloak || 0) / 40;
    dense[14] = (eff.pierce || 0) / 60; dense[15] = (eff.spawn_guard || 0) / 20;
    dense[16] = myPts / 30; dense[17] = myLives / 3;
    var nearStar = -1;
    for (s = 0; s < 3; s++) {
      r = mem[s];
      dense[18 + 3 * s] = r.points / 30; dense[19 + 3 * s] = r.lives / 3; dense[20 + 3 * s] = r.alive;
      if (r.points > best) best = r.points;
      sum += r.points;
      if (r.points > myPts || (r.points === myPts && r.lives > myLives)) rank++;
      var b0 = 30 + 12 * s;
      c = r.y * n + r.x;
      dense[b0] = r.vis; dense[b0 + 1] = r.known;
      dense[b0 + 2] = r.known ? clip((r.x - mx) / 8, -2.5, 2.5) : 0;
      dense[b0 + 3] = r.known ? clip((r.y - my) / 8, -2.5, 2.5) : 0;
      dense[b0 + 4] = r.known && dMe[c] >= 0 ? Math.min(dMe[c] / 20, 2) : 2;
      dense[b0 + 5] = r.known ? r.hp / 3 : 0;
      dense[b0 + 6] = r.vis && r.shield ? 1 : 0; dense[b0 + 7] = r.vis && r.boost ? 1 : 0; dense[b0 + 8] = r.vis && r.guard ? 1 : 0;
      dense[b0 + 9] = r.known ? (tick - r.seen) / MEMORY : 1;
      dense[b0 + 10] = aimedBy[s];
      dense[b0 + 11] = r.alive ? 0 : clip((r.deadAt + 30 - tick) / 30, 0, 1);
      if (r.known && star >= 0 && dStar[c] >= 0 && (nearStar < 0 || dStar[c] < nearStar)) nearStar = dStar[c];
    }
    dense[27] = rank / 3; dense[28] = clip((myPts - best) / 10, -3, 3); dense[29] = clip((myPts - sum / 3) / 10, -3, 3);
    var starD = star >= 0 ? dStar[mc] : -1;
    var race = starD >= 0 && nearStar >= 0 ? clip((nearStar - starD) / 10, -1, 1) : starD >= 0 ? 1 : 0;
    S.starD = starD; S.race = race;
    dense[66] = star >= 0 ? 1 : 0; dense[67] = starD >= 0 ? Math.min(starD / 20, 2) : 2; dense[68] = race;
    dense[69] = nAmmo ? 1 : 0; dense[70] = dAmmo[mc] >= 0 ? Math.min(dAmmo[mc] / 20, 2) : 2;
    dense[71] = nRep ? 1 : 0; dense[72] = dRep[mc] >= 0 ? Math.min(dRep[mc] / 20, 2) : 2;
    dense[73] = shellDanger(S, mc); dense[74] = nForeign / 12; dense[75] = bombDanger(S, mc);
    dense[76] = aimable[mc] / 3; dense[77] = moving;
    dense[78] = Math.min((tick - S.lastHit) / 20, 1);
    dense[79] = tick - S.lastHit <= 6 && S.lastHitSlot >= 0 && !mem[S.lastHitSlot].vis ? 1 : 0;
  }

  function hullOption(S, dir) {
    var n = S.n, mc = S.mc, hf = S.hf, mem = S.mem, t = dir < 0 ? mc : mc + HDX[dir] + HDY[dir] * n, f = S.nH * F, a;
    for (a = 0; a < F; a++) hf[f + a] = 0;
    S.hDir[S.nH] = dir;
    if (dir < 0) hf[f] = 1; else { hf[f + 1] = turnsTo(S.hull, dir) / 2; hf[f + 24] = HDX[dir]; hf[f + 25] = HDY[dir]; }
    hf[f + 2] = S.moving;
    hf[f + 3] = S.grid[t] === 2 ? 1 : 0;
    hf[f + 4] = t === S.star ? 1 : 0;
    hf[f + 5] = S.dAmmo[t] === 0 || S.dRep[t] === 0 ? 1 : 0;
    if (dir >= 0) for (a = 0; a < 3; a++) if (mem[a].vis && (mem[a].y * n + mem[a].x === t || mem[a].dy * n + mem[a].dx === t)) hf[f + 6] = 1;
    hf[f + 7] = shellDanger(S, t); hf[f + 8] = bombDanger(S, t);
    hf[f + 9] = S.aimed[t] / 3; hf[f + 10] = S.aimable[t] / 3;
    if (dir >= 0) {
      if (S.dStar[mc] >= 0 && S.dStar[t] >= 0) hf[f + 11] = S.dStar[mc] - S.dStar[t];
      if (S.dAmmo[mc] >= 0 && S.dAmmo[t] >= 0) hf[f + 12] = S.dAmmo[mc] - S.dAmmo[t];
      if (S.dRep[mc] >= 0 && S.dRep[t] >= 0) hf[f + 13] = S.dRep[mc] - S.dRep[t];
      if (S.dRiv[mc] >= 0 && S.dRiv[t] >= 0) hf[f + 14] = S.dRiv[mc] - S.dRiv[t];
    }
    return S.nH++;
  }

  function labelled(S, label, dir, length, margin) {
    var hf = S.hf, src = S.base[dir] * F, f = S.nH * F;
    for (var a = 0; a < F; a++) hf[f + a] = hf[src + a];
    hf[f + 15 + label] = 1; hf[f + 22] = Math.min(length / 20, 2); hf[f + 23] = margin;
    S.hDir[S.nH++] = dir;
  }

  // Wait, a step in each open direction, then labelled copies of the step that starts a route.
  function hullOptions(S) {
    var n = S.n, mc = S.mc, grid = S.grid, base = S.base, d;
    S.nH = 0;
    hullOption(S, -1);
    for (d = 0; d < 4; d++) base[d] = grid[mc + HDX[d] + HDY[d] * n] <= 2 ? hullOption(S, d) : -1;
    if (S.starD > 0 && (d = step(S, S.dStar, true)) >= 0) labelled(S, 0, d, S.starD, S.race);
    if (S.dAmmo[mc] > 0 && (d = step(S, S.dAmmo, true)) >= 0) labelled(S, 1, d, S.dAmmo[mc], 0);
    if (S.dRep[mc] > 0 && (d = step(S, S.dRep, true)) >= 0) labelled(S, 2, d, S.dRep[mc], 0);
    if (S.dRiv[mc] > 1 && (d = step(S, S.dRiv, true)) >= 0) labelled(S, 3, d, S.dRiv[mc], 0);
    if (S.dRiv[mc] >= 0 && (d = step(S, S.dRiv, false)) >= 0) labelled(S, 4, d, S.dRiv[mc], 0);
    if (S.dSafe[mc] > 0 && (d = step(S, S.dSafe, true)) >= 0) labelled(S, 5, d, S.dSafe[mc], 0);
    if (S.shellT[mc]) {
      var bd = -1, bv = shellDanger(S, mc) - 1e-9;
      for (d = 0; d < 4; d++) if (base[d] >= 0) {
        var v = shellDanger(S, mc + HDX[d] + HDY[d] * n) + turnsTo(S.hull, d) * 1e-3;
        if (v < bv) { bv = v; bd = d; }
      }
      if (bd >= 0) labelled(S, 6, bd, 0, 0);
    }
  }

  function turretOption(S, kind, dir) {
    var tf = S.tf, rayF = S.rayF, f = S.nT * F, src = dir * F;
    for (var a = 0; a < F; a++) tf[f + a] = rayF[src + a];
    tf[f + kind] = 1; S.tKind[S.nT] = kind; S.tDir[S.nT] = dir; S.nT++;
  }

  // Hold, fire now, and for the directions with the most to shoot at: aim, or aim then fire.
  function turretOptions(S, me) {
    var n = S.n, mc = S.mc, mem = S.mem, tick = S.tick, tur = S.tur, rayF = S.rayF, prio = S.prio, order = S.order;
    var rayCell = S.rayCell, rayStep = S.rayStep, rayB = S.rayB, eff = me.effects || {};
    var i, j, d, s, c, r;
    // A shell leaves from the nearest cell: the start cell during the first half of a move.
    var ownB = S.moving ? mc - HDX[S.hull] - HDY[S.hull] * n : mc;
    var fc = S.moving && S.frac > 0.5 + 1e-9 ? ownB : mc, fxc = fc % n, fyc = (fc / n) | 0;
    for (i = 0; i < 8 * F; i++) rayF[i] = 0;
    for (d = 0; d < 8; d++) {
      var f8 = d * F, cells = trace(S, 2 * fxc + 1, 2 * fyc + 1, d, RAY_HALF), found = 0, p = 0;
      rayF[f8 + 4] = Math.min((d - tur) & 7, (tur - d) & 7) / 4;
      for (j = 0; j < cells; j++) {
        c = rayCell[j];
        if (rayB[j] > 0 && (c === mc || c === ownB)) rayF[f8 + 17] = 1;
        if (found) continue;
        for (s = 0; s < 3; s++) {
          r = mem[s];
          if (!r.known) continue;
          var onCell = r.y * n + r.x === c, onDest = r.vis && r.moving && r.dy * n + r.dx === c;
          if (!onCell && !onDest) continue;
          if (r.vis) {
            if (onCell) rayF[f8 + 5] = 1;
            if (onDest) rayF[f8 + 11] = 1;
            rayF[f8 + 6] = Math.min(rayStep[j] / 20, 2.4); rayF[f8 + 7] = r.hp / 3;
            rayF[f8 + 8] = r.shield || r.guard ? 1 : 0; rayF[f8 + 9] = r.moving; rayF[f8 + 10] = rayB[j] / 2;
            p = 3 - rayB[j] * 0.5 + (r.shield || r.guard ? 0 : 0.25);
          } else {
            rayF[f8 + 15] = 1; rayF[f8 + 16] = (tick - r.seen) / MEMORY; rayF[f8 + 6] = Math.min(rayStep[j] / 20, 2.4);
            p = 2 - (tick - r.seen) / MEMORY;
          }
          rayF[f8 + 12 + s] = 1; found = 1;
          break;
        }
      }
      rayF[f8 + 18] = S.rayEnd === 1 ? 1 : 0; rayF[f8 + 19] = Math.min(S.rayLen / 20, 2.4); rayF[f8 + 20] = S.rayBounces / 2;
      rayF[f8 + 21] = me.ammo / 4; rayF[f8 + 22] = eff.pierce ? 1 : 0; rayF[f8 + 23] = me.fireCd / 5;
      rayF[f8 + 24] = TDX[d]; rayF[f8 + 25] = TDY[d];
      prio[d] = p + (S.rayEnd === 1 ? 0.5 : 0) - rayF[f8 + 4] * 0.1;
    }
    var canFire = me.ammo > 0 && me.fireCd === 0, canFireNext = me.ammo > 0 && me.fireCd <= 1, no = 0;
    for (d = 0; d < 8; d++) if (d !== tur) {
      for (i = no++; i > 0 && prio[order[i - 1]] < prio[d]; i--) order[i] = order[i - 1];
      order[i] = d;
    }
    S.nT = 0;
    turretOption(S, 0, tur);
    if (canFire) turretOption(S, 1, tur);
    var per = canFireNext ? 5 : 7;
    for (i = 0; i < per; i++) turretOption(S, 2, order[i]);
    if (canFireNext) for (i = 0; i < per && S.nT < TMAX; i++) turretOption(S, 3, order[i]);
  }

  // QuickJS charges for every trip of a JavaScript loop. The shipped blob stays row-major,
  // the layout torch trains. Once per match the dense matrices are copied so a product
  // walks inputs: one scaled add across an output row per live input, unrolled by 8, and
  // a zero input is skipped. The active embedding rows are summed in locals, eight outputs
  // at a time. Each output still adds its inputs from first to last, so the sum is the
  // row-wise dot and the bytes of h0, h1 and the option scores do not move.
  function axpy8(y, W, base, s, n) {
    var j;
    for (j = 0; j < n; j += 8) {
      y[j] += s * W[base + j]; y[j + 1] += s * W[base + j + 1];
      y[j + 2] += s * W[base + j + 2]; y[j + 3] += s * W[base + j + 3];
      y[j + 4] += s * W[base + j + 4]; y[j + 5] += s * W[base + j + 5];
      y[j + 6] += s * W[base + j + 6]; y[j + 7] += s * W[base + j + 7];
    }
  }

  // Eight outputs stay in locals across every active row, then land once. Per output the
  // adds are still in active-row order, so this is the same sum as adding each row in place.
  function sumRows(h0, W, active, nActive) {
    var j, i, b, a0, a1, a2, a3, a4, a5, a6, a7;
    for (j = 0; j < H; j += 8) {
      a0 = h0[j]; a1 = h0[j + 1]; a2 = h0[j + 2]; a3 = h0[j + 3];
      a4 = h0[j + 4]; a5 = h0[j + 5]; a6 = h0[j + 6]; a7 = h0[j + 7];
      for (i = 0; i < nActive; i++) {
        b = O_E + active[i] * H + j;
        a0 += W[b]; a1 += W[b + 1]; a2 += W[b + 2]; a3 += W[b + 3];
        a4 += W[b + 4]; a5 += W[b + 5]; a6 += W[b + 6]; a7 += W[b + 7];
      }
      h0[j] = a0; h0[j + 1] = a1; h0[j + 2] = a2; h0[j + 3] = a3;
      h0[j + 4] = a4; h0[j + 5] = a5; h0[j + 6] = a6; h0[j + 7] = a7;
    }
  }

  function columns(W, off, rows, cols) {
    var dst = new Float64Array(rows * cols), r, c, b;
    for (r = 0; r < rows; r++) {
      b = off + r * cols;
      for (c = 0; c < cols; c++) dst[c * rows + r] = W[b + c];
    }
    return dst;
  }

  function packColumns(W) {
    if ((H & 7) || (G & 7)) throw new Error("tank v10: the unrolled product needs H and G divisible by 8");
    return {
      Wd: columns(W, O_WD, H, DENSE), W1: columns(W, O_W1, H, H),
      Wh: columns(W, O_WH, G, H), Wt: columns(W, O_WT, G, H),
      Woh: columns(W, O_WOH, G, F), Wot: columns(W, O_WOT, G, F)
    };
  }

  function trunk(W, C, active, nActive, dense, h0, h1) {
    var i, j, s;
    for (j = 0; j < H; j++) h0[j] = W[O_B0 + j];
    sumRows(h0, W, active, nActive);
    for (i = 0; i < DENSE; i++) { s = dense[i]; if (s !== 0) axpy8(h0, C.Wd, i * H, s, H); }
    for (j = 0; j < H; j++) h0[j] = h0[j] > 0 ? h0[j] : 0;
    for (j = 0; j < H; j++) h1[j] = W[O_B1 + j];
    for (i = 0; i < H; i++) { s = h0[i]; if (s !== 0) axpy8(h1, C.W1, i * H, s, H); }
    for (j = 0; j < H; j++) h1[j] = h1[j] > 0 ? h1[j] : 0;
  }

  function context(W, Wc, bc, h1, ctx) {
    var g, i, s;
    for (g = 0; g < G; g++) ctx[g] = W[bc + g];
    for (i = 0; i < H; i++) { s = h1[i]; if (s !== 0) axpy8(ctx, Wc, i * G, s, G); }
  }

  function scores(Wc, W, wo, ctx, feats, count, score, tmp) {
    var o, g, i, s, sc, f;
    for (o = 0; o < count; o++) {
      f = o * F;
      for (g = 0; g < G; g++) tmp[g] = ctx[g];
      for (i = 0; i < F; i++) { s = feats[f + i]; if (s !== 0) axpy8(tmp, Wc, i * G, s, G); }
      sc = 0;
      for (g = 0; g < G; g++) if (tmp[g] > 0) sc += W[wo + g] * tmp[g];
      score[o] = sc;
    }
  }

  function embedding(Wc, ctx, feats, o, into) {
    var f = o * F, g, i, s;
    for (g = 0; g < G; g++) into[g] = ctx[g];
    for (i = 0; i < F; i++) { s = feats[f + i]; if (s !== 0) axpy8(into, Wc, i * G, s, G); }
    for (g = 0; g < G; g++) into[g] = into[g] > 0 ? into[g] : 0;
  }

  function pick(S, count) {
    var score = S.score, top = -1e30, arg = 0, i, z = 0;
    for (i = 0; i < count; i++) if (score[i] > top) { top = score[i]; arg = i; }
    if (!S.sample) return arg;
    for (i = 0; i < count; i++) { score[i] = Math.exp((score[i] - top) / S.temp); z += score[i]; }
    var u = (S.rand === null ? Math.random() : S.rand()) * z, run = 0, ch = count - 1;
    for (i = 0; i < count; i++) { run += score[i]; if (u < run) { ch = i; break; } }
    S.logp += Math.log(score[ch] / z);
    return ch;
  }

  function coin(S, legal, logit) {
    if (!legal) return 0;
    if (!S.sample) return logit > 0 ? 1 : 0;
    var pr = 1 / (1 + Math.exp(-logit / S.temp)), yes = (S.rand === null ? Math.random() : S.rand()) < pr ? 1 : 0;
    S.logp += Math.log(yes ? pr : 1 - pr);
    return yes;
  }

  function record(S, aH, aT, skillLegal, useSkill, bombLegal, useBomb) {
    if ((S.nRec + 1) * REC > S.rec.length) { var bigger = new Float32Array(S.rec.length * 2); bigger.set(S.rec); S.rec = bigger; }
    var rec = S.rec, p = S.nRec * REC, i, na = S.nActive, active = S.active, dense = S.dense, hf = S.hf, tf = S.tf, nh = S.nH * F, nt = S.nT * F;
    rec[p] = S.tick; rec[p + 1] = na;
    for (i = 0; i < MAXA; i++) rec[p + 2 + i] = i < na ? active[i] : -1;
    p += 2 + MAXA;
    for (i = 0; i < DENSE; i++) rec[p + i] = dense[i];
    p += DENSE;
    rec[p++] = S.nH;
    for (i = 0; i < HMAX * F; i++) rec[p + i] = i < nh ? hf[i] : 0;
    p += HMAX * F;
    rec[p++] = S.nT;
    for (i = 0; i < TMAX * F; i++) rec[p + i] = i < nt ? tf[i] : 0;
    p += TMAX * F;
    rec[p] = aH; rec[p + 1] = aT; rec[p + 2] = skillLegal; rec[p + 3] = useSkill; rec[p + 4] = bombLegal; rec[p + 5] = useBomb; rec[p + 6] = S.logp;
    S.nRec++;
  }

  function decide(S, o, debug) {
    if (!S.ready) initSeat(S, o);
    if (o.map) loadMap(S, o.map);
    var me = o.me, W = S.W, i;
    observe(S, o);
    hullOptions(S);
    turretOptions(S, me);

    S.logp = 0;
    trunk(W, S.C, S.active, S.nActive, S.dense, S.h0, S.h1);
    context(W, S.C.Wh, O_BH, S.h1, S.ctx);
    scores(S.C.Woh, W, O_WHS, S.ctx, S.hf, S.nH, S.score, S.lin);
    var aH = pick(S, S.nH);
    // the turret context is told which hull option was taken
    embedding(S.C.Woh, S.ctx, S.hf, aH, S.gsel);
    context(W, S.C.Wt, O_BT, S.h1, S.ctx);
    for (i = 0; i < G; i++) S.ctx[i] += S.gsel[i];
    scores(S.C.Wot, W, O_WTS, S.ctx, S.tf, S.nT, S.score, S.lin);
    var aT = pick(S, S.nT);
    var u0 = W[O_BU], u1 = W[O_BU + 1], h1 = S.h1;
    for (i = 0; i < H; i++) { u0 += W[O_WU + i] * h1[i]; u1 += W[O_WU + H + i] * h1[i]; }
    var skillLegal = me.skillCd === 0 ? 1 : 0, bombLegal = !me.bombActive && me.bombCd === 0 ? 1 : 0;
    var useSkill = coin(S, skillLegal, u0), useBomb = coin(S, bombLegal, u1);

    // One crew and one hull command run per tick, so the two lists are interleaved. While the
    // tank moves a hull command at the head would hold everything behind it: crew goes first.
    var crew = [], hullCmds = [], out = [], kind = S.tKind[aT], d = S.hDir[aH];
    if (useSkill) crew.push({ type: "skill" });
    if (kind >= 2) crew.push({ type: "aim", dir: (S.tDir[aT] + 2 * S.k) & 7 });
    if (kind === 1 || kind === 3) crew.push({ type: "fire" });
    if (useBomb) crew.push({ type: "bomb" });
    if (d >= 0) {
      var turns = (d - S.hull) & 3;
      if (turns === 3) hullCmds.push({ type: "turn", side: "left" });
      else for (i = 0; i < turns; i++) hullCmds.push({ type: "turn", side: "right" });
      hullCmds.push({ type: "go" });
    }
    if (S.moving) out = crew.concat(hullCmds);
    else for (i = 0; i < crew.length || i < hullCmds.length; i++) { if (i < crew.length) out.push(crew[i]); if (i < hullCmds.length) out.push(hullCmds[i]); }

    if (S.rec !== null) record(S, aH, aT, skillLegal, useSkill, bombLegal, useBomb);
    debug.nH = S.nH; debug.nT = S.nT; debug.aH = aH; debug.aT = aT; debug.hullDir = d; debug.turretKind = kind; debug.turretDir = S.tDir[aT];
    debug.skill = useSkill; debug.bomb = useBomb; debug.rot = S.k; debug.nActive = S.nActive; debug.logp = S.logp;
    var packet = { commands: out };
    if (o.first) packet.loadout = S.loadout;
    return packet;
  }

  // The options that another strategy's packet corresponds to, for fitting this actor to
  // recorded decisions (probe.py, clones.py). Same front end as decide(); no network pass.
  // One step is read from the packet: the first move with the turns before it, the first aim
  // and fire, skill, bomb. Every option that says the same thing is in the mask (a route label
  // repeats a plain step). Flags mark what the option list cannot say: 1 the move is not on
  // offer, 2 the aim direction is not on offer, 4 commands beyond one step, 8 skill or bomb sent
  // while unavailable, 16 turns without a move, 32 aim kept but its fire dropped, 64 fire sent
  // with no shot available.
  function label(S, o, packet) {
    if (!S.ready) initSeat(S, o);
    if (o.map) loadMap(S, o.map);
    var me = o.me, cmds = (packet && packet.commands) || [], i, c;
    // the loadout is named in the first packet; until the engine reports it, the features use that name
    if (o.first && packet && SKILLS.indexOf(packet.loadout) >= 0) S.loadout = packet.loadout;
    observe(S, o);
    hullOptions(S);
    turretOptions(S, me);
    var dir = S.hull, go = -1, turned = 0, aim = -1, fire = 0, skill = 0, bomb = 0, flags = 0;
    for (i = 0; i < cmds.length; i++) {
      c = cmds[i];
      if (!c) continue;
      if (c.type === "turn") { if (go < 0) { dir = (dir + (c.side === "left" ? 3 : 1)) & 3; turned = 1; } else flags |= 4; }
      else if (c.type === "go") { if (go < 0) go = dir; else flags |= 4; }
      else if (c.type === "aim") { if (aim < 0 && !fire) aim = (c.dir - 2 * S.k) & 7; else flags |= 4; }
      else if (c.type === "fire") { if (!fire) fire = 1; else flags |= 4; }
      else if (c.type === "skill") skill = 1;
      else if (c.type === "bomb") bomb = 1;
    }
    var hMask = 0, tMask = 0, aH = 0, aT = 0;
    if (go >= 0) for (i = S.nH - 1; i >= 0; i--) if (S.hDir[i] === go) { hMask |= 1 << i; aH = i; }
    if (hMask === 0) { if (go >= 0) flags |= 1; else if (turned) flags |= 16; hMask = 1; }
    var kind = aim >= 0 && aim !== S.tur ? (fire ? 3 : 2) : fire;
    for (i = S.nT - 1; i >= 0; i--) if (S.tKind[i] === kind && (kind < 2 || S.tDir[i] === aim)) { tMask |= 1 << i; aT = i; }
    if (tMask === 0 && kind === 3) {
      for (i = 0; i < S.nT; i++) if (S.tKind[i] === 2 && S.tDir[i] === aim) { tMask = 1 << i; aT = i; flags |= 32; break; }
    }
    if (tMask === 0) { flags |= kind === 1 ? 64 : 2; tMask = 1; }
    var skillLegal = me.skillCd === 0 ? 1 : 0, bombLegal = !me.bombActive && me.bombCd === 0 ? 1 : 0;
    if ((skill && !skillLegal) || (bomb && !bombLegal)) flags |= 8;
    S.logp = 0;
    record(S, aH, aT, skillLegal, skill && skillLegal ? 1 : 0, bombLegal, bomb && bombLegal ? 1 : 0);
    if ((S.nLab + 1) * LAB > S.lab.length) { var bigger = new Float32Array(S.lab.length * 2); bigger.set(S.lab); S.lab = bigger; }
    S.lab[S.nLab * LAB] = hMask; S.lab[S.nLab * LAB + 1] = tMask; S.lab[S.nLab * LAB + 2] = flags;
    S.nLab++;
    return flags;
  }

  function create(weights, opts) {
    opts = opts || {};
    var W = typeof weights === "string" ? decode(weights) : weights;
    if (!W || W.length !== NPARAM) throw new Error("tank v10: expected " + NPARAM + " weights, got " + (W ? W.length : "none"));
    var S = new State(W, opts), strict = !!opts.strict;
    var stats = { calls: 0, errors: 0, lastError: "" }, debug = {};

    function act(o) {
      stats.calls++;
      if (strict) return decide(S, o, debug);
      try {
        return decide(S, o, debug);
      } catch (e) {
        // An exception would forfeit the seat for the rest of the match (official section 9).
        stats.errors++; stats.lastError = String((e && e.message) || e);
        var packet = { commands: [] };
        if (o && o.first) packet.loadout = S.loadout;
        return packet;
      }
    }

    function take() {
      var out = S.rec === null ? new Float32Array(0) : S.rec.slice(0, S.nRec * REC);
      S.nRec = 0;
      return out;
    }

    function takeLabels() {
      var out = S.lab === null ? new Float32Array(0) : S.lab.slice(0, S.nLab * LAB);
      S.nLab = 0;
      return out;
    }

    return { act: act, take: take, stats: stats, debug: debug, takeLabels: takeLabels,
             label: function (o, packet) { if (S.rec === null) throw new Error("tank v10: label() needs opts.trace"); return label(S, o, packet); } };
  }

  return { SPEC: SPEC, create: create, decode: decode };
})();

// Entry point. V10_WEIGHTS (base64 float32, or a Float32Array bound by the training host) and
// V10_OPTS are defined ahead of this file by export.py or by the host. v10_reset starts a new
// match in the same context, which lets the training host keep compiled code warm.
var __v10 = null;
function v10_reset(opts) {
  __v10 = TankV10.create(V10_WEIGHTS, opts || (typeof V10_OPTS === "undefined" ? {} : V10_OPTS));
  return true;
}
function act(o) {
  if (__v10 === null) v10_reset(null);
  return __v10.act(o);
}
function v10_take() { return __v10 === null ? new Float32Array(0) : __v10.take(); }
function v10_info() { return __v10 === null ? null : { stats: __v10.stats, debug: __v10.debug }; }
function v10_spec() { return TankV10.SPEC; }
function v10_label(o, packet) { if (__v10 === null) v10_reset(null); return __v10.label(o, packet); }
function v10_take_labels() { return __v10 === null ? new Float32Array(0) : __v10.takeLabels(); }
if (typeof module !== "undefined" && module.exports) module.exports = TankV10;
