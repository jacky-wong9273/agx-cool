# Tank dig sc24 — hurt-cast rival gate 5 (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). This agent did not merge parked PRs #125, #130, #131, #133, #134, #136, #139–#157, or #118–#122. The branch starts from `main` `9a14520911c29c510b535f9f65701d922523d68c` (the 04:47 HKT keep, PR #156).

`tank/scripted/candidates/sc24.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc24"`. `P.skillRivalD` is 5. Every other `P` value is the sc1 value, including `skillHp` 1, `skillLineR` 2, `skillOnThreat` 1, `oneCast` 1, `threatLook` 14, `threatR` 0.449, `fireRange` 8.353, `holdR` 6, `stride` 1, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `coverWait` 1, `lowRetreatHp` 0, `approachR` 0, and `starRace` 0. The hurt cast is the sc1 `skillHp` line. It reads `P.skillRivalD`. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)), or the sc23 shell look-ahead of 22 (parked [PR #157](https://github.com/jacky-wong9273/agx-cool/pull/157)). Those families stay stopped. This file is a new family: the hurt-cast rival distance only.

## Why

sc1 casts on the `skillHp` line when `hp <= 1`, `skillCd === 0`, and the nearest rival's Euclidean distance is at most `skillRivalD` 9.421. A rival in (5, 9.421] still spends that cast. Live early-naked center deaths are still on the board with the shield down and `skillCd` still counting (04:47 HKT: 23/91 strict early naked, `skillCd` from 7 to 103; `docs/tank/REPORT.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), the double-step stride (sc21), the shorter fire range (sc22), and the longer shell look (sc23) already failed their own offline bars.

Those files changed a different gate. This file does not. It changes the constant the existing `skillHp` line reads. `P.skillRivalD` is 5. `skillHp` stays 1. `skillLineR` stays 2. `skillOnThreat` stays 1. `oneCast` stays 1. The line, the cast helper, and the fire order stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if that line refuses the cast when the nearest rival's Euclidean distance is in (5, 9.421] and still casts when the distance is at most 5. The place upper bound of (sc24 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `skillHp` at 1, `skillLineR` at 2, `skillOnThreat` at 1, `oneCast` at 1, `threatLook` at 14, `threatR` at 0.449, `fireRange` at 8.353, `holdR` at 6, `stride` at 1, `hitFloor` at 0.581, `skipShielded` at 0, `earlyNoTrade` at 21, `coverWait` at 1, `lowRetreatHp` at 0, `approachR` at 0, and `starRace` at 0, and it should leave the `skillHp` line on the sc1 bytes.

A better mean place, or an early-naked count that is clearly down, or band casts that sc24 refuses while sc1 fires them and the place upper bound is ≤ 0, would be interesting. None of those is required to pass. A count of `skillHp` decisions whose nearest rival is in (5, 9.421] is a soft measure. On sc1 that distance is inside the gate, so the line fires. On sc24 the same distance is outside the gate, so the line does not call `castSkill()`. Deaths and `skillCd` on the early-naked snapshot are soft measures too.

## Exact delta

`tank/scripted/candidates/sc24.js`, sha256 `5eb62202fa4914610b8f4dea1e634f0a82f0d9f51ad162b823cb3611a67a921c`, 17,815 bytes, commit `e9f692d3deb83dbc68155f8989e899daf695285c`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `skillRivalD`.

1. Header names sc24 and records the sc1 base hash.
2. `P.speech` is `"sc24"`.
3. `P.skillRivalD` is 5.
4. Every other `P` value is the sc1 value, including `skillHp` 1, `skillLineR` 2, `skillOnThreat` 1, `oneCast` 1, `threatLook` 14, `threatR` 0.449, `dodge` 1, `dodgeShielded` 1, `fireRange` 8.353, `fireCdMax` 2, `hitFloor` 0.581, `skipShielded` 0, `holdR` 6, `stride` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The line that reads the parameter is the sc1 line. `t` is `nearest(me, rivals)`, and `t.d` is Euclidean distance:

```javascript
  const t = nearest(me, rivals);
  if (P.skillHp > 0 && rivals.length && me.hp <= P.skillHp && me.skillCd === 0 && t.d <= P.skillRivalD) castSkill();
```

`skillHp` stays 1, so the hp test is unchanged. With `skillRivalD` at 5 the distance test is `t.d <= 5`. There is no second cast path.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc24.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 149.059 seconds (149.059114604). The harness progress line reached 1600/1600 at 149s. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The rival-band count is a soft measure. The bridge classifies the decision the existing `skillHp` line already reached. `skillRivalMidRefused` increments when the prefix is true (`skillHp > 0`, a rival, `hp <= skillHp`, `skillCd === 0`) and `t.d` is in (5, 9.421] and `t.d > P.skillRivalD`. That branch does not call `castSkill()`. `skillRivalMidFired` increments when the existing gate is true, `t.d` is in that band, and `useSkill()` will run (`!(oneCast && cast)`, read before `castSkill` mutates `cast`). `skillRivalMidSwallowed` increments on that same gate when `oneCast` already consumed the cast. The replacement then calls the same `castSkill()`. `SC_SKILL_COUNT=0` skips the replacement. `SC_APPROACH_COUNT=0` loads the file bytes with every JavaScript counter skipped. The counter does not queue a command. It is not a pass bar. On sc1, `skillRivalD` is 9.421, so a band distance is inside the gate and refused stays 0. On sc24, `skillRivalD` is 5, so a band distance is outside the gate and fired and swallowed stay 0.

`skillCd` at the early-naked death is also a soft measure. It is `me.skillCd` on the last decision before `deaths` increases. The mean, min, and max below are that value on early-naked matches. The read does not change a command.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

A 2-seed prefix on the same stream, workers 1, compared `SC_APPROACH_COUNT=0` with the counters on. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, stars at first death, ammo at first death, and `skillCd` at first death. On that prefix sc24 refused 2, fired 0, and swallowed 0. sc1 fired 1, refused 0, and swallowed 0.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column. Every shared summary field on this run's sc1 side equals the sc23 paired `ref_same_seat` column: place 1.4575, early naked 120/800, star median 5, mean stars 5.7475, mean kills 4.03, mean deaths 1.31875, errors 0, fallbacks 0, place-4 stars 1.75 on n=20, ammo at first death 2.0770440251572326 on n=636, ammo at death 2.0995260663507107 on n=1055, cover attempts 8688, cover steps 8671, lined-in-hold decisions 57222, lined-in-hold moves 22198, lined-in-hold go ticks 22201, center ticks 557469/663500, fire-band fired 1404 with refused 0, and path steps per `goFor` 53019/53019. Kinds are ctrl 60, field 69, tier 71. sc1's own ≥ 2 star slice is 746 matches at mean place 1.4075067024128687, the same count and place the sc23 dig recorded for that sc1 slice on this stream.

## PASS

On the paired stream, all of:

- Upper bound of (sc24 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc24 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or early-naked clearly down, or `skillHp` casts with `t.d` in (5, 9.421] refused on sc24 and fired on sc1 while the place upper bound is ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc24 − sc1) > 0.
- Early-naked count of sc24 worse than sc1.
- Star median of sc24 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. The place point delta is −0.00625. Early naked is 119/800 versus 120/800, so that bar passes. Mean place is better than sc1. Faults are 0. The star median is unchanged. The band did separate: sc24 refused 224 casts with `t.d` in (5, 9.421], and fired 0. sc1 fired 84, and refused 0. Swallowed is 0 on both sides.

| | sc24 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.45125 | 1.4575 |
| Early naked | 119/800 (0.14875) | 120/800 (0.15) |
| Mean stars | 5.76625 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.03375 | 4.03 |
| Mean deaths | 1.31375 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 20, mean stars 1.75 | 20, mean stars 1.75 |
| Ammo at first death | 2.0725552050473186 (n=634) | 2.0770440251572326 (n=636) |
| Ammo at death | 2.0894386298763084 (n=1051) | 2.0995260663507107 (n=1055) |
| Hurt-cast band, t.d in (5, 9.421] | 0 fired, 224 refused, 0 swallowed | 84 fired, 0 refused, 0 swallowed |
| skillCd on early naked | mean 51.33613445378151, min 0, max 109 (n=119, 2 at 0) | mean 52.30833333333333, min 0, max 109 (n=120, 1 at 0) |

Place delta (sc24 − sc1) is **−0.00625**, SE 0.004496474051350943, upper bound **+0.0011466998144723005**. By table kind: ctrl −0.004166666666666667 (60 seeds, SE 0.004166666666666667), field 0.0 (69, SE 0.008939981748151894), tier −0.014084507042253521 (71, SE 0.008521667176105339). The sum of the 200 seed-mean deltas is −1.25. The sum of the 800 match place differences is −5.0. The place sums are 1161.0 and 1166.0.

779 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 21 matches differ on at least one of those fields. Place differs on 13 matches. Stars differ on 19, deaths on 14, kills on 12, stars at first death on 10, and early naked on 1. 13 seeds have a nonzero seed-mean delta. The minimum seed-mean is −0.25 on seeds 5, 10, 13, 62, 117, 147, 169, 192, and 199. The maximum is +0.25 on seeds 11, 48, 98, and 141. The other 187 seed-means are 0. Each nonzero seed-mean is one rotation of ±1 and three rotations of 0. Those 13 rotations are seed 5 rot 3 (−1), seed 10 rot 1 (−1), seed 11 rot 2 (+1), seed 13 rot 0 (−1), seed 48 rot 3 (+1), seed 62 rot 2 (−1), seed 98 rot 0 (+1), seed 117 rot 2 (−1), seed 141 rot 1 (+1), seed 147 rot 3 (−1), seed 169 rot 1 (−1), seed 192 rot 3 (−1), and seed 199 rot 1 (−1). Each of those 13 matches has at least one band refusal on sc24 and at least one band fire on sc1.

Early-naked flags: 119 matches are early on both sides, 0 are early only on sc24, and 1 is early only on sc1. 119 = 119 + 0 and 120 = 119 + 1. The sc1-only early match is seed 10 rotation 1: sc1 place 2 with `skillCd` 83, sc24 place 1 with `skillCd` 55 and the early flag clear.

Among the 746 paired matches whose end stars are ≥ 2 on both sides, sc24 mean place is 1.4008042895442359 and sc1 mean place is 1.4075067024128687. The paired delta is **−0.006702412868632708**. sc24 has one extra match at ≥ 2 stars: seed 83 rotation 3, sc24 stars 5 place 1, sc1 stars 0 place 1. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687. sc24's own ≥ 2 slice is 747 matches at mean place 1.4002677376171353. The interesting bar uses the place upper bound, and this slice is not that bar.

The 224 refusals and the 84 fires sit on the same 78 matches. Overlap is 78. sc24's maximum on one match is 16. sc1's maximum is 3. The counts are each side's own decisions. After sc24 skips the cast, later decisions can enter the band again, so 224 is not a paired copy of the 84 fires. Swallowed is 0 on both sides, so every sc1 band gate that was true called `useSkill()`, and sc24 never entered the gate on a band distance.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the rival-band totals, the `skillCd` early-naked mean, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary. The recomputed upper bound equals the stored upper bound.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.0011466998144723005. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 119/800 versus 120/800. |
| Interesting: mean place better | Yes. 1.45125 versus 1.4575. Seed delta −0.00625. The upper bound is still above 0. |
| Interesting: early-naked clearly down | No. 119 versus 120, one match. |
| Interesting: band casts refused, with place upper bound ≤ 0 | No. sc24 refused 224 and sc1 fired 84. The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 119 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0. Early naked is one match under sc1, the star median is unchanged, and there were no harness errors. The place kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc24_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 5 was locked before the run. The file was not edited after commit `e9f692d3deb83dbc68155f8989e899daf695285c`. This result does not open another `skillRivalD`, a `skillHp` change, a `skillLineR` change, a `skillOnThreat` change, a `oneCast` change, a `threatLook` change, a `threatR` change, a dodge change, a `fireRange` change, a `hitFloor` change, a hold change, a stride change, an approach change, a star-race change, an `earlyNoTrade` change, a retreat change, a cover change, or a skip-flag change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, sc21, sc22, or sc23.
- `P.skillRivalD` is the only behaviour change. The line stays `t.d <= P.skillRivalD` with the same hp, cooldown, and rival tests. `skillHp` stays 1. `oneCast` stays 1 and still allows one `useSkill()` per call. `skillLineR` stays 2 and `skillOnThreat` stays 1, so the lined-cast and threat-cast counters stay 0 (skill-line mid 0/0, threat-look seen 0/0). `fireRange` stays 8.353, so the fire-band counter stays a fired count on both sides (1398 versus 1404, refused 0, mismatch 0). `hitFloor` stays 0.581, so the banked-floor counters stay 0 on both sides. `approachR` stays 0, so the approach line does not fire (approach fires 0 on both sides). `stride` stays 1, so path steps per `goFor` stay 1 on both sides (53088/53088 versus 53019/53019). `skillHp` stays 1, so the hp-2 counters stay 0. Bomb escape, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The rival-band counter is decision accounting. It classifies the distance the existing `skillHp` line already tested, and the refusal tally does not call `castSkill()`. 224 decisions on sc24 had a nearest rival in (5, 9.421] at that line and did not cast. 84 decisions on sc1 had a nearest rival in that band and did cast. Swallowed is 0 on both sides. The 78 matches are the same set on both sides. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed 2 refusals on sc24 and 1 fire on sc1. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.76625 versus 5.7475 (stored difference +0.01875000000000071). Mean kills are 4.03375 versus 4.03 (stored difference +0.003750000000000142). Mean deaths are 1.31375 versus 1.31875 (stored difference −0.0050000000000001155). Death totals are 1051 versus 1055. Lives are 1.68625 versus 1.68125 (stored difference +0.0050000000000001155). Score is 27.00625 versus 26.9475 (stored difference +0.05874999999999986). Stars at first death are 1.6924290220820188 on n=634 versus 1.6823899371069182 on n=636 (stored difference +0.010039084975100643). Ammo at first death is 2.0725552050473186 on n=634 versus 2.0770440251572326 on n=636 (stored difference −0.004488820109914027). Ammo at death is 2.0894386298763084 on n=1051 versus 2.0995260663507107 on n=1055 (stored difference −0.010087436474402356). Place-4 mean stars are 1.75 on n=20 versus 1.75 on n=20 (stored difference 0.0). First-star mean tick is 209.78553299492387 on n=788 versus 209.3672172808132 on n=787 (stored difference +0.41831571411066193). Early-naked `skillCd` mean is 51.33613445378151 on n=119 versus 52.30833333333333 on n=120 (stored difference −0.9721988795518186). Both sides span 0 to 109. Two of the sc24 early-naked deaths have `skillCd` 0, and one of the sc1 early-naked deaths does. None of those columns is a separate kill. The kill is the place upper bound. The early-naked kill does not fire. The star-median kill does not fire.
- Thirteen seeds move. The place-point sum is −5.0 across 800 matches. The SE of the seed means is 0.004496474051350943, so the upper bound is +0.0011466998144723005. The point delta is −0.00625 and the bound is above 0. Early naked is one match lower, 0 matches early only on sc24, and that bar passes. The band refused 224 times on sc24 and fired 84 times on sc1. That is not a cue to retune the distance.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc24 records 557476 ticks inside the disk and 663792 alive ticks (share 0.8398353701159399). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.000359053395740605). Cover-seek attempts are 8681 on sc24 and 8688 on sc1. Steps are 8664 and 8671. Lined-in-hold decisions are 57326 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is −0.004166666666666667 on 60 seeds. Field is 0.0 on 69 seeds and tier is −0.014084507042253521 on 71 seeds. Weighted by those seed counts, 60 × −0.004166666666666667 + 69 × 0.0 + 71 × −0.014084507042253521 is −1.25, the sum of the 200 seed means. Divided by 200 that is the pooled point delta −0.00625. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is better and the place upper bound is above 0, on a stream where the band did refuse on sc24 and did fire on sc1. Early naked is one match lower, and that bar passes. That is the result. It does not open a next design.
