// JSON-lines bridge for exact-bytes JS bots (H0 harness, replay, parity).
//
//   {"op":"load","name":"v10","path":"...","sha256":"..."}      -> {"ok":true,"exports":[...]}
//   {"op":"act","name":"v10","view":{...},"explain":true}       -> {"ok":true,"action":{...},"why":{...}}
//   {"op":"batch","items":[{"name":..,"view":..,"explain":..}]} -> {"ok":true,"out":[...]}
//
// A file loads only when its bytes hash to the given sha256. Each file runs in
// its own Function scope with a private `module` object, so its top-level
// names never collide. `why` replays the bot's own act() control flow with its
// own exported helpers to say which path produced the action (net argmax or a
// passive_ fallback), and checks that the replayed action equals act(view).
'use strict';
const fs = require('fs');
const crypto = require('crypto');
const readline = require('readline');

const bots = {};

function load(name, path, sha) {
  const buf = fs.readFileSync(path);
  const got = crypto.createHash('sha256').update(buf).digest('hex');
  if (got !== sha) throw new Error(`sha256 mismatch for ${name}: ${got} != ${sha}`);
  const mod = {exports: undefined};
  const fn = new Function('module', buf.toString('utf8') + '\n;return (typeof act === "function") ? act : null;');
  const act = fn(mod);
  const ex = mod.exports || {};
  bots[name] = {act: ex.act || act, ex: ex, kind: kindOf(ex)};
  if (typeof bots[name].act !== 'function') throw new Error(`no act() in ${name}`);
  return Object.keys(ex);
}

function kindOf(ex) {
  if (typeof ex.explain === 'function') return 'planA';
  if (typeof ex.decisionSeq_ === 'function' && typeof ex.forwardSeq_ === 'function') return 'gru';
  if (typeof ex.feats === 'function' && typeof ex.heads_ === 'function') return 'mlp';
  return 'plain';
}

function argmaxPath(m, lg, sz, view) {
  const mk = m.masked_(view);
  let best = -1, bv = -Infinity;
  for (let a = 0; a < 4; a++) {
    if (!mk[a]) continue;
    if (!Number.isFinite(lg[a])) return 'passive_nonfinite_logit';
    if (lg[a] > bv) { bv = lg[a]; best = a; }
  }
  if (best < 0 || best === 1) return 'net_check_call';
  if (best === 0) return 'net_fold';
  if (best === 3) return 'net_allin';
  const to = m.raiseTo_(view, sz[0]);
  return Number.isFinite(to) ? 'net_raise' : 'passive_nonfinite_to';
}

// Same branch order as the cont_export act() body (v8, v9, TEST v3).
function mlpAction(m, sz, view, path) {
  if (path.startsWith('passive')) return m.passive_(view);
  if (path === 'net_check_call') return view.toCall > 0 ? {type: 'call'} : {type: 'check'};
  if (path === 'net_fold') return {type: 'fold'};
  if (path === 'net_allin') return {type: 'allin'};
  const L = view.legal || [];
  return {type: L.includes('raise') ? 'raise' : 'bet', to: m.raiseTo_(view, sz[0])};
}

function round6(x) { return Number.isFinite(x) ? Math.round(x * 1e6) / 1e6 : String(x); }

function why(b, view) {
  const m = b.ex;
  if (b.kind === 'planA') return m.explain(view);
  if (b.kind === 'plain') return {path: 'plain'};
  const out = {};
  try {
    if (b.kind === 'gru') {
      const seq = m.decisionSeq_(view);
      if (!seq || !seq.length) { out.path = 'passive_empty_seq'; out.action = m.passive_(view); }
      else {
        const fwd = m.forwardSeq_(seq);
        if (!fwd) { out.path = 'passive_null_forward'; out.action = m.passive_(view); }
        else {
          const last = fwd.l.length - 1, lg = fwd.l[last], sz = fwd.s[last];
          out.path = argmaxPath(m, lg, sz, view);
          out.logits = lg.map(round6); out.size = sz.map(round6); out.seq_len = seq.length;
          out.action = m.classify_(lg, sz, view);
        }
      }
    } else {
      const x = m.feats(view), hs = m.heads_(x), lg = hs[0], sz = hs[1];
      out.path = argmaxPath(m, lg, sz, view);
      out.logits = lg.map(round6); out.size = sz.map(round6);
      out.action = mlpAction(m, sz, view, out.path);
    }
  } catch (e) {
    out.path = 'passive_exception';
    out.error = String(e).slice(0, 200);
    try { out.action = m.passive_(view || {}); } catch (e2) { out.action = {type: 'check'}; }
  }
  return out;
}

function act(name, view, explain) {
  const b = bots[name];
  if (!b) throw new Error(`unknown bot ${name}`);
  const action = b.act(view);
  const r = {action: action};
  if (explain) {
    const w = why(b, view);
    if (w.action !== undefined) {
      w.matches_act = JSON.stringify(w.action) === JSON.stringify(action);
      delete w.action;
    }
    r.why = w;
  }
  return r;
}

const rl = readline.createInterface({input: process.stdin, terminal: false});
rl.on('line', (line) => {
  let msg;
  try { msg = JSON.parse(line); } catch (e) { process.stdout.write(JSON.stringify({ok: false, error: 'bad json'}) + '\n'); return; }
  let res;
  try {
    if (msg.op === 'load') res = {ok: true, exports: load(msg.name, msg.path, msg.sha256), kind: bots[msg.name].kind};
    else if (msg.op === 'act') res = Object.assign({ok: true}, act(msg.name, msg.view, !!msg.explain));
    else if (msg.op === 'batch') res = {ok: true, out: msg.items.map(it => {
      try { return Object.assign({ok: true}, act(it.name, it.view, !!it.explain)); }
      catch (e) { return {ok: false, error: String(e).slice(0, 300)}; }
    })};
    else res = {ok: false, error: 'unknown op'};
  } catch (e) { res = {ok: false, error: String(e).slice(0, 300)}; }
  process.stdout.write(JSON.stringify(res) + '\n');
});
