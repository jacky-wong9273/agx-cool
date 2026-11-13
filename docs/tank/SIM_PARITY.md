# tank/sim: parity with the official engine, as far as it can be measured

This is the method and the result of comparing `tank/sim/` with official material. The rule-by-rule reading is in `docs/tank/SIM_SPEC.md`. All reports named here are in `docs/tank/traces/v10_impl_2026-11-13/`.

## What is compared

| Check | Official material | What must be equal |
|---|---|---|
| State replay | 30 public replays (2026-10-16, `simulation_version` `rsi-tank-3.0`, `rules_version` `rsi-tank-3.1`): one frame per tick with every tank, shell, bomb, pickup and terrain change, the global event stream and the final result | every tick's state, every event, the result |
| Observation replay | 26 own-seat policy-input exports from those matches (5,973 calls) | the ticks on which the seat is called, and every field of every observation |
| Map from seed | 30 matches whose seed is known (26 of the above, 4 exports of 2026-11-06) | all map rows, generated from the seed alone |
| Supply from seed | the 26 seeded matches | every star and every crate group, placed from the seed alone |
| Sample observation | the JSON printed in section 6 of the official text (seed 17) | `Arena(17).begin()[0]` |
| Schemas and constants | the two JSON schemas and the generated constant tables of the text | every constant; observations and packets validate |
| Later exports, solo replay | 76 own-seat exports of 2026-11-06 to 2026-11-09 (`rules_version` `rsi-tank-3.1`, 26,736 calls) that have no public replay | map and spawn from the seed; observation format; the seat's own call ticks, own state, rejection events and own shells (see below) |
| Section 11 examples | published ticks, rank and rejection count of two example strategies on three seeds | interface only (see Limits) |

A seat without an export is replayed from the frames: the commands it executed in a tick are read back from consecutive frames and events (`parity.infer_commands`) and applied directly, so such a seat is driven by its recorded effect, not by its unknown packets. A seat with an export is not forced. It is given the packets it actually returned, through the ordinary parser and command queue, and its call ticks and observations are compared as well. That is 26 seats on real packets and 94 seats on inferred commands. No spectator frame is used to fill in an observation.

`seeded` mode builds the map and places stars and crates from the seed. `oracle` mode would place supplies where the recording shows them; it is used only to localise a difference and is not the reported mode.

## Result

`sim_parity.json`, mode `seeded`:

| Quantity | Value |
|---|---|
| replays | 30 |
| ticks compared | 30,487 |
| ticks with any difference | 0 |
| replays with every state equal | 30 |
| replays with the result equal | 30 |
| exports | 26 |
| exports with equal call ticks | 26 |
| observations compared | 5,973 |
| observations with any difference | 0 |
| seeded matches with the map equal | 26 of 26 (first attempt 22, second 2, third 2) |
| seeded matches with spawn rule equal | 26 of 26 |
| stars placed as recorded | 414 of 414 |
| crate groups placed as recorded | 84 of 84 |

`sim_knockouts.json` repeats the run with one behaviour changed at a time. Ten alternatives break the corpus, which is what makes the default a recovered rule; five do not (`boost_free_turn=False`, `respawn_order=yx`, `respawn_order=insertion`, `shell_cell=back`, `shell_cell=front`), which is what makes those defaults choices or text-only rules.

`sim_tests.json`: the unit suite, including the full corpus differential as one test.

### Later exports (2026-11-06 to 2026-11-09)

The replay corpus is four weeks older than the official text. The repository's history also holds 76 later own-seat exports from live matches of the scripted line. They have no replay, so the other three seats' packets are unknown and a match cannot be reproduced. `tank/sim/exports.py` checks what one seat's inputs do determine (`sim_exports.json`):

