# Why: tank v10 bench host, 2026-11-20

Base: `12d0e9feedf6a933bb88efd27bb3378d138ab6c7`, the head of unmerged PR #224 (`cursor/tank-v10-quickjs-seat-4e86`). This branch starts there. It does not start from `main` and it does not start from `train/tank-v10`. No Slurm job was submitted from here. No GPU was started. Nothing was tipped. This PR, #224, and #218 stay open.

## What job 141878 did

Jacky resubmitted `tank/v10/train.sbatch` from a clean `~/tank` at that commit. `runs/main1` already held the checkpoint and its run-local config, `runs/bench.json` was the existing bench, `runs/capacity` was present, and the `stage1_learning` gate had passed. `EVAL` was 1 and the kept worker count was 4.

The job started at 2026-11-20T12:23:59+08:00 (HKT, `Asia/Hong_Kong`) on `gpu-4080-403`, GPU 0, NVIDIA GeForce RTX 4080 SUPER. The gates passed, the dependency check passed, and the job kept the run-local config and workers. Preflight then failed:

```
passed: false
checks.bench: false, other checks true
problems: ["bench: bench.json is from another host (hostname: 'gpu-4080-401', here 'gpu-4080-403')"]
```

The earlier 48-hour Stage 2 job 141395 ran on `gpu-4080-401`. A previous capacity preflight ran on `gpu-4080-402`. `runs/bench.json` records `gpu-4080-401`. The problem list has that one line.

## The check was the hostname

`check_bench` compared three fields of `bench.json`'s `host` with this process: `hostname`, `cpus`, and `gpu`. Each mismatch becomes its own `bench.json is from another host (...)` problem. Job 141878 reported only the hostname line, so the CPU count and the GPU string already compared equal. The hypothesis holds: the refusal is the hostname equality, and it is too strict for this partition.

`host.gpu` is `torch.cuda.get_device_name`. The allocation's card is NVIDIA GeForce RTX 4080 SUPER. The bench was accepted on `gpu-4080-401` under the same check, so the string stored there is the string this process still sees. The CPU count itself was not printed. The cases in `bench_host.json` use 16 on both sides as a stand-in, not as a measurement of the farm.

The batch partition places each submit on whichever free `gpu-4080-*` node it has. Those nodes are the same card. Requiring the hostname means every new allocation has to throw away `runs/bench.json` and measure it again, and a Stage 2 resume was stopping before `train --resume` even though `runs/main1` was already the run to continue.

## What is the same machine for this check

The GPU string and the CPU count stay exact. The hostname may differ when both names are non-empty and both sides record the same RTX 4080 SUPER. The match is the tokens `rtx 4080 super` at the end of that shared string. It is not a prefix allowlist on `gpu-4080-*`.

A different GPU string still fails. A plain RTX 4080 fails: the substring `4080` is not the SUPER. Two RTX 4090s, two RTX 3090s, an `RTX 4080 SUPER Ti`, and an `RTX 4080 SUPERCHARGED` still fail the hostname check. A different CPU count fails. A quick bench, a missing file, and a bench measured with another `agent.js` or engine still fail. A bench with no hostname still fails. `gpu_memory_gb` was not part of the comparison that failed, and this change does not add a comparison the log did not show.

`guard.admit` still requires `preflight.json` to have been written on this hostname. The job runs preflight on the allocated node before `train --resume`, and that write is the file admit reads. The checkpoint and `runs/bench.json` are not rewritten for the hostname.

## What stayed put

The seat bars stay 5.0 s, 50.0 ms, and 1.0 s. The planning factor stays 4.8 and the call count stays 600. `train.sbatch` and `probe.sbatch` keep the partition line and the two conda lines. `tank/runscript.js` and `poker/runscript.js` were not edited.
