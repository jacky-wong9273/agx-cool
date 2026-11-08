# Tank dig sc20 — longer lined-cast skillLineR 4 (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, #149, #150, #151, #152, and #118–#122 were not merged.

`tank/scripted/candidates/sc20.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc20"`. `P.skillLineR` is 4. Every other `P` value is the sc1 value, including `skillHp` 1, `skillRivalD` 9.421, `skillOnThreat` 1, `oneCast` 1, `holdR` 6, `coverWait` 1, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `approachR` 0, `starRace` 0, `lowRetreatHp` 0, and `lineStep` 1. The lined-cast gate is the sc1 gate. It reads `P.skillLineR`. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), or the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)). Those families stay stopped. This file is a new family: the lined-cast radius only.

## Why

sc1 casts when a rival within Chebyshev 2 has a clear line (`skillLineR` 2), and also at hp 1 with a rival within 9.421, and on an incoming threat. Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), and the global hold of radius 5 (sc19) already failed their own offline bars.

Those files changed a different gate. This file does not. It changes the constant the existing lined-cast reads. `P.skillLineR` is 4. `skillHp` stays 1. The cast path and the fire order stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if that lined-cast fires when a rival within Chebyshev 4 has a clear line, instead of only within 2. The place upper bound of (sc20 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `skillHp` at 1, `skillRivalD` at 9.421, `skillOnThreat` at 1, `oneCast` at 1, `holdR` at 6, `coverWait` at 1, `hitFloor` at 0.581, `skipShielded` at 0, `earlyNoTrade` at 21, `approachR` at 0, `starRace` at 0, `lowRetreatHp` at 0, and `lineStep` at 1, and it should leave the cast path and the fire order on the sc1 bytes.

A better mean place, or an early-naked count clearly below sc1, or fewer deaths while the place upper bound is ≤ 0, would be interesting. None of those is required to pass. A count of lined-casts whose nearest liner sits in Chebyshev (2, 4] is a soft measure. On sc1 that count is 0, because a true gate at radius 2 has a liner at Chebyshev ≤ 2.

## Exact delta

`tank/scripted/candidates/sc20.js`, sha256 `47d3b0d4d2e0e609367f3e0b5d4b60157a6ebb34ad2eb4a6256857b9b84c5d4f`, 17,796 bytes, commit `42bdc2c299f73253dd69ac7ae263cdd2bfe16032`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `skillLineR`.

1. Header names sc20 and records the sc1 base hash.
2. `P.speech` is `"sc20"`.
3. `P.skillLineR` is 4.
4. Every other `P` value is the sc1 value, including `skillHp` 1, `skillRivalD` 9.421, `skillOnThreat` 1, `oneCast` 1, `holdR` 6, `coverWait` 1, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The lined-cast that reads the parameter is the sc1 gate:

```javascript
function lined(game, rivals, x, y, range) {
  return rivals.some(r => (range === undefined || cheb(r.cell, [x, y]) <= range) && shotDir(game, r.cell, [x, y]) >= 0);
}
```

```javascript
  if (P.skillLineR > 0 && me.skillCd === 0 && !shieldUp && lined(game, rivals, me.cell[0], me.cell[1], P.skillLineR)) castSkill();
```

`cheb` is Chebyshev. `shotDir` is a clear straight shot from the rival cell to our cell. With `skillLineR` at 4 the range test is Chebyshev ≤ 4. `castSkill` is the sc1 function: `useSkill()` unless `oneCast` is on and this call already cast. The threat cast and the hp cast sit above this line and are unchanged. `skillHp` stays 1, so the hp cast is still hp ≤ 1. There is no second cast path.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc20.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 136.627 seconds (136.627324462). The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The lined-cast count is a soft measure. The bridge inserts it only after the existing gate is already true, then calls the same `castSkill()`. The nearest liner is the minimum Chebyshev distance among rivals with `shotDir` from the rival cell to `me.cell` ≥ 0, the same pair `lined` uses. `skillLineMidGates` increments when that distance is in (2, 4]. `skillLineMidCasts` increments on that same gate when `useSkill()` will run. The predicate is `!(oneCast && cast)`, read before `castSkill`. `SC_LINECAST_COUNT=0` skips the insertion. `SC_APPROACH_COUNT=0` loads the file bytes with every JavaScript counter skipped. Neither counter queues a command. Neither is a pass bar. On sc1 both counts stay 0.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side, workers 1) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the sc1 cover counters read attempts 95, steps 91, lined-in-hold decisions 604, move decisions 233, go ticks 233, which is the published prefix. The sc20 mid-cast count on that prefix was 9 and the sc1 count was 0. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

`docs/tank/traces/sc1_params.json` is the sc1 parameter record the vendored scripted test compares with `render_sc` against `candidates/sc1.js`. It is not a product of this paired run.

## PASS

On the paired stream, all of:

- Upper bound of (sc20 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc20 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or early-naked clearly down, or deaths down while the place upper bound is ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc20 − sc1) > 0.
- Early-naked count of sc20 worse than sc1.
- Star median of sc20 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 125/800 on sc20 and 120/800 on sc1, so that bar fails too. Mean place is worse than sc1. Deaths are higher. Faults are 0. The star median is unchanged. The new band did fire: 999 lined-casts on sc20 had a nearest liner in Chebyshev (2, 4], and sc1 had 0.

