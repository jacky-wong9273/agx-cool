# Poker training plan — 2026-11-20

**Status:** `cfr-blueprint-v1` is locked. It is a coarse external-sampling Monte Carlo CFR blueprint on the local 6-max engine, distilled into one `act(view)`. It is not a clone of 財多身子弱, not a Nash claim for six players, and not a tip. G1, G2, and G3 stay the clone contract and are not the training target. This file does not revise `caiduo-hbc-line-v1`, `v2`, or `v3`. It does not add a v4 head or a v4 penalty. It does not change `poker/caiduo_hbc/sealed.py`, that line's `train.sbatch`, or `poker/runscript.js`. It does not start a GPU job, open the holdout, or post a tip. The bars stay at the sealed values. The sections through "Label correction after that read" are the record that closed the other paths. The lock is the last section.

The notes for the 2026-11-20 plan are `docs/poker/traces/2026-11-20_training_paradigm/`. `evidence.json` is the parsed job log. `sources.json` is the literature, with what transfers and what does not. If a sentence here and a field in `evidence.json` disagree, the JSON is the count.

A later checkout ran the two CPU reads this plan left open. The counts are `docs/poker/traces/2026-11-23_menu_engine_reads/`. The menu path closed: 1,087 of 6,198 train raises sit on the pre-declared menu and 5,111 do not. That read matched the engine's chips on all 13,658 train decisions and found two label faults. A following checkout corrected the labels. The remeasure is `docs/poker/traces/2026-11-23_engine_label_correction/`: those 3,349 and 83 faults go to 0, and the chips stay matched. That checkout still did not name a trainer. This one does, in the last section. The bars are unchanged.

## What is settled

The hierarchical behavior-cloning line stops. Three measurements missed the bars: the v1 first fit, v2 size-in-big-blinds (job 141271), and v3 big-blind offset with the size loss stopped before the trunk (job 141877). Job 141877 is a clean G0 pass and a miss. Early stop after epoch 19 is the sealed patience rule. The kept epoch is 14. G1 is false on the train split as well as on the inner split, so the miss is not an inner-only generalization gap. G3 was not run. The holdout rows stayed unparsed (`holdout_decisions_parsed` 0).

The log confirms the pairing Jacky accepted for v3. It does not select the next trainer. On every one of the 19 printed epochs, inner type minus inner exact equals the both-raise denominator minus both-raise exact. At epoch 14 that common value is 1379: the type-correct misses are agreed raises with the wrong integer. Size loss and type loss are both lower at epoch 19 than at epoch 14, and the decoded raise integer stays in the tens out of about 1,400 to 1,600 agreed raises. Naming another size head, another scalar penalty, or another stop-grad from that identity would invent a recipe. That conclusion stands. This plan is not that recipe.

