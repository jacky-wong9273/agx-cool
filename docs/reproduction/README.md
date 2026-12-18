# Repository-Root Reproduction Guide — Poker MAIN v12 & Tank MAIN v13

All reproduction commands run from the `agx-cool` repository root on `main`. None of the training or export scripts edits `poker/runscript.js` or `tank/runscript.js`, and none submits anything to `agx.cool`.

## 1. Submitted Models on `main` and Checkpoint Availability

| Competition | Shipping file | Official MAIN version | Bytes | SHA-256 | Source architecture & entrypoint |
| --- | --- | --- | --- | --- | --- |
| Poker (`poker-4-cash`) | `poker/runscript.js` | **Version 12** (`cashrnn` `s021` `int8`) | `443,741` | `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c` | `poker/train/model_rnn.py` (`RecurrentPolicyNet`), `poker/train/features_rnn.py` (`EncoderRNN` v2), `poker/train/export_runtime_rnn.js`; stateless `act(view)` (`sample`, `ban_free_fold: true`) |
| Tank (`tank-3-melee`) | `tank/runscript.js` | **Version 13** (`tank-v10.0` advantage fine-tune) | `487,860` | `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04` | `tank/v10/agent.js`, `tank/v10/model.py`, `tank/v10/spec.json` (`84,226` float32 params), `tank/v10/finetune.py`; direct `act(o)` (`boost`, `argmax`, no `onIdle`) |

### Committed inputs vs non-committed checkpoints

- **In git:**
  - Deployed model weights are inlined inside `poker/runscript.js` (weights SHA-256 `631283eabfcbb227b7f344a79d8feb7c4b736deed3b0ca782db36ef8fcd44a03`) and `tank/runscript.js` (weights SHA-256 `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a`).
  - `poker/train/export_admitted_v10.js` (`1,184,992` bytes, SHA-256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`), the admitted Poker v10 QuickJS timing reference.
  - `docs/tank/traces/2026-12-01_08hkt/` (`231` official MAIN v12 matches, `109,650` rows, `fetch_status: complete`), the training corpus for the Tank v13 advantage fine-tune.
- **Not in git (`runs/` and `export/` are gitignored):**
  - Poker Stage 1 teacher `runs/cash24/best.pt` (`s011`, job `146369`, weights SHA-256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`).
  - Poker Stage 2 student `runs/cashrnn/best.pt` (`s021`, job `146966`, weights SHA-256 `631283eabfcbb227b7f344a79d8feb7c4b736deed3b0ca782db36ef8fcd44a03`).
  - Tank Stage 2 league weights `runs/main1/weights/latest.bin` (job `144362`, `2,000,107,094` decisions, SHA-256 `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4`).
  - Tank Stage 3 fine-tune directory `runs/finetune_official_2026-12-01_adv/` (job `146788`, selected `weights/epoch_2.bin`).

---

## 2. Exact Checkpoint Replay vs From-Scratch Reproduction

By default, the shipped presets and Slurm wrappers **keep the original checkpoint SHA-256 pins** so accidental checkpoint mix-ups are caught immediately:

1. **Exact replay of the original checkpoints (default pins active):**
   - Place the original non-committed Stage 1 teacher `runs/cash24/best.pt` (`729309bd…`) or Stage 2 Tank weights `runs/main1/weights/latest.bin` (`a9759ab1…`) at their repository-relative paths under `runs/`, then run `sbatch poker/train/train_rnn_4080.sbatch` or `sbatch tank/v10/finetune.sbatch` with no overrides.
   - If you also have `runs/cashrnn/best.pt` (`631283ea…`), running `export_rnn.py --skip-margins` reproduces `poker/runscript.js` byte-for-byte (`4dcd1948…`).
2. **From-scratch reproduction with newly trained weights (explicit pin overrides):**
   - Training Stage 1 Poker or Stage 2 Tank from scratch produces new weights with a different SHA-256. Pass an explicit override when launching the downstream stage:
     - **Poker Stage 2 (`train_rnn_4080.sbatch` / `run_rnn_4080.sh`):** set `TEACHER_SHA256=<new_weights_sha256>` to pin your newly trained teacher, or `TEACHER_SHA256=any` (or `--teacher-sha256 ""` on `python3 -m poker.train.train`) to disable the original `729309bd…` pin.
     - **Tank Stage 3 (`finetune.sbatch` / `finetune.py`):** set `EXPECT=<new_weights_sha256>` (or `EXPECT=any`, which passes `--weights-sha256 any` to `python3 -m tank.v10.finetune`) to override the original `a9759ab1…` pin.
     - *Methodological caveat for Tank Stage 3:* `docs/tank/traces/2026-12-01_08hkt/` records argmax decisions played by the original MAIN v12 actor (`a9759ab1…`, export `0330b221…`). Fine-tuning a freshly trained Stage 2 actor against that committed v12 corpus exercises the full Stage 3 pipeline, whereas strict on-policy `r = pi / pi_league` importance ratios require either the original `a9759ab1…` base actor or traces collected from the new actor (`docs/tank/FLY_v10_official_finetune.md`).

