# Frozen league slots

`v5.js` and `v6.js` are byte-for-byte copies of tipped `tank/runscript.js` blobs.
`tank/runscript.js` on this branch is not modified and is not tipped from here.

`edge.js` (seat 8, pierce) and `hunter.js` (seat 9, boost) are new v8.2 teachers.
They are not tipped blobs, not star farmers, and not checkpoint candidates.
Both are deterministic and do not path to pickups. See `docs/tank/v8/frozen.md`.

| Slot | File | What | Loadout | Commit | Git blob | SHA-256 of the file bytes |
| --- | --- | --- | --- | --- | --- | --- |
| v5 | `v5.js` | agx version 5 shield star-farm | shield | `a8f39f54b89b13abf9d84cfbb7949ffca04092fa` | `847ca076f91201ce2d027fda0edeefc7f5dca1af` | `20c1914c63ead5647cc2fddb1b4077055036f2e8e5d3aec9ee81e45dee365257` |
| v6 | `v6.js` | agx version 6 low-hp D1–D5 | shield | `3c5a8fb880395a6585b9bbd3fec49919831a62a6` | `11fd023abc580c6b5b2f3596857c3ea98fdc1484` | `5ad16ec5f35e1f5b61c7f4b2c0a9cfe0a6644ccb8a6f02c9e4266d9b96728e0d` |

The star-farm blob's first comment still says "v6 shield star-farm". That is the text at `a8f39f5`. The low-hp script names that same commit as agx version 5, and the later numbering note (`95e03d8`) calls the star-farm v5 and the D1–D5 build v6. The bytes are unchanged.

`git hash-object tank/v8/frozen/v5.js` is `847ca076f91201ce2d027fda0edeefc7f5dca1af`.
`git hash-object tank/v8/frozen/v6.js` is `11fd023abc580c6b5b2f3596857c3ea98fdc1484`.
