"""Probe the four official training.jsonl files committed on main for
observation-format facts. Read-only. Own-seat exports only."""
import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))

import json, glob, math, collections, sys
D = str(_REPO / 'docs/tank/traces/2026-11-06_20hkt_weak')
files = sorted(glob.glob(D + '/*_training.jsonl'))
HEAD4 = [(0,-1),(1,0),(0,1),(-1,0)]
out = {'files': [], 'n_decisions': 0}
ev_shapes = collections.defaultdict(collections.Counter)
ev_examples = {}
star_first = collections.Counter(); star_first_detail = []
crate_new = []
shell_max = 0; shell_sorted_me = [0,0]; shell_len = collections.Counter()
ev_len = collections.Counter(); ev_repeat = [0,0]
rcell = collections.Counter(); mecell = collections.Counter()
guard = []; gaps = collections.Counter(); respawn_cells = []
schemas = collections.Counter(); spawn_ok = [0,0]
tiles = collections.Counter(); obs_keys = collections.Counter(); me_keys=set(); rival_keys=set()
map_rows_present = 0; pick_kinds = collections.Counter(); bomb_seen = 0
maps = {}
for f in files:
    rows = [json.loads(l) for l in open(f)]
    meta = rows[0]; schemas[meta.get('schema')] += 1
    dec = [r for r in rows if 'observation' in r]
    outc = [r for r in rows if r.get('type') == 'outcome']
    out['n_decisions'] += len(dec)
    seed = meta.get('seed'); seat = dec[0]['seat']
    o0 = dec[0]['observation']
    SP = [(2,2),(18,2),(18,18),(2,18)]
    si = SP.index(tuple(o0['me']['cell']))
    spawn_ok[1] += 1; spawn_ok[0] += int(si == (seat + seed % 4) % 4)
    hull_ok = o0['me']['hull'] == (1 + si) % 4; tur_ok = o0['me']['turret'] == (3 + 2*si) % 8
    out['files'].append({'job': meta['job_id'], 'schema': meta.get('schema'), 'seed': seed, 'seat': seat,
        'decisions': len(dec), 'spawn_index': si, 'spawn_formula_ok': si == (seat + seed % 4) % 4,
        'hull_ok': hull_ok, 'turret_ok': tur_ok,
        'outcome_reason': outc[0].get('reason') if outc else None, 'calls': outc[0].get('calls') if outc else None,
        'ranks': outc[0].get('ranks') if outc else None})
    maps[meta['job_id']] = {'seed': seed, 'map': o0['map']}
    for row in o0['map']:
        tiles.update(row)
    prev = None; cur_map = None; prev_events = None
    for r in dec:
        o = r['observation']; me = o['me']
        obs_keys.update(o.keys()); me_keys |= set(me.keys())
        if 'map' in o: map_rows_present += 1; cur_map = o['map']
        if prev is not None: gaps[o['tick'] - prev['tick']] += 1
        # events
        ev_len[len(o['events'])] += 1
        for e in o['events']:
            ev_shapes[e[0]][tuple(type(x).__name__ for x in e[1:])] += 1
            ev_examples.setdefault(e[0], []).append(e) if len(ev_examples.get(e[0], [])) < 4 else None
        if prev is not None and o['events'] and prev['events']:
            ev_repeat[1] += 1
            # does the current list start with / contain the previous list as a prefix (inbox window)?
            pe, ce = prev['events'], o['events']
            ev_repeat[0] += int(len(ce) >= len(pe) and ce[:len(pe)] == pe or (len(ce) == 12 and any(ce[:k] == pe[-k:] for k in range(1, len(pe)+1))))
        # pickups
        pk = {(p[0], p[1], p[2]) for p in o['pickups']}
        for p in o['pickups']: pick_kinds[p[0]] += 0
        if prev is not None:
            ppk = {(p[0], p[1], p[2]) for p in prev['pickups']}
            for p in pk - ppk:
                if p[0] == 'star':
                    star_first[(o['tick'] % 50, o['tick'] - prev['tick'])] += 1
                    star_first_detail.append((o['tick'], prev['tick']))
                else:
                    cx, cy = int(p[1]), int(p[2])
                    crate_new.append({'job': meta['job_id'][:8], 'kind': p[0], 'tick': o['tick'], 'prev_tick': prev['tick'], 'cell': [cx, cy], 'tile': cur_map[cy][cx]})
        # shells
        n = len(o['shells']); shell_len[n] += 1; shell_max = max(shell_max, n)
        if n >= 2:
            d = [(s[0]-me['x'])**2 + (s[1]-me['y'])**2 for s in o['shells']]
            shell_sorted_me[1] += 1; shell_sorted_me[0] += int(all(d[i] <= d[i+1] + 1e-9 for i in range(n-1)))
        bomb_seen += len(o['bombs'])
        # rivals cell semantics
        for rv in o['rivals']:
            rival_keys |= set(rv.keys())
            fx, fy = rv['x'] - 0.5, rv['y'] - 0.5
            if rv['moving'] and (abs(fx - round(fx)) > 1e-6 or abs(fy - round(fy)) > 1e-6):
                dx, dy = HEAD4[rv['hull']]
                # candidate cells along the hull direction
                ox, oy = (math.floor(fx + 1e-9) if dx > 0 else math.ceil(fx - 1e-9)) if dx else round(fx), (math.floor(fy + 1e-9) if dy > 0 else math.ceil(fy - 1e-9)) if dy else round(fy)
                dest = (ox + dx, oy + dy); orig = (ox, oy)
                prog = abs(fx - ox) + abs(fy - oy)
                near = dest if prog >= 0.5 - 1e-9 else orig
                c = tuple(rv['cell'])
                tag = 'dest' if c == dest else 'orig' if c == orig else 'other'
                rcell[(tag, 'near=dest' if near == dest else 'near=orig')] += 1
        fx, fy = me['x'] - 0.5, me['y'] - 0.5
        if me['moving'] and (abs(fx - round(fx)) > 1e-6 or abs(fy - round(fy)) > 1e-6):
            dx, dy = HEAD4[me['hull']]
            ox, oy = (math.floor(fx + 1e-9) if dx > 0 else math.ceil(fx - 1e-9)) if dx else round(fx), (math.floor(fy + 1e-9) if dy > 0 else math.ceil(fy - 1e-9)) if dy else round(fy)
            c = tuple(me['cell'])
            mecell['dest' if c == (ox+dx, oy+dy) else 'orig' if c == (ox, oy) else 'other'] += 1
        for e in o['events']:
            if e[0] == 'respawn':
                guard.append({'tick': o['tick'], 'spawn_guard': me['effects'].get('spawn_guard'), 'respawn_xy': e[1:], 'me_cell': me['cell']})
        prev = o
