// Node host for JavaScript strategies: one JSON request per stdin line, one JSON reply per line.
//
//   {op:"load", slot, file|source, seed?, globals?}  run the source in a fresh context
//   {op:"act", slot, obs}                            -> {packet} | {error}, with ms
//   {op:"batch", calls:[{slot, obs}, ...]}           -> {results:[...]}
//   {op:"call", slot, fn, args}                      -> {result}   any global function of the slot;
//                                                       a typed array comes back as {b64, ctor}
//   {op:"put", key, file}                            keep a float32 file in the host (shared, read-only use)
//   {op:"bind", slot, shared:{name: key}}            bind `put` arrays to globals of an existing context
//   {op:"multi", ops:[...]}                          -> {results:[...]}  several requests, one round trip
//   {op:"drop", slot} / {op:"exit"}
//
// `shared: {name: key}` in a load request binds a `put` array to a global of the new context.
//
// Every slot is its own vm context, so module state never crosses seats or matches (the
// official text: "Four independent contexts retain their own state"). Observations are
// parsed inside the slot's realm, so the strategy sees ordinary arrays and objects.
// With `seed`, Math.random of the slot is a seeded mulberry32. The official per-seat
// stream is not published; this one only makes local matches reproducible.
"use strict";
const fs = require("fs");
const vm = require("vm");
const readline = require("readline");

const sources = {};
const scripts = {};
const shared = {};
const slots = {};

function mulberry32(a) {
  return function () {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function load(m) {
  let src = m.source;
  if (src === undefined) {
    if (!(m.file in sources)) sources[m.file] = fs.readFileSync(m.file, "utf8");
    src = sources[m.file];
  }
  const ctx = vm.createContext({});
  if (m.seed !== undefined && m.seed !== null) {
    ctx.__rnd = mulberry32(m.seed >>> 0);
    vm.runInContext("Math.random = __rnd; delete globalThis.__rnd;", ctx);
  }
  if (m.globals) {
    const parse = vm.runInContext("JSON.parse", ctx);
    for (const k of Object.keys(m.globals)) ctx[k] = parse(JSON.stringify(m.globals[k]));
  }
  if (m.shared) for (const name of Object.keys(m.shared)) ctx[name] = shared[m.shared[name]];
  let script = m.file !== undefined && m.source === undefined ? scripts[m.file] : undefined;
  if (!script) {
    script = new vm.Script(src, { filename: m.file || "source.js" });
    if (m.file !== undefined && m.source === undefined) scripts[m.file] = script;
  }
  script.runInContext(ctx);
  const s = {
    ctx,
    parse: vm.runInContext("JSON.parse", ctx),
    act: vm.runInContext('typeof act === "function" ? act : null', ctx),
  };
  slots[m.slot] = s;
  return { ok: true, act: !!s.act };
}

function act(slot, obs) {
  const s = slots[slot];
  if (!s || !s.act) return { error: "no act() in slot " + slot, ms: 0 };
  const arg = s.parse(JSON.stringify(obs));
  const t0 = process.hrtime.bigint();
  let out;
  try {
    out = s.act(arg);
  } catch (e) {
    return { error: String((e && e.message) || e), ms: Number(process.hrtime.bigint() - t0) / 1e6 };
  }
  const ms = Number(process.hrtime.bigint() - t0) / 1e6;
  // undefined or a value JSON cannot carry becomes null: not an object, so a packet fault.
  let packet = null;
  try {
    const text = JSON.stringify(out);
    if (text !== undefined) packet = JSON.parse(text);
  } catch (e) {
    packet = null;
  }
  return { packet, ms };
}

function handle(m) {
  switch (m.op) {
    case "load":
      return load(m);
    case "act":
      return act(m.slot, m.obs);
    case "batch":
      return { results: m.calls.map((c) => act(c.slot, c.obs)) };
    case "call": {
      const s = slots[m.slot];
      const fn = vm.runInContext(m.fn, s.ctx);
      const args = (m.args || []).map((a) => s.parse(JSON.stringify(a)));
      const r = fn.apply(null, args);
      if (ArrayBuffer.isView(r)) return { b64: Buffer.from(r.buffer, r.byteOffset, r.byteLength).toString("base64"), ctor: r.constructor.name };
      return { result: r === undefined ? null : r };
    }
    case "put": {
      const buf = fs.readFileSync(m.file);
      shared[m.key] = new Float32Array(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength));
      return { ok: true, length: shared[m.key].length };
    }
    case "bind": {
      const ctx = slots[m.slot].ctx;
      for (const name of Object.keys(m.shared)) ctx[name] = shared[m.shared[name]];
      return { ok: true };
    }
    case "forget":
      delete shared[m.key];
      return { ok: true };
    case "multi":
      return { results: m.ops.map((x) => { try { return handle(x); } catch (e) { return { host_error: String((e && e.stack) || e) }; } }) };
    case "drop":
      delete slots[m.slot];
      return { ok: true };
    default:
      throw new Error("unknown op " + m.op);
  }
}

const rl = readline.createInterface({ input: process.stdin, terminal: false });
rl.on("line", (line) => {
  if (!line) return;
  let reply;
  try {
    const m = JSON.parse(line);
    if (m.op === "exit") process.exit(0);
    reply = handle(m);
  } catch (e) {
    reply = { host_error: String((e && e.stack) || e) };
  }
  process.stdout.write(JSON.stringify(reply) + "\n");
});
rl.on("close", () => process.exit(0));
