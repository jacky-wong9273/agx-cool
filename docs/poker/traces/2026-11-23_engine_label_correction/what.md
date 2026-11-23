# What this checkout changed

Parent tip `ef7785419270cc4b3852c3b98bc4aa136bc2f5c4` (PR #237), stacked on PR #233 at `38aa6dd5ee230d8e574a1f3eae8a95dd3cb163c0`. Not a tip. No GPU job. No sbatch. The bars are unchanged: exact `0.70`, type `0.85`, postflop `0.45`, both-raise `0.50`, G3 `0.90`.

## Code

`poker/v8/poker.py`, `poker/v9/poker.py`, and `poker/v10/poker.py` stay one file. The new sha256 is `53576240947402e9a8e0358dbcab5adfd462fc12ff8ff78faf428f330b947d75`. The previous sha256, on the #237 tip, was `3b7be0aadcec7909ad6e3e4a7ab906caa2576a35aa5d9d7103f580b8b1b5dde4`.

`observation_labels` is the legal list and `canRaise`. `play_hand` calls it. Two edits, both labels:

- `legal` appends `raise` and never `bet`.
- `canRaise` no longer requires the seat to reach a full min-raise. It is true when the seat can commit more than the call, another player is still in, and the bet may be reopened.

`minRaiseTo` is still `min(curbet + last_raise, bet + stack)`. `maxRaiseTo` is still `bet + stack`. The sized raise class is still off when `minRaiseTo == maxRaiseTo`. The action log still records a postflop open as `bet` and the all-in class as `allin`. `poker/caiduo_hbc/sealed.py`, the trainer, and `train.sbatch` are unchanged. `poker/runscript.js` is unchanged.

`poker/v8/test_engine.py` and `poker/v9/test_engine.py` stay one file. A short shove now expects `canRaise` true, `raise` in `legal`, and the sized class off. An unopened flop expects `legal == ['check','raise','allin']` and an action-log type of `bet`. The 4-seat and 6-seat random runs (20,000 hands each) still finish zero-sum with masks equal to `class_mask`.

## Measurement

`measure.py` hashes all 54 sealed files, parses the 29 train files, and does not parse inner or holdout. It replays recorded actions from a 10,000 reset and scores the legacy predicate and `observation_labels` on that state. `measurement.json` is the count.

| | Before | After |
|---|---:|---:|
| Replay `ok` | 13,658 | 13,658 |
| Chip-field faults | 0 | 0 |
| Unopened street, engine `bet` / observation `raise` | 3,349 | 0 |
| Empty interval, `canRaise` disagrees | 83 | 0 |
| Unclassified legal or `canRaise` faults | 0 | 0 |

Cover jams with both sides `canRaise` false: 248. Empty intervals with chips above the call: 83, now agreeing. Deduped action-log `bet`/`raise` entries matching the curbet rule: 11,483 of 11,483. Action-log token `allin`: 0. Full-stack aggressive log entries: `raise` 129, `bet` 16.

## Verdict

The two faults that closed the engine on the #237 read are gone, and the chips did not have to move. The size-menu path stays closed. The all-in word in the engine's action log still does not match the sealed log. No training paradigm is locked.
