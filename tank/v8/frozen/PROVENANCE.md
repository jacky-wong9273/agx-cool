# Frozen league slots

`v5.js`, `v6.js` and `v7.js` are byte-for-byte copies of tipped `tank/runscript.js` blobs.
`tank/runscript.js` on this branch is not modified and is not tipped from here.

`edge.js` (seat 8, pierce) and `hunter.js` (seat 9, boost) are new v8.2 teachers.
They are not tipped blobs, not star farmers, and not checkpoint candidates.
Both are deterministic and do not path to pickups. See `docs/tank/v8/frozen.md`.

| Slot | File | What | Loadout | Commit | Git blob | SHA-256 of the file bytes |
| --- | --- | --- | --- | --- | --- | --- |
| v5 | `v5.js` | agx version 5 shield star-farm | shield | `a8f39f54b89b13abf9d84cfbb7949ffca04092fa` | `847ca076f91201ce2d027fda0edeefc7f5dca1af` | `20c1914c63ead5647cc2fddb1b4077055036f2e8e5d3aec9ee81e45dee365257` |
| v6 | `v6.js` | agx version 6 low-hp D1–D5 | shield | `3c5a8fb880395a6585b9bbd3fec49919831a62a6` | `11fd023abc580c6b5b2f3596857c3ea98fdc1484` | `5ad16ec5f35e1f5b61c7f4b2c0a9cfe0a6644ccb8a6f02c9e4266d9b96728e0d` |
| v7 | `v7.js` | agx version 7, v6 star-farm + ring exit / safe repair (MAIN live) | shield | `4637a5b` (shipped `922598a`) | `023fa6331b9e9e60757872064ca9b2305a032056` | `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719` |

The star-farm blob's first comment still says "v6 shield star-farm". That is the text at `a8f39f5`. The low-hp script names that same commit as agx version 5, and the later numbering note (`95e03d8`) calls the star-farm v5 and the D1–D5 build v6. The bytes are unchanged.

`git hash-object tank/v8/frozen/v5.js` is `847ca076f91201ce2d027fda0edeefc7f5dca1af`.
`git hash-object tank/v8/frozen/v6.js` is `11fd023abc580c6b5b2f3596857c3ea98fdc1484`.
`git hash-object tank/v8/frozen/v7.js` is `023fa6331b9e9e60757872064ca9b2305a032056`.

v7 (v8.12a, TK-M5) is the bot live on the MAIN account: the version-7
submission, `tank/runscript.js` at `4637a5b` and `922598a`. It is not the
`tank/runscript.js` on today's `main` branch. That file has been the v8.6 TEST
bytes since `82cbdcb` (blob `cfb31424`, sha256 `e2a26cd7…`), which is on
neither live account. The pool takes the MAIN bot because it is the live bar
that a v8.12a TEST tip has to beat (`gate_v7.py`).
