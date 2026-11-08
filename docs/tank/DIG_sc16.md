# Tank dig sc16 — skip shielded fire (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, and #118–#122 were not merged.

`tank/scripted/candidates/sc16.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc16"`. `P.skipShielded` is 1. Every other `P` value is the sc1 value, including `skipGuarded` 0, `hitFloor` 0.581, `earlyNoTrade` 21, `holdR` 6, `approachR` 0, `starRace` 0, and `lowRetreatHp` 0. The existing targets filter is unchanged. With the flag on, a shielded rival is left out of the list passed to `shootIfLined`. There is no `holdEff` and no `starStepsEff`. The cast gates, `lineStep`, `coverWait`, the hit floor, and the fire call stay the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), or the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)). Those families stay stopped.

## Why

sc1's `skipShielded` is 0, so a rival inside `fireRange` 8.353 stays in the fire list while `effects.shield` is up. `shootIfLined` then spends a shell on the nearest lined rival that clears `hitFloor` 0.581, and a shield is a legal choice. The filter `!(P.skipShielded && shielded(r))` is already in the sc1 bytes and is off. A shell into a shield does not damage that hull. This file turns that existing filter on and leaves every other byte alone. It is a new family. It is the target filter, separate from `hitFloor`, from hold, and from flee.

The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11, place upper bound `+0.0008062499999999999`, early naked tied at 120/800), the longer early silence (sc12, place upper bound `+0.020029773048306977`, early naked 117/800 versus 120/800), the banked floor loosen to 0.40 (sc13, place upper bound `+0.024529650523902276`, early naked 120/800 versus 120/800), the banked floor tighten to 0.72 (sc14, place upper bound `+0.02222900487254001`, early naked 120/800 versus 120/800), and the ring-exit (sc15, place upper bound `+0.05903329518200803`, early naked 121/800 versus 120/800) already failed their own offline bars. This dig does not reopen them.

## Hypothesis

