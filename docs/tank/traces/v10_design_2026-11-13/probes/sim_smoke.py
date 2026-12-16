"""Targeted smoke checks of tank/scripted/engine/sim.py (frozen v8.12a engine)
against the current official rules text. These show what the SIMULATOR does;
they are not official-parity results. The engine is not modified; the only output is sim_smoke.json beside this folder."""
import pathlib as _pl, sys as _sys
_OUT = _pl.Path(__file__).resolve().parents[1]
_REPO = _pl.Path(__file__).resolve().parents[5]
_sys.path.insert(0, str(_REPO))

import json, sys, time, random, collections
from tank.scripted.engine.sim import Match, Shell, Bomb, Pickup
from tank.scripted.engine.constants import CELL_UNITS as U
from tank.scripted.engine import arena

N = 21
OPEN = ['s' * N] + ['s' + '.' * (N - 2) + 's' for _ in range(N - 2)] + ['s' * N]
def mk(loadouts=None, rows=None, seed=1, **kw):
    return Match(seed=seed, map_rows=list(rows or OPEN), reward_mode='place_only', rules='official',
                 shell_rules='platform', engine='platform', loadouts=loadouts or ['shield'] * 4, **kw)
def put(t, x, y, hull=None, turret=None):
    t.ux, t.uy = x * U + U // 2, y * U + U // 2
    t.go_left = 0; t.moving = False
    if hull is not None: t.hull = hull
    if turret is not None: t.turret = turret
def step(m, dec=None):
    m.begin(); return m.finish(dec or {})
def park(m, keep=()):
    # move tanks out of the way into separate quiet cells
    spots = [(3, 17), (5, 17), (7, 17), (9, 17)]
    for t in m.tanks:
        if t.seat not in keep: put(t, *spots[t.seat])
R = {}

# S1 boost: turn,turn,go in one tick?
m = mk(['boost'] * 4); t = m.tanks[0]; park(m, keep=(0,)); put(t, 10, 10, hull=0)
t.boost = 40; t.queue = [{'type': 'turn', 'side': 'right'}, {'type': 'turn', 'side': 'right'}, {'type': 'go'}]
t.last_call = 10**6  # do not call; run the preset queue
step(m)
R['S1_boost_double_turn'] = {'sim_hull_after_tick1': t.hull, 'sim_moving_after_tick1': t.moving, 'sim_queue_left': len(t.queue),
    'sim_behaviour': 'both turns free; go starts in the same tick',
    'official_text': 'only the first turn scanned in a tick is free under boost; second turn takes the hull slot, go waits a tick',
    'differs_from_official_text': bool(t.moving)}

# S2 star visible in the observation of tick 50?
m = mk(); park(m)
for _ in range(49): step(m)
m.begin(); obs50 = m.observation(0, consume=False); m.finish({})
m.begin(); obs51 = m.observation(0, consume=False); m.finish({})
R['S2_star_spawn_phase'] = {'sim_star_in_obs_tick50': any(p[0] == 'star' for p in obs50['pickups']), 'obs50_tick': obs50['tick'],
    'sim_star_in_obs_tick51': any(p[0] == 'star' for p in obs51['pickups'])}

# S3 crate sites and same-kind rule
m = mk(seed=7); park(m)
waves = []
seen_alive = set()
for _ in range(700):
    m.begin(); now = {(p.kind, p.cell) for p in m.pickups if p.alive and p.kind != 'star'}
    new = now - seen_alive
    if new: waves.append({'tick': m.tick, 'kinds': sorted({k for k, _ in new}), 'cells': sorted(c for _, c in new)})
    seen_alive = now
    m.finish({})
    if m.tick in (100, 300, 450, 600):  # simulate every crate being collected
        for p in m.pickups:
            if p.kind != 'star': p.alive = False
        m.pickups = [p for p in m.pickups if p.alive]; seen_alive = set()
    for p in list(m.pickups):  # keep stars from blocking nothing
        pass
R['S3_crate_waves_all_collected_between'] = waves
m = mk(seed=7); park(m); n_new = []
prev = 0
for _ in range(400):
    step(m)
    c = sum(1 for p in m.pickups if p.alive and p.kind == 'ammo')
    if c != prev: n_new.append({'tick': m.tick, 'ammo_alive': c}); prev = c
R['S3_ammo_not_respawned_while_any_ammo_alive'] = n_new
grass_orbits = 0; tot = 0
for i in range(40):
    mm = Match(seed=i, map_name='platform', reward_mode='place_only', rules='official', shell_rules='platform', engine='platform')
    for kind, cells in mm._supply.items():
        tot += 1; grass_orbits += int(any(mm.tiles[y][x] == 'g' for x, y in cells))
R['S3_supply_orbits_with_grass_cells'] = [grass_orbits, tot]

