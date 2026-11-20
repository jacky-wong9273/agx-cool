# Why the next poker note is a new plan, and why it locks no trainer

Job 141877 finished the measurement PR #227 described. The pairing was the one Jacky accepted on 18 Nov 2026: a trainable big-blind offset, and a size loss that does not enter the trunk. The run is a clean G0 pass and a miss of every bar. This note records that miss and stops the hierarchical line. It does not name a v4 head. The counts are in `evidence.json`. The papers are in `sources.json`. The plan is `docs/poker/TRAINING_PARADIGM.md`.

## The three misses

G2 is still exact 0.70 (2714/3877), type 0.85 (3296/3877), postflop 0.45 (763/1694), both-raise 0.50 at the checkpoint's own denominator, legality 0. G1 is still train exact 0.70 (9561/13658). G3 is still 0.90 on both holdout sets (7055/7838 and 1632/1813), and only after G1 and G2. Nothing here moves those integers.

| Run | Kept | Train exact | Inner exact | Type | Postflop | Both-raise |
| --- | ---: | --- | --- | --- | --- | --- |
| v1 first fit | epoch 14 | 5965/13658 | 1583/3877 | 2921/3877 | 308/1694 | 0/1338 |
| v2 job 141271 | epoch 8 | 5193/13658 | 1341/3877 | 2367/3877 | 246/1694 | 3/1029 |
| v3 job 141877 | epoch 14 | 6017/13658 | 1600/3877 | 2979/3877 | 299/1694 | 21/1400 |

All three: legality 0, G1 false, G2 false, G3 null, `no_tip` true. v1 and v2 come from the score JSON already in `runs/caiduo-hbc/runs/`. v3 comes from the stdout, because `best.pt`, `history.jsonl`, `g1.json`, and `g2.json` for `size-bb-offset-stopgrad` were not in the attached pack and were not loaded. Street splits for v3 are not claimed.

v3 stopped after epoch 19. The sealed patience rule is five epochs without a 0.005 gain in inner exact. From 1600/3877 the next resetting count is 1620/3877, a step of 20. The gain over v1 is +17 exact and +58 type. Stop-grad put type back above v1 and far above v2. Exact moved by less than one patience step.

On all 19 printed epochs, inner type minus inner exact equals both-raise misses. At epoch 14 both sides of that equality are 1379. The type-correct misses are agreed raises with the wrong integer. Type loss fell from 0.524 at epoch 14 to 0.490 at epoch 19. Size loss, in big blinds, fell from 2.236 to 2.141, with one uptick from epoch 16 to epoch 17. The most agreed-raise hits in the log are 33/1558 at epoch 18, whose inner exact is 1538/3877. The selection rule kept epoch 14. The v2 size loss was a different function (`log1p` of chips over the big blind). 2.141 and v2's 0.67 are not the same unit.

Job 141872 aborted before a fit: the v2 protocol hash did not match the lock. The lock held.

## Why this is not a v4

PR #226 tried frozen linear probes of a big-blind offset and did not lock a loss. Jacky then accepted one live pairing. Job 141877 is that pairing, run to the patience stop. The identity the log prints is the failure mode #226 already described for a different size map: the scalar loss can fall while `floor(raw + 0.5)` misses the integer. A new coefficient, a new link function, or a new stop-grad would be another pairing chosen from the same log. The plan refuses that.

G1 false at 6017/13658 means the net does not fit the rows it trained on. A generalization story does not cover a train miss of that size. The v2 write-up already found the public features nearly determine the label (9 disagreeing keys out of 17512). The hypothesis class is the part that failed.

## Why the papers do not lock the replacement

The methods that beat humans at no-limit poker train by self-play in a simulator, on a menu of pot fractions, and the six-player system (Pluribus) adds a depth-limited search that does not fit the act budget in `poker/v8/README.md` (0.2 s, 4 MiB, 128 MiB, no carried hidden state). Their guarantees stop at two-player zero-sum, and Pluribus says so. The sealed 54 files can clone a requested action. They cannot supply a counterfactual regret, a DAGGER query, or an offline-RL coverage set. The in-repo self-play trainer has already produced a shove/fold collapse and the v10 foldbot. GUI-MOCK-1 v11 is a tables policy for `gui`, and this work is about a learned policy that could later earn a tip. It is not a retip of that mock.

So the strategy is settled and the trainer is not. Clone bars and chip EV stay separate objectives. The hierarchical line stops. Two later measurements, both CPU, both unrun in this checkout, are what would close or open a menu clone and a distilled blueprint. Until those counts exist, naming either one as the paradigm would invent the recipe.
