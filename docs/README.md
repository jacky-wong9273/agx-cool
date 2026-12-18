# Docs

Global: [RULES.md](RULES.md), [competitions.json](competitions.json), [TRAINING_SBATCH.md](TRAINING_SBATCH.md), [reproduction/README.md](reproduction/README.md). Historical cycle ledger: [CYCLE_LEDGER.md](CYCLE_LEDGER.md).

## Per competition (keep separate)

| Competition | Current model | Report + results | Trainer & simulator guides | Design & fine-tune docs | Traces |
| --- | --- | --- | --- | --- | --- |
| Tank (MAIN v13, `tank-v10.0` advantage fine-tune, `act(o)`) | [tank/MODEL.md](tank/MODEL.md) | [tank/REPORT.md](tank/REPORT.md) | [../tank/v10/README.md](../tank/v10/README.md), [../tank/sim/README.md](../tank/sim/README.md) | [tank/FLY_v10_official_finetune.md](tank/FLY_v10_official_finetune.md), [tank/V10_DESIGN.md](tank/V10_DESIGN.md), [tank/V10_IMPLEMENTATION.md](tank/V10_IMPLEMENTATION.md), [tank/V10_FINETUNE_REVIEW.md](tank/V10_FINETUNE_REVIEW.md) | [tank/traces/](tank/traces/) |
| Poker (MAIN v12, `cashrnn` `s021` `int8`, `act(view)`) | [poker/MODEL.md](poker/MODEL.md) | [poker/REPORT.md](poker/REPORT.md) | [../poker/train/README.md](../poker/train/README.md), [../poker/sim/README.md](../poker/sim/README.md) | [poker/DESIGN_cash_rnn_distill.md](poker/DESIGN_cash_rnn_distill.md), [poker/DESIGN_cash_nn_trainer.md](poker/DESIGN_cash_nn_trainer.md) | [poker/traces/](poker/traces/) |

## Reproduction and Slurm jobs

- [reproduction/README.md](reproduction/README.md) — repository-root reproduction guide for Poker MAIN v12 and Tank MAIN v13 (exact checkpoint replay vs from-scratch reproduction, SHA-256 pin overrides, and export commands).
- [TRAINING_SBATCH.md](TRAINING_SBATCH.md) — Slurm `batch` wrapper convention (`REPO_ROOT`, `CONDA_SH` / `CONDA_ENV`) for `poker/train/train_{24h,rnn}_4080.sbatch` and `tank/v10/{probe,train,finetune}.sbatch`.

`MAINLOG.md` is retired as the sole log — competition history lives in each competition’s `REPORT.md`.
