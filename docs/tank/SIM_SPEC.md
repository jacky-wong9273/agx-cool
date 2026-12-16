# tank/sim: what the simulator implements and how each rule is known

`tank/sim/` is a tank simulator written from zero from the official text. It replaces the frozen v8 engine for the v10 pipeline only. `tank/scripted/engine/` is untouched and remains the historical reference of the scripted line (live MAIN sc45 and TEST sc51 were measured on it); nothing in `tank/sim/` or `tank/v10/` imports it.

This file says, rule by rule, how the behaviour is known. It does not claim official parity beyond the evidence listed. The method is in `docs/tank/SIM_PARITY.md`.

**Two rounds of evidence.** The engine was built against one set of official replays (2026-10-16, the *construction* set; reports in `docs/tank/traces/v10_impl_2026-11-13/`). The follow-up of 2026-11-13 then ran it, unchanged in every rule the construction set had fixed, on seven further official replay sets of 2026-10-14 to 2026-11-09 that it had never been fitted to (the *held-out* sets), and on every own-seat export in the repository's history (reports in `docs/tank/traces/v10_followup_2026-11-13/`). Counts in section 3 are from the construction set unless a row says otherwise; section 2a gives the held-out result and the rows it changed.

The machine-readable form of this file is `tank/sim/ledger.json`: 64 rules, each with a status, its evidence and the tests that pin it. `python3 -m tank.sim.validate` checks that every test named there exists and that every switch in `arena.VARIANTS` belongs to exactly one rule.

## 1. Sources

| Source | Identity |
|---|---|
| Official text (primary specification) | `https://agx.cool/docs/tank.en.md`, 58,252 bytes, sha256 `805bba04174df390bc8cc67ad4d37dde871c354394c48c286c26148c41052c3b`, `last-modified` 2026-11-11 08:25:49 GMT, retrieved 2026-11-13T06:58:34Z, same etag at 07:40:28Z. The page `https://agx.cool/#/docs/tank?section=13-…` is a hash-routed view of this file. Copy and headers: `docs/tank/official/` (`SOURCE.json`). The Chinese text is stored beside it. |
| Official replays | 30 public replays of 2026-10-16, `simulation_version` `rsi-tank-3.0`, `rules_version` `rsi-tank-3.1` (the rules id the competition still lists), with 26 own-seat policy-input exports that carry the match seed. Branch `cursor/tank-v8-4-sim-parity-467b` at `646242d8`, path `docs/tank/traces/platform/`. `python3 -m tank.sim.corpus` reads them out of git history. |
| Official maps with a known seed | 30: the 26 above and 4 exports of 2026-11-06. sha256 per map in `tank/sim/tests/fixtures/official_maps.json`. |
| Later official exports | 76 own-seat exports of 2026-11-06 to 2026-11-09 without replays (74 seeds, 70 of them new), `rules_version` `rsi-tank-3.1`, read from git history by `tank/sim/exports.py` (commits and paths in `sim_exports.json`). Used for map, spawn, observation format and a solo replay of the seat's own mechanics; see `SIM_PARITY.md`. |
| Held-out official replays (follow-up) | 44 replays in seven sets, each with the own-seat export of the same match: 2026-10-14 (4 + 4 + 3), 2026-10-15 (8), 2026-10-16 (2), 2026-10-18 (10), 2026-11-09 (13). All carry `simulation_version` `rsi-tank-3.0` and `rules_version` `rsi-tank-3.1`. Commits and paths: `tank/sim/corpus.py` `SETS`. |
| All own-seat exports (follow-up) | 285 distinct exports, 68,943 observations (2026-10-14 to 2026-11-09; 157 of them from one night, 2026-10-15): 70 are paired with a replay above and 215 have no replay. The seat-alone check runs on the 235 exports of the export-only directories, which are those 215 and 20 that also have a held-out replay. Commits and paths: `tank/sim/exports.py` `SOURCES`. Every export is of this team's own seat (two agent ids); the repository holds no export of another player. |

"S13" below means section 13 of that text, and so on.

