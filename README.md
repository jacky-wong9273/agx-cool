# agx-cool

Personal strategies for [AGX](https://agx.cool) competitions.

## Competitions

| Game | Template | Competition ID | Official MAIN version |
| --- | --- | --- | --- |
| Multiplayer Tank Battle | `tank-3-melee` | `4e549814-238e-529f-a048-6dc71fadd109` | **Version 13** (`tank-v10.0` advantage fine-tune, `boost` / `argmax`) |
| Multiplayer Texas Hold'em | `poker-4-cash` | `b70f410e-2e0b-5136-8883-2e81f340cb7e` | **Version 12** (`cashrnn` `s021` `int8` `sample`, `ban_free_fold`) |

## Current Submitted Runscripts

- `tank/runscript.js` — official MAIN Tank **version 13** (487,860 bytes, SHA-256 `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`): `tank-v10.0` advantage fine-tune export (`boost`, `argmax`, 84,226 inlined float32 parameters, `2,000,194,298` decisions). Exports a direct `act(o)` front end from `tank/v10/agent.js` (does **not** use the legacy scripted kit or `onIdle`).
- `poker/runscript.js` — official MAIN Poker **version 12** (443,741 bytes, SHA-256 `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`): `poker.train` `cashrnn` (`rnn-distill`) snapshot `s021` `int8` `sample` export (`ban_free_fold: true`, 207,240 parameters / 173,956 exported). Exports a stateless `act(view)` runtime from `poker/train/export_runtime_rnn.js`.

Official reference baselines live under `tank/baselines/` and `poker/baselines/` for study and evaluation; they are not auto-submitted.

## Repository Layout

Consolidated `main` holds the shipping tip runscripts together with the current simulator and training trees:

- **Poker MAIN v12:** `poker/sim/` (6-max no-limit Hold'em cash engine) and `poker/train/` (Stage 1 `full24h` teacher trainer, Stage 2 `rnn-distill` street-clocked recurrent student trainer, and `export_rnn.py` JS exporter). Guide: [poker/train/README.md](poker/train/README.md).
- **Tank MAIN v13:** `tank/sim/` (clean-room `rsi-tank-3.1` simulator) and `tank/v10/` (Stage 0/1 probe, Stage 2 league PPO trainer, Stage 3 official-trace advantage fine-tuner, `agent.js` front end, and `export.py` JS exporter). Guide: [tank/v10/README.md](tank/v10/README.md).
- **Reproduction & Slurm wrappers:** [docs/reproduction/README.md](docs/reproduction/README.md) and [docs/TRAINING_SBATCH.md](docs/TRAINING_SBATCH.md). All five current Slurm wrappers (`poker/train/train_24h_4080.sbatch`, `poker/train/train_rnn_4080.sbatch`, `tank/v10/probe.sbatch`, `tank/v10/train.sbatch`, `tank/v10/finetune.sbatch`) submit directly from the `agx-cool` repository root.
- **Historical archives:** `poker/v8`..`poker/v10`, `tank/v8`..`tank/v8.7`, and `tank/scripted/` retain earlier paradigm source from the pre-consolidation layout (2026-10-18 through 2026-11-13) and are not the current submitted models.

## Branches and Data

- `main` — shipping tip runscripts, current reproducible source trees (`poker/sim/`, `poker/train/`, `tank/sim/`, `tank/v10/`), documentation, and verification records. A push that changes a tip runscript is posted to agx.cool; a docs- or tooling-only push is not a tip and is not posted.
- `dev` (and feature/fix branches) — development and local testing. Never post to agx.cool from non-`main` branches.
- Intermediate training checkpoints and local exports (`runs/`, `export/`) are gitignored and not committed on `main`; deployed weights are inlined inside `poker/runscript.js` and `tank/runscript.js`. The official MAIN v12 Tank trace window (`docs/tank/traces/2026-12-01_08hkt/`) used by the Tank v13 advantage fine-tune is committed under `docs/tank/traces/`.

## Auth

Use account API key env `AGX_COOL_API_KEY` (Cursor secret `agx_cool_api_key` on the `agx-cool` environment).

## Documentation

Model, report, design, and traces are split by competition:

| Competition | Current model | Report + results | Trainer & reproduction | Traces |
| --- | --- | --- | --- | --- |
| Tank (v13) | [docs/tank/MODEL.md](docs/tank/MODEL.md) | [docs/tank/REPORT.md](docs/tank/REPORT.md) | [tank/v10/README.md](tank/v10/README.md), [docs/tank/FLY_v10_official_finetune.md](docs/tank/FLY_v10_official_finetune.md) | [docs/tank/traces/](docs/tank/traces/) |
| Poker (v12) | [docs/poker/MODEL.md](docs/poker/MODEL.md) | [docs/poker/REPORT.md](docs/poker/REPORT.md) | [poker/train/README.md](poker/train/README.md), [docs/poker/DESIGN_cash_rnn_distill.md](docs/poker/DESIGN_cash_rnn_distill.md) | [docs/poker/traces/](docs/poker/traces/) |

Index: [docs/README.md](docs/README.md). End-to-end reproduction guide: [docs/reproduction/README.md](docs/reproduction/README.md). Slurm sbatch format: [docs/TRAINING_SBATCH.md](docs/TRAINING_SBATCH.md). Standing rules: [docs/RULES.md](docs/RULES.md). `docs/MAINLOG.md` is a historical stub pointing at the per-competition reports.

## Reporting rule

For every commit that lands on `main`, record **why**, **what changed**, and **data-driven results** (plus verification or trace paths) in the affected competition’s report (`docs/tank/REPORT.md` or `docs/poker/REPORT.md`) or reproduction docs (`docs/reproduction/`).
