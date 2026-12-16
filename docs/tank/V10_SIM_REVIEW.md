# Tank simulator and trainer: soft review for v10 (2026-11-13)

**Status: review only.** No engine, trainer, runscript, weight or gate file was changed. Nothing was trained, submitted or tipped. `docs/tank/MODEL.md` is untouched and stays the statement of what is live. This file is input to the v10 proposal in `docs/tank/V10_DESIGN.md`.

"Soft" means: source reading, the official rules text, and small local probes. It is **not** a parity certificate. Every probe result named here has a JSON file under `docs/tank/traces/v10_design_2026-11-13/` and a script under `probes/` there that regenerates it.

## 1. What was inspected

| Item | Revision or identity |
| --- | --- |
| Repository | `main` = `origin/main` = `bf7f57c370a27b06306fcccabb8b688919493db5` |
| Simulator on `main` | `tank/scripted/engine/` (`sim.py`, `arena.py`, `ricochet.py`, `constants.py`, `reward.py`, `actions.py`, `platform_maps.json`). `FROZEN.json` names upstream `train/tank-v8.12@561ba1d:tank/v8/`. `sim.py` sha256 `277912cafd8e57299409611b0b3dabeb5ee4d639e24eafc2a68270cd9dacedc1` (upstream `a4ab7c3a39f9a28d85c68b9b991b9faecffc790db6d96c7f6e886a3606134503`). I re-checked the hashes and the diff: import paths only. |
| Simulator mode | `Match(engine="platform", rules="official", shell_rules="platform")`, as `tank/scripted/harness.py` builds it. |
| Trainer | `train/tank-v8.12@561ba1df2f5361c3a72d31e7d39b1da27ef4a3e5:tank/v8/` (`train.py`, `features.py`, `model.py`, `bc.py`, `budget.py`, `js_policy.js`) and its `docs/tank/v8/README.md` and `TRAINING.md`. `sim.py` was read through the paths listed in section 4. `train.py` was read through its documentation and targeted greps, not line by line. |
| Official rules | The documentation excerpt in the brief (`brief/evidence/official-rules-excerpts.md`, WebFetch of 2026-11-13 HKT, possibly cached), sections 1–10 and 13. Input zip sha256 `0091c25f343bc7bb9ee0216482ead5b54213bffc0f9fdb62d1f42c0ee077f698`. |
| Official data | Four own-seat `training.jsonl` exports on `main`: `docs/tank/traces/2026-11-06_20hkt_weak/` (sc1, shield, 1,084 decisions, schema `agent-tournament.training-export.v2`). |

**Not available.** The authoritative engine source and its revision are not available; the official text does not pin one, and section 13 says the platform provides no local simulator. The 32 replays and 28 training files that calibrated this engine at v8.4 are not on `main`, so `platform_check` and `replay_check` could not be re-run here. Their earlier results are cited as earlier results. No export from a boost, cloak, repair or pierce seat was available here; the top-1 study in the brief ships counts, not rows.

## 2. Evidence classes

- **D, demonstrated mismatch.** An official export shows one behaviour and a probe shows the simulator doing another.
- **T, text discrepancy.** A probe (or, where noted, code reading) shows the simulator contradicting the current official text. The official behaviour was not confirmed from a trace here.
- **U, unverified.** Neither side was tested here.
- **C, consistent** on the evidence checked. This is agreement on those rows only.

## 3. Findings

### 3.1 Demonstrated mismatches (D)