# S4 rival cell while moving (first third of a move)
m = mk(); park(m, keep=(0, 1)); a, b = m.tanks[0], m.tanks[1]
put(a, 10, 10, hull=1); put(b, 10, 13)
a.queue = [{'type': 'go'}]; a.last_call = 10**6; b.last_call = 10**6
step(m)
m.tick += 0
ob = m.observation(1, consume=False)
rv = [r for r in ob['rivals'] if r['seat'] == 0][0]
R['S4_rival_cell_while_moving'] = {'rival_x': rv['x'], 'rival_y': rv['y'], 'sim_rival_cell': rv['cell'], 'origin_cell': [10, 10], 'dest_cell': [11, 10],
    'official_export_semantics': 'nearest cell (origin until half way): 365/365 moving-rival rows in 4 official files'}

# S5 respawn with the spawn cell occupied
m = mk(); park(m); v, blocker = m.tanks[0], m.tanks[1]
sx, sy = arena.SPAWN_CELLS[m.spawn_of(0)]
put(v, 10, 10); put(blocker, sx, sy)
for t in m.tanks: t.last_call = 10**6
m.hurt(v, 3, 2); m._resolve_deaths()
dead_tick = m.tick
for _ in range(80): step(m)
R['S5_respawn_spawn_occupied'] = {'ticks_after_death': m.tick - dead_tick, 'sim_alive': v.alive, 'sim_lives': v.lives,
    'official_text': 'BFS from the spawn to the nearest passable free cell', 'differs_from_official_text': not v.alive}

