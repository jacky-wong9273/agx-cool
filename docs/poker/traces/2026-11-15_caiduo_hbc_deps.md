# Why the 財多身子弱 sbatch installs CUDA torch itself

## Why

Jacky asked PA to make both tank and poker train-ready on the 16GB CUDA RTX 4080. The poker trainer and `poker/caiduo_hbc/train.sbatch` already existed. The job only did `python -c "import torch, numpy" || pip install -r requirements.txt`. That is the same class of failure tank already hit.

Jacky submitted `tank/v10/probe.sbatch`. It reached `import torch` and exited with `ModuleNotFoundError: No module named 'torch'`. Anaconda base on that host has Python and does not already have the trainer. The recorded fix is unmerged PR #218, head `486e22fa6ca09f76c5bf4f24d4073483a1eea04e`: after `. $HOME/anaconda3/etc/profile.d/conda.sh` and `conda activate base`, `tank/v10/deps.sh` installs what is missing or the wrong build, then re-checks in a new interpreter. If CUDA torch still cannot be imported, the job stops. The note is `docs/tank/traces/v10_sbatch_2026-11-14/why.md` on that commit, section "Revision: the first submit had no torch".

The poker fallback had a second hole. `requirements.txt` says `torch>=2.2` with no CUDA index, so a missing import can install a CPU wheel and the script never asks `torch.cuda.is_available()` again. This revision does not start a job and does not report a 4080 timing. The cloud check has no CUDA device.

## What

`poker/caiduo_hbc/deps.py` is the poker subset of `tank/v10/deps.py`. It does not install Node or quickjs. Numpy and torch are separate pip commands because `https://download.pytorch.org/whl/cu124` does not carry numpy.

A missing torch, a CPU wheel, or a build older than 2.2 is replaced with the cu124 wheel. A CUDA build that is already new enough and simply has no visible device is not reinstalled: another wheel will not create a GPU. The re-check still exits non-zero when `import torch` fails or `torch.cuda.is_available()` is false. The failure line includes `CUDA torch still cannot be imported after install.`

`train.sbatch` keeps the locked header: `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=02:00:00 --mail-type=ALL`, the two conda lines, and no `EDIT_PARTITION`, `module load`, or venv. The cu124 download stays inside the two-hour job. After `cd "$HOME/poker"` and `cd poker/caiduo_hbc`, the job exits if `agx_cool_api_key` is unset and does not print the value. It then sources `deps.sh`, fetches the 54 sealed files, runs G0, and fits. The fit still exits, without killing anything, if `nvidia-smi` shows `tank.v10`, `poker/v10/train`, or `poker.v10`. Checkpoints stay at `$HOME/caiduo-hbc/runs/first-fit`. The paradigm, labels, gates, seed, optimizer, epochs, batch size, fp32, 30-minute gradient ceiling, and 0.25 memory fraction are unchanged.

Submit when the 4080 is not already running tank:

```bash
cd ~/poker && git fetch origin cursor/caiduo-hbc-trainer-e281 && git checkout cursor/caiduo-hbc-trainer-e281
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

No GPU job was started. Nothing was tipped. This PR stays unmerged.