| # | Official export | Simulator | Artifacts |
| --- | --- | --- | --- |
| D1 | `rivals[].cell` of a moving rival is the **nearest** cell: origin on 185 rows, destination on 180 rows, 0 exceptions in 365. | Always the destination cell (`_rival_blob` uses `t.cell`). A rival at x = 10.833 reports `[11,10]`. | `official_format.json` `rival_cell_semantics_when_moving`; `sim_smoke.json` `S4` |
| D2 | Events are `["hit_taken", shooter, damage]`, `["hit_dealt", target, damage]`, `["died", killer or -1]`. The second field ranges over seats (own seat 3 times), the third is 1 on all 54 `hit_taken` rows; `died` carries −1, 0, 1, 2, 3. | `["hit_taken", damage, shooter]`, `["hit_dealt", damage, target]`, `["died", lives_left]`. | `official_timing.json` `hit_taken_fields`, `died_payload_values`; `sim_smoke.json` `S8` |
| D3 | A star is never first seen at `tick % 50 == 0`: 0 of 28 observations taken on such a tick show a new star, and 23 of them are followed within 2 ticks by one that does. | The star is in the tick-50 observation. `begin()` spawns before it freezes observations; the official order spawns at the end of the tick. One tick early. | `official_timing.json` `star_phase`; `sim_smoke.json` `S2` |
| D4 | Crate waves: (a) 0 of 6 observations taken on a spawn tick show the new wave, and 4 of them are followed within 2 ticks by one that does; (b) every wave is a **fresh** 4-fold orbit; (c) the rule "non-star pickups + 4 ≤ 8" explains 19 of 19 waves. | (a) spawned before the observation; (b) one ammo orbit and one repair orbit fixed for the whole match; (c) the rule "no crate of this kind alive" explains 16 of 19 official waves and misses 3 that did spawn. | `official_format.json` `crate_new`; `official_timing.json` `crate_phase`, `crate_rule_agreement`; `sim_smoke.json` `S3_*` |
| D5 | `shells` is sorted by distance on 67 of 67 lists. | Unsorted and uncapped: 15 rows returned (text cap: 12). | `official_format.json` `shell_sorted_by_dist_to_me_xy`; `sim_smoke.json` `S9` |
| D6 | Coordinates carry at most 4 decimals (870 values with 4, none longer). | Unrounded floats (15–16 decimals). | `obs_schema.json` `coordinate_decimal_places_hist` |
| D7 | 12 top-level keys. | The same 12 plus `_map`, the full current terrain on every call. The key sets of `me` (23) and `rivals[]` (9) match. The scripted bridge strips `_` keys before a JS bot sees them (`tank/scripted/harness.py:106`), so this reaches only code that reads `Match.observation` directly. | `obs_schema.json` |

D1 and D2 change what a policy reads. D3 and D4 change the race for pickups: a star is worth 2 points and at most one appears every 50 ticks. D4(b) lets a policy learn where crates will be for a whole match. D5 changes which shells a fixed-slot feature reads. D6 is cosmetic unless features are hashed. D7 is a leak only for a trainer that bypasses the bridge.

### 3.2 Text discrepancies (T): simulator behaviour shown, official behaviour not trace-verified here

| # | Official text | Simulator | Artifact |
| --- | --- | --- | --- |
| T1 | Under boost only the first `turn` scanned in a tick is free. | Every boosted turn is free: `turn, turn, go` all execute in one tick. | `sim_smoke.json` `S1` |
| T2 | Respawn runs a BFS from the spawn to the nearest free passable cell. | A tank whose spawn cell is occupied stays dead (still dead 80 ticks after death). | `S5` |
| T3 | A bomb tests a moving tank on its origin and destination cells. | Destination only: a tank leaving the cross is not hit. | `S6a` |
| T4 | Damage is applied before end-of-tick timers, so a spawn guard with 1 tick left absorbs. | Timers decrement before bombs explode: the bomb takes 2 hp on the last guard tick. Shell damage is ordered correctly; this is a bomb-only issue. | `S6b` |
| T5 | Deaths resolve before pickups are collected. | A tank collects a star and dies to a bomb on the same tick, keeping the star. | `S6c` |
| T6 | Every non-self attacker on the lethal tick is credited with a kill. | Only the shell that takes the last hp is credited (`[0,1,0,0]` for two attackers). | `S7` |
| T7 | Skill and bomb cooldowns keep running while dead. | `bomb_cd` is frozen while dead (30 after 29 dead ticks). | `S10` |
| T8 | Crate cells must be ground. | 11 of 80 simulated orbits include grass. All 13 official waves seen were on `.`; with grass about 15% of passable cells that is suggestive, not conclusive (roughly p = 0.12 under "grass allowed"). | `S3_supply_orbits_with_grass_cells`; `official_format.json` `crate_new` |
| T9 | All `skill` commands resolve before any seat's `aim`/`fire`/`bomb`. | Per-seat processing. Code reading only, no probe. | — |

