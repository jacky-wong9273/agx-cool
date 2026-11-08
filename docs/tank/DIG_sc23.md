# Tank dig sc23 — shell look-ahead 22 (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, #149, #150, #151, #152, #153, #154, #155, and #118–#122 were not merged.

`tank/scripted/candidates/sc23.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc23"`. `P.threatLook` is 22. Every other `P` value is the sc1 value, including `threatR` 0.449, `skillOnThreat` 1, `dodge` 1, `dodgeShielded` 1, `skillLineR` 2, `skillHp` 1, `fireRange` 8.353, `holdR` 6, `stride` 1, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `coverWait` 1, `lowRetreatHp` 0, `approachR` 0, and `starRace` 0. The look is the sc1 `incoming` loop. It reads `P.threatLook`. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)), the sc21 double-step of stride 2 (parked [PR #154](https://github.com/jacky-wong9273/agx-cool/pull/154)), or the sc22 fire range of 6 (parked [PR #155](https://github.com/jacky-wong9273/agx-cool/pull/155)). Those families stay stopped. This file is a new family: the shell look-ahead only.

## Why

sc1 treats an enemy shell as incoming when its path crosses the seat cell within the next `threatLook` 14 half-steps, inside radius `threatR` 0.449. That shell can cast `skillOnThreat` and can dodge. A shell whose first crossing is later than 14 is invisible to both. Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), the longer lined-cast (sc20), the double-step stride (sc21), and the shorter fire range (sc22) already failed their own offline bars.

Those files changed a different gate. This file does not. It changes the constant the existing `incoming` loop reads. `P.threatLook` is 22. `threatR` stays 0.449. `skillOnThreat` stays 1. `dodge` and `dodgeShielded` stay 1. The loop, the cast line, and the dodge line stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if that loop also sees a shell that first crosses the seat cell at half-step `k` in (14, 22], and the existing `skillOnThreat` cast and the existing dodge then run on that shell. The place upper bound of (sc23 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `threatR` at 0.449, `skillOnThreat` at 1, `dodge` at 1, `dodgeShielded` at 1, `skillLineR` at 2, `skillHp` at 1, `fireRange` at 8.353, `holdR` at 6, `stride` at 1, `hitFloor` at 0.581, `skipShielded` at 0, `earlyNoTrade` at 21, `coverWait` at 1, `lowRetreatHp` at 0, `approachR` at 0, and `starRace` at 0, and it should leave the `incoming` loop, the cast line, and the dodge line on the sc1 bytes.

A better mean place, or an early-naked count that is clearly down, or late-look casts and dodges that rise while the place upper bound is ≤ 0, would be interesting. None of those is required to pass. A count of `skillOnThreat` casts and of dodges whose returned shell first enters the look at `k` in (14, 22] is a soft measure. On sc1 that shell is not returned. On sc23 the same predicate can cast and can dodge.

## Exact delta

`tank/scripted/candidates/sc23.js`, sha256 `8a6716a60bc4415348289b0e8d815a247e8ef2f9f7abdf68143b1292610fc8ce`, 17,795 bytes, commit `45a9380c0b61597c2a64b4cc871223fe7f7e93b1`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `threatLook`.

1. Header names sc23 and records the sc1 base hash.
2. `P.speech` is `"sc23"`.
3. `P.threatLook` is 22.
4. Every other `P` value is the sc1 value, including `threatR` 0.449, `skillOnThreat` 1, `skillHp` 1, `skillRivalD` 9.421, `oneCast` 1, `dodge` 1, `dodgeShielded` 1, `fireRange` 8.353, `fireCdMax` 2, `hitFloor` 0.581, `skipShielded` 0, `holdR` 6, `stride` 1, `skillLineR` 2, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `coverWait` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The loop that reads the parameter is the sc1 loop:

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

`k` is a half-step. `threatR` stays 0.449, so the crossing test is unchanged. The callers stay the sc1 lines: `skillOnThreat` casts when that return is non-null and `skillCd === 0`, and `dodge` sidesteps that same return when `dodge` is on. With `threatLook` at 22 the loop bound is `k <= 22`. There is no second threat path.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc23.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 146.817 seconds (146.81678537799996). The harness progress line reached 1600/1600 at 147s. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The threat-look count is a soft measure. The bridge classifies the shell `incoming` already returned. `__threatFirstK` scans the same crossing predicate from `k = 0` through `k = 22` and keeps the first hit. `threatLookSeen` increments when that first `k` is in (14, 22]. `threatLookCasts` increments on the existing `skillOnThreat` condition for that same shell, then calls the same `castSkill()`. `threatLookDodges` increments when the existing `dodge()` call returns true for that same shell, then returns. `SC_THREATLOOK_COUNT=0` skips the insertion. `SC_APPROACH_COUNT=0` loads the file bytes with every JavaScript counter skipped. The counter does not queue a command. It is not a pass bar. On sc1, `threatLook` is 14, so a shell whose first crossing is past 14 is not returned. On sc23, `threatLook` is 22, so that shell can be returned.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, ammo at first death 2.0770440251572326 on n=636, ammo at death 2.0995260663507107 on n=1055, table kinds ctrl 60 / field 69 / tier 71. Cover-seek attempts are 8688 and steps are 8671. Lined-in-hold decisions are 57222. Center ticks are 557469/663500. Path steps per `goFor` are 1 (53019/53019). First-star mean tick is 209.3672172808132 on n=787. First Chebyshev-≤6 mean tick is 19.1475 on n=800. Threat-look seen, casts, and dodges are 0. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream, workers 1, was also run with `SC_APPROACH_COUNT=0`, which loads the candidate and the reference with every JavaScript counter skipped. All 16 outcome rows matched the counted run on place, stars, kills, deaths, errors, fallbacks, early naked, stars at first death, ammo at first death, lives, and score. On that prefix the sc1 cover counters read attempts 95, steps 91, lined-in-hold decisions 604, move decisions 233, go ticks 233, which is the published prefix. The sc1 fire-band count on that prefix was 21 fired and 0 refused. The sc23 threat-look count on that prefix was 1 seen, 0 casts, and 1 dodge. The sc1 count was 0, 0, and 0. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

`docs/tank/traces/sc1_params.json` is the sc1 parameter record the vendored scripted test compares with `render_sc` against `candidates/sc1.js`. It is not a product of this paired run.

## PASS

On the paired stream, all of:

- Upper bound of (sc23 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc23 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or early-naked clearly down, or late-look casts and dodges up while the place upper bound is ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc23 − sc1) > 0.
- Early-naked count of sc23 worse than sc1.
- Star median of sc23 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. The place point delta is 0. Early naked is 120/800 on both sides, so that bar passes. Mean place is the same as sc1. Faults are 0. The star median is unchanged. The late look did separate: sc23 saw 30 shells with first `k` in (14, 22], cast on 9 of them, and dodged on all 30. sc1 saw 0, cast 0, and dodged 0.

| | sc23 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.4575 | 1.4575 |
| Early naked | 120/800 (0.15) | 120/800 (0.15) |
| Mean stars | 5.75125 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.03875 | 4.03 |
| Mean deaths | 1.3225 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 18, mean stars 1.6666666666666667 | 20, mean stars 1.75 |
| Ammo at first death | 2.072213500784929 (n=637) | 2.0770440251572326 (n=636) |
| Ammo at death | 2.0982986767485823 (n=1058) | 2.0995260663507107 (n=1055) |
| Late-look shells, first k in (14, 22] | 30 seen, 9 casts, 30 dodges | 0 seen, 0 casts, 0 dodges |

Place delta (sc23 − sc1) is **0.0**, SE 0.006630976492661632, upper bound **+0.010907956330428386**. By table kind: ctrl 0.0125 (60 seeds, SE 0.01384054675449192), field −0.0036231884057971015 (69, SE 0.00964628259389033), tier −0.007042253521126761 (71, SE 0.011182399159107539). The sum of the 200 seed-mean deltas is 0.0. The sum of the 800 match place differences is 0.0. The place sums are 1166.0 and 1166.0.

779 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 21 matches differ on at least one of those fields. Place differs on 10 matches. 9 seeds have a nonzero seed-mean delta. The minimum seed-mean is −0.75 on seed 48. The maximum is +0.75 on seed 81. The other nonzero seed-means are −0.5 on seed 160, −0.25 on seeds 158 and 179, and +0.25 on seeds 12, 42, 63, and 66. The other 191 seed-means are 0.

Early-naked flags: 120 matches are early on both sides, 0 are early only on sc23, and 0 are early only on sc1. 120 = 120 + 0 and 120 = 120 + 0.

Among the 746 paired matches whose end stars are ≥ 2 on both sides, sc23 mean place is 1.4075067024128687 and sc1 mean place is 1.4075067024128687. The paired delta is **0.0**. The two sides select the same set: 0 matches finish at ≥ 2 stars only on sc23, 0 only on sc1, and 54 on neither. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687, the same count and place the sc22 dig recorded for that sc1 slice on this stream. sc23's own ≥ 2 slice is the same 746 matches at the same place. The interesting bar uses the place upper bound, and this slice is not that bar.

The 30 late-look sightings sit on 29 matches. Seed 46 rotation 1 has two. Every one of the 30 was dodged. Nine were also cast: seed 40 rotation 2, seed 41 rotation 1, seed 46 rotation 0, seed 46 rotation 1 (1 cast out of 2 sightings), seed 66 rotation 3, seed 81 rotation 2, seed 115 rotation 1, seed 144 rotation 1, and seed 160 rotation 0. The cast line requires `skillCd === 0`, so the other 21 sightings did not cast. All 10 matches whose place differs from sc1 have a late-look sighting. 19 late-look matches keep the same place.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the threat-look totals, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.010907956330428386. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 120/800 versus 120/800. |
| Interesting: mean place better | No. 1.4575 versus 1.4575. Seed delta 0.0. |
| Interesting: early-naked clearly down | No. 120 versus 120. |
| Interesting: late-look casts and dodges up, with place upper bound ≤ 0 | No. Casts 9 versus 0 and dodges 30 versus 0. The place upper bound is above 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 120 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0. Early naked is tied with sc1, the star median is unchanged, and there were no harness errors. The place kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc23_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 22 was locked before the run. The file was not edited after commit `45a9380c0b61597c2a64b4cc871223fe7f7e93b1`. This result does not open another look-ahead, a `threatR` change, a `skillOnThreat` change, a dodge change, a `skillLineR` change, a `skillHp` change, a `fireRange` change, a `hitFloor` change, a hold change, a stride change, an approach change, a star-race change, an `earlyNoTrade` change, a retreat change, a cover change, or a skip-flag change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, sc20, sc21, or sc22.
- `P.threatLook` is the only behaviour change. The loop stays `for (let k = 0; k <= P.threatLook; k++)` with the same radius test. `threatR` stays 0.449. `skillOnThreat` stays 1 and still casts only when `skillCd === 0`, one cast per call. `dodge` stays 1 and `dodgeShielded` stays 1, so the sidestep still runs while the shield is up. `fireRange` stays 8.353, so the fire-band counter stays a fired count on both sides (1415 versus 1404, refused 0, mismatch 0). `hitFloor` stays 0.581, so the banked-floor counters stay 0 on both sides. `approachR` stays 0, so the approach line does not fire (approach fires 0 on both sides). `stride` stays 1, so path steps per `goFor` stay 1 on both sides (53197/53197 versus 53019/53019). `skillLineR` stays 2 and `skillHp` stays 1, so the mid-cast and hp-2 counters stay 0. Bomb escape, the star route, the line step, the hold, the cover step, the kit, and the ammo box stay in the sc1 order.
- The threat-look counter is decision accounting. It classifies the shell the existing `incoming` call already returned, and the cast and dodge tallies sit on those existing branches. 30 sightings on sc23 had a first crossing in (14, 22], and all 30 were dodged. 9 of the 30 also cast. sc1 returned no such shell, so its three counts are 0. 29 paired matches have at least one such sighting on sc23, and none on sc1. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed 1 dodge on sc23 and 0 on sc1. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.75125 versus 5.7475 (stored difference +0.003750000000000142). Mean kills are 4.03875 versus 4.03 (stored difference +0.008750000000000036). Mean deaths are 1.3225 versus 1.31875 (stored difference +0.00374999999999992). Lives are 1.6775 versus 1.68125 (stored difference −0.00374999999999992). Score is 26.97375 versus 26.9475 (stored difference +0.026249999999997442). Stars at first death are 1.6875981161695448 on n=637 versus 1.6823899371069182 on n=636 (stored difference +0.005208179062626606). Ammo at first death is 2.072213500784929 on n=637 versus 2.0770440251572326 on n=636 (stored difference −0.0048305243723034685). Ammo at death is 2.0982986767485823 on n=1058 versus 2.0995260663507107 on n=1055 (stored difference −0.0012273896021284258). Place-4 mean stars are 1.6666666666666667 on n=18 versus 1.75 on n=20 (stored difference −0.08333333333333326). First-star mean tick is 209.42312579415503 on n=787 versus 209.3672172808132 on n=787 (stored difference +0.055908513341819344). None of those columns is a separate kill. The kill is the place upper bound. The early-naked kill does not fire. The star-median kill does not fire.
- Nine seeds move. The place-point sum is 0.0 across 800 matches. The SE of the seed means is 0.006630976492661632, so the upper bound is +0.010907956330428386. The point delta is 0 and the bound is above 0. Early naked is tied, 0 matches early only on either side, and that bar passes. The late look cast 9 times and dodged 30 times on sc23, and did neither on sc1. That is not a cue to retune the look.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc23 records 557865 ticks inside the disk and 664143 alive ticks (share 0.8399772338186204). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.0002171896930600603). Cover-seek attempts are 8669 on sc23 and 8688 on sc1. Steps are 8652 and 8671. Lined-in-hold decisions are 57279 and 57222. The sc1 attempt, step, and lined-in-hold totals match the published house accounting. Those counts are accounting.
- Ctrl's kind delta is +0.0125 on 60 seeds. Field is −0.0036231884057971015 on 69 seeds and tier is −0.007042253521126761 on 71 seeds. Weighted by those seed counts, 60 × 0.0125 + 69 × −0.0036231884057971015 + 71 × −0.007042253521126761 is 0.0, the pooled point delta. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is tied and the place upper bound is above 0, on a stream where the late shells did cast and did dodge. Early naked is tied, and that bar passes. That is the result. It does not open a next design.
