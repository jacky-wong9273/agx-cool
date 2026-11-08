# Tank dig sc22 — shorter fire range 6 (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, #149, #150, #151, #152, #153, #154, and #118–#122 were not merged.

`tank/scripted/candidates/sc22.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc22"`. `P.fireRange` is 6. Every other `P` value is the sc1 value, including `hitFloor` 0.581, `fireCdMax` 2, `fireAmmoMin` 1, `skipGuarded` 0, `skipShielded` 0, `holdR` 6, `stride` 1, `skillLineR` 2, `skillHp` 1, `approachR` 0, `starRace` 0, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, and `lineStep` 1. The fire gate is the sc1 filter. It reads `P.fireRange`. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), or the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)). Those families stay stopped. This file is a new family: the fire range only.

## Why

sc1 fires a lined shot out to Euclidean `fireRange` 8.353 when `fireCd <= 2`, ammo is at least 1, and the hit chance clears `hitFloor` 0.581 times the v7 floor. Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), and the double-step stride (sc21) already failed their own offline bars.

Those files changed a different gate. This file does not. It changes the constant the existing fire filter reads. `P.fireRange` is 6. `hitFloor` stays 0.581. `fireCdMax` stays 2. `fireAmmoMin` stays 1. The filter and the fire order stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if that filter refuses a lined shot whose Euclidean distance is in (6, 8.353] and still fires a lined shot at distance ≤ 6. The place upper bound of (sc22 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `hitFloor` at 0.581, `fireCdMax` at 2, `fireAmmoMin` at 1, `skipGuarded` at 0, `skipShielded` at 0, `holdR` at 6, `stride` at 1, `skillLineR` at 2, `skillHp` at 1, `approachR` at 0, `starRace` at 0, `coverWait` at 1, `earlyNoTrade` at 21, `lowRetreatHp` at 0, and `lineStep` at 1, and it should leave the filter, `shootIfLined`, and the fire order on the sc1 bytes.

A better mean place, or kills that are not down while the place upper bound is ≤ 0, would be interesting. None of those is required to pass. A count of lined shots whose taken distance is in (6, 8.353] is a soft measure. On sc1 that shot is fired. On sc22 the same predicate is refused, because 6 is below that distance and the existing filter drops the rival before `shootIfLined`.

## Exact delta

`tank/scripted/candidates/sc22.js`, sha256 `3cf81641ae2744fb07b612fec72841d5193162fb1e4ed95294005b1769589e79`, 17,772 bytes, commit `520789485a4632c3b4f0dbdbeb967e83b535f2ce`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `fireRange`.

1. Header names sc22 and records the sc1 base hash.
2. `P.speech` is `"sc22"`.
3. `P.fireRange` is 6.
4. Every other `P` value is the sc1 value, including `hitFloor` 0.581, `fireCdMax` 2, `fireAmmoMin` 1, `skipGuarded` 0, `skipShielded` 0, `holdR` 6, `stride` 1, `skillLineR` 2, `skillHp` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The filter that reads the parameter is the sc1 filter:

```javascript
  const targets = rivals.filter(r => dist(me.cell, r.cell) <= P.fireRange
    && !(P.skipGuarded && guarded(r)) && !(P.skipShielded && shielded(r)));
  if (!noTrade && shootIfLined(me, game, targets)) return;
```

`dist` is Euclidean (`Math.hypot`). `shootIfLined` is the sc1 function. It keeps the nearest rival in `targets` with a clear `shotDir` from our cell whose hit chance clears the floor, then aims and fires. With `fireRange` at 6 the range test is Euclidean ≤ 6. `skipGuarded` and `skipShielded` stay 0, so they do not remove anyone. `noTrade` stays the sc1 early window, tick ≤ 21 while the shield is down. There is no second fire path.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc22.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 138.902 seconds (138.90237498283386). The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The fire-band count is a soft measure. The bridge dry-reads the nearest rival within Euclidean 8.353 that passes the targets skip flags and the `shootIfLined` tests (clear `shotDir` from our cell, hit floor on Chebyshev). The dry read does not aim and does not fire. `fireBandGates` increments when that distance is in (6, 8.353]. `fireBandRefused` increments when that distance is also above `P.fireRange`. `fireBandFired` increments from the existing `shootIfLined` return when that return's range is in (6, 8.353]. `fireBandMismatch` increments when the dry read's prediction disagrees with that return. `SC_FIREBAND_COUNT=0` skips the insertion. `SC_APPROACH_COUNT=0` loads the file bytes with every JavaScript counter skipped. Neither counter queues a command. Neither is a pass bar. On sc1, `fireRange` is 8.353, so a band gate is inside the filter. On sc22, `fireRange` is 6, so a band gate is outside the filter.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. Cover-seek attempts are 8688 and steps are 8671. Lined-in-hold decisions are 57222. Center ticks are 557469/663500. Path steps per `goFor` are 1 (53019/53019). First-star mean tick is 209.3672172808132 on n=787. First Chebyshev-≤6 mean tick is 19.1475 on n=800. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side, workers 1) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, stars at first death, ammo at first death, ammo at death, first-star tick, and first Chebyshev-≤6 tick. On that prefix the sc1 cover counters read attempts 95, steps 91, lined-in-hold decisions 604, move decisions 233, go ticks 233, which is the published prefix. The sc22 band count on that prefix was 16 refused and 0 fired. The sc1 count was 21 fired and 0 refused. Mismatch was 0 on both sides. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