# S6a bomb: tank leaving the cross on the explosion tick (origin inside, destination outside)
m = mk(); park(m, keep=(0, 1)); o, w = m.tanks[0], m.tanks[1]
put(o, 5, 5); put(w, 10, 12, hull=2)   # w at reach 2 below the bomb cell (10,10)
for t in m.tanks: t.last_call = 10**6
m.bombs.append(Bomb(10 * U + U // 2, 10 * U + U // 2, 1, 0)); o.bomb_active = True
w.queue = [{'type': 'go'}]
hp0 = w.hp; step(m)
R['S6a_bomb_tank_leaving_cross'] = {'sim_hp_before': hp0, 'sim_hp_after': w.hp, 'sim_hit': w.hp < hp0,
    'official_text': 'a moving tank is tested on both its origin and destination cells', 'differs_from_official_text': w.hp == hp0}
# S6b bomb vs last tick of spawn guard
m = mk(); park(m, keep=(0, 1)); o, w = m.tanks[0], m.tanks[1]
put(o, 5, 5); put(w, 10, 11)
for t in m.tanks: t.last_call = 10**6
w.spawn_guard = 1
m.bombs.append(Bomb(10 * U + U // 2, 10 * U + U // 2, 1, 0)); o.bomb_active = True
hp0 = w.hp; step(m)
R['S6b_bomb_on_last_spawn_guard_tick'] = {'sim_hp_before': hp0, 'sim_hp_after': w.hp,
    'official_text': 'damage is applied before the end-of-tick decrement, so a guard with 1 tick left absorbs', 'differs_from_official_text': w.hp < hp0}
# S6c pickup and lethal bomb on the same tick
m = mk(); park(m, keep=(0, 1)); o, w = m.tanks[0], m.tanks[1]
put(o, 5, 5); put(w, 10, 11); w.hp = 2
for t in m.tanks: t.last_call = 10**6
m.pickups.append(Pickup('star', 10 * U + U // 2, 11 * U + U // 2))
m.bombs.append(Bomb(10 * U + U // 2, 10 * U + U // 2, 1, 0)); o.bomb_active = True
step(m)
R['S6c_pickup_and_lethal_bomb_same_tick'] = {'sim_stars': w.stars, 'sim_alive': w.alive,
    'official_text': 'damage and deaths resolve before pickups are collected', 'differs_from_official_text': w.stars == 1 and not w.alive}

# S7 kill credit: two rival shells, 1 damage each, on a 2-hp tank in one tick
m = mk(); park(m, keep=(2,)); tgt = m.tanks[2]; put(tgt, 10, 10); tgt.hp = 2
for t in m.tanks: t.last_call = 10**6
for owner, (x, y, d) in ((0, (8, 10, 2)), (1, (12, 10, 6))):
    s = Shell(ux=(x + (1 if owner == 0 else -1)) * U + U // 2, uy=y * U + U // 2, direc=d, owner=owner, kind='std'); s.fresh = False
    m.shells.append(s)
step(m)
R['S7_two_attackers_joint_kill'] = {'sim_target_alive': tgt.alive, 'sim_kills': [t.kills for t in m.tanks],
    'official_text': 'every non-self attacker on the lethal tick is credited', 'differs_from_official_text': (not tgt.alive) and sum(t.kills for t in m.tanks) == 1}

# S8 event payloads
m = mk(); park(m, keep=(0, 2)); sh, tgt = m.tanks[0], m.tanks[2]; put(sh, 5, 10); put(tgt, 10, 10); tgt.hp = 1
for t in m.tanks: t.last_call = 10**6
s = Shell(ux=9 * U + U // 2, uy=10 * U + U // 2, direc=2, owner=0, kind='std'); s.fresh = False; m.shells.append(s)
step(m)
R['S8_event_payloads'] = {'sim_target_events': tgt.events, 'sim_shooter_events': sh.events,
    'official_doc_and_export': '["hit_taken", shooter, damage], ["hit_dealt", target, damage], ["died", killer|-1]'}

# S9 shell list is neither capped nor sorted
m = mk(); park(m, keep=(0,)); me = m.tanks[0]; put(me, 10, 10)
for i in range(15):
    s = Shell(ux=(3 + i) * U + U // 2, uy=8 * U + U // 2, direc=2, owner=0, kind='std'); s.fresh = False; m.shells.append(s)
ob = m.observation(0, consume=False)
d = [(s[0] - me.x) ** 2 + (s[1] - me.y) ** 2 for s in ob['shells']]
R['S9_shell_list'] = {'sim_len': len(ob['shells']), 'official_cap': 12, 'sim_sorted_by_distance': d == sorted(d)}

# S10 bomb cooldown while dead
m = mk(); park(m); v = m.tanks[0]
for t in m.tanks: t.last_call = 10**6
v.bomb_cd = 30; m.hurt(v, 3, 2); m._resolve_deaths()
for _ in range(29): step(m)
R['S10_bomb_cd_while_dead'] = {'sim_bomb_cd_after_29_dead_ticks': v.bomb_cd, 'official_text': 'skill and bomb cooldowns keep running while dead',
    'differs_from_official_text': v.bomb_cd == 30}

# S11 maps
pm = arena.platform_maps()
cnt = collections.Counter()
for rows in pm:
    for y in range(1, N - 1): cnt.update(rows[y][1:N - 1])
tot = sum(cnt.values())
R['S11_platform_maps'] = {'recorded_maps': len(pm), 'distinct': len(set(pm)), 'with_transpose': 2 * len(set(pm)),
    'interior_tile_fraction': {k: round(v / tot, 4) for k, v in sorted(cnt.items())},
    'official_generator_raw_thresholds': {'s': .06, 'b': .15, 'm': .07, 'g': .13, 'w': .04, '.': .55},
    'cleared_cells_of_361': 49}
cnt = collections.Counter()
for sd in range(32):
    rows = arena.generate_arena(sd)
    for y in range(1, N - 1): cnt.update(rows[y][1:N - 1])
tot = sum(cnt.values())
R['S11_local_arena_generator_interior_tile_fraction'] = {k: round(v / tot, 4) for k, v in sorted(cnt.items())}

# S12 determinism + raw engine throughput on this VM (no policy network, no JS bridge)
def run(seed, policy_seed, ticks=1200):
    m = Match(seed=seed, map_name='platform', reward_mode='place_only', rules='official', shell_rules='platform', engine='platform')
    rng = random.Random(policy_seed); n_dec = 0; t_obs = 0.0
    while True:
        acting = m.begin()
        if not acting and m.finished: break
        dec = {}
        for s in acting:
            t0 = time.perf_counter(); m.observation(s); t_obs += time.perf_counter() - t0; n_dec += 1
            r = rng.random()
            cmds = [{'type': 'aim', 'dir': rng.randrange(8)}]
            if r < 0.3: cmds.append({'type': 'fire'})
            cmds.append({'type': 'turn', 'side': 'left'} if rng.random() < 0.3 else {'type': 'go'})
            dec[s] = cmds
        _, done = m.finish(dec)
        if done: break
    sig = [(t.kills, t.stars, t.lives, t.deaths, t.shots, t.hp, t.ux, t.uy) for t in m.tanks]
    return sig, m.tick, n_dec, t_obs
a = run(11, 5); b = run(11, 5)
t0 = time.perf_counter(); ticks = 0; decs = 0; tobs = 0.0
for sd in range(6):
    sig, tk, nd, to = run(100 + sd, sd); ticks += tk; decs += nd; tobs += to
el = time.perf_counter() - t0
R['S12_determinism_and_throughput'] = {'same_seed_same_result': a[0] == b[0] and a[1] == b[1],
    'matches': 6, 'ticks': ticks, 'decisions': decs, 'wall_s': round(el, 3), 'ticks_per_s_one_core': round(ticks / el),
    'matches_per_s_one_core': round(6 / el, 2), 'observation_share_of_wall': round(tobs / el, 3),
    'note': 'random-command python policy, one process on this 4-vCPU cloud VM; not an RTX 4080 host measurement'}
json.dump(R, open(str(_OUT / 'sim_smoke.json'), 'w'), indent=1, ensure_ascii=False, default=str)
print(json.dumps(R, indent=1, ensure_ascii=False, default=str))
