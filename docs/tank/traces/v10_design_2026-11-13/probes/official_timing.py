import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))
import json, glob, collections
D = str(_REPO / 'docs/tank/traces/2026-11-06_20hkt_weak')
R = {}
star_at_mult = {'obs_at_tick_mult50': 0, 'no_star_at_mult50_then_new_star_within_2_ticks': 0, 'new_star_first_seen_at_mult50': 0}
crate_at_phase = {'obs_at_spawn_tick': 0, 'no_crate_at_spawn_tick_then_new_crates_within_2_ticks': 0, 'new_crates_first_seen_at_spawn_tick': 0}
ht = collections.Counter(); hd = collections.Counter(); died = collections.Counter()
waves = []
for f in sorted(glob.glob(D + '/*_training.jsonl')):
    rows = [json.loads(l) for l in open(f)]
    dec = [r for r in rows if 'observation' in r]; seat = dec[0]['seat']; job = rows[0]['job_id'][:8]
    obs = [r['observation'] for r in dec]
    for i, o in enumerate(obs):
        stars = {(p[1], p[2]) for p in o['pickups'] if p[0] == 'star'}
        crates = {(p[0], p[1], p[2]) for p in o['pickups'] if p[0] != 'star'}
        prev = obs[i - 1] if i else None
        pstars = {(p[1], p[2]) for p in prev['pickups'] if p[0] == 'star'} if prev else set()
        pcr = {(p[0], p[1], p[2]) for p in prev['pickups'] if p[0] != 'star'} if prev else set()
        if o['tick'] % 50 == 0 and o['tick'] > 0:
            star_at_mult['obs_at_tick_mult50'] += 1
            if stars - pstars: star_at_mult['new_star_first_seen_at_mult50'] += 1
            if not stars and i + 1 < len(obs) and obs[i + 1]['tick'] - o['tick'] <= 2 and any(p[0] == 'star' for p in obs[i + 1]['pickups']):
                star_at_mult['no_star_at_mult50_then_new_star_within_2_ticks'] += 1
        if o['tick'] % 150 == 75:
            crate_at_phase['obs_at_spawn_tick'] += 1
            if crates - pcr: crate_at_phase['new_crates_first_seen_at_spawn_tick'] += 1
            if i + 1 < len(obs) and obs[i + 1]['tick'] - o['tick'] <= 2:
                nxt = {(p[0], p[1], p[2]) for p in obs[i + 1]['pickups'] if p[0] != 'star'}
                if len(nxt - crates) >= 4: crate_at_phase['no_crate_at_spawn_tick_then_new_crates_within_2_ticks'] += 1
        for e in o['events']:
            if e[0] == 'hit_taken': ht[('a_is_own_seat' if e[1] == seat else 'a_other_seat_or_-1', 'b=%d' % e[2])] += 1
            if e[0] == 'hit_dealt': hd[('a_is_own_seat' if e[1] == seat else 'a_other_seat', 'b=%d' % e[2])] += 1
            if e[0] == 'died': died[e[1]] += 1
    # crate waves vs the two candidate rules
    for T in range(75, 1200, 150):
        before = [o for o in obs if o['tick'] <= T]; after = [o for o in obs if T < o['tick'] <= T + 40]
        if not before or not after: continue
        b = before[-1]; kind = 'ammo' if (T // 150) % 2 == 0 else 'repair'
        nb = [p for p in b['pickups'] if p[0] != 'star']
        bset = {(p[0], p[1], p[2]) for p in nb}
        new = set()
        for o in after[:3]:
            new |= {(p[0], p[1], p[2]) for p in o['pickups'] if p[0] != 'star'} - bset
        waves.append({'job': job, 'T': T, 'kind_expected': kind, 'last_obs_tick_before': b['tick'], 'non_star_before': len(nb),
                      'same_kind_before': sum(1 for p in nb if p[0] == kind), 'new_crates': len(new), 'new_kinds': sorted({p[0] for p in new}),
                      'official_rule_predicts_spawn': len(nb) + 4 <= 8, 'sim_rule_predicts_spawn': sum(1 for p in nb if p[0] == kind) == 0})
R['star_phase'] = star_at_mult; R['crate_phase'] = crate_at_phase
R['hit_taken_fields'] = {str(k): v for k, v in ht.items()}; R['hit_dealt_fields'] = {str(k): v for k, v in hd.items()}
R['died_payload_values'] = {str(k): v for k, v in sorted(died.items())}
close = [w for w in waves if T - w['last_obs_tick_before'] <= 400]
R['crate_waves'] = waves
R['crate_rule_agreement'] = {
    'n_waves': len(waves),
    'official_rule_matches_observed': sum(1 for w in waves if w['official_rule_predicts_spawn'] == (w['new_crates'] >= 4)),
    'sim_rule_matches_observed': sum(1 for w in waves if w['sim_rule_predicts_spawn'] == (w['new_crates'] >= 4))}
json.dump(R, open(str(_OUT / 'official_timing.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in R.items() if k != 'crate_waves'}, indent=1))
for w in waves: print(w)