---

## 3. Poker MAIN v12 (`poker/sim`, `poker/train`)

### CPU verification (no GPU required)

```bash
python3 -m unittest poker.sim.test_holdem poker.train.test_features poker.train.test_components poker.train.test_rnn
python3 -m poker.train.train --preset rnn-distill --device cuda --seats 6 --no-teacher --run-dir /tmp/poker-rnn-plan --dry-run
```

(`python3 -m unittest poker.train.test_export` additionally checks QuickJS init timing when `quickjs==1.19.4` and `node` 18+ are installed.)

### GPU training (Slurm `batch`, 1× RTX 4080 16 GB, 4 CPUs)

Submit from the `agx-cool` repository root (see [docs/TRAINING_SBATCH.md](../TRAINING_SBATCH.md) for `CONDA_SH` / `CONDA_ENV` options):

```bash
# Stage 1: 24h feed-forward teacher -> runs/cash24/best.pt
mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch

# Stage 2 (exact replay with original s011 teacher 729309bd...):
mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch

# Stage 2 (from-scratch teacher with a new weights SHA-256):
mkdir -p runs/slurm && TEACHER_SHA256=any sbatch poker/train/train_rnn_4080.sbatch
```

Without Slurm on a single CUDA host: `bash poker/train/run_24h_4080.sh runs/cash24` followed by `TEACHER_SHA256=any bash poker/train/run_rnn_4080.sh runs/cashrnn runs/cash24/best.pt`.

### Export to standalone `act(view)` JavaScript

```bash
# Strict default (requires both admitted-v10 QuickJS gate and #253 timing margins):
python3 -m poker.train.export_rnn --ckpt runs/cashrnn/best.pt --out export/cashrnn_best.js

# Opt-in flag when admitted-v10 gate, structural caps, and 1,000-view Node parity pass
# but local CPU misses the stricter #253 timing margins:
python3 -m poker.train.export_rnn --ckpt runs/cashrnn/best.pt --out export/cashrnn_best.js --skip-margins
```

**Why `--skip-margins` exists:** On both original export hosts (`box` and `IT-191`), `cashrnn` `s021` `int8` passed the 1,050-view Node parity check, byte/heap/6-context/legality checks, and the `admitted-v10` (`<= 1.05x`) QuickJS gate, and subsequently passed official `agx.cool` admission as MAIN v12 (`4dcd1948…`), but missed the stricter machine-dependent `#253` timing ratios (`box`: load `0.549 > 0.5`, slowest act `0.696 > 0.6`, mean act `0.796 > 0.65`, seat `0.750 > 0.65`; `IT-191`: load `0.750 > 0.5`; see `docs/poker/traces/2026-12-04_cashrnn_s021_main_tip/REPORT.md`). Default behaviour remains strictly gated on `#253` margins; `--skip-margins` is an explicit opt-in that still enforces `admitted-v10`, `bytes <= 0.5x v10`, `heap <= 16 MiB`, `6/6` concurrent QuickJS loads, `0` illegal actions / free folds, and Node-vs-PyTorch parity.

---

## 4. Tank MAIN v13 (`tank/sim`, `tank/v10`)

### CPU verification (no GPU required)

```bash
python3 -m tank.sim.tests.run --out /tmp/tank_sim_tests.json
python3 -m tank.sim.tests.run --suite tank/v10/tests --out /tmp/tank_v10_tests.json
python3 -m tank.v10.splits --check
python3 -m tank.v10.finetune --signal
```

*(Note: two preflight guard tests in `tank/v10/tests/test_construct.py` require `quickjs==1.19.4`; historical replay-corpus tests skip cleanly if historical git branches are unfetched.)*

### GPU training and official-trace fine-tuning (Slurm `batch`, 1× RTX 4080 16 GB, 4 CPUs)

Submit in order from the `agx-cool` repository root:

```bash
# Stage 0 bench + Stage 1a capacity gate + Stage 1b learning probe -> runs/probe1/gate_learning.json
mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch

# Stage 2 league PPO (2e9 decisions; resubmit across 48h wall to resume) -> runs/main1/weights/latest.bin
mkdir -p runs/slurm && sbatch tank/v10/train.sbatch

# Stage 3 official-trace advantage fine-tune (exact replay with original a9759ab1... Stage 2 weights):
mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch

# Stage 3 (from-scratch Stage 2 weights with explicit hash override):
mkdir -p runs/slurm && EXPECT=any OUT=runs/finetune_from_scratch sbatch tank/v10/finetune.sbatch
```

### Export and portability caveats

