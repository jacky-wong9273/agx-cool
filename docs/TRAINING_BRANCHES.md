# Training branches stay light

`main` is the archive. A training checkout is a different branch, and that branch is an orphan. Deleting old directories on a branch that still has `main` as an ancestor does not make a clone light: a single-branch clone walks those parents and downloads the blobs. `--depth 1` hides the parents only for that one clone. The next full clone of the same branch, or a fetch into a checkout that already has the history, pulls them again.

One version, one new orphan branch. It contains the files that version trains with. It does not contain the other game, and it does not contain a previous version's tree. Do not merge it into `main`. Do not merge `main` into it. Do not force-push a branch that already exists. Do not open a pull request into `main` whose diff deletes the rest of the tree. This file is the only change this note makes on `main`.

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

`git rev-list --count HEAD` is 1. `git rev-parse HEAD^` fails. The name `train/tank-v11` has to be new. `train/tank-v10` is the older fat branch. Do not force-push it. The light tank v10 branch is `train/tank-v10-only` because that name was already taken.

The next poker line is the same shape, under `train/poker-<line>`. `train/poker-v10` and `train/poker-v11` already exist and are not this line. `train/poker-caiduo-hbc` is the 財多身子弱 checkout. The next line does not start from it. Copy the new trainer, its sbatch, its deps, and its vendored traces. Leave `tank/` out. Leave `poker/v8`, `poker/v9`, `poker/v10`, and the previous line's data out unless the new trainer imports that path.

Write `docs/<game>/traces/` for that version before the push: why, what, and the data JSON. `MODEL.md` and `REPORT.md` on that branch are that game's copies only. Do not bring the other game's docs across. Do not loosen a gate. Do not change a LIVE runscript hash. `main` keeps the LIVE files.

## Clone it on the GPU

`tank/v10/probe.sbatch` and `tank/v10/train.sbatch` use `~/tank` as the repo root. `poker/caiduo_hbc/train.sbatch` uses `~/poker`. The clone has to be a new directory. Fetching the slim branch into an existing fat repo leaves the old blobs in that `.git`.

If `~/tank` or `~/poker` already exists, move it aside, including `runs/`, before replacing it. Do not start a job as part of the move. PRs #218 and #220 stay as they are until that switch.

The flags that matter are `--single-branch`, `--branch`, and `--depth 1`, then `git fetch --depth 1 origin <full sha>` and a detached checkout of that sha. Do not add `--tags`. Do not run `git fetch origin` with no refspec. Do not `git pull` another branch.

Tank v10, pinned:

```bash
git clone --single-branch --branch train/tank-v10-only --depth 1 \
  https://github.com/jacky-wong9273/agx-cool.git ~/tank
cd ~/tank
git fetch --depth 1 origin 7d11de5474529ddb7280400d33e576f7b064e946
git switch --detach 7d11de5474529ddb7280400d33e576f7b064e946
git rev-parse HEAD
```

`git rev-parse HEAD` must print `7d11de5474529ddb7280400d33e576f7b064e946`. Then, and only when a job is intended:

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
```

Poker 財多身子弱, pinned:

```bash
git clone --single-branch --branch train/poker-caiduo-hbc --depth 1 \
  https://github.com/jacky-wong9273/agx-cool.git ~/poker
cd ~/poker
git fetch --depth 1 origin b3a2eccfb49f4a028bb7390bbce3de781e7a1d6e
git switch --detach b3a2eccfb49f4a028bb7390bbce3de781e7a1d6e
git rev-parse HEAD
```

`git rev-parse HEAD` must print `b3a2eccfb49f4a028bb7390bbce3de781e7a1d6e`. Then, and only when a job is intended:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

For a later version, use the same flags with that version's branch and the sha of its orphan tip.

## What the 2026-11-16 cuts contain

Both source tips were measured with `git ls-tree -r -l` (uncompressed blob bytes). Clone sizes are `du -sh` of `git clone --no-local --single-branch --depth 1` over `file://` of this repository. No sbatch was submitted, no GPU was started, and nothing was tipped.

| Checkout | Tip | Files | Tree bytes | `du -sh` of a depth-1 clone |
| --- | --- | ---: | ---: | --- |
| Tank PR #218 `cursor/tank-v10-sbatch-7aa9` | `486e22fa6ca09f76c5bf4f24d4073483a1eea04e` | 1017 | 1,918,215,162 (1918.22 MB) | 1.9G (work tree 1.8G, `.git` 102M) |
| `train/tank-v10-only` | `7d11de5474529ddb7280400d33e576f7b064e946` | 162 | 2,035,909 (2,001,698 copied from the PR tip) | 3.1M (work tree 2.4M, `.git` 736K) |
| Poker PR #220 `cursor/caiduo-hbc-sealed-data-c8ad` | `c0cf0af1008904be739168b45c19b3065a6a4dc4` | 974 | 1,961,514,726 (1961.51 MB) | 2.0G (work tree 1.9G, `.git` 103M) |
| `train/poker-caiduo-hbc` | `b3a2eccfb49f4a028bb7390bbce3de781e7a1d6e` | 103 | 44,908,943 (44,882,279 copied from the PR tip) | 46M (work tree 44M, `.git` 2.5M) |

Tank source weight that training does not read: earlier `docs/tank/traces` 1,904,910,537 bytes (421 files), `tank/v8` through `tank/v8.7` 3,874,729 bytes (209 files), and poker 5,362,671 bytes. The slim tip keeps `tank/v10`, `tank/sim` (v10 imports it, and preflight checks `VALIDATED.json`), the 13 opponent scripts the split lock and the stamp hash, `docs/tank/official/` (the sim tests open `tank.en.md`), `SEED_REGISTRY.json` (the pipeline test reads every base), the v10 design notes, and the v10 trace directories. `sc45.js` is still sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. `sc51.js` is still sha256 `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`. `VALIDATED.json` was not rewritten.

Poker source weight that training does not read: `docs/tank` 1,905,379,309 bytes and `tank/` 5,569,664 bytes. Earlier poker (`v8`, `v9`, `v10`, baselines, `runscript.js`) is 2,589,659 bytes. The slim tip keeps `poker/caiduo_hbc`, including the 54 sealed `jsonl` files (44,491,467 bytes), and this line's paradigm notes. The trainer hashes `docs/poker/traces/2026-11-14_caiduo_hbc_line.json`. It does not import tank or `poker.v10`.

Kept blobs match the source commits. Each slim commit has no parent. The per-version why, what, and JSON are on the slim branches: `docs/tank/traces/v10_slim_2026-11-16/` and `docs/poker/traces/2026-11-16_caiduo_hbc_slim.md`.

Checks on the slim trees, with no torch install and no GPU: tank split lock consistent; `tank.sim.tests` 169 tests passed, including `stamp.check(play=True)` on Python 3.12.3 and Node v22.23.4; `tank.v10.tests.test_job` 25 tests passed; poker `load_protocol()` matched the sealed hash and the 29/8/17 split; `test_sealed_data` and `test_deps` 12 tests passed, and staging reported `fetched 0`. Tests that import torch were not re-run. Torch is still installed by each line's `deps.sh` on the GPU.

Residual risks, also written on the slim branches: corpus replay tests skip because those commits are not in the orphan; `MODEL.md` and `REPORT.md` were copied unchanged and still name trace files that stay on `main`; the shipping runscripts are not on these branches; the 2026-11-14 tank sbatch note still names `cursor/tank-v10-sbatch-7aa9`, which was true that day. The poker LIVE GUI-MOCK-1 v11 hash `94f279a8…` is not in the poker source tip, and this cut does not write it.
