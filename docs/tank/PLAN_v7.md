# Multiplayer Tank Battle — PLAN v7

Tank only. Poker stays in `docs/poker/` and `poker/`. Status: **dev branch only. Tip held.** Nothing in this plan is posted to agx.cool, and nothing here updates `main`.

- **Base:** tank v6 runscript at `3c5a8fb` (blob `11fd023`, 29,980 bytes). That file is agx version **6**, code_hash `5ad16ec5f35e`, posted 2026-10-15 00:03:56 UTC. `dev` at `418d984` still had the cloak H1.0.z script. v7 replaces that script with the v6 file plus the edits below. `tank/sim/` is the v6 harness from the same SHA, so `node tank/sim/smoke.js` can run here.
- **Build order:** the AD list in this file. Each item is in unless the 2026-10-15 leads contradict it with data. One item is narrowed that way (ring exit). The rest are implemented as specified.
- **Sources:**
  - PR #28, `cursor/tank-v7-leads` @ `efe1fb5`, `docs/tank/analysis/2026-10-15_v7_leads.md`. 500 succeeded ranked jobs, 2026-10-14 22:45Z through 2026-10-15 00:40Z, plus the 8 live v6 seats. Raw replays are not in that PR; job ids are in its `data/v7_job_ids.txt`.
  - PR #27, `cursor/tank-v6-live-tip-19fe`, eight v6 matches. Files `docs/tank/traces/2026-10-15_v6_*` on that branch. This branch indexes them and does not re-copy the blobs.
  - v6 plan and gates: `docs/tank/PLAN_v6.md` at `3c5a8fb` (D1–D5). v7 keeps that star loop, hit table, shield casts, and boost tag.

## 1. Evidence

### 1.1 Live v6, n=8 (PR #27)

| Gate | Bar | v6 | Call |
| --- | --- | --- | --- |
| Faults | 0 | 0 | PASS |
| Fire | every match | 27–50 | PASS |
| Deaths / match | ≤ 1.80 | 2.125 (17/8) | MISS |
| 1 hp ring deaths off a star | ≤ 50% of deaths | 15/17 = 88.2% | MISS |
| Ticks at 1 hp | median ≤ 420 | 152.5 | PASS |
| Stars | median ≥ 6 | 8.5 | PASS (D5 stays) |
| Place | median ≤ 2 | 1.5 | PASS |
| Wins | ≥ 40% | 4/8 | PASS |

Points median 25.5. PR #28 rescores the same eight jobs and adds time at 1 hp as a **share of alive time**: pooled 24.0%, median 27.5% (per match 5, 4, 27, 18, 36, 28, 49, 50%). The tick median passes. The share misses an 18% bar.

PR #28 on those replays, all 17 deaths:

- All 17 at hp 1, on open `.`, with no shield or effect of our own.
- 16/17 within Chebyshev 3 of center. 0 on grass. 0 within 10 ticks of a star pickup.
- Killer distance ≤ 2 in 14/17. Killer loadout shield 11, boost 5, pierce 1. Killer hp 3 in 10/17.
- 13/17 in the first 40% of the clock.
- Repair on the field in 9/17, all 5–8 cells away, and not taken.
- A star was live in 7/17, at 1–4 cells. The deaths are the 1 hp ring cell next to a full-hp tank, with a kit sitting just outside D4's old radius.

State-proxy triggers on the same eight replays (the training JSONL has no decision tags): D1 30 episodes, D2 39, D4 35 (kit taken within 30 ticks in 10, 29%), D5 46 episodes / 718 ticks (133 of them on grass, 19%).

### 1.2 Field, 500 matches (PR #28)

Groups are player-matches with our pre-v6 seats removed. top10 n=240, all_field n=1976, us_v6 n=8.

- d0 (ticks 0–119) hp lost vs score, all_field: 0 hp → mean score 19.6 and late stars 3.27 (n=639); ≥3 hp → score 12.7 and late stars 1.68 (n=536). Spearman d0 hp lost vs score **−0.29**. us_v6 d0 is 1.88 hp and 0.38 deaths, the worst d0 of any group in that table.
- Early proximity is the other direction. Early-contest ticks vs score, Spearman **+0.16**. Terciles score 15.1, 17.4, 18.7. Anoxia D (n=24) has 75 early-contest ticks against a field 60, and only 1.08 d0 hp lost against a field 1.43. Top10 contest 91% of early stars and are idle 45% of the time inside the fight (rival within 4 on 61% of samples).
- Repair, top10, 788 low-hp episodes: a kit on the field at onset 47% of the time; took it within 150 ticks in 67% of those; died 19% if taken (46/246) and 62% if a kit was available and skipped (124/200). Top10 walk about 16 path cells for a kit. us_v6 path cells 10.1, and 9 of our 17 deaths had a kit at 5–8 cells.
- Shots: top10 44 per match, us_v6 38 (n=8). Hits on a 1 hp target are 26% vs 27% and do not separate top from bottom. All top 10 run shield.
- Late stars face 0.82 rivals within 4, early stars 1.40. No d0 death: 3.11 late stars. A d0 death: 1.70.