**The page changed on 2026-11-13.** A fetch at 10:42:55Z returned a different file (54,343 bytes, sha256 `776145075dba…`, `last-modified` 03:38:23 GMT; a fetch at 09:24:51Z had still returned the text above). Sections 1 to 12 are byte-identical. Section 13, "Building a simulator, distillation and RL", is gone; in its place "13. Strategy development" says that the platform provides no simulator or SDK and that strategies are to be improved from the rules and from one's own match logs and replays. The sentence that training exports of any seat may be used for opponent research is gone too. Sections 1 and 9 still speak of participants' own simulators. Both revisions and the API reference the page links to are stored (`docs/tank/official/`, `SOURCE.json` `later_revision`).

No rule changed, so the engine did not. Fourteen rules below cite S13. `tank/sim/ledger.json` records for each whether the present page still states it (`text_now`): eight in full (S2, S3, S5), four in part, and two only in the withdrawn section: the seat-to-spawn and starting-direction formulas (`spawn.assignment`) and the test of a moving tank against both its cells in a blast (`bomb.moving_tank_cells`). Both are reproduced on official data. Three rules rest on the text alone and cite S13. The present page still states one in full (deaths before pickups, S2) and two in part: for `determinism.replay` it keeps "deterministic state machine" and "equal seed and configuration produce equal initial state" but not "equal actions, seed and configuration reproduce the simulation"; for `respawn.search_terrain` it keeps "waits longer if none is available" but not "may traverse non-steel terrain".

## 2. Evidence classes

- **TEXT**: stated by the official text and implemented as written. A unit test pins it.
- **TEXT+DATA**: stated, and the corpus exercises it and is reproduced. Counts are from `sim_parity.json` `coverage`.
- **DATA**: the text is silent or ambiguous. The behaviour was recovered from the corpus, and the alternative breaks the corpus (`sim_knockouts.json`).
- **CHOICE**: the text is silent and the corpus cannot tell the alternatives apart. A named default is implemented, every alternative is a switch in `arena.VARIANTS`, and a test runs each one.
- **OPEN**: cannot be checked with the evidence available.

The ledger uses the same classes under the names `confirmed` (TEXT+DATA), `data`, `text`, `choice`, and splits OPEN into `unreachable` (a clause that cannot fire on an official field; implemented as written, with a proof and an invariant test) and `external` (outside what the repository can know). Counts: confirmed 35, data 12, text 8, choice 3, unreachable 2, external 4.

## 2a. Follow-up of 2026-11-13: held-out sets, and what they settled

| Quantity (`sim_parity.json`, seeded mode) | Construction | Held-out | All |
|---|---|---|---|
| replays | 30 | 44 | 74 |
| ticks compared / differing | 30,487 / 0 | 47,166 / 0 | 77,653 / 0 |
| results equal | 30 | 44 | 74 |
| exports replayed on real packets | 26 | 44 | 70 |
| observations compared / differing | 5,973 / 0 | 12,694 / 0 | 18,667 / 0 |
| maps equal to the map generated from the seed | 26 | 44 | 70 |
| stars / crate groups placed as recorded | 414 / 84 | 737 / 158 | 1,151 / 242 |

No rule was changed to obtain the held-out column. The follow-up changed the engine in two places only, both switches for behaviour no data decides (`pierce_mixed_corner`, `crate_tries`), and removed one switch that was shown to be vacuous (`shell_cell`).

Rows of section 3 whose class changed:

