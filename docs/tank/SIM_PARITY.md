# tank/sim: parity with the official engine, as far as it can be measured

This is the method and the result of comparing `tank/sim/` with official material. The rule-by-rule reading is in `docs/tank/SIM_SPEC.md`. The sections up to "Limits" describe the construction set and its reports in `docs/tank/traces/v10_impl_2026-11-13/`. The section "Follow-up of 2026-11-13" describes the held-out sets, the wider export checks and the validation stamp, with reports in `docs/tank/traces/v10_followup_2026-11-13/`.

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

## Follow-up of 2026-11-13: held-out replays, all exports, validation stamp

**Split.** `tank/sim/corpus.py` names eight official replay sets. `platform_2026-10-16` (30 replays) is the construction set: the engine was written and debugged against it. The other seven (44 replays of 2026-10-14 to 2026-11-09, each with the export of the recorded seat) are held out: their replays were first run after the engine was complete, and no rule was changed because of them. One qualification: for 13 of the 44 (all of 2026-11-09) the own-seat export, though not the replay, was among the files the first round ran its seat-alone check on while the engine was being written. The other three seats and the global state of those matches, and all of the other 31 matches, were first read in the follow-up. The test suite keeps the two roles apart (`OfficialCorpus`, `OfficialHeldOut`), and `sim_parity.json` reports per set and per role.

**Identity.** A seat that has an export is driven by that export's packets and compared with that export's observations. Files are paired by the job id in their names, and `parity.identity` then checks the pair against the contents of both files before it counts: the export's `job_id` and `rules_version` are the replay's, all rows are of one seat, the metadata names exactly one participant for that seat, every observation's `me.seat` is that seat, and the export's outcome (`ranks`, `steps`) is the replay's result. A pair that fails is reported and not counted as equal; all 70 pairs pass. A seat without an export is driven by the commands read back from the frames, and what the frames show it doing in one tick must fit the command slots of one tick (`parity.slot_faults`).

| Quantity | Construction | Held-out | All |
|---|---|---|---|
| replays / ticks / ticks differing | 30 / 30,487 / 0 | 44 / 47,166 / 0 | 74 / 77,653 / 0 |
| results equal | 30 | 44 | 74 |
| exports / observations / observations differing | 26 / 5,973 / 0 | 44 / 12,694 / 0 | 70 / 18,667 / 0 |
| maps from the seed | 26 of 26 | 44 of 44 | 70 of 70 |
| stars / crate groups placed as recorded | 414 / 84 | 737 / 158 | 1,151 / 242 |

**Knockouts on all 74 replays** (`sim_knockouts.json`): `boost_free_turn=False` 1,470 ticks, `brick_damage_resends_map=False` 900 observations, `crate_cap=before` 33,842 ticks, `death_cell=start` 8,683, `fire_cd_runs_while_dead=False` 17,436, `fire_reject_first=fire_cooldown` 1, `mixed_corner=destructible` 8,426, `pickup_needs_stationary=False` 9,031, `reveal_extra=0` 1,630, `reveal_extra=1` 798, `rival_cell=destination` 1,854 observations, `spent_shield_ends=False` 2,742. Not separated by the replays: both alternative respawn orders (refuted by one official respawn in the exports, below), `crate_tries=7` and `pierce_mixed_corner=destructible` (not distinguishable by anything in the repository).

**Exports checked alone** (`sim_exports.json`): the export-only directories hold 237 files of 235 matches (two files are byte-identical copies), 56,558 calls from 2026-10-14 to 2026-11-09. 215 of the 235 have no replay anywhere; 20 also have a replay in a held-out set (13 of 2026-11-09, 7 of 2026-10-14) and are checked in full above as well. On the 235: map and spawn follow from the seed in 235 of 235; no format difference; solo replay 54,843 calls equal, 1,715 differing after an outside event recorded in the export, 0 unexplained; own shells equal in 7,702 of 7,716 sightings. Two outside causes were added for this wider set, each tied to a recorded event: the seat's shell officially hit a rival (`hit_dealt`) while the solo copy flew on and came back, and a rival's shell changed terrain ahead of the seat's shell. The mutation check is unchanged in kind (on the 74 exports of November, which the first round counted as 76 files: `MOVE_TICKS` 4 leaves 11,787 calls unexplained, `RELOAD_TICKS` 13 2,152, `FIRE_COOLDOWN` 6 2,354, `DECISION_GAP` 3 17,437, `MAX_BOUNCES` 1 93; `MAX_BOUNCES` 3 and `BOMB_COOLDOWN` 41 are not noticed, as before).

**Three checks that only the exports allow** (all 285 distinct exports, 68,943 observations: 84 that lie beside the replays, 70 of them paired with one, and 201 more from the export-only directories):

| Check | Result |
|---|---|
| Respawn cell against the search | 516 respawns; 515 on the spawn cell; 1 beside an occupied spawn, reproduced by layer order `(x, y)` and by neither alternative |
| Shell list order at exactly equal distances | 131 ties; 122 equal in double precision and listed in creation order; 9 where the doubles differ, all following the unrounded-position key; 0 pairs out of order |
| The strategy file named by `source_hash` returns the recorded packets | 230 exports have a file in this repository (v5 135, sc1 74, v7 13, v6 8): 54,237 of 54,237 packets equal under Node and under QuickJS; 55 exports name a file that is not in the repository |

**Validation stamp.** `python3 -m tank.sim.validate --out <dir> --stamp` runs all of the above and the unit suite, and writes `tank/sim/VALIDATED.json`: the sha256 of the seven engine files, the counts, and the digests of four reference matches. It passes only if every set was available and nothing differed. `tank/v10/preflight.py` refuses to admit a training run when the engine files no longer have the stamped hash, or when the reference matches do not play out identically on the training host. Two tests (`test_stamp`) fail in the same situations, so an engine edit without a new validation cannot pass the suite.

## Limits

1. The replays are 74 matches between 2026-10-14 and 2026-11-09 with one pair of version strings, one map size, default length and lives, and every exported seat belongs to this team. Rules they never exercise are listed in `SIM_SPEC.md`: pierce at a mixed corner, more than 12 visible shells, a `bomb_cooldown` rejection, a shared first rank, more than 7 crate draws, budget forfeits, sizes other than 21. Respawn away from the spawn cell rests on one official case.
2. Only the 70 exported seats run through the packet parser and the queue with real packets; the other 226 seat-matches are replayed from frames.
3. The engine revision behind the text is not stated. The text the engine was written from is of 2026-11-11; the latest replay is of 2026-11-09. On 2026-11-13 the page dropped its section 13, the simulator guide (`docs/tank/official/SOURCE.json`, `later_revision`); sections 1 to 12 did not change. Rules that only that section stated are marked in `tank/sim/ledger.json` (`text_now`).
4. The published outcomes of the section 11 examples are not reproducible: the built-in opponents of the official local engine and their random stream are not published. `sim_conformance_s11.json` records an interface pass (no fault, full length) and the outcome mismatch.
5. Platform CPU time is not modelled beyond a scale factor that has not been measured for v10.

This is evidence of agreement on the material above. It is not a claim that the simulator equals the official engine everywhere.

## Reproduce

Everything of the follow-up, in one command (about five minutes on four cores; `--fetch` lets git fetch the branches that hold the official files):

```
python3 -m tank.sim.validate --out /tmp/sim_validation --fetch            # add --stamp only to re-validate a changed engine
python3 -m tank.sim.tests.run --out sim_tests.json
```

The construction-set reports one by one:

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
