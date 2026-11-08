# Tank dig sc9 — banked center press (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, and #118–#122 were not merged.

`tank/scripted/candidates/sc9.js` is the live sc1 bytes plus `P.speech` `"sc9"` and one per-call hold radius. When `me.stars >= 2` and `me.hp >= 2`, `holdEff` is 4. Otherwise `holdEff` is `P.holdR` (6). The inbound center test uses `holdEff`. The coverWait goal stays the sc1 predicate, `dist <= P.holdR` and unlined. It does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), or the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141), place upper bound +0.2808927077869564, early naked 192/800 versus 120/800). `approachR` stays 0. `starRace` stays 0. `starSteps` stays 27. The cast gates, `lowRetreatHp`, `lineStep`, `coverWait`, and the fire block stay the sc1 bytes.

## Why

sc1 holds anywhere within 6 of the center, including after stars are already banked (`holdR` 6). Live last place is still the short star line, and the early naked center death is still on the board (20:36 HKT: place 4 mean stars 2.667 on n=12, place 1 mean stars 9.273 on n=11, 10/46 early naked center deaths; `docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the second-life rush (sc6), the first-life star bank (sc7), and the soft approach (sc8) already failed their own offline bars. This file is the orthogonal movement: once a seat has two stars and hp at least 2, the inbound hold tightens from 6 to 4.

## Hypothesis

A seat places better if a call that has already passed dodge, fire, star, line-step, kit, and ammo, and that has `stars >= 2` and `hp >= 2`, treats the center hold as radius 4 instead of 6. Calls with fewer than 2 stars, or with hp below 2, keep the sc1 hold of 6, so the early-naked state (hp 1, stars 0) is outside the change. The same change should leave the early-naked count no higher than sc1. It should not change approach, star routing, cast gates, the retreat, the cover predicate, or fire order.

## Exact delta

`tank/scripted/candidates/sc9.js`, sha256 `68040cb01e7ec0be55ee2b6414c87428106190e83ecbfd9d61edf12e601ea84b`, 17,780 bytes, commit `f27e1eb8af2607fb93326a5a7798c34288079883`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header, `P.speech`, and the center block.

1. Header names sc9 and records the sc1 base hash.
2. `P.speech` is `"sc9"`.
3. Every other `P` value is the sc1 value, including `holdR` 6, `approachR` 0, `approachHpMin` 2, `approachCenterR` 4.44, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lineStep` 1, `lowRetreatHp` 0, and `coverWait` 1.
4. Per call, immediately before the center block: `holdEff = (me.stars >= 2 && me.hp >= 2) ? 4 : P.holdR`.
5. The inbound test is `dist(me.cell, c) > holdEff`, and that branch's `goFor` goal is `dist([x, y], c) <= holdEff`.
6. The coverWait line is the sc1 line. Its goal is still `dist([x, y], c) <= P.holdR && !lined(...)`, with search limit 200. There is no cover rewrite.

`c` is the floored center, and `dist` is Euclidean, the same function sc1 uses. The center block sits after bomb escape, dodge, the shot, the casts, the retreat block (`lowRetreatHp` 0), the 1 hp kit, the star, the line step, the repair kit, the ammo box, and the approach line (`approachR` 0). A call that returns earlier never reaches it. When `holdEff` equals `P.holdR`, the inbound test is the sc1 test. When the seat is already inside `holdEff`, coverWait can still step to an unlined cell out to radius 6, because that predicate was left as sc1 wrote it.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc9.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 135 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

Banked-center share is a soft measure. It is the count of `onIdle` entries with `me.stars >= 2` whose Euclidean distance to the floored center is at most 4, divided by the count of `onIdle` entries with `me.stars >= 2`. The bridge reads the cell at entry, before any command is queued. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. The share is not a pass bar.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710` and on the sc6, sc7, and sc8 digs. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column from the sc2, sc4, sc5, sc6, sc7, and sc8 digs on this stream: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

An 8-seed prefix of the same stream (seed base `65_000_000`, 32 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 64 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, and the early-naked flag. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc9 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc9 is not higher than sc1.

Interesting signal, not a pass by itself: sc9 mean place better than sc1, or, among matches with end stars ≥ 2, sc9 mean place better than sc1 by at least 0.05.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc9 − sc1) > 0.
- Early-naked count of sc9 worse than sc1.
- Star median of sc9 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is tied with sc1. Faults are 0. The star median is unchanged.

| | sc9 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.44875 | 1.4575 |
| Early naked | 120/800 (0.15) | 120/800 (0.15) |
| Mean stars | 5.78625 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 3.99875 | 4.03 |
| Mean deaths | 1.35125 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 16, mean stars 1.8125 | 20, mean stars 1.75 |
| Stars≥2 at dist≤4 | 0.7677262111666304 (113083/147296) | 0.6745844618952045 (103857/153957) |

Place delta (sc9 − sc1) is **−0.00875**, SE 0.02353613040993287, upper bound **+0.029966934524339572**. By table kind: ctrl −0.016666666666666666 (60 seeds, SE 0.04711547700340095), field +0.018115942028985508 (69, SE 0.03975322179264331), tier −0.028169014084507043 (71, SE 0.0366989546719012).

The pooled banked-center share is entries inside radius 4 over `onIdle` entries that already have stars ≥ 2. The unweighted mean of the per-match ratios, on the 744 matches a side that had at least one such entry, is 0.7655555562816707 for sc9 and 0.6774932477091873 for sc1. Share of all `onIdle` entries is 113083/269765 = 0.4191907771578967 for sc9 and 103857/276426 = 0.3757135725293569 for sc1. Approach fires are 0 on both sides (276426 sc1 decisions, 269765 sc9 decisions) because `approachR` is 0.

Among the 746 paired matches whose end stars are ≥ 2 on both sides (the two sides select the same 746), sc9 mean place is 1.3981233243967828 and sc1 mean place is 1.4075067024128687. The paired delta is **−0.00938337801608579**. That is better, and it is short of 0.05. The other 54 matches finished under 2 stars on both sides and match on every recorded field. A further 2 matches a side finished at ≥ 2 stars with no `onIdle` entry that already showed stars ≥ 2; those 56 matches together (the 54 plus the 2) also match on every recorded field. Recomputing place, stars, median, kills, early-naked, errors, fallbacks, the banked-center share, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.029966934524339572. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 120/800 versus 120/800. |
| Interesting: mean place better | Yes. 1.44875 versus 1.4575. Delta −0.00875. |
| Interesting: end stars ≥ 2, mean place better by ≥ 0.05 | No. Delta −0.00938337801608579 on n=746. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 120 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

Rows: `docs/tank/traces/sc9_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- Radius 4, and the gate `stars >= 2` and `hp >= 2`, were locked before the run. The file was not edited after commit `f27e1eb`, and this result does not open another radius or another star gate.
- `holdEff` replaces `P.holdR` only on the inbound test and that branch's `goFor` goal. `P.holdR` stays 6. Once the seat is already inside `holdEff`, coverWait still aims at an unlined cell inside radius 6.
- The center block is late in `onIdle`. Calls that dodge, shoot, take a star, step off a line, take a kit, or take ammo return before it. `approachR` 0 does not take the approach return.
- Mean place moved by −0.00875. The upper bound is +0.029966934524339572 because the SE is 0.02353613040993287. That bound is the fail. It is not a cue to retune the radius.
- On the 746 matches that finished with at least 2 stars, the paired place delta is −0.00938337801608579. The 0.05 interesting bar is not met.
- Early naked is 120/800 on both sides. Star median is 5 on both sides. Mean stars are 5.78625 versus 5.7475. Mean kills are 3.99875 versus 4.03 (stored difference −0.031250000000000444). Mean deaths are 1.35125 versus 1.31875. Stars at first death, which this dig does not use as a bar, are 1.6291600633914423 (n=631) versus 1.6823899371069182 (n=636).
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Place-4 means are 16 matches and 20 matches.
- The banked-center share is a count of decision positions, not a place result. sc9's pooled share is 0.7677262111666304. sc1's pooled share is 0.6745844618952045.