| Rule | Was | Now | Evidence |
|---|---|---|---|
| Respawn search order inside a BFS layer | CHOICE | TEXT+DATA: `(x, y)` | 516 official respawns in 285 exports; 515 are on the spawn cell; one is not (job `3e8cea45…`, seed 1743806205, seat 3, step 388: spawn (2,2) occupied, respawn at (1,2)). `(x, y)` gives (1,2); `(y, x)` and insertion order give (2,1). One case, so the alternatives stay as switches. |
| Boost: only the first turn of a tick is free | TEXT (frames only) | TEXT+DATA | on the held-out sets an exported seat uses it; `boost_free_turn=False` breaks 1,470 ticks |
| Bomb against a moving tank, start cell only | TEXT | TEXT+DATA | 8 cases in the held-out sets |
| Which cell decides whether a rival shell is visible | CHOICE (`shell_cell`) | not a choice | shells sit on a cell centre at every freeze (two half-steps per tick from a centre), so the cell is unambiguous; the invariant is asserted on every tick of random play; the switch is removed |
| Order of the shell list | part of the schema row | DATA | ascending squared distance from the own tank's *unrounded* position (`cell + 0.5 + Δ·progress/total` in double precision), then creation order. 131 exactly equal distances in 68,943 observations; in 9 the doubles differ in the last bits and the official order follows them; a key built from the four-decimal position contradicts all 9. |
| Shells of different owners at swapped positions | TEXT, never seen | unreachable | both shells move one half-cell per half-step on integer doubled coordinates, so two shells that would swap meet at one point first and the same-point rule removes them; 0 swapped clashes against thousands of same-point clashes in random play (`test_determinism`) |
| `out_of_bounds` rejection | TEXT, never seen | unreachable | the border of every official field is steel, so a step toward the edge is `blocked_terrain` first |
| Pierce shell at a mixed steel and destructible corner | OPEN | CHOICE with a switch | `pierce_mixed_corner` = `steel` (default) or `destructible`; 0 cases in 77,653 official ticks (`shell.mixed_corner.pierce_shell`) |
| Redraws before a crate group is given up | CHOICE (constant) | CHOICE with a switch | `crate_tries` = 64 (default) or 7; the 242 official groups needed at most 7 draws |
| Strategy host: the same file gives the same packets | not checked | DATA | 230 exports name a `source_hash` that is a file of this repository (v5, v6, v7, sc1); fed the recorded observations, the file returns the recorded packet in 54,237 of 54,237 calls under Node and under QuickJS. For deterministic strategies the host is therefore equivalent to the platform's; nothing is shown about `Math.random` or time. |

`sim_knockouts.json` on all 74 replays: twelve single-behaviour alternatives break the replays; the two respawn orders are refuted by the export above; `crate_tries=7` and `pierce_mixed_corner=destructible` are not distinguishable, which is why exactly those two are the switches v10 samples in training.

## 3. Rules

### 3.1 Match lifecycle, seats, order, randomness

| Rule | Class | Evidence |
|---|---|---|
| Four seats; one tick is: freeze observations of due seats, call policies against the snapshots, parse packets, scan queues, skills, crew commands by seat, hull turns, `go` by priority, movement, two shell half-steps, bombs, damage and deaths, pickups, respawns, item spawns, timers, visibility (S2, S13) | TEXT+DATA | 30,487 ticks, 0 differing (`ticks_diff`) |
| A seat is due every `DECISION_GAP` = 2 ticks; the first call is tick 1 | TEXT+DATA | call ticks equal on 26 of 26 exports |
| Seat s starts at spawn `(s + seed % 4) % 4`, hull `(1 + spawn) % 4`, turret `(3 + 2·spawn) % 8` (S13) | TEXT+DATA | 26 of 26 seeded matches |
| Equal seed, configuration and actions reproduce the match | TEXT | `test_determinism` |
| Engine randomness is the map stream and the supply stream only; a policy has its own stream | TEXT | `test_supply_stream_does_not_depend_on_play` |
| Per-seat `Math.random` stream of the platform | OPEN | not published. The host seeds each context's `Math.random` from the seed it is given. |
| Configuration ranges: `map_size` 17–25, `max_ticks` 300–1200, `lives` 1–5 | TEXT | the corpus is 21 / 1200 / 3 only, so other sizes are untested against data |

### 3.2 Maps

| Rule | Class | Evidence |
|---|---|---|
| Map stream `random.Random("tank-v3-map:<seed>:<size>")`, four-fold rotation `(x,y) → (n-1-y, x)`, terrain thresholds, connectivity check with regeneration (S5, S13) | TEXT+DATA | 30 of 30 maps with a known seed are reproduced exactly (26 on the first attempt, 2 on the second, 2 on the third); so are the maps of the 76 later exports, up to the fifth attempt |
| The order in which the stream is consumed | DATA | recovered by matching the maps; the text gives the stream name and the thresholds, not the draw order |
| Tiles `.` `g` `w` `b` `m` `s`; brick 2 hits, mound 1; steel indestructible | TEXT+DATA | 575 terrain_damaged and 661 terrain_destroyed events reproduced |

### 3.3 Observation