A seat places better, or at least not worse, if `skipShielded` is 1 and the existing filter runs as written. The place upper bound of (sc16 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `skipGuarded` at 0, `hitFloor` at 0.581, `earlyNoTrade` at 21, `holdR` at 6, `approachR` at 0, `starRace` at 0, `starSteps` at 27, and `lowRetreatHp` at 0, and it should leave the cast gates, `lineStep`, `coverWait`, and the fire order on the sc1 bytes. A better mean place, or kills up while the place upper bound is ≤ 0, or shielded-line skips that clearly fire, would be interesting. None of those is required to pass. The skip count is not a pass bar.

## Exact delta

`tank/scripted/candidates/sc16.js`, sha256 `6cd3667f21c426a62ae636169ff1f352c982dc23b71fac087cb01ab6ca77f776`, 17,567 bytes, commit `7294fe6c4df8dacec38d50821b40f247d60e9862`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the `P` objects differs only in `speech` and `skipShielded`.

1. Header names sc16 and records the sc1 base hash.
2. `P.speech` is `"sc16"`.
3. `P.skipShielded` is 1.
4. Every other `P` value is the sc1 value, including `skipGuarded` 0, `hitFloor` 0.581, `earlyNoTrade` 21, `holdR` 6, `approachR` 0, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lineStep` 1, `coverWait` 1, and `lowRetreatHp` 0.

The filter that reads the parameter is the sc1 filter:

```javascript
function shielded(r) { return !!(r.effects && r.effects.shield); }
```

```javascript
  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;
  const targets = rivals.filter(r => dist(me.cell, r.cell) <= P.fireRange
    && !(P.skipGuarded && guarded(r)) && !(P.skipShielded && shielded(r)));
  if (!noTrade && shootIfLined(me, game, targets)) return;
```

`shootIfLined` still requires ammo at least `fireAmmoMin` 1 and `fireCd` at most 2, drops a lined shot under `hitFloor` × `FIRE_FLOOR[ammo]`, and fires at the nearest remaining rival. `skipGuarded` stays 0, so a spawn guard is not a second exclusion. `earlyNoTrade` stays 21, so an unshielded seat still holds fire through that tick. Dodge, bomb escape, the casts, the star block (`starSteps` 27, `starRace` 0), the low-hp block (`lowRetreatHp` 0), and the center hold (`holdR` 6, `approachR` 0) are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc16.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 134.883 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The shield-line counts and the ammo-at-death means are soft measures. They are not pass bars. `shield_lined_skipped` counts shielded rivals inside `fireRange` with a clear shot that passes the hit floor, on a call that could shoot, when `skipShielded` removes them from `targets`. `shield_lined_best` counts those same calls whose nearest legal lined rival, ignoring `skipShielded`, is shielded. `shield_lined_fired` counts `shootIfLined` returns whose chosen rival is shielded. The fired increment sits after aim and fire are already queued, then the same return runs. The dry read does not aim and does not fire. `ammo_at_first_death` is the ammo on the last decision before the first death. `ammo_at_death` is the mean ammo on the last decision before every death. The counters live in the bridge instrumenter and in the harness observation snapshot. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. sc1's flag is 0, so its skip count stays 0 while the instrumenter is on. sc16's filtered list does not contain a shielded rival, so its fired count stays 0.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the counters read sc16 skipped 143, fired 0, best 130, and sc1 skipped 0, fired 91, best 91. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

## PASS

On the paired stream, all of:

- Upper bound of (sc16 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc16 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or kills up while the place upper bound is ≤ 0, or shielded-line skips that clearly fire.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc16 − sc1) > 0.
- Early-naked count of sc16 worse than sc1.
- Star median of sc16 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 113/800 on sc16 and 120/800 on sc1, so that bar passes. Mean place is worse than sc1. Faults are 0. The star median is unchanged. Mean kills are lower, and the place upper bound is above 0, so the interesting kills clause does not hold. The shielded-line skips do fire.

| | sc16 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.50875 | 1.4575 |
| Early naked | 113/800 (0.14125) | 120/800 (0.15) |
| Mean stars | 5.875 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 3.89 | 4.03 |
| Mean deaths | 1.37125 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 17, mean stars 2.1176470588235294 | 20, mean stars 1.75 |
| Lined shielded targets skipped | 12814 | 0 |
| Shots fired at a shielded rival | 0 | 11246 |
| Calls whose nearest lined rival is shielded | 11666 | 11246 |
| Ammo at first death | 2.6666666666666665 on n=654 | 2.0770440251572326 on n=636 |
| Ammo at death | 2.7465815861440293 on n=1097 | 2.0995260663507107 on n=1055 |

Place delta (sc16 − sc1) is **0.05125**, SE 0.0326921023379712, upper bound **+0.10502850834596261**. By table kind: ctrl 0.15 (60 seeds, SE 0.06701884379582218), field −0.018115942028985508 (69, SE 0.04479482227222955), tier 0.035211267605633804 (71, SE 0.057245582418522026). The sum of the 200 seed-mean deltas is 10.25, and 10.25 / 200 is 0.05125. The sum of the 800 match place differences is 41.0. The place sums are 1207.0 and 1166.0.

20 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 780 matches differ on at least one of those fields. Place differs on 384 matches. 146 seeds have a nonzero seed-mean delta. The extreme seed means are seed 30 at +1.5 and seed 199 at −1.25.

Early-naked flags: 47 matches are early on both sides, 66 are early only on sc16, and 73 are early only on sc1. 113 = 47 + 66 and 120 = 47 + 73.

The shield-line identity on sc1 is fired 11246 and best 11246. The dry nearest-target read matches the shot sc1 took. sc16 fired 0. sc16 skipped 12814 targets and recorded best 11666, which is the same calls with more than one lined shielded rival on some of them. 788 of the 800 paired matches record a skip on sc16 and a shielded fire on sc1. 12 matches record neither. Zero matches record only one side.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the shield-line counts, the ammo means, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.10502850834596261. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Pass.** 113/800 versus 120/800. |
| Interesting: mean place better | No. 1.50875 versus 1.4575. Seed delta +0.05125. |
| Interesting: kills up while place upper bound ≤ 0 | No. Kills 3.89 versus 4.03 are down. The place upper bound is above 0. |
| Interesting: shielded-lined skips clearly fire | Yes. sc16 skipped 12814 and fired 0. sc1 fired 11246 and skipped 0. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | No. 113 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0. Early naked is lower than sc1, the star median is unchanged, and there were no harness errors. The one kill is enough. Live sc1 stays the control. No TEST tip. Rows: `docs/tank/traces/sc16_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 1 was locked before the run. The file was not edited after commit `7294fe6c4df8dacec38d50821b40f247d60e9862`. This result does not open another shield rule, a hold change, an approach change, an `earlyNoTrade` change, a floor change, a retreat change, or a star-cap change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, or sc15.
- `P.skipShielded` is the only behaviour change. `skipGuarded` stays 0. A rival whose shield effect is down stays in the fire list. A call inside the early-silence window, or with no ammo, or with `fireCd` above 2, does not shoot on either file. The order relative to dodge, cast, stars, and the center hold is the sc1 order.
- The shield-line counts are decision accounting along each side's own path. They are not a place result. sc16 records 12814 skipped targets, 11666 best-is-shielded calls, and 0 shielded fires. sc1 records 0 skips, 11246 best-is-shielded calls, and 11246 shielded fires. The 2-seed prefix matched the uncounted file on all 16 outcome rows. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.875 versus 5.7475 (stored difference +0.1275000000000004). Mean kills are 3.89 versus 4.03 (stored difference −0.14000000000000012). Mean deaths are 1.37125 versus 1.31875 (stored difference +0.05249999999999999). Lives are 1.62875 versus 1.68125 (stored difference −0.05249999999999999). Score is 26.6775 versus 26.9475 (stored difference −0.2700000000000031). Stars at first death are 1.7186544342507646 on n=654 versus 1.6823899371069182 on n=636. Place-4 mean stars are 2.1176470588235294 on n=17 versus 1.75 on n=20. Ammo at first death is 2.6666666666666665 on n=654 versus 2.0770440251572326 on n=636. Ammo across every death is 2.7465815861440293 on n=1097 versus 2.0995260663507107 on n=1055. The death counts are those same 1097 and 1055. None of those columns is the fail. The fail is the place upper bound.
- One hundred forty-six seeds move. The place-point sum is +41.0 across 800 matches. The SE of the seed means is 0.0326921023379712, so the upper bound is +0.10502850834596261. That bound is a fail. Early naked is lower, 66 matches early only on sc16 and 73 early only on sc1, and that bar passes. It is not a cue to retune the filter.
- Field's kind delta is −0.018115942028985508 on 69 seeds. Ctrl is +0.15 on 60 seeds and tier is +0.035211267605633804 on 71 seeds. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- Early-naked 113 versus 120 passes its bar. The place upper bound does not. That split is the result of this locked change.
