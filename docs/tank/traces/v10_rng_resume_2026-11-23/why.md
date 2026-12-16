# Why: tank v10 resume RNG, 2026-11-23

Base: `9ec20c255b7e453db45bd2bf7e253a55caadbc9d`, the tip of unmerged PR #232 (`cursor/tank-v10-bench-host-aa6c`), itself stacked on #224. No Slurm job was submitted from here. No GPU was started. Nothing was tipped. This tree has no `runs/main1`. The farm file `runs/main1/ckpt.pt` was not read and was not rewritten.

## What failed

Job 141395 started fresh and saved `runs/main1/ckpt.pt` at the 48-hour wall: iteration 2123, 576,038,551 decisions. Job 141878 died in preflight on `gpu-4080-403` before `Trainer.load`. #232 makes that preflight accept the bench written on `gpu-4080-401`. The resume after that preflight is the first time `train.py` has loaded that checkpoint. Preflight passed. `Trainer.load` then failed on the farm, Python 3.13, torch from `~/anaconda3` (`/userhome/cs2/jacky417/anaconda3/lib/python3.13/site-packages/torch/random.py`). The line numbers are the #232 tip of `tank/v10/train.py`:

```
File tank/v10/train.py, line 235, in load
    torch.set_rng_state(ck["torch_rng"])
TypeError: RNG state must be a torch.ByteTensor
```

`save` stores `torch.get_rng_state()` as `ck["torch_rng"]`. `load` does `torch.load(..., map_location=self.device, weights_only=False)` and then that one-liner.

## Why the one-liner raises

`torch.get_rng_state()` is the CPU generator: a strided CPU `uint8` tensor. `map_location=self.device` is CUDA on a main run, so load moves every tensor in the checkpoint onto that device, including `torch_rng`. `torch.set_rng_state` accepts a strided, contiguous CPU byte tensor. Anything else raises `TypeError: RNG state must be a torch.ByteTensor` (a non-contiguous CPU byte tensor raises `RuntimeError: RNG state must be contiguous` instead). The actor, the critic and both optimizer states stay on the training device, so `map_location` stays `self.device`. Only the RNG tensor is copied back to a contiguous CPU byte tensor. The file is not rewritten.

This VM is Python 3.12.3, torch 2.15.0+cpu, and CUDA is not available. Measured here, on a 5056-byte generator state:

- `torch.get_rng_state()` is `type` `torch.Tensor`, `uint8`, CPU, contiguous. `isinstance(..., torch.ByteTensor)` is true. The one-liner accepts it.
- `torch.tensor(..., dtype=torch.uint8)` of those bytes is the same kind of tensor. `type` is `torch.Tensor`, and `isinstance` is still true. The one-liner accepts it. `cpu_byte_rng` returns the same bytes.
- An `int8` view of the same bytes is a CPU tensor that is not a `ByteTensor`. The one-liner raises `TypeError: RNG state must be a torch.ByteTensor`. `.to(dtype=torch.uint8)` keeps the bits. On the `manual_seed(12345)` state used for the case rows, 1253 of the 5056 bytes are above 127, and the cast still matches. That view is the stand-in used when CUDA is absent.
- A `uint8` tensor on the `meta` device raises the same `TypeError`. It has no bytes, so it is not a restore input. It is the device check a CUDA `uint8` tensor fails.
- A non-contiguous CPU `uint8` tensor is a `ByteTensor` and raises `RuntimeError: RNG state must be contiguous`. The restore calls `.contiguous()`.
- `torch.load(..., map_location=cpu)` of a saved CPU RNG and a float weight leaves both on CPU, and the one-liner accepts the RNG. A CPU resume does not hit this crash. The smoke resume tests take that path.

`save` stores `torch.get_rng_state()` and does not store `torch.cuda.get_rng_state`. This change does not add a CUDA generator restore.

## What was not done

No job was submitted. Training was not started. PR #232 was not merged. Nothing was tipped. `runs/main1/ckpt.pt` on the farm stays where it is. The sbatch partition line, the conda lines, the seat bars, and the #232 bench host rule are unchanged. `EVAL` stays at its default, 1. `docs/tank/MODEL.md` and `docs/tank/REPORT.md` are unchanged: they record the live MAIN and TEST agents and the measurement log, and this resume fix does not change either.
