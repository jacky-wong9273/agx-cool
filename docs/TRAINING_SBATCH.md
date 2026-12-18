# Slurm sbatch format for `agx-cool` reproduction

**Status:** Partition `batch` and single-GPU Slurm resource directives follow the locked 2026-11-02 GPU-farm site header (`gpu2gate1`), updated for consolidated `main` so the five Poker v12 and Tank v13 Slurm wrappers submit directly from the `agx-cool` repository root with parameterized Conda initialization (`CONDA_SH` / `CONDA_ENV`) and automatic `REPO_ROOT` resolution.

`#SBATCH --partition=EDIT_PARTITION`, plus a `module load` / `venv` setup, **failed on the GPU farm**. Do not ship `EDIT_PARTITION`, `module load`, or a `venv` fallback.

## The format

```bash
#!/bin/bash
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# Optional Conda initialization (set CONDA_SH=/path/to/conda.sh if conda is not on PATH).
if [[ -n "${CONDA_SH:-}" ]]; then
  # shellcheck disable=SC1090
  . "$CONDA_SH"
elif command -v conda >/dev/null 2>&1; then
  eval "$(conda shell.bash hook)"
fi
if command -v conda >/dev/null 2>&1; then
  conda activate "${CONDA_ENV:-base}"
fi

# Run from the repository root (SLURM_SUBMIT_DIR under sbatch, or script-relative fallback).
REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}}"
cd "$REPO_ROOT"
mkdir -p runs/slurm
```

- Partition is **`batch`**. Never `EDIT_PARTITION`. Never leave the partition as an unedited placeholder; if another Slurm cluster uses a different queue name, edit `-p batch` locally.
- Conda initialization is parameterized via optional `CONDA_SH` (sourcing `CONDA_SH` when set, or `conda shell.bash hook` when `conda` is on `PATH`) and activates `${CONDA_ENV:-base}` (defaulting to `base`). Do not replace this block with `module load` or a `venv`.
- Job numbers (`--time`, `--cpus-per-task`) match the GPU-farm 4-CPU resource line (`--cpus-per-task=4` across all five wrappers: `48:00:00` for Poker `full24h`, Poker `cash-rnn`, and Tank Stage 2 `train.sbatch`; `10:00:00` for Tank `probe.sbatch`; `04:00:00` for Tank `finetune.sbatch`). On clusters that allow larger CPU allocations, passing `sbatch --cpus-per-task=16` on Poker jobs resizes the self-play actor count automatically via `SLURM_CPUS_PER_TASK`.
- Slurm opens `#SBATCH --output=runs/slurm/%x-%j.out` and `--error=runs/slurm/%x-%j.err` in the directory you submit from before the script starts. Always submit from the `agx-cool` repository root and run `mkdir -p runs/slurm` first.