| Rule | Class | Evidence |
|---|---|---|
| The 12 top-level keys, `me` and `rivals[]` fields, four-decimal coordinates, `board`, sorted and capped lists (S6 schema) | TEXT+DATA | 5,973 official observations compared field by field, 0 differing; `Arena(17).begin()[0]` equals the sample in S6 |
| `map` on the first call and on the next call after a terrain change | TEXT+DATA | as above |
| A brick that is damaged but still a brick also re-sends `map` | DATA | without it 318 observations differ |
| `rivals[].cell` of a moving rival is its nearest cell; `me.cell` is the destination | DATA | with the destination for rivals 550 observations differ |
| Visibility: nearest cell, squared distance ≤ 64, supercover line blocked by `s/b/m`; grass and cloak hide beyond Chebyshev distance 1 | TEXT+DATA | 13,221 seat-target visibility cases across all classes (open, grass, cloak, revealed, adjacent, with and without line of sight) |
| A shot keeps a distant grass tank visible for `REVEAL_AFTER_FIRE + 2` states | DATA | with +0 or +1, 56 or 23 observations and 699 or 343 ticks differ. The text gives the constant 5, not the off-by-two. |
| A rival shell is reported when the cell it is on is visible | TEXT+DATA | a shell is on a cell centre at every freeze, so there is no boundary case (section 2a) |
| Shell list order: squared distance from the unrounded own position in double precision, then creation order | DATA | section 2a |
| Which shells are kept when more than `OBS_SHELLS` = 12 are visible | OPEN | implemented as the 12 nearest; no official observation has more than 12 |
| Events: latest 12 inbox entries with the tuple formats of S6 | TEXT+DATA | events equal on all 5,973 observations |

### 3.4 Queue, movement, turning

| Rule | Class | Evidence |
|---|---|---|
| Per tick one crew command and one hull command; scan from the head; a blocked head keeps everything behind it; a rejected command consumes its slot (S3, S13) | TEXT+DATA | 2,937 crew commands executed while moving; `test_queue` |
| Move takes 3 ticks, 2 under boost; position `start + 0.5 + Δ·progress/total`; nearest cell switches when `2·progress ≥ total` | TEXT+DATA | 30,487 frames |
| `go` priority and `blocked_tank` / `blocked_terrain` / `out_of_bounds` | TEXT+DATA | 157 and 19 rejections reproduced; `out_of_bounds` cannot occur on an official field (section 2a) |
| Under boost only the first turn of a tick is free | TEXT+DATA | The replay frames agree: a turn and a move, or a 180° turn, in one tick occur 493 and 290 times and only under boost. On the held-out sets the knockout separates it (1,470 ticks). |

### 3.5 Firing and shells

| Rule | Class | Evidence |
|---|---|---|
| Magazine 4, reload 12, cooldown 5; shells at doubled coordinates, two half-steps per tick; hit when both differences are below `HITBOX`; an unreflected shell cannot hit its owner (S13) | TEXT+DATA | 4,356 shots, 1,288 hits, 57 own-shell hits after a ricochet |
| Steel contact: a straight shell stops; a diagonal one reflects the blocked axis, or both; at most 2 bounces | TEXT+DATA | 870 ricochets in every class, 228 bounce-limit removals |
| A corner of one steel and one destructible cell counts as steel contact | DATA | 41 cases; treating it as destructible breaks 3,312 ticks |
| Shells of different owners cancel at the same point | TEXT+DATA | 481 clashes; three shells at one point all go (2 cases) |
| Shells of different owners cancel at swapped positions | TEXT, unreachable | implemented as written; cannot fire (section 2a) |
| `no_ammo` is reported before `fire_cooldown` when both apply | DATA | 1 case |
| The fire cooldown keeps running while the tank is dead | DATA | otherwise 5,994 ticks differ |
| Pierce: one penetration at the first destructible contact, both cells at a corner | TEXT+DATA | 47 pierce shells, 16 front and 1 corner penetration |
| Pierce shell at a mixed steel and destructible corner | CHOICE | never occurs in official data; `pierce_mixed_corner` = `steel` (default) or `destructible` |

### 3.6 Skills and loadouts

| Rule | Class | Evidence |
|---|---|---|
| Five skills with the cooldowns and durations of S4; first packet chooses; unknown or missing selects shield | TEXT+DATA | 608 skill uses: shield 418, boost 92, pierce 48, cloak 44, repair 6 |
| All skills resolve before any seat's crew command | TEXT | `test_lifecycle` |
| Shield absorbs `min(total, shield points)` | TEXT+DATA | 281 absorbed hits, 2 overflows |
| A shield whose points are spent ends at once | DATA | otherwise 1,046 ticks differ |
| Firing ends cloak | TEXT+DATA | 26 cases |