Small-n: every us_v6 figure is 8 matches, 24 low-hp episodes, 17 deaths.

## 2. Decisions

Inherited from v6 and left in place: shield loadout, the star route (3 ticks a cell, 1 a 90° turn), the hit table, shield casts, the sticky boost tag at 0.40 cells/tick, D3's quiet cell inside Chebyshev 3, the 30-tick unstick, bombs avoided and never placed. D5 stays, because v6 stars median is 8.5.

### D2 — step off a close line

**Rule.** Shield down and not being cast, a visible rival within 4 has a clear line, and we are not firing at that rival: step to a passable neighbour that breaks the line. Current hull first. This still runs after a star we are taking, and before repair, ammo, cover, and the waiting cell.

The 1 hp ring exit below steps off **before** that star. A repair whose route is under a line also steps off before the first step of the route.

**Why it stays.** PR #28 counts 39 shield-drop episodes with a rival within 4 (4–7 a match). PR #27: 14/17 killers were at distance ≤ 2, and all 17 deaths had our shield down. Stepping off is the gap those kills use.

**Why it stays behind a star we are still taking.** PR #28: early-contest ticks correlate with score at +0.16, and top10 contest 91% of early stars. Putting every sidestep ahead of the star would cut that presence. The deaths to stop are the 1 hp ring holds, which the ring-exit block handles first.

### Repair at 10, with a line guard

**Rule.** `REPAIR_STEPS` is 10 (v6 was 8). Same unit as v6: route-field cost, 3 ticks per straight cell, turns included. At hp ≤ 2, take a kit inside that cap when we are not strictly nearest a live star. The ring-exit block ignores the nearest-star guard.

A route is refused when any cell it enters has a visible rival within Chebyshev 3 with a clear line onto that cell. If we are already on such a cell, the action is a sidestep (`D2`), and the kit waits until the next call. Standing on the kit with no close line waits, so the crate can be collected. A path that only crosses a line further along is skipped; we do not walk it.

**Why 10.** PR #28's recommendation is a kit within 10 cells. 9/17 v6 deaths had a kit at 5–8 cells and did not take it. Top10 walk about 16 path cells; the written lead, and this AD item, stop at 10. Died-if-taken is 19% against 62% if a kit was there and skipped (top10, 788 episodes). The same note says the correlation is selected: kits are taken when the walk is safe. The line guard is that condition.

### D1 — star ban

**Rule.** Unchanged from v6. hp ≤ 1, shield down, shield on cooldown: do not path to or hold a star within Chebyshev 3 of center when a visible rival has a clear line onto that star, or a clear line onto us from within 4. Exception: our route is at least 6 ticks ahead of every visible rival (Chebyshev × 3) and nobody has a line onto the star. Otherwise cover or a safe kit.

**Why it stays.** v6 still died on the ring, and 7/17 of those deaths had a star live at 1–4 cells, but 0/17 were within 10 ticks of a pickup. The ban is the hot center star, not every star. The 6-tick exception is what keeps a free pickup: on the older v5 sample, firsts take 9.6 stars and fourths 2.4 (`PLAN_v6.md` at `3c5a8fb`).

### D5 — cover

**Rule.** Unchanged when there is no ring threat: hp ≤ 1, shield down and on cooldown, no live star, a rival in sight, idle under 30. Hold a covered cell inside Chebyshev 5 (grass, or a cell with no clear line), or path to one. While the ring threat in the next section is on, that cell must sit outside Chebyshev 3.

**Why it stays.** v6 stars median 8.5, so the v6 rule "drop D5 if stars fall below 5" does not fire. PR #28 still finds 46 D5 episodes and 718 ticks, only 19% of them on grass, and 16/17 deaths inside the ring on open ground. Cover stays; the ring exit moves the threatened hold outward.

### Ammo reserve 2 → 1

**Rule.** A full-hp rival is a legal target at ammo ≥ 1 (v6 required ammo ≥ 2). An ammo crate is fetched only when ammo < 1, still within 6 route steps (v6 fetched at ammo ≤ 1). The hit-table floors are unchanged (0.30 / 0.18 / 0.10 / 0 at 1 / 2 / 3 / 4 rounds).

**Why.** PR #28: top10 fire 44 shots, us_v6 38. Hits on a 1 hp target are 26% vs 27% and do not separate the groups, so saving the last shell for a finisher is not the gap. Opening at ammo 1, and not leaving the ring to restock while a shell remains, is the fire-rate change. No new target picker.

