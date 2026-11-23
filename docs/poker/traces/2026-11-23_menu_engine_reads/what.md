# What this checkout measured

Parent tip `38aa6dd5ee230d8e574a1f3eae8a95dd3cb163c0` (PR #233), stacked on PR #227 at `b3a60ba385cd8963e543a842a415286e2c6a0e8c`. Docs only. The trainer, `train.sbatch`, `poker/runscript.js`, `sealed.py`, and both `poker.py` engines are unchanged. No tip. No GPU job. The bars are unchanged: exact `0.70`, type `0.85`, postflop `0.45`, both-raise `0.50`, G3 `0.90`.

## Files

- `menu.json` — the nine-entry menu, written before the count. sha256 `1b3e151d685472be8c3370874397fc2819d340fc4594d9f7b3a9284cc41b7d0d`. It declares min-raise, half-pot, one-pot, the GUI open literals 250 and 300, the GUI three-bet literals 850, 1000, and 1020, and the GUI 0.75-pot snap. `rare_open_to` 325 is excluded.
- `measure.py` — the CPU script. It does not import the trainer or torch. It hashes all 54 sealed files, parses the 29 train files, checks `guiDesiredTo` from commit `917d0d6dbd0ae3f1743185b025c0e50614de484d` through a temporary checkout of that commit's three GUI files, replays the train actions on the local engine, and writes `measurement.json`.
- `measurement.json` — the counts. `support` is `neither`. `gui_formula_identity_failures` is 0.
- `why.md` — the argument, with the same counts.

The 54 sealed files were already under `poker/caiduo_hbc/data/` on this tip. They were not rewritten. Inner (8 files, 3,877 decisions) and holdout (17 files, 7,838 decisions) have `decisions_parsed: false`.

## Headline counts

Train decisions parsed: 13,658. Requested `raise`: 6,198. Requested `bet`: 0.

Menu union: **1,087 on-menu, 5,111 off-menu**. Open A closed. Postflop 235 of 3,839. `gui_075` hits 0. Spot-conditional GUI snap 102 of 6,198. G1 ceiling if non-raises and on-menu sizes were perfect: 8,547 of 13,658, short of the 9,561 bar by 1,014.

Engine: v8, v9, and v10 `poker.py` identical. Chip replay `ok` on 13,658 of 13,658. `stack + invested == 10000` with 0 exceptions. Outcome nets sum to 0 on 29 of 29. Open B closed by **3,349** unopened streets labeled `raise` in the observation and `bet` in the engine, and by **83** empty size intervals with platform `canRaise` true. Unclassified legal mismatches: 0.

Act budget: `poker/runscript.js` is 1,184,992 bytes and `poker/v10/export/smoke_gaussian_net0.js` is 1,005,120 bytes, both under 4,194,304. `poker/v8/export/smoke_net0.js` is absent on this tip and was not treated as a failure. README MLP smoke 0.173 ms/act, times 519 decisions, is 0.090 s. CFR iterations run: 0. No Nash claim.

## Verdict

The evidence supports **neither** path. It does not support a pre-declared size-menu clone, and it does not support an engine-diff / CFR-blueprint path while the two legal-label mismatches stand. Both stays open is not what the counts say. No new training paradigm is locked.
