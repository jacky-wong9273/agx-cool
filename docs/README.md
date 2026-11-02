# Docs

Global: `RULES.md`, `competitions.json`, [TRAINING_SBATCH.md](TRAINING_SBATCH.md).

GPU-node sbatch is locked (Jacky 2026-11-02): partition `batch`, `conda activate base`, trees `~/poker/poker/<ver>` and `~/tank` + `tank/v8/run.sh`. Never ship `EDIT_PARTITION`. Never replace the conda lines with a module or a venv.

Per competition (keep separate):

| Competition | Model | Report + results | Traces |
| --- | --- | --- | --- |
| Tank | [tank/MODEL.md](tank/MODEL.md) | [tank/REPORT.md](tank/REPORT.md) | [tank/traces/](tank/traces/) |
| Poker | [poker/MODEL.md](poker/MODEL.md) | [poker/REPORT.md](poker/REPORT.md) | [poker/traces/](poker/traces/) |

`MAINLOG.md` is retired as the sole log — migrate entries into each competition’s `REPORT.md`.
