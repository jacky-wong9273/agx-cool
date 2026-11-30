# Why this trainer locked

Parent tip `d0de055d30d641450b05fae1ebb2156ad9026458` (PR #238) cleared the two legal-label faults that had closed the CFR path. Legal and `canRaise` agree on all 13,658 sealed train decisions, chip faults stay 0, and the size-menu clone stays closed (1,087 of 6,198 on the pre-declared menu, 5,111 off). That checkout did not run CFR and did not lock a trainer. This checkout starts from that SHA. Inner and holdout stay hashed and unparsed. If a sentence here and a field in `measurement.json` disagree, the JSON is the count.

## The all-in word is a log label, and the request stays `allin`

The sealed action log uses the token `allin` 0 times. On the longest action prefix of each train hand, 145 entries ship the remaining stack and are typed `raise` (129) or `bet` (16). Every bet/raise entry follows the curbet rule, 11,483 of 11,483. Hero requests of type `allin` are applied as `raise` on 400 of 400 (363 with room in the interval, 37 on an empty interval). `legal` lists `allin` on both sides, so a returned `{type:'allin'}` is on the list. A returned `{type:'bet'}` is not: `bet` occurs in 0 of 13,658 train legal lists.

The engine log was the piece that disagreed. It named the all-in class `allin` even when the chips were an increasing wager. `act(view)` reads that history. A blueprint trained on `allin` tokens would see a word the platform never writes, and a blueprint trained on bet/raise would disagree with the engine's own log. The correction writes an increasing all-in as `bet` when the street has no bet yet and as `raise` otherwise, and writes an all-in that does not increase the street total as `call`. The request class and the legal token stay `allin`. `observation_labels` is not edited. The remeasure is still 13,658 of 13,658, with 0 chip faults and 0 legal or `canRaise` faults. Decisions with `canRaise` false and stack above the call: 0. That spot is not in the train split, and the chip rule for it was not changed.

This is the same kind of fix as the unopened-street word. It is not a new action, and it is not a reason to build a third training path.

## Side pots do not close the path

Train recent records with two winners, paired to the hero decision whose hand id equals `recent.hand`: 24. Of those, 19 split equally, 5 differ by exactly one chip, and 0 differ by more. The extra chip is the engine's earliest seat after the button on 5 of 5. A spread above one chip would have been a layered side pot. None appears. Those records do not carry the previous hand's actions, so layered side-pot identity with the platform stays unchecked. The blueprint's reward is the local engine: zero-sum, odd chip to the earliest seat after the button, and a short stack paid only from the levels it matched. All 29 train outcome nets sum to 0. The observation string `rsi-poker-4.0` against metadata `rsi-poker-4.1` is unchanged and is not treated as a betting-rule edit.

## What is locked, and what is not a clone

The authorized path is a coarse blueprint. The menu is half pot, one pot, and all-in on every street, plus fold and check/call. It is the later-street pair from the 2026-11-20 plan. It is not fit to the 5,111 misses, and that count is not rerun. Half and pot are omitted when the integer misses `[minRaiseTo, maxRaiseTo)`, when they collide, or after four bet/raise actions on the street. They are not snapped onto a min-raise or onto all-in. 63,316 decodes of that menu on the train split were on the legal list. 0 returned `bet`.

The solver is external-sampling Monte Carlo CFR, linear weights, six players, traverser chip delta, deck fixed per traversal. The average strategy is weighted by the traverser's reach because every traverser action is expanded. There is no Nash claim. Search stays out of `act(view)`. The sealed rows are the scorecard the farm script runs after distillation, on train and inner only. A miss of G1 or G2 is expected and is not a reason to move a bar. This measurement does not score G1.

Closed, and left closed: another scalar size loss, offline RL on the 54 files, another v8–v10 self-play run, a piKL anchor on the v3 checkpoint, a nested solve inside `act(view)`, and the hierarchical size-head line.