*(Historical note: prior to consolidation onto `main` in PR #267, the 2026-11-02 farm reference wrappers sourced a host-specific Conda profile script under the training user's home directory and changed into separate per-game checkout folders. The five Poker v12 and Tank v13 Slurm wrappers (`poker/train/train_24h_4080.sbatch`, `poker/train/train_rnn_4080.sbatch`, `tank/v10/probe.sbatch`, `tank/v10/train.sbatch`, and `tank/v10/finetune.sbatch`) resolve `REPO_ROOT` from a single `agx-cool` repository clone.)*

## Repository-root trees and entrypoints

| Game | Module tree | Slurm entrypoints (submit from `agx-cool` root) | What runs |
| --- | --- | --- | --- |
| Poker (`poker-4-cash`, official MAIN v12) | `poker/train/` | `poker/train/train_24h_4080.sbatch`, `poker/train/train_rnn_4080.sbatch` | `bash poker/train/run_24h_4080.sh runs/cash24` (Stage 1 teacher) and `bash poker/train/run_rnn_4080.sh runs/cashrnn runs/cash24/best.pt` (`rnn-distill` student) |
| Tank (`tank-3-melee`, official MAIN v13) | `tank/v10/` | `tank/v10/probe.sbatch`, `tank/v10/train.sbatch`, `tank/v10/finetune.sbatch` | Stage 0 bench + Stage 1a/1b gates, Stage 2 league PPO (`2e9` decisions), and official-trace advantage fine-tune |

See [docs/reproduction/README.md](reproduction/README.md) for the full exact-replay versus from-scratch reproduction walkthrough.

## Poker (`poker/train`)

Submit from a clone of `agx-cool` at the repository root:

```bash
mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch
mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch
```

- `poker/train/train_24h_4080.sbatch` (`--cpus-per-task=4 --time=48:00:00`, 2 self-play actors as in original job `146369`; trainer stops itself at 24h of its own clock) trains or resumes the Stage 1 feed-forward teacher in `runs/cash24`.
- `poker/train/train_rnn_4080.sbatch` (`--cpus-per-task=4 --time=48:00:00`) trains or resumes the Stage 2 `rnn-distill` recurrent student in `runs/cashrnn` using `runs/cash24/best.pt` (see `poker/train/README.md` and `docs/poker/DESIGN_cash_rnn_distill.md`).
- **Checkpoint SHA-256 pin (exact replay vs from-scratch):** By default, `rnn-distill` pins `teacher_sha256` to `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f` (the non-committed Stage 1 `runs/cash24/best.pt` `s011` from job `146369`). If you train Stage 1 from scratch, pass `TEACHER_SHA256=<new_weights_sha256>` or `TEACHER_SHA256=any` (`TEACHER_SHA256=any sbatch poker/train/train_rnn_4080.sbatch`) so `run_rnn_4080.sh` forwards `--teacher-sha256` to `poker.train.train`.
- **Post-training export:** Export the trained `cashrnn` checkpoint to an `act(view)` JS bundle with:
  ```bash
  python3 -m poker.train.export_rnn --ckpt runs/cashrnn/best.pt --out export/cashrnn_best.js
  ```
  If the candidate passes the `admitted-v10` QuickJS gate and Node parity check on your host but misses the stricter machine-dependent `#253` timing margins (as occurred on both original export hosts `box` and `IT-191` when producing official MAIN v12 `poker/runscript.js`), pass `--skip-margins`.

## Tank v10 (`tank/v10`)

Partition stays `batch`, with parameterized `CONDA_SH` / `CONDA_ENV` (default `base`) and `REPO_ROOT`. Time and `--cpus-per-task` are sized for each stage: 4 CPUs (`CPUS="${SLURM_CPUS_PER_TASK:-4}"`), 10 hours for the learning probe, 48 hours for the Stage 2 main run, and 4 hours for the official-MAIN fine-tune.

Submit from the `agx-cool` repository root so Slurm can open `runs/slurm/%x-%j.{out,err}` and `SLURM_SUBMIT_DIR` points to the repository root:

```bash
mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`tank/v10/probe.sbatch` runs Stage 0 through the Stage 1 learning gate inside one job. `tank/v10/train.sbatch` runs Stage 2 (resuming automatically on resubmission across the 48-hour cap) and exits before training when either Stage 1 gate is missing or failed; when `EVAL=1` (default) and Stage 2 finishes, it runs 1,200-seed validation and exports `runs/main1/tank_v10_export.js` via `python3 -m tank.v10.export`. Both are real files under `tank/v10/`.

`tank/v10/finetune.sbatch` runs the Stage 3 official-MAIN advantage fine-tune (4 CPUs, one GPU, 4-hour wall). The default data is `docs/tank/traces/2026-12-01_08hkt` (committed in git) and the default weights path is `runs/main1/weights/latest.bin` (gitignored and **not** in git; checked by default against original Stage 2 job `144362` SHA-256 `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4` before `deps.sh`). To run `finetune.sbatch` against freshly trained Stage 2 weights from a from-scratch run, override `EXPECT=<new_sha256>` or `EXPECT=any` (`EXPECT=any sbatch tank/v10/finetune.sbatch`, which forwards `--weights-sha256` to `tank.v10.finetune`; note that `docs/tank/traces/2026-12-01_08hkt` was generated by the original v12 `0330b221…` / `a9759ab1…` actor, so on-policy `pi / pi_league` ratio alignment holds strictly for exact replay of `a9759ab1…` or traces collected from the new actor). The default output is `runs/finetune_official_2026-12-01_adv`; earlier fly directories are never overwritten. On verdict `candidate` with `EVAL=1` (default), `finetune.sbatch` exports `$OUT/tank_v10_finetune_export.js`:

```bash
mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
# Manual export of a candidate weights file:
python3 -m tank.v10.export --weights runs/finetune_official_2026-12-01_adv/weights/latest.bin \
  --run runs/finetune_official_2026-12-01_adv --loadout boost --mode argmax \
  --out runs/finetune_official_2026-12-01_adv/tank_v10_finetune_export.js
```

Detailed Stage 3 commands live in `docs/tank/FLY_v10_official_finetune.md`.

After Conda activation and `cd "$REPO_ROOT"` (and after pre-install gate or weights checks in `train.sbatch` and `finetune.sbatch`), each Tank v10 script sources `tank/v10/deps.sh`. That checks the active environment and installs `numpy`, `quickjs==1.19.4`, the `cu124` CUDA `torch` wheel, and Node 20+ when missing or wrong, then re-checks them before GPU execution.
