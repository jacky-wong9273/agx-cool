# Tank dig sc12 — soft early silence (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, and #118–#122 were not merged.

`tank/scripted/candidates/sc12.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc12"`. `P.earlyNoTrade` is 36. Every other `P` value is the sc1 value. The existing gate is unchanged: unshielded fire waits while `game.tick <= P.earlyNoTrade`. There is no per-call gate, no `holdEff`, and no `starStepsEff`. `holdR` stays 6. `approachR` stays 0. `starRace` stays 0. `starSteps` stays 27. `hitFloor` stays 0.581. The cast gates, `lineStep`, `coverWait`, and `lowRetreatHp` stay the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), or the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)).

## Why

sc1 holds unshielded fire until after tick 21 (`earlyNoTrade` 21). The 20:36 HKT window still records the early naked center death: 10 of 46 fresh matches, shield down, `skillCd` never 0, stars still 0, Chebyshev at most 4 from `[10, 10]`. Place 4 holds 4 of those 10. One more strict row, `19ee59de`, sits after the rate freeze (`docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), and the mild post-death star cap (sc11, place upper bound `+0.0008062499999999999`, early naked tied at 120/800) already failed their own offline bars. This file lengthens the existing unshielded silence through tick 36 and leaves every other byte alone.

## Hypothesis

A seat places better, or at least not worse, if unshielded fire waits until tick 36 instead of tick 21. The place upper bound of (sc12 − sc1) should be ≤ 0, and the early-naked count should be no higher than sc1. A shielded call can still shoot inside the window, because `noTrade` is true only when the shield effect is down. The same change should leave `holdR` at 6, `approachR` at 0, `starRace` at 0, `starSteps` at 27, and `hitFloor` at 0.581, and it should leave the cast gates, `lineStep`, `coverWait`, and `lowRetreatHp` on the sc1 bytes. An early-naked count clearly down (for example ≤ 100/800), or a better mean place, would be interesting. Neither is required to pass.

## Exact delta

`tank/scripted/candidates/sc12.js`, sha256 `00229197b326c008657d1df43fba4858c28dbee68c150fa826fe8601ac1aaa2f`, 17,408 bytes, commit `5192c6184e4a1d4bd3b29ccb2a35daf02c3d4ced`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. A key-by-key compare of the `P` objects differs only in `speech` and `earlyNoTrade`.

1. Header names sc12 and records the sc1 base hash.
2. `P.speech` is `"sc12"`.
3. `P.earlyNoTrade` is 36.
4. Every other `P` value is the sc1 value, including `holdR` 6, `approachR` 0, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lineStep` 1, `lowRetreatHp` 0, `coverWait` 1, and `hitFloor` 0.581.

The gate that reads the parameter is the sc1 gate:

```javascript
  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;
  const targets = rivals.filter(r => dist(me.cell, r.cell) <= P.fireRange
    && !(P.skipGuarded && guarded(r)) && !(P.skipShielded && shielded(r)));
  if (!noTrade && shootIfLined(me, game, targets)) return;
```

With `earlyNoTrade` at 36, an unshielded call at tick 22 through 36 does not call `shootIfLined`. A call with the shield effect up still can, because `noTrade` requires `!shieldUp`. Dodge, bomb escape, the casts, the retreat block (`lowRetreatHp` 0), the star block (`starSteps` 27, `starRace` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc12.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 131 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The early-window counts are a soft measure. They are not a pass bar. Unshielded means the shield effect is down, the same `shieldUp` flag the gate uses. The window is `game.tick > 21 && game.tick <= 36`. `early_window_returns` counts `shootIfLined` truthy returns on that call: aim and fire are already queued, the counter increments, then the same return runs. `early_window_suppressed` counts the same unshielded window when `noTrade` is true and a dry read of the lined-shot predicate would select a target. The dry read does not aim and does not fire. `early_window_mismatch` counts a disagreement between that dry read and the `shootIfLined` return. `SC_APPROACH_COUNT=0` loads the file bytes with no counter.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710` and on the sc6, sc7, sc8, sc9, sc10, and sc11 digs. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column from the sc2, sc4, sc5, sc6, sc7, sc8, sc9, sc10, and sc11 digs on this stream: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the counters read sc12 returns 0, suppressed 9, mismatch 0, and sc1 returns 6, suppressed 0, mismatch 0. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc12 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc12 is not higher than sc1.

Interesting signal, not a pass by itself: early-naked clearly down (for example ≤ 100/800), or sc12 mean place better than sc1.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc12 − sc1) > 0.
- Early-naked count of sc12 worse than sc1.
- Star median of sc12 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Mean place is slightly worse than sc1. Early naked is 117/800 versus 120/800, which is not worse and is not down to 100. Faults are 0. The star median is unchanged. Unshielded `shootIfLined` returns in tick (21, 36] are 88 on sc1 and 0 on sc12. The dry suppression count is 0 on sc1 and 103 on sc12. Mismatch is 0 on both sides.

| | sc12 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.45875 | 1.4575 |
| Early naked | 117/800 (0.14625) | 120/800 (0.15) |
| Mean stars | 5.73375 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.00375 | 4.03 |
| Mean deaths | 1.32625 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 21, mean stars 1.6666666666666667 | 20, mean stars 1.75 |
| Unshielded window returns, tick (21, 36] | 0 | 88 |
| Unshielded window suppressed | 103 | 0 |
| Window predicate mismatch | 0 | 0 |

Place delta (sc12 − sc1) is **0.00125**, SE 0.011416275409305152, upper bound **+0.020029773048306977**. By table kind: ctrl 0.025 (60 seeds, SE 0.025696512106962627), field −0.0036231884057971015 (69, SE 0.019649497990820306), tier −0.014084507042253521 (71, SE 0.01408450704225352). The sum of the 200 seed-mean deltas is 0.25, and 0.25 / 200 is 0.00125. The sum of the 800 match place differences is 1.0.

728 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 72 matches differ on at least one of those fields. Place differs on 39 matches. 22 seeds have a nonzero seed-mean delta. The largest seed means are seed 97 at +1.0 and seed 161 at −1.0.

Early-naked flags: 109 matches are early on both sides, 8 are early only on sc12, and 11 are early only on sc1. 117 = 109 + 8 and 120 = 109 + 11. The net drop is 3.

The 86 matches in which sc1 records at least one unshielded window return are the same 86 matches in which sc12 records at least one suppression. sc1's return count on those matches is 88. sc12's suppression count is 103. The counts differ because a silenced shot changes the later calls, so the later window events are not the same calls. sc12's return count is 0. sc1's suppression count is 0. Mismatch is 0 on both sides, so on every unshielded window call where `shootIfLined` actually ran, the dry predicate agreed with the return. Approach fires are 0 on both sides because `approachR` is 0. Long-star takes are 0 on both sides because `starSteps` stays 27.

Recomputing place, stars, median, kills, early-naked, errors, fallbacks, the window counts, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.020029773048306977. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 117/800 versus 120/800. |
| Interesting: early-naked clearly down (≤ 100/800) | No. 117/800. The drop from sc1 is 3. |
| Interesting: mean place better | No. 1.45875 versus 1.4575. Seed delta +0.00125. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 117 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

Rows: `docs/tank/traces/sc12_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 36 was locked before the run. The file was not edited after commit `5192c6184e4a1d4bd3b29ccb2a35daf02c3d4ced`. This result does not open another `earlyNoTrade` value, a per-call gate, a hold change, an approach change, or a star-cap change. It does not reopen sc6, sc7, sc8, sc9, sc10, or sc11.
- `P.earlyNoTrade` is the only behaviour change. The gate line is the sc1 line. Shield-up fire inside tick (21, 36] stays legal. The unshielded return count on sc12 is 0, which is that gate.
- The window counts are decision accounting. They are not a place result. sc1 returns 88 and suppresses 0. sc12 returns 0 and suppresses 103. Mismatch is 0. The 2-seed prefix matched the uncounted file on all 16 outcome rows.
- Mean stars are 5.73375 versus 5.7475 (stored difference −0.013749999999999929). Mean kills are 4.00375 versus 4.03 (stored difference −0.026250000000000107). Mean deaths are 1.32625 versus 1.31875 (stored difference 0.00749999999999984). Lives are 1.67375 versus 1.68125 (stored difference −0.00749999999999984). Score is 26.82625 versus 26.9475 (stored difference −0.12124999999999986). Stars at first death are 1.6974921630094044 on n=638 versus 1.6823899371069182 on n=636. Place-4 mean stars are 1.6666666666666667 on n=21 versus 1.75 on n=20. None of those columns is the fail. The fail is the place upper bound.
- Twenty-two seeds move. The place-point sum is +1.0 across 800 matches. The SE of the seed means is 0.011416275409305152, so the upper bound is +0.020029773048306977. That bound is the fail. It is not a cue to retune the window.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Early-naked 117 versus 120 is three matches. It clears "not worse". It does not clear a clear drop, and the example bar of ≤ 100/800 stays unmet.
