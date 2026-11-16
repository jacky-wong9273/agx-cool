# Why: tank v10 bench on one 16 GiB 4080, 2026-11-15

Base: `train/tank-v10` at `0edd34936ed59b7628e5bd900d6007c6a12f591e`. The previous head of this branch was `66ebf64915e907da46e140adda0152a24edbedee`. No Slurm job was submitted from here. No GPU was started. Nothing was tipped.

## What the 4080 job did

Jacky submitted `probe.sbatch` after the deps install. The install got far enough to run `python3 -m tank.v10.bench` from `/userhome/cs2/jacky417/tank`. The job then failed in two places.

The CUDA allocator on device 0, 16,718,168,064 bytes, warned between 2026-11-15 13:24:05 and 13:24:17 HKT. It tried to allocate 1,851,785,216, 8,625,586,176, 3,699,376,128, 3,701,473,280 and 1,849,688,064 bytes. Free memory fell from about 1.53 GiB to about 86–101 MiB.

The process then died in `guard.admit` during the bench's one smoke iteration:

```
tank.v10.guard.Refused: SPLIT_LOCK.json does not match the working tree: ['anchors', 'holdout_opponents']
```

## The card filled because sizes were kept

The full bench times the shipped critic (channels 32, blocks 4, hidden 128, map 21) at minibatches 4,096, 16,384 and 65,536, without AMP and with AMP. `critic_speed` caught `RuntimeError` and recorded `ran: false`, and it left the critic, the optimizer and the caching allocator in place. The next size therefore asked for more memory while the card was already nearly full.

A separate fact, measured here on CPU with torch 2.15 at batch 32 and scaled linearly: one fp32 step of that critic is 742,430 live bytes per row. 65,536 rows is about 45.3 GiB before any CUDA workspace, so it does not fit this card even when the card is empty. With autocast the same measurement was 388,946 bytes per row, about 23.7 GiB, still over 16 GiB. 16,384 fp32 rows is about 11.33 GiB. With 2 GiB of headroom that is 14,311,456,768 bytes, and the card has 16,718,168,064. The probe minibatch of 8,192 is about 5.66 GiB.

So the learning recipe stays. `config.json` minibatch 16,384, `config.probe.json` minibatch 8,192, and the critic shape are the same numbers as before. 65,536 is skipped, recorded `ran: false`, and given no samples per second. A size that is attempted and then runs out of memory is also `ran: false`, with no speed, and the cache is emptied before the next size. If some other process already holds at least half the card, the bench and the trainer stop before that sweep and print `nvidia-smi`.

## The lock matches this checkout

`python3 -m tank.v10.splits --check` on this clean tree prints `consistent: true` and `differs: []`. Every anchor file and both holdout files (`ambusher`, `edge`) have the same sha256 in `SPLIT_LOCK.json` and in the working tree. The per-file rows are `lock_check.json`. The committed `SPLIT_LOCK.json` is unchanged. Holdout isolation is the same pair of files.

The error Jacky saw named only the two keys. That is what `check()` used to return when the whole `anchors` dict or the whole `holdout_opponents` dict differed, which happens when any one file hash differs. His tree at `/userhome/cs2/jacky417/tank` was not inspected. It may have been dirty, or it may not have been a clean `66ebf649`. Nothing here is a guess at the bytes of those files.

A mismatch now names each file, the lock hash and the tree hash. The bench exits with that text before the rollout sweep. Preflight writes it and returns before the simulator, the front end and the export.
