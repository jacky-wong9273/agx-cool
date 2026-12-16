# What: tank v10 bench on one 16 GiB 4080, 2026-11-15

Base: `train/tank-v10` at `0edd34936ed59b7628e5bd900d6007c6a12f591e`. No `sbatch` was run. No 4080 timing was produced. The byte table in `memory.json` is a CPU extrapolation used only to skip a size or to refuse to start.

## Files

| Path | Role |
|---|---|
| `tank/v10/mem.py` | Bytes per critic row, the 2 GiB headroom, and the "card already taken" message. |
| `tank/v10/bench.py` | Frees each critic size, skips a size that does not fit, records out-of-memory as `ran: false` with no speed, and exits on a lock mismatch or a busy GPU before the rollout sweep. |
| `tank/v10/train.py` | Same busy-GPU and minibatch checks before the first step. An out-of-memory step frees the cache and stops the run. `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` is set when the caller has not set it, before torch is imported. |
| `tank/v10/ppo.py` | Drops the critic step's tensors before the actor step, and each evaluate chunk after it is copied back. |
| `tank/v10/splits.py` | `files()`, `differences()` and `refusal()` name the path and both hashes. `--check` prints those rows. |
| `tank/v10/guard.py`, `preflight.py`, `probe.py`, `evaluate.py` | The refusal is that text. Preflight returns before the simulator when the lock differs. |
| `tank/v10/tests/test_job.py` | The clean lock, a synthetic mismatch, the 16,384 / 65,536 fit, and a busy card. 25 tests in this file; 97 under `tank/v10/tests/`. |
| `tank/v10/README.md`, `docs/tank/V10_IMPLEMENTATION.md` | The bench sentence and the test count. |
| `lock_check.json` | `python3 -m tank.v10.splits --check` on this clean tree. |
| `memory.json` | The estimate. 16,384 fits. 65,536 does not. |

`tank/v10/SPLIT_LOCK.json`, `config.json`, `config.probe.json`, `probe.sbatch` and `train.sbatch` are unchanged. The header is still `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4`, conda `base`, and `tank/v10/deps.sh`.

## What a clean 16 GiB card does

| Minibatch | fp32 with headroom | On an empty 4080 |
|---|---|---|
| 4,096 | 5,188,476,928 bytes | bench attempts it, both AMP settings |
| 8,192 | 8,229,470,208 bytes | probe minibatch; left as it is |
| 16,384 | 14,311,456,768 bytes | bench attempts it; main minibatch; left as it is |
| 65,536 | 50,803,376,128 bytes fp32, 27,637,448,704 with autocast | skipped, `ran: false`, no `samples_per_s` |

The card Jacky reported is 16,718,168,064 bytes. A size that still runs out of memory during an attempt is `ran: false` and the cache is emptied. No speed is invented for a size that did not finish.

## Host command

`0edd3493` is the parent of this branch. This note is on `cursor/tank-v10-sbatch-7aa9`. After `git fetch`, check out that branch (the reply on the PR names the commit):

```bash
git fetch origin cursor/tank-v10-sbatch-7aa9 && git checkout cursor/tank-v10-sbatch-7aa9
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
```

If `splits --check` is not consistent, the bench stops before the GPU sweep and prints each file with both hashes. The tree at `/userhome/cs2/jacky417/tank` was not read from here.
