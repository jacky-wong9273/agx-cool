// Shared v8 policy runtime. Training's features.py / actions.py are the schema;
// this file is the AGX drop-in. Parity tests keep the two on the same numbers.
// WEIGHTS, LOADOUT, FIRE_GUARD, and ENGINE are injected by the exporter above this file.

var HEAD4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
var HEAD8 = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];
var LOADOUT_NAMES = ["shield", "boost", "pierce", "cloak"];
var TILES = [".", "g", "w", "s", "b", "m"];
var EVENT_KINDS = ["hit_taken", "hit_dealt", "pickup", "died", "respawn", "kill", "rejected"];
var MAX_TICKS = 1200, MAX_HP = 3, MAX_AMMO = 4, FIRE_CD = 5, SKILL_CD = 120, RELOAD = 12;
var LIVES = 3, BOMB_CD = 40, SHIELD_TIME = 30, SHIELD_HP = 2, CLOAK_TIME = 40;
var BOOST_TIME = 40, GUARD_TIME = 20, PIERCE_TIME = 60, BOMB_FUSE = 20;
var CELL_UNITS = 6, SPEED_NORMAL = 2, SPEED_BOOST = 3;
var FEAT_KILLS = 10, FEAT_STARS = 10, FEAT_SCORE = 60;
var RIVAL_SLOTS = 3, PICKUP_SLOTS = 8, SHELL_SLOTS = 6, BOMB_SLOTS = 4, MAP_R = 2;
var MAX_BOUNCES = 2, GUARD_STEPS = 63;
// A net trained on the v8.2 engine keeps its encoding (features.effect_times)
// and move mask (actions.blocked_cell).
var ENGINE_V82 = typeof ENGINE !== "undefined" && ENGINE === "v8.2";
if (ENGINE_V82) { CLOAK_TIME = 30; BOOST_TIME = 30; PIERCE_TIME = 30; }

function effectOf(effects, key) {
  if (!effects) return 0;
  var v = effects[key];
  return v ? +v : 0;
}

function cheb(ax, ay, bx, by) {
  var dx = ax - bx, dy = ay - by;
  if (dx < 0) dx = -dx;
  if (dy < 0) dy = -dy;
  return dx > dy ? dx : dy;
}

