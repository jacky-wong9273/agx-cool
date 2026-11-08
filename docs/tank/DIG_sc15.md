# Tank dig sc15 — restore lowRetreatHp (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, and #118–#122 were not merged.

`tank/scripted/candidates/sc15.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc15"`. `P.lowRetreatHp` is 1. Every other `P` value is the sc1 value, including `retreatR` 3.284, `hitFloor` 0.581, `earlyNoTrade` 21, `holdR` 6, `approachR` 0, and `starRace` 0. The existing `lowRetreatHp` block is unchanged. With the flag on, a call at hp ≤ 1, shield down, skill cooling, and a nearest rival within `retreatR` takes a kit, otherwise steps to a safe off-center cell out of line of sight, otherwise aims or waits. There is no `holdEff` and no `starStepsEff`. The cast gates, `lineStep`, `coverWait`, and the fire call stay the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), or the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)).

## Why

sc1's `lowRetreatHp` is 0, so the v7 ring-exit already present in the file never runs. The 20:36 HKT window still records the early naked center death: 10 of 46 fresh matches, shield down, `skillCd` never 0, stars still 0, Chebyshev at most 4 from `[10, 10]` (`docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). Place 4 holds 4 of those 10. One more strict row, `19ee59de`, sits after the rate freeze. The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11, place upper bound `+0.0008062499999999999`, early naked tied at 120/800), the longer early silence (sc12, place upper bound `+0.020029773048306977`, early naked 117/800 versus 120/800), the banked floor loosen to 0.40 (sc13, place upper bound `+0.024529650523902276`, early naked 120/800 versus 120/800), and the banked floor tighten to 0.72 (sc14, place upper bound `+0.02222900487254001`, early naked 120/800 versus 120/800) already failed their own offline bars. This file turns on the existing ring-exit and leaves every other byte alone. It is a new family.

## Hypothesis

A seat places better, or at least not worse, if `lowRetreatHp` is 1 and the existing block runs as written. The place upper bound of (sc15 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `retreatR` at 3.284, `hitFloor` at 0.581, `earlyNoTrade` at 21, `holdR` at 6, `approachR` at 0, `starRace` at 0, and `starSteps` at 27, and it should leave the cast gates, `lineStep`, `coverWait`, and the fire order on the sc1 bytes. A better mean place, or an early-naked count clearly down, or deaths down while the place upper bound is ≤ 0, would be interesting. None of those is required to pass.

## Exact delta

`tank/scripted/candidates/sc15.js`, sha256 `eeafa657630789e78a8e9b49fc95b19596e7048499e981afc8b2192b0db71b7e`, 17,572 bytes, commit `21bdde0820b3e6ac33eda3c96e6e8dbf9b1854db`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the `P` objects differs only in `speech` and `lowRetreatHp`.

1. Header names sc15 and records the sc1 base hash.
2. `P.speech` is `"sc15"`.
3. `P.lowRetreatHp` is 1.
4. Every other `P` value is the sc1 value, including `retreatR` 3.284, `hitFloor` 0.581, `earlyNoTrade` 21, `holdR` 6, `approachR` 0, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lineStep` 1, and `coverWait` 1.

The block that reads the parameter is the sc1 block:

```javascript
  if (P.lowRetreatHp > 0 && me.hp <= P.lowRetreatHp && !shieldUp && me.skillCd > 0 && t && t.d <= P.retreatR) {
    if (takeKit(me, game, avoid)) return;
    const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];
    const safe = (x, y) => cheb([x, y], c) > 3 && !lined(game, rivals, x, y, 8);
    if (safe(me.cell[0], me.cell[1])) { aimOrWait(me, game, t); return; }
    if (goFor(me, game, avoid, safe, 300)) return;
  }
