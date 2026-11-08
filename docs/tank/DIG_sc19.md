# Tank dig sc19 — global ungated holdR 5 (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, #149, #150, #151, and #118–#122 were not merged.

`tank/scripted/candidates/sc19.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc19"`. `P.holdR` is 5. Every other `P` value is the sc1 value, including `coverWait` 1, `approachR` 0, `lowRetreatHp` 0, `hitFloor` 0.581, `skipShielded` 0, `skillHp` 1, `earlyNoTrade` 21, `starRace` 0, `starSteps` 27, and `lineStep` 1. The center block is the sc1 block. It reads `P.holdR`. There is no `holdEff` assignment and no per-call star or hp gate. The bytes after `// @@P_END` are the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)), or the sc18 hp-2 hurt-cast (parked [PR #151](https://github.com/jacky-wong9273/agx-cool/pull/151)). Those families stay stopped.

## Why

sc1 holds anywhere within Euclidean 6 of the floored center (`holdR` 6). Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11), the longer early silence (sc12), both banked floors (sc13, sc14), the ring-exit (sc15), the shielded-fire skip (sc16), cover-wait off (sc17), and the hp-2 hurt-cast (sc18) already failed their own offline bars.

sc9 and sc10 tightened the hold only on a banked call (`holdEff` 4 when stars and hp were both high) and left every other call on radius 6. This file does not add that overlay. It changes the constant. `P.holdR` is 5 on every call that reaches the center block, including a call that has not banked stars.

## Hypothesis

A seat places better, or at least not worse, if the center hold is Euclidean radius 5 on every call that reaches it, with no star gate and no hp gate. The place upper bound of (sc19 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `coverWait` at 1, `approachR` at 0, `starRace` at 0, `starSteps` at 27, `hitFloor` at 0.581, `skipShielded` at 0, `skillHp` at 1, `earlyNoTrade` at 21, `lowRetreatHp` at 0, and `lineStep` at 1, and it should leave the cast path and the fire order on the sc1 bytes.

A better mean place, or a higher share of alive ticks inside Chebyshev 5 of center while the place upper bound is ≤ 0, or a mean place better by at least 0.05 among matches that finish with at least 2 stars on both sides, would be interesting. None of those is required to pass.

## Exact delta

`tank/scripted/candidates/sc19.js`, sha256 `b4c4ed87bd2579fa0d3d263dcfda14aae36d646116613ddd5262d88cab642560`, 17,725 bytes, commit `aa1d57372cc24f13b01e13b93e7fee722dab9103`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the 37 `P` fields differs only in `speech` and `holdR`.

1. Header names sc19 and records the sc1 base hash.
2. `P.speech` is `"sc19"`.
3. `P.holdR` is 5.
4. Every other `P` value is the sc1 value, including `coverWait` 1, `approachR` 0, `approachCenterR` 4.44, `approachHpMin` 2, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `hitFloor` 0.581, `skipShielded` 0, `skillHp` 1, `earlyNoTrade` 21, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The center block that reads the parameter is the sc1 block:

```javascript
  const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];
  if (dist(me.cell, c) > P.holdR) { if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR)) return; }
  else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {
    if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR && !lined(game, rivals, x, y), 200)) return;
  }
  aimOrWait(me, game, t);
```

`c` is the floored center. `dist` is `Math.hypot`, Euclidean, the same function sc1 uses. With `holdR` at 5 the inbound test and its `goFor` goal are radius 5. `coverWait` stays 1. Its goal still reads `P.holdR`, so that search disk is radius 5 as well. There is no second radius and no `holdEff`. The block sits after bomb escape, dodge, the shot, the casts, the retreat block (`lowRetreatHp` 0), the 1 hp kit, the star, the line step, the repair kit, the ammo box, and the approach line (`approachR` 0). A call that returns earlier never reaches it.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc19.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 140.087 seconds (140.087450591). The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The Chebyshev-5 share is a soft measure. It is the count of alive start-of-tick hull cells whose Chebyshev distance to `size // 2` is at most 5, divided by the count of alive start-of-tick cells. On these maps `size // 2` is cell `[10, 10]`, the same floor of center the hold uses. The cell is `Tank.cell`, the cell the observation reports. The count runs in `harness.play` after commands are queued and before `Match.finish` moves the hull. It does not change a command. `SC_APPROACH_COUNT=0` loads the file bytes with the JavaScript counters skipped. The Python counter still runs, and it is not a pass bar.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the sc1 cover counters read attempts 95, steps 91, lined-in-hold decisions 604, move decisions 233, go ticks 233, which is the published prefix. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

`docs/tank/traces/sc1_params.json` is the sc1 parameter record the vendored scripted test compares with `render_sc` against `candidates/sc1.js`. It is not a product of this paired run.

## PASS

On the paired stream, all of:

- Upper bound of (sc19 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc19 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or the Chebyshev-5 share higher while the place upper bound is ≤ 0, or, among matches with end stars ≥ 2 on both sides, mean place better by at least 0.05.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc19 − sc1) > 0.
- Early-naked count of sc19 worse than sc1.
- Star median of sc19 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 130/800 on sc19 and 120/800 on sc1, so that bar fails too. Mean place is better than sc1. The Chebyshev-5 share is lower than sc1. Faults are 0. The star median is unchanged.

| | sc19 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.44 | 1.4575 |
| Early naked | 130/800 (0.1625) | 120/800 (0.15) |
| Mean stars | 6.0125 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 3.9675 | 4.03 |
| Mean deaths | 1.39125 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 20, mean stars 1.75 | 20, mean stars 1.75 |
| Alive ticks with Chebyshev ≤ 5 | 546176 / 653830 (0.8353486380251748) | 557469 / 663500 (0.8401944235116805) |

Place delta (sc19 − sc1) is **−0.0175**, SE 0.036254873177901596, upper bound **+0.04213926637764812**. By table kind: ctrl 0.04583333333333333 (60 seeds, SE 0.08093112495707276), field −0.09420289855072464 (69, SE 0.055854367707756834), tier 0.0035211267605633804 (71, SE 0.05271620179081066). The sum of the 200 seed-mean deltas is −3.5, and −3.5 / 200 is −0.0175. The sum of the 800 match place differences is −14.0. The place sums are 1152.0 and 1166.0.

4 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 796 matches differ on at least one of those fields. Place differs on 361 matches. 154 seeds have a nonzero seed-mean delta. The extreme seed means are seed 61 at −1.5 and seed 9 at +1.5.

Early-naked flags: 27 matches are early on both sides, 103 are early only on sc19, and 93 are early only on sc1. 130 = 27 + 103 and 120 = 27 + 93.

Among the 706 paired matches whose end stars are ≥ 2 on both sides, sc19 mean place is 1.385269121813031 and sc1 mean place is 1.3923512747875355. The paired delta is **−0.00708215297450443**. That is better, and it is short of 0.05. The two sides do not select the same set: 44 matches finish at ≥ 2 stars only on sc19, 40 only on sc1, and 10 on neither. sc1's own ≥ 2 slice is 746 matches at mean place 1.4075067024128687, the same count and place the sc9 dig recorded for that sc1 slice on this stream. sc19's own ≥ 2 slice is 750 matches at mean place 1.3893333333333333. The interesting bar uses the paired intersection.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the Chebyshev-5 share, the end-star slice, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.04213926637764812. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 130/800 versus 120/800. |
| Interesting: mean place better | Yes, as a point. 1.44 versus 1.4575. Seed delta −0.0175. The upper bound is above 0, so this is not a pass. |
| Interesting: Chebyshev ≤ 5 share up, with place upper bound ≤ 0 | No. Share 0.8353486380251748 versus 0.8401944235116805 (stored difference −0.004845785486505716). The place upper bound is above 0. |
| Interesting: end stars ≥ 2 on both sides, mean place better by ≥ 0.05 | No. Delta −0.00708215297450443 on n=706. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 130 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and early naked is higher than sc1. The star median is unchanged, and there were no harness errors. Either kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc19_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 5 was locked before the run. The file was not edited after commit `aa1d57372cc24f13b01e13b93e7fee722dab9103`. This result does not open another hold radius, a `holdEff` overlay, a cast-path rewrite, a cover rule, an approach change, an `earlyNoTrade` change, a floor change, a retreat change, a shield-filter change, or a star-cap change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, sc17, or sc18.
- `P.holdR` is the only behaviour change. `dist` stays Euclidean. `coverWait` stays 1, and its goal still reads `P.holdR`, so the unlined search disk is radius 5 because the constant is 5. `approachR` stays 0, so the approach line does not fire (approach counters 0 on both sides). `skillHp` stays 1, so the hp-2 cast counters stay 0 on both sides. Bomb escape, dodge, a lined shot, the casts, the star route, the line step, the kit, and the ammo box still return before the center block. The order of those calls is the sc1 order.
- The Chebyshev counter is decision accounting along each side's own path. It is not a place result. sc19 records 546176 ticks inside the disk and 653830 alive ticks. sc1 records 557469 and 663500. The 2-seed prefix matched the uncounted JavaScript file on all 16 outcome rows, and the Python counter was the same on that prefix with the JavaScript counters off. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 6.0125 versus 5.7475 (stored difference +0.26500000000000057). Mean kills are 3.9675 versus 4.03 (stored difference −0.06250000000000044). Mean deaths are 1.39125 versus 1.31875 (stored difference +0.07250000000000001). Lives are 1.60875 versus 1.68125 (stored difference −0.07250000000000001). Score is 27.145 versus 26.9475 (stored difference +0.197499999999998). Stars at first death are 1.7151607963246553 on n=653 versus 1.6823899371069182 on n=636 (stored difference +0.03277085921773715). Place-4 mean stars are 1.75 on n=20 versus 1.75 on n=20 (stored difference 0.0). None of those columns is a separate kill. The kills are the place upper bound and the early-naked count. The star-median kill does not fire.
- One hundred fifty-four seeds move. The place-point sum is −14.0 across 800 matches. The SE of the seed means is 0.036254873177901596, so the upper bound is +0.04213926637764812. The point delta is negative and the bound is still above 0. Early naked is higher, 103 matches early only on sc19 and 93 early only on sc1, and that bar fails. It is not a cue to retune the radius.
- The hold test is Euclidean and the soft share is Chebyshev. A cell can sit inside Euclidean 6 and inside Chebyshev 5, and a tighter Euclidean disk can raise deaths and respawns that start far from center. The measured share fell. Cover-seek attempts are 8688 and steps are 8671 on both sides. Lined-in-hold decisions, which use `dist <= P.holdR`, are 56790 on sc19 and 57222 on sc1. Those counts are accounting. They are not pass bars.
- Ctrl's kind delta is +0.04583333333333333 on 60 seeds. Field is −0.09420289855072464 on 69 seeds and tier is +0.0035211267605633804 on 71 seeds. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Mean place is a little better, early naked is worse, the place upper bound is above 0, and the Chebyshev-5 share is lower. That split is the result. It does not open a next design.
