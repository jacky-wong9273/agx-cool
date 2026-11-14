# 財多身子弱 hierarchical behavior cloning

Runnable trainer for the sealed paradigm `caiduo-hbc-line-v1`. The protocol is `docs/poker/traces/2026-11-14_caiduo_hbc_line.json`. The why and what are `docs/poker/CAIDUO_HBC_LINE.md` (PR #217, head `da32831c8261617b629d35131667b7b592b22df9`). If this README and the JSON disagree, the JSON wins.

This checkout is the implementation branch. It is not `train/tank-v10`. The fit does not edit `poker/runscript.js`, does not post a tip, and does not start unless the commands below are run on the 4080 host.

## What the host runs

One-layer GRU over the current hand's public action list, a six-way legal type head, and a size head that emits integer `to` in `[minRaiseTo, maxRaiseTo)`. The label is the requested action. Applied actions are scored and are not the label.

G0 hashes the 54 account-key `training.jsonl` files and checks the sealed counts (29/8/17 jobs, 13658/3877/7838 decisions, original four 1813) before any gradient. Holdout decision rows stay unparsed until G3, and G3 runs once, only after G1 and G2 pass on the frozen best checkpoint. G3 still requires 7055/7838 and 1632/1813 exact requested actions and 0 legality faults.

Official `recent` objects are not action tokens. They are dropped and the key set is recorded, so the first fit uses the 77415-parameter net (no recent flag) unless a train or inner decision actually keeps `recent`. The opponent block is the five player ids after `me.player`, modulo 6. `me.seat` is not a feature.

## Setup on the 4080 host

From a clone of this implementation branch (not `train/tank-v10`):

```bash
git fetch origin cursor/caiduo-hbc-trainer-e281
git checkout cursor/caiduo-hbc-trainer-e281
cd "$(git rev-parse --show-toplevel)"
python3 -m venv "$HOME/venv/caiduo-hbc"
source "$HOME/venv/caiduo-hbc/bin/activate"
pip install -r poker/caiduo_hbc/requirements.txt
```

`pip` uses the default PyTorch index. The fit exits if `torch.cuda.is_available()` is false, if `nvidia-smi` does not show exactly one RTX 4080, or if a process command contains `tank.v10`, `poker/v10/train`, or `poker.v10`. It does not kill that process and it does not set exclusive mode. It calls `torch.cuda.set_per_process_memory_fraction(0.25)` and exits if that reservation cannot be made.

Put the account key in the environment as `agx_cool_api_key`. Do not echo it. Do not export `AGX_COOL_API_KEY` for this trainer. The 54 files are about 44.5 MB and are not in git. Data and checkpoints stay outside the checkout, outside `tank/`, and outside `poker/v10/runs/`:

```bash
export VENV="$HOME/venv/caiduo-hbc"
export CAIDUO_DATA="$HOME/caiduo-hbc/data"
export CAIDUO_RUN="$HOME/caiduo-hbc/runs/first-fit"
```

## Fetch, hash, then the fit

```bash
python -m poker.caiduo_hbc fetch --data-dir "$CAIDUO_DATA"
python -m poker.caiduo_hbc g0 --data-dir "$CAIDUO_DATA"
python -m poker.caiduo_hbc fit --data-dir "$CAIDUO_DATA" --run-dir "$CAIDUO_RUN"
```

`fetch` writes `$CAIDUO_DATA/fetch_log.json` (job id, status, http, x-request-id, sha256, bytes). A HTTP 429 waits for the server's `retry-after` and tries again. `g0` aborts on a hash or count miss and does not train. `fit` runs G0 and the train/inner replay check again, then the epochs. A finished run keeps `last.pt` and `best.pt` in the run directory, plus the gate JSON. Optimizer state is removed at the end. Weights are not committed.

The same three commands, in that order, are `poker/caiduo_hbc/run_fit.sh`.

## sbatch

`poker/caiduo_hbc/train.sbatch` matches the other poker sbatch files: `#SBATCH --partition=EDIT_PARTITION` and a commented `#SBATCH --account=EDIT_ACCOUNT`. Replace `EDIT_PARTITION` with the 4080 partition on that cluster. Uncomment the account line only if the site requires an account. Do not invent either value. The job asks for one GPU, 4 CPUs, 16G, and 2 hours. It is not exclusive. The 2 hours cover replay download plus the trainer's 30-minute gradient ceiling.

```bash
mkdir -p poker/caiduo_hbc/slurm
sbatch --export=ALL poker/caiduo_hbc/train.sbatch
```

Submit from the repository root so the log path lands in `poker/caiduo_hbc/slurm/`. That directory is gitignored.

## Smoke tests

CPU tests use synthetic exports. They do not need the 4080 or the 54 files:

```bash
python -m unittest poker.caiduo_hbc.tests.test_smoke
```
