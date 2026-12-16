# What: tank v10 bench host, 2026-11-20

Base: `12d0e9feedf6a933bb88efd27bb3378d138ab6c7`, unmerged PR #224. This note is on `cursor/tank-v10-bench-host-aa6c`. The PR names the commit. The change is the bench host check in `tank/v10/preflight.py`. Resume, evaluate, the seat bars, and the locked sbatch lines are unchanged.

## The rule

Accepted:

- The same hostname, the same GPU, the same `gpu_memory_gb`, and the same CPU count.
- A different hostname when both GPUs are an RTX 4080 SUPER, `gpu_memory_gb` is present and equal, and `cpus` is present and equal. `gpu-4080-401` measured, `gpu-4080-403` running, is this case when those fields match. `NVIDIA GeForce RTX 4080 SUPER` and `GeForce RTX 4080 SUPER` are the same product.

Refused:

- A different GPU product. RTX 4080 SUPER against RTX 4090, and RTX 4080 SUPER against a plain RTX 4080.
- A different `gpu_memory_gb`, including a bench that does not record one, when this host does.
- A different `cpus`, including a bench that does not record one, when this host does.
- A different hostname when the GPU is not an RTX 4080 SUPER, even if the two GPU names match. Two RTX 4090 hosts are this case.
- A bench with no host record.
- A quick bench, or a bench whose `agent.js` or engine hash differs. Those pins are unchanged.

`checks.bench.host_compare` records both hostnames, both GPU strings, both memories, both CPU counts, and `equivalent_rtx_4080_super`. When the hostname differs and the hardware matches, the note names both hosts and says why it was accepted.

`--waive` is still only `environment`, `bench`, and `gates`. There is no host waiver. Waiving `bench` still waives the whole benchmark check, which is the old switch, not a new one.

## Files

| Path | Role |
|---|---|
| `tank/v10/preflight.py` | `gpu_product`, `equivalent_4080_super`, `bench_host_problems`. Hostname is not identity for an RTX 4080 SUPER. |
| `tank/v10/tests/test_construct.py` | The accept and reject cases, the front-end pin, the seat bars, the waive list, and the locked sbatch lines. |
| `tank/v10/README.md`, `docs/tank/V10_IMPLEMENTATION.md` | The bench sentence. |
| `bench_host.json` | The case table from this function, the seat bars, and the hashes of the files this change does not edit. |

`tank/v10/train.sbatch`, `tank/v10/probe.sbatch`, `tank/v10/deps.sh`, `tank/v10/export.py`, `tank/v10/guard.py`, `tank/v10/train.py` and `tank/v10/evaluate.py` are unchanged. `export.LIMITS` stays `seat_cpu_s` 5.0, `call_ms` 50.0, `init_s` 1.0. `FACTOR` stays 4.8 and `CALLS` stays 600.

## What this VM ran

`python3 -m unittest discover -s tank/v10/tests -t .` ran 110 tests, OK, 87.466 s. No GPU was visible. No `sbatch` was run. The case rows in `bench_host.json` are that function's return values, not a farm measurement.

## Host

Leave `runs/main1` where it is, including `ckpt.pt` and `config.json`. Leave `runs/bench.json` and the two gate files. Do not run `probe.sbatch`. That job rewrites the bench and the probe gates. Checkout this branch and submit `train.sbatch` again. `EVAL` stays at its default, 1, which is the value job 141878 used.

```bash
git fetch origin cursor/tank-v10-bench-host-aa6c && git checkout cursor/tank-v10-bench-host-aa6c
git checkout HEAD -- .
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`git checkout HEAD -- .` puts back tracked files if the copy changed line endings. It does not delete `runs/`. Do not delete `runs/main1/ckpt.pt`.
