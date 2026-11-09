// Decision-level checks for sc42. Loads the candidate in a fresh vm per case.
// These cases do not play stream 77000000.
const fs = require("fs");
const vm = require("vm");
const path = process.argv[2];
if (!path) {
  console.error("usage: node sc42_cases.js tank/scripted/candidates/sc42.js");
  process.exit(2);
}
const source = fs.readFileSync(path, "utf8");
const sc1Source = fs.readFileSync(require("path").join(require("path").dirname(path), "sc1.js"), "utf8");

function map21() {
  const row = "s" + ".".repeat(19) + "s";
  const rows = ["s".repeat(21)];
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
  ctx.globalThis = ctx;
  vm.runInContext(code + "\nthis.__act = act;", ctx);
  const out = ctx.__act(o);
  return {
    out,
    exit: ctx.__sc42Exit || 0,
    hold: ctx.__sc42StarHold || 0,
    bank: ctx.__sc42BankedSuppress || 0,
  };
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

// 1. A takeable star at the sc1 cap suppresses the exit while unbanked. Commands match sc1.
{
  const o = obs(me({ ammo: 0, skillCd: 40, turret: 2, stars: 0 }), [rival([12, 10], 0)], star);
  const got = act(o);
  const ref = act1(o);
  check("star-matches-sc1", types(got.out).join(",") === types(ref.out).join(","), types(got.out).join(",") + " vs " + types(ref.out).join(","));
  check("star-not-the-exit", types(got.out).join(",") !== "turn:left,go", types(got.out).join(","));
  check("star-hold-counted", got.hold === 1 && got.exit === 0 && got.bank === 0, JSON.stringify({ hold: got.hold, exit: got.exit, bank: got.bank, cmds: types(got.out) }));
}
// 2. The same line with the turret on it is still suppressed. aimBlind does not matter once the star is takeable.
{
  const o = obs(me({ ammo: 0, skillCd: 40, stars: 0 }), [rival([12, 10], 6)], star);
  const got = act(o);
  check("aimed-star-matches-sc1", types(got.out).join(",") === types(act1(o).out).join(","), types(got.out).join(","));
  check("aimed-star-hold", got.hold === 1 && got.exit === 0 && got.bank === 0, JSON.stringify(got));
}
// 3. No star and no banked star: the exit still fires.
{
  const got = act(obs(me({ ammo: 0, skillCd: 40, turret: 2, stars: 0 }), [rival([12, 10], 0)], []));
  check("no-star-exit", types(got.out).join(",") === "turn:left,go", types(got.out).join(","));
  check("no-star-counted", got.exit === 1 && got.hold === 0 && got.bank === 0, JSON.stringify({ exit: got.exit, hold: got.hold, bank: got.bank }));
}
// 4. A star whose route is longer than starSteps is not takeable, so the unbanked exit still fires.
{
  const far = obs(
    me({ x: 1.5, y: 1.5, cell: [1, 1], ammo: 0, skillCd: 40, hull: 1, turret: 2, stars: 0 }),
    [rival([3, 1], 0)],
    [["star", 19.5, 19.5]],
  );
  const got = act(far);
  check("far-star-exit", types(got.out).join(",") === "turn:left,go" || (got.exit === 1 && types(got.out).join(",").indexOf("go") >= 0), types(got.out).join(","));
  check("far-star-not-held", got.hold === 0 && got.bank === 0 && got.exit === 1, JSON.stringify({ exit: got.exit, hold: got.hold, bank: got.bank, cmds: types(got.out) }));
}
// 5. Distance 3 is outside the guard. Commands match sc1.
{
  const o = obs(me({ ammo: 0, skillCd: 40, stars: 0 }), [rival([13, 10], 6)], star);
  const got = act(o);
  check("r3-matches-sc1", types(got.out).join(",") === types(act1(o).out).join(","), types(got.out).join(",") + " vs " + types(act1(o).out).join(","));
  check("r3-no-count", got.exit === 0 && got.hold === 0 && got.bank === 0, JSON.stringify({ exit: got.exit, hold: got.hold, bank: got.bank }));
}
// 6. A shot is taken before any exit, even with no star and no banked star.
{
  const got = act(obs(me({ ammo: 4, fireCd: 0, skillCd: 40, turret: 2, stars: 0 }), [rival([12, 10], 6)], []));
  check("shot-first", types(got.out).join(",") === "fire", types(got.out).join(","));
  check("shot-no-exit", got.exit === 0 && got.hold === 0 && got.bank === 0, JSON.stringify({ exit: got.exit, hold: got.hold, bank: got.bank }));
}
// 7. skillCd 0 does not exit. Commands match sc1, including the line cast.
{
  const o = obs(me({ ammo: 0, skillCd: 0, stars: 0 }), [rival([12, 10], 0)], []);
  const got = act(o);
  check("no-cd-matches-sc1", types(got.out).join(",") === types(act1(o).out).join(","), types(got.out).join(","));
  check("no-cd-still-casts", types(got.out)[0] === "skill", types(got.out).join(","));
  check("no-cd-no-count", got.exit === 0 && got.hold === 0 && got.bank === 0, "");
}
// 8. A live shield does not exit.
{
  const o = obs(me({ ammo: 0, skillCd: 40, effects: { shield: 10 }, shieldHp: 1, stars: 0 }), [rival([12, 10], 6)], []);
  const got = act(o);
  check("shield-matches-sc1", types(got.out).join(",") === types(act1(o).out).join(","), types(got.out).join(","));
  check("shield-no-count", got.exit === 0 && got.bank === 0, "");
}
// 9. Distance 1 on an open axis has no orthogonal cell off every line, so the guard cannot fire.
{
  const o = obs(me({ ammo: 0, skillCd: 40, stars: 0 }), [rival([11, 10], 0)], []);
  const got = act(o);
  const cmd = types(got.out).join(",");
  check("r1-matches-sc1", cmd === types(act1(o).out).join(","), cmd);
  check("r1-not-a-false-exit", got.exit === 0 && got.bank === 0 && cmd !== "turn:left,go", cmd);
}
// 10. A banked star skips exitAimed on the same line that exits at stars 0. Commands match sc1.
{
  const o = obs(me({ ammo: 0, skillCd: 40, turret: 2, stars: 1 }), [rival([12, 10], 0)], []);
  const got = act(o);
  const ref = act1(o);
  check("banked-matches-sc1", types(got.out).join(",") === types(ref.out).join(","), types(got.out).join(",") + " vs " + types(ref.out).join(","));
  check("banked-not-the-exit", types(got.out).join(",") !== "turn:left,go", types(got.out).join(","));
  check("banked-counted", got.bank === 1 && got.exit === 0 && got.hold === 0, JSON.stringify({ exit: got.exit, hold: got.hold, bank: got.bank, cmds: types(got.out) }));
}
// 11. Two banked stars are the same skip. The predicate is (me.stars|0) === 0, so any positive count suppresses.
{
  const o = obs(me({ ammo: 0, skillCd: 40, turret: 2, stars: 2 }), [rival([12, 10], 0)], []);
  const got = act(o);
  check("banked-two-matches-sc1", types(got.out).join(",") === types(act1(o).out).join(","), types(got.out).join(","));
  check("banked-two-counted", got.bank === 1 && got.exit === 0 && got.hold === 0, JSON.stringify({ exit: got.exit, bank: got.bank }));
}
// 12. A takeable star while already banked is the star-hold branch, not a second banked count. Commands match sc1.
{
  const o = obs(me({ ammo: 0, skillCd: 40, turret: 2, stars: 1 }), [rival([12, 10], 0)], star);
  const got = act(o);
  check("banked-take-matches-sc1", types(got.out).join(",") === types(act1(o).out).join(","), types(got.out).join(","));
  check("banked-take-is-hold", got.hold === 1 && got.bank === 0 && got.exit === 0, JSON.stringify({ hold: got.hold, bank: got.bank, exit: got.exit }));
}
// 13. A far star while banked does not exit. The unbanked copy of this position does.
{
  const far = obs(
    me({ x: 1.5, y: 1.5, cell: [1, 1], ammo: 0, skillCd: 40, hull: 1, turret: 2, stars: 1 }),
    [rival([3, 1], 0)],
    [["star", 19.5, 19.5]],
  );
  const got = act(far);
  const bare = Object.assign({}, far, { me: Object.assign({}, far.me, { stars: 0 }) });
  const open = act(bare);
  check("banked-far-matches-sc1", types(got.out).join(",") === types(act1(far).out).join(","), types(got.out).join(","));
  check("banked-far-counted", got.bank === 1 && got.exit === 0 && got.hold === 0, JSON.stringify({ exit: got.exit, bank: got.bank, cmds: types(got.out) }));
  check("unbanked-far-still-exits", open.exit === 1 && open.bank === 0, JSON.stringify({ exit: open.exit, bank: open.bank }));
}

if (failures.length) {
  console.error(failures.join("\n"));
  process.exit(1);
}
console.log("sc42 cases ok", 13);
