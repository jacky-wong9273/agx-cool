# Tank dig sc3 — DESIGN #2 threat-gated cast (not a tip)

**Verdict: FAIL.** Stop stacking casts. Do not open DESIGN #4. Do not open weight-space. Do not tip. Do not start the TEST path. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Ask: authority update 2026-11-08 ~12:00 HKT. Numbers below are this run. The JSON is `docs/tank/traces/sc3_2026-11-08/`.

## Why

sc2 failed the early-naked half bar: 110/800 against sc1 120/800 on stream `65_000_000`, place upper bound +0.064, v7 upper bound −1.110 (`docs/tank/DIG_sc2.md`). The exit was eligible and the block fired. The deaths still happened.

The live trace risk on that fail is that the shield was already spent. On 94/95 cited early deaths a skill command had already been issued that life. A blind earlier cast has nothing left to spend. DESIGN #2 re-times the cast instead. While this life has no star yet (sc1’s center approach), `skillCd === 0`, and the shield is down, sc3 casts only when the nearest rival is within `skillLineR` (2). A shell alone does not spend the shield. The sc2 exit stays above that cast and still returns first.

Open-cell terrain is a separate workstream. This file does not change it.

## What was built

`tank/scripted/candidates/sc3.js`, sha256 `6a6a8cf1a5f12c29458c4fc0e18fa7f8e51e08f85e4536146815b1416a6ff475`, 18,476 bytes. It is `sc2.js` plus three edits:

- speech `"sc3"`
- while `stars === 0` and the shield is down, the opening `skillOnThreat` cast is held unless the nearest rival’s Euclidean distance is at most `skillLineR`
- under the DESIGN #1 exit, and above the shot: if `stars === 0`, the shield is down, `skillCd === 0`, and that rival is inside `skillLineR`, cast

`lowRetreatHp` stays 0. The exit is unchanged: hp ≤ 1, shield down, `skillCd` > 0, stars 0, kit or path to Chebyshev > 4. `sc2.js` was not edited. `tank/runscript.js` was not edited. Nothing was posted.

The early-naked flag is unchanged. The harness now also records `skill_before_death`: a `skill` command issued before the first death. That rate is how the stop rule is applied. It is not part of the early-naked definition.

On 12 open-loop matches (4,118 calls, seed base 91,000,000) sc1’s trajectories replayed through sc3 throw 0 times and disagree on 63 calls. The same calls replayed through sc2 disagree with sc3 on 34 calls, 0 throws. The greeting differs. The first behavioral mismatch versus sc2 inserts `skill` before aim and fire (tick 69).

## How it was measured

Paired versus sc1 on the DIG sc1 stream:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc3.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --min-seeds 200 --seed-base 65000000 --workers 4
```

200 seeds × 4 rotations. The SE unit is the seed. `z` is 1.645. Each side is 800 matches. `candidates/sc1.js` is byte-identical to `tank/runscript.js`. sc1’s place, stars, and early-naked counts on this stream match the sc2 dig’s sc1 column.

v7 gate, same design, with sc3 in the candidate seat:

```text
python3 -m tank.scripted.evaluate gate \
  --cand tank/scripted/candidates/sc3.js \
  --seeds 200 --min-seeds 200 --seed-base 63000000 --workers 4
```

The `pass` field inside `paired.json` is only “place upper bound < 0”. The dig bar is the table below. `verdict.json` is that table.

## Results

### Paired versus sc1 (stream 65,000,000)

| | sc3 | sc1 |
| --- | ---: | ---: |
| Early naked | 115/800 (0.14375) | 120/800 (0.1500) |
| Half of sc1 | 60/800 (0.0750) | |
| Skill command before that death | 115/115 (1) | 120/120 (1) |
| Mean place | 1.50625 | 1.4575 |
| Mean stars | 5.5425 | 5.7475 |
| Median stars | 5 | 5 |
| Mean deaths | 1.35625 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 28, mean stars 1.214286 | 20, mean stars 1.75 |

Place delta (sc3 − sc1) is **+0.04875**, SE 0.034121, upper bound **+0.104879**. By table kind the deltas are ctrl +0.0917 (60 seeds), field +0.0181 (69), tier +0.0423 (71).

Early-naked delta per seed (sc3 rate − sc1 rate) is −0.00625, SE 0.012710, upper bound **+0.014658**. The point estimate is a small drop. 0.14375 is not at or under half of 0.1500.

On this same stream sc2 was 110/800 early and place upper bound +0.063629. sc3 is 115/800 and +0.104879. The re-time did not improve on the exit.

### v7 gate (stream 63,000,000)

| | sc3 | frozen v7 |
| --- | ---: | ---: |
| Mean place | 1.43625 | 2.62375 |
| Early naked | 84/800 (0.105) | 361/800 (0.45125) |
| Skill command before that death | 84/84 (1) | 361/361 (1) |
| Mean stars | 4.37625 | 3.44625 |
| Median stars | 4 | 3 |
| Errors | 0 | 0 |

Place delta (sc3 − v7) is **−1.1875**, SE 0.046035, upper bound **−1.111773**. Per rotation: −1.215, −1.175, −1.285, −1.075. Against three v7s (50 seeds × 4, n=200) sc3 places 1.44, early naked 24/200, errors 0. sc1’s published result on this same stream was delta −1.211, upper bound −1.136 (`docs/tank/DIG_sc1.md` on `33e31710`). That sc1 number was not re-run here. sc2’s measured upper bound on this stream was −1.110453.

## PASS / FAIL

| Bar | Result |
| --- | --- |
| Early-naked rate ≤ half of sc1 | **Fail.** 115/800 vs 60/800. |
| Mean place ≤ sc1 and (sc3 − sc1) upper bound ≤ 0 | **Fail.** Mean 1.50625 vs 1.4575. Upper bound +0.104879. |
| Errors 0 | **Pass.** 0 on both streams, 0 fallbacks. |
| v7 gate upper bound < 0 | **Pass.** −1.111773. |
| Kill: place ≥ +0.15 | No. Delta is +0.04875. |
| Kill: star median down by 2 | No. Both medians are 5. |
| Kill: early-rate miss | **Yes.** |
| Kill: v7 upper bound ≥ 0 | No. |
| Kill: any error | No. |
| Soft: place-4 mean stars worse by > 0.5 | **Yes.** sc1 1.75 (n=20) minus sc3 1.214286 (n=28) is 0.535714. |

**FAIL.** The early-rate kill is the one that fired. Place is worse and the upper bound is above zero, short of the +0.15 kill. The v7 margin is still there.

## Stop

Every remaining sc3 early death on the paired stream had already issued a skill command this life: **115/115**. The v7-gate early deaths are 84/84. The threat gate changed calls (34 open-loop mismatches versus sc2, including a skill inserted before a shot) and did not leave the shield unspent at the death.

Stop stacking casts. Do not open DESIGN #4. Do not open weight-space. Do not tip sc3. Live sc1 stays the control. Expert ACK is the next review. This dig is not a MAIN tip.
