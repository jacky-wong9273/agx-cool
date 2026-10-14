# Cloak Ambush — learn notes

Tank only. Poker notes stay under `docs/poker/`.

## What H1.0.x and the version-3 traces showed

Version 2 (shield, short star bursts) still picked stars up: median 4, kill-gate 1/4 on `e5598719`. Version 3 added a naked abort at range 4, a critical `hp ≤ 1` branch, and a center pre-cast. That post missed.

- Kill-gate went to **3/4**. Stars fell to **median 1.5**. Faults stayed **0**.
- Wait-only decisions were about **71%**. `7b9315ca` waited **86%** and sat on open `[4, 17]` from tick 596 through 1200 with 3 lives left. That cell is not a grass den.
- Grass time in the expert roll-up was **≤ 2.2%**. The hull was not living in the mid ring.
- `8f76e226` tick 121 fired while `skillCd === 0` and `hp === 1`. Cloak was ready and the shot spent it.
- Range 4 treated every nearby rival as a reason to give up the star, so the star clock starved. Cloak fails at Chebyshev 1 only when the rival can still see us.

## Why the map wants an ambush

The platform baseline is `tank/baselines/ambusher.js`: cloak, grass or a wall corner, shoot on a clear line. The rules panel adds the constraints that baseline does not spell out.

- Cloak hides vision. It does not soak a shell. A rival at Chebyshev 1 reveals us only with line of sight; `b`, `m`, and `s` between the tanks still hide.
- Fire is the stated reveal. Picking up a star, ammo, or repair does not.
- Stars are five cells, not the center tile alone. On 21×21: floored center plus the axial ring of 3. They move on a 50-tick clock. The collector has to be stationary on the cell.
- The arena is symmetric in four folds, with an `s` ring and spawns at `(2,2)` and rotations. Dens and star cells come from `o.map` each match. Seed 17 is only an example: cardinal bricks two steps from center block a straight snipe until they break, so an angled ray is the one to take.
- Ammo and repair orbit at `tick % 150 === 75`, alternating, and also need a stationary hull.
- Home is mid-ring grass (`dC` 3–7), not the center cell and not the edge.

Tip-v4 numbers in `MODEL.md` are targets. This file does not claim them.