function encodeObs(obs) {
  var size = +obs.size || 21;
  var me = obs.me || {};
  var mx = +me.x, my = +me.y;
  var cell = me.cell || [Math.floor(mx), Math.floor(my)];
  var cx = +cell[0], cy = +cell[1];
  var effects = me.effects || {};
  var skill = me.skill || "";
  var center = obs.center || [size / 2, size / 2];
  var rows = obs.map || null;
  var v = [];
  v.push((+obs.tick || 0) / MAX_TICKS);
  for (var li = 0; li < LOADOUT_NAMES.length; li++) v.push(skill === LOADOUT_NAMES[li] ? 1 : 0);
  v.push(mx / size, my / size, (+me.hull || 0) / 3, (+me.turret || 0) / 7);
  v.push((+me.hp || 0) / MAX_HP, (+me.ammo || 0) / MAX_AMMO, (+me.fireCd || 0) / FIRE_CD);
  v.push((+me.skillCd || 0) / SKILL_CD, (+me.reload || 0) / RELOAD, (+me.lives || 0) / LIVES);
  v.push(me.moving ? 1 : 0, (+me.bombCd || 0) / BOMB_CD, me.bombActive ? 1 : 0);
  v.push(effectOf(effects, "shield") / SHIELD_TIME, (+me.shieldHp || 0) / SHIELD_HP);
  v.push(effectOf(effects, "cloak") / CLOAK_TIME, effectOf(effects, "boost") / BOOST_TIME);
  v.push(effectOf(effects, "spawn_guard") / GUARD_TIME);
  var pierce = effectOf(effects, "pierce") / PIERCE_TIME;
  if (me.pierce && pierce < 1) pierce = 1;
  v.push(pierce);
  v.push((+me.kills || 0) / FEAT_KILLS, (+me.stars || 0) / FEAT_STARS, (+me.deaths || 0) / LIVES);
  v.push((+me.score || 0) / FEAT_SCORE, ((+center[0]) - mx) / size, ((+center[1]) - my) / size);

  var rivals = [];
  var rawR = obs.rivals || [];
  for (var i = 0; i < rawR.length; i++) {
    var r = rawR[i];
    var rx = +r.x, ry = +r.y;
    rivals.push([cheb(mx, my, rx, ry), +r.seat || 0, r, rx, ry]);
  }
  rivals.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
  for (var rs = 0; rs < RIVAL_SLOTS; rs++) {
    if (rs >= rivals.length) { for (var z = 0; z < 13; z++) v.push(0); continue; }
    var item = rivals[rs];
    r = item[2]; rx = item[3]; ry = item[4];
    var ef = r.effects || {};
    var rc = r.cell || [Math.floor(rx), Math.floor(ry)];
    v.push(1, (rx - mx) / size, (ry - my) / size, (+r.hull || 0) / 3, (+r.turret || 0) / 7);
    v.push((+r.hp || 0) / MAX_HP, r.moving ? 1 : 0);
    v.push(effectOf(ef, "shield") / SHIELD_TIME, effectOf(ef, "cloak") / CLOAK_TIME);
    v.push(effectOf(ef, "boost") / BOOST_TIME, effectOf(ef, "spawn_guard") / GUARD_TIME);
    v.push(effectOf(ef, "pierce") / PIERCE_TIME);
    v.push(cheb(+rc[0], +rc[1], cx, cy) / size);
  }

  var picks = [];
  var rawP = obs.pickups || [];
  for (i = 0; i < rawP.length; i++) {
    var p = rawP[i];
    var px, py, kind;
    if (p && p.kind !== undefined && !p.length) { px = +p.x; py = +p.y; kind = p.kind; }
    else { kind = p[0]; px = +p[1]; py = +p[2]; }
    picks.push([cheb(mx, my, px, py), kind, px, py]);
  }
  picks.sort(function (a, b) { return a[0] - b[0]; });
  for (var ps = 0; ps < PICKUP_SLOTS; ps++) {
    if (ps >= picks.length) { for (z = 0; z < 6; z++) v.push(0); continue; }
    kind = picks[ps][1]; px = picks[ps][2]; py = picks[ps][3];
    v.push(1, kind === "star" ? 1 : 0, kind === "repair" ? 1 : 0, kind === "ammo" ? 1 : 0, (px - mx) / size, (py - my) / size);
  }

  var shells = [];
  var mySeat = +me.seat || 0;
  var rawS = obs.shells || [];
  for (i = 0; i < rawS.length; i++) {
    var s = rawS[i];
    var sx, sy, direc, owner;
    if (s && s.dir !== undefined && s.length === undefined) { sx = +s.x; sy = +s.y; direc = +s.dir; owner = +s.owner; }
    else { sx = +s[0]; sy = +s[1]; direc = +s[2]; owner = +s[3]; }
    shells.push([cheb(mx, my, sx, sy), sx, sy, direc, owner]);
  }
  shells.sort(function (a, b) { return a[0] - b[0]; });
  for (var ss = 0; ss < SHELL_SLOTS; ss++) {
    if (ss >= shells.length) { for (z = 0; z < 7; z++) v.push(0); continue; }
    sx = shells[ss][1]; sy = shells[ss][2]; direc = shells[ss][3]; owner = shells[ss][4];
    var h = (direc >= 0 && direc <= 7) ? HEAD8[direc] : [0, 0];
    var closing = (h[0] * (mx - sx) + h[1] * (my - sy)) / (size > 0 ? size : 1);
    v.push(1, (sx - mx) / size, (sy - my) / size, h[0], h[1], owner === mySeat ? 0 : 1, closing);
  }

  var bombs = [];
  var rawB = obs.bombs || [];
  for (i = 0; i < rawB.length; i++) {
    var b = rawB[i];
    var bx, by, fuse;
    if (b && b.fuse !== undefined && b.length === undefined) { bx = +b.x; by = +b.y; fuse = +b.fuse; }
    else { bx = +b[0]; by = +b[1]; fuse = +b[2]; }
    bombs.push([cheb(mx, my, bx, by), bx, by, fuse]);
  }
  bombs.sort(function (a, b) { return a[0] - b[0]; });
  for (var bs = 0; bs < BOMB_SLOTS; bs++) {
    if (bs >= bombs.length) { for (z = 0; z < 4; z++) v.push(0); continue; }
    v.push(1, (bombs[bs][1] - mx) / size, (bombs[bs][2] - my) / size, bombs[bs][3] / BOMB_FUSE);
  }

  var side = MAP_R * 2 + 1;
  if (!rows) {
    for (z = 0; z < side * side * TILES.length; z++) v.push(0);
  } else {
    for (var dy = -MAP_R; dy <= MAP_R; dy++) {
      for (var dx = -MAP_R; dx <= MAP_R; dx++) {
        var x = cx + dx, y = cy + dy;
        var ch = "s";
        if (y >= 0 && y < rows.length && x >= 0 && x < rows[y].length) ch = rows[y].charAt(x);
        var idx = 3;
        for (var ti = 0; ti < TILES.length; ti++) if (TILES[ti] === "s") idx = ti;
        for (var tj = 0; tj < TILES.length; tj++) if (TILES[tj] === ch) idx = tj;
        for (ti = 0; ti < TILES.length; ti++) v.push(ti === idx ? 1 : 0);
      }
    }
  }

  var boardMap = {};
  var rawBoard = obs.board || [];
  for (i = 0; i < rawBoard.length; i++) {
    var row = rawBoard[i];
    if (row.seat !== undefined && row.length === undefined) boardMap[row.seat] = row;
    else boardMap[row[0]] = { score: row[1], lives: row[2], alive: row[3] };
  }
  for (var seat = 0; seat < 4; seat++) {
    var br = boardMap[seat] || { score: 0, lives: 0, alive: 0 };
    var sc = br.score !== undefined ? +br.score : 0;
    var lv = br.lives !== undefined ? +br.lives : 0;
    var al = br.alive ? 1 : 0;
    v.push(sc / FEAT_SCORE, lv / LIVES, al, seat === mySeat ? 1 : 0);
  }
  var happened = {};
  for (i = 0; i < EVENT_KINDS.length; i++) happened[EVENT_KINDS[i]] = 0;
  var evs = obs.events || [];
  for (i = 0; i < evs.length; i++) {
    var kind = evs[i].type !== undefined && evs[i].length === undefined ? evs[i].type : evs[i][0];
    if (happened[kind] !== undefined) happened[kind] = 1;
  }
  for (i = 0; i < EVENT_KINDS.length; i++) v.push(happened[EVENT_KINDS[i]]);
  return v;
}

