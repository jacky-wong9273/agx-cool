# Tank dig sc28 — no dodge while shielded (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). This agent did not merge parked PRs #125, #130, #131, #133, #134, #136, #139–#161, or #118–#122. The branch starts from `main` `9a14520911c29c510b535f9f65701d922523d68c` (the 04:47 HKT keep, PR #156).

`tank/scripted/candidates/sc28.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc28"`. `P.dodgeShielded` is 0. Every other `P` value is the sc1 value, including `dodge` 1, `skillOnThreat` 1, `threatLook` 14, `threatR` 0.449, `skipGuarded` 0, `skipShielded` 0, `skillRivalD` 9.421, `skillHp` 1, `skillLineR` 2, `fireRange` 8.353, `holdR` 6, `stride` 1, `hitFloor` 0.581, `earlyNoTrade` 21, `coverWait` 1, `lowRetreatHp` 0, `approachR` 0, and `starRace` 0. The dodge gate is the existing line. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)), the sc23 shell look-ahead of 22 (parked [PR #157](https://github.com/jacky-wong9273/agx-cool/pull/157)), the sc24 hurt-cast rival distance of 5 (parked [PR #158](https://github.com/jacky-wong9273/agx-cool/pull/158)), the sc25 threat-cast off (parked [PR #159](https://github.com/jacky-wong9273/agx-cool/pull/159)), the sc26 spawn-guard skip (parked [PR #160](https://github.com/jacky-wong9273/agx-cool/pull/160)), or the sc27 threat-radius edit (parked [PR #161](https://github.com/jacky-wong9273/agx-cool/pull/161)). Those families stay stopped. This file is a new family: dodge while the shield is up is off.

## Why

sc1's `dodgeShielded` is 1, so the existing gate calls `dodge()` while `me.effects.shield` is set. `dodge()` returns true when `incoming()` has an enemy shell and a perpendicular passable cell is free, and that return queues `drive()` and leaves `onIdle`. The shield is already up on that call. This file turns the existing flag off. With `dodgeShielded` at 0 the same gate calls `dodge()` only when the shield effect is down. It is a new family. It is the shield clause on the dodge line, separate from `threatR`, from `skillOnThreat`, and from `threatLook`.

The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), the double-step stride (sc21), the shorter fire range (sc22), the longer shell look (sc23), the tighter hurt-cast rival gate (sc24), threat-cast off (sc25), the spawn-guard skip (sc26), and the tighter threat radius (sc27) already closed their own offline measurements. Those files changed a different gate. This file does not. It changes the flag the existing dodge clause reads. `P.dodgeShielded` is 0. `dodge` stays 1. `threatR` stays 0.449. `threatLook` stays 14. `skillOnThreat` stays 1. The dodge function and the fire order stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if `dodgeShielded` is 0 and the existing gate leaves `dodge()` uncalled while the shield effect is up. The place upper bound of (sc28 − sc1) should be ≤ 0, faults should be 0, the early-naked count should be no higher than sc1, and the lever should be non-null (the 800 paired matches should not be identical). The same change should leave `dodge` at 1, `skillOnThreat` at 1, `threatLook` at 14, `threatR` at 0.449, `skipGuarded` at 0, `skipShielded` at 0, `skillRivalD` at 9.421, `skillHp` at 1, `skillLineR` at 2, `fireRange` at 8.353, `holdR` at 6, `stride` at 1, `hitFloor` at 0.581, `earlyNoTrade` at 21, `coverWait` at 1, `lowRetreatHp` at 0, `approachR` at 0, and `starRace` at 0, and it should leave `dodge()` on the sc1 bytes.

A better mean place, or shielded `dodge()` returns that fall to 0 while the place upper bound is ≤ 0, would be interesting. Neither is required to pass. A count of `dodge()` returns while `shieldUp` is a soft measure. On sc1 `dodgeShielded` is 1, so a true return while the shield is up is taken. On sc28 `dodgeShielded` is 0, so that return stays 0. Early-naked rate, deaths, and place among matches with at least 2 stars are soft measures too. An identical 800/800 outcome is a null lever and is a FAIL for tip purposes.

## Exact delta

`tank/scripted/candidates/sc28.js`, sha256 `ed47acc9f7e1af5972f607bed592089b12af6c08433a582390d714f9997d6c88`, 17,898 bytes, commit `a4916a5189a6855b6ba2c20e74fd5afd430323ee`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `dodgeShielded`.

1. Header names sc28 and records the sc1 base hash.
2. `P.speech` is `"sc28"`.
3. `P.dodgeShielded` is 0.
4. Every other `P` value is the sc1 value, including `dodge` 1, `threatLook` 14, `threatR` 0.449, `skillOnThreat` 1, `skillHp` 1, `skillRivalD` 9.421, `oneCast` 1, `fireRange` 8.353, `fireCdMax` 2, `skipGuarded` 0, `skipShielded` 0, `skillLineR` 2, `hitFloor` 0.581, `holdR` 6, `stride` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The gate that reads the parameter is the sc1 gate:

```javascript
  if (P.dodge && (P.dodgeShielded || !shieldUp) && dodge(me, game, avoid)) return;
```

`shieldUp` is `!!(me.effects && me.effects.shield)`. `dodge` stays 1, so an unshielded seat still calls `dodge()`. `dodge()` still returns false when `incoming()` is empty, and it still steps to the first perpendicular passable cell that `avoid` does not hold. Bomb escape, the fire list, the casts, the star block, the low-hp block (`lowRetreatHp` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc28.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 151.913121 seconds. The harness progress line reached 1600/1600 at 152s. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. The stored upper bound is above 0, so the harness field and the dig bar both fail. `verdict.json` is that table.

Maps were not re-pulled. `platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2` is the `33e31710` blob (git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, 32 maps). The sc1 column matches the published house column: place 1.4575, early naked 120/800, place-4 stars 1.75 on n=20, kinds ctrl 60 / field 69 / tier 71, cover attempts 8688, center ticks 557469/663500, path steps per `goFor` 53019/53019. Threat-cast fires are 1297, the fire-band fired count is 1404, the hurt-cast band fired count is 84, shielded-line fires are 11246, and spawn-guard fires are 228. Those sc1 totals match the published house column.

The shielded-dodge count is a soft measure. It sits in the same bridge replacement as the threat-look counter, so `SC_THREATLOOK_COUNT=0` skips it, and `SC_APPROACH_COUNT=0` skips every JavaScript counter. `__dodgeWould` copies `dodge()` without `drive()`: the same `incoming()` shell, then the first perpendicular passable cell that `avoid` does not hold. It does not queue a command. `dodgeShieldWould` increments when `shieldUp` is set and that dry read is true. `dodgeShieldReturns` increments when the existing gate returns true and `shieldUp` is set. `dodgeShieldRefused` increments when the dry read is true, `shieldUp` is set, and the gate does not call `dodge()`. `dodgeShieldMismatch` increments when the dry read and the `dodge()` return disagree. `dodgeReturns` increments on every true `dodge()` return. On sc1 `dodgeShielded` is 1, so a shielded dry hit is inside the gate: refused stays 0 and returns equals would. On sc28 `dodgeShielded` is 0, so a shielded dry hit is outside the gate: returns stays 0 and refused equals would.

| | sc28 | sc1 |
| --- | --- | --- |
| Mean place | 1.43 | 1.4575 |
| Place delta (sc28 − sc1) | −0.0275 | |
| SE | 0.02316032715159361 | |
| Upper bound | +0.010598738164371489 | |
| Star median | 5 | 5 |
| Early naked | 123/800 | 120/800 |
| Early-naked rate | 0.15375 | 0.15 |
| Errors / fallbacks | 0 / 0 | 0 / 0 |
| Mean kills | 4.0825 | 4.03 |
| Mean deaths | 1.2925 | 1.31875 |
| Death totals | 1034 | 1055 |
| Place among ≥2 stars | 1.3787061994609164 (n=742) | 1.4075067024128687 (n=746) |
| `dodge()` returns while shield up | 0 | 953 |
| Shielded dry hits | would 1188, refused 1188, mismatch 0 | would 953, returns 953, refused 0, mismatch 0 |

By kind: ctrl −0.07083333333333333 (60), field −0.021739130434782608 (69), tier +0.0035211267605633804 (71).

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.010598738164371489. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 123/800 versus 120/800. |
| Non-null lever | **Pass.** 457 of 800 outcome rows differ. 184 differ on place. |
| Interesting: mean place better | Yes. 1.43 versus 1.4575. Seed delta −0.0275. The place upper bound is still above 0. |
| Interesting: shielded `dodge()` returns 0 versus sc1 N, with place upper bound ≤ 0 | No. sc28 returns 0 and sc1 returns 953. The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 123 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |
| Kill: null lever (identical 800/800) | No. |

**FAIL.** The place upper bound is above 0, and early naked is three matches above sc1. Either kill is enough. The star median is unchanged, and there were no harness errors. The lever is not null: sc1 took 953 shielded dodges and sc28 took 0, and 457 outcome rows differ. Mean place is better and mean deaths are lower. Those are not the bars. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc28_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the shielded-dodge totals, the ≥2-star slice, and the seed-level upper bound from `paired.json` matches the summary. The recomputed upper bound equals the stored upper bound.

Early-naked flags: 100 matches are early on both sides, 23 are early only on sc28, and 20 are early only on sc1. 123 = 100 + 23. 120 = 100 + 20.

A 2-seed prefix (`--seeds 2 --min-seeds 2 --workers 4`) with counters off matched all 16 outcome rows of the counted prefix. On that prefix sc28 recorded would 14, returns 0, refused 14, mismatch 0, and sc1 recorded would 12, returns 12, refused 0, mismatch 0.

## Uncertainty

- The value 0 was locked before the run. The file was not edited after commit `a4916a5189a6855b6ba2c20e74fd5afd430323ee`. This result does not open another `dodgeShielded` value, a `dodge` change, a `threatR` change, a `threatLook` change, a `skillOnThreat` change, a `skipGuarded` change, a `skipShielded` change, a `skillHp` change, a `skillRivalD` change, a `skillLineR` change, a `fireRange` change, a `hitFloor` change, a hold change, a stride change, an approach change, a star-race change, an `earlyNoTrade` change, a retreat change, or a cover change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, sc21, sc22, sc23, sc24, sc25, sc26, or sc27.
- `P.dodgeShielded` is the only behaviour change. The gate stays `P.dodge && (P.dodgeShielded || !shieldUp) && dodge(...)`. `dodge` stays 1, so an unshielded seat still calls `dodge()`. `threatLook` stays 14 and `threatR` stays 0.449, so the threat-look counters stay 0 and the threat-radius band stays 0 on both sides. `skillOnThreat` stays 1, so the threat-cast counters stay refused 0 and swallowed 0. sc1 fired 1297, matching the published house column. sc28 fired 1262 on the changed trajectories. `skipGuarded` stays 0, so the spawn-guard counters stay refused 0 and mismatch 0. sc1 fired 228, matching the published house column. sc28 fired 249. `skipShielded` stays 0, so shielded-line fires stay best equals fired and skipped stays 0. sc1 fired 11246, matching the published house column. sc28 fired 11485. `skillHp` stays 1 and `skillRivalD` stays 9.421, so the hp-2 counters stay 0 and the hurt-cast refused count stays 0. sc1 fired 84, matching the published house column. sc28 fired 72. `skillLineR` stays 2, so the lined-cast mid counters stay 0. `fireRange` stays 8.353, so the fire-band refused count stays 0. sc1 fired 1404, matching the published house column. sc28 fired 1397. `hitFloor` stays 0.581, so the banked-floor counters stay 0. `approachR` stays 0, so approach fires stay 0. `stride` stays 1, so path steps per `goFor` stay 1 (54443/54443 versus 53019/53019) and path steps per `step` stay 1 (109284/109284 versus 107363/107363). The sc1 `goFor` issue count matches the published house column. Bomb escape, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The shielded-dodge counter is decision accounting. It classifies the gate the existing line already tested. The dry tally does not aim and does not step. The return tally reads the true return `dodge()` already produced. 953 decisions on sc1 had a shielded dry hit and did take the dodge. 1188 decisions on sc28 had a shielded dry hit and did not call `dodge()`. Mismatch is 0 on both sides. The 1188 refusals are sc28's own trajectory. They are not a paired copy of the 953 fires. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed 14 refusals on sc28 and 12 fires on sc1. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.8375 versus 5.7475 (stored difference +0.09000000000000075). Mean kills are 4.0825 versus 4.03 (stored difference +0.052499999999999325). Mean deaths are 1.2925 versus 1.31875 (stored difference −0.026250000000000107). Death totals are 1034 versus 1055. Lives are 1.7075 versus 1.68125 (stored difference +0.026250000000000107). Score is 27.3375 versus 26.9475 (stored difference +0.389999999999997). Stars at first death are 1.6730462519936204 on n=627 versus 1.6823899371069182 on n=636 (stored difference −0.00934368511329775). Ammo at first death is 2.017543859649123 on n=627 versus 2.0770440251572326 on n=636 (stored difference −0.05950016550810977). Ammo at death is 2.0628626692456478 on n=1034 versus 2.0995260663507107 on n=1055 (stored difference −0.036663397105062945). Place-4 mean stars are 2.2857142857142856 on n=14 versus 1.75 on n=20 (stored difference +0.5357142857142856). First-star mean tick is 207.60714285714286 on n=784 versus 209.3672172808132 on n=787 (stored difference −1.7600744236703463). Early-naked `skillCd` mean is 52.17886178861789 on n=123 versus 52.30833333333333 on n=120 (stored difference −0.1294715447154431). sc28 spans 0 to 109. sc1 spans 0 to 109. One of the sc28 early-naked deaths has `skillCd` 0, and one of the sc1 early-naked deaths does. `skillCd` at first death is 48.622009569377994 on n=627 versus 48.89622641509434 on n=636 (stored difference −0.27421684571634586). `skillCd` across deaths is 47.74371373307544 on n=1034 versus 48.90995260663507 on n=1055 (stored difference −1.1662388735596352). Early-naked rate is 0.15375 versus 0.15. Place among matches with at least 2 stars is 1.3787061994609164 on n=742 versus 1.4075067024128687 on n=746 (stored difference −0.028800502951952245). On the 723 matches where both sides have at least 2 stars, the match-level place delta is −0.024896265560165973. The equal-seed mean of those paired rotations, over all 200 seeds, is −0.02875, SE 0.023633785135532052, upper bound +0.010127576547950223. That slice is a soft measure. It is not a pass bar. None of those columns clears a kill on its own except the early-naked count. The place upper bound is its own kill. The early-naked kill fires. The star-median kill does not fire. The error kill does not fire. The null-lever kill does not fire.
- One hundred eleven seeds move. The place-point sum is −22.0 across 800 matches. The place sums are 1144.0 and 1166.0. The SE of the seed means is 0.02316032715159361, so the upper bound is +0.010598738164371489. The point delta is −0.0275 and the bound is above 0. The minimum seed-mean is −1.0 and the maximum is 1.0. Early naked is three matches higher, 23 matches early only on sc28 and 20 early only on sc1, and that bar fails. The gate refused 1188 shielded dodges on sc28 and took 953 on sc1. That is not a cue to turn the flag back on at another value, or to retune `dodge`.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc28 records 555235 ticks inside the disk and 663822 alive ticks (share 0.836421510585669). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.0037729129260114513). Cover-seek attempts are 8926 on sc28 and 8688 on sc1. Steps are 8911 and 8671. Lined-in-hold decisions are 57588 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is −0.07083333333333333 on 60 seeds. Field is −0.021739130434782608 on 69 seeds and tier is +0.0035211267605633804 on 71 seeds. Weighted by those seed counts, 60 × −0.07083333333333333 + 69 × −0.021739130434782608 + 71 × +0.0035211267605633804 is −5.5, the sum of the 200 seed means. Divided by 200 that is the pooled point delta −0.0275. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is better and the place upper bound is above 0, on a stream where the shielded dodge did fire on sc1 and did not fire on sc28. Early naked is three matches higher. That is the result. It does not open a next design.
