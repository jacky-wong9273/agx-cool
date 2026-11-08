# Tank dig sc7 — first-life star bank (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`).

`tank/scripted/candidates/sc7.js` is the live sc1 bytes plus the first-life star race below. It does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, or the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139), place upper bound +0.11965089510033253). Cast gates, `lowRetreatHp`, `lineStep`, and `coverWait` stay the sc1 bytes. `holdR` is not deferred. `starSteps` is not raised.

## Why

Live last place is still the short star line. On the 2026-11-08 20:36 HKT window, place 4 mean stars are 2.667 (n=12) and place 1 mean stars are 9.273 (n=11). Place 4 mean stars at first death are 0.917 (`docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3) and the terrain stack (sc4, sc5) already failed their own offline bars. The second-life / post-death star rush (sc6) also failed. This file is the orthogonal first-life bank: while the seat has not died and still holds zero stars, yield a star a rival is strictly closer to, and keep the 27-cell route cap.

## Hypothesis

A seat with `deaths === 0` and `stars === 0` places better if that call’s star block uses `starRace` 1 and `starRaceMargin` 0, with the route cap left at `P.starSteps` (27). After the first star, or after the first death, the sc1 star block runs. The same change should not increase the early-naked first death, and it should not defer the inbound `holdR` path.

## Exact delta

`tank/scripted/candidates/sc7.js`, sha256 `384a86d73584f8e4bb69142575992340e94a4a870047b3264db083c3078fb4e0`, 17,678 bytes, commit `ad9c9c6b9d446f841857c9c0519373049016c9d1`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

1. Header names sc7 and records the sc1 base hash.
2. `P.speech` is `"sc7"`. Every other `P` value is the sc1 value, including `starSteps` 27, `starRace` 0, `starRaceMargin` -1, `holdR` 6, `lineStep` 1, `lowRetreatHp` 0, and `coverWait` 1.
3. Per call, `firstLifeBank` is true only when `me.deaths === 0` and `me.stars === 0`. There is no `deaths >= 1` gate, no `lives <= 2` gate, and no `tick > 200` drought gate.
4. While `firstLifeBank` is true, the star block uses `starRace` 1 and margin 0. The route cap stays `P.starSteps` (27). Otherwise the star block uses `P.starRace`, `P.starRaceMargin`, and `P.starSteps`. The race test is the sc1 test: skip the star when a rival’s Chebyshev distance plus the margin is strictly less than our route length.
5. The inbound `holdR` path is the sc1 line. It is not skipped on a first life.

The cast blocks (`skillOnThreat`, `skillHp`, `skillLineR`), the `lowRetreatHp` block, the `lineStep` block, and the `coverWait` predicate are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc7.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 128 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The seat row also stores `stars_at_first_death`: the star count on the same pre-death decision the early-naked flag already reads. Seats that never die are omitted from that mean. The flag predicate is unchanged. The field is a soft measure. It is not a pass bar.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710` and on the sc6 dig. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column from the sc2, sc4, sc5, and sc6 digs on this stream: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

## PASS

On the paired stream, all of:

- Upper bound of (sc7 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc7 is not higher than sc1.

Interesting signal, not a pass by itself: sc7 mean place better than sc1, or sc7 mean `stars_at_first_death` at least 0.3 above sc1, or sc7 place-4 mean stars at least 0.4 above sc1.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc7 − sc1) > 0.
- Early-naked count of sc7 worse than sc1.
- Star median of sc7 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0.

| | sc7 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.48375 | 1.4575 |
| Early naked | 74/800 (0.0925) | 120/800 (0.15) |
| Mean stars | 5.6575 | 5.7475 |
| Median stars | 5 | 5 |
| Mean deaths | 1.17625 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 21, mean stars 1.7619047619047619 | 20, mean stars 1.75 |
| Stars at first death | 1.8551236749116609 (n=566) | 1.6823899371069182 (n=636) |

Place delta (sc7 − sc1) is **+0.02625**, SE 0.030970356835408965, upper bound **+0.07719623699424774**. By table kind: ctrl +0.10833333333333334 (60 seeds), field −0.025362318840579712 (69), tier +0.007042253521126761 (71).

Mean stars at first death, by place. The mean uses matches that died. `n` is every match in that place.

| Place | sc7 n (died) | sc7 mean | sc1 n (died) | sc1 mean |
| --- | ---: | ---: | ---: | ---: |
| 1 | 513 (329) | 2.2492401215805473 | 526 (388) | 2.020618556701031 |
| 2 | 208 (169) | 1.4911242603550297 | 202 (182) | 1.2472527472527473 |
| 3 | 58 (47) | 0.8936170212765957 | 52 (46) | 1.0217391304347827 |
| 4 | 21 (21) | 0.7619047619047619 | 20 (20) | 0.6 |

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.07719623699424774. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 74/800 versus 120/800. |
| Interesting: mean place better | No. 1.48375 versus 1.4575. |
| Interesting: mean stars at first death at least +0.3 | No. Stored difference +0.17273373780474266. |
| Interesting: place-4 stars at least +0.4 | No. 1.7619047619047619 versus 1.75, stored difference +0.011904761904761862. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. |
| Kill: star median down by 2 | No. Both medians are 5. |
| Kill: any error | No. |

Rows: `docs/tank/traces/sc7_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. Recomputing place, stars, median, early-naked, errors, fallbacks, stars at first death, and the seed-level upper bound from those rows matches the summary. `verdict.json` is the bar table.

## Uncertainty

- Margin 0 and the predicate `deaths === 0 && stars === 0` were locked before the run. The file was not edited after commit `ad9c9c6`, and this result does not open another margin, another cap, or a post-death gate.
- On this engine lives start at 3. A first death makes `deaths === 0` false, so the race ends. Collecting one star also ends it. The mode is not latched.
- Margin 0 keeps a star when a rival’s Chebyshev distance equals our route length. The skip is strict `<`.
- A star farther than 27 cells is still refused on the first life. The inbound center path still runs when the race declines the star.
- `stars_at_first_death` is the star count on the last decision before `deaths` increases. Seats that never die are left out of the mean (sc7 566 of 800, sc1 636 of 800). Place 3’s mean is lower than sc1. The overall difference is short of +0.3.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Place-4 means are 21 matches and 20 matches.
- Deaths fell from 1.31875 to 1.17625 and mean stars fell from 5.7475 to 5.6575. Place still moved the wrong way. Early-naked fell from 120/800 to 74/800 and did not pull the place upper bound to 0 or below. That split is a description of this run. It is not a new candidate.