### 3.7 Bombs

| Rule | Class | Evidence |
|---|---|---|
| Placed on the start cell even while moving; fuse 20 counted from the placement tick; cross of range 2; steel stops a ray, brick or mound takes one damage and stops it; simultaneous blasts use one terrain snapshot (S13) | TEXT+DATA | 115 bombs (at least 55 placed while moving), 99 stopped rays, 7 ticks with several blasts |
| A moving tank is tested on its start and destination cells | TEXT+DATA | construction set: "both" 5 and "destination only" 3 cases; "start only" 8 cases in the held-out sets |
| Damage 2, also to the owner; `bomb_active`, `bomb_cooldown` | TEXT+DATA | 6 owner hits, 3 `bomb_active` rejections; `bomb_cooldown` never occurs |

### 3.8 Pickups and supply

| Rule | Class | Evidence |
|---|---|---|
| Star every 50 ticks on one of five sites when no star is on the field; crates every 150 ticks as a four-fold orbit on ground (S3, S5) | TEXT+DATA | 414 stars and 84 crate groups placed where the official engine placed them |
| Supply stream `random.Random("tank-v3:<seed>")` (S13); star = `choice(eligible)` in the order centre, north, east, south, west; crates = two `randint(1, c-1)` draws, redrawn until the orbit is eligible | DATA for the way the stream is consumed | every placement in 26 seeded matches; the stream name is TEXT |
| A crate group is skipped when more than 4 crates are on the field | DATA | applying the cap of 8 before the group instead breaks 11,874 ticks |
| Number of redraws before a crate group is given up | CHOICE | `crate_tries` = 64 (default) or 7; the 242 official groups never need more than 7 draws |
| Only a stationary tank collects; ammo refills and clears reload; repair +1 HP; star +1 | TEXT+DATA | 711 pickups; without "stationary" 4,229 ticks differ |
| Deaths resolve before pickups | TEXT | `test_lifecycle` |

### 3.9 Spawn, death, respawn, guard

| Rule | Class | Evidence |
|---|---|---|
| Damage sums before deaths; spawn guard absorbs all; every non-self attacker of the lethal tick gets kill credit; displayed killer by damage then seat (S13) | TEXT+DATA | 279 kills, 8 ticks with several hits on one tank, 11 guard absorptions |
| A tank killed while moving is left on its nearest cell | DATA | otherwise 5,470 ticks differ |
| Respawn after 30 ticks with HP and ammunition restored, guard 20 ticks, skill and bomb cooldowns continue | TEXT+DATA | 208 respawns |
| Respawn cell: sorted BFS from the spawn through non-steel terrain to the first free passable cell, layer order `(x, y)` | TEXT+DATA | the 208 respawns of the construction set are on the spawn cell; one official respawn in the exports is not, and only `(x, y)` reproduces it (section 2a) |

### 3.10 Scoring, termination, result

| Rule | Class | Evidence |
|---|---|---|
| Points `3·kills + 2·stars + 2·lives`; ends at `max_ticks` (`time_limit`) or when one seat is left (`last_standing`) (S10) | TEXT+DATA | result equal on 30 of 30 replays |
| `ranks` order every seat by points, lives, living HP, damage dealt and elimination tick (S10); `placement` is the settlement view of S9, in which every seat that left ties for last. Both are reported; they are equal when nobody left. | TEXT+DATA | `ranks` equal on 30 of 30 replays; `placement` is from the text only |
| Which seat is `winner` when rank 0 is shared | CHOICE | no such match in 74 replays; the lowest seat is named. Win-rate credit is split equally (S9), which `tank/v10/evaluate.py` does. |

### 3.11 Faults and actions

| Rule | Class | Evidence |
|---|---|---|
| Packet schema of S7; a malformed packet is a fault and installs an empty queue; `loadout` only on the first call | TEXT | `test_static`, `test_queue`, 498 rejections and their reasons reproduced |
| An exception latches the seat: it stays on the field, stays due, and every later call is a fault | DATA | 2,667 fault events on the corpus are reproduced |
| Budgets of S9: init 2.0 s, call 0.2 s, seat 10 s, source 4 MiB | TEXT | `match.Match` latches a seat on these limits when it is given a `budget`; it measures host time multiplied by `budget["scale"]`. The ratio of platform time to local time is OPEN (see 5). |

