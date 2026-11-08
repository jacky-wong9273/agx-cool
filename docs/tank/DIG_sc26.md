# Tank dig sc26 — skip spawn-guarded fire (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). This agent did not merge parked PRs #125, #130, #131, #133, #134, #136, #139–#159, or #118–#122. The branch starts from `main` `9a14520911c29c510b535f9f65701d922523d68c` (the 04:47 HKT keep, PR #156).

`tank/scripted/candidates/sc26.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc26"`. `P.skipGuarded` is 1. Every other `P` value is the sc1 value, including `skipShielded` 0, `skillOnThreat` 1, `skillRivalD` 9.421, `skillHp` 1, `skillLineR` 2, `threatLook` 14, `threatR` 0.449, `dodge` 1, `dodgeShielded` 1, `fireRange` 8.353, `holdR` 6, `stride` 1, `hitFloor` 0.581, `earlyNoTrade` 21, `coverWait` 1, `lowRetreatHp` 0, `approachR` 0, and `starRace` 0. The existing targets filter is unchanged. With the flag on, a spawn-guarded rival is left out of the list passed to `shootIfLined`. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)), the sc23 shell look-ahead of 22 (parked [PR #157](https://github.com/jacky-wong9273/agx-cool/pull/157)), the sc24 hurt-cast rival distance of 5 (parked [PR #158](https://github.com/jacky-wong9273/agx-cool/pull/158)), or the sc25 threat-cast off (parked [PR #159](https://github.com/jacky-wong9273/agx-cool/pull/159)). Those families stay stopped. This file is a new family: the spawn-guard fire filter is on.

## Why

sc1's `skipGuarded` is 0, so a rival inside `fireRange` 8.353 stays in the fire list while `effects.spawn_guard` is up. `shootIfLined` then spends a shell on the nearest lined rival that clears `hitFloor` 0.581, and a spawn guard is a legal choice. In the frozen engine, `hurt` returns when `spawn_guard > 0` and does not reduce that hull's hp or shield hp. The filter `!(P.skipGuarded && guarded(r))` is already in the sc1 bytes and is off. This file turns that existing filter on and leaves every other byte after `// @@P_END` alone. It is a new family. It is the target filter, separate from `skipShielded`, from `skillOnThreat`, and from the cast path.

The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), the double-step stride (sc21), the shorter fire range (sc22), the longer shell look (sc23), the tighter hurt-cast rival gate (sc24), and threat-cast off (sc25) already failed their own offline bars.

Those files changed a different gate. This file does not. It changes the flag the existing spawn-guard clause reads. `P.skipGuarded` is 1. `skipShielded` stays 0. `skillOnThreat` stays 1. The line, the fire helper, and the fire order stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if `skipGuarded` is 1 and the existing filter leaves a spawn-guarded rival out of `shootIfLined`. The place upper bound of (sc26 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `skipShielded` at 0, `skillOnThreat` at 1, `skillRivalD` at 9.421, `skillHp` at 1, `skillLineR` at 2, `threatLook` at 14, `threatR` at 0.449, `dodge` at 1, `dodgeShielded` at 1, `fireRange` at 8.353, `holdR` at 6, `stride` at 1, `hitFloor` at 0.581, `earlyNoTrade` at 21, `coverWait` at 1, `lowRetreatHp` at 0, `approachR` at 0, and `starRace` at 0, and it should leave the targets filter on the sc1 bytes.

A better mean place, or guarded-target refusals that rise while the place upper bound is ≤ 0, would be interesting. Neither is required to pass. A count of `shootIfLined` decisions whose nearest lined rival is spawn-guarded is a soft measure. On sc1 `skipGuarded` is 0, so that nearest rival is fired. On sc26 `skipGuarded` is 1, so the filter refuses that rival. Deaths, kills, and the early-naked count are soft measures too.

## Exact delta

`tank/scripted/candidates/sc26.js`, sha256 `38d9bec53f074c8d5066a40a87f24e56478232b5623ce0eb3f1649a59f97e212`, 17,860 bytes, commit `c038c7b451e7bcdf87d8b8960f3d97870f208e0c`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `skipGuarded`.

1. Header names sc26 and records the sc1 base hash.
2. `P.speech` is `"sc26"`.
3. `P.skipGuarded` is 1.
4. Every other `P` value is the sc1 value, including `skipShielded` 0, `skillOnThreat` 1, `skillHp` 1, `skillRivalD` 9.421, `skillLineR` 2, `threatLook` 14, `threatR` 0.449, `dodge` 1, `dodgeShielded` 1, `oneCast` 1, `fireRange` 8.353, `fireCdMax` 2, `hitFloor` 0.581, `holdR` 6, `stride` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The filter that reads the parameter is the sc1 filter:

```javascript
function guarded(r) { return !!(r.effects && r.effects.spawn_guard); }
```

```javascript
  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;
  const targets = rivals.filter(r => dist(me.cell, r.cell) <= P.fireRange
    && !(P.skipGuarded && guarded(r)) && !(P.skipShielded && shielded(r)));
  if (!noTrade && shootIfLined(me, game, targets)) return;
```

`shootIfLined` still requires ammo at least `fireAmmoMin` 1 and `fireCd` at most 2, drops a lined shot under `hitFloor` × `FIRE_FLOOR[ammo]`, and fires at the nearest remaining rival. `skipShielded` stays 0, so a shield is not a second exclusion. `earlyNoTrade` stays 21, so an unshielded seat still holds fire through that tick. Dodge, bomb escape, the casts, the star block, the low-hp block (`lowRetreatHp` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc26.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 143.250499 seconds. The harness progress line reached 1600/1600 at 143s. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The spawn-guard count is a soft measure. The bridge classifies the decision the existing targets filter already made. The dry read walks rivals inside `fireRange`, drops `skipShielded`, requires a clear `shotDir` and a hit chance at or above the floor, and ignores `skipGuarded`. `guard_lined_best` increments when that nearest rival is spawn-guarded. `guard_lined_refused` increments on that same call when `skipGuarded` is on, so the filter leaves the rival out. `guard_lined_blank` increments when that refused call's `shootIfLined` return is false. `guard_lined_redirect` increments when the return fires at a rival that is not spawn-guarded. `guard_lined_fired` increments when the return's chosen rival is spawn-guarded, after aim and fire are already queued, then the same return runs. `guard_lined_skipped` counts the individual spawn-guarded rivals in that legal set when the flag excludes them. `guard_lined_mismatch` increments when the dry read disagrees with the return. `SC_GUARD_COUNT=0` skips the tally. `SC_APPROACH_COUNT=0` loads the file bytes with every JavaScript counter skipped. The counter does not queue a command. It is not a pass bar. On sc1, `skipGuarded` is 0, so a guarded nearest rival is inside the filter and refused, blank, and redirect stay 0. On sc26, `skipGuarded` is 1, so that rival is outside the filter and fired stays 0.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71, cover attempts 8688, cover steps 8671, lined-in-hold decisions 57222, center ticks 557469/663500, path steps per `goFor` 53019/53019, fire-band fired 1404 with refused 0 and mismatch 0, hurt-cast band fired 84, threat-cast fired 1297 with refused 0, shielded-line fired 11246 and best 11246. sc1's own ≥ 2 star slice is 746 matches at mean place 1.4075067024128687. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side, `--workers 2`) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the counters read sc26 refused 4 and fired 0; sc1 fired 4 and refused 0. Mismatch was 0 on both sides. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc26 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc26 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or guarded-target refusals up while the place upper bound is ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc26 − sc1) > 0.
- Early-naked count of sc26 worse than sc1.
- Star median of sc26 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 118/800 on sc26 and 120/800 on sc1, so that bar passes. Mean place is worse than sc1. Faults are 0. The star median is unchanged. The guarded-target refusals do rise, and the place upper bound is above 0, so the interesting clause does not hold.

| | sc26 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.48 | 1.4575 |
| Early naked | 118/800 (0.1475) | 120/800 (0.15) |
| Mean stars | 5.69875 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.005 | 4.03 |
| Mean deaths | 1.32125 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 22, mean stars 1.6363636363636365 | 20, mean stars 1.75 |
| Spawn-guarded lined targets skipped | 255 | 0 |
| Calls whose nearest lined rival is spawn-guarded | 243 | 228 |
| Those calls refused by `skipGuarded` | 243 | 0 |
| Of which `shootIfLined` returned false | 238 | 0 |
| Of which `shootIfLined` fired a different rival | 5 | 0 |
| Shots fired at a spawn-guarded rival | 0 | 228 |
| Dry-read mismatches | 0 | 0 |

Place delta (sc26 − sc1) is **+0.0225**, SE 0.011094330572606505, upper bound **+0.0407501737919377**. By table kind: ctrl +0.0125 (60 seeds, SE 0.02177261146875798), field +0.018115942028985508 (69, SE 0.017365087514276085), tier +0.035211267605633804 (71, SE 0.018961847912445436). The sum of the 200 seed-mean deltas is 4.5, and 4.5 / 200 is 0.0225. The sum of the 800 match place differences is 18.0. The place sums are 1184.0 and 1166.0.

682 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 118 matches differ on at least one of those fields. Place differs on 52 matches: 34 where sc26's place number is higher, and 18 where it is lower. The signed match counts are −2 on 3 matches, −1 on 15, +1 on 30, +2 on 3, and +3 on 1. The positive match deltas sum to +39 and the negative match deltas sum to −21, and +39 − 21 = +18, the match place sum. Stars differ on 95, deaths on 69, kills on 92, stars at first death on 53, and early naked on 4. 40 seeds have a nonzero seed-mean delta. 160 seed-means are 0. The other counts are +0.25 on 19 seeds, −0.25 on 11, +0.5 on 5, −0.5 on 3, and +0.75 on 2. The minimum seed-mean is −0.5 on seeds 0, 13, and 173. The maximum is +0.75 on seeds 33 and 192. Each of the 52 place-differing matches has at least one spawn-guard refusal on sc26 and at least one spawn-guard fire on sc1.

Early-naked flags: 117 matches are early on both sides, 1 is early only on sc26, and 3 are early only on sc1. 118 = 117 + 1 and 120 = 117 + 3. The sc26-only early match, as seed/rotation with sc26 `skillCd`, is 134/1 (7). The sc1-only early matches, as seed/rotation with sc1 `skillCd`, are 0/2 (61), 3/2 (85), and 13/2 (49).

Among the 737 paired matches whose end stars are ≥ 2 on both sides, sc26 mean place is 1.4206241519674356 and sc1 mean place is 1.4043419267299864. The paired delta is **+0.016282225237449117**. sc26 has 5 matches at ≥ 2 stars whose pair is below 2. sc1 has 9 such matches. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687. sc26's own ≥ 2 slice is 742 matches at mean place 1.4218328840970351. The interesting bar uses the place upper bound, and this slice is not that bar. The slice is also higher (worse) for sc26.

The 243 refusals and the 228 fires sit on the same 142 matches. Overlap is 142. Zero matches record only one side. 658 matches record neither. sc26's maximum on one match is 6. sc1's maximum is 5. The counts are each side's own decisions. After sc26 skips the guarded nearest rival, later decisions can enter the filter again, so 243 is not a paired copy of the 228 fires. Blank is 238 and redirect is 5, and 238 + 5 = 243. Mismatch is 0 on both sides, so the dry nearest-target read matches the shot sc1 took (best 228 equals fired 228) and matches the refusal sc26 recorded (best 243 equals refused 243, fired 0).

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the spawn-guard totals, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary. The recomputed upper bound equals the stored upper bound.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.0407501737919377. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 118/800 versus 120/800. |
| Interesting: mean place better | No. 1.48 versus 1.4575. Seed delta +0.0225. |
| Interesting: guarded-target refusals up, with place upper bound ≤ 0 | No. sc26 refused 243 and fired 0. sc1 fired 228 and refused 0. The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 118 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0. Early naked is two matches below sc1, the star median is unchanged, and there were no harness errors. The one kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc26_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 1 was locked before the run. The file was not edited after commit `c038c7b451e7bcdf87d8b8960f3d97870f208e0c`. This result does not open another `skipGuarded` value, a `skipShielded` change, a `skillOnThreat` change, a `threatLook` change, a `threatR` change, a `skillHp` change, a `skillRivalD` change, a `skillLineR` change, a `fireRange` change, a `hitFloor` change, a hold change, a stride change, an approach change, a star-race change, an `earlyNoTrade` change, a retreat change, or a cover change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, sc21, sc22, sc23, sc24, or sc25.
- `P.skipGuarded` is the only behaviour change. The filter stays `!(P.skipGuarded && guarded(r))` inside the existing targets list. `skipShielded` stays 0, so the shielded-line counters stay at the sc1 identity on sc1 (fired 11246, best 11246, skipped 0) and sc26 still fires shielded rivals (fired 11287, best 11287, skipped 0). Those 11287 fires are later decisions on the changed trajectories. They are not a `skipShielded` edit. `skillOnThreat` stays 1, so the threat-cast counters stay fired 1297, refused 0, swallowed 0 on both sides, matching the published sc1 column. `threatLook` stays 14 and `threatR` stays 0.449, so the threat-look counters stay 0. `skillHp` stays 1 and `skillRivalD` stays 9.421, so the hp-2 counters stay 0 and the hurt-cast band is fired 85 versus 84 with refused 0. The sc1 fire count of 84 matches the published house column. `skillLineR` stays 2, so the lined-cast mid counters stay 0. `fireRange` stays 8.353, so the fire-band refused count stays 0 on both sides (fired 1336 versus 1404, mismatch 0). The sc1 fired count of 1404 matches the published house column. `hitFloor` stays 0.581, so the banked-floor counters stay 0 on both sides. `approachR` stays 0, so the approach line does not fire (approach fires 0 on both sides). `stride` stays 1, so path steps per `goFor` stay 1 on both sides (53130/53130 versus 53019/53019). The sc1 issue count matches the published house column. `dodge` and `dodgeShielded` stay 1. Bomb escape, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The spawn-guard counter is decision accounting. It classifies the gate the existing filter already tested. The refusal tally does not aim and does not fire. The fire tally reads the object `shootIfLined` already returned. 243 decisions on sc26 had a spawn-guarded nearest legal lined rival and did not shoot that rival. 238 of those returns were false, and 5 fired a different rival. 228 decisions on sc1 had that nearest rival and did shoot it. Mismatch is 0 on both sides. The 142 matches are the same set on both sides. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed 4 refusals on sc26 and 4 fires on sc1. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.69875 versus 5.7475 (stored difference −0.04874999999999918). Mean kills are 4.005 versus 4.03 (stored difference −0.025000000000000355). Mean deaths are 1.32125 versus 1.31875 (stored difference +0.0024999999999999467). Death totals are 1057 versus 1055. Lives are 1.67875 versus 1.68125 (stored difference −0.0024999999999999467). Score is 26.77 versus 26.9475 (stored difference −0.177500000000002). Stars at first death are 1.6651017214397497 on n=639 versus 1.6823899371069182 on n=636 (stored difference −0.01728821566716854). Ammo at first death is 2.082942097026604 on n=639 versus 2.0770440251572326 on n=636 (stored difference +0.005898071869371524). Ammo at death is 2.089877010406812 on n=1057 versus 2.0995260663507107 on n=1055 (stored difference −0.009649055943898865). Place-4 mean stars are 1.6363636363636365 on n=22 versus 1.75 on n=20 (stored difference −0.11363636363636354). First-star mean tick is 206.19745222929936 on n=785 versus 209.3672172808132 on n=787 (stored difference −3.169765051513849). Early-naked `skillCd` mean is 51.720338983050844 on n=118 versus 52.30833333333333 on n=120 (stored difference −0.5879943502824858). sc26 spans 0 to 109. sc1 spans 0 to 109. One of the sc26 early-naked deaths has `skillCd` 0, and one of the sc1 early-naked deaths does. None of those columns is a separate kill. The kill is the place upper bound. The early-naked kill does not fire. The star-median kill does not fire. The error kill does not fire.
- Forty seeds move. The place-point sum is +18.0 across 800 matches. The SE of the seed means is 0.011094330572606505, so the upper bound is +0.0407501737919377. The point delta is +0.0225 and the bound is above 0. Early naked is two matches lower, 1 match early only on sc26 and 3 early only on sc1, and that bar passes. The filter refused 243 times on sc26 and fired 228 times on sc1. That is not a cue to turn the flag back off at another value, or to retune `skipShielded`.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc26 records 556614 ticks inside the disk and 662583 alive ticks (share 0.8400668293632647). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.0001275941484157883). Cover-seek attempts are 8767 on sc26 and 8688 on sc1. Steps are 8747 and 8671. Lined-in-hold decisions are 57354 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is +0.0125 on 60 seeds. Field is +0.018115942028985508 on 69 seeds and tier is +0.035211267605633804 on 71 seeds. Weighted by those seed counts, 60 × +0.0125 + 69 × +0.018115942028985508 + 71 × +0.035211267605633804 is +4.5, the sum of the 200 seed means. Divided by 200 that is the pooled point delta +0.0225. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is worse and the place upper bound is above 0, on a stream where the filter did refuse on sc26 and did fire on sc1. Early naked is two matches lower. That is the result. It does not open a next design.