function cellOf(obs) {
  var me = obs.me;
  if (me.cell) return [me.cell[0] | 0, me.cell[1] | 0];
  return [Math.floor(+me.x), Math.floor(+me.y)];
}

// actions.blocked_cell: a rival holds its cell and, mid-move, the cell it left.
// On the v8.2 engine: a rival's cell only, and bombs block.
function blockedCell(obs, x, y) {
  var rows = obs.map;
  var size = +obs.size || (rows ? rows.length : 0);
  if (x < 0 || y < 0 || x >= size || y >= size) return true;
  if (!rows) return true;
  var ch = rows[y].charAt(x);
  if (ch !== "." && ch !== "g") return true;
  var rivals = obs.rivals || [];
  for (var i = 0; i < rivals.length; i++) {
    var r = rivals[i];
    var rc = r.cell || [Math.floor(+r.x), Math.floor(+r.y)];
    var rx = rc[0] | 0, ry = rc[1] | 0;
    if (rx === x && ry === y) return true;
    if (r.moving && !ENGINE_V82) {
      var d = HEAD4[(((+r.hull || 0) % 4) + 4) % 4];
      if (rx - d[0] === x && ry - d[1] === y) return true;
    }
  }
  if (ENGINE_V82) {
    var bombs = obs.bombs || [];
    for (i = 0; i < bombs.length; i++) {
      var b = bombs[i];
      var bx = b.length === undefined ? +b.x : +b[0];
      var by = b.length === undefined ? +b.y : +b[1];
      if (Math.floor(bx) === x && Math.floor(by) === y) return true;
    }
  }
  return false;
}

function legalMasks(obs) {
  var me = obs.me;
  var c = cellOf(obs);
  var move = [1];
  for (var face = 0; face < 4; face++) {
    move.push(blockedCell(obs, c[0] + HEAD4[face][0], c[1] + HEAD4[face][1]) ? 0 : 1);
  }
  var fire = [1, ((+me.ammo || 0) >= 1 && (+me.fireCd || 0) <= 0) ? 1 : 0];
  var util = [1, (+me.skillCd || 0) <= 0 ? 1 : 0, ((+me.bombCd || 0) <= 0 && !me.bombActive) ? 1 : 0];
  var aim = [1, 1, 1, 1, 1, 1, 1, 1];
  var bombOk = (+me.bombCd || 0) <= 0 && !me.bombActive;
  var bomb = [1, bombOk ? 1 : 0];
  var cast = [1, (+me.skillCd || 0) <= 0 ? 1 : 0];
  return { move: move, aim: aim, fire: fire, util: util, bomb: bomb, cast: cast };
}

// tank/v8/ricochet.py, one cell of shell flight on static terrain.
function tileOf(rows, x, y) {
  if (!rows || y < 0 || x < 0 || y >= rows.length) return "s";
  var row = rows[y];
  if (typeof row !== "string" || x >= row.length) return "s";
  return row.charAt(x);
}

function solidTile(ch) {
  return ch === "s" || ch === "b" || ch === "m";
}

function dirOf(dx, dy) {
  for (var i = 0; i < 8; i++) if (HEAD8[i][0] === dx && HEAD8[i][1] === dy) return i;
  return 0;
}

