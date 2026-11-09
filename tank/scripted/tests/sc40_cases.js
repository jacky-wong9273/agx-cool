// Decision-level checks for sc40. Loads the candidate in a fresh vm per case.
const fs = require("fs");
const vm = require("vm");
const path = process.argv[2];
if (!path) {
  console.error("usage: node sc40_cases.js tank/scripted/candidates/sc40.js");
  process.exit(2);
}
const source = fs.readFileSync(path, "utf8");
const sc1Source = fs.readFileSync(require("path").join(require("path").dirname(path), "sc1.js"), "utf8");

function map21() {
  const row = "s" + ".".repeat(19) + "s";
  const rows = [ "s".repeat(21) ];
  for (let i = 0; i < 19; i++) rows.push(row);
  rows.push("s".repeat(21));
  return rows;
}

function obs(me, rivals, pickups) {
  return {
    tick: 100,
    first: false,
    size: 21,
    center: [10.5, 10.5],
    me,
    rivals,
    board: [[0, 0, 3, 1], [1, 0, 3, 1], [2, 0, 3, 1], [3, 0, 3, 1]],
    shells: [],
    pickups: pickups || [],
    bombs: [],
    map: map21(),
    events: [],
  };
}

function me(extra) {
  return Object.assign({
    seat: 0, x: 10.5, y: 10.5, cell: [10, 10], moving: false, hull: 1, turret: 2,
    hp: 3, ammo: 0, fireCd: 0, reload: 0, skill: "shield", skillCd: 40,
    effects: {}, shieldHp: 0, pierce: false, bombCd: 0, bombActive: false,
    lives: 3, score: 0, kills: 0, deaths: 0, stars: 0,
  }, extra);
}

function rival(cell, turret) {
  return {
    seat: 1, x: cell[0] + 0.5, y: cell[1] + 0.5, cell, moving: false, hull: 0,
    turret, hp: 3, effects: {},
  };
}

function actWith(code, o) {
  const ctx = { console, Math, Object, Array, Set, Number, String, Error };
  vm.createContext(ctx);
  vm.runInContext(code + "\nthis.__act = act;", ctx);
  return ctx.__act(o);
}
function act(o) { return actWith(source, o); }
function act1(o) { return actWith(sc1Source, o); }

function types(out) {
  return out.commands.map(c => c.type + (c.side ? ":" + c.side : "") + (c.dir !== undefined ? ":" + c.dir : ""));
}

const star = [["star", 14.5, 10.5]];
const failures = [];
function check(name, cond, detail) {
  if (!cond) failures.push(name + " " + detail);
}

// 1. Turret-blind exit at distance 2 beats the star step. Turret 0 is not the line (dir 6).
{
  const out = act(obs(me({ ammo: 0, skillCd: 40, turret: 2 }), [rival([12, 10], 0)], star));
  check("r2-blind-exit", types(out).join(",") === "turn:left,go", types(out).join(","));
}
// 2. The same rival with its turret on the line still exits. aimBlind is on.
{
  const out = act(obs(me({ ammo: 0, skillCd: 40 }), [rival([12, 10], 6)], star));
  check("r2-aimed-exit", types(out).join(",") === "turn:left,go", types(out).join(","));
}
// 3. Distance 3 is outside the guard, so the command matches sc1 (the rival blocks the straight star step).
{
  const o = obs(me({ ammo: 0, skillCd: 40 }), [rival([13, 10], 6)], star);
  check("r3-matches-sc1", types(act(o)).join(",") === types(act1(o)).join(","), types(act(o)).join(",") + " vs " + types(act1(o)).join(","));
  check("r3-not-the-exit", types(act(o)).join(",") !== "turn:left,go", types(act(o)).join(","));
}
// 4. A shot is taken before any exit.
{
  const out = act(obs(me({ ammo: 4, fireCd: 0, skillCd: 40, turret: 2 }), [rival([12, 10], 6)], star));
  check("shot-first", types(out).join(",") === "fire", types(out).join(","));
}
// 5. skillCd 0 does not exit. Commands match sc1, including the line cast.
{
  const o = obs(me({ ammo: 0, skillCd: 0 }), [rival([12, 10], 0)], star);
  check("no-cd-matches-sc1", types(act(o)).join(",") === types(act1(o)).join(","), types(act(o)).join(","));
  check("no-cd-still-casts", types(act(o))[0] === "skill", types(act(o)).join(","));
}
// 6. A live shield does not exit.
{
  const o = obs(me({ ammo: 0, skillCd: 40, effects: { shield: 10 }, shieldHp: 1 }), [rival([12, 10], 6)], star);
  check("shield-matches-sc1", types(act(o)).join(",") === types(act1(o)).join(","), types(act(o)).join(","));
}
// 7. Distance 1 on an open axis has no orthogonal cell off every line, so the guard cannot fire.
{
  const o = obs(me({ ammo: 0, skillCd: 40 }), [rival([11, 10], 0)], star);
  const got = types(act(o)).join(",");
  check("r1-no-safe-step", got === types(act1(o)).join(","), got);
  check("r1-not-a-false-exit", got !== "turn:left,go", got);
}

if (failures.length) {
  console.error(failures.join("\n"));
  process.exit(1);
}
console.log("sc40 cases ok", 7);
