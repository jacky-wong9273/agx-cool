# Tank dig sc11 — soft second-life star reach (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, and #118–#122 were not merged.

`tank/scripted/candidates/sc11.js` is the live sc1 bytes plus `P.speech` `"sc11"` and one per-call star route cap. When `me.deaths >= 1` and `me.stars < 2`, `starStepsEff` is 36. Otherwise `starStepsEff` is `P.starSteps` (27). The star block uses `r.dist <= starStepsEff` and still reads `P.starRace`, which stays 0, so there is no rival-margin race. `holdR` stays 6. `approachR` stays 0. `starSteps` stays 27. The cast gates, `lowRetreatHp`, `lineStep`, `coverWait`, `earlyNoTrade`, `hitFloor`, and the fire block stay the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), or the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)).

## Why

sc1 caps a star route at 27 cells on every call (`starSteps` 27, `starRace` 0). Live last place is still the short star line (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, place 4 mean stars at first death 0.917; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the second-life rush (sc6: hold defer, `starRace` 1, route cap 45), the first-life race (sc7), the soft approach (sc8), and the banked center presses (sc9, sc10) already failed their own offline bars. This file is the post-death path budget only: after the first death, while the seat still has fewer than 2 stars, a star route of 28 to 36 cells is legal. Every other call keeps the 27-cell cap.

## Hypothesis

A seat places better if a call that reaches the star block with `deaths >= 1` and `stars < 2` accepts a route of length at most 36 instead of 27. Calls with `deaths === 0`, and calls that already have 2 or more stars, keep `P.starSteps` (27). The same change should leave the early-naked count no higher than sc1. It should not turn on a rival-margin race, defer the center hold, raise the stored `starSteps` parameter, or touch approach, cast gates, the retreat, the cover predicate, fire order, or `earlyNoTrade`.

## Exact delta

`tank/scripted/candidates/sc11.js`, sha256 `97f6887115390e4d2f184d89e0cbbb130d015fee2f088f3c3c6ff3b40f33bab2`, 17,914 bytes, commit `3df3feaed7cde5ac4b975d58161c85b210c83e62`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header, `P.speech`, and the star cap.

1. Header names sc11 and records the sc1 base hash.
2. `P.speech` is `"sc11"`.
3. Every other `P` value is the sc1 value, including `starSteps` 27, `starRace` 0, `starRaceMargin` -1, `holdR` 6, `approachR` 0, `lineStep` 1, `lowRetreatHp` 0, `coverWait` 1, `earlyNoTrade` 21, and `hitFloor` 0.581.
4. Per call, immediately before the star block: `starStepsEff = (me.deaths >= 1 && me.stars < 2) ? 36 : P.starSteps`.
5. The star test is `r.dist <= starStepsEff`. The next line is still the sc1 race line, `if (ok && P.starRace)`. With `P.starRace` at 0 that line does not reject a route.

```javascript
  const starStepsEff = (me.deaths >= 1 && me.stars < 2) ? 36 : P.starSteps;
  const star = pickup(game, 'star')[0];
  if (star) {
    const sc = cellOf(star);
    const r = route(me, game, me.cell, atCell(sc), avoid);
    let ok = !!r && r.dist <= starStepsEff;
    if (ok && P.starRace) ok = !rivals.some(rv => cheb(rv.cell, sc) + P.starRaceMargin < r.dist);
    if (ok) { step(me, r); return; }
  }
```

`r.dist` is the route's cell count, the same field sc1 compares with `P.starSteps`. The star block sits after bomb escape, dodge, the shot, the casts, the retreat block (`lowRetreatHp` 0), and the 1 hp kit. A call that returns earlier never reaches it. When `starStepsEff` equals `P.starSteps`, the test is the sc1 test. The inbound `holdR` line, the coverWait line, and the approach line (`approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc11.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 135 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The long-star share is a soft measure. It is the count of `onIdle` entries with `me.deaths >= 1` that step a star route whose length is in (27, 36], divided by the count of `onIdle` entries with `me.deaths >= 1`. The bridge increments the take on that same true branch, then calls `step`. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. The share is not a pass bar.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710` and on the sc6, sc7, sc8, sc9, and sc10 digs. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column from the sc2, sc4, sc5, sc6, sc7, sc8, sc9, and sc10 digs on this stream: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc11 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc11 is not higher than sc1.

Interesting signal, not a pass by itself: sc11 mean place better than sc1, or sc11 place-4 mean stars at least 0.3 above sc1, or sc11 mean `stars_at_first_death` above sc1.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc11 − sc1) > 0.
- Early-naked count of sc11 worse than sc1.
- Star median of sc11 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Mean place is slightly better than sc1. Early naked is tied with sc1. Faults are 0. The star median is unchanged. Stars at first death are unchanged. Place-4 mean stars are unchanged.