// [x, y, dir, bounces, outcome, struckX, struckY]. outcome 0 fly, 1 bounce,
// 2 stop. struck is only set on a stop that hit a tile.
function shellStep(rows, x, y, d, b) {
  var dx = HEAD8[d][0], dy = HEAD8[d][1];
  var ax = x + dx, ay = y + dy;
  var a = tileOf(rows, ax, ay), aSolid = solidTile(a);
  if (dx === 0 || dy === 0) {
    if (aSolid) return [x, y, d, b, 2, ax, ay];
    return [ax, ay, d, b, 0];
  }
  var xt = tileOf(rows, x + dx, y), yt = tileOf(rows, x, y + dy);
  var xSolid = solidTile(xt), ySolid = solidTile(yt);
  if (!aSolid && !(xSolid && ySolid)) return [ax, ay, d, b, 0];
  var steel = aSolid ? a === "s" : (xt === "s" || yt === "s");
  if (!steel || b >= MAX_BOUNCES) return aSolid ? [x, y, d, b, 2, ax, ay] : [x, y, d, b, 2];
  if (aSolid && xSolid && !ySolid) return [x, y + dy, dirOf(-dx, dy), b + 1, 1];
  if (aSolid && ySolid && !xSolid) return [x + dx, y, dirOf(dx, -dy), b + 1, 1];
  return [x, y, dirOf(-dx, -dy), b + 1, 1];
}

function openedRows(rows, x, y) {
  var out = rows.slice();
  out[y] = out[y].substring(0, x) + "." + out[y].substring(x + 1);
  return out;
}

function breakable(ch) {
  return ch === "b" || ch === "m";
}

// ricochet.squeeze_sides: X and Y when a diagonal stops between two breakables.
function squeezeSides(rows, x, y, d) {
  var dx = HEAD8[d][0], dy = HEAD8[d][1];
  if (!dx || !dy || solidTile(tileOf(rows, x + dx, y + dy))) return [];
  if (breakable(tileOf(rows, x + dx, y)) && breakable(tileOf(rows, x, y + dy))) return [[x + dx, y], [x, y + dy]];
  return [];
}

// A pierce shell breaks through the first brick or mound it would stop on,
// or both sides of a squeeze.
function fireHazard(rows, cx, cy, d, foot, pierce) {
  var first = shellStep(rows, cx, cy, d, 0);
  if (first[4] === 2 && first.length > 5 && tileOf(rows, first[5], first[6]) === "s") return true;
  var x = cx, y = cy, b = 0;
  for (var k = 0; k < GUARD_STEPS; k++) {
    var st = shellStep(rows, x, y, d, b);
    if (st[4] === 2) {
      if (!pierce) break;
      if (st.length > 5) {
        if (!breakable(tileOf(rows, st[5], st[6]))) break;
        rows = openedRows(rows, st[5], st[6]);
        x = st[5]; y = st[6];
      } else {
        var sides = squeezeSides(rows, x, y, d);
        if (!sides.length) break;
        for (var s = 0; s < sides.length; s++) rows = openedRows(rows, sides[s][0], sides[s][1]);
        x += HEAD8[d][0]; y += HEAD8[d][1];
      }
      pierce = false;
    } else {
      x = st[0]; y = st[1]; d = st[2]; b = st[3];
    }
    if (b > 0) {
      for (var i = 0; i < foot.length; i++) if (foot[i][0] === x && foot[i][1] === y) return true;
    }
  }
  return false;
}

function guardOn() {
  return typeof FIRE_GUARD !== "undefined" && FIRE_GUARD === true;
}

function floorDiv(a, b) {
  return Math.floor(a / b);
}

// actions._shot_cells: where the fire can leave from. The hull center's cell
// at the fire tick (the one being entered on a boundary); fire waits a tick
// behind an aim and one more behind a skill or bomb while a move slides on.
function shotCells(obs, aim) {
  var me = obs.me, dest = cellOf(obs), x = me.x, y = me.y;
  if (!me.moving || typeof x !== "number" || typeof y !== "number" || !isFinite(x) || !isFinite(y)) return [dest];
  var d = HEAD4[(((+me.hull || 0) % 4) + 4) % 4], dx = d[0], dy = d[1];
  var half = CELL_UNITS / 2;
  var left = Math.round(CELL_UNITS * Math.abs(dx ? dest[0] + 0.5 - x : dest[1] + 0.5 - y));
  var boost = effectOf(me.effects, "boost");
  var speed = boost > 0 ? SPEED_BOOST : SPEED_NORMAL;
  var wait = (aim === undefined || ((aim % 8) + 8) % 8 === ((+me.turret || 0) % 8)) ? 0 : 1;
  var out = [];
  for (var delay = wait; delay <= wait + 1; delay++) {
    var r = Math.max(0, left - delay * speed), cell;
    if (r === 0) cell = dest;
    else {
      var ux = dest[0] * CELL_UNITS + half - dx * r, uy = dest[1] * CELL_UNITS + half - dy * r;
      cell = [floorDiv(2 * ux + dx, 2 * CELL_UNITS), floorDiv(2 * uy + dy, 2 * CELL_UNITS)];
    }
    var seen = false;
    for (var i = 0; i < out.length; i++) if (out[i][0] === cell[0] && out[i][1] === cell[1]) seen = true;
    if (!seen) out.push(cell);
  }
  return out;
}

