# Tank dig sc8 — soft approach / LOS close (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, and #118–#122 were not merged.

`tank/scripted/candidates/sc8.js` is the live sc1 bytes plus `P.speech` `"sc8"` and `P.approachR` 5.5. `approachHpMin` stays 2. `approachCenterR` stays 4.44. It does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), or the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140), place upper bound +0.07719623699424774). `starRace`, `starSteps`, `holdR`, the cast gates, `lowRetreatHp`, `lineStep`, `coverWait`, and the fire block stay the sc1 bytes.

## Why

sc1 leaves the approach line closed (`approachR` 0). On this controller that line is the step onto a cell that has a clear shot at the nearest rival and sits near the center. Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the second-life rush (sc6), and the first-life star bank (sc7) already failed their own offline bars. This file is the orthogonal movement: open that one approach radius from 0 to 5.5.

## Hypothesis

A seat places better if a call that has already passed dodge, fire, star, line-step, kit, and ammo, and that still has hp at least 2 with the nearest rival inside Euclidean distance 5.5, steps onto a cell within 4.44 of the center that has a clear shot line to that rival. The same change should leave the early-naked count no higher than sc1. It should not change star routing, cast gates, the hold, the retreat, cover, or fire order.

## Exact delta

`tank/scripted/candidates/sc8.js`, sha256 `f7f0fe6540adf700e12869ec337008b04f6a7b6f5d31768f0c44fc7030734572`, 17,296 bytes, commit `9af71cc745d9eeeba33672d13150877029058160`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header and two `P` fields.

1. Header names sc8 and records the sc1 base hash.
2. `P.speech` is `"sc8"`.
3. `P.approachR` is 5.5. `P.approachHpMin` stays 2. `P.approachCenterR` stays 4.44.
4. Every other `P` value is the sc1 value, including `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `holdR` 6, `lineStep` 1, `lowRetreatHp` 0, and `coverWait` 1.

The approach line is the sc1 line. `t.d` is Euclidean distance to the nearest rival. The goal cell has `shotDir >= 0` toward that rival’s cell and lies within 4.44 of the floored center. `goFor` uses the sc1 route (turn-aware, because `turnAware` is 1) with search limit 300. The line sits after bomb escape, dodge, the shot, the casts, the retreat block (`lowRetreatHp` 0), the 1 hp kit, the star, the line step, the repair kit, and the ammo box. A call that returns earlier never reaches it. hp below 2 never takes it.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc8.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 143 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

Approach-path share is a soft measure. It is the count of `onIdle` calls whose approach `goFor` returned true, divided by the count of `onIdle` calls. The bridge inserts that count after `goFor` has queued the step, on the same true branch, then returns. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. The share is not a pass bar.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710` and on the sc6 and sc7 digs. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column from the sc2, sc4, sc5, sc6, and sc7 digs on this stream: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

An 8-seed prefix of the same stream (seed base `65_000_000`, 32 matches a side) was run with the counter and with `SC_APPROACH_COUNT=0`. All 64 outcome rows matched on place, stars, kills, deaths, errors, and the early-naked flag. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc8 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc8 is not higher than sc1.

Interesting signal, not a pass by itself: sc8 mean place better than sc1, or sc8 mean kills at least sc1 + 0.15, or the controller-kind place delta ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc8 − sc1) > 0.
- Early-naked count of sc8 worse than sc1.
- Star median of sc8 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0, and the early-naked count is worse than sc1.

| | sc8 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.67375 | 1.4575 |
| Early naked | 192/800 (0.24) | 120/800 (0.15) |
| Mean stars | 5.01 | 5.7475 |
| Median stars | 4 | 5 |
| Mean kills | 3.99875 | 4.03 |
| Mean deaths | 1.77125 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 43, mean stars 1.6511627906976745 | 20, mean stars 1.75 |
| Approach-path share | 0.09279955495404237 (22353/240874) | 0 (0/276426) |

Place delta (sc8 − sc1) is **+0.21625**, SE 0.039296478897845856, upper bound **+0.2808927077869564**. By table kind: ctrl +0.22916666666666666 (60 seeds), field +0.14855072463768115 (69), tier +0.2711267605633803 (71).

The pooled approach share is fires over `onIdle` calls. The unweighted mean of the 800 per-match sc8 ratios is 0.09657957646632954. Every sc8 match took the approach return at least once (minimum per-match share 0.019646365422396856). sc1 took it on 0 of 276426 decisions. Stars at first death, which this dig does not use as a bar, are 1.3104895104895105 (n=715) versus 1.6823899371069182 (n=636).

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.2808927077869564. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 192/800 versus 120/800. |
| Interesting: mean place better | No. 1.67375 versus 1.4575. |
| Interesting: mean kills at least sc1 + 0.15 | No. 3.99875 versus 4.03. Stored difference −0.031250000000000444. |
| Interesting: controller-kind place delta ≤ 0 | No. +0.22916666666666666 on 60 seeds. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 192 versus 120. |
| Kill: star median down by 2 | No. Medians are 4 and 5. The drop is 1. |
| Kill: any error | No. |

Rows: `docs/tank/traces/sc8_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. Recomputing place, stars, median, kills, early-naked, errors, fallbacks, approach share, and the seed-level upper bound from those rows matches the summary. `verdict.json` is the bar table.

## Uncertainty

- Radius 5.5, `approachHpMin` 2, and `approachCenterR` 4.44 were locked before the run. The file was not edited after commit `9af71cc`, and this result does not open another radius, another hp floor, or another center radius.
- `approachR` is Euclidean distance to the nearest rival. The accepted cell must also lie within 4.44 of the floored center and have a clear 8-way shot line. The search limit is the sc1 value, 300.
- The approach line is late in `onIdle`. Calls that dodge, shoot, take a star, step off a line, take a kit, or take ammo return before it. hp below 2 skips it. sc1’s zero fires on this stream are the radius-0 form of the same line.
- Early naked rose from 120/800 to 192/800. The line requires hp at least 2, so the extra early deaths are seats that took the step while hp was still at least 2 and later died at hp 1 near the center. That split is a description of this run. It is not a new candidate.
- Star median fell from 5 to 4. That drop is short of 2. Mean stars fell from 5.7475 to 5.01. Mean kills fell from 4.03 to 3.99875. Place moved the wrong way on ctrl, field, and tier.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Place-4 means are 43 matches and 20 matches.
- The approach share is a count of decisions, not a place result. sc1’s share is 0 because `approachR` is 0. sc8’s pooled share is 0.09279955495404237.
