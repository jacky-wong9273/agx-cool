# Tank dig sc21 — double-step pathing stride 2 (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. agx.cool tank version 8 stays that hash.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, #149, #150, #151, #152, #153, and #118–#122 were not merged.

`tank/scripted/candidates/sc21.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc21"`. `P.stride` is 2. Every other `P` value is the sc1 value, including `holdR` 6, `approachR` 0, `starRace` 0, `starSteps` 27, `skillLineR` 2, `skillHp` 1, `coverWait` 1, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `lowRetreatHp` 0, and `lineStep` 1. The bytes after `// @@P_END` are the sc1 bytes. `step()` is the sc1 branch. It already reads `P.stride`. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)), the sc19 global hold of radius 5 (parked [PR #152](https://github.com/jacky-wong9273/agx-cool/pull/152)), or the sc20 lined-cast of radius 4 (parked [PR #153](https://github.com/jacky-wong9273/agx-cool/pull/153)). Those families stay stopped. This file is a new family: the pathing stride only.

## Why

sc1 queues one hull step per route (`stride` 1). Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), the hp-2 hurt-cast (sc18), the global hold of radius 5 (sc19), and the longer lined-cast (sc20) already failed their own offline bars.

Those files changed a different gate. This file does not. It changes the constant the existing `step()` branch reads. `P.stride` is 2. The cast path, the fire order, the hold, the approach, and the star cap stay the sc1 bytes.

## Hypothesis

A seat places better, or at least not worse, if each successful route queues two hull steps instead of one. The place upper bound of (sc21 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `holdR` at 6, `approachR` at 0, `starRace` at 0, `starSteps` at 27, `skillLineR` at 2, `skillHp` at 1, `coverWait` at 1, `hitFloor` at 0.581, `skipShielded` at 0, `earlyNoTrade` at 21, `lowRetreatHp` at 0, and `lineStep` at 1, and it should leave `step()` on the sc1 bytes.

A better mean place, or a lower time-to-first-star or a lower first Chebyshev-≤6 tick while the place upper bound is ≤ 0, or a place better by at least 0.05 among matches whose end stars are ≥ 2 on both sides, would be interesting. None of those is required to pass. Mean path-steps issued per successful `goFor` is a soft measure. On sc1 that mean is 1, because `drive` queues one `go`. On stride 2 the same branch queues one `go` per direction in the sliced path, so the expectation before the run was about 2.

## Exact delta

`tank/scripted/candidates/sc21.js`, sha256 `2e08c5eb25230a81f99ddbaa2d731e02e90ad5d3e676c5588e803e8e902f24ce`, 17,735 bytes, commit `c1dfaa40cce55966331e529c896fc3a986c9ef23`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `stride`.

1. Header names sc21 and records the sc1 base hash.
2. `P.speech` is `"sc21"`.
3. `P.stride` is 2.
4. Every other `P` value is the sc1 value, including `holdR` 6, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `skillLineR` 2, `skillHp` 1, `skillRivalD` 9.421, `skillOnThreat` 1, `oneCast` 1, `coverWait` 1, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The branch that reads the parameter is the sc1 branch:

```javascript
function step(me, r) {
  if (P.stride > 1) follow(me, r.dirs.slice(0, P.stride)); else drive(me, r.dir);
}
```

`drive(me, r.dir)` faces that direction and queues one `go`. `follow` turns onto each direction and queues one `go` per direction, and `follow` itself slices its argument to 5. `step` already slices to `P.stride` before that call, so stride 2 queues at most two `go` commands. `goFor` calls `step` after a route succeeds:

```javascript
function goFor(me, game, avoid, isGoal, limit, maxDist) {
  const r = route(me, game, me.cell, isGoal, avoid, limit);
  if (!r || (maxDist !== undefined && r.dist > maxDist)) return false;
  step(me, r);
  return true;
}
```

The star take calls `step` directly when the route is within `starSteps`:

```javascript
    if (ok) { step(me, r); return; }
```

`starRace` stays 0, so that gate does not filter the route. Bomb escape calls `follow(me, r.dirs)` on the full path and does not read `P.stride`. The lined sidestep and the dodge call `drive` and do not read `P.stride`. Those three callers stay one-step or full-path, the same as sc1.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc21.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 142.718 seconds (142.71782). The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The path-step count is a soft measure. The bridge inserts it on the existing `step` / `goFor` text. `__strideGoes` returns 1 when `stride` is not above 1, which is `drive`'s single `go`. When `stride` is above 1 it returns `r.dirs.slice(0, P.stride).slice(0, 5).length`, the same slices `step` and `follow` apply, and it does not call `go`. `goForIssues` increments on a successful `goFor` before the same `step` call. `stepIssues` increments inside `step`, so it includes the star take. `SC_STRIDE_COUNT=0` skips the insertion. `SC_APPROACH_COUNT=0` loads the file bytes with every JavaScript counter skipped. Neither counter queues a command. Neither is a pass bar.

`first_star_tick` is the match tick of `finish()` on which `stars` first becomes ≥ 1. `first_cheb6_tick` is the first start-of-tick hull cell whose Chebyshev distance to `size // 2` is ≤ 6, the same clock as the existing center-disk counter and before `finish()` moves the tank. Both are harness reads. They queue nothing. A match that never picks up a star stays out of the mean. Every match in this run entered the Chebyshev-6 square.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column, and it matches the sc1 column stored in the sc20 paired file on the same stream: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. Cover-seek attempts 8688, steps 8671, lined-in-hold decisions 57222, lined-in-hold move decisions 22198, lined-in-hold go ticks 22201, center ticks 557469 / 663500 (share 0.8401944235116805). That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side, workers 1) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, stars at first death, first-star tick, and first Chebyshev-6 tick. On that prefix the sc1 cover counters read attempts 95, steps 91, lined-in-hold decisions 604, move decisions 233, go ticks 233, which is the published prefix. The sc21 `goFor` mean on that prefix was 1.7795823665893271 and the sc1 mean was 1. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

`docs/tank/traces/sc1_params.json` is the sc1 parameter record the vendored scripted test compares with `render_sc` against `candidates/sc1.js`. It is not a product of this paired run.

## PASS

On the paired stream, all of:

- Upper bound of (sc21 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc21 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or time-to-first-star / first Chebyshev-≤6 tick down while the place upper bound is ≤ 0, or, among paired matches with end stars ≥ 2 on both sides, place better by at least 0.05.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc21 − sc1) > 0.
- Early-naked count of sc21 worse than sc1.
- Star median of sc21 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 133/800 on sc21 and 120/800 on sc1, so that bar fails too. Mean place is worse than sc1. Deaths are higher. Faults are 0. The star median is unchanged. The stride branch did fire: sc21 issued 1.7634059693977453 path steps per successful `goFor`, and sc1 issued 1.

| | sc21 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.75875 | 1.4575 |
| Early naked | 133/800 (0.16625) | 120/800 (0.15) |
| Mean stars | 5.61125 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 3.33125 | 4.03 |
| Mean deaths | 1.59375 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 42, mean stars 2.0 | 20, mean stars 1.75 |
| Path steps per `goFor` | 1.7634059693977453 (63040 / 35749) | 1 (53019 / 53019) |
| Mean first-star tick | 216.4320203303685 (n=787) | 209.3672172808132 (n=787) |
| Median first-star tick | 160 | 161 |
| Mean first Chebyshev-≤6 tick | 19.305 (n=800) | 19.1475 (n=800) |
| Median first Chebyshev-≤6 tick | 18 | 18 |

Place delta (sc21 − sc1) is **+0.30125**, SE 0.038839053126185935, upper bound **+0.36514024239257586**. By table kind: ctrl 0.425 (60 seeds, SE 0.07912391054756447), field 0.2644927536231884 (69, SE 0.056514087837646554), tier 0.2323943661971831 (71, SE 0.06583390623997776). The sum of the 200 seed-mean deltas is 60.25, and 60.25 / 200 is 0.30125. The sum of the 800 match place differences is 241.0. The place sums are 1407.0 and 1166.0.

1 of the 800 paired matches matches on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 799 matches differ on at least one of those fields. Place differs on 463 matches. 157 seeds have a nonzero seed-mean delta. The minimum seed-mean is −1.0 on seeds 157, 164, 185, and 199. The maximum is +1.75 on seeds 86 and 162.

Early-naked flags: 35 matches are early on both sides, 98 are early only on sc21, and 85 are early only on sc1. 133 = 35 + 98 and 120 = 35 + 85.

Among the 689 paired matches whose end stars are ≥ 2 on both sides, sc21 mean place is 1.6603773584905661 and sc1 mean place is 1.4005805515239478. The paired delta is **+0.25979680696661833**. That is worse, and it is not better by 0.05. The two sides do not select the same set: 47 matches finish at ≥ 2 stars only on sc21, 57 only on sc1, and 7 on neither. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687, the same count and place the sc19 and sc20 digs recorded for that sc1 slice on this stream. sc21's own ≥ 2 slice is 736 matches at mean place 1.673913043478261. The interesting bar uses the paired intersection, and this slice is not that bar.

The first-star mean is later on sc21, not earlier. The marginal means are 216.4320203303685 and 209.3672172808132 (stored difference +7.06480304955528). Medians are 160 and 161. 787 matches on each side record a star. The paired intersection is 774 matches, sc21 mean 215.05426356589146 and sc1 mean 208.60981912144703, delta **+6.444444444444429**. Thirteen matches record a star only on sc21 and thirteen only on sc1. The first Chebyshev-≤6 mean is 19.305 versus 19.1475 (stored difference +0.15749999999999886). Medians are 18 and 18. All 800 matches on each side enter that square. The place upper bound is above 0, so the interesting timing bar does not fire.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the path-step totals, the timing means, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.36514024239257586. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 133/800 versus 120/800. |
| Interesting: mean place better | No. 1.75875 versus 1.4575. Seed delta +0.30125. |
| Interesting: first-star or Chebyshev-≤6 tick down, with place upper bound ≤ 0 | No. First-star mean is later (+7.06480304955528). Chebyshev-≤6 mean is later (+0.15749999999999886). The place upper bound is above 0. |
| Interesting: end stars ≥ 2, place better by ≥ 0.05 | No. Paired delta +0.25979680696661833 on 689 matches. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 133 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and early naked is higher than sc1. The star median is unchanged, and there were no harness errors. Either kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc21_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 2 was locked before the run. The file was not edited after commit `c1dfaa40cce55966331e529c896fc3a986c9ef23`. This result does not open another stride, a `skillHp` change, a cast-path rewrite, a hold change, a cover rule, an approach change, an `earlyNoTrade` change, a floor change, a retreat change, a shield-filter change, or a star-cap change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, sc18, sc19, or sc20.
- `P.stride` is the only behaviour change. `step` stays the sc1 function. `goFor` stays the sc1 function. `starRace` stays 0. `starSteps` stays 27. `holdR` stays 6 and `coverWait` stays 1. `approachR` stays 0, so the approach line does not fire (approach fires 0 on both sides). `skillLineR` stays 2 and `skillHp` stays 1, so the mid-band lined-cast counters and the hp-2 cast counters stay 0 on both sides. Bomb escape, dodge, and the lined sidestep do not read `stride`.
- The path-step counter is decision accounting. It runs on the route `step` is about to queue, and the `go` lines inside `step` are the sc1 lines. 35749 successful `goFor` calls on sc21 issued 63040 steps. 27291 of those calls issued 2 steps and 8458 issued 1. 27291 × 2 + 8458 = 63040, and 27291 + 8458 = 35749. sc1 issued 53019 steps on 53019 calls, and its double count is 0. The star take is outside `goFor` and inside `step`. sc21 records 68092 `step` calls and 125159 steps (mean 1.8380867062209951), so the star take is 32343 calls, 62119 steps, 29776 of them doubles, mean 1.920631976007173. sc1's star take is 54344 calls of 1 step. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and that prefix already showed a `goFor` mean of 1.7795823665893271 on sc21 and 1 on sc1. The full-stream sc1 column matches the published house column, including the sc20 paired file's cover and center totals, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.61125 versus 5.7475 (stored difference −0.13624999999999954). Mean kills are 3.33125 versus 4.03 (stored difference −0.6987500000000004). Mean deaths are 1.59375 versus 1.31875 (stored difference +0.2749999999999999). Lives are 1.40625 versus 1.68125 (stored difference −0.2749999999999999). Score is 24.02875 versus 26.9475 (stored difference −2.918750000000003). Stars at first death are 1.5833333333333333 on n=684 versus 1.6823899371069182 on n=636 (stored difference −0.09905660377358494). Place-4 mean stars are 2.0 on n=42 versus 1.75 on n=20 (stored difference +0.25). None of those columns is a separate kill. The kills are the place upper bound and the early-naked count. The star-median kill does not fire.
- One hundred fifty-seven seeds move. The place-point sum is +241.0 across 800 matches. The SE of the seed means is 0.038839053126185935, so the upper bound is +0.36514024239257586. The point delta is positive and the bound is above 0. Early naked is higher, 98 matches early only on sc21 and 85 early only on sc1, and that bar fails. The two-step branch fired on 27291 `goFor` calls. That is not a cue to retune the stride.
- The existing Chebyshev-5 counter still ran. It is not a pass bar for this family. sc21 records 573384 ticks inside the disk and 691724 alive ticks (share 0.8289202051685354). sc1 records 557469 and 663500 (share 0.8401944235116805, stored difference −0.011274218343145126). Cover-seek attempts are 8978 on sc21 and 8688 on sc1. Steps are 8961 and 8671. Lined-in-hold decisions are 46967 and 57222. Lined-in-hold go ticks are 28093 and 22201. The sc1 attempt, step, decision, go-tick, and center totals match the sc20 paired file. Those counts are accounting.
- Ctrl's kind delta is +0.425 on 60 seeds. Field is +0.2644927536231884 on 69 seeds and tier is +0.2323943661971831 on 71 seeds. Every kind's point delta is positive. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is worse, early naked is worse, deaths are higher, kills are lower, and the place upper bound is above 0, on a stream where the two-step routes did run. The first-star mean is later and the Chebyshev-≤6 mean is later. That is the result. It does not open a next design.
