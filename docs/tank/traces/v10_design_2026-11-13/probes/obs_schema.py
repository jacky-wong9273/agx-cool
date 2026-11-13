"""Compare the key sets of a simulator observation with the key sets seen in the four official own-seat exports.
Shows schema differences only; values are not compared here."""
import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))

import glob, json
from tank.scripted.engine.sim import Match

off = {'top': set(), 'me': set(), 'rival': set(), 'first_top': set(), 'types': {}}
n = 0; off_keys = {}; off_dec = {}; sim_dec = {}
def _dec(o, into):
    for v in [o['me']['x'], o['me']['y']] + [w for r in o.get('rivals', []) for w in (r['x'], r['y'])]:
        t = repr(float(v)); d = len(t.split('.')[1]) if '.' in t else 0
        into[d] = into.get(d, 0) + 1
for f in sorted(glob.glob(str(_REPO / 'docs/tank/traces/2026-11-06_20hkt_weak/*_training.jsonl'))):
    first = True
    for l in open(f):
        r = json.loads(l)
        if 'observation' not in r: continue
        o = r['observation']; n += 1; _dec(o, off_dec)
        off['top'] |= set(o); off['me'] |= set(o['me'])
        if first: off['first_top'] |= set(o); first = False
        for rv in o.get('rivals', []): off['rival'] |= set(rv)
        for k, v in o.items(): off['types'].setdefault(k, set()).add(type(v).__name__)
        for k in o: off_keys[k] = off_keys.get(k, 0) + 1
sim = {'top': set(), 'me': set(), 'rival': set(), 'types': {}}
import random
rng = random.Random(1); sim_n = 0; sim_keys = {}
for seed in range(1, 9):
    m = Match(seed=seed, map_name='platform', max_ticks=1200, reward_mode='place_only', loadouts=['shield'] * 4,
              rules='official', shell_rules='platform', engine='platform')
    for _ in range(1200):
        acting = m.begin(); dec = {}
        for s in acting:
            o = m.observation(s); sim_n += 1; _dec(o, sim_dec)
            sim['top'] |= set(o); sim['me'] |= set(o['me'])
            for k in o: sim_keys[k] = sim_keys.get(k, 0) + 1
            for rv in o.get('rivals', []): sim['rival'] |= set(rv)
            for k, v in o.items(): sim['types'].setdefault(k, set()).add(type(v).__name__)
            dec[s] = [rng.choice([{'type': 'go'}, {'type': 'go'}, {'type': 'turn', 'side': 'left'}, {'type': 'turn', 'side': 'right'}, {'type': 'aim', 'dir': rng.randrange(8)}])]
        _, done = m.finish(dec)
        if done: break
res = {'official_observations': n, 'sim_observations': sim_n,
       'top_key_presence_fraction': {k: {'official': round(off_keys.get(k, 0) / n, 4), 'sim': round(sim_keys.get(k, 0) / sim_n, 4)} for k in sorted(set(off_keys) | set(sim_keys))}}
for k in ('top', 'me', 'rival'):
    res[k] = {'only_in_official': sorted(off[k] - sim[k]), 'only_in_sim': sorted(sim[k] - off[k]), 'common': len(off[k] & sim[k])}
res['top_level_value_types'] = {k: {'official': sorted(off['types'].get(k, [])), 'sim': sorted(sim['types'].get(k, []))}
                                for k in sorted(set(off['types']) | set(sim['types'])) if off['types'].get(k) != sim['types'].get(k)}
res['coordinate_decimal_places_hist'] = {'official': {str(k): v for k, v in sorted(off_dec.items())}, 'sim': {str(k): v for k, v in sorted(sim_dec.items())}}
res['official_top_keys_first_packet'] = sorted(off['first_top'])
json.dump(res, open(str(_OUT / 'obs_schema.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
