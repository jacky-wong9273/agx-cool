// Call-level check of one or two modules on a recorded observation stream.
//   node callcheck.js <calls.jsonl> <moduleA.js> [<moduleB.js> [paramsB.json]]
// Each line of calls.jsonl is an observation; a line {"reset": seed} starts a new match
// (fresh contexts, Math.random seeded as in bridge.js). With B, every reply must equal A's.
// Prints one JSON summary: calls, throws, mismatches (first 5), and A's per-call CPU ms.
const fs = require("fs");
const vm = require("vm");

const [file, modA, modB, paramsB] = process.argv.slice(2);
const lines = fs.readFileSync(file, "utf8").split("\n").filter((l) => l.trim());
const params = paramsB ? JSON.parse(fs.readFileSync(paramsB, "utf8")) : null;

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

function make(path, p, seed) {
  const sandbox = { Math: seededMath(seed), console: { log() {}, error() {}, warn() {}, info() {} } };
  if (p) sandbox.__SC_PARAMS = p;
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  const code = fs.readFileSync(path, "utf8") + "\n;this.__act = act;\n";
  new vm.Script(code, { filename: path }).runInContext(sandbox);
  return sandbox.__act;
}

function call(fn, o) {
  try {
    return { out: JSON.stringify(fn(o)) };
  } catch (e) {
    return { err: String(e && e.message || e) };
  }
}

let a = null, b = null, calls = 0, throwsA = 0, throwsB = 0, matches = 0;
const mismatches = [], ms = [];
for (const line of lines) {
  const o = JSON.parse(line);
  if (o && Object.prototype.hasOwnProperty.call(o, "reset")) {
    a = make(modA, null, o.reset);
    if (modB) b = make(modB, params, o.reset);
    matches++;
    continue;
  }
  calls++;
  const t0 = process.cpuUsage();
  const ra = call(a, o);
  const u = process.cpuUsage(t0);
  ms.push((u.user + u.system) / 1000);
  if (ra.err) throwsA++;
  if (b) {
    const rb = call(b, o);
    if (rb.err) throwsB++;
    if (ra.out !== rb.out || ra.err !== rb.err) {
      if (mismatches.length < 5) mismatches.push({ call: calls, tick: o.tick, a: ra.out || ra.err, b: rb.out || rb.err });
      else mismatches.push(null);
    }
  }
}
ms.sort((x, y) => x - y);
const mean = ms.reduce((s, x) => s + x, 0) / Math.max(1, ms.length);
process.stdout.write(JSON.stringify({
  matches, calls, throws_a: throwsA, throws_b: throwsB,
  mismatches: mismatches.length, first_mismatches: mismatches.filter(Boolean),
  node_ms_mean: mean, node_ms_p99: ms[Math.floor(0.99 * (ms.length - 1))] || 0, node_ms_max: ms[ms.length - 1] || 0,
}) + "\n");