`docs/tank/traces/sc1_params.json` is the sc1 parameter record the vendored scripted test compares with `render_sc` against `candidates/sc1.js`. It is not a product of this paired run.

## PASS

On the paired stream, all of:

- Upper bound of (sc22 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc22 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or kills not down while the place upper bound is ≤ 0, or the soft band clearly separating fired shots on sc1 from refused shots on sc22.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc22 − sc1) > 0.
- Early-naked count of sc22 worse than sc1.
- Star median of sc22 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 115/800 on sc22 and 120/800 on sc1, so that bar passes. Mean place is worse than sc1. Faults are 0. The star median is unchanged. The band did separate: sc1 fired 1404 lined shots in (6, 8.353], and sc22 refused 1344 and fired 0.

| | sc22 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.48375 | 1.4575 |
| Early naked | 115/800 (0.14375) | 120/800 (0.15) |
| Mean stars | 5.70875 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.02875 | 4.03 |
| Mean deaths | 1.3125 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 18, mean stars 1.9444444444444444 | 20, mean stars 1.75 |
| Ammo at first death | 2.0429936305732483 (n=628) | 2.0770440251572326 (n=636) |
| Ammo at death | 2.0752380952380953 (n=1050) | 2.0995260663507107 (n=1055) |
| Lined shots with dist in (6, 8.353] | 1344 refused, 0 fired (gates 1344) | 0 refused, 1404 fired (gates 1404) |

Place delta (sc22 − sc1) is **+0.02625**, SE 0.02223373297288487, upper bound **+0.0628244907403956**. By table kind: ctrl 0.03333333333333333 (60 seeds, SE 0.04345051517880083), field 0.03260869565217391 (69, SE 0.03789857925046076), tier 0.014084507042253521 (71, SE 0.035421905182983916). The sum of the 200 seed-mean deltas is 5.25, and 5.25 / 200 is 0.02625. The sum of the 800 match place differences is 21.0. The place sums are 1187.0 and 1166.0.

307 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 493 matches differ on at least one of those fields. Place differs on 219 matches. 118 seeds have a nonzero seed-mean delta. The minimum seed-mean is −0.75 on seeds 13, 23, 53, 89, 157, and 179. The maximum is +0.75 on seeds 16, 33, 97, 124, 140, 144, 151, and 176.

Early-naked flags: 102 matches are early on both sides, 13 are early only on sc22, and 18 are early only on sc1. 115 = 102 + 13 and 120 = 102 + 18.

