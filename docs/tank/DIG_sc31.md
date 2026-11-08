# Tank dig sc31 — snappier aim idle (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). This agent did not merge parked PRs #125, #130, #131, #133, #134, #136, #139–#164, or #118–#122. The branch starts from `main` `9a14520911c29c510b535f9f65701d922523d68c` (the 04:47 HKT keep, PR #156).

`tank/scripted/candidates/sc31.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc31"`. `P.waitTicks` is 1. Every other `P` value is the sc1 value, including `fireAmmoMin` 1, `fireCdMax` 2, `fireRange` 8.353, `hitFloor` 0.581, `skipGuarded` 0, `skipShielded` 0, `dodge` 1, `dodgeShielded` 1, `skillOnThreat` 1, `threatLook` 14, `threatR` 0.449, `skillRivalD` 9.421, `skillHp` 1, `skillLineR` 2, `holdR` 6, `stride` 1, `earlyNoTrade` 21, `coverWait` 1, `lowRetreatHp` 0, `approachR` 0, and `starRace` 0. The bytes after `// @@P_END` are the sc1 bytes. `aimOrWait` still ends in `me.wait(P.waitTicks)`. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)), the sc23 shell look-ahead of 22 (parked [PR #157](https://github.com/jacky-wong9273/agx-cool/pull/157)), the sc24 hurt-cast rival distance of 5 (parked [PR #158](https://github.com/jacky-wong9273/agx-cool/pull/158)), the sc25 threat-cast off (parked [PR #159](https://github.com/jacky-wong9273/agx-cool/pull/159)), the sc26 spawn-guard skip (parked [PR #160](https://github.com/jacky-wong9273/agx-cool/pull/160)), the sc27 threat-radius edit (parked [PR #161](https://github.com/jacky-wong9273/agx-cool/pull/161)), the sc28 shielded-dodge edit (parked [PR #162](https://github.com/jacky-wong9273/agx-cool/pull/162)), the sc29 tighter fire cadence (parked [PR #163](https://github.com/jacky-wong9273/agx-cool/pull/163)), or the sc30 ammo reserve (parked [PR #164](https://github.com/jacky-wong9273/agx-cool/pull/164)). Those families stay stopped. This file is a new family: the aim idle is one tick.

## Why

sc1's `waitTicks` is 2. `aimOrWait` aims when the turret is off the guard or the look direction and returns. When the turret is already there, it calls `me.wait(P.waitTicks)` and returns. With the sc1 value that queues two idle ticks, and `onIdle` returns with them. The next decision waits out both ticks. This file sets `waitTicks` to 1. The same call queues one idle tick. It is a new family. It is the idle tempo on the existing `aimOrWait` line, separate from `fireAmmoMin`, from `fireCdMax`, from `fireRange`, and from `hitFloor`.

The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), the double-step stride (sc21), the shorter fire range (sc22), the longer shell look (sc23), the tighter hurt-cast rival gate (sc24), threat-cast off (sc25), the spawn-guard skip (sc26), the tighter threat radius (sc27), dodge-while-shielded off (sc28), the tighter fire cadence (sc29), and the ammo reserve (sc30) already closed their own offline measurements. sc27's band count was 0 and its 800 paired outcomes matched sc1, so that lever stays closed. sc29 moved `fireCdMax` and failed its place bound. sc30 moved `fireAmmoMin` and failed its place bound. Those files changed a different gate. This file does not. It changes the argument the existing wait call reads. `P.waitTicks` is 1. `fireAmmoMin` stays 1. `fireCdMax` stays 2. `fireRange` stays 8.353. `hitFloor` stays 0.581. The fire helper and the fire order stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if `waitTicks` is 1 and the existing `aimOrWait` idle is one tick. The place upper bound of (sc31 − sc1) should be ≤ 0, faults should be 0, the early-naked count should be no higher than sc1, and the lever should be non-null (the 800 paired matches should not be identical). The same change should leave `fireAmmoMin` at 1, `fireCdMax` at 2, `fireRange` at 8.353, `hitFloor` at 0.581, `skipGuarded` at 0, `skipShielded` at 0, `dodge` at 1, `dodgeShielded` at 1, `skillOnThreat` at 1, `threatLook` at 14, `threatR` at 0.449, `skillRivalD` at 9.421, `skillHp` at 1, `skillLineR` at 2, `holdR` at 6, `stride` at 1, `earlyNoTrade` at 21, `coverWait` at 1, `lowRetreatHp` at 0, `approachR` at 0, and `starRace` at 0, and it should leave `aimOrWait` on the sc1 bytes.

A better mean place, or shorter `aimOrWait` idles while the place upper bound is ≤ 0, would be interesting. Neither is required to pass. A count of decisions whose returned command list contains one wait, and of decisions whose list contains two waits, is a soft measure. On sc1 `waitTicks` is 2, so the one-wait count stays 0 and the two-wait count is the idle. On sc31 `waitTicks` is 1, so the one-wait count is the idle and the two-wait count stays 0. Early-naked rate, kills, and deaths are soft measures too. An identical 800/800 outcome is a null lever and is a FAIL for tip purposes.

## Exact delta

`tank/scripted/candidates/sc31.js`, sha256 `ec06ea931c3cbd140881e97cd1258f4881e7caefc13e3e7b369f1df1904d2a51`, 17,849 bytes, commit `259fa45e1a8f3a124d9914be1266445780810e5c`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `waitTicks`.

1. Header names sc31 and records the sc1 base hash.
2. `P.speech` is `"sc31"`.
3. `P.waitTicks` is 1.
4. Every other `P` value is the sc1 value, including `fireAmmoMin` 1, `fireCdMax` 2, `fireRange` 8.353, `hitFloor` 0.581, `skipGuarded` 0, `skipShielded` 0, `dodge` 1, `dodgeShielded` 1, `skillOnThreat` 1, `threatLook` 14, `threatR` 0.449, `skillHp` 1, `skillRivalD` 9.421, `oneCast` 1, `skillLineR` 2, `holdR` 6, `stride` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The call that reads the parameter is the sc1 call:

```javascript
function aimOrWait(me, game, t) {
  const guard = t ? shotDir(game, me.cell, t.c) : -1;
  const look = t ? game.dirTo(me.cell[0], me.cell[1], t.c[0], t.c[1]) : (me.turret + 2) % 8;
  if (me.turret !== (guard >= 0 ? guard : look)) { me.aim(guard >= 0 ? guard : look); return; }
  me.wait(P.waitTicks);
}
```

`fireAmmoMin` stays 1, so a seat with one shell and `fireCd` at most 2 still continues into the shot loop on both files. `fireCdMax` stays 2, so a seat with `fireCd === 2` and ammo at least 1 still continues into the shot loop on both files. `earlyNoTrade` stays 21, so an unshielded seat still holds fire through that tick. Dodge, bomb escape, the casts, the star block, the low-hp block (`lowRetreatHp` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc31.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 153 seconds. `paired.json` holds 1,600 rows. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. The stored upper bound is above 0, so the harness field and the dig bar both fail. Early naked is also worse. `verdict.json` is that table.

Maps were not re-pulled. `platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2` is the `33e31710` blob. The sc1 column matches the published house column (place 1.4575, early 120/800, place-4 stars 1.75 on n=20, kinds ctrl 60 / field 69 / tier 71, cover attempts 8688, center ticks 557469/663500, `goFor` steps 53019/53019, threat-cast fires 1297, fire-band fires 1404, hurt-cast fires 84, shielded-line fires 11246, spawn-guard fires 228, shielded-dodge returns 953, `fireCd === 2` queued 5100 and early 0, `ammo === 1` queued 3066 and early 0).

| | sc31 | sc1 |
| --- | --- | --- |
| Mean place | 1.4675 | 1.4575 |
| Place delta | +0.01 | |
| SE | 0.03281400301654538 | |
| Upper bound | **+0.06397903496221714** | |
| Early naked | 125/800 | 120/800 |
| Star median | 5 | 5 |
| Errors / fallbacks | 0 / 0 | 0 / 0 |
| Mean kills | 3.995 | 4.03 |
| Mean deaths | 1.3575 | 1.31875 |
| `aimOrWait` waits of length 1 | 38239 | 0 |
| `aimOrWait` waits of length 2 | 0 | 36114 |
| Wait commands queued | 38239 | 72228 |
| Other wait lengths | 0 | 0 |

746 of 800 outcome rows differ, so the lever is not null. Place sums are 1174.0 and 1166.0.

A 2-seed prefix of the same command, with the wait tally on, already split the lengths: sc31 queued 165 waits of length 1 and 0 of length 2. sc1 queued 0 of length 1 and 215 of length 2 (430 wait commands). That prefix's sc1 `ammo === 1` queued-fire count was 43, the same count the sc30 prefix recorded for sc1.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.06397903496221714. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 125/800 versus 120/800. |
| Non-null lever | **Pass as a lever.** 746 outcome rows differ. The pair is not identical 800/800. |
| Interesting: mean place better | No. 1.4675 versus 1.4575. Seed delta +0.01. |
| Interesting: shorter `aimOrWait` idle, with place upper bound ≤ 0 | No. The idle is shorter (38239 decisions of length 1 and 0 of length 2, versus 0 and 36114). The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 125 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |
| Kill: null lever (identical 800/800) | No. |

**FAIL.** The place upper bound is above 0, and early naked is five matches above sc1. The star median is unchanged, and there were no harness errors. The lever is not null. Either kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc31_2026-11-09/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 1 was locked before the run. The file was not edited after commit `259fa45e1a8f3a124d9914be1266445780810e5c`. This result does not open another `waitTicks` value, a `fireAmmoMin` change, a `fireCdMax` change, a `fireRange` change, a `hitFloor` change, a `skipGuarded` change, a `skipShielded` change, a `dodge` change, a `dodgeShielded` change, a `skillOnThreat` change, a `threatLook` change, a `threatR` change, a `skillHp` change, a `skillRivalD` change, a `skillLineR` change, a hold change, a stride change, an approach change, a star-race change, an `earlyNoTrade` change, a retreat change, or a cover change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, sc21, sc22, sc23, sc24, sc25, sc26, sc27, sc28, sc29, or sc30.
- `P.waitTicks` is the only behaviour change. The call stays `me.wait(P.waitTicks)` inside the existing `aimOrWait`. `fireAmmoMin` stays 1, so the ammo early count stays 0 on both sides (queued 3089 versus 3066, mismatch 0). The sc1 queued count of 3066 matches the published house column. `fireCdMax` stays 2, so the cadence early count stays 0 on both sides (queued 5179 versus 5100, mismatch 0). The sc1 queued count of 5100 matches the published house column. `fireRange` stays 8.353, so the fire-band refused count stays 0 on both sides (fired 1445 versus 1404, mismatch 0). The sc1 fired count of 1404 matches the published house column. `hitFloor` stays 0.581, so the banked-floor counters stay 0 on both sides. `skipGuarded` stays 0, so the spawn-guard counters stay fired 241 versus 228, refused 0, and mismatch 0. The sc1 fire count of 228 matches the published house column. `skipShielded` stays 0, so shielded-line fires stay best equals fired (11237 versus 11246) and skipped stays 0. The sc1 fire count of 11246 matches the published house column. `dodge` and `dodgeShielded` stay 1, so shielded-dodge refused stays 0 and returns equal would (978 versus 953). The sc1 return count of 953 matches the published house column. `skillOnThreat` stays 1, so the threat-cast counters stay refused 0 and swallowed 0 (fired 1343 versus 1297). The sc1 fire count of 1297 matches the published house column. `threatLook` stays 14 and `threatR` stays 0.449, so the threat-look counters stay 0 and the threat-radius band stays 0 on both sides. `skillHp` stays 1 and `skillRivalD` stays 9.421, so the hp-2 counters stay 0 and the hurt-cast refused count stays 0 (fired 108 versus 84). Hurt-cast swallowed is 3 versus 0. That count moved with the matches. The sc1 fire count of 84 matches the published house column. `skillLineR` stays 2, so the lined-cast mid counters stay 0. `approachR` stays 0, so approach fires stay 0. `stride` stays 1, so path steps per `goFor` stay 1 (55026/55026 versus 53019/53019) and path steps per `step` stay 1 (109617/109617 versus 107363/107363). The sc1 issue counts match the published house column. Bomb escape, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The wait counter is decision accounting. It counts `wait` commands on the list `aimOrWait` already returned. It does not aim, does not wait again, and does not rewrite the list. 38239 decisions on sc31 queued one wait and none queued two. 36114 decisions on sc1 queued two waits and none queued one. Other lengths are 0 on both sides. Every sc31 row has zero length-2 waits, and every sc1 row has zero length-1 waits. The full-stream sc1 column matches the published house column, so the tally did not move the measured sc1 outcomes.
- Mean stars are 5.6575 versus 5.7475 (stored difference −0.08999999999999986). Mean kills are 3.995 versus 4.03 (stored difference −0.03500000000000014). Mean deaths are 1.3575 versus 1.31875 (stored difference +0.03874999999999984). Death totals are 1086 versus 1055. Lives are 1.6425 versus 1.68125 (stored difference −0.03874999999999984). Score is 26.585 versus 26.9475 (stored difference −0.3625000000000007). Stars at first death are 1.6584234930448223 on n=647 versus 1.6823899371069182 on n=636 (stored difference −0.023966444062095915). Ammo at first death is 2.027820710973725 on n=647 versus 2.0770440251572326 on n=636 (stored difference −0.04922331418350767). Ammo at death is 2.056169429097606 on n=1086 versus 2.0995260663507107 on n=1055 (stored difference −0.04335663725310468). Place-4 mean stars are 1.7058823529411764 on n=17 versus 1.75 on n=20 (stored difference −0.044117647058823595). First-star mean tick is 211.77464788732394 on n=781 versus 209.3672172808132 on n=787 (stored difference +2.4074306065107294). Early-naked `skillCd` mean is 48.6 on n=125 versus 52.30833333333333 on n=120 (stored difference −3.7083333333333286). sc31 spans 0 to 106. sc1 spans 0 to 109. `skillCd` at first death is 46.38485316846986 on n=647 versus 48.89622641509434 on n=636 (stored difference −2.51137324662448). `skillCd` across deaths is 47.35635359116022 on n=1086 versus 48.90995260663507 on n=1055 (stored difference −1.5535990154748518). Early-naked rate is 0.15625 versus 0.15. None of those columns is a separate kill beyond the early-naked count. The kills are the place upper bound and the early-naked count. The star-median kill does not fire. The error kill does not fire. The null-lever kill does not fire.
- One hundred forty-five seeds move. The place-point sum is +8.0 across 800 matches. The place sums are 1174.0 and 1166.0. The SE of the seed means is 0.03281400301654538, so the upper bound is +0.06397903496221714. The point delta is +0.01 and the bound is above 0. Early naked is five matches higher, 49 matches early only on sc31 and 44 early only on sc1, with 76 early on both, and that bar fails. The idle was length 1 on 38239 sc31 decisions and length 2 on 36114 sc1 decisions. That is not a cue to try another `waitTicks`.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc31 records 559531 ticks inside the disk and 670263 alive ticks (share 0.8347932080392324). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.005401215472448095). Cover-seek attempts are 8949 on sc31 and 8688 on sc1. Steps are 8928 and 8671. Lined-in-hold decisions are 58751 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is −0.05 on 60 seeds. Field is +0.021739130434782608 on 69 seeds and tier is +0.04929577464788732 on 71 seeds. Weighted by those seed counts, 60 × −0.05 + 69 × +0.021739130434782608 + 71 × +0.04929577464788732 is 2.0 within a float ulp (stored sum 1.9999999999999996), the sum of the 200 seed means. Divided by 200 that is the pooled point delta +0.01. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is worse and the place upper bound is above 0, on a stream where the idle was one tick on sc31 and two ticks on sc1. Early naked is five matches higher. That is the result. It does not open a next design.