None of T1–T9 can be checked from the four exports on `main`: sc1 is a shield bot that never boosts, rarely bombs, and respawned at its own spawn cell 8 times out of 8. The top-1 exports named in the brief (60 boost seats) are the natural source for T1.

### 3.3 Unverified (U)

- **U1. Platform CPU factor.** `PLATFORM_QUICKJS_FACTOR = 3.2` comes from two forfeited matches of one file (×2.65 and ×3.17, `TRAINING.md` at `561ba1d`). It was measured on a dense network forward. It is not known to hold for other code shapes or for the current runner.
- **U2. Cloak, pierce, repair, boost duration.** The v8 documentation lists these as unverified. No such export was available here.
- **U3. Map generator.** Section 5/13 of the official text elides the seed-stream strings (`tank-v3-map:: `, `tank-v3: `). I tried 9 string formats × 8 attempts × 8 orbit orders × draw options against the four exported seeds: no exact reproduction (best cell agreement 0.46–0.56, which is chance). `mapgen_probe.json`. Maps can be matched in distribution only.
- **U4. Star site choice and the supply stream.** Not checked.
- **U5. Events for fully absorbed hits, rejection names, speech.** Not checked.
- **U6. Fault paths.** The platform drops a malformed packet and forfeits on exceptions and budget; the harness sanitizes commands instead. Not compared.
- **U7. Live table composition and matchmaking.** Unknown. See 3.6.

### 3.4 Consistent on the evidence checked (C)

- Spawn index `(seat + seed % 4) % 4`, hull `(1 + si) % 4`, turret `(3 + 2·si) % 8`: 4 of 4 files.
- `me.cell` is the destination while moving: 505 of 505. First observation after a respawn shows `spawn_guard` 19: 8 of 8.
- Events are consumed on read (29 of 30 testable cases). Call gaps are never below 2 ticks (1,080 gaps; 64% are exactly 2).
- Outcome reasons are `time_limit` and `last_standing` only.
- By code reading: rank key (points, lives, alive hp, damage dealt, elimination tick); damage dealt counted before guard and shield absorption; `go` order rotating with the tick; shell half-step tests.
- Same seed and commands give the same result (`sim_smoke.json` `S12`).
- The 32 recorded maps have interior tile fractions close to the documented thresholds after the 49 cleared cells (`S11`).

Earlier evidence, not re-run: `TRAINING.md` at `561ba1d` reports 0 mismatches on 21,823 shell steps and on movement and pickups across 32 replays. That check compared public replay frames. It did not cover the per-seat observation fields in D1, D2, D5–D7, which is how both can be true.

### 3.5 Documentation discrepancies

- The official text gives the seed-stream strings with their placeholders removed (U3).
- `SPAWN_GUARD_TICKS` is 20 and the first observation shows 19; `BOMB_COOLDOWN` is 40 and the v8 notes record 41 ticks as the soonest re-arm. Both fit "the timer also decrements on the tick it is set". Consistent, noted so nobody "fixes" them.
- Engine comments and `PROVENANCE.md` describe the engine as calibrated to the platform. That calibration dates from v8.4 and public frames. Today's text and the 2026-11-06 exports disagree with it on the items above. Whether the platform changed or the fields were never compared cannot be told from here.
- `tank/scripted/engine/arena.py:generate_arena` is not the documented generator: no interior steel, and brick 0.087, grass 0.153, water 0.065 against 0.126, 0.113, 0.032 on the recorded maps (`S11`).

