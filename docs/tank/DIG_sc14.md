# Tank dig sc14 — banked fire tighten (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, and #118–#122 were not merged.

`tank/scripted/candidates/sc14.js` is the live sc1 bytes plus `P.speech` and the banked floor. `P.speech` is `"sc14"`. Every other `P` value is the sc1 value, including `hitFloor` 0.581, `earlyNoTrade` 21, `holdR` 6, `approachR` 0, and `starRace` 0. Per call, immediately before `shootIfLined`, `hitFloorEff` is 0.72 when `me.stars >= 2` and `me.hp >= 2`, and `P.hitFloor` otherwise. `shootIfLined` uses `hitFloorEff` for the floor test only. `fireRange`, `fireCdMax`, `skipGuarded`, `skipShielded`, and the fire call stay in the sc1 order. There is no `holdEff` and no `starStepsEff`. The cast gates, `lineStep`, `coverWait`, and `lowRetreatHp` stay the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), or the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)). It does not reopen any banked floor below 0.581.

## Why

sc1 refuses a lined shot when its hit chance is below `0.581` times the ammo floor. A seat that already holds two stars and two hit points still uses that same floor. The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), and the banked floor loosen to 0.40 (sc13, place upper bound `+0.024529650523902276`, early naked 120/800 versus 120/800) already failed their own offline bars. This file tightens only the floor coefficient, and only on a banked call, and leaves every other byte alone. It is the opposite of the sc13 loosen.

## Hypothesis

