# Training branches stay light

`main` is the archive. A training checkout is a different branch, and that branch is an orphan. Deleting old directories on a branch that still has `main` as an ancestor does not make a clone light: a single-branch clone walks those parents and downloads the blobs. `--depth 1` hides the parents only for that one clone. The next full clone of the same branch, or a fetch into a checkout that already has the history, pulls them again.

One version, one new orphan branch. It contains the files that version trains with. It does not contain the other game, and it does not contain a previous version's tree. Do not merge it into `main`. Do not merge `main` into it. Do not force-push a branch that already exists.

## Open the next version

Do this from a scratch clone. Do not `git checkout -b` from `main`, from `train/tank-v10`, or from the previous version's train branch. A child of the previous train branch still carries that version in its history.

Tank v11:

```bash
git clone --single-branch --branch train/tank-v10-only --depth 1 \
  https://github.com/jacky-wong9273/agx-cool.git /tmp/tank-v10-only
cd /tmp/tank-v10-only
git checkout --orphan train/tank-v11
git rm -rf .
```

Copy only the files v11 imports or hashes: its trainer, `tank/sim` when the trainer still imports it, the opponent scripts the split lock and the simulator stamp name, and `docs/tank/MODEL.md`, `docs/tank/REPORT.md`, and `docs/tank/traces/` for v11. Leave `poker/` out. Leave `tank/v8`, `tank/v8.2` through `tank/v8.7`, and `tank/v10` out unless a v11 import fails without that path. If an import fails, keep that file and write the reason in the version's trace. Copy bytes. Do not rewrite the trainer to make the tree smaller, and do not restamp `tank/sim/VALIDATED.json`.

```bash
git add <the kept paths>
git commit -m "train: history-light tank v11 checkout"
git push -u origin train/tank-v11
```

`git rev-list --count HEAD` is 1. `git rev-parse HEAD^` fails. The name `train/tank-v11` has to be new. `train/tank-v10` is the older fat branch. Do not force-push it. This cut's light branch is `train/tank-v10-only` because that name was already taken.

The next poker line is the same shape, under `train/poker-<line>`. `train/poker-v10` and `train/poker-v11` already exist and are not this line. `train/poker-caiduo-hbc` is the 財多身子弱 checkout. The next line does not start from it. Copy the new trainer, its sbatch, its deps, and its vendored traces. Leave `tank/` out. Leave `poker/v8`, `poker/v9`, `poker/v10`, and the previous line's data out unless the new trainer imports that path.

Write `docs/<game>/traces/` for that version before the push: why, what, and the data JSON. `MODEL.md` and `REPORT.md` on that branch are that game's copies only. Do not bring the other game's docs across. Do not loosen a gate. Do not change a LIVE runscript hash. `main` keeps the LIVE files.

## Clone it on the GPU

`tank/v10/probe.sbatch` and `tank/v10/train.sbatch` use `~/tank` as the repo root. `poker/caiduo_hbc/train.sbatch` uses `~/poker`. The clone has to be a new directory. Fetching the slim branch into an existing fat repo leaves the old blobs in that `.git`.

Tank, when `~/tank` is free (move an existing `runs/` aside first; do not start a job):

```bash
git clone --single-branch --branch train/tank-v10-only --depth 1 \
  https://github.com/jacky-wong9273/agx-cool.git ~/tank
cd ~/tank
git fetch --depth 1 origin <tank-v10-only-sha>
git switch --detach <tank-v10-only-sha>
git rev-parse HEAD
```

Poker, when `~/poker` is free:

```bash
git clone --single-branch --branch train/poker-caiduo-hbc --depth 1 \
  https://github.com/jacky-wong9273/agx-cool.git ~/poker
cd ~/poker
git fetch --depth 1 origin <poker-caiduo-hbc-sha>
git switch --detach <poker-caiduo-hbc-sha>
git rev-parse HEAD
```

The flags that matter are `--single-branch`, `--branch`, and `--depth 1`, then `git fetch --depth 1 origin <full sha>` and a detached checkout of that sha. Do not add `--tags`. Do not run `git fetch origin` with no refspec. Do not `git pull` another branch. Submit only after that `rev-parse` matches the sha Jacky pinned. The sbatch lines themselves are unchanged:

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

PRs #218 and #220 stay as they are until that switch. This document does not merge them and does not start either job.