Official MAIN poker is GUI-MOCK-1 at platform version 11. Official TEST poker is still version 3. Open PR [#211](https://github.com/jacky-wong9273/agx-cool/pull/211) records the gui tables-and-rules tip. Open PR [#216](https://github.com/jacky-wong9273/agx-cool/pull/216) already stated that live MAIN was GUI-MOCK-1 v11. This checkout did not re-read the platform. `origin/main` at the fetch for this note is `bf7f57c370a27b06306fcccabb8b688919493db5`, whose poker MODEL bullets still describe the earlier v10 reads. A learned policy that could later earn a tip is the subject of this plan. Retipping the mock is not.

## Two objectives, kept apart

| Objective | What it asks | Where it is scored | What a pass would mean |
| --- | --- | --- | --- |
| Clone contract | Does this checkpoint request the same action object as 財多身子弱? | G1, G2, G3 on the sealed 54-job split | A mock of that seat on the sealed jobs. A G3 pass would still not be a license to edit `poker/runscript.js`. |
| Tip objective | Can a legal `act(view)` win chips on `poker-4-cash` / `rsi-poker-4.1` well enough that Jacky later tips it in place of GUI-MOCK-1? | A future match measurement Jacky would have to authorize separately | A shipping candidate. It is not a pass of G1, G2, or G3. |

The literature that beats humans at poker optimizes the second column's ancestor (low exploitability, or empirical chip EV against humans) and does not score exact `to` against a named seat. The measurements in this repo optimize the first column and have missed it three times. One training run is not both objectives. Locking a single paradigm would require choosing one of them, and the evidence for that choice is not in the log or in the papers.

The bars are unchanged:

| Gate | Threshold | Integer on the sealed denominator |
| --- | --- | --- |
| G1 exact, train | 0.70 | 9561/13658 |
| G2 exact, inner | 0.70 | 2714/3877 |
| G2 type, inner | 0.85 | 3296/3877 |
| G2 postflop exact | 0.45 | 763/1694 |
| G2 both-raise exact | 0.50 | at the checkpoint's own both-raise denominator. At epoch 14 of job 141877 that is 700/1400. At v2's kept denominator it remains 515/1029. |
| Legality | 0 | 0 |
| G3, only after G1 and G2 | 0.90 on both holdout sets | 7055/7838 and 1632/1813 |

Patience stays a gain of 0.005 in inner exact. From 1600/3877 the next epoch that resets patience is 1620/3877, a step of 20 decisions. v3's inner exact is 17 above v1's 1583. That is inside one patience step.

## What job 141877 scored

Stdout is `docs/poker/traces/2026-11-20_training_paradigm/slurm-141877.out` (sha256 `102d97c336199c8ce9718279928b38a2ad3053c318a84c43ae078c12f55dec3a`). The run directory on the farm, `HOME/caiduo-hbc/runs/size-bb-offset-stopgrad`, was not in the attached pack. `best.pt`, `history.jsonl`, `g1.json`, and `g2.json` for v3 were not loaded. Street splits and a checkpoint hash for v3 are not claimed. The epoch lines below are the stdout.

G0 passed. Manifest `1c22184fadb49eedf06930a9300d7e2a03d026ea49da6e80cac4260094eb8f70`. Rows 13658/3877/7838. Original four 1813. `label_illegal` 0. `recent_flag` false. Parameter count 77415. Replay checked 37, skipped 0. The observation `rules` string is `rsi-poker-4.0` on all 17535 parsed train and inner decisions. Metadata `rules_version` still had to be `rsi-poker-4.1` or G0 would have aborted. That pair was already written into the v1 protocol. The trainer records it and does not use it as a feature.

The printed GPU is an RTX 4080 SUPER. Job 141872, included beside the log, exited in the dependency check because a v2 protocol hash did not match the lock. It is not a fit.

| Run | Kept epoch | Train exact | Inner exact | Inner type | Postflop | Both-raise | Gates |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| v1 first fit | 14 | 5965/13658 | 1583/3877 | 2921/3877 | 308/1694 | 0/1338 | G1 false, G2 false, G3 null |
| v2 job 141271 | 8 | 5193/13658 | 1341/3877 | 2367/3877 | 246/1694 | 3/1029 | G1 false, G2 false, G3 null |
| v3 job 141877 | 14 | 6017/13658 | 1600/3877 | 2979/3877 | 299/1694 | 21/1400 | G1 false, G2 false, G3 null |

Legality is 0 on the scored checkpoints and on every printed v3 epoch. v3 type is 58 above v1 and well above v2's 2367. v3 exact is 17 above v1. The v2 size loss was `log1p` of a chip error over the big blind. The v3 size loss is a mean absolute offset in big blinds (2.236 at epoch 14, 2.141 at epoch 19). Those two numbers are different units and are not a cross-version score.

After epoch 14, type loss fell on each epoch through 19 (0.524 to 0.490). Size loss fell from epoch 14 to epoch 19, with one uptick from epoch 16 (2.195) to epoch 17 (2.202). The highest both-raise exact in the log is epoch 18 at 33/1558, and that epoch's inner exact is 1538/3877, so the sealed selection rule correctly kept epoch 14. The integer did not follow the loss.

Prior measurements, still in force as evidence and still unmerged: PR [#214](https://github.com/jacky-wong9273/agx-cool/pull/214) closed-rule cells, PR [#216](https://github.com/jacky-wong9273/agx-cool/pull/216) richer ladder (expanded holdout 3950/7838 exact, both-raise `to` 430/2036), PR [#217](https://github.com/jacky-wong9273/agx-cool/pull/217) the v1 protocol, PR [#222](https://github.com/jacky-wong9273/agx-cool/pull/222) the v2 size loss, PR [#226](https://github.com/jacky-wong9273/agx-cool/pull/226) the v2 diagnosis, PR [#227](https://github.com/jacky-wong9273/agx-cool/pull/227) the v3 trainer this plan is written against. #226 said the loss form was not locked. v3 implemented the one pairing Jacky then accepted. The result is the table above.

## Data this project actually has

The training set is the 54 sealed public projections in `poker/caiduo_hbc/data`. Same bytes for v1, v2, and v3. Split, from the v1 JSON and still the split G0 checks:

| Role | Jobs | Rows | Use |
| --- | ---: | ---: | --- |
| Train | 29 | 13658 | The only rows a clone may fit |
| Inner | 8 | 3877 | Epoch selection and G2 |
| Holdout, including the original four (1813) | 17 | 7838 | G3, once, after G1 and G2. Has not been parsed. |

Each row is `recorded_policy_input` for one decision of 財多身子弱 (`1793c2a2-0309-4ada-b684-63f7b36033f2` on `b70f410e-2e0b-5136-8883-2e81f340cb7e`). The label is the requested action. There is no player version id. The 54 jobs span `2026-11-12T22:43:14Z` through `2026-11-13T18:03:19Z`. Opponent source and weights are not a training input. The other five seats are not a labeled population. Public replay is the applied action, and showdown hole cards are not a feature under the sealed protocol.

That dataset can supervise a map from the public observation to the requested action. It can score a frozen policy with the existing G1 and G2 counters, without fitting on those labels. It cannot:

- supply the counterfactual value of an action the seat did not take, which is the update CFR, Monte Carlo CFR, Deep CFR, and ReBeL require;
- answer what the seat would do on a state the learner reached, which is the query DAGGER requires;
- act as an unlimited self-play engine. The platform runs rated matches. It does not offer a training API that resets a table for our policy.

Extra simulation, if a later plan needs it, has to be local. `poker/v8`, `poker/v9`, and `poker/v10` already contain a pure-Python 6-max engine their READMEs describe as aligned with rsi-poker-4.1: blinds 50/100, 10,000 chips reset every hand, no ante, side pots, zero-sum chip deltas, `allin` legal when `canRaise` is false. That engine is not the platform. Self-play on it has already been trained. The discrete 6-way head collapsed to shove/fold (raise buckets won 0% of about 40k decisions, `poker/v8/README.md`). The continuous league PPO collapsed to a foldbot near 19.2M table-hands. Those runs are the local evidence against starting the same self-play again.

A shipped policy also has to fit the act budget recorded in `poker/v8/README.md`: about 0.2 s per act, 20 s CPU cumulative per seat, source at most 4 MiB, action at most 64 KiB, JS heap 128 MiB, and no hidden state carried across the platform's phase boundary. The v10 ship meets the stateless clause by replaying its GRU from zero on every call. Pluribus's live search (two CPUs, up to 128 GB, a blueprint resident in memory) and DeepStack's continual re-solve sit outside that budget. A small net or a table can sit inside it. The v10 runscript is 1,184,992 bytes. GUI-MOCK-1 is a table.

## Literature, and the cut that matters

Full citations, dates, and the per-paper transfer notes are in `sources.json`. Read 2026-11-20. The cut that decides this plan:

**Six-max no-limit has one primary existence proof, and it is self-play plus search, not cloning.** Pluribus (Brown and Sandholm, Science, 30 August 2019) beat professionals at six-player no-limit with blinds 50/100 and a fresh 100 big blinds each hand. The blueprint is Monte Carlo CFR with Linear CFR. Sizes are pot fractions, from a handful on later streets (0.5 pot, 1 pot, all-in) up to 14 on some early decisions. Slightly off-tree bets use the pseudo-harmonic mapping (Ganzfried and Sandholm, IJCAI 2013). Depth-limited search with four biased continuations is what made the flop tractable with more than two players. The paper states that the method is not guaranteed to converge to Nash with more than two players, and that the goal they adopted is empirical strength. MacQueen and Wright (NeurIPS 2023) show why that caveat is structural: multiplayer self-play can produce a strategy that was fine against its training partners and vulnerable to a new opponent. The live field here is a new opponent. It includes GUI-MOCK-1 and 財多身子弱.

**Everything with a Nash argument is heads-up.** CFR (Zinkevich et al., NIPS 2007), Monte Carlo CFR (Lanctot et al., NIPS 2009), CFR+ (Tammelin, 2014), Libratus (Science, 26 January 2018), DeepStack (Science, 2017), Deep CFR (ICML 2019), ReBeL (NeurIPS 2020), Student of Games (Science Advances, 15 November 2023), DecisionHoldem (arXiv, 27 January 2022), and AlphaHoldem (AAAI 2022) are heads-up, or are theories whose guarantee stops at two-player zero-sum. Heads-up limit is the game that was solved (Bowling et al., Science, 9 January 2015). Student of Games reduces about 20,000 bet sizes to 4 or 5 and still searches at test time. AlphaHoldem is the one that matches our deployment shape, a single forward pass, and it is also the family this repo has already watched collapse.

**The sealed traces support behavior cloning, and behavior cloning has missed on its own rows.** Pomerleau (NIPS 1988) is the method. Ross, Gordon, and Bagnell (AISTATS 2011) explain why an offline clone can drift once it leaves the expert's states. They do not explain 6017/13658 train exact. The features mostly determine the label: the v2 note counted 17512 keys of the rounded static vector and the token list with 9 disagreeing keys. The hypothesis class is what failed. A continuous offset, stopped before the trunk, can reduce its own loss while `floor(raw + 0.5)` stays on the wrong integer. DAGGER cannot be run, because the seat cannot be queried off the recorded states.

**A hybrid that anchors search to a clone needs an anchor that can size.** piKL (Jacob et al., ICML 2022) and RL-DiL-piKL (Bakhtin et al., arXiv, 11 October 2022) are the mature pattern for mixing imitation with outcome-driven play. They were demonstrated on Diplomacy and on perfect-information games. The v3 checkpoint is the wrong anchor: 21 of 1400 agreed raises match. GUI-MOCK-1 is an anchor for `gui`, under looser floors (turn agreement at least 0.60, holdout turn 56/82), with sizes snapped to 2.5bb, 3.0bb, and 75% pot. Using that mock as the anchor for 財多身子弱 would be a different project, and this plan does not retip it.

**Offline reinforcement learning is closed for this dataset.** Levine, Kumar, Tucker, and Fu (arXiv, 4 May 2020) put the failure mode in one place: a fixed dataset does not grade actions outside the behavior policy, and methods that stay inside the support cannot invent the missing action. One seat's on-policy decisions are that dataset. The hand's chip delta, where the export even carries it, grades the path taken.

**Evaluation tools are not trainers.** Local best response (Lisý and Bowling, arXiv, 22 December 2016) and AIVAT (Burch et al., arXiv, 21 December 2016) are how a later chip policy should be doubted. LBR needs a strategy, not a trace. AIVAT needs action probabilities, not a greedy log. Neither one is a substitute for G1, G2, or G3, and neither one is a reason to lower them.

## The strategy

Keep the clone contract and the tip objective apart. Stop spending sealed-protocol fits on scalar size losses. Leave G1, G2, G3, the split, the 77415-parameter band, and the sbatch header where they are. Do not open the holdout. Do not treat a self-play milli-big-blind number as a clone score, and do not treat a clone score as a tip.

The next paradigm, when one is locked, has to come from a measurement the log cannot supply. Two alternatives are open. Three are closed. This file does not choose between the two open ones, because each one is blocked on a fact this checkout did not measure.

### Open A — a menu clone, only if the train integers already sit on a menu

Poker systems that play no-limit do not regress an arbitrary chip integer. They pick from a menu of pot fractions and map anything else (Pluribus; Student of Games; the pseudo-harmonic paper). GUI-MOCK-1 ships the same idea for a different seat. The v3 identity says our exact-match gap is the integer. A menu is a different hypothesis class from the continuous offset only when the requested `to` is one of the menu's integers.

The menu is pre-declared, from those systems, and it is not a histogram of this log:

- the minimum raise, `to == minRaiseTo`;
- all-in as its own type, which the bars already treat as unsized;
- 0.5 pot and 1 pot, the later-street Pluribus pair, decoded with the competition's half-up integer so that equality is the same equality G2 uses;
- 2.5bb, 3.0bb, and 0.75 pot, recorded only as GUI-MOCK-1's snaps for `gui`. They are on the list so a later count can show whether 財多身子弱 uses them. They are not assumed.

A train row counts as on-menu when the menu entry's integer equals the requested `to`. One chip off is off-menu, because one chip off is a G2 miss. The count is train bet/raise rows only. Inner and holdout stay unread. No classifier is fit. If most train raises miss every entry, Open A is closed for this menu. A grid chosen after seeing the misses is the invented recipe this plan refuses. A new grid would be a new authorization.

If the count lands on the menu, the learning setup that would then be written, still in a later note and still not in this PR, is ordinary behavior cloning: the sealed train rows, the six legal types kept separate, and a size head that chooses a menu entry rather than an offset. G1 and G2 stay the gates. G3 stays shut until both pass. The 90% holdout bar stays. Capacity, the split, and the patience rule would be re-sealed in that later note before any gradient. They are not re-sealed here.

### Open B — a coarse blueprint, distilled into an `act(view)`, with the traces as a scorecard

This is the Pluribus shape cut down to what the act budget can hold. A local engine deals 6-max hands at 50/100 and 100 big blinds. Monte Carlo CFR, with Linear CFR on the early iterations, trains a blueprint on a pot-fraction menu of the kind the Pluribus supplement states for the later streets, plus a finer preflop menu only if it still distills into 4 MiB. The shipped policy is the distilled blueprint: a small net or a table, one forward lookup, no depth-limited search inside `act(view)`. Search is how Pluribus plays the flop with six players. Leaving it out means the shipped policy is weaker than the paper, and this plan says so. Putting the search in means missing the act budget. There is no third option in the papers.

Type and size are the abstraction's actions, then a decoder into `{type}` or `{type, to}`. `allin` stays a type of its own. `bet` and `raise` stay distinct. `to` is the street total in `[minRaiseTo, maxRaiseTo)`. The pseudo-harmonic map is for an opponent bet during a search this deployment cannot run. A distilled blueprint needs a fixed decode. That decode is part of the rules check below. It is not chosen here.

The sealed traces are not the training set for this alternative. CFR cannot update from them. They remain the clone scorecard: one pass of the frozen distilled policy through the existing G1 and G2 counters, without fitting those labels and without opening G3 when G2 fails. A miss on that pass is expected if the blueprint is not trying to be 財多身子弱, and it is not a pass and not a reason to lower a bar. A chip measurement is separate. Self-play milli-big blinds against copies of the blueprint are not a tip. The polymatrix result and the v10 foldbot are why. A later tip case would need opponents that are not the learner, and a variance method. AIVAT is the published one, and it needs the policy's probabilities logged in the simulator. Live-match mbb, which this repo already reports for shipped bots, is the number that would eventually matter, on a window Jacky defines. This PR defines neither.

Before any CFR iteration, the engine has to be checked against the sealed observations. The check is a diff, not a training run: blinds, the 100 big blind reset, side pots, the six-type legal list, `canRaise`, the `[minRaiseTo, maxRaiseTo)` interval, and whether the observation string `rsi-poker-4.0` changes a betting rule that metadata `rsi-poker-4.1` does not. The v8 README asserts the alignment. G0's rules string is the fact that has to be reconciled. Rake is not asserted by this plan. The v8 trainer's six chip deltas sum to 0. If the live table takes a rake, the engine's reward is wrong, and that belongs in the diff.

No Nash claim attaches to a six-handed blueprint. The success criterion for Open B, if it is ever trained, is a legal distilled policy whose simulator opponents and whose live window are written down before the run. G1 and G2 are reported beside that criterion. They are not the training target.

### Closed

- Another scalar size loss, another stop-grad, or another trunk coefficient on `caiduo-hbc-line-v3`. Job 141877 was that experiment.
- Offline RL, a decision transformer, or a conservative Q learner on the 54 files. The dataset has no coverage of the other actions, and the survey result above is why that cannot repair the integer.
- A fresh A2C or PPO self-play run of `poker/v8`, `poker/v9`, or `poker/v10`. That family has a shove/fold collapse and a foldbot collapse on this engine.
- piKL, or any KL anchor, until an anchor exists that already emits the integer. The v3 checkpoint is not that anchor. GUI-MOCK-1 is not that anchor for this seat.
- A real-time nested solve or a continual re-solve inside `act(view)`. The recorded act budget does not hold it.

## First measurement, if Jacky later authorizes one

The 2026-11-20 PR does not run it and does not offer an sbatch. The reads were run later; the counts are in the section below and in `docs/poker/traces/2026-11-23_menu_engine_reads/`.

Two CPU reads, on the tree that already exists. No new download. No gradient. No parse of the 17 holdout files. No new job ids. No change to `sealed.py`.

1. **Train-split menu coverage.** On the 29 train projections only, among requested `bet` and `raise` rows, count how many requested `to` values equal each pre-declared menu integer, and how many equal none of them. The match rule is integer equality after the same half-up decode the bars use. The count is written next to the menu, with the off-menu share. Inner files stay hashed and unparsed. A high off-menu share closes Open A for this menu. A low one is the precondition for a later clone note. The count itself trains nothing.

2. **Engine and act-budget diff.** Compare `poker/v10/poker.py` (and the v8 twin it descends from) with the sealed train observations and with the act budget in `poker/v8/README.md`. Record mismatches on blinds, stack reset, side pots, the six action types, the `to` interval, rake if it can be read from the exports, and the `rsi-poker-4.0` observation string. Record whether a distilled blueprint, without search, fits 4 MiB and a 0.2 s act. A mismatch closes Open B until the engine is corrected in a later change. Agreement is the precondition for a later CFR note. The diff itself deals no hands for training.

A paradigm gets a name only after both reads are in the repo. If the menu count closes Open A, the remaining path is Open B, and Open B still waits on the engine diff. If the engine diff closes Open B, the remaining path is Open A, and Open A still waits on the menu count. If both close, this plan has nothing further to recommend, and the honest state is that the sealed traces cannot clone the integer and the local engine cannot host a blueprint. That outcome is allowed. It is better than a fourth size loss.

## What this checkout does

It records the v3 miss, the literature, and the decision rule above. The trainer, the sbatch header (`#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4`, conda base), the protocol hashes, and the bars are the ones on `b3a60ba385cd8963e543a842a415286e2c6a0e8c`. Jacky submits farm jobs. This checkout does not.

## Reads run on 2026-11-23

Both reads in the section above were run on the sealed train split. The menu was declared before the count. Inner and holdout stayed hashed and unparsed. The full count is `docs/poker/traces/2026-11-23_menu_engine_reads/measurement.json`.

Open A closed. Of 6,198 train raises, 1,087 equal a declared entry and 5,111 equal none. `gui_075` matches 0. The spot-conditional GUI integer matches 102 of 6,198. Postflop coverage is 235 of 3,839. A perfect type head plus this menu would reach 8,547 of 13,658 exact, short of the 9,561 train bar. That ceiling is a report, not a new bar.

Open B closed. Chip replay from a 10,000 reset matched all 13,658 train decisions, blinds stayed 50/100, and every `stack + invested` was 10,000. The engine still names `bet` on 3,349 unopened streets whose observation legal list says `raise`, and it sets `canRaise` false on 83 empty intervals where the platform lists `raise`. The token `bet` occurs in 0 train legal lists. A distilled `act()` fits the 4 MiB and 0.2 s envelope (`poker/runscript.js` is 1,184,992 bytes; the README MLP smoke is 0.173 ms/act). Search does not. CFR was not run. There is no Nash claim for six players.

The rule in the section above then applies: both alternatives closed, so this plan names no paradigm. No sbatch is added. `poker.py` is not edited on that checkout.

## Label correction after that read

The two faults were labels. `docs/poker/traces/2026-11-23_engine_label_correction/` is the correction and the remeasure, on the same sealed train split. `legal` says `raise` where the old engine said `bet` on an unopened street (3,349 to 0). `canRaise` agrees on the 83 short shoves, and it stays false on the 248 cover jams where both sides already agreed. Chip fields stay matched on 13,658 of 13,658. The action log's `bet`/`raise` split was already right and was left alone (11,483 of 11,483). The engine log still names the all-in class `allin`; the sealed log uses that token 0 times. That gap is recorded. It does not lock a trainer, and it does not reopen the menu. CFR was not run on that checkout. There is no Nash claim. The bars are unchanged.

## Locked paradigm — cfr-blueprint-v1

The remaining path is Open B, with the label faults cleared and the all-in log word corrected. The trainer is `poker/cfr_blueprint/`. The sbatch is `poker/cfr_blueprint/train.sbatch`. The count is `docs/poker/traces/2026-11-23_cfr_blueprint/measurement.json`. If a sentence here and a field there disagree, the JSON is the count.

The all-in gap was a label bug of the same kind as the bet/raise split. The sealed action log uses the token `allin` 0 times. The 145 full-stack aggressive entries are `raise` 129 and `bet` 16, and every bet/raise entry follows the curbet rule (11,483 of 11,483). Hero `allin` requests are applied as `raise` on 400 of 400. `legal` lists `allin` on both sides, so the request stays `{type:'allin'}`. The engine log now writes an aggressive all-in with the same bet/raise rule as every other increasing wager, and writes a non-increasing all-in as `call`. `poker/v8/poker.py`, `poker/v9/poker.py`, and `poker/v10/poker.py` stay one file, sha256 `06eef82d60fd6fe41d91af58438b336fbace491c6bf2d9a6053dc344fcdfe578`. The previous file, on the #238 tip, was `53576240947402e9a8e0358dbcab5adfd462fc12ff8ff78faf428f330b947d75`. `observation_labels` did not change in this step. Replayed on the sealed train split, legal and `canRaise` still agree on 13,658 of 13,658 and chip faults stay 0. Decisions with `canRaise` false and stack above the call: 0. That no-reopen chip rule was not edited.

Side pots do not block the lock. Of the train recent records that name two winners, 24 unique hands pair to a hero decision with the same hand id: 19 equal splits, 5 that differ by one chip, and 0 that differ by more. The extra chip matches the engine's earliest-seat-after-the-button rule on 5 of 5. A layered side pot is not in those records, and a decision row does not carry the previous hand's actions, so layered side-pot identity with the platform stays unchecked. The blueprint's reward is the engine payout, which is zero-sum and keeps a short stack out of a side pot it did not match. All 29 train outcome nets sum to 0. Observations still say `rsi-poker-4.0` and train metadata still says `rsi-poker-4.1`. That pair is not a betting-rule edit.

The menu is the later-street pair from Open B: half pot, one pot, and all-in, on every street, plus fold and check/call. It is not a grid fit to the 5,111 off-menu raises, and that count is not rerun (1,087 on-menu, 5,111 off-menu). Half-up is the integer from the menu read. Half and pot are dropped when the integer misses `[minRaiseTo, maxRaiseTo)`, when they decode to the same integer, or after four bet/raise actions on the street. They are not snapped to a min-raise or to all-in. A sized request is `{type:'raise', to}`. `{type:'bet'}` is off the legal list (`bet` is in 0 of 13,658 train legal lists). `{type:'allin'}` is the all-in request and carries no `to`. On the train split, 63,316 abstract decodes were checked and 0 were illegal. `bet` and `raise` stay distinct in the action log. They are not two request classes.

The solver is external-sampling Monte Carlo CFR with linear iteration weights, six players, and the traverser's chip delta as the value. One cycle is 36 traversals, every (button, traverser) pair once. The deck is fixed for a traversal. Opponent actions are sampled. Every traverser action is expanded, and the average strategy is weighted by that seat's reach. Negative regrets are kept. There is no Nash claim for six players. Depth-limited search is not inside `act(view)`. The sealed traces are not the training set. Simulator opponents are the blueprint. Self-play milli-big-blinds are not a tip.

The shipped policy is a 119-wide MLP, hidden width 64, one forward pass, greedy on the legal abstract actions. The farm fit is AdamW. The review VM has no torch, so the construction probe uses numpy SGD and does not claim that AdamW ran. An untrained export is 255,880 bytes. The cap is 4,194,304. The locked run is 2,000 cycles, or 6.5 hours, or 1,500,000 infosets, whichever comes first, then 4,000 distillation hands and 5 epochs. The job fails if it cannot finish one cycle. The run directory is `$HOME/poker-cfr/runs/blueprint-v1`, outside the checkout and outside `tank/`.

G1 and G2 are the scorecard the farm script writes after the fit. It parses train and inner. It does not parse holdout, and it does not open G3. A miss is the expected result for a blueprint that is not trying to be 財多身子弱. It is not a pass and not a reason to lower a bar. This checkout's measurement does not score G1. The bars stay exact 0.70 (9561/13658), type 0.85 (3296/3877), postflop 0.45 (763/1694), both-raise 0.50 at the checkpoint's own denominator, legality 0, and G3 0.90 (7055/7838 and 1632/1813) only after G1 and G2.

Closed, and still closed: another scalar size loss, offline RL on the 54 files, another v8–v10 self-play run, a piKL anchor on the v3 checkpoint, a nested solve inside `act(view)`, and any continuation of the hierarchical size-head line.

This checkout does not submit the sbatch. On the 4080, from Jacky's poker checkout, not from `~/tank`, and without ending the shell:

```bash
cd ~/poker
git fetch origin cursor/cfr-blueprint-lock-88d0
git checkout --detach origin/cursor/cfr-blueprint-lock-88d0
mkdir -p runs/slurm
sbatch poker/cfr_blueprint/train.sbatch
```

Leave any tank run and main1 alone. The script asks nvidia-smi for compute apps and exits without killing anything if a command contains `tank.v10`, `poker/v10/train`, or `poker.v10`. It does not compare hostnames. If a tank job is still allocated, submitting this sbatch queues behind it. If the allocation starts while that process is on the card, the script exits and leaves it alone; submit the same sbatch again later. conda base does not ship PyTorch. `deps.sh` installs numpy and a cu124 torch when they are missing or torch is not a CUDA build, then re-checks, before CFR.

The sbatch's python line is `python -m poker.cfr_blueprint train --run-dir "$RUN"`. `35fc66d7df4a2beadb251adad8c397c7d73d3130` exits 2 on that `train` word after the dependency check. The module on the branch tip accepts `train`, and `--probe` remains the CPU construction check. `docs/poker/traces/2026-11-30_cfr_blueprint_cli/` is that revision. `MAX_CYCLES` stays 2000 and the wall stays 6.5 hours.
