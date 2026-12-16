# What: tank v10 resume RNG, 2026-11-23

Base: `9ec20c255b7e453db45bd2bf7e253a55caadbc9d`, unmerged PR #232. This note is on `cursor/tank-v10-rng-resume-6a2a`. The PR names the commit. The change is `cpu_byte_rng` in `tank/v10/train.py`, called from `Trainer.load` in place of `torch.set_rng_state(ck["torch_rng"])`. `map_location=self.device` stays. Load does not rewrite `ckpt.pt`.

## The restore

`cpu_byte_rng` detaches the saved tensor, moves it to CPU `uint8`, and makes it contiguous. When that result is a `torch.ByteTensor`, `set_rng_state` receives it. When a build's CPU `uint8` tensor is not that class, the same bytes are copied with the `torch.ByteTensor` constructor.

Handled:

- A CUDA `uint8` tensor, which is what `map_location=cuda` does to the saved CPU state. This VM has no CUDA, so that call was not executed. The test runs it when CUDA is available, and on CUDA it also loads a saved RNG and a weight with `map_location=cuda`, checks that the weight stays on CUDA, and restores only the RNG.
- A plain CPU `uint8` tensor whose `type` is `torch.Tensor`. On torch 2.15.0+cpu, `isinstance(..., torch.ByteTensor)` is already true and the one-liner accepts it. The test also forces that `isinstance` check to fail and checks the constructor rebuild.
- The tensor `torch.get_rng_state()` returns.

Without CUDA, the refusal stand-in is a CPU `int8` view of a real generator state. `set_rng_state` raises `TypeError: RNG state must be a torch.ByteTensor`. After `cpu_byte_rng` the bytes match, and the next `torch.rand(4)` matches a restore of the original state. `Trainer.load` on a smoke checkpoint whose `torch_rng` was replaced with that `int8` tensor restores the generator, passes `map_location` as the training `torch.device`, leaves the actor and the critic on that device, and leaves the file's `torch_rng` as `int8`.

## Files

| Path | Role |
|---|---|
| `tank/v10/train.py` | `cpu_byte_rng`. `load` still uses `map_location=self.device`. |
| `tank/v10/tests/test_resume_rng.py` | The one-liner refusal, the three inputs, and a smoke `Trainer.load`. |
| `tank/v10/README.md`, `docs/tank/V10_IMPLEMENTATION.md` | The resume sentence. |
| `rng_resume.json` | The case rows from this VM. |

`tank/v10/train.sbatch`, `tank/v10/probe.sbatch`, `tank/v10/deps.sh`, `tank/v10/export.py`, `tank/v10/guard.py`, `tank/v10/preflight.py` and `tank/v10/evaluate.py` are unchanged. `export.LIMITS` stays `seat_cpu_s` 5.0, `call_ms` 50.0, `init_s` 1.0. `FACTOR` stays 4.8 and `CALLS` stays 600. `docs/tank/MODEL.md` and `docs/tank/REPORT.md` are unchanged.

## What this VM ran

`python3 -m unittest discover -s tank/v10/tests -t .` ran 113 tests, OK, 75.906 s. `python3 -m unittest tank.v10.tests.test_resume_rng` ran the 3 new tests, OK, 0.856 s. No GPU was visible. No `sbatch` was run. The rows in `rng_resume.json` are this process, not a reading of the farm checkpoint.

## Host

Leave `runs/main1` where it is, including `ckpt.pt` and `config.json`. Leave `runs/bench.json` and the gate files. Do not run `probe.sbatch`. That job rewrites the bench and the probe gates. Checkout this branch and submit `train.sbatch` again. `EVAL` stays at its default, 1, which is the value job 141878 used.

```bash
git fetch origin cursor/tank-v10-rng-resume-6a2a && git checkout cursor/tank-v10-rng-resume-6a2a
git checkout HEAD -- .
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`git checkout HEAD -- .` puts back tracked files if the copy changed line endings. It does not delete `runs/`. Do not delete `runs/main1/ckpt.pt`.
