"""Try to reproduce official maps from the exported seed using the generator
described in the official docs (section 5/13). Exploratory: the docs elide the
exact stream-string format, so several plausible variants are tried."""
import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))

import json, random, itertools
maps = json.load(open(str(_OUT / 'official_maps.json')))
N = 21
def rot(x, y, n=N): return (n - 1 - y, x)
def orbit(x, y):
    pts = []; c = (x, y)
    for _ in range(4):
        if c not in pts: pts.append(c)
        c = rot(*c)
    return pts
def tile(r):
    return 's' if r < .06 else 'b' if r < .21 else 'm' if r < .28 else 'g' if r < .41 else 'w' if r < .45 else '.'
SP = [(2,2),(18,2),(18,18),(2,18)]
STAR = [(10,10),(7,10),(13,10),(10,7),(10,13)]
cleared = set()
for sx, sy in SP:
    for dy in (-1,0,1):
        for dx in (-1,0,1): cleared.add((sx+dx, sy+dy))
for dy in (-1,0,1):
    for dx in (-1,0,1): cleared.add((10+dx, 10+dy))
cleared |= set(STAR)
def orders():
    half = N // 2
    yield 'rowmajor_interior', [(x, y) for y in range(1, N-1) for x in range(1, N-1)]
    yield 'colmajor_interior', [(x, y) for x in range(1, N-1) for y in range(1, N-1)]
    yield 'rowmajor_all', [(x, y) for y in range(N) for x in range(N)]
    yield 'colmajor_all', [(x, y) for x in range(N) for y in range(N)]
    yield 'quad_y_x', [(x, y) for y in range(1, half+1) for x in range(1, half+1)]
    yield 'quad_x_y', [(x, y) for x in range(1, half+1) for y in range(1, half+1)]
    yield 'quad_y_x_h', [(x, y) for y in range(1, half) for x in range(1, half+1)] + [(half, half)]
    yield 'quad_all_y_x', [(x, y) for y in range(0, half+1) for x in range(0, half+1)]
def gen(rng, order, skip_border_draw, skip_cleared_draw):
    t = [['?'] * N for _ in range(N)]; seen = set()
    for x, y in order:
        if (x, y) in seen: continue
        cells = orbit(x, y); seen |= set(cells)
        border = any(cx in (0, N-1) or cy in (0, N-1) for cx, cy in cells)
        if border and skip_border_draw:
            k = 's'
        elif skip_cleared_draw and any(c in cleared for c in cells):
            k = '.'
        else:
            k = tile(rng.random())
            if border: k = 's'
        for cx, cy in cells: t[cy][cx] = k
    for cx, cy in cleared: t[cy][cx] = '.'
    return t
fmts = ['tank-v3-map:{seed}:{a}', 'tank-v3-map:{seed}:{a} ', 'tank-v3-map::{seed}:{a}', 'tank-v3-map:{a}:{seed}',
        'tank-v3-map:{seed}', 'tank-v3-map:{seed}:{n}:{a}', 'tank-v3-map:{n}:{seed}:{a}', 'tank-v3-map:{seed}:{n}', 'tank-v3-map:{seed}:{a}:{n}']
best = {}
hits = []
for job, v in maps.items():
    seed, target = v['seed'], v['map']
    cmp_cells = [(x, y) for y in range(1, N-1) for x in range(1, N-1) if (x, y) not in cleared]
    for fmt in fmts:
        for a in range(0, 8):
            for seedform in ('str', 'int'):
                if seedform == 'int' and fmt != fmts[0]: continue
                for (oname, order), sb, sc in itertools.product(list(orders()), (True, False), (True, False)):
                    if seedform == 'str':
                        rng = random.Random(fmt.format(seed=seed, a=a, n=N))
                    else:
                        rng = random.Random(seed + a)
                    t = gen(rng, order, sb, sc)
                    agree = sum(1 for x, y in cmp_cells if t[y][x] == target[y][x]) / len(cmp_cells)
                    key = (fmt if seedform == 'str' else 'int(seed+a)', oname, sb, sc)
                    if agree > best.get(job, (0,))[0]: best[job] = (agree, key, a)
                    if agree > 0.999: hits.append((job[:8], key, a))
print('exact hits:', hits[:20], len(hits))
for j, b in best.items(): print(j[:8], 'best agree', round(b[0], 3), b[1], 'attempt', b[2])
json.dump({'exact_hits': [[h[0], list(map(str, h[1])), h[2]] for h in hits], 'best': {j[:8]: [round(b[0], 4), list(map(str, b[1])), b[2]] for j, b in best.items()}}, open(str(_OUT / 'mapgen_probe.json'), 'w'), indent=1)
