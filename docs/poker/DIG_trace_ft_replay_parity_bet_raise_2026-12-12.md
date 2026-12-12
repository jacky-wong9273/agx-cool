# Fine-tune dataset refused: replay parity `bet` vs `raise`

Date: 2026-12-12 HKT. Branch under diagnosis: `cursor/poker-trace-finetune-16ce` (PR #261 head `903f64a7`). No training, tip, or merge.

## Failure

Dataset build reported `behavior identified for 0 of 985 jobs`, `jobs_refused: 985`, `own_usable: 0`.

Example:

`ffc8420d-941c-407e-bb8b-e6d738441b1f`: replay parity, `training/..._training.jsonl:15` vs replay event 207: `$.legal[1]: 'bet' != 'raise'`.

`pair_own_decisions` compares the rebuilt replay view first and the training observation second (`traces.py`). So the rebuilt view has `legal[1] = 'bet'` and the official export has `'raise'`.

## Cause

`poker/sim/holdem.py` `_spot` appends `"raise" if self.curbet > 0 else "bet"`. `official_view` copies `obs["legal"]` unchanged.

Official v12 training exports in the 985-job corpus through 2026-12-11 08:00 HKT never put `bet` in `legal` (0 rows). When `toCall == 0`, official `legal` is `['check', 'raise', 'allin']` (83,404 rows). Every one of the 985 jobs has at least one such own decision.

Replaying `ffc8420d` locally: 472 own decisions, 122 parity problems. 121 are rebuilt `['check', 'bet', 'allin']` vs official `['check', 'raise', 'allin']` on flop/turn/river with `toCall == 0`. The job source hash is live v12 `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`. Behavior identification is not the failure; jobs are refused at parity first.

A 12-job sample each had this `bet`/`raise` mismatch.

## Second mismatch

The same job also has one `$.canRaise: False != True`. Rebuilt legal `['fold', 'call', 'allin']`, official `['fold', 'call', 'raise', 'allin']`, turn, `toCall` 4608, `minRaiseTo == maxRaiseTo == 6335`, stack 6335.

The simulator comment says a pure shove is not a sized raise, and its legal list does not name `raise` there. Official own rows with `minRaiseTo == maxRaiseTo` and `me.stack > toCall` have `canRaise` true and include `raise` (1,050 facing a bet, 29 with `toCall == 0`). 614 of 985 jobs have at least one such row.

After renaming rebuilt `bet` to `raise` in `legal` only, 5 of 12 sampled jobs still had `canRaise` mismatches. Renaming `bet` alone does not clear the corpus.

## Why tests missed it

`test_traces.py` official parity test is skipped unless `POKER_TRACE_DIR` is set. Synthetic fixtures are built with `official_view`, so their `legal` uses the simulator names and parity holds.

## Label impact if parity were only skipped

`own_label` treats a requested `raise` as the sized action only when `raise` is in `legal`. Official open-street requests are `raise`. A rebuilt view that still says `bet` would drop those labels. `actions.decode` would also emit `bet` when `raise` is absent from `legal`.

`legal_mask` uses `canRaise`, so a false `canRaise` on a pure-shove spot also changes the mask relative to the observation the live policy saw.

## Fix direction

Normalize the rebuilt official view to the platform vocabulary before parity and labeling: map legal `bet` to `raise`, and on the pure-shove spots where the official export sets `canRaise` true and lists `raise`, do the same. Do not loosen the parity check. Not implemented in this diagnosis.