out['schemas'] = dict(schemas)
out['spawn_formula_ok'] = spawn_ok
out['obs_top_keys'] = sorted(obs_keys); out['me_keys'] = sorted(me_keys); out['rival_keys'] = sorted(rival_keys)
out['map_tile_fraction_first_obs'] = {k: round(v / sum(tiles.values()), 4) for k, v in sorted(tiles.items())}
out['event_shapes'] = {k: {str(s): n for s, n in v.items()} for k, v in ev_shapes.items()}
out['event_examples'] = ev_examples
out['events_len_hist'] = dict(sorted(ev_len.items()))
out['events_prev_list_repeated'] = ev_repeat
out['call_gap_hist'] = dict(sorted(gaps.items()))
out['star_first_seen_(tick_mod_50,gap)'] = {str(k): v for k, v in sorted(star_first.items())}
out['crate_new'] = crate_new
out['shell_list_len_hist'] = dict(sorted(shell_len.items())); out['shell_sorted_by_dist_to_me_xy'] = shell_sorted_me
out['rival_cell_semantics_when_moving'] = {str(k): v for k, v in rcell.items()}
out['me_cell_semantics_when_moving'] = dict(mecell)
out['respawn_obs'] = guard
out['bomb_rows_seen'] = bomb_seen
json.dump(out, open(str(_OUT / 'official_format.json'), 'w'), indent=1, ensure_ascii=False)
json.dump(maps, open(str(_OUT / 'official_maps.json'), 'w'))
print(json.dumps(out, indent=1, ensure_ascii=False)[:9000])
