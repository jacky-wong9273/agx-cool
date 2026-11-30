# What this checkout changed

Parent tip `d0de055d30d641450b05fae1ebb2156ad9026458` (PR #238), stacked on PR #237 at `ef7785419270cc4b3852c3b98bc4aa136bc2f5c4`. Not a tip. No GPU job was submitted. The bars are unchanged: exact `0.70`, type `0.85`, postflop `0.45`, both-raise `0.50`, G3 `0.90`.

## Engine

`poker/v8/poker.py`, `poker/v9/poker.py`, and `poker/v10/poker.py` stay one file. The new sha256 is `06eef82d60fd6fe41d91af58438b336fbace491c6bf2d9a6053dc344fcdfe578`. The #238 sha256 was `53576240947402e9a8e0358dbcab5adfd462fc12ff8ff78faf428f330b947d75`.

`Hand` is the hand the generator used to own, plus `clone`, so a traversal can branch without re-dealing. Chip rules, `observation_labels`, `decode_action`, `eval7`, and showdown, including the odd-chip order, are the same rules. The action log for an increasing wager, including all-in, is `bet` when `curbet == 0` and `raise` otherwise. An all-in that does not increase the street total is logged as `call`. The request class remains all-in.

`poker/v8/test_engine.py` and `poker/v9/test_engine.py` stay one file. A preflop shove expects a log type of `raise` to 10000. A flop shove expects a log type of `bet` to 9900. The 4-seat and 6-seat random runs, 20,000 hands each, finished zero-sum.

## Trainer

`poker/cfr_blueprint/` is the locked program.

- `locked.py` holds the constants: seed `20261123`, 2,000 cycles, 6.5 hour wall, 1,500,000 infoset cap, 4,000 distillation hands, 5 epochs, batch 512, AdamW learning rate `1e-3`, weight decay `1e-4`, hidden 64, feature width 119.
- `mccfr.py` is external-sampling linear MCCFR. One cycle is 36 traversals. Regret keeps its sign. The average strategy is weighted by the traverser's reach.
- `abstraction.py` decodes the menu. Sized actions are `{type:'raise', to}`. All-in is `{type:'allin'}`.
- `act.py` is one forward pass. `export_js.py` writes the same function. The construction export is under the 4,194,304 byte cap (255,880 bytes at initialization, 258,150 after the numpy probe).
- `train.sbatch` is `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=08:00:00` and conda base. `deps.sh` calls the existing `poker.caiduo_hbc.deps.run_job` installer and does not edit it. The run directory is `$HOME/poker-cfr/runs/blueprint-v1`. The script exits without killing a process whose command contains `tank.v10`, `poker/v10/train`, or `poker.v10`. It does not compare hostnames.

`poker/caiduo_hbc/sealed.py`, `poker/caiduo_hbc/train.sbatch`, and the hierarchical recipe are unchanged. `poker/runscript.js` is unchanged (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes).

## What ran on this VM

`python3 -m unittest poker.cfr_blueprint.tests.test_blueprint`: 11 tests, no GPU. They cover half-up (225 and 350), the menu never returning `bet`, 169 preflop buckets, the all-in log word, a constructed side pot and a one-chip chop, regret updates and the infoset cap, a numpy gradient check, node feature and action parity, holdout refusal, the run-directory guard, the sbatch header, and one probe cycle (36 traversals, 169 infosets, numpy SGD, distill loss finite, act.js 258,150 bytes).

`poker/v8/test_engine.py` unit tests plus 20,000 hands at 4 seats and 20,000 at 6 seats, with torch stubbed because this VM has no torch. Zero-sum, and the new log assertions passed.

`measure.py` hashed 54 files, parsed 13,658 train decisions, and parsed 0 inner and 0 holdout decisions. Replay `ok` 13,658. Chip faults 0. Legal and `canRaise` faults 0. Abstract decodes 63,316, illegal 0. Torch AdamW did not run. The farm sbatch was not submitted. G1, G2, and G3 were not scored and are not claimed.

## Host, later

`35fc66d7df4a2beadb251adad8c397c7d73d3130` rejects the sbatch's `train` argument. The CLI revision is `docs/poker/traces/2026-11-30_cfr_blueprint_cli/`. Check out the tip of `cursor/cfr-blueprint-lock-88d0` after that revision.

From `~/poker`, not from `~/tank`, without ending the shell, and without touching a tank run or main1:

```bash
cd ~/poker
git fetch origin cursor/cfr-blueprint-lock-88d0
git checkout --detach origin/cursor/cfr-blueprint-lock-88d0
mkdir -p runs/slurm
sbatch poker/cfr_blueprint/train.sbatch
```

If a tank job is still allocated, that `sbatch` queues behind it. If the job starts while nvidia-smi still shows `tank.v10`, `poker/v10/train`, or `poker.v10`, the script exits and leaves that process alone. Submit the same sbatch again later.
