# Frozen opponents

v8.6 does not seat these scripts in a training table. Their ids sit above the twelve nets: edge 12, hunter 13, v5 14, v6 15. `--farmers 0` (the default) leaves all four out. `--farmers 1` seats v5 in place of one shield net. The scripted held-league probes still load v5 and v6. `--league v85` is the previous roster: edge 8, hunter 9, v5 10, v6 11, inside the 12-seat shuffle. The file bytes are unchanged.

On that v8.5 roster, slots 10 and 11 play the tipped scripts, copied byte for byte. This branch does not tip them again. Slots 8 and 9 are v8.2 teachers. They are not copies of a tipped blob and they are not tip candidates.

| Slot | Path | Script | Loadout | Commit | Git blob | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| v5 | `tank/v8/frozen/v5.js` | agx version 5 star-farm | shield | `a8f39f54b89b13abf9d84cfbb7949ffca04092fa` | `847ca076f91201ce2d027fda0edeefc7f5dca1af` | `20c1914c63ead5647cc2fddb1b4077055036f2e8e5d3aec9ee81e45dee365257` |
| v6 | `tank/v8/frozen/v6.js` | agx version 6 low-hp D1–D5 | shield | `3c5a8fb880395a6585b9bbd3fec49919831a62a6` | `11fd023abc580c6b5b2f3596857c3ea98fdc1484` | `5ad16ec5f35e1f5b61c7f4b2c0a9cfe0a6644ccb8a6f02c9e4266d9b96728e0d` |

Check the copies:

```bash
git hash-object tank/v8/frozen/v5.js   # 847ca076f91201ce2d027fda0edeefc7f5dca1af
git hash-object tank/v8/frozen/v6.js   # 11fd023abc580c6b5b2f3596857c3ea98fdc1484
sha256sum tank/v8/frozen/v5.js tank/v8/frozen/v6.js
```

The star-farm file's opening comment still says "v6 shield star-farm". That sentence is inside blob `847ca076`. The D1–D5 script at `3c5a8fb` calls `a8f39f54` agx version 5, and `95e03d8` is the numbering correction that makes the star-farm v5 and the low-hp build v6. Both loadouts are `shield`.

## v8.2 teachers (seats 8 and 9)

These two replaced free nets 8 and 9 on the v8.5 roster. The PR #40 run is why: v5 and v6 vacuum the stars, and two more free nets in that same vacuum do not learn to take a star or to fight. Edge and hunter are deterministic (`Math.random` is not in either file) and they do not path to a star or any other pickup. v8.6 does not seat them. `--league v85` still does: warm rounds put edge, hunter, v5, and v6 together, and full rounds shuffle all 12 seats. The seat numbers in the table below are the v8.5 ids. v8.6 loads the same files at 12 and 13.

| Seat | Path | Role | Loadout |
| --- | --- | --- | --- |
| 8 | `tank/v8/frozen/edge.js` | patrol the outer passable ring, shoot the nearest visible rival | pierce |
| 9 | `tank/v8/frozen/hunter.js` | chase the scoreboard leader, boost to close | boost |

No blob hash is pinned here. The files are source in this cut, and the unit tests lock the loadout string and the absence of `Math.random`. v5 and v6 stay the byte-for-byte copies above.

Both files enter through `act(o) = TankKit.step(o, onIdle)`. The kit calls `onIdle(me, rivals, game)` and returns `{commands, speech, loadout?}`, with `loadout` only when `o.first` is true. The observation fields that `act` receives are listed in `docs/tank/v8/README.md`.