Among the 721 paired matches whose end stars are ≥ 2 on both sides, sc22 mean place is 1.4119278779472955 and sc1 mean place is 1.4077669902912622. The paired delta is **+0.004160887656033287**. That is worse. The two sides do not select the same set: 28 matches finish at ≥ 2 stars only on sc22, 25 only on sc1, and 26 on neither. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687, the same count and place the sc20 dig recorded for that sc1 slice on this stream. sc22's own ≥ 2 slice is 749 matches at mean place 1.417890520694259. The interesting bar uses the place upper bound and the kills column, and this slice is not that bar.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the band totals, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.0628244907403956. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 115/800 versus 120/800. |
| Interesting: mean place better | No. 1.48375 versus 1.4575. Seed delta +0.02625. |
| Interesting: kills not down, with place upper bound ≤ 0 | No. Kills 4.02875 versus 4.03 (stored difference −0.0012500000000006395). The place upper bound is above 0. |
| Interesting: band shots in (6, 8.353] fire on sc1 and are refused on sc22 | Yes. sc1 fired 1404. sc22 refused 1344 and fired 0. Mismatch 0 on both sides. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 115 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0. Early naked is lower than sc1, the star median is unchanged, and there were no harness errors. The place kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc22_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 6 was locked before the run. The file was not edited after commit `520789485a4632c3b4f0dbdbeb967e83b535f2ce`. This result does not open another fire range, a `hitFloor` change, a `fireCdMax` change, a `fireAmmoMin` change, a skip-flag change, a hold change, a stride change, an approach change, a star-race change, a lined-cast change, a `skillHp` change, an `earlyNoTrade` change, a retreat change, a cover change, or a line-step change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, or sc21.
- `P.fireRange` is the only behaviour change. The filter stays `dist <= P.fireRange` plus the skip flags. `dist` stays Euclidean. `shootIfLined` stays the sc1 function and still picks the nearest clear shot that clears the hit floor. `hitChance` still bins on Chebyshev and was not edited. `hitFloor` stays 0.581, so the banked-floor counters stay 0 on both sides. `approachR` stays 0, so the approach line does not fire (approach fires 0 on both sides). `stride` stays 1, so path steps per `goFor` stay 1 on both sides (54534/54534 versus 53019/53019). `skillLineR` stays 2 and `skillHp` stays 1, so the mid-cast and hp-2 counters stay 0. Bomb escape, dodge, the threat cast, the hp cast, the lined cast, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The band counter is decision accounting. It runs as a dry read of the same predicates, and the fired tally reads the object `shootIfLined` already returned. 1344 gates on sc22 had a nearest legal rival in (6, 8.353], and all 1344 were refused. 1404 gates on sc1 were in that band, and all 1404 were fired. Mismatch is 0 on both sides. 548 paired matches have at least one such gate on each side, and those two sets of matches are the same 548. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed 16 refusals on sc22 and 21 fires on sc1. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.70875 versus 5.7475 (stored difference −0.038749999999999396). Mean kills are 4.02875 versus 4.03 (stored difference −0.0012500000000006395). Mean deaths are 1.3125 versus 1.31875 (stored difference −0.006250000000000089). Lives are 1.6875 versus 1.68125 (stored difference +0.006250000000000089). Score is 26.87875 versus 26.9475 (stored difference −0.06875000000000142). Stars at first death are 1.6656050955414012 on n=628 versus 1.6823899371069182 on n=636 (stored difference −0.01678484156551696). Ammo at first death is 2.0429936305732483 on n=628 versus 2.0770440251572326 on n=636 (stored difference −0.03405039458398429). Ammo at death is 2.0752380952380953 on n=1050 versus 2.0995260663507107 on n=1055 (stored difference −0.02428797111261538). Place-4 mean stars are 1.9444444444444444 on n=18 versus 1.75 on n=20 (stored difference +0.19444444444444442). None of those columns is a separate kill. The kill is the place upper bound. The early-naked kill does not fire. The star-median kill does not fire.
- One hundred eighteen seeds move. The place-point sum is +21.0 across 800 matches. The SE of the seed means is 0.02223373297288487, so the upper bound is +0.0628244907403956. The point delta is positive and the bound is above 0. Early naked is lower, 13 matches early only on sc22 and 18 early only on sc1, and that bar passes. The band fired 1404 times on sc1 and was refused 1344 times on sc22. That is not a cue to retune the radius.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc22 records 563095 ticks inside the disk and 671744 alive ticks (share 0.8382583245998476). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.0019360989118328842). Cover-seek attempts are 9333 on sc22 and 8688 on sc1. Steps are 9323 and 8671. Lined-in-hold decisions are 57607 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is +0.03333333333333333 on 60 seeds. Field is +0.03260869565217391 on 69 seeds and tier is +0.014084507042253521 on 71 seeds. Every kind's point delta is positive. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is worse and the place upper bound is above 0, on a stream where the far lined shots did run. Early naked is lower, and that bar passes. That is the result. It does not open a next design.