```

`t.d` is Euclidean distance to the nearest rival. `safe` is Chebyshev distance greater than 3 from the floored center and no line of sight from a rival within 8. A true `takeKit` returns on the kit path. A cell that is already safe aims or waits. Otherwise `goFor` steps toward a safe cell and returns on that path. If none of the three returns runs, the call falls through into the rest of the sc1 order. Dodge, bomb escape, the casts, the fire call (`hitFloor` 0.581, `earlyNoTrade` 21), the star block (`starSteps` 27, `starRace` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc15.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 132.133 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The path counts are a soft measure. They are not a pass bar. `low_retreat_entries` increments when the gate above is true, before any command in the block. `low_retreat_kit` increments after `takeKit` has queued its step, on that same return. `low_retreat_aim` increments after `aimOrWait` has queued aim or wait, on that same return. `low_retreat_flee` increments after `goFor` has queued the step to a safe cell, on that same return. `low_retreat_fall` increments when the gate is true and none of those three returns runs. It queues nothing. The counters live in the bridge instrumenter. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. sc1's flag is 0, so its counts stay 0 while the instrumenter is on.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the counters read sc15 entries 19, kit 8, aimOrWait 1, safe-flee 9, fallthrough 1, and sc1 entries 0. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc15 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc15 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or early-naked clearly down, or deaths down while the place upper bound is ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc15 − sc1) > 0.
- Early-naked count of sc15 worse than sc1.
- Star median of sc15 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 121/800 on sc15 and 120/800 on sc1. Mean place is worse than sc1. Faults are 0. The star median is unchanged. Mean deaths are lower, and the place upper bound is above 0, so the interesting deaths clause does not hold. Early naked is not down.

| | sc15 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.47625 | 1.4575 |
| Early naked | 121/800 (0.15125) | 120/800 (0.15) |
| Mean stars | 5.6075 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.02 | 4.03 |
| Mean deaths | 1.275 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 23, mean stars 1.434782608695652 | 20, mean stars 1.75 |
| Kit returns | 1403 | 0 |
| Safe-flee returns | 1715 | 0 |
| aimOrWait returns | 813 | 0 |
| Gate entries | 3934 | 0 |
| Fallthrough | 3 | 0 |

Place delta (sc15 − sc1) is **0.01875**, SE 0.024488325338606707, upper bound **+0.05903329518200803**. By table kind: ctrl 0.025 (60 seeds, SE 0.05752056866207982), field 0.007246376811594203 (69, SE 0.03263236802963081), tier 0.02464788732394366 (71, SE 0.037914353862481646). The sum of the 200 seed-mean deltas is 3.75, and 3.75 / 200 is 0.01875. The sum of the 800 match place differences is 15.0.

397 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 403 matches differ on at least one of those fields. Place differs on 169 matches. 113 seeds have a nonzero seed-mean delta. The extreme seed means are seed 30 at +1.0 and seed 23 at −1.0.

Early-naked flags: 98 matches are early on both sides, 23 are early only on sc15, and 22 are early only on sc1. 121 = 98 + 23 and 120 = 98 + 22.

The path identity on sc15 is 1403 + 1715 + 813 + 3 = 3934. sc1 is 0 + 0 + 0 + 0 = 0. 667 of the 800 sc15 matches enter the gate at least once. 0 of the 800 sc1 matches do.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the path counts, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.05903329518200803. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 121/800 versus 120/800. |
| Interesting: mean place better | No. 1.47625 versus 1.4575. Seed delta +0.01875. |
| Interesting: early-naked clearly down | No. 121 versus 120. |
| Interesting: deaths down while place upper bound ≤ 0 | No. Deaths 1.275 versus 1.31875 are down. The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 121 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and early naked is worse than sc1. The star median is unchanged, and there were no harness errors. Live sc1 stays the control. No TEST tip. Rows: `docs/tank/traces/sc15_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 1 was locked before the run. The file was not edited after commit `21bdde0820b3e6ac33eda3c96e6e8dbf9b1854db`. This result does not open another retreat radius, a hold change, an approach change, an `earlyNoTrade` change, a floor change, or a star-cap change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, or sc14.
- `P.lowRetreatHp` is the only behaviour change. `retreatR` stays 3.284. A call with hp above 1, a shield that is up, `skillCd` at 0, or no rival within 3.284 does not enter the block. The order relative to dodge, cast, fire, stars, and the center hold is the sc1 order.
- The path counts are decision accounting along each side's own path. They are not a place result. sc15 records 3934 entries, 1403 kit returns, 1715 safe-flee returns, 813 aimOrWait returns, and 3 fallthroughs. sc1 records 0 because the flag is off. The 2-seed prefix matched the uncounted file on all 16 outcome rows. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.6075 versus 5.7475 (stored difference −0.13999999999999968). Mean kills are 4.02 versus 4.03 (stored difference −0.010000000000000675). Mean deaths are 1.275 versus 1.31875 (stored difference −0.04375000000000018). Lives are 1.725 versus 1.68125 (stored difference +0.04375000000000018). Score is 26.725 versus 26.9475 (stored difference −0.22250000000000014). Stars at first death are 1.6394230769230769 on n=624 versus 1.6823899371069182 on n=636. Place-4 mean stars are 1.434782608695652 on n=23 versus 1.75 on n=20. None of those columns is the fail. The fails are the place upper bound and the early-naked count.
- One hundred thirteen seeds move. The place-point sum is +15.0 across 800 matches. The SE of the seed means is 0.024488325338606707, so the upper bound is +0.05903329518200803. That bound is a fail. Early naked is the other fail: 23 matches are early only on sc15 and 22 are early only on sc1. It is not a cue to retune `retreatR`.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Early-naked 121 versus 120 is worse. It is not a tie. It is not a place win.