- With `EVAL=1` (default), `train.sbatch` exports `runs/main1/tank_v10_export.js` (`--loadout boost --mode argmax`) and `finetune.sbatch` exports `$OUT/tank_v10_finetune_export.js` whenever the 200-dev-seed screen returns verdict `candidate`:
  ```bash
  python3 -m tank.v10.export --weights runs/finetune_official_2026-12-01_adv/weights/latest.bin \
    --run runs/finetune_official_2026-12-01_adv --loadout boost --mode argmax \
    --out runs/finetune_official_2026-12-01_adv/tank_v10_finetune_export.js
  ```
- **Hardware & worker guards:** `tank/v10/preflight.py` reuses `runs/bench.json` across different Slurm hostnames only when both nodes are `RTX 4080 SUPER` with matching GPU memory and CPU count (other multi-node clusters require running `bench.py` on the same node or passing an explicit `--waive bench=<reason>` to `preflight.py`). `tank/v10/finetune.py` pins `rollout.workers` at `4` to match `--cpus-per-task=4`.

---

## 5. Audit Remediation (2026-12-18): Why and What Changed

- **Why (what was stale or broken):**
  1. **Stale entry and status documentation:** Root `README.md` still described Poker v9, Tank sc1 (`onIdle`), and pre-consolidation `train/poker-v10` / `train/tank-v8.7` folders; `docs/README.md` and `docs/RULES.md` lacked current reproduction and v12/v13 tree links; `docs/reproduction/CARBON_LOOP6_REWRITE.md` and `carbon_loop6_changes.json` were internal Round 6 notes claiming the 21 already-merged files were not on `main` and citing nonexistent staging/manuscript directories plus local machine paths; `tank/v10/README.md`, `docs/tank/MODEL.md`, `docs/tank/FLY_v10_official_finetune.md`, `docs/tank/V10_IMPLEMENTATION.md`, `docs/tank/V10_FINETUNE_REVIEW.md`, `docs/poker/DESIGN_cash_rnn_distill.md`, `poker/train/README.md`, `docs/poker/MODEL.md`, `docs/tank/REPORT.md`, and `docs/poker/DESIGN_cash_nn_trainer.md` retained pre-submission banners ("State: untrained", "No v10 model exists", "This receipt is open and unmerged", "Third fly (not started)", "LIVE version 9", "poker v11 (live)").
  2. **Reproduction script and test blockers:** `poker/train/export_rnn.py` had no CLI opt-in to write the export when `admitted-v10` passed but machine-dependent `#253` timing ratios missed (which occurred on both original v12 export hosts); `poker/train/run_rnn_4080.sh` and `tank/v10/finetune.{sbatch,py}` lacked wrapper/CLI overrides for hardcoded original checkpoint SHA-256 pins (`729309bd…`, `a9759ab1…`); `tank/v10/{probe,train}.sbatch` left `SLURM_CPUS_PER_TASK` unguarded under `set -u` outside Slurm; `poker/train/train_24h_4080.sbatch` requested 16 CPUs / 26h instead of the 4-CPU / 48h farm resource line used by job `146369`; and `tank/v10/tests/test_frontend.py` referenced removed `corpus.COMMIT` / `corpus.BRANCH` attributes when skipping an unfetched historical corpus.
- **What changed:**
  1. Replaced the two internal loop files in `docs/reproduction/` with this guide and a machine-readable verification record ([main_audit_fixes_2026-12-18.json](main_audit_fixes_2026-12-18.json)), and updated `README.md`, `docs/README.md`, `docs/RULES.md`, `docs/TRAINING_SBATCH.md`, `tank/v10/README.md`, `poker/train/README.md`, `docs/tank/MODEL.md` (including adding prior live MAIN v12 to Model history and labelling sc45 / pre-completion v10 notes as history), `docs/poker/MODEL.md`, `docs/tank/REPORT.md`, and the four design/fly/review notes while preserving dated historical records.
  2. Added opt-in `--skip-margins` to `poker/train/export_rnn.py` (keeping default `#253` gating intact); added `TEACHER_SHA256` / extra-arg forwarding to `poker/train/run_rnn_4080.sh` and `EXPECT` / `WEIGHTS_SHA256` / `--weights-sha256` overrides to `tank/v10/finetune.sbatch` and `tank/v10/finetune.py` (keeping original SHA-256 pins as defaults); defaulted `CPUS="${SLURM_CPUS_PER_TASK:-4}"` in `tank/v10/{probe,train}.sbatch`; aligned `poker/train/train_24h_4080.sbatch` (and `poker/train/test_components.py`) to `--cpus-per-task=4 --time=48:00:00`; fixed `tank/v10/tests/test_frontend.py` to skip via `corpus.CONSTRUCTION`; and left `poker/runscript.js` (`4dcd1948…`) and `tank/runscript.js` (`3f7fbae5…`) byte-for-byte untouched.
