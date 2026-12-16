# Why: tank v10 bench host, 2026-11-20

Base: `12d0e9feedf6a933bb88efd27bb3378d138ab6c7`, the tip of unmerged PR #224. No Slurm job was submitted from here. No GPU was started. Nothing was tipped. This tree has no `runs/main1`.

## What job 141878 did

Jacky submitted `tank/v10/train.sbatch` from a clean tree at that commit. `runs/main1/ckpt.pt` was the checkpoint from the finished 48-hour job 141395. `EVAL=1`. The `stage1_learning` and `stage1_capacity` gates passed. Preflight failed at 2026-11-20T12:23:59+08:00 on `gpu-4080-403`, GPU 0, NVIDIA GeForce RTX 4080 SUPER, UUID `GPU-3f008195-a5ef-22aa-8ff1-7583062b93d3`.

Config, split lock, simulator, front end, export, environment and gates passed. The only failure was:

```
bench.json is from another host (hostname: 'gpu-4080-401', here 'gpu-4080-403')
```

That check also compared `cpus` and `gpu`, and it did not report those, so the two fields matched. The GPU string on `gpu-4080-403` was NVIDIA GeForce RTX 4080 SUPER, so `runs/bench.json` carries that same string. The file's hostname is `gpu-4080-401`. Job 141395, the run that left `runs/main1/ckpt.pt`, was on `gpu-4080-401`. A capacity preflight had landed on `gpu-4080-402`. The farm places a batch job on whichever `gpu-4080-*` node is free. Those nodes are the same RTX 4080 SUPER. The check was requiring the same hostname.

## What has to match

The bench is a measurement of rollout rate and critic speed on that GPU. A different card is a different measurement. The hostname is not.

The comparison is the GPU product, `gpu_memory_gb`, and `cpus`. The product is the `torch.cuda.get_device_name` string with a leading NVIDIA / GeForce removed, so `NVIDIA GeForce RTX 4080 SUPER` and `GeForce RTX 4080 SUPER` are one product: `RTX 4080 SUPER`. All three have to match, and the memory and the CPU count have to be present. When they do, another hostname is a note in the preflight, not a failure. When they do not, the hostname difference is still a failure. Two machines with the same GPU name that is not an RTX 4080 SUPER still fail it. A plain RTX 4080 is not an RTX 4080 SUPER. An RTX 4090 is not one either. There is no waiver that ignores the GPU.

`host.gpu_memory_gb` is `round(total_memory / 2**30, 1)` from `host_info`. CUDA benches have carried that field since the first v10 commit. The 16,718,168,064-byte card in `tank/v10/mem.py` rounds to 15.6. This note does not claim a byte count for the file on the farm. If the two cards report the same total, the rounded figures match.

`guard.admit` still requires the `preflight.json` in the run directory to name this hostname. `train.sbatch` runs preflight on the node Slurm assigned and writes that file before `--resume`. Resume, the validation evaluate, and the export are otherwise the same path.

The seat bars stay 5.0 s, 50 ms and 1.0 s. The 4.8 factor and the 600 calls stay. The sbatch partition line and the two conda lines stay.

## What was not done

No job was submitted. Training was not started. PR #218 and PR #224 were not merged. Nothing was tipped. `runs/main1/ckpt.pt` on the farm was not deleted and was not read from here.