### Ring exit at 1 hp

**Rule.** hp ≤ 1, shield down, shield on cooldown, and either any visible rival within 3 or a shield/boost rival within 5: do not take the star this call. Step off that rival's line first. Then a safe kit within 10, star or no star. Then a covered cell with Chebyshev distance to center in 4 or 5. Then one step that increases that distance and is not on the threat's line.

A shield rival is a seat we have seen with `effects.shield`. A boost rival is the v6 hunter tag or `effects.boost`. Rival observations in the v6 training rows have no loadout field (`cell`, `effects`, `hp`, `hull`, `moving`, `seat`, `turret`, `x`, `y` only), so the tag is sticky from the effect.

**Why the condition is the lead's sentence.** PR #28 says: at 1 hp with the shield not ready, any rival within 3, or a shield or boost rival within 5, step out of its line and go for a kit within 10, star or no star. That matches 14/17 point-blank kills and 16/17 ring deaths. A 1 hp hull with nobody in that radius stays on the v6 star and D5 rules. Early presence correlates with score (+0.16), and an empty-ring exit would give that up. The eight-match death list has a killer every time.

### No unshielded trades on ticks 0–120

**Rule.** On ticks 0 through 120 inclusive, if our shield is not already up, do not fire. If the shield is ready and the next queued step would newly enter Chebyshev 4 of a rival, cast and do not take that step this call. If a rival is already within 4 and the shield is ready, cast (the v6 cast list, plus this early case) and still move: we are already in the fight. Entering while the shield is on cooldown, without firing, stays legal so the early contest is kept.

**Why.** PR #28: d0 hp lost of 0 scores 19.6; ≥3 scores 12.7 (n=1976). us_v6 d0 hp is 1.88. The same table says cutting early presence is the wrong cut. The rule drops the shot, not the approach.

### D-tags

**Rule.** Every call sets `speech` to one string, sliced to 40 characters: `v7:` plus the hull tag (`D2`, `D4`, `D1`, `D5`, `R1`, `E0`, `star`, `ammo`, `D3`, `dodge`, `escape`, `hunter`, `unstick`, `hold`). `+E0` is appended when an early shot was withheld. The old one-time `Stars.` line is gone so the tag fits the single speech slot.

**Why the schema allows it.** `tank/sim/validate.js` (from `3c5a8fb`) accepts `speech` as an array of length at most 1 whose string is at most 40 characters. PR #28 asked for D1–D5 ids on speech or the trace because the v6 JSONL has no decision tags and the trigger counts above are state proxies.

## 3. Order on each call

Turret: imminent shield, then a shot unless the early rule withheld it, then the contact shield. Hull: bomb escape, shell dodge, boost-hunter break, **ring exit** (D2 step, D4 kit, D5/R1 leave), star (D1 may refuse it; E0 may hold the step), **D2**, D1 cover or safe kit, D4 safe kit, ammo if empty, D5, D3, 30-tick unstick, `wait`.

## 4. What v7 does not change

- Contest rate on a star we are allowed to take, including one we are not strictly nearest to.
- No hold-and-shoot-the-collector.
- Grass is not a home. It is still D3's tie-break inside Chebyshev 3, and one form of cover inside Chebyshev 5.
- Hit table, shield cast list (plus the early "already within 4" cast), boost tag.
- `try/catch` in `onIdle` queues `wait(1)` and increments `caught`. 14-command cap. Source stays under 40 KB.

## 5. Live gates

Judge only after **≥ 8 live matches**. These bars are the v6 misses plus the share-of-alive bar from PR #28. They are not a local-engine target.

| Gate | Bar | v6 reference (n=8) |
| --- | --- | --- |
| Faults | 0 | 0 |
| Fire | > 0 in every match | 27–50 |
| Deaths / match | ≤ 1.80 | 2.125 |
| 1 hp ring deaths off a star | ≤ 50% of deaths | 15/17 |
| Time at 1 hp | ≤ 18% of alive ticks | pooled 24%, median share 27.5% |
| Stars | median ≥ 6; treat the ring exit as too wide if median < 5 | 8.5 |
| Place | median ≤ 2 | 1.5 |
| Wins | ≥ 40% | 4/8 |

## 6. Local check

`node tank/sim/smoke.js tank/runscript.js` on the eight PR #27 training logs (`2026-10-15_v6_*_training.jsonl`): **SMOKE PASSED**. 1,717 calls, invalid 0, thrown 0, caught 0, fire in 288 decisions, p99 1.532 ms, source 38,272 bytes. Mirror ×4: faults 0, longest idle 34, every seat fires (min 19), 112 stars in 8 matches. The local engine is not a placement claim; `PLAN_v6.md` §6 at `3c5a8fb` records how it under-produces stars and over-produces deaths relative to live v5.
