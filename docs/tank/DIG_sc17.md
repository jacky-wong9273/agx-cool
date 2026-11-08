# Tank dig sc17 — coverWait off, stand and fight (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, #149, and #118–#122 were not merged.

`tank/scripted/candidates/sc17.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc17"`. `P.coverWait` is 0. Every other `P` value is the sc1 value, including `holdR` 6, `lineStep` 1, `lowRetreatHp` 0, `skipShielded` 0, `hitFloor` 0.581, `earlyNoTrade` 21, `approachR` 0, and `starRace` 0. The existing cover branch is unchanged. With `coverWait` at 0 that branch does not run, and an in-disk lined seat falls through to `aimOrWait`. There is no `holdEff` and no `starStepsEff`. The cast gates, `lineStep`, the hit floor, `skipShielded`, and the fire call stay the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), or the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)). Those families stay stopped.

## Why

sc1's `coverWait` is 1. Inside the hold disk (`holdR` 6), when a rival has a clear line onto the seat, the existing branch calls `goFor` toward an unlined cell that is still inside that disk. That is a cover step. It is already in the sc1 bytes. This file turns that flag off and leaves every other byte alone. The seat then falls through to `aimOrWait`: aim if the turret is off the nearest rival, otherwise wait. It is a new family. It is stand-and-fight on the existing branch. It is separate from the terrain cover rewrites and from `holdEff`.

The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11, place upper bound `+0.0008062499999999999`, early naked tied at 120/800), the longer early silence (sc12, place upper bound `+0.020029773048306977`, early naked 117/800 versus 120/800), the banked floor loosen to 0.40 (sc13, place upper bound `+0.024529650523902276`, early naked 120/800 versus 120/800), the banked floor tighten to 0.72 (sc14, place upper bound `+0.02222900487254001`, early naked 120/800 versus 120/800), the ring-exit (sc15, place upper bound `+0.05903329518200803`, early naked 121/800 versus 120/800), and the shielded-fire skip (sc16, place upper bound `+0.10502850834596261`, early naked 113/800 versus 120/800) already failed their own offline bars. This dig does not reopen them.

## Hypothesis

