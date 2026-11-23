# Why the two legal labels changed

The #237 read replayed the sealed train split (29 files, 13,658 decisions) and matched every chip field. It closed the engine path on two label faults: 3,349 unopened streets, and 83 empty raise intervals. Inner (8 files, 3,877) and holdout (17 files, 7,838) stayed hashed and unparsed. This checkout starts from that tip, `ef7785419270cc4b3852c3b98bc4aa136bc2f5c4`, and corrects those two labels. It does not recount the raise menu, does not deal a training hand, and does not run CFR.

`measure.py` re-evaluates the pre-correction predicate and `observation_labels` on the same replay. The legacy counts match `2026-11-23_menu_engine_reads/measurement.json`: 3,349, 83, and 0 unclassified. After the correction the same replay is `ok` on 13,658 of 13,658, with 0 legal-set mismatches and 0 `canRaise` mismatches. `minRaiseTo` and `maxRaiseTo` do not move. If a sentence here and a field in `measurement.json` disagree, the JSON is the count.

## Unopened streets say `raise` in `legal` and `bet` in the log

`bet` occurs in 0 of 13,658 train legal lists. The 3,349 faults are flop 1,591, turn 1,085, river 673. Each one has `toCall == 0`, no bet on the street, `canRaise` true on both sides, `raise` in the observation, and `bet` in the old engine list. Chips already agreed, including `minRaiseTo`.

The action log is a second vocabulary, and it already matched. On the longest action prefix of each train hand there are 3,564 `bet` and 7,919 `raise` entries, 11,483 in total, and every one follows the old rule: `bet` when the street has no bet yet, `raise` otherwise. Disagreements: 0. Hero opens are requested and applied as `raise` (3,097 raises, plus 54 all-ins applied as `raise`), with `raise` in `legal` and `bet` absent. Where a later row records that open, the log says `bet` on 2,098 of 2,098. The other 1,053 opens have no later row in that hand.

So the engine was using the log's word in the legal list. The correction puts `raise` in `legal` for every sized aggressive action, including an unopened street. The log rule is unchanged. A blueprint that returns `{type:'bet'}` on that street is still off the legal list. A blueprint that returns `{type:'raise'}` is on it. The next view's action list still shows `bet` for the open, which is what the sealed rows store.

## A short shove has `canRaise` true

`canRaise` in the old engine required the seat to reach a full min-raise (`max_to >= curbet + last_raise`). The sealed rows do not. They set `canRaise` false when the seat cannot put in more than the call.

Cover jams, `stack <= toCall` and `minRaiseTo == maxRaiseTo`, are 248 decisions. Both sides already said `canRaise` false and listed fold, call, and all-in. Those stay false.

The other empty interval is a shove with chips still above the call. That is the 83: turn 42, flop 29, river 12, every one with `toCall > 0`. The platform sets `canRaise` true and lists `raise`. The old engine set `canRaise` false and listed fold, call, and all-in. The prior measurement's requests on these 83 were all-in 37, fold 33, call 13, and raise 0. This script does not rebucket requests. The interval `[minRaiseTo, maxRaiseTo)` is empty, so there is still no sized total. The raise class stays off. All-in stays the action that ships the stack. The short shove still does not reopen the previous raiser. That is the same chip rule as before.

## What this does not clear

The engine log still names the all-in class `allin`. Deduped trace actions use that token 0 times. 145 of them ship the remaining stack and are typed `raise` (129) or `bet` (16). Hero `allin` requests are applied as `raise` on 400 of 400 (37 of them on an empty interval, 363 otherwise). `legal` lists `allin` on both sides, and a returned `{type:'allin'}` is on that list. This dig does not rename the class in the log. The gap is real. It is not a chip bug, and it is not one of the two faults above.

Side-pot payout is not checked. A decision row stops at this seat's turn. Observations say `rsi-poker-4.0` and train metadata says `rsi-poker-4.1`. That pair was already recorded. It did not move blinds, stacks, pot, or the raise interval, and this change does not treat it as a betting-rule edit.

The menu path stays closed. The prior count, 1,087 on-menu and 5,111 off-menu of 6,198 raises, is not rerun and no new grid is built from the misses. CFR iterations run: 0. Hands dealt for training: 0. There is no Nash claim. No trainer is locked. The bars stay exact 0.70, type 0.85, postflop 0.45, both-raise 0.50, and G3 0.90.
