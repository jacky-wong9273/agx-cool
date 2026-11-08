// Node host for the scripted pool: one JSON request per stdin line, one JSON reply per stdout line.
// Same protocol as tank/v8/frozen/bridge.js (load / reset / act / close), plus:
//   load {slot, file, params?}  params, when given, is visible to the module as globalThis.__SC_PARAMS
//   reset {slot, seed?}         seed, when given, makes the module's Math.random a seeded mulberry32
//   act replies carry err: true when act() threw; the caller substitutes the fallback wait.
// Each reset runs the cached script in a fresh context, so module-level state never crosses matches.
// rusher, sniper and ambusher call Math.random; a seed per (match, seat) makes their matches
// reproducible and gives paired tables common random numbers. Deterministic modules are unaffected.
const fs = require("fs");
const vm = require("vm");
const readline = require("readline");

const scripts = {};
const slots = {};

function compiled(file) {
  if (!scripts[file]) {
    const code = fs.readFileSync(file, "utf8");
    const wrapped = code + "\n;this.__act = (typeof act === 'function') ? act : null;\n";
    scripts[file] = new vm.Script(wrapped, { filename: file });
  }
  return scripts[file];
}

function seededMath(seed) {
  let a = seed >>> 0;
  const m = Object.create(Math);
  m.random = () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  return m;
}

function load(slot, file, params, seed) {
  const sandbox = {
    console: { log() {}, error() {}, warn() {}, info() {} },
    Math: seed === undefined || seed === null ? Math : seededMath(seed),
    Object, Array, Set, Map, Error, Number, String, JSON, parseInt,
    isFinite, isNaN, Date, RegExp,
  };
  sandbox.globalThis = sandbox;
  if (params) sandbox.__SC_PARAMS = params;
  vm.createContext(sandbox);
  compiled(file).runInContext(sandbox);
  if (typeof sandbox.__act !== "function") throw new Error("no act() in " + file);
  slots[slot] = { act: sandbox.__act, file, params };
}

function reply(obj) {
  process.stdout.write(JSON.stringify(obj) + "\n");
}

const rl = readline.createInterface({ input: process.stdin });
rl.on("line", (line) => {
  if (!line.trim()) return;
  let msg;
  try {
    msg = JSON.parse(line);
  } catch (e) {
    reply({ ok: false, error: "bad json" });
    return;
  }
  try {
    if (msg.op === "load") {
      load(String(msg.slot), msg.file, msg.params || null);
      reply({ ok: true });
    } else if (msg.op === "reset") {
      const s = slots[String(msg.slot)];
      load(String(msg.slot), s.file, s.params, msg.seed);
      reply({ ok: true });
    } else if (msg.op === "act") {
      const out = slots[String(msg.slot)].act(msg.obs);
      reply({ ok: true, out });
    } else if (msg.op === "close") {
      reply({ ok: true });
      process.exit(0);
    } else {
      reply({ ok: false, error: "unknown op" });
    }
  } catch (e) {
    reply({ ok: false, err: true, error: String((e && e.stack) || e).slice(0, 400) });
  }
});
