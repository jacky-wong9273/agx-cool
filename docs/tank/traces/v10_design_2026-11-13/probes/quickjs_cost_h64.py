"""Second synthetic QuickJS cost probe: the smaller default shape (H=64), column-major zero-skipping with 4x unrolled inner loops,
and a BFS from a cell checked to be open. Random weights; arithmetic cost only; not a platform measurement."""
import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))

import json, sys, time, os
import quickjs  # pip install quickjs (not a repository dependency of main; needed only for this probe)
JS = r"""
var seed = 777;
function rnd() { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff - 0.5; }
function mat(n) { var a = new Float32Array(n); for (var i = 0; i < n; i++) a[i] = rnd() * 0.2; return a; }
var H = 64, NS = 1200, ND = 80, C = 24, OF = 24, OH = 24;
var E = mat(NS * H), Wd = mat(ND * H), b0 = mat(H), W1 = mat(H * H), b1 = mat(H), Wc = mat(H * C), bc = mat(C);
var Wo = mat(OF * OH), wo = mat(OH), Wu = mat(H * 4);
var h0 = new Float64Array(H), h1 = new Float64Array(H), c = new Float64Array(C), t = new Float64Array(OH);
// column-major axpy: y[0..n) += s * W[base..base+n), unrolled by 4 (n is a multiple of 4)
function axpy(y, W, base, s, n) { for (var j = 0; j < n; j += 4) { y[j] += s * W[base + j]; y[j + 1] += s * W[base + j + 1]; y[j + 2] += s * W[base + j + 2]; y[j + 3] += s * W[base + j + 3]; } }
function addrow(y, W, base, n) { for (var j = 0; j < n; j += 4) { y[j] += W[base + j]; y[j + 1] += W[base + j + 1]; y[j + 2] += W[base + j + 2]; y[j + 3] += W[base + j + 3]; } }
function forward(active, dense, opts, nopt) {
  var i, j, k, s;
  for (j = 0; j < H; j++) { h0[j] = b0[j]; h1[j] = b1[j]; }
  for (j = 0; j < C; j++) c[j] = bc[j];
  for (i = 0; i < active.length; i++) addrow(h0, E, active[i] * H, H);
  for (i = 0; i < ND; i++) { s = dense[i]; if (s !== 0) axpy(h0, Wd, i * H, s, H); }
  for (i = 0; i < H; i++) { s = h0[i]; if (s > 0) axpy(h1, W1, i * H, s, H); }
  for (i = 0; i < H; i++) { s = h1[i]; if (s > 0) axpy(c, Wc, i * C, s, C); }
  var best = -1e30, arg = 0;
  for (k = 0; k < nopt; k++) {
    var o = opts[k], sc = 0;
    for (j = 0; j < OH; j++) t[j] = c[j];
    for (i = 0; i < OF; i++) { s = o[i]; if (s !== 0) axpy(t, Wo, i * OH, s, OH); }
    for (j = 0; j < OH; j++) if (t[j] > 0) sc += wo[j] * t[j];
    if (sc > best) { best = sc; arg = k; }
  }
  return arg;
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
function live() { var n0 = 0, n1 = 0, j; forward(active, dense, opts, 14); for (j = 0; j < H; j++) { if (h0[j] > 0) n0++; if (h1[j] > 0) n1++; } return [n0, n1]; }
"""
ctx = quickjs.Context(); ctx.eval(JS)
def timeit(expr, n, reps=5):
    best = 1e9
    for _ in range(reps):
        t0 = time.perf_counter(); ctx.eval(expr % n); best = min(best, time.perf_counter() - t0)
    return 1000 * best / n
dense_macs = 110 * 64 + 80 * 64 + 64 * 64 + 64 * 24 + 14 * (24 * 24 + 24)
net = timeit('runNet(%d)', 400); bfs = timeit('runBfs(%d)', 400)
reach = ctx.eval('bfs(220)'); live = json.loads(ctx.eval('JSON.stringify(live())'))
D = str(_REPO / 'docs/tank/traces/2026-11-06_20hkt_weak') + '/'
big = max((json.loads(l) for f in sorted(os.listdir(D)) if f.endswith('.jsonl') for l in open(D + f) if '"observation"' in l), key=lambda r: len(json.dumps(r['observation'])))
txt = json.dumps(big['observation']); ctx.set('OBS', txt)
parse = timeit('runParse(OBS, %d)', 300)
out = {'engine': 'pip quickjs 1.19.x on this 4-vCPU cloud VM (Intel Xeon), single thread; best of 5 repeats',
       'shape': 'sparse rows 110x64 + dense 80x64 + 64x64 + 64x24 + 14 options x (24x24+24); column-major, zero-skipping, inner loops unrolled by 4',
       'dense_multiply_adds_per_call': dense_macs, 'relu_live_units_h0_h1_of_64': live,
       'net_ms_per_call': round(net, 4), 'ns_per_nominal_multiply_add': round(1e6 * net / dense_macs, 2),
       'bfs_cells_reached': reach, 'bfs_ms': round(bfs, 4),
       'largest_official_observation_bytes': len(txt), 'json_parse_ms': round(parse, 4),
       'projection': {'assumed_calls': 600, 'assumed_scale_platform_x_load': 4.8,
                      'seat_s_net_only': round(net * 600 * 4.8 / 1000, 3),
                      'seat_s_net_plus_4_bfs_plus_parse': round((net + 4 * bfs + parse) * 600 * 4.8 / 1000, 3)},
       'note': 'synthetic random weights and inputs (random ReLU sparsity, not a trained net); arithmetic cost only, feature extraction other than BFS and parse is not included; the 3.2 platform factor and 1.5 load factor are repository constants, not re-measured'}
json.dump(out, open(str(_OUT / 'quickjs_cost_h64.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