| Quantity | Value |
|---|---|
| exports / calls | 76 / 26,736 |
| map equal to the map generated from the seed | 76 of 76 (attempt 1: 61, 2: 11, 3: 2, 4: 1, 5: 1); 70 of these seeds are not among the 30 above |
| spawn cell, hull and turret equal to the seed rule | 76 of 76 |
| exports with a format difference (keys, four decimals, shell order and cap, event cap and tuples, rival `cell` nearest, own `cell` destination) | 0 |
| first call at tick 1, never less than 2 ticks between calls | 76 of 76 |
| solo replay: calls where call tick, own state, rejection events and own shells are equal | 26,231 |
| solo replay: calls that differ and carry evidence of an outside cause | 505 |
| solo replay: calls that differ with no such evidence | 0 |
| own-shell sightings equal in half-cell and direction | 4,122 of 4,134 (the other 12 follow a shell the solo world lost to terrain it had not been told about, or a death) |

A solo replay runs the seat's recorded packets through the ordinary parser and queue on the real map with the three rivals parked out of play. When the recording shows something the seat did not cause (hit taken, death, respawn, a cell blocked by a tank, a supply, a shield point lost, a map re-sent with terrain the solo world did not change) the seat's state is copied from the recording and the comparison continues. The check is not vacuous: with `MOVE_TICKS` 4, `RELOAD_TICKS` 13, `FIRE_COOLDOWN` 6, `DECISION_GAP` 3 or `MAX_BOUNCES` 1 it reports 12,057, 2,201, 2,406, 17,833 and 106 unexplained calls (`mutations` in the report).

What it does not show: anything about rivals, visibility, damage, supply timing, bombs (none was placed) or any skill other than shield (all 76 seats carried it). It also cannot tell when a shell ends: 1,748 shells that only the solo world still had were removed, 816 at a call that reports `hit_dealt`, 816 with a rival within two cells, 58 after another outside event and 58 with no rival in view (a hidden rival or a rival's shell; not attributable). `MAX_BOUNCES` 3 is accordingly not noticed.

## Limits

1. The corpus is one day of one engine revision, one map size, default length and lives. Rules it never exercises are listed in `SIM_SPEC.md` as TEXT, CHOICE or OPEN: swapped-position shell clash, pierce at a mixed corner, a bomb that covers only the start cell of a moving tank, respawn away from the spawn cell, more than 12 visible shells, `out_of_bounds` and `bomb_cooldown` rejections, a shared first rank, budget forfeits, sizes other than 21.
2. Only the 26 exported seats run through the packet parser and the queue with real packets; the other 94 are replayed from frames. A queue rule that the exported seats never used (the boost free turn) is therefore confirmed by frames only.
3. The engine revision behind the current text is not stated. The text is newer (2026-11-11) than the replays (2026-10-16). The latest official data examined is of 2026-11-09, and for it only the checks of the solo replay are available.
4. The published outcomes of the section 11 examples are not reproducible: the built-in opponents of the official local engine and their random stream are not published. `sim_conformance_s11.json` records an interface pass (no fault, full length) and the outcome mismatch.
5. Platform CPU time is not modelled beyond a scale factor that has not been measured for v10.

This is evidence of agreement on the material above. It is not a claim that the simulator equals the official engine everywhere.

## Reproduce

```
git fetch origin cursor/tank-v8-4-sim-parity-467b          # the corpus lives in this branch's history
python3 -m tank.sim.corpus --out /tmp/tank_corpus
C=/tmp/tank_corpus/docs/tank/traces/platform
python3 -m tank.sim.parity --corpus $C --out sim_parity.json
python3 -m tank.sim.parity --corpus $C --knockouts --out sim_knockouts.json
python3 -m tank.sim.conformance --out sim_conformance_s11.json
git fetch origin main cursor/tank-sc4-terrain-dig-8bfc        # the later exports live in these histories
python3 -m tank.sim.exports --mutations --out sim_exports.json
python3 -m tank.sim.tests.run --out sim_tests.json
```

Python 3.12 standard library and Node 22; no other dependency. The corpus files are not copied into this branch; their sha256 are in `sim_parity.json` `files_sha256`.
