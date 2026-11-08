# Tank dig sc4 — terrain DESIGN #1 (not a tip)

Offline candidate only. Live `tank/runscript.js` stays sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. This dig does not post, does not run `./scripts/submit.sh`, and does not replace the live script.

`tank/scripted/candidates/sc4.js` is those live sc1 bytes. `tank/scripted/candidates/sc1.js` on this branch is the same hash. sc4 is not built from sc2. It does not add the sc2 naked-exit block, and it does not add sc3's early-naked threat-gated cast. `lowRetreatHp`, `holdR`, and `approachR` stay at the sc1 values.

## Delta

1. The header names sc4 / terrain DESIGN #1, cites `ea180f6d…`, and says this candidate is orthogonal to sc3.
2. `P.speech` is `"sc4"`.
3. `P.lineStep` is `3` (sc1 is `1`).
4. While the shield is down, the lineStep cover-break runs above `shootIfLined`:
   - A liner is a rival within Chebyshev `P.lineStep` with LOS (`shotDir(game, r.cell, me.cell) >= 0`).
   - Steps are the sc1 three, in the sc1 scan order: hull, then `hull+1`, then `hull+3`.
   - A step is legal when the cell is passable, not in `avoid`, and `shotDir` from every liner to that cell is `< 0`.
   - Among legal steps, a cell beside solid terrain wins. Solid is the existing helper: tile `s`, `b`, or `m`. Otherwise the first legal step in that scan order is taken.
   - A legal step is `drive`n and the decision returns before fire. No legal step falls through to fire.
5. While the shield is up, sc1 order stands: fire first, and the early break does not run. The late lineStep block that sc1 ran after star pickup is removed. That block ran only while unshielded, and the early break replaces it. Shielded lives did not use it, so it is not kept as a shielded-only path.

## PASS

On the paired stream below, all of:

- Upper bound of (sc4 place − sc1 place) ≤ 0.
- Faults and harness errors are 0.
- Early-naked rate of sc4 is not worse than sc1.

Soft, not a kill: place-4 mean stars of sc4 stay within 0.5 of sc1.

## FAIL

Any one of these kills the candidate:

- Place delta (sc4 − sc1) ≥ +0.15.
- Star median of sc4 is at least 2 below sc1.
- Early-naked rate of sc4 is worse than sc1.
- Any harness error.

## Recipe

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc4.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```

## Map re-pull

Thirty own-entry training exports from the 08:18 HKT fresh window (ordinals 379–515), every one source hash `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. The file sha256 matches the hash already stored on the match row (30/30). Bands, even across ordinals: 10 `early_naked_center`, 10 mid (place 2 and place 3, five each, not early-naked), 10 place 1 that are not early-naked. Files: `docs/tank/traces/2026-11-08_sc4_maps/`.

Observation keys on those exports are `board`, `bombs`, `center`, `events`, `first`, `map`, `me`, `pickups`, `rivals`, `shells`, `size`, `tick`. There is no height or elevation field. `me` has no z.

At the last alive decision before the first `died` event, applying sc4's own break rule (lineStep 3, scan hull / hull+1 / hull+3, passable, not a rival cell and not a blast cell, breaks every liner, prefer a cell beside `s`/`b`/`m`):

| Band | n | Tile `.` | A liner within 3 | Legal break step | Beside-solid break | Shield up |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| early naked | 10 | 9 | 9 | 3 | 1 | 0 |
| mid | 10 | 10 | 9 | 4 | 3 | 0 |
| place 1 | 10 | 9 | 7 | 2 | 1 | 0 |

Open ground at the first death shows up on place 1 as well as on the early deaths. A legal one-step break is a minority in each band (3/10, 4/10, 2/10). That agrees with the Expert read already on the record: open-cell fighting hygiene is weakly correlated, it is not the early-naked root, height is not in the observation, and the earlier full-run map read was only the 15 early-naked-biased raws on #130. These 30 files do not replace that read. They are the re-pull this dig asked for. The trace call on the hypothesis stays **SUPPORTS-WEAK**. The bar below is the controller measurement.

## Result

**FAIL.** The command above was run on `sc4.js` sha256 `c6d6f24bdadf9d679eb2a1d53640eacc00899b47f1e2a4bbf64a7ac15cef36aa` (17,625 bytes, commit `5e6bc37b`). `candidates/sc1.js` and `tank/runscript.js` are both `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. The candidate file was not edited for this measurement. Nothing was posted.

200 seeds × 4 rotations, stream `65_000_000`, 800 matches a side. `z` is 1.645. The sc1 column matches the sc2 dig on this same stream (place 1.4575, early naked 120/800, star median 5, place-4 stars 1.75 on n=20).

| | sc4 | sc1 |
| --- | ---: | ---: |
| Mean place | 2.195 | 1.4575 |
| Early naked | 170/800 (0.2125) | 120/800 (0.1500) |
| Mean stars | 4.88375 | 5.7475 |
| Median stars | 4 | 5 |
| Errors | 0 | 0 |
| Fallbacks | 0 | 0 |
| Place-4 matches | 98, mean stars 1.8878 | 20, mean stars 1.75 |

Place delta (sc4 − sc1) is **+0.7375**, SE 0.039538, upper bound **+0.802541**. By table kind: ctrl +0.9625 (60 seeds), field +0.6413 (69), tier +0.6408 (71).

| Bar | Result |
| --- | --- |
| Place upper bound ≤ 0 | **Fail.** +0.802541. |
| Errors 0 | **Pass.** 0 errors, 0 fallbacks, both sides. |
| Early-naked rate not worse than sc1 | **Fail.** 170/800 vs 120/800. |
| Soft: place-4 mean stars within 0.5 of sc1 | **Holds.** 1.8878 − 1.75 = +0.138. |
| Kill: place Δ ≥ +0.15 | **Yes.** +0.7375. |
| Kill: star median down by 2 | No. 4 versus 5, down by 1. |
| Kill: early-naked worse | **Yes.** |
| Kill: any error | No. |

**FAIL.** The place kill and the early-naked kill both fire. `lineStep` 4 was not run: the place delta is past +0.15, so that soft follow-up does not open. Terrain DESIGN #2 (do not leave cover while naked) and DESIGN #3 (covered hold inside `holdR`) were not built. sc2 and sc3 were not stacked onto this file. Live sc1 stays the control.
