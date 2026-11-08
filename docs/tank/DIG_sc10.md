# Tank dig sc10 — rich-bank center press (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, and #118–#122 were not merged.

`tank/scripted/candidates/sc10.js` is the live sc1 bytes plus `P.speech` `"sc10"` and one per-call hold radius. When `me.stars >= 3` and `me.hp >= 2`, `holdEff` is 4. Otherwise `holdEff` is `P.holdR` (6). The inbound center test uses `holdEff`. The coverWait goal stays the sc1 predicate, `dist <= P.holdR` and unlined. The gate is stars ≥ 3. It does not reuse the sc9 gate (stars ≥ 2). It does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), or the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142), place upper bound +0.029966934524339572, early naked 120/800 versus 120/800). `approachR` stays 0. `starRace` stays 0. `starSteps` stays 27. The cast gates, `lowRetreatHp`, `lineStep`, `coverWait`, `earlyNoTrade`, and the fire block stay the sc1 bytes.

## Why

sc1 holds anywhere within 6 of the center, including after stars are already banked (`holdR` 6). Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the second-life rush (sc6), the first-life star bank (sc7), the soft approach (sc8), and the stars ≥ 2 center press (sc9) already failed their own offline bars. This file is the floor refine of that banked press: the inbound hold tightens from 6 to 4 only after a seat has three stars and hp at least 2. Calls with fewer than 3 stars keep the sc1 radius.

## Hypothesis

A seat places better if a call that has already passed dodge, fire, star, line-step, kit, and ammo, and that has `stars >= 3` and `hp >= 2`, treats the center hold as radius 4 instead of 6. Calls with fewer than 3 stars, or with hp below 2, keep the sc1 hold of 6, so the early-naked state (hp 1, stars 0) and the two-star bank stay outside the change. The same change should leave the early-naked count no higher than sc1. It should not change approach, star routing, cast gates, the retreat, the cover predicate, fire order, or `earlyNoTrade`.

## Exact delta

`tank/scripted/candidates/sc10.js`, sha256 `7bc89e5fc33d307c4afe195428d9fd3981d4b99205121c90d15870ece480b949`, 17,917 bytes, commit `a28a972120ef6f680419fdeacdaf7ac771d9cf01`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header, `P.speech`, and the center block.

1. Header names sc10 and records the sc1 base hash.
2. `P.speech` is `"sc10"`.
3. Every other `P` value is the sc1 value, including `holdR` 6, `approachR` 0, `approachHpMin` 2, `approachCenterR` 4.44, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lineStep` 1, `lowRetreatHp` 0, `coverWait` 1, and `earlyNoTrade` 21.
4. Per call, immediately before the center block: `holdEff = (me.stars >= 3 && me.hp >= 2) ? 4 : P.holdR`.
5. The inbound test is `dist(me.cell, c) > holdEff`, and that branch's `goFor` goal is `dist([x, y], c) <= holdEff`.
6. The coverWait line is the sc1 line. Its goal is still `dist([x, y], c) <= P.holdR && !lined(...)`, with search limit 200. There is no cover rewrite.

```javascript
  const holdEff = (me.stars >= 3 && me.hp >= 2) ? 4 : P.holdR;
  const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];
  if (dist(me.cell, c) > holdEff) { if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= holdEff)) return; }
  else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {
    if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR && !lined(game, rivals, x, y), 200)) return;
  }
```

`c` is the floored center, and `dist` is Euclidean, the same function sc1 uses. The center block sits after bomb escape, dodge, the shot, the casts, the retreat block (`lowRetreatHp` 0), the 1 hp kit, the star, the line step, the repair kit, the ammo box, and the approach line (`approachR` 0). A call that returns earlier never reaches it. When `holdEff` equals `P.holdR`, the inbound test is the sc1 test. When the seat is already inside `holdEff`, coverWait can still step to an unlined cell out to radius 6, because that predicate was left as sc1 wrote it.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc10.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 133 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

Rich-bank share is a soft measure. It is the count of `onIdle` entries with `me.stars >= 3` whose Euclidean distance to the floored center is at most 4, divided by the count of `onIdle` entries with `me.stars >= 3`. The bridge reads the cell at entry, before any command is queued. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. The share is not a pass bar.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710` and on the sc6, sc7, sc8, and sc9 digs. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column from the sc2, sc4, sc5, sc6, sc7, sc8, and sc9 digs on this stream: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. The sc1 stars ≥ 2 center share also reproduced the sc9 sc1 column, 0.6745844618952045 (103857/153957). That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, and the early-naked flag. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc10 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc10 is not higher than sc1.