A seat places better, or at least not worse, if a call with `me.stars >= 2` and `me.hp >= 2` fires only down to `0.72` times the ammo floor, while every other call keeps `P.hitFloor` 0.581. The place upper bound of (sc14 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `earlyNoTrade` at 21, `holdR` at 6, `approachR` at 0, `starRace` at 0, and `starSteps` at 27, and it should leave the cast gates, `lineStep`, `coverWait`, and `lowRetreatHp` on the sc1 bytes. A better mean place, or a better mean place by at least 0.05 among matches that end with at least 2 stars, or kills not down while the place upper bound is ≤ 0, would be interesting. None of those is required to pass.

## Exact delta

`tank/scripted/candidates/sc14.js`, sha256 `ed0b4c57a369cbc1aeddb70dba9d150e252cc00f7e8b1f2bfa353d8aafc0c38c`, 18,017 bytes, commit `174dcdb82556292ab4d2f1ac49df83f8f3004136`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment, `P.speech`, one `let` closed over by `shootIfLined`, the floor line, and the per-call assignment. A key-by-key compare of the `P` objects differs only in `speech`.

1. Header names sc14 and records the sc1 base hash.
2. `P.speech` is `"sc14"`.
3. `let hitFloorEff = P.hitFloor` sits immediately above `shootIfLined`.
4. The floor line is `hitFloorEff > 0 ? hitFloorEff * FIRE_FLOOR[ammo] : 0`.
5. Immediately before the existing fire call, `hitFloorEff = (me.stars >= 2 && me.hp >= 2) ? 0.72 : P.hitFloor`.
6. Every other `P` value is the sc1 value, including `hitFloor` 0.581, `earlyNoTrade` 21, `holdR` 6, `approachR` 0, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lineStep` 1, `lowRetreatHp` 0, and `coverWait` 1.

The fire block, with the assignment in place:

```javascript
  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;
  const targets = rivals.filter(r => dist(me.cell, r.cell) <= P.fireRange
    && !(P.skipGuarded && guarded(r)) && !(P.skipShielded && shielded(r)));
  // Banked fire tighten. Locked before the paired run. P.hitFloor stays 0.581.
  // hitFloorEff is 0.72 only when stars and hp are both at least 2. Otherwise the floor test is the sc1 test.
  hitFloorEff = (me.stars >= 2 && me.hp >= 2) ? 0.72 : P.hitFloor;
  if (!noTrade && shootIfLined(me, game, targets)) return;
```

`shootIfLined` still returns before any later block. Its gate and floor are:

```javascript
let hitFloorEff = P.hitFloor;
function shootIfLined(me, game, rivals) {
  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return false;
  const floor = hitFloorEff > 0 ? hitFloorEff * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;
```

`fireRange` stays 8.353. `fireCdMax` stays 2. `skipGuarded` stays 0. `skipShielded` stays 0. Dodge, bomb escape, the casts, the retreat block (`lowRetreatHp` 0), the star block (`starSteps` 27, `starRace` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc14.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 132.498 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The banked-return count is a soft measure. It is not a pass bar. `banked_shoot_returns` counts every `shootIfLined` truthy return on a call with `me.stars >= 2` and `me.hp >= 2`. Aim and fire are already queued, the counter increments, then the same return runs. The counter lives in the bridge instrumenter. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. A tighter floor on a frozen state should refuse some shots sc1 would take. Along each side's own trajectory the count can still rise.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the counter read sc14 154 and sc1 155. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc14 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc14 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or among matches that end with at least 2 stars the mean place better by at least 0.05, or kills not down while the place upper bound is ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc14 − sc1) > 0.
- Early-naked count of sc14 worse than sc1.
- Star median of sc14 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Mean place is worse than sc1. Early naked is 120/800 on both sides, the same 120 matches. Faults are 0. The star median is unchanged. Banked `shootIfLined` returns are 16,910 on sc14 and 16,850 on sc1, across 738 matches on each side. That paired-path count is higher, by 60. On identical sc1 observations the tighter floor refuses shots and adds none: see the same-observation check below. Kills are not down, and the place upper bound is above 0, so the interesting kills clause does not hold. The end-stars ≥ 2 place mean is not better by 0.05.

| | sc14 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.46625 | 1.4575 |
| Early naked | 120/800 (0.15) | 120/800 (0.15) |
| Mean stars | 5.80875 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.035 | 4.03 |
| Mean deaths | 1.315 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 21, mean stars 1.9047619047619047 | 20, mean stars 1.75 |
| Banked shootIfLined returns | 16910 | 16850 |

Place delta (sc14 − sc1) is **0.00875**, SE 0.008193923934674777, upper bound **+0.02222900487254001**. By table kind: ctrl 0.03333333333333333 (60 seeds, SE 0.017290581784767795), field −0.007246376811594203 (69, SE 0.017858356281768305), tier 0.0035211267605633804 (71, SE 0.0035211267605633804). The sum of the 200 seed-mean deltas is 1.75, and 1.75 / 200 is 0.00875. The sum of the 800 match place differences is 7.0.

711 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 89 matches differ on at least one of those fields. Place differs on 22 matches. 20 seeds have a nonzero seed-mean delta. The extreme seed means are seed 44 at +0.5 and seed 38 at −0.75.

Early-naked flags: 120 matches are early on both sides, 0 are early only on sc14, and 0 are early only on sc1. 120 = 120 + 0 and 120 = 120 + 0.

End stars ≥ 2 selects the same 746 matches on both sides. The other 54 matches end below 2 stars on both sides. On those 746, the place sums are 1057 and 1050. Mean place is 1057/746 = 1.4168900804289544 versus 1050/746 = 1.4075067024128687. The difference is 7/746 = 0.00938337801608579. That is worse for sc14, and it is short of a 0.05 improvement.

Recomputing place, stars, median, kills, early-naked, errors, fallbacks, the banked-return count, the end-stars subset, and the seed-level upper bound from `paired.json` matches the summary.

Same-observation check, not a pass bar. The first 20 seeds of this stream, four rotations, were played as sc1 and those observations were replayed through the raw `sc14.js` and `sc1.js` bytes (`SC_APPROACH_COUNT=0`). 27,238 calls. 12,705 calls are banked (`stars >= 2` and `hp >= 2`) and 14,533 are not. On the banked calls, sc1 fires and sc14 does not on 9 calls, sc14 fires and sc1 does not on 0 calls, and both fire on 1,569 calls. Banked command lists differ on 11 calls. Those 11 are the 9 sc1-only fires plus 2 calls that still fire on both sides. Unbanked command lists differ on 0 calls. Errors are 0. On a frozen state the 0.72 floor refuses lined shots and does not add them. The paired-path count of 16,910 versus 16,850 is the two trajectories, not that frozen-state count.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.02222900487254001. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 120/800 versus 120/800, the same matches. |
| Interesting: mean place better | No. 1.46625 versus 1.4575. Seed delta +0.00875. |
| Interesting: end stars ≥ 2, place mean better by ≥ 0.05 | No. Delta on the 746 matches is +0.00938337801608579. |
| Interesting: kills not down while place upper bound ≤ 0 | No. Kills 4.035 versus 4.03 are not down. The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 120 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0. Early naked is not worse, the star median is unchanged, and there were no harness errors. Live sc1 stays the control. No TEST tip. Rows: `docs/tank/traces/sc14_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 0.72 was locked before the run. The file was not edited after commit `174dcdb82556292ab4d2f1ac49df83f8f3004136`. This result does not open another floor, a hold change, an approach change, an `earlyNoTrade` change, or a star-cap change. It does not reopen sc6, sc7, sc8, sc9, sc10, sc11, sc12, or sc13. It does not reopen a banked floor of 0.40 or any banked floor below 0.581.
- `hitFloorEff` is the only behaviour change. `P.hitFloor` stays 0.581. A call with stars below 2 or hp below 2 uses that 0.581 floor. The fire order relative to dodge, cast, retreat, stars, and the center hold is the sc1 order.
- The banked-return count is decision accounting along each side's own path. It is not a place result. sc14 records 16,910 such returns and sc1 records 16,850. The frozen-state replay refuses 9 sc1 shots and adds 0. The 2-seed prefix matched the uncounted file on all 16 outcome rows. The full-stream sc1 column matches the published house column, so the counters did not move the measured outcomes.
- Mean stars are 5.80875 versus 5.7475 (stored difference +0.06125000000000025). Mean kills are 4.035 versus 4.03 (stored difference +0.004999999999999893). Mean deaths are 1.315 versus 1.31875 (stored difference −0.003750000000000142). Lives are 1.685 versus 1.68125 (stored difference +0.003750000000000142). Score is 27.0925 versus 26.9475 (stored difference +0.14499999999999957). Stars at first death are 1.7205651491365777 on n=637 versus 1.6823899371069182 on n=636. Place-4 mean stars are 1.9047619047619047 on n=21 versus 1.75 on n=20. None of those columns is the fail. The fail is the place upper bound.
- Twenty seeds move. The place-point sum is +7.0 across 800 matches. The SE of the seed means is 0.008193923934674777, so the upper bound is +0.02222900487254001. That bound is the fail. It is not a cue to retune 0.72.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Early-naked 120 versus 120 clears "not worse". It is a tie on the same matches. It is not a place win.
