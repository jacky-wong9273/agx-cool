# Tank dig sc25 — threat-cast off (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). This agent did not merge parked PRs #125, #130, #131, #133, #134, #136, #139–#158, or #118–#122. The branch starts from `main` `9a14520911c29c510b535f9f65701d922523d68c` (the 04:47 HKT keep, PR #156).

`tank/scripted/candidates/sc25.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc25"`. `P.skillOnThreat` is 0. Every other `P` value is the sc1 value, including `dodge` 1, `dodgeShielded` 1, `threatLook` 14, `threatR` 0.449, `skillHp` 1, `skillRivalD` 9.421, `skillLineR` 2, `oneCast` 1, `fireRange` 8.353, `holdR` 6, `stride` 1, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `coverWait` 1, `lowRetreatHp` 0, `approachR` 0, and `starRace` 0. The threat cast is the sc1 line `if (P.skillOnThreat && threat && me.skillCd === 0) castSkill()`. With `skillOnThreat` at 0 that line does not call `castSkill()`. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)), the sc23 shell look-ahead of 22 (parked [PR #157](https://github.com/jacky-wong9273/agx-cool/pull/157)), or the sc24 hurt-cast rival distance of 5 (parked [PR #158](https://github.com/jacky-wong9273/agx-cool/pull/158)). Those families stay stopped. This file is a new family: the threat cast is off.

## Why

sc1 calls `castSkill()` on an incoming shell when `skillOnThreat` is 1 and `skillCd === 0`. That is the first cast in `onIdle`, before the hurt-cast (`skillHp` 1, rival within `skillRivalD` 9.421) and the lined-cast (`skillLineR` 2). `oneCast` is 1, so a threat cast spends the only `useSkill()` on that call and starts `skillCd`. Live early-naked center deaths are still on the board with the shield down and `skillCd` still counting (04:47 HKT: 23/91 strict early naked, `skillCd` from 7 to 103; `docs/tank/REPORT.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), the double-step stride (sc21), the shorter fire range (sc22), the longer shell look (sc23), and the tighter hurt-cast rival gate (sc24) already failed their own offline bars.

Those files changed a different gate. This file does not. It changes the flag the existing threat line reads. `P.skillOnThreat` is 0. `threatLook` stays 14. `threatR` stays 0.449. `skillHp` stays 1. `skillRivalD` stays 9.421. `skillLineR` stays 2. `oneCast` stays 1. The line, the cast helper, and the fire order stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if that line refuses the cast whenever an incoming shell is present and `skillCd === 0`. The place upper bound of (sc25 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `dodge` at 1, `dodgeShielded` at 1, `threatLook` at 14, `threatR` at 0.449, `skillHp` at 1, `skillRivalD` at 9.421, `skillLineR` at 2, `oneCast` at 1, `fireRange` at 8.353, `holdR` at 6, `stride` at 1, `hitFloor` at 0.581, `skipShielded` at 0, `earlyNoTrade` at 21, `coverWait` at 1, `lowRetreatHp` at 0, `approachR` at 0, and `starRace` at 0, and it should leave the threat line on the sc1 bytes.

A better mean place, or an early-naked count that is clearly down, or threat-path casts that sc25 refuses while sc1 fires them and the place upper bound is ≤ 0, would be interesting. None of those is required to pass. A count of decisions that reach the existing threat line is a soft measure. On sc1 `skillOnThreat` is 1, so the line calls `castSkill()`. On sc25 `skillOnThreat` is 0, so the line does not call `castSkill()`. Deaths and `skillCd` on the early-naked snapshot are soft measures too.

## Exact delta

`tank/scripted/candidates/sc25.js`, sha256 `28c0a1387ed808e3338a5254e3b8f89c61f9b55eabc36ec040f8e4bdae353a22`, 17,404 bytes, commit `174e2983a760d23fdf4fa3fc6517acf6a5bfbefd`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `skillOnThreat`.

1. Header names sc25 and records the sc1 base hash.
2. `P.speech` is `"sc25"`.
3. `P.skillOnThreat` is 0.
4. Every other `P` value is the sc1 value, including `threatLook` 14, `threatR` 0.449, `skillHp` 1, `skillRivalD` 9.421, `oneCast` 1, `dodge` 1, `dodgeShielded` 1, `fireRange` 8.353, `fireCdMax` 2, `hitFloor` 0.581, `skipShielded` 0, `holdR` 6, `stride` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `skillLineR` 2, `lineStep` 1, and `retreatR` 3.284.

The line that reads the parameter is the sc1 line. `threat` is `incoming(me, game)`:

```javascript
  const threat = incoming(me, game);
  if (P.skillOnThreat && threat && me.skillCd === 0) castSkill();
```

`incoming` still scans `P.threatLook` half-steps at radius `P.threatR`. Both stay at the sc1 values, 14 and 0.449. With `skillOnThreat` at 0 the conjunction is false, so `castSkill()` is not called from this line. There is no second cast path. Dodge, the hurt-cast, and the lined-cast stay the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc25.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 144.701019 seconds. The harness progress line reached 1600/1600 at 145s. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The threat-cast count is a soft measure. The bridge classifies the decision the existing threat line already reached. `skillThreatFired` increments when `skillOnThreat` is truthy, `threat` is set, `skillCd === 0`, and `useSkill()` will run (`!(oneCast && cast)`, read before `castSkill` mutates `cast`). `skillThreatSwallowed` increments on that same gate when `oneCast` already consumed the cast. The replacement then calls the same `castSkill()`. `skillThreatRefused` increments when `threat` is set and `skillCd === 0` and `skillOnThreat` is 0, and does not call `castSkill()`. `SC_THREATLOOK_COUNT=0` skips the replacement. `SC_APPROACH_COUNT=0` loads the file bytes with every JavaScript counter skipped. The counter does not queue a command. It is not a pass bar. On sc1, `skillOnThreat` is 1, so a true threat with `skillCd` 0 is inside the gate and refused stays 0. On sc25, `skillOnThreat` is 0, so that prefix is outside the gate and fired and swallowed stay 0.

`skillCd` at the early-naked death is also a soft measure. It is `me.skillCd` on the last decision before `deaths` increases. The mean, min, and max below are that value on early-naked matches. The read does not change a command.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

A 2-seed prefix on the same stream, workers 1, compared `SC_APPROACH_COUNT=0` with the counters on. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, stars at first death, ammo at first death, and `skillCd` at first death. On that prefix sc25 refused 29, fired 0, and swallowed 0. sc1 fired 15, refused 0, and swallowed 0.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2` is the `33e31710` blob (git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, 32 maps). Both sides of a pair share the match seed, so they share the map. The sc1 column matches the published house column from the earlier paired digs: place 1.4575, early naked 120/800, errors 0, fallbacks 0, star median 5, mean stars 5.7475, mean kills 4.03, mean deaths 1.31875, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, ammo at first death 2.0770440251572326 on n=636, ammo at death 2.0995260663507107 on n=1055, stars at first death 1.6823899371069182 on n=636, first-star mean tick 209.3672172808132 on n=787, early-naked `skillCd` mean 52.30833333333333 (min 0, max 109, n=120), fire-band fired 1404 with refused 0 and mismatch 0, hurt-cast band fired 84 with refused 0, threat-look seen 0, skill-line mid 0, hp-2 gates 0, approach fires 0, banked-floor loosen 0, cover attempts 8688, cover steps 8671, lined-in-hold decisions 57222, center ticks 557469/663500 (share 0.8401944235116805), and path steps per `goFor` 53019/53019. Kinds are ctrl 60, field 69, and tier 71.

## Result

| | sc25 | sc1 |
| --- | --- | --- |
| Mean place | 1.51125 | 1.4575 |
| Mean stars | 5.56125 | 5.7475 |
| Star median | 5 | 5 |
| Mean kills | 3.915 | 4.03 |
| Mean deaths | 1.38375 | 1.31875 |
| Mean lives | 1.61625 | 1.68125 |
| Mean score | 26.1 | 26.9475 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Early naked | 126/800 | 120/800 |
| Place-4 matches | 28, mean stars 1.6785714285714286 | 20, mean stars 1.75 |
| Ammo at first death | 2.1192660550458715 (n=654) | 2.0770440251572326 (n=636) |
| Ammo at death | 2.120144534778681 (n=1107) | 2.0995260663507107 (n=1055) |
| Threat-cast, existing skillOnThreat line | 0 fired, 1814 refused, 0 swallowed | 1297 fired, 0 refused, 0 swallowed |
| skillCd on early naked | mean 50.34126984126984, min 0, max 106 (n=126, 7 at 0) | mean 52.30833333333333, min 0, max 109 (n=120, 1 at 0) |

Place delta (sc25 − sc1) is **+0.05375**, SE 0.025490015534710822, upper bound **+0.0956810755545993**. By table kind: ctrl +0.05416666666666667 (60 seeds, SE 0.05416666666666667), field −0.014492753623188406 (69, SE 0.03892882450470552), tier +0.11971830985915492 (71, SE 0.03944380503671117). The sum of the 200 seed-mean deltas is +10.75. The sum of the 800 match place differences is +43.0. The place sums are 1209.0 and 1166.0.

302 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 498 matches differ on at least one of those fields. Place differs on 201 matches: 111 where sc25's place number is higher, and 90 where it is lower. The signed match counts are −3 on 5 matches, −2 on 9, −1 on 76, +1 on 80, +2 on 21, and +3 on 10. The positive match deltas sum to +152 and the negative match deltas sum to −109, and +152 − 109 = +43, the match place sum. Stars differ on 435, deaths on 284, kills on 338, stars at first death on 176, and early naked on 26. 129 seeds have a nonzero seed-mean delta. 71 seed-means are 0. The other counts are +0.25 on 52 seeds, −0.25 on 31, +0.5 on 13, −0.5 on 12, +0.75 on 11, −0.75 on 4, +1.0 on 3, −1.0 on 2, and −1.25 on 1. The minimum seed-mean is −1.25 on seed 61. The maximum is +1.0 on seeds 114, 151, and 165. Each of the 201 place-differing matches has at least one threat-cast refusal on sc25 and at least one threat-cast fire on sc1.

Early-naked flags: 110 matches are early on both sides, 16 are early only on sc25, and 10 are early only on sc1. 126 = 110 + 16 and 120 = 110 + 10. The sc25-only early matches, as seed/rotation with sc25 `skillCd`, are 0/3 (16), 3/3 (86), 10/3 (70), 11/2 (72), 27/3 (0), 33/2 (6), 40/2 (42), 51/1 (15), 101/1 (22), 141/0 (68), 163/2 (64), 166/0 (55), 184/3 (86), 185/3 (88), 194/3 (54), and 196/2 (73). The sc1-only early matches, as seed/rotation with sc1 `skillCd`, are 6/2 (39), 10/1 (83), 16/3 (33), 32/2 (75), 39/2 (60), 81/3 (77), 104/2 (109), 136/0 (79), 152/3 (41), and 183/1 (42).

Among the 728 paired matches whose end stars are ≥ 2 on both sides, sc25 mean place is 1.4395604395604396 and sc1 mean place is 1.4065934065934067. The paired delta is **+0.03296703296703285**. sc25 has 22 matches at ≥ 2 stars whose pair is below 2. sc1 has 18 such matches. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687. sc25's own ≥ 2 slice is 750 matches at mean place 1.4506666666666668. The interesting bar uses the place upper bound, and this slice is not that bar. The slice is also higher (worse) for sc25.

The 1814 refusals and the 1297 fires sit on the same 648 matches. Overlap is 648. sc25's maximum on one match is 12. sc1's maximum is 6. The counts are each side's own decisions. After sc25 skips the cast, later decisions can enter the gate again, so 1814 is not a paired copy of the 1297 fires. Swallowed is 0 on both sides, so every sc1 threat gate that was true called `useSkill()`, and sc25 never called `castSkill()` from that line.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the threat-cast totals, the `skillCd` early-naked mean, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary. The recomputed upper bound equals the stored upper bound.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.0956810755545993. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 126/800 versus 120/800. |
| Interesting: mean place better | No. 1.51125 versus 1.4575. Seed delta +0.05375. |
| Interesting: early-naked clearly down | No. 126 versus 120, six matches higher. |
| Interesting: threat-path casts 0, with place upper bound ≤ 0 | No. sc25 fired 0 and refused 1814. sc1 fired 1297. The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 126 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and early naked is six matches above sc1. Either kill is enough. The star median is unchanged, and there were no harness errors. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc25_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 0 was locked before the run. The file was not edited after commit `174e2983a760d23fdf4fa3fc6517acf6a5bfbefd`. This result does not open another `skillOnThreat` value, a `threatLook` change, a `threatR` change, a `skillHp` change, a `skillRivalD` change, a `skillLineR` change, a `oneCast` change, a dodge change, a `fireRange` change, a `hitFloor` change, a hold change, a stride change, an approach change, a star-race change, an `earlyNoTrade` change, a retreat change, a cover change, or a skip-flag change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, sc21, sc22, sc23, or sc24.
- `P.skillOnThreat` is the only behaviour change. The line stays `if (P.skillOnThreat && threat && me.skillCd === 0) castSkill()`. `threatLook` stays 14 and `threatR` stays 0.449, so `incoming` is the sc1 scan and the threat-look counters stay 0 (seen 0/0, casts 0/0, dodges 0/0). `oneCast` stays 1 and still allows one `useSkill()` per call. `skillHp` stays 1 and `skillRivalD` stays 9.421, so the hp-2 counters stay 0. `skillLineR` stays 2, so the lined-cast mid counters stay 0. `fireRange` stays 8.353, so the fire-band refused count stays 0 on both sides (fired 1474 versus 1404, mismatch 0). The sc1 fired count of 1404 matches the published house column. `hitFloor` stays 0.581, so the banked-floor counters stay 0 on both sides. `approachR` stays 0, so the approach line does not fire (approach fires 0 on both sides). `stride` stays 1, so path steps per `goFor` stay 1 on both sides (55677/55677 versus 53019/53019). The sc1 issue count matches the published house column. `dodge` and `dodgeShielded` stay 1. Bomb escape, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The threat-cast counter is decision accounting. It classifies the gate the existing threat line already tested. The refusal tally does not call `castSkill()`. The fire tally calls the same `castSkill()`. 1814 decisions on sc25 had `threat` set and `skillCd === 0` and did not cast. 1297 decisions on sc1 had that prefix and did cast. Swallowed is 0 on both sides. The 648 matches are the same set on both sides. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed 29 refusals on sc25 and 15 fires on sc1. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.56125 versus 5.7475 (stored difference −0.18624999999999936). Mean kills are 3.915 versus 4.03 (stored difference −0.11500000000000021). Mean deaths are 1.38375 versus 1.31875 (stored difference +0.06499999999999995). Death totals are 1107 versus 1055. Lives are 1.61625 versus 1.68125 (stored difference −0.06499999999999995). Score is 26.1 versus 26.9475 (stored difference −0.8475000000000001). Stars at first death are 1.6345565749235473 on n=654 versus 1.6823899371069182 on n=636 (stored difference −0.047833362183370864). Ammo at first death is 2.1192660550458715 on n=654 versus 2.0770440251572326 on n=636 (stored difference +0.04222202988863888). Ammo at death is 2.120144534778681 on n=1107 versus 2.0995260663507107 on n=1055 (stored difference +0.020618468427970438). Place-4 mean stars are 1.6785714285714286 on n=28 versus 1.75 on n=20 (stored difference −0.0714285714285714). First-star mean tick is 214.0620253164557 on n=790 versus 209.3672172808132 on n=787 (stored difference +4.694808035642495). Early-naked `skillCd` mean is 50.34126984126984 on n=126 versus 52.30833333333333 on n=120 (stored difference −1.9670634920634882). sc25 spans 0 to 106. sc1 spans 0 to 109. Seven of the sc25 early-naked deaths have `skillCd` 0, and one of the sc1 early-naked deaths does. None of those columns is a separate kill. The kills are the place upper bound and the early-naked count. The star-median kill does not fire. The error kill does not fire.
- One hundred twenty-nine seeds move. The place-point sum is +43.0 across 800 matches. The SE of the seed means is 0.025490015534710822, so the upper bound is +0.0956810755545993. The point delta is +0.05375 and the bound is above 0. Early naked is six matches higher, 16 matches early only on sc25 and 10 early only on sc1, and that bar fails. The threat line refused 1814 times on sc25 and fired 1297 times on sc1. That is not a cue to turn the flag back on at another value, or to retune `threatLook` or `threatR`.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc25 records 549562 ticks inside the disk and 662293 alive ticks (share 0.8297868164090516). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.01040760710262889). Cover-seek attempts are 8340 on sc25 and 8688 on sc1. Steps are 8324 and 8671. Lined-in-hold decisions are 56669 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- The hurt-cast band counter still ran. `skillRivalD` stays 9.421, so a nearest rival in (5, 9.421] is inside the `skillHp` gate on both files. sc25 fired 143, refused 0, and swallowed 0. sc1 fired 84, refused 0, and swallowed 0. The sc1 fire count matches the published house column. sc25's 143 fires are later decisions on the changed trajectories. They are not a `skillRivalD` edit.
- Ctrl's kind delta is +0.05416666666666667 on 60 seeds. Field is −0.014492753623188406 on 69 seeds and tier is +0.11971830985915492 on 71 seeds. Weighted by those seed counts, 60 × +0.05416666666666667 + 69 × −0.014492753623188406 + 71 × +0.11971830985915492 is +10.75, the sum of the 200 seed means. Divided by 200 that is the pooled point delta +0.05375. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is worse and the place upper bound is above 0, on a stream where the threat line did refuse on sc25 and did fire on sc1. Early naked is six matches higher. That is the result. It does not open a next design.