## 4. The discrepancies reported in PR #212, re-examined

`docs/tank/V10_SIM_REVIEW.md` listed mismatches of the v8 engine. Against the fresh text and the corpus:

| Item | Finding now | In `tank/sim` |
|---|---|---|
| D1 rival cell | confirmed: nearest cell (550 observations depend on it) | implemented |
| D2 event tuples | confirmed; the current text states the formats | implemented |
| D3 star seen one tick late | confirmed: item spawns are at the end of the tick | implemented |
| D4 crate waves | confirmed: a fresh orbit per kind; the cap rule is "more than 4 on the field" | implemented |
| D5 shell list | sorted by distance confirmed; the cap of 12 is text, never reached | implemented; cap OPEN |
| D6 four decimals | confirmed | implemented |
| D7 no `_map` key | confirmed | implemented |
| T1 boost free turn | the text is right as far as the frames show | first turn only |
| T2 respawn BFS | text; never exercised by the corpus | BFS; layer order is a CHOICE |
| T3 bomb and moving tank | text; "destination only" and "both" confirmed, "start only" not exercised | both cells |
| T4 guard on its last tick | text; damage before timers | implemented; `test_a_guard_on_its_last_tick_still_absorbs_shell_and_bomb` |
| T5 deaths before pickups | text | implemented; `test_a_tank_killed_on_arrival_does_not_collect` |
| T6 kill credit to every attacker | text; credited kills reproduced on 279 kills | implemented |
| T7 cooldowns while dead | text for skill and bomb; the fire cooldown as well, from data | implemented |
| T8 crates on ground only | confirmed by reproducing all 84 groups | implemented |
| T9 skills first | text; only the order of events can show it | implemented; `test_skills_of_every_seat_resolve_before_any_crew_command` |
| U1 platform CPU factor | still OPEN | not an engine property |
| U2 cloak, pierce, repair, boost | all four occur in the corpus and are reproduced | implemented |
| U3 map generator | resolved: the current text names the stream; 30 of 30 maps reproduced | implemented |
| U4 supply stream | resolved: 414 stars and 84 crate groups reproduced | implemented |
| U5 absorbed hits, rejection names, speech | events equal on all observations (294 shield blocks, 699 speech events) | implemented |
| U6 fault paths | latched seats reproduced; budget forfeits not observable in the corpus | implemented from the text |
| U7 live matchmaking | still OPEN | not an engine property |

## 5. What is not claimed

1. **Engine revision.** The text does not pin a revision. Every replay from 2026-10-14 to 2026-11-09 carries the same two version strings (`rsi-tank-3.0`, `rsi-tank-3.1`), and all 74 are reproduced, the latest 13 being of 2026-11-09. The text is dated 2026-11-11, and the text was re-fetched on 2026-11-13T09:24:51Z with the same hash. A change of the engine after 2026-11-09, or one that these strings do not reflect and these matches do not exercise, would not be seen here.
2. **Coverage.** Parity is shown on 74 matches and 70 exported seats of one team, with map size 21, 1,200 ticks and 3 lives. Rows marked TEXT, CHOICE or OPEN above were not exercised by them: more than 12 visible shells, a `bomb_cooldown` rejection, a shared first rank, a pierce shell at a mixed corner, more than 7 crate draws, other map sizes, lengths and lives, budget forfeits and placement with seats that left.
3. **Section 11 examples.** The published outcomes of the two example strategies depend on the official built-in opponents and their random stream, which are not published. The interface check passes (no faults). The outcomes cannot be reproduced (`sim_conformance_s11.json`: rejections 0/2/1 against the published 0/3/1 with our stand-in opponents).
4. **Platform time.** `match.Match` measures host time. The factor between local QuickJS and the platform is an assumption carried from the scripted line (×3.2 measured on two forfeited matches of another file, ×1.5 margin); it has not been measured for v10 and needs a TEST-slot probe that has not been approved.
5. **Population.** The simulator plays whatever policies it is given. Who sits at a live table is unknown.