// actions.guarded_fire: no fire when the shot is a dud on steel or its path,
// after a bounce, enters the shot's cell, this cell, or the move's cell.
function guardedFire(obs, move, aim, fire) {
  if (!fire[1] || !obs.map) return fire;
  var origins = shotCells(obs, aim);
  var c = cellOf(obs);
  var foot = origins.slice();
  foot.push(c);
  if (move >= 1 && move <= 4) foot.push([c[0] + HEAD4[move - 1][0], c[1] + HEAD4[move - 1][1]]);
  var d = ((aim % 8) + 8) % 8;
  for (var i = 0; i < origins.length; i++) {
    if (fireHazard(obs.map, origins[i][0], origins[i][1], d, foot, obs.me.pierce === true)) return [1, 0];
  }
  return fire;
}

function turnCommands(hull, face) {
  var cmds = [];
  var h = ((hull % 4) + 4) % 4;
  face = ((face % 4) + 4) % 4;
  for (var k = 0; k < 4 && h !== face; k++) {
    if ((face - h + 4) % 4 === 3) { cmds.push({ type: "turn", side: "left" }); h = (h + 3) % 4; }
    else { cmds.push({ type: "turn", side: "right" }); h = (h + 1) % 4; }
  }
  return cmds;
}

function commandsFromHeads(obs, move, aim, fire, util) {
  var me = obs.me;
  var legal = legalMasks(obs);
  move |= 0; aim |= 0; fire |= 0; util |= 0;
  if (move < 0 || move > 4 || !legal.move[move]) move = 0;
  if (aim < 0 || aim > 7) aim = (+me.turret || 0) % 8;
  if (guardOn()) legal.fire = guardedFire(obs, move, aim, legal.fire);
  if (fire < 0 || fire > 1 || !legal.fire[fire]) fire = 0;
  if (util < 0 || util > 2 || !legal.util[util]) util = 0;
  var cmds = [];
  if (util === 1) cmds.push({ type: "skill" });
  else if (util === 2) cmds.push({ type: "bomb" });
  if (aim !== (+me.turret || 0)) cmds.push({ type: "aim", dir: aim });
  if (fire === 1) cmds.push({ type: "fire" });
  if (move === 0) cmds.push({ type: "wait" });
  else {
    var face = move - 1;
    var turns = turnCommands(+me.hull || 0, face);
    for (var i = 0; i < turns.length; i++) cmds.push(turns[i]);
    var c = cellOf(obs);
    if (blockedCell(obs, c[0] + HEAD4[face][0], c[1] + HEAD4[face][1])) cmds.push({ type: "wait" });
    else cmds.push({ type: "go" });
  }
  if (cmds.length > 16) cmds = cmds.slice(0, 16);
  var safe = [];
  var hull = +me.hull || 0;
  var pos = cellOf(obs);
  for (i = 0; i < cmds.length && safe.length < 16; i++) {
    var cmd = cmds[i];
    if (cmd.type === "aim") {
      if (typeof cmd.dir !== "number" || cmd.dir < 0 || cmd.dir > 7) continue;
    }
    if (cmd.type === "go") {
      var d = HEAD4[((hull % 4) + 4) % 4];
      if (blockedCell(obs, pos[0] + d[0], pos[1] + d[1])) { safe.push({ type: "wait" }); continue; }
    }
    if (cmd.type === "turn") {
      if (cmd.side === "left") hull = (hull + 3) % 4;
      else if (cmd.side === "right") hull = (hull + 1) % 4;
      else continue;
    }
    safe.push(cmd);
  }
  if (!safe.length) safe = [{ type: "wait" }];
  return safe;
}

function commandsFromSplit(obs, move, aim, fire, bomb, cast) {
  var util = cast === 1 ? 1 : (bomb === 1 ? 2 : 0);
  var cmds = commandsFromHeads(obs, move, aim, fire, util);
  if (cast === 1 && bomb === 1) {
    var rest = [];
    for (var i = 0; i < cmds.length; i++) if (cmds[i].type !== "skill") rest.push(cmds[i]);
    cmds = [{ type: "skill" }, { type: "bomb" }].concat(rest);
    if (cmds.length > 16) cmds = cmds.slice(0, 16);
  }
  return cmds;
}

function argmaxMasked(arr, mask) {
  var best = -Infinity, bi = 0, saw = false;
  for (var i = 0; i < arr.length; i++) {
    if (mask && !mask[i]) continue;
    if (!isFinite(arr[i])) return -1;
    if (!saw || arr[i] > best) { best = arr[i]; bi = i; saw = true; }
  }
  return saw ? bi : 0;
}

function finiteNum(v) {
  return typeof v === "number" && Number.isFinite(v);
}

function finiteArr(a) {
  if (!a || !a.length) return false;
  for (var i = 0; i < a.length; i++) if (!finiteNum(a[i])) return false;
  return true;
}

