# What

Paired sc35 against sc1 for 1600 seeds × 4 rotations, seed base `73000000`, 4 workers, maps sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2` (the `33e31710` blob). Candidate sha256 `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`, 18,023 bytes. Reference sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, the same bytes as `tank/runscript.js` on main `130e73f0921102c950808c21f306ad68ac049506`.

Command:

```
python3 -m tank.scripted.evaluate paired --cand tank/scripted/candidates/sc35.js --ref tank/scripted/candidates/sc1.js --seeds 1600 --seed-base 73000000 --workers 4
```

Wall time 1183 seconds (`2026-11-09T04:20:07Z` to `2026-11-09T04:39:50Z`). Harness progress reached 12800/12800 at 1182 seconds. Exit code 0.

Verdict **PASS**. Place means 1.469140625 versus 1.475703125. Delta −0.0065625, SE 0.003266973150650793, upper bound −0.0011883291671794458. Errors 0 and fallbacks 0 on both sides. Differing outcome rows 468/6400. Early-naked 983 versus 986 (only sc35: 20, only sc1: 23, exact McNemar p 0.7607916425613439).

TEST tank is version **4**, `code_hash` `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`, created `2026-11-09T04:43:20.007861+00:00`. The version-4 source hashes to the candidate file. MAIN tank stays version 8 `ea180f6d482e`. `tank/runscript.js` was not edited. Poker was not posted.