### 3.6 Population validity (not an engine property, but the larger gap)

sc45's mean place in the offline pool is 1.38 (`docs/tank/traces/sc45_2026-11-09/verdict.json`, and 1.36–1.38 in `sc51_2026-11-12/verdict.json`). Its live mean place on the 96 matches of the latest scored window is 2.46 (`docs/tank/traces/2026-11-13_08hkt_keep.json`, places 24/26/24/22). Whatever the matchmaking rule is, the tables sc45 meets live are far stronger than `tank/scripted/pool.py`. An offline place against this pool ranks candidates near sc45. It is not evidence of strength against the 3,000+ band, and repeated offline S+ results that did not move the live rating are consistent with that.

## 4. Semantics summary

**Observation.** 12 top-level keys: `tick`, `first`, `size`, `center`, `map`, `me`, `rivals`, `shells`, `bombs`, `pickups`, `board`, `events`. `map` is sent on the first packet and when terrain changes (6.4% of official observations). `board` gives every seat's score, lives and alive flag at all times. `pickups` are global. Rivals, shells and bombs are filtered by vision: radius 8, opaque terrain on a conservative supercover line, grass and cloak hiding. `me.cell` is the destination; a rival's `cell` is the nearest cell (D1).

**Action.** A packet holds up to 16 commands from `go`, `turn`, `wait`, `aim`, `fire`, `skill`, `bomb`, and the loadout on the first packet only. One hull slot and one turret slot per tick, head-of-line blocking, rejected commands still consume their slot. The callback fires only when the seat is alive, its queue is empty, and at least 2 ticks have passed: at most 600 calls.

**Partial observability and history.** The runtime keeps closure state between calls, so memory is allowed. Hidden at any time: rivals out of sight (position, hp, ammo, cooldowns), their queues, their loadout until an effect shows, their skill and bomb cooldowns always. Events are delivered once. The v8.12a trainer used neither memory nor recurrence and read a 5×5 tile window, so its policy could not hold a rival it had just lost sight of.

**Dynamics, reward and outcome.** Score is `3·kills + 2·stars + 2·lives`. The simulator's `places()` uses the official key order. The v8 reward sheets (v89, v811, v812, v812a) are shaped rewards with many terms; they are a training choice, not a parity question, and v10 does not reuse them. T5 and T6 change kills and stars directly, so they bias any score-derived reward.

**Termination, seating, randomness.** 1,200 ticks or last standing. Seat-to-spawn mapping matches the official formula. The harness plays 4 seat rotations per seed. The engine is deterministic given seed and commands; each JS seat gets a seeded `Math.random`. Maps: `load_map("platform")` draws one of 32 recorded maps, transposed half the time, so 64 layouts in total. The live game draws a new map per seed.

## 5. What a learner could exploit

A scripted bot tuned over a few parameters has little room to find these. A network trained on this simulator has a lot. In rough order of expected damage:

1. **Fixed crate orbits (D4b) and early pickup visibility (D3, D4a).** Free route planning that does not exist live.
2. **Respawn blocking (T2).** Standing on a rival's spawn cell removes that rival for the rest of the match. This also changes `last_standing` endings.
3. **Free boosted turns (T1).** Makes boost stronger than it is, which biases the loadout choice.
4. **Bomb cross exit (T3) and guard/pickup ordering (T4, T5).** Learned bomb timing would be wrong in both directions.
5. **Single kill credit (T6).** Under-rewards joining a fight, in a score where a kill is worth 3.
6. **64 layouts.** A network can memorize them. The live game never repeats one.
7. **`_map` (D7)** for any trainer that reads `Match.observation` without the bridge's filter.
8. **A weak, fixed opponent pool (3.6).** The cheapest "exploit" of all: a policy that farms these bots.

## 6. Performance

