# What this checkout changes

Docs only. The parent is `b3a60ba385cd8963e543a842a415286e2c6a0e8c`, the tip of open PR #227. No file under `poker/caiduo_hbc/` changes. `train.sbatch` stays `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4` and conda base. `poker/runscript.js` is untouched. No GPU job is submitted. No tip is posted. The holdout stays unparsed. G1, G2, and G3 stay at 0.70, 0.70 / 0.85 / 0.45 / 0.50, and 0.90.

`docs/poker/TRAINING_PARADIGM.md` is the plan. It locks a strategy and does not lock a trainer. The strategy is: stop the hierarchical behavior-cloning line after the v3 miss; keep the clone bars as the contract for any claim about 財多身子弱; keep a later tip as a separate chip objective under the recorded act budget; refuse a v4 size penalty, offline RL on the 54 files, another v8–v10 self-play run, a piKL anchor on the v3 checkpoint, and a search inside `act(view)`.

Two alternatives stay open, and this checkout does not choose:

- A menu clone, if a later train-only count shows the requested raise integers already equal a pre-declared menu (minimum raise, 0.5 pot, 1 pot, and the GUI-MOCK-1 snaps recorded as a different seat's menu). Integer equality is the match. Inner and holdout stay unread. No classifier is fit here.
- A coarse Monte Carlo CFR blueprint on the local 6-max engine, distilled to a small `act(view)`, with the sealed traces used as a G1/G2 scorecard and not as the CFR training set. Depth-limited search stays out of the act path. No Nash claim for six players. The engine diff (blinds, 100 big blind reset, side pots, six action types, the `to` interval, rake, the `rsi-poker-4.0` observation string) is a precondition and is not run here.

The first measurement, if Jacky later authorizes it, is those two CPU reads. This checkout does not run them and does not include an sbatch.

`evidence.json` holds the parsed 141877 epoch table, the identity check (19/19 epochs), the v1 and v2 score JSON counts, and the statement that the v3 checkpoint was not loaded. `slurm-141877.out` is the stdout. `slurm-141872.out` is the aborted hash check. `sources.json` is the paper list with transfer notes, read 2026-11-20.

`docs/poker/MODEL.md`, `docs/poker/REPORT.md`, `docs/poker/traces/README.md`, and the status line of `docs/poker/CAIDUO_HBC_LINE.md` point here. The v1 protocol JSON is unchanged. The 2026-11-18 v3 design note stays the design note. It is not rewritten into a pass.
