# Tank dig sc38 — tick-gated lineStep (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). This agent did not merge parked PRs #125, #130, #131, #133, #134, #136, #139–#171, or #118–#122. The branch starts from `main` `9a14520911c29c510b535f9f65701d922523d68c` (the 04:47 HKT keep, PR #156).

`tank/scripted/candidates/sc38.js` is the live sc1 bytes plus `P.speech` `"sc38"` and one tick gate on the naked sidestep. Every other `P` value is the sc1 value, including `lineStep` 1, `ammoSteps` 999, `ammoAt` 1, `fireAmmoMin` 1, `fireCdMax` 2, `fireRange` 8.353, `hitFloor` 0.581, `repairFirstHp` 1, `repairHp` 2, `repairSteps` 16, `waitTicks` 2, `coverWait` 1, `dodge` 1, `dodgeShielded` 1, `stride` 1, `skipGuarded` 0, `skipShielded` 0, `skillOnThreat` 1, `threatLook` 14, `threatR` 0.449, `skillRivalD` 9.421, `skillHp` 1, `skillLineR` 2, `holdR` 6, `earlyNoTrade` 21, `approachR` 0, `starRace` 0, `starSteps` 27, and `lowRetreatHp` 0. `lineStepEff` is 2 when `game.tick < 400` and 1 otherwise, and that value is what the existing filter compares to Chebyshev distance. `P.lineStep` stays 1. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)), the sc23 shell look-ahead of 22 (parked [PR #157](https://github.com/jacky-wong9273/agx-cool/pull/157)), the sc24 hurt-cast rival distance of 5 (parked [PR #158](https://github.com/jacky-wong9273/agx-cool/pull/158)), the sc25 threat-cast off (parked [PR #159](https://github.com/jacky-wong9273/agx-cool/pull/159)), the sc26 spawn-guard skip (parked [PR #160](https://github.com/jacky-wong9273/agx-cool/pull/160)), the sc27 threat-radius edit (parked [PR #161](https://github.com/jacky-wong9273/agx-cool/pull/161)), the sc28 shielded-dodge edit (parked [PR #162](https://github.com/jacky-wong9273/agx-cool/pull/162)), the sc29 tighter fire cadence (parked [PR #163](https://github.com/jacky-wong9273/agx-cool/pull/163)), the sc30 ammo reserve (parked [PR #164](https://github.com/jacky-wong9273/agx-cool/pull/164)), the sc31 one-tick aim idle (parked [PR #165](https://github.com/jacky-wong9273/agx-cool/pull/165)), the sc32 pre-star kit gate (parked [PR #166](https://github.com/jacky-wong9273/agx-cool/pull/166)), the sc33 last-bullet ammo gate (parked [PR #167](https://github.com/jacky-wong9273/agx-cool/pull/167)), the sc34 post-star kit threshold (parked [PR #168](https://github.com/jacky-wong9273/agx-cool/pull/168)), the sc35 flat ammo-chase cap (parked [PR #169](https://github.com/jacky-wong9273/agx-cool/pull/169)), the sc36 line-step of 2 (parked [PR #170](https://github.com/jacky-wong9273/agx-cool/pull/170)), or the sc37 tick-gated ammo cap (parked [PR #171](https://github.com/jacky-wong9273/agx-cool/pull/171)). Those families stay stopped. This file is a new family: the same naked sidestep, with Chebyshev radius 2 before tick 400 and radius 1 from tick 400.

## Why

sc1's `lineStep` is 1. While the shield is down, `onIdle` filters rivals with `cheb <= 1` and a clear `shotDir` onto our cell, then `drive`s one step that leaves every one of those lines. A rival two cells away on a rank, file, or diagonal is outside that filter for the whole match. sc35 (parked [PR #169](https://github.com/jacky-wong9273/agx-cool/pull/169)) set `ammoSteps` to 16 for the whole match. It was the closest miss: place upper bound −0.002799028534422557, with early naked 121 against sc1's 120. That early +1 killed the candidate. sc36 (parked [PR #170](https://github.com/jacky-wong9273/agx-cool/pull/170)) set `lineStep` to 2 for the whole match. Early naked improved to 116, and the place upper bound went to +0.04151194043652941. sc37 (parked [PR #171](https://github.com/jacky-wong9273/agx-cool/pull/171)) left `lineStep` at 1 and passed a tick-gated ammo maxDist. Mean place tied, early naked stayed 120, and the place upper bound was +0.011290807479658554. This file leaves `ammoSteps` at 999 and `lineStep` at 1. It sets `lineStepEff` to 2 while `game.tick < 400` and to 1 from tick 400, and the existing filter reads `lineStepEff`. A clear shot from Chebyshev distance 2 is inside the sidestep before tick 400 and outside it from tick 400. It is a new family. It is the radius the existing filter already reads, gated by the tick the script already reads. It is separate from a flat `lineStep` of 2 and from the ammo chase.

The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), the double-step stride (sc21), the shorter fire range (sc22), the longer shell look (sc23), the tighter hurt-cast rival gate (sc24), threat-cast off (sc25), the spawn-guard skip (sc26), the tighter threat radius (sc27), dodge-while-shielded off (sc28), the tighter fire cadence (sc29), the ammo reserve (sc30), the one-tick aim idle (sc31), the pre-star kit gate (sc32), the last-bullet ammo gate (sc33), the post-star kit threshold (sc34), the flat ammo-chase cap (sc35), the flat line-step of 2 (sc36), and the tick-gated ammo cap (sc37) already closed their own offline measurements. sc27's band count was 0 and its 800 paired outcomes matched sc1, so that lever stays closed. sc35 cleared the place bound and failed early naked by one match. sc36 cleared early naked and failed the place bound. sc37 tied place and failed the place bound with early naked flat. Those files changed a different gate. This file does not. It changes the radius the existing naked sidestep reads, and only before tick 400. `P.lineStep` stays 1. `ammoSteps` stays 999. `ammoAt` stays 1. `repairHp` stays 2. `repairFirstHp` stays 1. The sidestep block stays the sc1 block aside from `lineStepEff`.

## Hypothesis

A seat places better, or at least not worse, if the existing naked sidestep also breaks a clear shot from Chebyshev distance 2 before tick 400 and keeps distance 1 from tick 400. The place upper bound of (sc38 − sc1) should be ≤ 0, faults should be 0, the early-naked count should be ≤ 120 (no higher than sc1), and the lever should be non-null (the 800 paired matches should not be identical). The same change should leave `lineStep` at 1, `ammoSteps` at 999, `ammoAt` at 1, `fireAmmoMin` at 1, `fireCdMax` at 2, `fireRange` at 8.353, `hitFloor` at 0.581, `repairFirstHp` at 1, `repairHp` at 2, `repairSteps` at 16, `waitTicks` at 2, `coverWait` at 1, `dodge` at 1, `dodgeShielded` at 1, `stride` at 1, `skipGuarded` at 0, `skipShielded` at 0, `skillOnThreat` at 1, `threatLook` at 14, `threatR` at 0.449, `skillRivalD` at 9.421, `skillHp` at 1, `skillLineR` at 2, `holdR` at 6, `earlyNoTrade` at 21, `approachR` at 0, `starRace` at 0, `starSteps` at 27, and `lowRetreatHp` at 0.

A mean place no worse than sc1, with early naked ≤ 120, early chebyshev-2 sidesteps above 0, and late chebyshev-2 sidesteps level with sc1, would be interesting. That combination is not required to pass. A count of sidesteps whose closest lined rival is at Chebyshev distance 2, split by `game.tick < 400`, is a soft measure. On sc1 `lineStep` is 1, so that count stays 0 early and late. On sc38 the early window can count and the late window should stay with sc1, rather than the all-game flood sc36 recorded. Early-naked rate, kills, and deaths are soft measures too. An identical 800/800 outcome is a null lever and is a FAIL for tip purposes.

## Exact delta

`tank/scripted/candidates/sc38.js`, sha256 `4da0b0fbde3eb5ae0125f8e0218e982fac26173eee6f6f34fa18fcffc8ac19b2`, 18,410 bytes, commit `12145d7a91b22ec00d28992203e9b3cbaec74b40`. The file was not edited after that commit.

`P` differs from sc1 in one field:

| Field | sc1 | sc38 |
| --- | --- | --- |
| `speech` | `"sc1"` | `"sc38"` |

`lineStep` is 1 on both. `ammoSteps` is 999 on both. `ammoAt` is 1 on both. The bytes after `// @@P_END` differ only in the naked sidestep. sc1 has this block once:

```js
  if (P.lineStep > 0 && !shieldUp) {
    const liners = rivals.filter(r => cheb(r.cell, me.cell) <= P.lineStep && shotDir(game, r.cell, me.cell) >= 0);
    if (liners.length) {
      for (const k of [me.hull, (me.hull + 1) & 3, (me.hull + 3) & 3]) {
        const nx = me.cell[0] + DIRS4[k][0], ny = me.cell[1] + DIRS4[k][1];
        if (!game.passable(nx, ny) || avoid.has(key(nx, ny)) || liners.some(r => shotDir(game, r.cell, [nx, ny]) >= 0)) continue;
        drive(me, k);
        return;
      }
    }
  }
```

sc38 replaces it with this block, once:

```js
  const lineStepEff = game.tick < 400 ? 2 : 1;
  if (lineStepEff > 0 && !shieldUp) {
    const liners = rivals.filter(r => cheb(r.cell, me.cell) <= lineStepEff && shotDir(game, r.cell, me.cell) >= 0);
    if (liners.length) {
      for (const k of [me.hull, (me.hull + 1) & 3, (me.hull + 3) & 3]) {
        const nx = me.cell[0] + DIRS4[k][0], ny = me.cell[1] + DIRS4[k][1];
        if (!game.passable(nx, ny) || avoid.has(key(nx, ny)) || liners.some(r => shotDir(game, r.cell, [nx, ny]) >= 0)) continue;
        drive(me, k);
        return;
      }
    }
  }
```

The candidate file does not contain `__lineStep2`, `__lineStep2Early`, `__lineStep2Late`, or `__lineStepTake`. The harness reads the liners the existing filter already built, after `drive` has queued the step, then the same return runs. On sc38 the counted block still uses `lineStepEff`. It does not substitute `P.lineStep`. It does not call `drive` again and it does not queue a command. `SC_LINESTEP_COUNT=0` skips the tally. The sc1 sidestep block in the harness is the published block, so the sc1 tally does not gain the tick split. The full-stream sc1 column below matches the published house column, so the new anchor did not move the measured sc1 outcomes.

`tank/runscript.js` is still the sc1 bytes. `poker/runscript.js` was not edited.

## Offline design

```
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc38.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

The run used `--workers 4` (the harness default) and `--out docs/tank/traces/sc38_2026-11-09/paired.json`. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side. `z` is 1.645. Shell wall time 149.617 seconds. The harness progress line reached 1600/1600 at 149s. Harness exit code 1, because its `pass` field requires the place upper bound to be strictly below 0. The measured upper bound is above 0, so that field is false. The dig bar is the same place bound (≤ 0), plus early-naked ≤ 120, faults 0, and a non-null lever.

A 2-seed prefix on the same stream, same workers, reached 16/16 at 2s. On that prefix the sc1 column was ammo-chase at ammo 1 = 46, `ammo === 1` queued 43, `aimOrWait` length 2 = 215 (430 wait commands), pre-star kit 118, and post-star kit at hp 2 = 178. Those are the prefix counts the sc36 record published for sc1. sc38 recorded 4 chebyshev-2 sidesteps before tick 400 and 0 from tick 400 on that prefix. The full stream is the measurement.

Maps were not re-pulled. `tank/scripted/engine/platform_maps.json` sha256 is `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, the same hash `FROZEN.json` records and the same hash the sc37 dig published. Both seats read that file. Replacing it would move the frozen board. The sc1 column matches the published house column, so the paired comparison stays on that board.

Early naked is the first death whose last decision before `deaths` increases has tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`. Faults are harness errors and fallbacks. The star-median kill is a median two below sc1. A null lever is 800 identical outcome rows, where an outcome row differs when place, stars, kills, deaths, early_naked, or stars_at_first_death differs.

## Result

| | sc38 | sc1 |
| --- | --- | --- |
| Mean place | 1.47125 | 1.4575 |
| Place delta (sc38 − sc1) | +0.01375 | |
| SE of the 200 seed means | 0.01738182460598328 | |
| Upper bound (mean + 1.645 × SE) | +0.0423431014768425 | |
| Early naked | 116/800 | 120/800 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Star median | 5 | 5 |
| Chebyshev-2 sidesteps, tick < 400 | 1102 | 0 |
| Chebyshev-2 sidesteps, tick ≥ 400 | 0 | 0 |

Place sums are 1177.0 and 1166.0. The match place sum is +11.0. The sum of the 200 seed means is 2.75, and the mean of those seed means is 0.01375. Early overlap is 106 both, 10 only sc38, 14 only sc1.

The sc1 column matches the published house column: place 1.4575, early 120/800, place-4 stars 1.75 on n=20, kinds ctrl 60 / field 69 / tier 71, cover attempts 8688, center ticks 557469/663500, path steps per `goFor` 53019/53019, threat-cast fires 1297, fire-band fires 1404, hurt-cast fires 84, shielded-line fires 11246, spawn-guard fires 228, shielded-dodge returns 953, `fireCd === 2` queued 5100, `ammo === 1` queued 3066, pre-star kit takes 7557, ammo-chase takes at ammo 1 are 3927, long ammo takes 239 (140 early and 99 late), long ammo refusals 0, `aimOrWait` length 2 is 36114 (72228 commands), post-star kit takes at hp 2 are 16135, naked sidesteps 1118, and chebyshev-2 sidesteps 0.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.0423431014768425. |
| Faults 0 | Hold. Errors 0, fallbacks 0. |
| Early naked ≤ 120 | Hold. 116 versus 120. |
| Non-null lever | Hold. 225 of 800 outcome rows differ. |
| Interesting: mean place ≤ sc1 and early ≤ 120, with early chebyshev-2 sidesteps > 0 and late chebyshev-2 sidesteps level with sc1 | No. Mean place is 1.47125 versus 1.4575. Early is 116. Early chebyshev-2 sidesteps are 1102 versus 0. Late chebyshev-2 sidesteps are 0 versus 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early naked > 120 | No. |
| Kill: star median −2 | No. Medians are 5 and 5. |
| Kill: errors | No. |
| Kill: null lever (identical 800/800) | No. |

**FAIL.** The place upper bound is above 0. Mean place is worse. Early naked is four matches under sc1, the star median is unchanged, there were no harness errors, and the lever is not null. The place kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc38_2026-11-09/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The tick gate is the only behaviour change. `P.lineStep` stays 1. Before tick 400 the filter radius is 2, so chebyshev-2 sidesteps at tick < 400 are 1102 versus 0. From tick 400 the filter radius is 1, so chebyshev-2 sidesteps at tick ≥ 400 are 0 versus 0. That late count is level with sc1. It is not the sc36 all-game count of 2200. `ammoSteps` stays 999, so long ammo takes are 234 versus 239 and long refusals stay 0 (early takes 138 versus 140, late takes 96 versus 99). The sc1 early-take count of 140 and the sc1 late-take count of 99 match the published house split of 239. `ammoAt` stays 1, so the ammo-chase count at ammo 1 is 3932 versus 3927. The sc1 count of 3927 matches the published house column. `fireAmmoMin` stays 1, so the ammo early count stays 0 on both sides (queued 3216 versus 3066, mismatch 0). The sc1 queued count of 3066 matches the published house column. `fireCdMax` stays 2, so the cadence early count stays 0 on both sides (queued 5113 versus 5100, mismatch 0). The sc1 queued count of 5100 matches the published house column. `waitTicks` stays 2, so `aimOrWait` waits of length 1 stay 0 on both sides (length 2 is 35059 versus 36114, commands 70118 versus 72228). The sc1 length-2 count of 36114 and the command count of 72228 match the published house column. `fireRange` stays 8.353, so the fire-band refused count stays 0 on both sides (fired 1405 versus 1404, mismatch 0). The sc1 fired count of 1404 matches the published house column. `hitFloor` stays 0.581, so the banked-floor counters stay 0 on both sides. `skipGuarded` stays 0, so the spawn-guard counters stay fired 223 versus 228, refused 0, and mismatch 0. The sc1 fire count of 228 matches the published house column. `skipShielded` stays 0, so shielded-line fires stay best equals fired (11263 versus 11246) and skipped stays 0. The sc1 fire count of 11246 matches the published house column. `dodge` and `dodgeShielded` stay 1, so shielded-dodge refused stays 0 and returns equal would (949 versus 953). The sc1 return count of 953 matches the published house column. `skillOnThreat` stays 1, so the threat-cast counters stay refused 0 and swallowed 0 (fired 1271 versus 1297). The sc1 fire count of 1297 matches the published house column. `threatLook` stays 14 and `threatR` stays 0.449, so the threat-look counters stay 0 and the threat-radius band stays 0 on both sides. `skillHp` stays 1 and `skillRivalD` stays 9.421, so the hp-2 counters stay 0 and the hurt-cast refused count stays 0 (fired 98 versus 84). Hurt-cast swallowed is 0 versus 0. The sc1 fire count of 84 matches the published house column. `skillLineR` stays 2, so the lined-cast mid counters stay 0. `approachR` stays 0, so approach fires stay 0. `stride` stays 1, so path steps per `goFor` stay 1 (51525/51525 versus 53019/53019) and path steps per `step` stay 1 (105236/105236 versus 107363/107363). The sc1 issue counts match the published house column. `starSteps` stays 27 and `starRace` stays 0. `lowRetreatHp` stays 0, so the ring-exit counters stay 0. `repairHp` stays 2, so post-star kit takes at hp 2 are 15631 versus 16135. The sc1 count of 16135 matches the published house column. `repairFirstHp` stays 1, so the pre-star kit count is 7194 versus 7557. The sc1 count of 7557 matches the published house column. `coverWait` stays 1. Bomb escape, the star route, the line step, the hold, the cover step, the kit lines, and the ammo box stay in the sc1 order.
- The sidestep counter is decision accounting. It counts `cheb` on the liners the existing filter already built, after `drive` has queued the step, and it splits the closest-distance-2 return by the `game.tick` that gate already reads. It does not search again and it does not rewrite the step. 800 of 800 sc1 rows have 0 chebyshev-2 sidesteps, early and late. The sc1 block does not write the early and late counters. Its existing `line_step_2` counter does run, and that total is 0, which is the published house column. sc38 records 1102 early sidesteps whose closest lined rival is at Chebyshev distance 2, and 573 of 800 sc38 rows are above 0 (227 are 0, maximum 7). sc38 records 0 late sidesteps of that kind on all 800 rows. Sidesteps that include any distance-2 liner are 1139 early and 0 late (584 sc38 rows above 0 early, 216 at 0, maximum 7). The 37-count gap between 1139 and 1102 is a sidestep whose liner set includes distance 2 and whose closest liner is closer than 2. All of that gap is in the early window. All naked sidesteps are 2200 versus 1118. sc1 has 588 rows above 0 (212 at 0, maximum 9). sc38 has 738 rows above 0 (62 at 0, maximum 12). The full-stream sc1 column matches the published house column, so the tally did not move the measured sc1 outcomes.
- Mean stars are 5.6875 versus 5.7475 (stored difference −0.05999999999999961). Mean kills are 4.0 versus 4.03 (stored difference −0.03000000000000025). Mean deaths are 1.3425 versus 1.31875 (stored difference 0.023749999999999938). Death totals are 1074 versus 1055. Kill totals are 3200 versus 3224. Lives are 1.6575 versus 1.68125 (stored difference −0.023749999999999938). Score is 26.69 versus 26.9475 (stored difference −0.2575000000000003). Stars at first death are 1.6702619414483821 on n=649 versus 1.6823899371069182 on n=636 (stored difference −0.012127995658536062). Ammo at first death is 2.0308166409861323 on n=649 versus 2.0770440251572326 on n=636 (stored difference −0.04622738417110028). Ammo at death is 2.0502793296089385 on n=1074 versus 2.0995260663507107 on n=1055 (stored difference −0.04924673674177216). Place-4 mean stars are 1.96 on n=25 versus 1.75 on n=20 (stored difference 0.20999999999999996). First-star mean tick is 207.84010152284264 on n=788 versus 209.3672172808132 on n=787 (stored difference −1.527115757970563). Early-naked `skillCd` mean is 50.5948275862069 on n=116 versus 52.30833333333333 on n=120 (stored difference −1.7135057471264332). The spans are 0 to 106 and 0 to 109. The minimum is 0 on both sides, so at least one early-naked death on each side has `skillCd` 0. `skillCd` at first death is 48.6286594761171 on n=649 versus 48.89622641509434 on n=636 (stored difference −0.2675669389772395). `skillCd` across deaths is 49.29422718808193 on n=1074 versus 48.90995260663507 on n=1055 (stored difference 0.38427458144686). Early-naked rate is 0.145 versus 0.15 (stored difference −0.0050000000000000044). The early-naked count is under sc1. The place-upper-bound kill fires. The star-median kill does not fire. The error kill does not fire. The null-lever kill does not fire.
- One hundred thirty-five seeds have a differing outcome row. Sixty-nine of those seeds have a nonzero place seed-mean. The place-point sum is +11.0 across 800 matches. The place sums are 1177.0 and 1166.0. The sum of the 200 seed means is 2.75, and the mean of those seed means is 0.01375. The SE of the seed means is 0.01738182460598328, so the upper bound is 0.0423431014768425. The point delta is +0.01375 and the bound is above 0. Early naked is four matches lower, 10 matches early only on sc38 and 14 early only on sc1, with 106 early on both, and that bar holds. Chebyshev-2 sidesteps before tick 400 are 1102 on sc38 and 0 on sc1. From tick 400 they are 0 on both sides. Mean kills are 4.0 versus 4.03 and mean deaths are 1.3425 versus 1.31875. Those are soft measures. That is not a cue to try another tick or another radius.
- Place differs on 93 matches. The signed match counts are −2 on 11 matches, −1 on 33, +1 on 37, +2 on 7, and +3 on 5. The positive match deltas sum to +66 and the negative match deltas sum to −55, and +66 − 55 = +11, the match place sum. The minimum seed-mean is −1.0. The maximum is +0.75. One hundred thirty-one seed-means are 0.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc38 records 549448 ticks inside the disk and 654496 alive ticks (share 0.8394978731726397). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.0006965503390408134). Cover-seek attempts are 7981 on sc38 and 8688 on sc1. Steps are 7965 and 8671. Lined-in-hold decisions are 57645 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is +0.016666666666666666 on 60 seeds. Field is +0.014492753623188406 on 69 seeds and tier is +0.01056338028169014 on 71 seeds. Weighted by those seed counts, 60 × 0.016666666666666666 + 69 × 0.014492753623188406 + 71 × 0.01056338028169014 is 2.75, the sum of the 200 seed means. Divided by 200 that is the pooled point delta 0.01375. The decision statistic is the pooled upper bound, and that bound is the kill.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Early naked is four matches lower, and sc38 took 1102 sidesteps whose closest lined rival was at Chebyshev distance 2 before tick 400, against 0 on sc1, then 0 such sidesteps from tick 400 on both sides. Mean place is worse and the place upper bound is above 0. That is the result. It does not open a next design.
