# Why the next 財多身子弱 fit is a big-blind offset with the size term stopped

Paradigm `caiduo-hbc-line-v3`. This is a measurement. It is not a tip, not a claimed G2 pass, and not a GPU job. The bars are the sealed ones. `no_tip` stays true unless a later run actually clears them. This checkout does not claim that.

The base is commit `98376dbd956a1fd1269585df31adac258dc09eaa`, the tip of `cursor/caiduo-hbc-size-bb-v2-run`. Parent of that commit is `b0cb62db` (job 141271 finished). Grandparent is `6e9cea87` (PR #222, the v2 log1p size loss). PR #226 (`cursor/caiduo-hbc-v2-diag-dec4`, head `77a35767f60ddf94ad52a05da35eaea5c4ff54f7`) is evidence. It is not the parent of this branch, it did not lock a recipe, and this trainer is not stacked on it. The counts below are in `measurement.json` in this directory. They come from `runs/caiduo-hbc/runs/first-fit/g2.json`, `runs/caiduo-hbc/runs/size-bb-v2/g2.json`, and the inner projections already vendored under `poker/caiduo_hbc/data`.

## What the two finished runs scored

G2 is unchanged: exact 0.70, type 0.85, postflop exact 0.45, both-raise exact 0.50, legality 0. On the inner 3877 that is 2714/3877 exact and 3296/3877 type. On the 1694 postflop decisions that is 763/1694. At the v2 best checkpoint's both-raise denominator, 0.50 is 515/1029. G0, G1, G3, and the legality check are the ones already in this trainer. Nothing in this note lowers them.

The v1 first fit, kept at epoch 14, is inner exact 1583/3877 (0.4083053907660562), type 2921/3877, postflop 308/1694, both-raise 0/1338, legality 0. G1 false, G2 false, G3 null, `no_tip` true.

Slurm job 141271 (`caiduo-hbc-line-v2`) stopped on patience. The kept checkpoint is epoch 8: inner exact 1341/3877 (0.3458859943255094), type 2367/3877, postflop 246/1694, both-raise 3/1029, mean absolute gap 253.24198250728864 chips, legality 0. G1 false, G2 false, G3 null, `no_tip` true. Size loss fell while exact stayed in the single digits of both-raise hits. Inner exact at that checkpoint is worse than v1's 1583/3877.

## What those runs already showed

v2's size map was `raw = lo + sigmoid(z) * (hi - lo)` and the penalty was `log1p(|raw - target| / bb)` with `bb = level.bb` (100 on this corpus). The legal window is about 95 bb wide. The common labeled size is the minimum raise: 280 of 1818 inner raises sit 0 chips above `minRaiseTo`. A sigmoid in that window has a small jacobian there. The #226 diagnosis, read from `77a35767` and not re-fit here, recorded about 0.137 bb per logit on those 280 rows at the epoch-8 head, and a size/type trunk-gradient ratio of about 11.8× with dropout off (mean about 6.0× across eight dropout masks). The type head stalled. Of the type gap versus v1 at the kept checkpoints, 2921 − 2367 = 554, most of it is preflop (1642/2183 in v1, 1143/2183 in v2). The exact gap versus v1 is mostly unsized actions the type head missed, not a decoder bug and not a legality fault. Legality is 0 on every scored epoch of both runs. `floor(lo + u* * (hi - lo) + 0.5)` of the true target is the labeled `to`.

The same diagnosis tried a linear big-blind offset on frozen static features. It recovered mostly those min-raises and left the other sizes near 150 chips of error. `log1p` on that map was seed-unstable (inner exact 160, 133, and 32). Softplus then `log1p` hit 0 of the 280 min-raises. Huber was stable and still mostly the min-raise. That file said the loss form was not locked and that stop-grad, a fixed coefficient, and per-batch balancing were three different answers to the trunk ratio. Jacky accepted one pairing on 18 Nov 2026: a trainable big-blind offset in the live net, and stop-grad of the size term into the trunk. This checkout implements that pairing. It does not freeze the trunk, and it does not load the v1 or v2 checkpoints.

## The residual this measurement does not erase

Hitting every one of those 280 min-raises would still not clear both-raise 515/1029. 280 is less than 515, and both-raise also requires the type head to have chosen raise. The other sizes were still about 150 chips off under the frozen linear probe. A 150-chip miss is 1.5 bb. Exact needs the decoded integer, a half-chip window.

Type still has to climb toward 3296/3877. v1's kept checkpoint reached 2921/3877 and stopped there. v2's kept checkpoint is 2367/3877. Stopping the size gradient removes the 11.8× trunk ratio. It does not by itself add the missing type decisions, and it does not promise the postflop count will move from 246/1694 to 763/1694.

So a later 4080 log can show a smaller size loss, a trunk gradient from the size term of zero, and still fail every bar. That outcome is inside this measurement. It is not a reason written here to lower a gate.
