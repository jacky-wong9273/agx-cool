# Tank dig sc2 — DESIGN #1 cooldown exit (not a tip)

**Verdict: FAIL.** Next Jacky call: **stack DESIGN #2** as a new offline file on top of this block. Do not tip. Do not open the TEST path. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`.

Ask: Jacky GO 2026-11-08 ~00:38 HKT. The run finished the same hour. Numbers below are this run. The JSON is `docs/tank/traces/sc2_2026-11-08/`.

## Why

Live sc1 dies early in the center while the shield is on cooldown and no star is banked: 95/399 hashed MAIN matches, 9/48 in the 20:31 HKT window, place 1 is 11/106 over the full run (`docs/tank/traces/2026-11-07_22hkt_v9_why.md`). On 94/95 of those deaths the hull is already inside Chebyshev 4 when hp first hits 1, and the shield command has already been spent. The median gap from that hp drop to the death is 8 ticks. A ring-exit that is eligible on the trace is not yet a measured survival gain. This dig measures it.

## What was built

`tank/scripted/candidates/sc2.js`, sha256 `961c033b8d1e265b9b603230226064f14829433b0882009c4096e1316385d58d`, 17,720 bytes. It is the live `tank/runscript.js` bytes plus two edits:

- speech `"sc2"`
- one block above `shootIfLined`, after dodge: while `hp <= 1`, the shield effect is down, `skillCd > 0`, and `stars === 0`, take a repair kit in range, otherwise path to a cell with Chebyshev > 4 from `floor(center)` that no rival lines within 8. If that cell is already safe, aim and wait.

`lowRetreatHp` stays 0, so the older rival-gated retreat (which also runs after stars are banked) stays off. `tank/runscript.js` was not edited. Nothing was posted.

The harness now scores **early naked** on every seat: the last decision before `deaths` increases, flagged when tick < 400, hp is 1, `shieldHp` is 0, stars are 0, and Chebyshev distance from cell `[10, 10]` is at most 4. `evaluate.py` did not report that flag. The unit test is `tank/scripted/tests/test_early_naked.py`.

On 12 open-loop matches (4,118 calls, seed base 91,000,000) sc2 throws 0 times and disagrees with sc1 on 41 calls. The first call disagrees only in the speech string. Later disagreements replace a shot with a turn and a go, which is the block sitting above the shot.

## How it was measured

Paired versus sc1 on the DIG sc1 stream the tuner did not use for the final pick:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc2.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --min-seeds 200 --seed-base 65000000 --workers 4
```

200 seeds × 4 rotations. The SE unit is the seed. `z` is 1.645. Each side is 800 matches. `candidates/sc1.js` is byte-identical to `tank/runscript.js`.

v7 gate, same design sc1 passed, with sc2 in the candidate seat:

```text
python3 -m tank.scripted.evaluate gate \
  --cand tank/scripted/candidates/sc2.js \
  --seeds 200 --min-seeds 200 --seed-base 63000000 --workers 4
```

The `pass` field inside `paired.json` is only “place upper bound < 0”. The dig bar is the table below. `verdict.json` is that table.

## Results

### Paired versus sc1 (stream 65,000,000)

| | sc2 | sc1 |
| --- | ---: | ---: |
| Early naked | 110/800 (0.1375) | 120/800 (0.1500) |
| Half of sc1 | 60/800 (0.0750) | |
| Mean place | 1.48375 | 1.4575 |
| Mean stars | 5.705 | 5.7475 |
| Median stars | 5 | 5 |
| Mean deaths | 1.31375 | 1.31875 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 26, mean stars 1.269 | 20, mean stars 1.75 |

Place delta (sc2 − sc1) is **+0.02625**, SE 0.022723, upper bound **+0.063629**. By table kind the deltas are ctrl +0.0375 (60 seeds), field +0.0326 (69), tier +0.0106 (71).

Early-naked delta per seed (sc2 rate − sc1 rate) is −0.0125, SE 0.010142, upper bound **+0.004183**. The point estimate is a small drop. The upper bound is above zero, and 0.1375 is not at or under half of 0.1500.

### v7 gate (stream 63,000,000)

| | sc2 | frozen v7 |
| --- | ---: | ---: |
| Mean place | 1.4375 | 2.62375 |
| Early naked | 91/800 (0.11375) | 361/800 (0.45125) |
| Mean stars | 4.29 | 3.44625 |
| Median stars | 4 | 3 |
| Errors | 0 | 0 |

Place delta (sc2 − v7) is **−1.18625**, SE 0.046077, upper bound **−1.110453**. Per rotation: −1.24, −1.19, −1.28, −1.035. Against three v7s (50 seeds × 4, n=200) sc2 places 1.47. sc1’s published result on this same stream was delta −1.211, upper bound −1.136 (`docs/tank/DIG_sc1.md` on `33e31710`). That sc1 number was not re-run here.

## PASS / FAIL

| Bar | Result |
| --- | --- |
| Early-naked rate ≤ half of sc1 | **Fail.** 110/800 vs 60/800. |
| Mean place ≤ sc1 and (sc2 − sc1) upper bound ≤ 0 | **Fail.** Mean 1.48375 vs 1.4575. Upper bound +0.063629. |
| Errors 0 | **Pass.** 0 on both streams, 0 fallbacks. |
| v7 gate upper bound < 0 | **Pass.** −1.110453. |
| Kill: place ≥ +0.15 | No. Delta is +0.02625. |
| Kill: star median down by 2 | No. Both medians are 5. |
| Kill: early-rate miss | **Yes.** |
| Kill: v7 upper bound ≥ 0 | No. |
| Kill: any error | No. |
| Soft: place-4 mean stars worse by > 0.5 | No. sc1 1.75 (n=20) minus sc2 1.269 (n=26) is 0.481. |

**FAIL.** The early-rate kill is the one that fired. Place is a little worse and the upper bound is above zero, short of the +0.15 kill. The v7 margin sc1 is on MAIN for is still there.

## Next call

Stack DESIGN #2 (center pre-cast on approach) under this sc2 block, as a new offline candidate. Do not tip sc2. Do not start the TEST path. Hold live sc1. Weight-space search stays deferred. DESIGN #2 was not built in this dig.
