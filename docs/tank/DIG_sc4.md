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

Run after the AGX map re-pull. Workstream bc-03b0826c may run this evaluate. This PR only adds the candidate and this note.

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc4.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --seed-base 65000000
```
