// Persistent QuickJS-style host for frozen v5/v6 rule bots.
// One JSON object per stdin line, one JSON object per stdout line.
const fs = require("fs");
const vm = require("vm");
const readline = require("readline");

const slots = {};

function load(slot, file) {
  const code = fs.readFileSync(file, "utf8");
  const sandbox = {
    console: { log() {}, error() {}, warn() {}, info() {} },
    Math, Object, Array, Set, Map, Error, Number, String, JSON, parseInt,
    isFinite, isNaN, Date, RegExp,
  };
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  const wrapped = code + "\n;this.__act = (typeof act === 'function') ? act : null;\n";
  vm.runInContext(wrapped, sandbox, { filename: file });
  if (typeof sandbox.__act !== "function") {
    throw new Error("no act() in " + file);
  }
  slots[slot] = { act: sandbox.__act, file };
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
    if (msg.op === "load" || msg.op === "reset") {
      load(String(msg.slot), msg.file || slots[String(msg.slot)].file);
      reply({ ok: true });
    } else if (msg.op === "act") {
      const bot = slots[String(msg.slot)];
      const out = bot.act(msg.obs);
      reply({ ok: true, out });
    } else if (msg.op === "close") {
      reply({ ok: true });
      process.exit(0);
    } else {
      reply({ ok: false, error: "unknown op" });
    }
  } catch (e) {
    reply({ ok: false, error: String(e && e.stack || e), out: { commands: [{ type: "wait" }], speech: [] } });
  }
});
