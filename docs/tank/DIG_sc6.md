# Tank dig sc6 — second-life / star-economy rush (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`).

`tank/scripted/candidates/sc6.js` is the live sc1 bytes plus the rush below. It does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, or the sc5 cover-hold. Cast gates, `lowRetreatHp`, `lineStep`, and `coverWait` stay the sc1 bytes.

## Why

Live last place is still the short star line. On the 2026-11-08 20:36 HKT window, place 4 mean stars are 2.667 (n=12) and place 1 mean stars are 9.273 (n=11) (`docs/tank/traces/2026-11-08_20hkt_weak_rounds.md`). The cast stack (sc2, sc3) and the terrain stack (sc4, sc5) already failed their own offline bars. This file is a separate economy change: after a life is gone, or after a long opening with no star, spend the route on stars and stay off the center walk until two stars are banked.

## Hypothesis

A seat that has already died (`deaths >= 1` or `lives <= 2`), or that is still on zero stars after tick 200, places better if it will walk farther for a star, yields a star a rival is strictly closer to, and does not path into the `holdR` disk until it holds two stars. The same change should not increase the early-naked first death.

## Exact delta

`tank/scripted/candidates/sc6.js`, sha256 `1bacc314f5af16ebb2bc925a29470b0e27f1726b375cadc9cae61f080763e8f8`, 17,730 bytes, commit `231ff531f9638d49eeda4129940ea4925a228122`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

1. Header names sc6 and records the sc1 base hash.
2. `P.speech` is `"sc6"`. Every other `P` value is the sc1 value, including `starSteps` 27, `starRace` 0, `starRaceMargin` -1, `holdR` 6, `lineStep` 1, `lowRetreatHp` 0, and `coverWait` 1.
3. Per call, `rush` is true when `me.deaths >= 1` or `me.lives <= 2` or (`game.tick > 200` and `me.stars === 0`). Tick `> 200` is the locked reading of `tick > ~200`. The star cap 45 is the locked midpoint of the 40–50 band. Both were fixed before the run.
4. While `rush` is true, the star block uses route cap 45, `starRace` 1, and margin 0. Otherwise it uses `P.starSteps`, `P.starRace`, and `P.starRaceMargin`. The race test is the sc1 test: skip the star when a rival’s Chebyshev distance plus the margin is strictly less than our route length.
5. While `rush` is true and `me.stars < 2`, the inbound center path is skipped: if the seat is outside `holdR`, the `goFor` that seeks `dist <= holdR` does not run. The `coverWait` branch is the sc1 `else if` and still runs only when the seat is already inside `holdR`.

The cast blocks (`skillOnThreat`, `skillHp`, `skillLineR`), the `lowRetreatHp` block, the `lineStep` block, and the `coverWait` predicate are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc6.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4`. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 133 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710` and on the sc5 dig. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column from the sc2, sc4, and sc5 digs on this stream: place 1.4575, early naked 120/800, mean stars 5.7475, star median 5, place-4 stars 1.75 on n=20, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check.

## PASS

On the paired stream, all of:

- Upper bound of (sc6 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc6 is not higher than sc1.

Interesting signal, not a pass by itself: sc6 mean place better than sc1, or sc6 place-4 mean stars at least 0.4 above sc1.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc6 − sc1) > 0.
- Early-naked count of sc6 worse than sc1.
- Star median of sc6 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0.

| | sc6 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.53 | 1.4575 |
| Early naked | 108/800 (0.135) | 120/800 (0.15) |
| Mean stars | 5.46875 | 5.7475 |
| Median stars | 5 | 5 |
| Mean deaths | 1.0925 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 10, mean stars 1.7 | 20, mean stars 1.75 |

Place delta (sc6 − sc1) is **+0.0725**, SE 0.02866315811570367, upper bound **+0.11965089510033253**. By table kind: ctrl +0.058333333333333334 (60 seeds), field +0.050724637681159424 (69), tier +0.1056338028169014 (71).

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.11965089510033253. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 108/800 versus 120/800. |
| Interesting: mean place better | No. 1.53 versus 1.4575. |
| Interesting: place-4 stars at least +0.4 | No. 1.7 versus 1.75, stored difference −0.050000000000000044. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. |
| Kill: star median down by 2 | No. Both medians are 5. |
| Kill: any error | No. |

Rows: `docs/tank/traces/sc6_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. Recomputing place, stars, median, early-naked, errors, fallbacks, and the seed-level upper bound from those rows matches the summary. `verdict.json` is the bar table.

## Uncertainty

- The 40–50 band is one locked cap, 45. Tick `> ~200` is locked as `game.tick > 200`. The file was not edited after the run, and this result does not open another cap or another tick.
- On this engine lives start at 3, and each death decrements lives and increments deaths, so `deaths >= 1` and `lives <= 2` are the same predicate on an alive seat.
- The drought clause requires `stars === 0`. Collecting one star ends that clause on a first life, and the hold defer ends with it even when stars is 1. The mode is not latched.
- Early-naked is the first death. `deaths >= 1` is false until that death is already scored, so that arm cannot move the flag. The 108 versus 120 count is the drought arm.
- `coverWait` still runs inside the hold. This measurement does not score a cover change.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Place-4 means are 10 matches and 20 matches.
- Deaths fell from 1.31875 to 1.0925 and mean stars fell from 5.7475 to 5.46875. Place still moved the wrong way. That split is a description of this run. It is not a new candidate.