| | sc11 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.45625 | 1.4575 |
| Early naked | 120/800 (0.15) | 120/800 (0.15) |
| Mean stars | 5.7475 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.02625 | 4.03 |
| Mean deaths | 1.3175 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 20, mean stars 1.75 | 20, mean stars 1.75 |
| Post-death long star | 0.000052689418459361404 (7/132854) | 0 (0/132701) |

Place delta (sc11 − sc1) is **-0.00125**, SE 0.00125, upper bound **+0.0008062499999999999**. By table kind: ctrl −0.004166666666666667 (60 seeds, SE 0.004166666666666667), field 0 (69, SE 0), tier 0 (71, SE 0). The one nonzero seed delta is seed 185, mean −0.25, and it sits in ctrl. −0.25 / 200 = −0.00125. −0.00125 + 1.645 × 0.00125 is the stored upper bound.

The pooled long-star share is takes with route length in (27, 36] over `onIdle` entries that already have `deaths >= 1`. The unweighted mean of the per-match ratios, on the 635 matches a side that had at least one such entry, is 3.2167428922605806e-05 for sc11 and 0 for sc1. Share of all `onIdle` entries is 7/276579 = 2.5309224489205617e-05 for sc11 and 0/276426 for sc1. Approach fires are 0 on both sides because `approachR` is 0. sc1's long-star count is 0, which is the cap at 27.

798 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. Four matches stepped a long star route. Two of those still match sc1 on every recorded outcome field: seed 11 rotation 3 (1 take, place 2, stars 7) and seed 105 rotation 0 (1 take, place 2, stars 6). The other two differ:

- Seed 102 rotation 0. Place 3 on both sides. sc11 stars 2, kills 1, deaths 2. sc1 stars 1, kills 3, deaths 3. Early naked is true on both, and stars at first death are 0 on both. sc11 recorded 4 long-star takes.
- Seed 185 rotation 2. sc11 place 1, stars 7, kills 3, deaths 2. sc1 place 2, stars 8, kills 4, deaths 2. Early naked is false on both, and stars at first death are 1 on both. sc11 recorded 1 long-star take. This rotation is the whole place delta.

Recomputing place, stars, median, kills, early-naked, errors, fallbacks, the long-star share, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.0008062499999999999. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 120/800 versus 120/800. |
| Interesting: mean place better | Yes. 1.45625 versus 1.4575. Seed delta −0.00125. |
| Interesting: place-4 mean stars +0.3 | No. 1.75 versus 1.75 on n=20. The difference is 0. |
| Interesting: stars at first death up | No. 1.6823899371069182 versus 1.6823899371069182 on n=636. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 120 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

Rows: `docs/tank/traces/sc11_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The cap 36, and the gate `deaths >= 1` and `stars < 2`, were locked before the run. The file was not edited after commit `3df3fea`. This result does not open another cap, another star gate, a rival-margin race, or a hold change. It does not reopen sc6 (`starRace` 1, route cap 45, hold defer), sc7 (first-life race), or the sc9/sc10 banked press.
- `starStepsEff` replaces `P.starSteps` only on the star-length test. `P.starSteps` stays 27. `P.starRace` stays 0. The center block still uses `P.holdR` (6).
- The star block is after dodge, fire, the casts, the retreat, and the 1 hp kit. Calls that return earlier never see the longer cap. When deaths are 0, or stars are already at least 2, `starStepsEff` equals `P.starSteps` and the test is the sc1 test.
- The longer route was taken on 7 post-death calls out of 132854 (share 5.2689418459361404e-05). Four matches contain those takes. One rotation, seed 185 rotation 2, is the entire place movement: one place better on that rotation, seed mean −0.25, stream mean −0.00125. The SE of that single-seed movement is 0.00125, so the upper bound is +0.0008062499999999999. That bound is the fail. It is not a cue to retune the cap.
- Mean stars are 5.7475 versus 5.7475 (stored difference 0). Mean kills are 4.02625 versus 4.03 (stored difference −0.003750000000000142). Mean deaths are 1.3175 versus 1.31875 (stored difference −0.0012500000000001954). Lives are 1.6825 versus 1.68125 (stored difference 0.0012500000000001954). Score is 26.93875 versus 26.9475 (stored difference −0.0087500000000027). Stars at first death are 1.6823899371069182 on both sides (n=636).
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Place-4 means are 20 matches and 20 matches.
- The long-star share is a count of decision steps, not a place result. sc11's pooled share is 5.2689418459361404e-05. sc1's pooled share is 0.
