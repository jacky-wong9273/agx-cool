# Tank dig sc27 — tighter threat radius (not a tip)

**Verdict: PASS.** The pass is a tie. Do not tip MAIN. PA will TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). This agent did not merge parked PRs #125, #130, #131, #133, #134, #136, #139–#160, or #118–#122. The branch starts from `main` `9a14520911c29c510b535f9f65701d922523d68c` (the 04:47 HKT keep, PR #156).

`tank/scripted/candidates/sc27.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc27"`. `P.threatR` is 0.30. Every other `P` value is the sc1 value, including `skillOnThreat` 1, `threatLook` 14, `dodge` 1, `dodgeShielded` 1, `skipGuarded` 0, `skipShielded` 0, `skillRivalD` 9.421, `skillHp` 1, `skillLineR` 2, `fireRange` 8.353, `holdR` 6, `stride` 1, `hitFloor` 0.581, `earlyNoTrade` 21, `coverWait` 1, `lowRetreatHp` 0, `approachR` 0, and `starRace` 0. `incoming()` is the existing bound. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)), the sc23 shell look-ahead of 22 (parked [PR #157](https://github.com/jacky-wong9273/agx-cool/pull/157)), the sc24 hurt-cast rival distance of 5 (parked [PR #158](https://github.com/jacky-wong9273/agx-cool/pull/158)), the sc25 threat-cast off (parked [PR #159](https://github.com/jacky-wong9273/agx-cool/pull/159)), or the sc26 spawn-guard skip (parked [PR #160](https://github.com/jacky-wong9273/agx-cool/pull/160)). Those families stay stopped. This file is a new family: the threat box is tighter.

## Why

sc1's `incoming()` returns an enemy shell when a half-step on its path sits inside a square of radius `threatR` around this seat's cell center. The bound is the existing pair of strict comparisons, `|x - (cell + 0.5)| < threatR` and the same on `y`. sc1 uses `threatR` 0.449 and `threatLook` 14. A returned shell casts when `skillOnThreat` is 1 and `skillCd` is 0, and `dodge()` calls the same `incoming()` before it steps aside. Shells whose closest sample is inside 0.449 and outside 0.30 are the crossings this file is meant to stop answering. The cast stack, the terrain stack, the star-race stack, the soft approach, the banked presses, the post-death star cap, the longer early silence, both banked floors, the ring-exit, the shielded-fire skip, cover-wait off, the hp-2 hurt-cast, the global hold, the longer lined-cast, the double-step stride, the shorter fire range, the longer shell look, the tighter hurt-cast rival gate, threat-cast off, and the spawn-guard skip already failed their own offline bars. Those files changed a different gate. This file changes the radius the existing bound reads.

## Hypothesis

A seat places better, or at least not worse, if `threatR` is 0.30 and `incoming()` leaves out a shell whose miss is in (0.30, 0.449]. The place upper bound of (sc27 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `skillOnThreat` at 1, `threatLook` at 14, `dodge` at 1, `dodgeShielded` at 1, `skipGuarded` at 0, `skipShielded` at 0, `skillRivalD` at 9.421, `skillHp` at 1, `skillLineR` at 2, `fireRange` at 8.353, `holdR` at 6, `stride` at 1, `hitFloor` at 0.581, `earlyNoTrade` at 21, `coverWait` at 1, `lowRetreatHp` at 0, `approachR` at 0, and `starRace` at 0, and it should leave `incoming()` on the sc1 bytes.

A better mean place, or band triggers that fall while the place upper bound is ≤ 0, would be interesting. Neither is required to pass. A count of `incoming()` hits, threat-casts, and dodges whose shell miss is in (0.30, 0.449] is a soft measure. Early-naked rate and `skillCd` at death are soft measures too.

## Exact delta

`tank/scripted/candidates/sc27.js`, sha256 `a09eff93cc1ae391905ec393b7d9bded81bbe576385761a7d67a3c262044d405`, 17,806 bytes, commit `9fa52edd18fd28ec989a85b3f8a6bf8a3ed5b21a`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `threatR`.

1. Header names sc27 and records the sc1 base hash.
2. `P.speech` is `"sc27"`.
3. `P.threatR` is 0.30.
4. Every other `P` value is the sc1 value, including `threatLook` 14, `skillOnThreat` 1, `skillHp` 1, `skillRivalD` 9.421, `oneCast` 1, `dodge` 1, `dodgeShielded` 1, `fireRange` 8.353, `fireCdMax` 2, `skipGuarded` 0, `skipShielded` 0, `skillLineR` 2, `hitFloor` 0.581, `holdR` 6, `stride` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The bound that reads the parameter is the sc1 bound:

```javascript
function incoming(me, game) {
  for (const s of game.shells) {
    if (s.owner === me.seat) continue;
    const d = DIRS8[s.dir];
    for (let k = 0; k <= P.threatLook; k++) {
      const x = s.x + d[0] * k * 0.5, y = s.y + d[1] * k * 0.5;
      if (Math.abs(x - (me.cell[0] + 0.5)) < P.threatR && Math.abs(y - (me.cell[1] + 0.5)) < P.threatR) return s;
    }
  }
  return null;
}
```

The miss of a sample is the Chebyshev distance to the cell center, `max(|x - (cell + 0.5)|, |y - (cell + 0.5)|)`. The function returns the shell at the first `k` where that miss is strictly less than `P.threatR`. `threatLook` stays 14, so the loop still stops at 14. `skillOnThreat` stays 1, so a returned shell with `skillCd` 0 still calls `castSkill()`. `dodge` and `dodgeShielded` stay 1, so a returned shell still calls `dodge()`. Bomb escape, the fire list, the casts after the threat line, the star block, the low-hp block (`lowRetreatHp` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc27.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 152.263687 seconds. The harness progress line reached 1600/1600 at 152s. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. At an upper bound of 0 the harness field is false and the dig bar passes. `verdict.json` is that table.

Maps were not re-pulled. `platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2` is the `33e31710` blob (git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, 32 maps). The sc1 column matches the published house column: place 1.4575, early naked 120/800, place-4 stars 1.75 on n=20, kinds ctrl 60 / field 69 / tier 71, cover attempts 8688, center ticks 557469/663500, path steps per `goFor` 53019/53019. Threat-cast fires are 1297, the fire-band fired count is 1404, the hurt-cast band fired count is 84, shielded-line fires are 11246, and spawn-guard fires are 228. Those sc1 totals match the published house column.

The radius count is a soft measure. It sits in the same bridge replacement as the threat-look counter, so `SC_THREATLOOK_COUNT=0` skips it, and `SC_APPROACH_COUNT=0` skips every JavaScript counter. `__threatMissOf` walks the same half-steps as `incoming()` and returns the miss at the first `k` inside `P.threatR`. `__threatWide` walks those half-steps with the radius fixed at 0.449. Neither walk queues a command. A miss is in the band when it is in (0.30, 0.449]. `threatRWide` counts a wide miss in the band. `threatRSeen` counts an `incoming()` return whose miss is in the band. `threatRCasts` counts the existing `skillOnThreat` line when that miss is in the band and `useSkill()` will run, then calls the same `castSkill()`. `threatRDodges` counts a true `dodge()` return when that miss is in the band, then returns. `threatRRefused` counts a wide band miss that this file's radius leaves out. `threatRMismatch` counts a wide band miss that is inside `P.threatR` but was not returned. On sc1 the radius is 0.449, so a band miss is inside the bound. On sc27 the radius is 0.30, so a band miss is outside the bound.

| | sc27 | sc1 |
| --- | --- | --- |
| Mean place | 1.4575 | 1.4575 |
| Place delta (sc27 − sc1) | 0 | |
| SE | 0 | |
| Upper bound | 0 | |
| Star median | 5 | 5 |
| Early naked | 120/800 | 120/800 |
| Errors / fallbacks | 0 / 0 | 0 / 0 |
| Mean kills | 4.03 | 4.03 |
| Mean deaths | 1.31875 | 1.31875 |
| Band miss in (0.30, 0.449] | wide 0, hits 0, casts 0, dodges 0, refused 0, mismatch 0 | wide 0, hits 0, casts 0, dodges 0, refused 0, mismatch 0 |

By kind: ctrl 0 (60), field 0 (69), tier 0 (71).

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Pass.** 0 |
| Faults 0 | **Pass.** |
| Early-naked not worse than sc1 | **Pass.** 120 versus 120 |
| Star median down by 2 | No. Both medians are 5 |
| Any error | No |

**PASS.** The place upper bound is 0. Early naked is the same count. The star median is unchanged, and there were no harness errors. The mean place is the same, and the band counts are 0 on both sides, so the two interesting bars do not fire. Live sc1 stays the control until PA posts a TEST tip. This agent does not tip MAIN and does not post that TEST tip.

A 2-seed prefix (`--seeds 2 --min-seeds 2 --workers 4`) with counters off matched all 16 outcome rows of the counted prefix. On that prefix the band counts were 0 on both sides, and threat-cast fires were 15 on both sides.

Details below. Rows: `docs/tank/traces/sc27_2026-11-08/` (`paired.json`, `verdict.json`).

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the radius totals, and the seed-level upper bound from `paired.json` matches the summary. The recomputed upper bound equals the stored upper bound, 0.

All 800 paired matches match on every recorded field, including place, stars, kills, deaths, errors, fallbacks, early naked, stars at first death, `skillCd` at first death, `skillCd` across deaths, ammo, center ticks, and every soft counter. 0 matches differ. Place differs on 0 matches. The signed match deltas are empty. The place sums are 1166.0 and 1166.0. Stars, deaths, kills, stars at first death, and early naked differ on 0 matches. 0 seeds have a nonzero seed-mean. All 200 seed-means are 0. The minimum seed-mean is 0 and the maximum is 0.

Early-naked flags: 120 matches are early on both sides, 0 are early only on sc27, and 0 are early only on sc1. 120 = 120 + 0 on each side.

The band totals are 0 on both sides, so there is no match overlap to count. `threatRMismatch` is 0 on both sides.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Pass.** 0. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 120/800 versus 120/800. |
| Interesting: mean place better | No. 1.4575 versus 1.4575. Seed delta 0. |
| Interesting: band triggers down, with place upper bound ≤ 0 | No. Both sides record wide 0, hits 0, casts 0, and dodges 0. The place upper bound is 0. |
| Kill: place upper bound > 0 | No. |
| Kill: early-naked worse | No. 120 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**PASS.** The place upper bound is 0. Early naked is the same 120 matches, the star median is unchanged, and there were no harness errors. The file ties sc1 on this stream. No MAIN tip. PA will TEST tip. No follow-on design. Rows: `docs/tank/traces/sc27_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 0.30 was locked before the run. The file was not edited after commit `9fa52edd18fd28ec989a85b3f8a6bf8a3ed5b21a`. This result does not open another `threatR` value, a `threatLook` change, a `skillOnThreat` change, a `skipGuarded` change, a `skipShielded` change, a `skillHp` change, a `skillRivalD` change, a `skillLineR` change, a `fireRange` change, a `hitFloor` change, a hold change, a stride change, an approach change, a star-race change, an `earlyNoTrade` change, a retreat change, or a cover change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, sc21, sc22, sc23, sc24, sc25, or sc26.
- `P.threatR` is the only behaviour change. The bound stays `|x - (cell + 0.5)| < P.threatR` and the same on `y`, inside the existing `incoming()`. `threatLook` stays 14, so the threat-look counters stay 0. `skillOnThreat` stays 1, so the threat-cast counters stay fired 1297, refused 0, swallowed 0 on both sides, matching the published sc1 column. `skipGuarded` stays 0, so the spawn-guard counters stay fired 228, refused 0, best 228, mismatch 0 on both sides, matching the published sc1 column. `skipShielded` stays 0, so shielded-line fires stay 11246 and best stays 11246. `skillHp` stays 1 and `skillRivalD` stays 9.421, so the hp-2 counters stay 0 and the hurt-cast band is fired 84 with refused 0, matching the published sc1 column. `skillLineR` stays 2, so the lined-cast mid counters stay 0. `fireRange` stays 8.353, so the fire-band refused count stays 0 and the fired count stays 1404, matching the published sc1 column. `hitFloor` stays 0.581, so the banked-floor counters stay 0. `approachR` stays 0, so approach fires stay 0. `stride` stays 1, so path steps per `goFor` stay 1 (53019/53019 on both sides). `dodge` and `dodgeShielded` stay 1. Bomb escape, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The radius counter is decision accounting. It classifies the miss the existing bound already tests. The wide tally does not aim and does not dodge. The cast tally reads the gate `castSkill()` already uses. The dodge tally reads the true return `dodge()` already produced. 0 decisions on either side had a miss in (0.30, 0.449]. Mismatch is 0 on both sides. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- On this engine a platform shell is stored at a cell center (`ux = cell * 6 + 3`, so the observed `x` is `cell + 0.5`). `incoming()` then samples `k * 0.5` along `DIRS8`. From a cell center those samples sit at Chebyshev distance 0 or at least 0.5 from any cell center. A separate sweep of that predicate, outside the paired command, covered every cell-center start on a 21-map, all 8 directions, and every tank cell, with look 14 and radius 0.449: 1,555,848 samples, 21,728 returns of miss 0, and 0 returns in (0.30, 0.449]. Both radii accept miss 0 and reject a miss of 0.5, so the edit cannot change a return while shells stay on that grid. The paired `threatRWide` of 0 is the same fact on the shells the matches actually saw. A direct call of the same miss function does count a constructed miss of 0.40 as a band hit and does not count a miss of 0, so the 0 in the stream is the samples, not a counter that cannot increment.
- The soft band is open at 0.30. A miss of exactly 0.30 is an sc1 hit (`0.30 < 0.449`) and an sc27 miss (`0.30 < 0.30` is false), and it is outside (0.30, 0.449]. The paired rows match on every recorded field, so that endpoint did not separate the two files on this stream. The predicate is also strict at 0.449, so a miss of exactly 0.449 is a hit for neither file.
- Mean stars are 5.7475 versus 5.7475 (stored difference 0). Mean kills are 4.03 versus 4.03 (stored difference 0). Mean deaths are 1.31875 versus 1.31875 (stored difference 0). Death totals are 1055 versus 1055. Lives are 1.68125 versus 1.68125 (stored difference 0). Score is 26.9475 versus 26.9475 (stored difference 0). Stars at first death are 1.6823899371069182 on n=636 versus 1.6823899371069182 on n=636 (stored difference 0). Ammo at first death is 2.0770440251572326 on n=636 versus 2.0770440251572326 on n=636 (stored difference 0). Ammo at death is 2.0995260663507107 on n=1055 versus 2.0995260663507107 on n=1055 (stored difference 0). Place-4 mean stars are 1.75 on n=20 versus 1.75 on n=20 (stored difference 0). First-star mean tick is 209.3672172808132 on n=787 versus 209.3672172808132 on n=787 (stored difference 0). Early-naked `skillCd` mean is 52.30833333333333 on n=120 versus 52.30833333333333 on n=120 (stored difference 0). Both span 0 to 109. `skillCd` at first death is 48.89622641509434 on n=636 versus 48.89622641509434 on n=636 (stored difference 0). `skillCd` across deaths is 48.90995260663507 on n=1055 versus 48.90995260663507 on n=1055 (stored difference 0). Early-naked rate is 0.15 versus 0.15. None of those columns is a kill. The place upper bound is 0, so the place kill does not fire. The early-naked kill does not fire. The star-median kill does not fire. The error kill does not fire.
- Zero seeds move. The place-point sum is 0 across 800 matches. The SE of the seed means is 0, so the upper bound is 0. Early naked is the same 120 matches. The band recorded 0 hits, 0 casts, and 0 dodges on both sides. That is not a cue to try another radius.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc27 records 557469 ticks inside the disk and 663500 alive ticks (share 0.8401944235116805). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference 0). Cover-seek attempts are 8688 on both sides. Steps are 8671 on both sides. Lined-in-hold decisions are 57222 on both sides. Those sc1 totals match the published house accounting.
- Ctrl's kind delta is 0 on 60 seeds. Field is 0 on 69 seeds and tier is 0 on 71 seeds. Weighted by those seed counts the sum is 0, which is the sum of the 200 seed means. Divided by 200 that is the pooled point delta 0. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is the same and the place upper bound is 0, on a stream where the band count was 0 on both sides. That is the result. It passes the written bar as a tie. It does not open a next design.
