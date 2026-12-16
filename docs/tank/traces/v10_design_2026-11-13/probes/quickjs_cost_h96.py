"""Synthetic per-call cost of the proposed v10 actor shape in pip quickjs on this VM.
Random weights; measures arithmetic cost only. Not a platform measurement."""
import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))

import json, sys, time
import quickjs  # pip install quickjs (not a repository dependency of main; needed only for this probe)

JS = r"""
var seed = 12345;
function rnd() { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff - 0.5; }
function mat(n) { var a = new Float32Array(n); for (var i = 0; i < n; i++) a[i] = rnd() * 0.2; return a; }
var H = 96, NS = 1200, ND = 80, C = 32, OF = 28, OH = 32;
var E = mat(NS * H), Wd = mat(ND * H), b0 = mat(H), W1 = mat(H * H), b1 = mat(H), Wc = mat(H * C), bc = mat(C);
var Wo = mat(OF * OH), wo = mat(OH), Wu = mat(H * 4);
var h0 = new Float64Array(H), h1 = new Float64Array(H), c = new Float64Array(C), t = new Float64Array(OH);
function forward(active, dense, opts, nopt) {
  var i, j, k, s, base;
  for (j = 0; j < H; j++) h0[j] = b0[j];
  for (i = 0; i < active.length; i++) { base = active[i] * H; for (j = 0; j < H; j++) h0[j] += E[base + j]; }
  for (i = 0; i < ND; i++) { s = dense[i]; if (s !== 0) { base = i * H; for (j = 0; j < H; j++) h0[j] += s * Wd[base + j]; } }
  for (j = 0; j < H; j++) if (h0[j] < 0) h0[j] = 0;
  for (j = 0; j < H; j++) { s = b1[j]; base = j * H; for (i = 0; i < H; i++) s += W1[base + i] * h0[i]; h1[j] = s > 0 ? s : 0; }
  for (j = 0; j < C; j++) { s = bc[j]; base = j * H; for (i = 0; i < H; i++) s += Wc[base + i] * h1[i]; c[j] = s; }
  var best = -1e30, arg = 0;
  for (k = 0; k < nopt; k++) {
    var o = opts[k], sc = 0;
    for (j = 0; j < OH; j++) { s = c[j]; base = j * OF; for (i = 0; i < OF; i++) s += Wo[base + i] * o[i]; if (s > 0) sc += wo[j] * s; }
    if (sc > best) { best = sc; arg = k; }
  }
  var u = 0; for (j = 0; j < 4; j++) { s = 0; base = j * H; for (i = 0; i < H; i++) s += Wu[base + i] * h1[i]; u += s; }
  return arg + u * 0;
}
var N = 21, grid = new Uint8Array(N * N), dist = new Int16Array(N * N), q = new Int16Array(N * N);
for (var z = 0; z < N * N; z++) grid[z] = (rnd() > -0.35) ? 0 : 1;   // ~15% blocked
grid[220] = 0;
function bfs(src) {
  var i, head = 0, tail = 0, cur, x, y, d, n;
  for (i = 0; i < N * N; i++) dist[i] = -1;
  dist[src] = 0; q[tail++] = src;
  while (head < tail) {
    cur = q[head++]; d = dist[cur] + 1; x = cur % N; y = (cur - x) / N;
    if (x > 0) { n = cur - 1; if (dist[n] < 0 && grid[n] === 0) { dist[n] = d; q[tail++] = n; } }
    if (x < N - 1) { n = cur + 1; if (dist[n] < 0 && grid[n] === 0) { dist[n] = d; q[tail++] = n; } }
    if (y > 0) { n = cur - N; if (dist[n] < 0 && grid[n] === 0) { dist[n] = d; q[tail++] = n; } }
    if (y < N - 1) { n = cur + N; if (dist[n] < 0 && grid[n] === 0) { dist[n] = d; q[tail++] = n; } }
  }
  return tail;
}
var active = [], dense = new Float64Array(ND), opts = [];
for (var a = 0; a < 110; a++) active.push((a * 10 + 3) % NS);
for (var a2 = 0; a2 < ND; a2++) dense[a2] = rnd();
for (var k2 = 0; k2 < 14; k2++) { var o2 = new Float64Array(OF); for (var a3 = 0; a3 < OF; a3++) o2[a3] = rnd(); opts.push(o2); }
function runNet(n) { var s = 0; for (var r = 0; r < n; r++) s += forward(active, dense, opts, 14); return s; }
function runBfs(n) { var s = 0; for (var r = 0; r < n; r++) s += bfs(220); return s; }
function runParse(txt, n) { var s = 0; for (var r = 0; r < n; r++) s += JSON.parse(txt).tick; return s; }
"""
ctx = quickjs.Context(); ctx.eval(JS)
def timeit(expr, n, reps=5):
    best = 1e9
    for _ in range(reps):
        t0 = time.perf_counter(); ctx.eval(expr % n); best = min(best, time.perf_counter() - t0)
    return 1000 * best / n
macs = 110 * 96 + 80 * 96 + 96 * 96 + 96 * 32 + 14 * (28 * 32 + 32) + 4 * 96
net = timeit('runNet(%d)', 300); bfs = timeit('runBfs(%d)', 300)
row = None
for l in open(str(_REPO / 'docs/tank/traces/2026-11-06_20hkt_weak') + '/' + sorted(__import__('os').listdir(str(_REPO / 'docs/tank/traces/2026-11-06_20hkt_weak')))[0]):
    r = json.loads(l)
    if 'observation' in r: row = r
ctx.set('OBS', json.dumps(row['observation']))
parse = timeit('runParse(OBS, %d)', 300)
out = {'engine': 'pip quickjs 1.19.x on this 4-vCPU cloud VM (Intel Xeon), single thread; best of 5 repeats',
       'shape': 'sparse rows 110x96 + dense 80x96 + 96x96 + 96x32 + 14 options x (28x32+32) + 4x96',
       'multiply_adds_per_call': macs, 'net_ms_per_call': round(net, 4), 'ns_per_multiply_add': round(1e6 * net / macs, 2),
       'bfs_cells_reached': ctx.eval('bfs(220)'), 'bfs_ms': round(bfs, 4), 'json_parse_official_observation_ms': round(parse, 4), 'observation_bytes': len(json.dumps(row['observation'])),
       'projection': {'assumed_calls': 600, 'assumed_scale_platform_x_load': 4.8,
                      'seat_s_net_only': round(net * 600 * 4.8 / 1000, 3),
                      'seat_s_net_plus_4_bfs_plus_parse': round((net + 4 * bfs + parse) * 600 * 4.8 / 1000, 3)},
       'note': 'synthetic random weights and inputs; arithmetic cost only; the 3.2 platform factor and 1.5 load factor are the repository constants (factor measured on two forfeited matches of one file), not re-measured'}
json.dump(out, open(str(_OUT / 'quickjs_cost_h96.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