Interesting signal, not a pass by itself: sc10 mean place better than sc1, or, among matches with end stars ≥ 3, sc10 mean place better than sc1 by at least 0.05.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc10 − sc1) > 0.
- Early-naked count of sc10 worse than sc1.
- Star median of sc10 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is tied with sc1. Faults are 0. The star median is unchanged. Mean place is slightly worse than sc1.

| | sc10 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.46125 | 1.4575 |
| Early naked | 120/800 (0.15) | 120/800 (0.15) |
| Mean stars | 5.80125 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 4.0475 | 4.03 |
| Mean deaths | 1.33375 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 21, mean stars 1.9523809523809523 | 20, mean stars 1.75 |
| Stars≥3 at dist≤4 | 0.7952111566795048 (82795/104117) | 0.7119478236736204 (76958/108095) |

Place delta (sc10 − sc1) is **+0.00375**, SE 0.015898300768845814, upper bound **+0.029902704764751365**. By table kind: ctrl −0.03333333333333333 (60 seeds, SE 0.040068209263666714), field +0.05434782608695652 (69, SE 0.023007540056257762), tier −0.014084507042253521 (71, SE 0.018003551477035494).

The pooled rich-bank share is entries inside radius 4 over `onIdle` entries that already have stars ≥ 3. The unweighted mean of the per-match ratios, on the 649 matches a side that had at least one such entry, is 0.7911162345551893 for sc10 and 0.7143943879640582 for sc1. Share of all `onIdle` entries is 82795/272448 = 0.3038928529480855 for sc10 and 76958/276426 = 0.2784036233928791 for sc1. Approach fires are 0 on both sides (276426 sc1 decisions, 272448 sc10 decisions) because `approachR` is 0.

Among the 652 paired matches whose end stars are ≥ 3 on both sides (the two sides select the same 652), sc10 mean place is 1.3358895705521472 and sc1 mean place is 1.3312883435582823. The paired delta is **+0.004601226993865031**. That is worse, and the 0.05 improvement is not met. The other 148 matches finished under 3 stars on both sides and match on every recorded field, including the bank counters. A further 3 matches a side, (seed, rot) (124, 2), (151, 3), and (170, 1), finished at ≥ 3 stars with no `onIdle` entry that already showed stars ≥ 3; those also match on every recorded field. Recomputing place, stars, median, kills, early-naked, errors, fallbacks, the rich-bank share, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.029902704764751365. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 120/800 versus 120/800. |
| Interesting: mean place better | No. 1.46125 versus 1.4575. Delta +0.00375. |
| Interesting: end stars ≥ 3, mean place better by ≥ 0.05 | No. Delta +0.004601226993865031 on n=652. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 120 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

Rows: `docs/tank/traces/sc10_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- Radius 4, and the gate `stars >= 3` and `hp >= 2`, were locked before the run. The file was not edited after commit `a28a972`, and this result does not open another radius or another star gate. It does not reopen the sc9 gate (`stars >= 2`).
- `holdEff` replaces `P.holdR` only on the inbound test and that branch's `goFor` goal. `P.holdR` stays 6. Once the seat is already inside `holdEff`, coverWait still aims at an unlined cell inside radius 6.
- The center block is late in `onIdle`. Calls that dodge, shoot, take a star, step off a line, take a kit, or take ammo return before it. `approachR` 0 does not take the approach return. When stars are below 3, or hp is below 2, `holdEff` equals `P.holdR` and the inbound test is the sc1 test.
- Mean place moved by +0.00375. The upper bound is +0.029902704764751365 because the SE is 0.015898300768845814. That bound is the fail. It is not a cue to retune the radius.
- On the 652 matches that finished with at least 3 stars, the paired place delta is +0.004601226993865031. The 0.05 improvement is not met.
- Early naked is 120/800 on both sides. Star median is 5 on both sides. Mean stars are 5.80125 versus 5.7475 (stored difference 0.053749999999999964). Mean kills are 4.0475 versus 4.03 (stored difference 0.01750000000000007). Mean deaths are 1.33375 versus 1.31875 (stored difference 0.014999999999999902). Lives are 1.66625 versus 1.68125. Score is 27.0775 versus 26.9475. Stars at first death, which this dig does not use as a bar, are 1.630744849445325 (n=631) versus 1.6823899371069182 (n=636).
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Place-4 means are 21 matches and 20 matches.
- The rich-bank share is a count of decision positions, not a place result. sc10's pooled share is 0.7952111566795048. sc1's pooled share is 0.7119478236736204.
