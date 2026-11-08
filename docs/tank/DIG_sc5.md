# Tank dig sc5 — terrain DESIGN #2 (not a tip)

**Verdict: FAIL.** Terrain stack **STOP**. Do not open DESIGN #3 (covered hold inside `holdR`). Do not tip. Do not post.

Offline candidate only. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script.

`tank/scripted/candidates/sc5.js` is those live sc1 bytes plus the cover-hold below. Terrain DESIGN #1 is **stopped**: no `lineStep` 4, no above-fire cover-break, and the sc1 lineStep block is not reordered. sc5 does not add the sc2 naked-center exit or the sc3 threat-gated cast. `lowRetreatHp`, `holdR`, `approachR`, and the fire knobs stay at the sc1 values.

## Delta

1. The header names sc5 / terrain DESIGN #2, cites `ea180f6d…`, records that #1 is stopped, and says this file is orthogonal to the sc2 and sc3 cast/exit stacks.
2. `P.speech` is `"sc5"`.
3. `P.lineStep` stays `1`, after the shot, in the sc1 place. `shootIfLined` order and fire priority are unchanged.
4. Cover-hold while `me.hp <= 1`, the shield is down, and the current cell is beside solid (any 4-neighbor passes `solid`, tiles `s` / `b` / `m`):
   - `mayLeaveCover(nx, ny)` is false when that hold is armed and `(nx, ny)` is not beside solid. A false result skips that `drive` / `go` / `follow` / `step`.
   - `goFor` / `route` only accept goals that are beside solid, and the search does not step onto a cell that is not beside solid.
   - Existing `takeKit` (the repair-kit `goFor` sc1 already runs, including the `repairFirstHp` call above the star) clears the hold, so a kit path may leave cover. No new kit logic.

## PASS

On the paired stream below, all of:

- Upper bound of (sc5 place − sc1 place) ≤ 0.
- Faults and harness errors are 0.
- Early-naked rate of sc5 is not worse than sc1.

Soft, not a kill: place-4 mean stars of sc5 stay within 0.5 of sc1.

## FAIL

Any one of these kills the candidate:

- Place delta (sc5 − sc1) ≥ +0.15.
- Star median of sc5 is at least 2 below sc1.
- Early-naked rate of sc5 is worse than sc1.
- Any harness error.

If this dig fails on place or on early-naked, terrain stack **STOP** per Expert. Do not open further terrain knobs from that result.

## Recipe

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc5.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

## Result

**FAIL.** The command above was run on `sc5.js` sha256 `3bf007ad80756fe7201dac92ba44a92d82eabe27bd8e2cf873dd61624ca9a525` (18,378 bytes, commit `69c99d1e`). The candidate file was not edited for this measurement. `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. Nothing was posted.

200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side. `z` is 1.645. The sc1 column matches the sc2 and sc4 digs on this same stream (place 1.4575, early naked 120/800, star median 5, place-4 stars 1.75 on n=20).

| | sc5 | sc1 |
| --- | ---: | ---: |
| Mean place | 1.46375 | 1.4575 |
| Early naked | 129/800 (0.16125) | 120/800 (0.1500) |
| Mean stars | 5.6075 | 5.7475 |
| Median stars | 5 | 5 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 24, mean stars 1.6666666666666667 | 20, mean stars 1.75 |

Place delta (sc5 − sc1) is **+0.00625**, SE 0.025524491883868093, upper bound **+0.04823778914896301**. By table kind: ctrl +0.008333333333333333 (60 seeds), field −0.014492753623188406 (69), tier +0.02464788732394366 (71).

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.04823778914896301. |
| Errors 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked rate not worse than sc1 | **Fail.** 129/800 vs 120/800. |
| Soft: place-4 mean stars within 0.5 of sc1 | **Holds.** 1.6666666666666667 − 1.75 = −0.08333333333333326. |
| Kill: place Δ ≥ +0.15 | No. +0.00625. |
| Kill: star median down by 2 | No. Both medians are 5. |
| Kill: early-naked worse | **Yes.** |
| Kill: any error | No. |

**FAIL.** The place upper bound is above 0, and the early-naked kill fires. The +0.15 place kill does not. Terrain stack **STOP** per Expert. DESIGN #3 (covered hold inside `holdR`) was not opened. Live sc1 stays the control. Rows: `docs/tank/traces/sc5_2026-11-08/`.
