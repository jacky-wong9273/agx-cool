# Tank dig sc18 — skillHp 2, hurt-cast one hp sooner (not a tip)

**Verdict: FAIL.** Do not tip MAIN. Do not post a TEST tip. Do not open a follow-on design. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Offline candidate only. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script. `poker/runscript.js` was not edited (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). Parked PRs #125, #130, #131, #133, #134, #136, #139, #140, #141, #142, #143, #144, #145, #146, #147, #148, #149, #150, and #118–#122 were not merged.

`tank/scripted/candidates/sc18.js` is the live sc1 bytes plus two `P` edits. `P.speech` is `"sc18"`. `P.skillHp` is 2. Every other `P` value is the sc1 value, including `skillRivalD` 9.421, `skillLineR` 2, `skillOnThreat` 1, `oneCast` 1, `coverWait` 1, `holdR` 6, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `approachR` 0, `starRace` 0, `lowRetreatHp` 0, and `lineStep` 1. The existing gate is unchanged. With `skillHp` at 2 that gate is true at hp 2 as well as hp 1, and `castSkill()` is the same function. There is no new cast path. The fire order and the kit-before-star line stay the sc1 bytes. This file does not add the sc2 naked-center exit, the sc3 threat-gated cast, the sc4 cover-break, the sc5 cover-hold, the sc6 second-life rush (parked [PR #139](https://github.com/jacky-wong9273/agx-cool/pull/139)), the sc7 first-life star bank (parked [PR #140](https://github.com/jacky-wong9273/agx-cool/pull/140)), the sc8 soft approach (parked [PR #141](https://github.com/jacky-wong9273/agx-cool/pull/141)), the sc9 stars ≥ 2 press (parked [PR #142](https://github.com/jacky-wong9273/agx-cool/pull/142)), the sc10 stars ≥ 3 press (parked [PR #143](https://github.com/jacky-wong9273/agx-cool/pull/143)), the sc11 post-death star cap (parked [PR #144](https://github.com/jacky-wong9273/agx-cool/pull/144)), the sc12 early silence through tick 36 (parked [PR #145](https://github.com/jacky-wong9273/agx-cool/pull/145)), the sc13 banked floor of 0.40 (parked [PR #146](https://github.com/jacky-wong9273/agx-cool/pull/146)), the sc14 banked floor of 0.72 (parked [PR #147](https://github.com/jacky-wong9273/agx-cool/pull/147)), the sc15 ring-exit (parked [PR #148](https://github.com/jacky-wong9273/agx-cool/pull/148)), the sc16 shielded-fire skip (parked [PR #149](https://github.com/jacky-wong9273/agx-cool/pull/149)), or the sc17 cover-wait off (parked [PR #150](https://github.com/jacky-wong9273/agx-cool/pull/150)). Those families stay stopped.

## Why

sc1's `skillHp` is 1. After the threat cast, the bomb escape, the dodge, and the lined shot, the existing line calls `castSkill()` when `me.hp <= P.skillHp`, `me.skillCd === 0`, and the nearest rival is within `skillRivalD` 9.421. At `skillHp` 1 that comparison is hp 1 only. This file sets `skillHp` to 2 and leaves every other byte alone. The same comparison is then true at hp 2. It is a new family. It is a hurt-cast one hull point sooner on the existing gate. It is separate from the cast-path rewrites in sc2 and sc3.

The cast stack (sc2, sc3), the terrain stack (sc4, sc5), the star-race stack (sc6, sc7), the soft approach (sc8), the banked center presses (sc9, sc10), the mild post-death star cap (sc11, place upper bound `+0.0008062499999999999`, early naked tied at 120/800), the longer early silence (sc12, place upper bound `+0.020029773048306977`, early naked 117/800 versus 120/800), the banked floor loosen to 0.40 (sc13, place upper bound `+0.024529650523902276`, early naked 120/800 versus 120/800), the banked floor tighten to 0.72 (sc14, place upper bound `+0.02222900487254001`, early naked 120/800 versus 120/800), the ring-exit (sc15, place upper bound `+0.05903329518200803`, early naked 121/800 versus 120/800), the shielded-fire skip (sc16, place upper bound `+0.10502850834596261`, early naked 113/800 versus 120/800), and cover-wait off (sc17, place upper bound `+0.09265866775745144`, early naked 169/800 versus 120/800) already failed their own offline bars. This dig does not reopen them.

## Hypothesis

A seat places better, or at least not worse, if the existing `skillHp` gate is true at hp 2 as well as hp 1. The place upper bound of (sc18 − sc1) should be ≤ 0, faults should be 0, and the early-naked count should be no higher than sc1. The same change should leave `skillLineR` at 2, `skillRivalD` at 9.421, `skillOnThreat` at 1, `oneCast` at 1, `coverWait` at 1, `holdR` at 6, `hitFloor` at 0.581, `skipShielded` at 0, `earlyNoTrade` at 21, `approachR` at 0, `starRace` at 0, `lowRetreatHp` at 0, and `lineStep` at 1, and it should leave the fire order and the kit-before-star line on the sc1 bytes. A better mean place, or an early-naked count clearly down, or deaths down while the place upper bound is ≤ 0, would be interesting. None of those is required to pass. The count of `useSkill()` calls from this gate at hp 2 is a soft measure. It is not a pass bar. On sc1 that count is 0 because `skillHp` is 1.

## Exact delta

`tank/scripted/candidates/sc18.js`, sha256 `4635c7b699bf80067036649343f534b8ddd493006bfa052a5d022108c4944ecb`, 17,845 bytes, commit `16e9bf3dd2ca68c05c9813c91aad96e0ecfd1232`. The candidate file was not edited after this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes).

The diff against `sc1.js` is the header comment and two `P` fields. The bytes after `// @@P_END` are the sc1 bytes. A key-by-key compare of the `P` objects differs only in `speech` and `skillHp`.

1. Header names sc18 and records the sc1 base hash.
2. `P.speech` is `"sc18"`.
3. `P.skillHp` is 2.
4. Every other `P` value is the sc1 value, including `skillRivalD` 9.421, `skillLineR` 2, `skillOnThreat` 1, `oneCast` 1, `coverWait` 1, `holdR` 6, `hitFloor` 0.581, `skipShielded` 0, `earlyNoTrade` 21, `approachR` 0, `starRace` 0, `starRaceMargin` -1, `starSteps` 27, `lowRetreatHp` 0, `lineStep` 1, and `retreatR` 3.284.

The gate that reads the parameter is the sc1 gate:

```javascript
  const castSkill = () => { if (!(P.oneCast && cast)) me.useSkill(); cast = true; };
  const threat = incoming(me, game);
  if (P.skillOnThreat && threat && me.skillCd === 0) castSkill();
  if (escapeBombs(me, game, avoid)) return;
  for (const c of blastCells(game)) avoid.add(c); // never path through a live blast cross
  if (P.dodge && (P.dodgeShielded || !shieldUp) && dodge(me, game, avoid)) return;
  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;
  const targets = rivals.filter(r => dist(me.cell, r.cell) <= P.fireRange
    && !(P.skipGuarded && guarded(r)) && !(P.skipShielded && shielded(r)));
  if (!noTrade && shootIfLined(me, game, targets)) return;
  const t = nearest(me, rivals);
  if (P.skillHp > 0 && rivals.length && me.hp <= P.skillHp && me.skillCd === 0 && t.d <= P.skillRivalD) castSkill();
  if (P.skillLineR > 0 && me.skillCd === 0 && !shieldUp && lined(game, rivals, me.cell[0], me.cell[1], P.skillLineR)) castSkill();
```

`t` is the nearest rival. `t.d` is that distance. `castSkill` calls `useSkill()` when this call has not already cast and `oneCast` is 1. With `skillHp` at 2 the hp comparison is true at hp 2 and at hp 1. `skillOnThreat`, `skillLineR`, `oneCast`, the shot filter, and the order of those calls are the sc1 lines.

## Offline design

Paired versus sc1 on the house stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc18.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

This run added `--workers 4` and wrote `--out` to the trace file below. The default worker count on this machine is 4. 200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side, 1,600 matches in the pair. The SE unit is the seed. `z` is 1.645. Wall time was 139.909 seconds. The harness returned exit code 1 because its `pass` field requires the place upper bound to be strictly below 0. That field is not the dig bar. The dig bar is the table below. `verdict.json` is that table.

The hp-2 cast counts are a soft measure. They are not pass bars. `skill_hp2_gates` counts entries to the existing `skillHp` gate while `me.hp === 2`. `skill_hp2_casts` counts those entries on which `useSkill()` runs. The predicate is `!(P.oneCast && cast)`, read before `castSkill()` sets `cast`, then the same `castSkill()` runs. `SC_APPROACH_COUNT=0` loads the file bytes with no counter. `SC_SKILL_COUNT=0` keeps the other counters and skips the hp-2 counters.

Early naked is the harness flag: the last decision before `deaths` increases, with tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance at most 4 from cell `[10, 10]`.

### Map fairness

No map file was replaced. `tank/scripted/engine/platform_maps.json` sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, git blob `e8f515c7189dbba0c410ca759393a0b4ee81d24d`, is the blob at `33e31710`. The file holds 32 maps recorded from public replays on 2026-10-16. Each match draws one of them with `Random(f"platform-map:{match_seed}")` and transposes half the time. The two sides share the match seed, so they share the map and the spawn draw.

The sc1 column reproduced the published house column: place 1.4575, SE 0.025711252850725546, early naked 120/800, mean stars 5.7475, star median 5, deaths 1.31875, kills 4.03, lives 1.68125, score 26.9475, place-4 stars 1.75 on n=20, errors 0, fallbacks 0, stars at first death 1.6823899371069182 on n=636, table kinds ctrl 60 / field 69 / tier 71. That match is the paired-fairness check. The maps stayed frozen.

A 2-seed prefix of the same stream (seed base `65_000_000`, 8 matches a side) was run with the counters and with `SC_APPROACH_COUNT=0`. All 16 outcome rows matched on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. On that prefix the hp-2 counters read sc18 gates 11, casts 11, and sc1 gates 0, casts 0. The sc1 cover counters on that prefix read attempts 95, steps 91, lined-in-hold decisions 604, move decisions 233, go ticks 233, which is the published prefix. The full-stream house-column match above is the check that the 200-seed sc1 side is the published column.

`docs/tank/traces/sc1_params.json` is the sc1 parameter record the vendored scripted test compares with `render_sc` against `candidates/sc1.js`. It is not a product of this paired run.

## PASS

On the paired stream, all of:

- Upper bound of (sc18 place − sc1 place) ≤ 0.
- Faults 0. The harness counts are thrown replies (`errors`) and empty replies (`fallbacks`).
- Early-naked count of sc18 is not higher than sc1.

Interesting signal, not a pass by itself: mean place better than sc1, or early-naked clearly down, or deaths down while the place upper bound is ≤ 0.

## FAIL

Any one of these kills the candidate:

- Place upper bound of (sc18 − sc1) > 0.
- Early-naked count of sc18 worse than sc1.
- Star median of sc18 at least 2 below sc1.
- Any harness error.

## Result

**FAIL.** The place upper bound is above 0. Early naked is 122/800 on sc18 and 120/800 on sc1, so that bar fails too. Mean place is worse than sc1. Deaths are higher than sc1. Faults are 0. The star median is unchanged. Hp-2 `useSkill()` calls from the `skillHp` gate are 1301 on sc18 and 0 on sc1.

| | sc18 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.48625 | 1.4575 |
| Early naked | 122/800 (0.1525) | 120/800 (0.15) |
| Mean stars | 5.5875 | 5.7475 |
| Median stars | 5 | 5 |
| Mean kills | 3.99125 | 4.03 |
| Mean deaths | 1.34625 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 19, mean stars 1.894736842105263 | 20, mean stars 1.75 |
| `skillHp` gate entries at hp 2 | 1318 | 0 |
| `useSkill()` from that gate at hp 2 | 1301 | 0 |

Place delta (sc18 − sc1) is **0.02875**, SE 0.01791393964677624, upper bound **+0.05821843071894692**. By table kind: ctrl 0.04583333333333333 (60 seeds, SE 0.034389174872323514), field 0.0036231884057971015 (69, SE 0.027551371079468985), tier 0.03873239436619718 (71, SE 0.0315781611986308). The sum of the 200 seed-mean deltas is 5.75, and 5.75 / 200 is 0.02875. The sum of the 800 match place differences is 23.0. The place sums are 1189.0 and 1166.0.

510 of the 800 paired matches match on place, stars, kills, deaths, errors, fallbacks, early naked, and stars at first death. 290 matches differ on at least one of those fields. Place differs on 102 matches. 76 seeds have a nonzero seed-mean delta. The extreme seed means are seed 59 at +1.0 and seed 41 at −1.0.

Early-naked flags: 117 matches are early on both sides, 5 are early only on sc18, and 3 are early only on sc1. 122 = 117 + 5 and 120 = 117 + 3.

The hp-2 identity on sc1 is gates 0 and casts 0. sc18 gates 1318 and casts 1301, so 17 gate entries found `oneCast` already true and did not call `useSkill()`. Those 17 entries sit on 17 matches, one each. 644 matches record at least one hp-2 cast. 3 matches record a gate and no cast. 153 matches record no hp-2 gate. Zero sc1 matches record a gate.

Recomputing place, stars, median, kills, deaths, early-naked, errors, fallbacks, the hp-2 counts, and the seed-level upper bound from `paired.json` matches the summary.

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.05821843071894692. |
| Faults 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked not worse than sc1 | **Fail.** 122/800 versus 120/800. |
| Interesting: mean place better | No. 1.48625 versus 1.4575. Seed delta +0.02875. |
| Interesting: early-naked clearly down | No. 122 versus 120. |
| Interesting: deaths down while place upper bound ≤ 0 | No. Deaths 1.34625 versus 1.31875 are up. The place upper bound is above 0, so the clause does not hold. |
| Soft: hp-2 `useSkill()` from the `skillHp` gate | sc18 1301, sc1 0. Gate entries 1318 versus 0. Not a pass bar. |
| Kill: place upper bound > 0 | **Yes.** |
| Kill: early-naked worse | **Yes.** 122 versus 120. |
| Kill: star median down by 2 | No. Medians are 5 and 5. The drop is 0. |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and early naked is higher than sc1. The star median is unchanged, and there were no harness errors. Either kill is enough. Live sc1 stays the control. No TEST tip. No follow-on design. Rows: `docs/tank/traces/sc18_2026-11-08/`. `paired.json` is the harness summary plus the 1,600 per-match rows. `verdict.json` is the bar table.

## Uncertainty

- The value 2 was locked before the run. The file was not edited after commit `16e9bf3dd2ca68c05c9813c91aad96e0ecfd1232`. This result does not open another skill threshold, a cast-path rewrite, a cover rule, a hold change, an approach change, an `earlyNoTrade` change, a floor change, a retreat change, a shield-filter change, or a star-cap change. It does not reopen sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12, sc13, sc14, sc15, sc16, or sc17.
- `P.skillHp` is the only behaviour change. `skillOnThreat` still casts on an incoming shell when `skillCd === 0`. `skillLineR` 2 still casts when a rival within 2 has a clear line and the shield is down. `oneCast` 1 still allows one `useSkill()` per call. Bomb escape, dodge, and a lined shot still return before the `skillHp` line, so a call at hp 2 does not reach the gate when one of those returns first. The order relative to the threat cast, the shot, and `skillLineR` is the sc1 order.
- The hp-2 counts are decision accounting along each side's own path. They are not a place result. sc18 records 1318 gate entries and 1301 `useSkill()` calls. sc1 records 0 and 0. Seventeen sc18 entries reached the gate after this call had already cast, so `castSkill()` did not call `useSkill()` again. The 2-seed prefix matched the uncounted file on all 16 outcome rows. The full-stream sc1 column matches the published house column, so the counters did not move the measured sc1 outcomes.
- Mean stars are 5.5875 versus 5.7475 (stored difference −0.15999999999999925). Mean kills are 3.99125 versus 4.03 (stored difference −0.038750000000000284). Mean deaths are 1.34625 versus 1.31875 (stored difference +0.027499999999999858). Lives are 1.65375 versus 1.68125 (stored difference −0.027499999999999858). Score is 26.45625 versus 26.9475 (stored difference −0.49125000000000085). Stars at first death are 1.6867283950617284 on n=648 versus 1.6823899371069182 on n=636 (stored difference +0.004338457954810249). Place-4 mean stars are 1.894736842105263 on n=19 versus 1.75 on n=20 (stored difference +0.14473684210526305). None of those columns is a separate kill. The kills are the place upper bound and the early-naked count. The star-median kill does not fire.
- Seventy-six seeds move. The place-point sum is +23.0 across 800 matches. The SE of the seed means is 0.01791393964677624, so the upper bound is +0.05821843071894692. That bound is a fail. Early naked is higher, 5 matches early only on sc18 and 3 early only on sc1, and that bar fails. It is not a cue to retune the threshold.
- Ctrl's kind delta is +0.04583333333333333 on 60 seeds. Field is +0.0036231884057971015 on 69 seeds and tier is +0.03873239436619718 on 71 seeds. The decision statistic is the pooled upper bound.
- The opponents are the scripted mixture. The live ladder was not played. Nothing was posted.
- The hp-2 cast count is 1301 on sc18 and 0 on sc1, on 644 of the 800 matches. Place and early naked both get worse on that same change. That split is the result. It does not open a next design.