// Every weight and bias is checked once, when the layer is first used, and
// copied into a typed array as float32 (Math.fround recovers the exact
// float32 from a shortest float32 decimal). A broken shape or a non-finite
// value makes the layer null, and a null layer makes forwardNet return null.
function prepLayer(name) {
  var w = WEIGHTS[name + ".weight"], shape = WEIGHTS[name + ".weight_shape"], b = WEIGHTS[name + ".bias"];
  if (!shape || shape.length !== 2) return null;
  var rows = shape[0], cols = shape[1];
  if (!finiteNum(rows) || !finiteNum(cols) || (rows | 0) !== rows || (cols | 0) !== cols || rows < 1 || cols < 1) return null;
  if (!w || !b || b.length !== rows || w.length !== rows * cols) return null;
  var W = new Float64Array(rows * cols), B = new Float64Array(rows);
  for (var i = 0; i < W.length; i++) {
    var v = w[i];
    if (!finiteNum(v)) return null;
    W[i] = Math.fround(v);
  }
  for (i = 0; i < rows; i++) {
    v = b[i];
    if (!finiteNum(v)) return null;
    B[i] = Math.fround(v);
  }
  return { rows: rows, cols: cols, w: W, b: B, nz: new Int32Array(cols), xv: new Float64Array(cols) };
}

var LAYER_NAMES = ["fc1", "fc2", "move", "aim", "fire", "util", "loadout", "value"];
var SPLIT_LAYER_NAMES = [
  "ability_fc1", "ability_fc2", "cast", "loadout", "value_ability",
  "move_fc1", "move_fc2", "move", "value_move",
  "shoot_fc1", "shoot_fc2", "aim", "fire", "bomb", "value_shoot"
];
var V811_LAYER_NAMES = [
  "enc_fc1", "enc_fc2",
  "ability_fc1", "ability_fc2", "cast", "loadout", "value_ability",
  "move_fc1", "move_fc2", "move", "value_move",
  "shoot_fc1", "shoot_fc2", "aim", "fire", "bomb", "value_shoot"
];
var LAYERS = null;

function splitArch() {
  return typeof WEIGHTS !== "undefined" && WEIGHTS && WEIGHTS.arch === "v89";
}

function parallelArch() {
  return typeof WEIGHTS !== "undefined" && WEIGHTS && WEIGHTS.arch === "v811";
}

function layers() {
  if (LAYERS === null) {
    var names = parallelArch() ? V811_LAYER_NAMES : (splitArch() ? SPLIT_LAYER_NAMES : LAYER_NAMES);
    var out = {};
    for (var i = 0; i < names.length; i++) out[names[i]] = prepLayer(names[i]);
    LAYERS = out;
  }
  return LAYERS;
}

// Inputs are mostly zero (one-hot tiles, empty slots, ReLU). Skipping them
// leaves the same terms summed in the same order, since every weight is
// finite and w * 0 adds nothing.
function linear(x, L) {
  if (!L || !x || x.length !== L.cols) return null;
  var rows = L.rows, cols = L.cols, w = L.w, b = L.b, nz = L.nz, xv = L.xv, n = 0;
  for (var j = 0; j < cols; j++) {
    var v = x[j];
    if (v !== 0) { nz[n] = j; xv[n] = v; n++; }
  }
  var y = new Array(rows);
  for (var i = 0, base = 0; i < rows; i++, base += cols) {
    var s = b[i];
    for (var t = 0; t < n; t++) s += w[base + nz[t]] * xv[t];
    // s - s is NaN for NaN and for either infinity.
    if (s - s !== 0) return null;
    y[i] = s;
  }
  return y;
}

function relu(x) {
  // `v > 0 ? v : 0` alone turns NaN and -Infinity into 0 and hides a broken trunk.
  if (!x) return null;
  var y = new Array(x.length);
  for (var i = 0; i < x.length; i++) {
    var v = x[i];
    if (v - v !== 0) return null;
    y[i] = v > 0 ? v : 0;
  }
  return y;
}

function sigmoid(z) {
  if (z - z !== 0) return z;
  if (z >= 0) {
    var e = Math.exp(-z);
    return 1 / (1 + e);
  }
  var e2 = Math.exp(z);
  return e2 / (1 + e2);
}

function forwardSplit(x, skillReady) {
  if (!finiteArr(x)) return null;
  var L = layers();
  var a1 = relu(linear(x, L.ability_fc1));
  if (!a1) return null;
  var a2 = relu(linear(a1, L.ability_fc2));
  if (!a2) return null;
  var cast = linear(a2, L.cast);
  var loadout = linear(a2, L.loadout);
  var valueA = linear(a2, L.value_ability);
  if (!cast || !loadout || !valueA || cast.length < 2) return null;
  var raw = cast[1] - cast[0];
  if (raw - raw !== 0) return null;
  var ready = (skillReady === undefined || skillReady === null) ? 1 : +skillReady;
  var gate = (ready > 0.5 && sigmoid(raw) > 0.5) ? 1 : 0;
  var body = x.concat([gate, raw]);
  var m1 = relu(linear(body, L.move_fc1));
  if (!m1) return null;
  var m2 = relu(linear(m1, L.move_fc2));
  if (!m2) return null;
  var s1 = relu(linear(body, L.shoot_fc1));
  if (!s1) return null;
  var s2 = relu(linear(s1, L.shoot_fc2));
  if (!s2) return null;
  var move = linear(m2, L.move);
  var aim = linear(s2, L.aim);
  var fire = linear(s2, L.fire);
  var bomb = linear(s2, L.bomb);
  var valueM = linear(m2, L.value_move);
  var valueS = linear(s2, L.value_shoot);
  if (!move || !aim || !fire || !bomb || !valueM || !valueS) return null;
  return {
    move: move,
    aim: aim,
    fire: fire,
    bomb: bomb,
    cast: cast,
    loadout: loadout,
    value_move: valueM[0],
    value_shoot: valueS[0],
    value_ability: valueA[0],
    gate: gate,
    raw_logit: raw,
    fc1: a1,
    fc2: a2
  };
}