| | sc20 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.49875 | 1.4575 |
| Early naked | 125/800 (0.15625) | 120/800 (0.15) |
| Mean stars | 5.60875 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 3.95125 | 4.03 |
| Mean deaths | 1.35625 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 22, mean stars 1.6363636363636365 | 20, mean stars 1.75 |
| Lined-casts with nearest liner in (2, 4] | 999 (gates 1070) | 0 (gates 0) |

Place delta (sc20 − sc1) is **+0.04125**, SE 0.02261052557624813, upper bound **+0.07844431457292816**. By table kind: ctrl 0.07916666666666666 (60 seeds, SE 0.04051734068793071), field 0.014492753623188406 (69, SE 0.033002968318207676), tier 0.035211267605633804 (71, SE 0.04322737561095336). The sum of the 200 seed-mean deltas is 8.25, and 8.25 / 200 is 0.04125. The sum of the 800 match place differences is 33.0. The place sums are 1199.0 and 1166.0.

446 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 354 matches differ on at least one of those fields. Place differs on 167 matches. 108 seeds have a nonzero seed-mean delta. The minimum seed-mean is −0.75 on seeds 31, 58, 82, 95, 105, and 109. The maximum is +1.25 on seed 3.

Early-naked flags: 111 matches are early on both sides, 14 are early only on sc20, and 9 are early only on sc1. 125 = 111 + 14 and 120 = 111 + 9.

Among the 727 paired matches whose end stars are ≥ 2 on both sides, sc20 mean place is 1.4291609353507566 and sc1 mean place is 1.4085281980742779. The paired delta is **+0.02063273727647874**. That is worse. The two sides do not select the same set: 12 matches finish at ≥ 2 stars only on sc20, 19 only on sc1, and 42 on neither. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687, the same count and place the sc19 dig recorded for that sc1 slice on this stream. sc20's own ≥ 2 slice is 739 matches at mean place 1.4289580514208389. The interesting bar uses the paired intersection, and this slice is not that bar.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the mid-cast totals, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.07844431457292816. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 125/800 versus 120/800. |
| Interesting: mean place better | No. 1.49875 versus 1.4575. Seed delta +0.04125. |
| Interesting: early-naked clearly down | No. 125 versus 120. |
| Interesting: deaths down, with place upper bound ≤ 0 | No. Deaths 1.35625 versus 1.31875 (stored difference +0.03749999999999987). The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 125 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and early naked is higher than sc1. The star median is unchanged, and there were no harness errors. Either kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc20_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 4 was locked before the run. The file was not edited after commit `42bdc2c299f73253dd69ac7ae263cdd2bfe16032`. This result does not open another lined-cast radius, a `skillHp` change, a cast-path rewrite, a hold change, a cover rule, an approach change, an `earlyNoTrade` change, a floor change, a retreat change, a shield-filter change, or a star-cap change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, or sc19.
- `P.skillLineR` is the only behaviour change. `lined` stays Chebyshev plus a clear shot. `castSkill` stays the sc1 function. `skillHp` stays 1, so the hp-2 cast counters stay 0 on both sides. `approachR` stays 0, so the approach line does not fire (approach fires 0 on both sides). `holdR` stays 6 and `coverWait` stays 1. Bomb escape, dodge, a lined shot, the threat cast, the hp cast, the star route, the line step, the kit, and the ammo box stay in the sc1 order.
- The mid-cast counter is decision accounting. It runs only when the existing gate is already true. 1070 gates on sc20 had a nearest liner in (2, 4]. 999 of those called `useSkill()`. 71 did not, because `oneCast` had already cast on that call. sc1 records 0 gates and 0 casts. 602 sc20 matches have at least one such gate. 581 have at least one such cast. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed 9 casts on sc20 and 0 on sc1. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.60875 versus 5.7475 (stored difference −0.13874999999999993). Mean kills are 3.95125 versus 4.03 (stored difference −0.07875000000000032). Mean deaths are 1.35625 versus 1.31875 (stored difference +0.03749999999999987). Lives are 1.64375 versus 1.68125 (stored difference −0.03749999999999987). Score is 26.35875 versus 26.9475 (stored difference −0.588750000000001). Stars at first death are 1.6056338028169015 on n=639 versus 1.6823899371069182 on n=636 (stored difference −0.07675613429001671). Place-4 mean stars are 1.6363636363636365 on n=22 versus 1.75 on n=20 (stored difference −0.11363636363636354). None of those columns is a separate kill. The kills are the place upper bound and the early-naked count. The star-median kill does not fire.
- One hundred eight seeds move. The place-point sum is +33.0 across 800 matches. The SE of the seed means is 0.02261052557624813, so the upper bound is +0.07844431457292816. The point delta is positive and the bound is above 0. Early naked is higher, 14 matches early only on sc20 and 9 early only on sc1, and that bar fails. The new band fired 999 times. That is not a cue to retune the radius.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc20 records 552807 ticks inside the disk and 662532 alive ticks (share 0.8343853579902556). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.005809065521424905). Cover-seek attempts are 8741 on sc20 and 8688 on sc1. Steps are 8726 and 8671. Lined-in-hold decisions are 57045 and 57222. The sc1 attempt and step totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is +0.07916666666666666 on 60 seeds. Field is +0.014492753623188406 on 69 seeds and tier is +0.035211267605633804 on 71 seeds. Every kind's point delta is positive. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is worse, early naked is worse, deaths are higher, and the place upper bound is above 0, on a stream where the new lined-casts did run. That is the result. It does not open a next design.
