"""Wall time of tank.scripted.harness.play on this VM: sc45 in seat 0 against pool.draw_table opponents
through the node bridge. Throughput smoke only; 12 matches on unregistered sources, no place statistic is read."""
import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))

import json, random, time
from tank.scripted import harness, pool
from tank.scripted.harness import Bot, Bridge, play

b = Bridge()
cand = Bot('sc45', str(harness.REPO / 'tank/scripted/candidates/sc45.js'))
rng = random.Random(20261113)
tables = []; ticks = 0; t0 = time.perf_counter()
for i in range(12):
    kind, opp = pool.draw_table(rng, holdout=True)
    out = play(b, [cand] + [pool.ROSTER[n] for n in opp], 990_000_000 + i)
    tables.append(kind); ticks += out['ticks']
el = time.perf_counter() - t0
res = {'matches': 12, 'ticks': ticks, 'wall_s': round(el, 2), 's_per_match_one_process': round(el / 12, 3), 'ticks_per_s': round(ticks / el),
       'table_kinds': {k: tables.count(k) for k in sorted(set(tables))},
       'note': 'four JS bots per match through the node bridge; this 4-vCPU cloud VM; sources 990000000-990000011 are not in docs/tank/SEED_REGISTRY.json and no outcome is read from them'}
json.dump(res, open(str(_OUT / 'harness_speed.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