function effectOn(me) {
  var ef = (me && me.effects) || {};
  if ((+ef.shield || 0) > 0 || (+ef.cloak || 0) > 0 || (+ef.boost || 0) > 0 || (+ef.pierce || 0) > 0) return 1;
  if (me && me.pierce) return 1;
  return 0;
}

function zeros(n) {
  var y = new Array(n);
  for (var i = 0; i < n; i++) y[i] = 0;
  return y;
}

function forwardParallel(x, skillReady, abilityOn) {
  if (!finiteArr(x)) return null;
  var L = layers();
  var e1 = relu(linear(x, L.enc_fc1));
  if (!e1) return null;
  var e2 = relu(linear(e1, L.enc_fc2));
  if (!e2) return null;
  var on = (abilityOn === undefined || abilityOn === null) ? 0 : +abilityOn;
  if (on - on !== 0) return null;
  var body = e2.concat([on]);
  var m1 = relu(linear(body, L.move_fc1));
  if (!m1) return null;
  var m2 = relu(linear(m1, L.move_fc2));
  if (!m2) return null;
  var s1 = relu(linear(body, L.shoot_fc1));
  if (!s1) return null;
  var s2 = relu(linear(s1, L.shoot_fc2));
  if (!s2) return null;
  var move = linear(m2, L.move);
  var aim = linear(s2, L.aim);
  var fire = linear(s2, L.fire);
  var bomb = linear(s2, L.bomb);
  var valueM = linear(m2, L.value_move);
  var valueS = linear(s2, L.value_shoot);
  if (!move || !aim || !fire || !bomb || !valueM || !valueS) return null;
  var ready = (skillReady === undefined || skillReady === null) ? 1 : +skillReady;
  var cast, loadout, valueA;
  if (!(ready > 0.5)) {
    cast = zeros(L.cast.rows);
    loadout = zeros(L.loadout.rows);
    valueA = [0];
  } else {
    var a1 = relu(linear(e2, L.ability_fc1));
    if (!a1) return null;
    var a2 = relu(linear(a1, L.ability_fc2));
    if (!a2) return null;
    cast = linear(a2, L.cast);
    loadout = linear(a2, L.loadout);
    valueA = linear(a2, L.value_ability);
    if (!cast || !loadout || !valueA) return null;
  }
  return {
    move: move,
    aim: aim,
    fire: fire,
    bomb: bomb,
    cast: cast,
    loadout: loadout,
    value_move: valueM[0],
    value_shoot: valueS[0],
    value_ability: valueA[0],
    ability_on: on,
    fc1: e1,
    fc2: e2
  };
}

function forwardNet(x, skillReady) {
  if (parallelArch()) return forwardParallel(x, skillReady, 0);
  if (splitArch()) return forwardSplit(x, skillReady);
  if (!finiteArr(x)) return null;
  var L = layers();
  var h1 = relu(linear(x, L.fc1));
  if (!h1) return null;
  var h2 = relu(linear(h1, L.fc2));
  if (!h2) return null;
  var move = linear(h2, L.move), aim = linear(h2, L.aim), fire = linear(h2, L.fire);
  var util = linear(h2, L.util), loadout = linear(h2, L.loadout), valueV = linear(h2, L.value);
  if (!move || !aim || !fire || !util || !loadout || !valueV) return null;
  return {
    move: move,
    aim: aim,
    fire: fire,
    util: util,
    loadout: loadout,
    value: valueV[0],
    fc1: h1,
    fc2: h2
  };
}

var mapCache = null;