A seat places better, or at least not worse, if `coverWait` is 0 and the existing in-disk lined branch stays inert. The place upper bound of (sc17 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `holdR` at 6, `lineStep` at 1, `lowRetreatHp` at 0, `skipShielded` at 0, `hitFloor` at 0.581, `earlyNoTrade` at 21, `approachR` at 0, `starRace` at 0, and `starSteps` at 27, and it should leave the cast gates and the fire order on the sc1 bytes. A better mean place, or kills not down while the place upper bound is ≤ 0, or in-disk lined cover-seek `goFor` attempts that clearly fall, would be interesting. None of those is required to pass. The cover-seek count and the lined-in-hold movement count are not pass bars.

## Exact delta

`tank/scripted/candidates/sc17.js`, sha256 `8ee689b4efc384ec9082bcc035fd721091a997b2ffe809539eb91c7304306ffd`, 17,691 bytes, commit `5d9c7e5382a48b5973263e24dc113029b69fd0b0`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the `P` objects differs only in `speech` and `coverWait`.

1. Header names sc17 and records the sc1 base hash.
2. `P.speech` is `"sc17"`.
3. `P.coverWait` is 0.
4. Every other `P` value is the sc1 value, including `holdR` 6, `lineStep` 1, `lowRetreatHp` 0, `skipShielded` 0, `hitFloor` 0.581, `earlyNoTrade` 21, `approachR` 0, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, and `retreatR` 3.284.

The branch that reads the parameter is the sc1 branch:

```javascript
  const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];
  if (dist(me.cell, c) > P.holdR) { if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR)) return; }
  else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {
    if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR && !lined(game, rivals, x, y), 200)) return;
  }
  aimOrWait(me, game, t);
```

`dist` is Euclidean. `lined` with no range is a clear shot from any rival. With `coverWait` at 0 the `else if` is false, `goFor` in that branch is not called, and the call reaches `aimOrWait`. `aimOrWait` aims at the nearest rival, or waits `waitTicks` 2 when the turret is already there. It does not step. Dodge, bomb escape, the casts, the star block (`starSteps` 27, `starRace` 0), `lineStep` 1, the low-hp block (`lowRetreatHp` 0), the ammo and kit blocks, and the walk back into the disk (`holdR` 6, `approachR` 0) are the sc1 lines and still run before this branch.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc17.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 134.511 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The cover-seek counts and the lined-in-hold movement counts are soft measures. They are not pass bars. `cover_seek_attempts` counts calls of `goFor` from the existing in-disk lined cover branch. The increment sits before that `goFor`. `cover_seek_steps` counts the returns on which that `goFor` queued a step. The increment sits after the step is queued, then the same return runs. `lined_in_hold_decisions` counts `onIdle` entries whose Euclidean distance to `floor(center)` is ≤ `holdR` and `lined()` is true. `lined_in_hold_move_decisions` counts those entries whose reply contains at least one `go`. `lined_in_hold_go_ticks` is the number of `go` commands on those entries. Each `go` is one queued movement tick. The lined-in-hold check is the entry cell. The command read happens after `onIdle` returns and does not change the list. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. `SC_COVER_COUNT=0` keeps the other counters and skips the cover counters.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the counters read sc17 attempts 0, steps 0, lined-in-hold decisions 641, move decisions 188, go ticks 188, and sc1 attempts 95, steps 91, lined-in-hold decisions 604, move decisions 233, go ticks 233. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

`docs/tank/traces/sc1_params.json` is the sc1 parameter record the vendored scripted test compares with `render_sc` against `candidates/sc1.js`. It is not a product of this paired run.

## PASS

On the paired stream, all of:

- Upper bound of (sc17 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc17 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or kills not down while the place upper bound is ≤ 0, or in-disk lined cover-seek `goFor` attempts that clearly fall.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc17 − sc1) > 0.
- Early-naked count of sc17 worse than sc1.
- Star median of sc17 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 169/800 on sc17 and 120/800 on sc1, so that bar fails too. Mean place is worse than sc1. Faults are 0. The star median is unchanged. Mean kills are higher, and the place upper bound is above 0, so the interesting kills clause does not hold. The cover-seek attempts do fall, from 8688 on sc1 to 0 on sc17.

| | sc17 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.49375 | 1.4575 |
| Early naked | 169/800 (0.21125) | 120/800 (0.15) |
| Mean stars | 5.4425 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.1025 | 4.03 |
| Mean deaths | 1.5175 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 15, mean stars 1.1333333333333333 | 20, mean stars 1.75 |
| In-disk lined cover-seek `goFor` attempts | 0 | 8688 |
| Cover-seek steps queued | 0 | 8671 |
| Decisions starting lined inside holdR | 60452 | 57222 |
| Those decisions that queue a `go` | 14625 | 22198 |
| `go` ticks queued on those decisions | 14627 | 22201 |

Place delta (sc17 − sc1) is **0.03625**, SE 0.0342909834391802, upper bound **+0.09265866775745144**. By table kind: ctrl −0.03333333333333333 (60 seeds, SE 0.058363591829359726), field 0.025362318840579712 (69, SE 0.0595577548254862), tier 0.1056338028169014 (71, SE 0.0592674028961195). The sum of the 200 seed-mean deltas is 7.25, and 7.25 / 200 is 0.03625. The sum of the 800 match place differences is 29.0. The place sums are 1195.0 and 1166.0.

3 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 797 matches differ on at least one of those fields. Place differs on 373 matches. 158 seeds have a nonzero seed-mean delta. The extreme seed means are seed 28 at +1.5 and seed 199 at −1.5.

Early-naked flags: 54 matches are early on both sides, 115 are early only on sc17, and 66 are early only on sc1. 169 = 54 + 115 and 120 = 54 + 66.

The cover-seek identity on sc17 is attempts 0 and steps 0. sc1 attempts 8688 and steps 8671, so 17 attempts found no route. All 800 paired matches record at least one sc1 attempt and zero sc17 attempts. Zero matches record a sc17 attempt. Zero matches record neither.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the cover-seek counts, the lined-in-hold counts, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.09265866775745144. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 169/800 versus 120/800. |
| Interesting: mean place better | No. 1.49375 versus 1.4575. Seed delta +0.03625. |
| Interesting: kills not down while place upper bound ≤ 0 | No. Kills 4.1025 versus 4.03 are up. The place upper bound is above 0, so the clause does not hold. |
| Interesting: in-disk lined cover-seek `goFor` clearly down | Yes. sc17 attempts 0 and steps 0. sc1 attempts 8688 and steps 8671. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 169 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and early naked is higher than sc1. The star median is unchanged, and there were no harness errors. Either kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc17_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 0 was locked before the run. The file was not edited after commit `5d9c7e5382a48b5973263e24dc113029b69fd0b0`. This result does not open another cover rule, a hold change, an approach change, an `earlyNoTrade` change, a floor change, a retreat change, a shield-filter change, or a star-cap change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, or sc16.
- `P.coverWait` is the only behaviour change. A seat outside the disk still walks in. `lineStep` 1 still steps off a point-blank line. Dodge, stars, kits, and ammo still move when their sc1 gates are true. The order relative to dodge, cast, stars, and the center hold is the sc1 order. `aimOrWait` is the fall-through when the cover branch is inert.
- The cover counts are decision accounting along each side's own path. They are not a place result. sc17 records 0 attempts and 0 steps. sc1 records 8688 attempts and 8671 steps. sc17 records 60452 decisions that start lined inside the disk and 14627 `go` ticks on 14625 of them. sc1 records 57222 such decisions and 22201 `go` ticks on 22198 of them. Two sc17 decisions and three sc1 decisions queued two `go` commands; the rest of the moving decisions queued one. The 2-seed prefix matched the uncounted file on all 16 outcome rows. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.4425 versus 5.7475 (stored difference −0.3049999999999997). Mean kills are 4.1025 versus 4.03 (stored difference +0.07249999999999979). Mean deaths are 1.5175 versus 1.31875 (stored difference +0.19874999999999998). Lives are 1.4825 versus 1.68125 (stored difference −0.19874999999999998). Score is 26.1575 versus 26.9475 (stored difference −0.7900000000000027). Stars at first death are 1.3630952380952381 on n=672 versus 1.6823899371069182 on n=636 (stored difference −0.31929469901168006). Place-4 mean stars are 1.1333333333333333 on n=15 versus 1.75 on n=20 (stored difference −0.6166666666666667). None of those columns is a separate kill. The kills are the place upper bound and the early-naked count. The star-median kill does not fire.
- One hundred fifty-eight seeds move. The place-point sum is +29.0 across 800 matches. The SE of the seed means is 0.0342909834391802, so the upper bound is +0.09265866775745144. That bound is a fail. Early naked is higher, 115 matches early only on sc17 and 66 early only on sc1, and that bar fails. It is not a cue to retune the flag.
- Ctrl's kind delta is −0.03333333333333333 on 60 seeds. Field is +0.025362318840579712 on 69 seeds and tier is +0.1056338028169014 on 71 seeds. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- The cover-seek count falls on every one of the 800 matches, and lined-in-hold `go` ticks fall from 22201 to 14627, while lined-in-hold decisions rise from 57222 to 60452. That split is the locked change doing what it says: the seat stays on the line inside the disk and queues fewer steps. Place and early naked both get worse on that same change. That split is the result. It does not open a next design.
