# What: tank v10 bench host, 2026-11-20

Base: `12d0e9feedf6a933bb88efd27bb3378d138ab6c7`. No `sbatch` was run. No 4080 timing was produced. The CPU count 16 in `bench_host.json` is a stand-in: job 141878 did not print a `cpus` mismatch, so the two sides were equal, and the number itself is not in the log.

## The check

`tank/v10/preflight.py` `check_bench` still requires the same `cpus`, the same `gpu` string, the same `agent.js`, and the same engine. `same_rtx_4080_super` is the extra case: both hostnames are non-empty, the GPU strings are equal, that string is an RTX 4080 SUPER, and the CPU count is the same positive integer. The bench file is then kept. The note in `checks.bench` names both hosts. The estimate label names the host that measured the file.

`guard.admit` is unchanged. A `preflight.json` written on another hostname still refuses the train. The sbatch runs preflight on the node it was given, which replaces `preflight.json` and leaves `ckpt.pt` in place.

## Files

| Path | Role |
|---|---|
| `tank/v10/preflight.py` | Hostname may differ for the same RTX 4080 SUPER and the same CPU count. |
| `tank/v10/tests/test_bench_host.py` | Runs the cases in `bench_host.json`. |
| `tank/v10/README.md`, `docs/tank/V10_IMPLEMENTATION.md` | The bench sentence. |
| `bench_host.json` | Job 141878, the rule, and the cases. |
| `v10_tests.json` | `python3 -m tank.sim.tests.run --suite tank/v10/tests` on this VM. |

`tank/v10/train.sbatch`, `probe.sbatch`, `export.py`, `tank/runscript.js`, and `poker/runscript.js` are unchanged. The header is still `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4`, conda `base`, and `tank/v10/deps.sh`. Seat CPU stays 5.0 s, the worst call stays 50.0 ms, and init stays 1.0 s.

## What this VM checked

`v10_tests.json`: Python 3.12.3, 103 tests, 103 passed, 0 failed, 0 skipped, 95.39 s. This VM is not a 4080. Nothing here is a GPU measurement.

## Host checkout and resubmit

The commit this PR names is the tip of `cursor/tank-v10-bench-host-a8c8`. Check that out inside the existing `~/tank` so `runs/` stays. `runs/` is gitignored. Do not replace the directory, do not delete `runs/main1`, `runs/bench.json`, `runs/capacity`, or the learning gate, and do not run the bench again. Leave `EVAL` unset; the script defaults to 1. The checkpoint keeps its config and its worker count.

```bash
cd ~/tank
git fetch origin cursor/tank-v10-bench-host-a8c8
git checkout cursor/tank-v10-bench-host-a8c8
git checkout HEAD -- .
mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`git checkout HEAD -- .` puts back any CRLF the transfer introduced. It does not touch `runs/`. This agent does not submit that job.