function act(o) {
  try {
    if (!o || typeof o !== "object" || !o.me) return { commands: [{ type: "wait" }], speech: [] };
    if (o.map) mapCache = o.map;
    var obs = o;
    if (!obs.map && mapCache) {
      obs = {};
      for (var k in o) obs[k] = o[k];
      obs.map = mapCache;
    }
    var feat = encodeObs(obs);
    if (!finiteArr(feat)) return { commands: [{ type: "wait" }], speech: [] };
    if (parallelArch()) return actParallel(obs, o, feat);
    if (splitArch()) return actSplit(obs, o, feat);
    var logits = forwardNet(feat);
    if (!logits || !finiteArr(logits.fc1) || !finiteArr(logits.fc2) || !finiteArr(logits.move) || !finiteArr(logits.aim) || !finiteArr(logits.fire) || !finiteArr(logits.util) || !finiteArr(logits.loadout) || !finiteNum(logits.value)) {
      return { commands: [{ type: "wait" }], speech: [] };
    }
    var mask = legalMasks(obs);
    var move = argmaxMasked(logits.move, mask.move);
    var aim = argmaxMasked(logits.aim, mask.aim);
    if (move < 0 || aim < 0) return { commands: [{ type: "wait" }], speech: [] };
    var fireMask = guardOn() ? guardedFire(obs, move, aim, mask.fire) : mask.fire;
    var fire = argmaxMasked(logits.fire, fireMask);
    var util = argmaxMasked(logits.util, mask.util);
    if (move < 0 || aim < 0 || fire < 0 || util < 0) return { commands: [{ type: "wait" }], speech: [] };
    var commands = commandsFromHeads(obs, move, aim, fire, util);
    if (!commands.length) commands = [{ type: "wait" }];
    var out = { commands: commands, speech: [] };
    if (o.first) out.loadout = String(LOADOUT || "shield").slice(0, 16);
    return out;
  } catch (e) {
    return { commands: [{ type: "wait" }], speech: [] };
  }
}

function actParallel(obs, o, feat) {
  var me = obs.me || {};
  var ready = (+me.skillCd || 0) <= 0 ? 1 : 0;
  var on = effectOn(me);
  var logits = forwardParallel(feat, ready, on);
  if (!logits || !finiteArr(logits.move) || !finiteArr(logits.aim) || !finiteArr(logits.fire) || !finiteArr(logits.bomb) || !finiteArr(logits.cast) || !finiteNum(logits.value_move) || !finiteNum(logits.value_shoot) || !finiteNum(logits.value_ability) || !finiteNum(logits.ability_on)) {
    return { commands: [{ type: "wait" }], speech: [] };
  }
  var mask = legalMasks(obs);
  var cast;
  if (me.skill === "repair" && (+me.hp || 0) < 3 && ready > 0.5) {
    cast = 1;
  } else if (!(ready > 0.5)) {
    cast = 0;
  } else {
    cast = argmaxMasked(logits.cast, mask.cast);
  }
  var move = argmaxMasked(logits.move, mask.move);
  var aim = argmaxMasked(logits.aim, mask.aim);
  if (move < 0 || aim < 0 || cast < 0) return { commands: [{ type: "wait" }], speech: [] };
  var fireMask = guardOn() ? guardedFire(obs, move, aim, mask.fire) : mask.fire;
  var fire = argmaxMasked(logits.fire, fireMask);
  var bomb = argmaxMasked(logits.bomb, mask.bomb);
  if (fire < 0 || bomb < 0) return { commands: [{ type: "wait" }], speech: [] };
  var commands = commandsFromSplit(obs, move, aim, fire, bomb, cast);
  if (!commands.length) commands = [{ type: "wait" }];
  var out = { commands: commands, speech: [] };
  if (o.first) out.loadout = String(LOADOUT || "shield").slice(0, 16);
  return out;
}

function actSplit(obs, o, feat) {
  var ready = (+obs.me.skillCd || 0) <= 0 ? 1 : 0;
  var logits = forwardNet(feat, ready);
  if (!logits || !finiteArr(logits.move) || !finiteArr(logits.aim) || !finiteArr(logits.fire) || !finiteArr(logits.bomb) || !finiteArr(logits.cast) || !finiteArr(logits.loadout) || !finiteNum(logits.value_move) || !finiteNum(logits.value_shoot) || !finiteNum(logits.value_ability) || !finiteNum(logits.gate) || !finiteNum(logits.raw_logit)) {
    return { commands: [{ type: "wait" }], speech: [] };
  }
  var mask = legalMasks(obs);
  var cast = argmaxMasked(logits.cast, mask.cast);
  var move = argmaxMasked(logits.move, mask.move);
  var aim = argmaxMasked(logits.aim, mask.aim);
  if (move < 0 || aim < 0 || cast < 0) return { commands: [{ type: "wait" }], speech: [] };
  var fireMask = guardOn() ? guardedFire(obs, move, aim, mask.fire) : mask.fire;
  var fire = argmaxMasked(logits.fire, fireMask);
  var bomb = argmaxMasked(logits.bomb, mask.bomb);
  if (fire < 0 || bomb < 0) return { commands: [{ type: "wait" }], speech: [] };
  var commands = commandsFromSplit(obs, move, aim, fire, bomb, cast);
  if (!commands.length) commands = [{ type: "wait" }];
  var out = { commands: commands, speech: [] };
  if (o.first) out.loadout = String(LOADOUT || "shield").slice(0, 16);
  return out;
}
