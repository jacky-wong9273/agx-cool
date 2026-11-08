# Tank dig sc5 — terrain DESIGN #2 (not a tip)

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

This PR does not record that paired run.