Measured on this cloud VM (4 vCPU Xeon, Python 3.12, no GPU). These are not RTX 4080 host numbers.

- Raw engine with a random Python policy in all four seats: about 15,000 ticks/s and 13 matches/s on one core. Building observations is about 36% of that time (`sim_smoke.json` `S12`).
- Through the Node bridge with four scripted JS bots: 0.30 s per match, about 2,500 ticks/s in one process (`harness_speed.json`).
- The v8.12a trainer steps three matches in lockstep and runs each network forward one decision at a time, so the GPU sees batch size 1. Its own README reports 2.42 s and 2.64 s for two full 1,200-tick rounds on a CPU sandbox. On that design the GPU is idle and the Python engine is the limit.

The engine is single-threaded pure Python with per-object state. The cheap wins are process-level parallelism and batching every policy forward across matches. A compiled port is a larger change that should come only after the rules are fixed, and would need a differential fuzz against the Python reference.

## 7. Deployment constraints (official text section 9, repository measurements)

- Source ≤ 4 MiB UTF-8. Init CPU ≤ 2 s. One `act` ≤ 200 ms. **Per-seat cumulative CPU ≤ 10 s including init**, checked before each call. Heap 128 MiB, stack 1 MiB. Shared load can make CPU time about 1.5× higher.
- No host clock, timer, network or file access. A policy cannot measure its own CPU, so any budget governor has to count calls.
- An exception, a timeout or an exhausted budget forfeits the seat, which then ties for last. A malformed packet is only dropped.
- Earlier repository measurements (not re-run): a 161k-parameter network on the v8.2 runtime cost 21.6 ms per call locally and forfeited twice with `budget_exhausted` (171 and 142 calls); a 64k-parameter network on the v8.4 runtime cost 0.74 ms per call locally. sc45 costs 0.16 ms per call locally and projects 0.48 s at 600 calls (`docs/tank/traces/sc45_2026-11-09/budget.json`).
- Measured here with pip `quickjs`, random weights, arithmetic only: about 26–33 ns per multiply-add; a 21×21 BFS 0.09 ms; parsing the largest official observation 0.02 ms (`quickjs_cost_h64.json`, `quickjs_cost_h96.json`). At 600 calls and the repository's ×4.8 scale, a 26k-multiply-add network projects about 2.0 s and a 44k one about 4.2 s. The ×4.8 is U1.

## 8. Prerequisites before any policy is trained on this simulator

Ordered. P0 items are demonstrated; a learner would train on wrong inputs without them.

- **P0.** Fix D1–D5, each with a regression test built from the official rows. Round coordinates (D6). Keep `_map` out of every policy input (D7). Re-run `probes/official_format.py` and `probes/official_timing.py` semantics as engine tests against every own-seat export available on the train branches, not only these four.
- **P1.** Implement the official text for T1–T9 behind named rule flags, defaulting to the text. Verify each from traces where a trace exists (boost seats for T1; any-seat exports are permitted by section 13 of the rules). Where no trace exists, keep the flag and randomize it during training (see the design, section 7).
- **P1.** Restore the replay differential check on a corpus that is stored with its hashes, and extend it from public frames to per-seat observations and events.
- **P1.** Replace `generate_arena` with a generator that follows the documented thresholds and clearing rules, and gate it on the distribution of the recorded maps. Exact seed reproduction is not available (U3).
- **P2.** Re-measure the platform CPU factor on a deliberate TEST-slot probe with a known cost. That is a live action and needs Jacky's approval; until then keep ×4.8 and a 50% margin.
- **P2.** Calibrate the evaluation pool against live outcomes (3.6) before any offline place is read as strength.

## 9. Unresolved

- The official engine revision, and therefore whether T1–T9 are simulator errors or documentation errors.
- The platform CPU factor (U1).
- The map and supply random streams (U3, U4).
- Live matchmaking and the strength of the tables above rating 3,000 (U7).
