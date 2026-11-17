# What this checkout changes

Nothing in the trainer. `poker/caiduo_hbc/` is the v2 tree from `98376dbd956a1fd1269585df31adac258dc09eaa`. The size map is still `lo + sigmoid(z) * (hi - lo)`. The size penalty is still `log1p` of the residual in big blinds. The bars, the widths, the 77415-parameter count, the schedule, the patience rule, and `train.sbatch` are unchanged. `runs/first-fit` and `runs/size-bb-v2` stay the failed-run artifacts already on that commit. Their `.pt` files are not loaded into a new fit.

The new files are this note, `why.md`, and `diagnosis.json`. `why.md` is the comparison of job 141271 with the v1 first fit. `diagnosis.json` holds the epoch table, the checkpoint forwards, the trunk-gradient ratios, the static linear probes, and the float32 reconstruction of `u*`. The index line is in `docs/poker/traces/README.md`.

There is no locked next recipe. A later change has to pick one loss, one trunk rule, and one run directory from a measurement this file does not contain. Candidates that this measurement already sets aside:

- Another fit in `$HOME/caiduo-hbc/runs/first-fit` or `$HOME/caiduo-hbc/runs/size-bb-v2`. Both directories have `gradient_started.json`. The fit refuses them, and the hyperparameters in them are the two runs that missed.
- A longer run of the same sigmoid fraction. v1 already ran 19 epochs. Inner both-raise exact stayed at or below 6.
- Softplus of the size logit. On the static probe it scored 0 of 280 inner min-raises.
- A lower G1, G2, or G3 bar, a holdout parse, or a tip. G2 did not pass. G3 was not scored.

No sbatch is added and no existing sbatch is edited. Jacky's transfer flow is unchanged because there is no new train command: he checks the tree out locally, copies it to the 4080 with `.git` and the binaries, and replaces the tree there. This checkout does not `git pull` on the 4080 and does not start job 141271's successor. `agx_cool_api_key` is not printed and is not written into a script.
