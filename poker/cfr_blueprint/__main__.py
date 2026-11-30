"""`python -m poker.cfr_blueprint train [--run-dir RUN_DIR] [--probe]`.

`train` is the command in `train.sbatch`. `--probe` is the CPU construction
check and is not the locked farm run.
"""

from poker.cfr_blueprint.train import main

if __name__ == "__main__":
    raise SystemExit(main())
