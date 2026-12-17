# AGX Cool Competition Report Polish & Expanded Prepared `main` Reproduction Fixes (Carbon Loop Round 6)

- **Date:** 17 December 2026 (Asia/Hong_Kong)
- **Worktree & branch:** `/workspace/worktrees/personal/agx-cool/agy-carbon-loop6-rewrite-17dec` on `agy/carbon-loop6-rewrite-17dec`
- **Base commit:** `8b2728d39c3b413b95126a932ecc194e615315c2` (`rewrite(loop5): polish report wording and complete main-fixes docs and Tank tests`)
- **Audited GitHub `main` target:** `f6cfc1e47223cfada798173f79809cec9bc7fe16` (merge of PR `#267` on 16 December 2026 18:19 HKT; **unchanged** — none of the 21 prepared `main-fixes/` files are on GitHub `main` yet)
- **Authoritative audit inputs:**
  - `/workspace/agx-report-loop-2026-12-15/round6/ACADEMIA_ROUND6_AUDIT.md`
  - `/workspace/agx-report-loop-2026-12-15/round6/NEON_LOOP6_AUDIT.md`
- **Scope & safety boundaries respected:**
  - Worked exclusively inside `/workspace/worktrees/personal/agx-cool/agy-carbon-loop6-rewrite-17dec`.
  - Left `/workspace/worktrees/personal/agx-cool/agy-carbon-loop5-rewrite-17dec`, `/workspace/worktrees/personal/agx-cool/agy-neon-audit-loop6-17dec`, and all other worktrees untouched.
  - Prepared fixes locally only: did **not** open a PR, push, merge to `main`, delete branches, add remotes/credentials, start GPU training, submit Slurm jobs, fabricate weight files, or alter `poker/runscript.js` / `tank/runscript.js`.
  - Verified all 5 new GitHub `main` (`f6cfc1e4`) reference files in `main-from-github/` against their exact git blob SHA-1s (`17faee8b`, `c1c92cbc`, `3290039c`, `ff305b92`, `37d5b7f2`) before editing, kept all 19 `main-from-github/` snapshots unmodified, and derived all 5 newly added `main-fixes/` files strictly from `main-from-github/` (never from local `sources/tank/` `b21585f2`).
  - Left `docs/tank/REPORT.md` (dated historical log entry, `Academia §3.5 #6`) and historical trace records under `docs/tank/traces/` and `docs/poker/traces/` (`Academia §3.5 #7`) untouched.

---

## 1. Report Polish (`report/agx-cool-report.tex` & `report/agx-cool-report.pdf`)

### 1.1 Artifacts and Build Verification

| Artifact | Previous SHA-256 (`8b2728d3`) | New SHA-256 | New Git Blob SHA-1 | Size / Pages |
| --- | --- | --- | --- | --- |
| `report/agx-cool-report.tex` | `b97e2329c9aaf2938701f3c095458668825e42fd4bded1ab00925170229e58eb` | `53e33dcfc2b063efd7aeaed53ca74bfa3ee3941afa99e0b5a9c2bf2a4a4d9646` | `b95ef98199d99a13963c929e6bdf79c7f0fbcc2f` | 69,435 bytes |
| `report/agx-cool-report.pdf` | `390ca857e67a9baa91e6ccda46b41fc8a773ded45e6b2596d2d5271ff85468c4` | `f3908eb7e00546bf0e80477ace407e898707939a51e94055702baad5e21d8355` | `36c8e0c53a88a8de51a2f7c70f178e33f5f0e73c` | 2,273,676 bytes / 15 A4 pages |

- **Two-pass `pdflatex` compilation:** Exits `0` with **0 LaTeX warnings** and **0 overfull boxes** (46 standard narrow-column underfull `\hbox` notices).
- **Preserved invariants (`Academia §2.1–2.5`, `Neon R6-C1–R6-C3`):**
  - Identity unchanged: `Wong On Bond`, `UID: 3035687479`, `obwong.jacky@connect.hku.hk`.
  - Date kept at `17 December 2026`.
  - Strictly first-person singular prose (`0` occurrences of `we`/`our`/`ours`/`ourselves`/`us`), two-column body, flush-left paragraphs (`\parindent 0pt`), and `0` list environments (`itemize`/`enumerate`/`description`).
  - All 9 files under `report/figures/` left byte-for-byte untouched.
  - Poker official MAIN v12 (`4dcd1948c957...`, 443,741 B) and Tank official MAIN v13 (`3f7fbae51da5...`, 487,860 B) illustrated separately, including Tank simulator construction (`tank/sim/`).
  - Historical `bf7f57c3...` clause in Section 3 (`Iteration and AI use`, L319) left untouched (`Academia §2.2`, `Neon R6-C2`).
  - Zero GPU-farm paths (`$HOME`, `~/poker`, `~/tank`, `anaconda3`, `jacky417`, `/userhome`, `/workspace`), zero old paradigms, zero stale checkout instructions, and zero occurrences of `locally prepared` or `prepared`.

### 1.2 Audit Polish Addressed in the Report

1. **Removed `"locally prepared"` at lines 175, 185, and 311 (`Academia §2.3`):**
   - **L175 (Poker Reproduction):** Changed `"whereas the locally prepared repository-root parameterised replacements (...) are not yet merged onto GitHub main"` to `"whereas repository-root parameterised versions (...) are not yet on GitHub main"`.
   - **L185 (Poker Export):** Changed `"locally prepared updates adding version-12 current-tip pointers to docs/poker/MODEL.md and docs/poker/REPORT.md, which still lead with version 10 at f6cfc1e4, are not yet merged onto GitHub main"` to `"updates adding version-12 current-tip pointers to docs/poker/MODEL.md and docs/poker/REPORT.md, which still lead with version 10 at f6cfc1e4, are not yet on GitHub main"`.
   - **L311 (Tank Reproduction):** Changed `"and the locally prepared repository-root parameterised versions are not yet merged onto GitHub main"` to `"and repository-root parameterised versions are not yet on GitHub main"`.

---

## 2. Expanded `main` Reproduction Fixes Under `main-fixes/` (21 Files Total — Prepared Locally, None on GitHub `main` Yet)

### 2.1 Targeted Wording Updates to Existing Prepared Files (2 of 16 files)

All 14 other files from the Round 5 prepared `main-fixes/` set were retained byte-for-byte unchanged (`0` diff lines against `8b2728d3`). Only the two wording items noted by `Academia §3.3` were updated:

| Target Path on `main` | Previous `main-fixes/` Git Blob (`8b2728d3`) | Updated `main-fixes/` Git Blob | Updated `main-fixes/` SHA-256 | What Changed & Why |
| --- | --- | --- | --- | --- |
| `tank/v10/README.md` | `d36a35d68830a5a182c26da943827f8b536063c3` | `1028971d3a059a6de5040b39348aae47f8caa3ca` | `69278d55ede84c54d016239826f58ae6b18fced460ae4422b4b289f9833500c3` | (`Academia §3.3 L129`) Corrected the file-table count at L64 from `"both sbatch files source deps.sh"` to `"all three sbatch files source deps.sh"`. |
| `docs/TRAINING_SBATCH.md` | `8c364289c674e409f94fe4b3819dcebc2573b0cf` | `229212078f14bd0a10239a2f3e18bf05ba74fd84` | `efb69d32a11bfe5a15b065757b90707e94591521a64785e7f5a156dd6f8ad6a2` | (`Academia §3.3 L130`) Replaced `"All reproduction scripts on main now resolve REPO_ROOT from a single agx-cool repository clone."` with `"The five Poker v12 and Tank v13 Slurm wrappers (poker/train/train_24h_4080.sbatch, poker/train/train_rnn_4080.sbatch, tank/v10/probe.sbatch, tank/v10/train.sbatch, and tank/v10/finetune.sbatch) resolve REPO_ROOT from a single agx-cool repository clone."` (also narrowing L3 from `"all Slurm jobs"` to `"the five Poker v12 and Tank v13 Slurm wrappers"`), and removed the internal sentence `"PA does not submit training jobs without Jacky's explicit instruction."` |

### 2.2 Newly Added Prepared Files Derived Strictly from `main-from-github/` (5 files)

| Target Path on `main` | Current `main` Git Blob (`main-from-github/`) | Prepared `main-fixes/` Git Blob | Prepared `main-fixes/` SHA-256 | What Changed & Why |
| --- | --- | --- | --- | --- |
| `docs/tank/FLY_v10_official_finetune.md` | `17faee8b365afb6912fe15169bc36bb1faf997b9` | `78f68e337290e7002ea649cf8544f10f6bf57343` | `0b2ba85c03d14b1b048af4918f8675536a0822b40d29e52ff0d34829df53ec70` | (`Academia §3.5 #1`, `Neon M6-U1`) Derived from `main-from-github/docs/tank/FLY_v10_official_finetune.md`; replaced `$HOME/tank/runs/main1/weights/latest.bin` with repository-relative `runs/main1/weights/latest.bin`, updated `## Checkout` to run from the `agx-cool` repository root on `main` (removing `cd ~/tank` and `git fetch`/`git checkout cursor/tank-v10-finetune-outcome-6841`), and updated `## Launch` to submit `mkdir -p runs/slurm` + `sbatch tank/v10/finetune.sbatch` from the `agx-cool` repository root while preserving the exact Job 146788 advantage fine-tune identity (`runs/finetune_official_2026-12-01_adv`, `2026-12-01_08hkt`, `a9759ab1...`). |
| `docs/poker/DESIGN_cash_rnn_distill.md` | `c1c92cbc72278b3ffdd3101f3acbffb9aaa1cbac` | `6cdbc473fb3bf7094e8a4b1343cbc107e42a0f06` | `514a701d58e62676966ffc16d02adefbafb48ca5efc0026ea3d2a29c3c016f88` | (`Academia §3.5 #2`, `Neon M6-U1`) Derived from `main-from-github/docs/poker/DESIGN_cash_rnn_distill.md`; replaced the `~/poker` checkout note and `cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch` in `### The 4080 command` with submission from the `agx-cool` repository root (`mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch`). |
| `docs/poker/DESIGN_cash_nn_trainer.md` | `3290039c09d5270a56dd6d84e08ffa8e35ac1e14` | `c82789d1c90e710baabf211af1bfdfeebfebc81b` | `f9d78d574c72b6c189c9d6215f73a777ee920d79bd21e562f96caa2c6ae73ec1` | (`Academia §3.5 #3`, `Neon M6-U1`) Derived from `main-from-github/docs/poker/DESIGN_cash_nn_trainer.md`; replaced `"the checkout is ~/poker"` and `cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch` in `## 13. The 24-hour run` with submission from the `agx-cool` repository root (`mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch`). |
| `tank/v10/finetune.py` | `ff305b923de24fdea68da0cce139a32e8bc5738c` | `ebd813c01889521f2221c66285de4963e7d5db3f` | `1097d557e4e24b08ac366ebfcc7cd63e82a683ee0fbd33eb8878eae9cabbb93a` | (`Academia §3.5 #4`) Derived from `main-from-github/tank/v10/finetune.py`; changed only the missing-weights error string at L217 inside `assert_weights` from `$HOME/tank/runs/main1/weights/latest.bin` to `runs/main1/weights/latest.bin`, leaving trainer behaviour and Job 146788 advantage fine-tune identity completely unchanged. |
| `tank/v10/deps.sh` | `37d5b7f2df857248f3004bdee111f5a7544ce218` | `61857150219c83950f733d2072378bc16afe6c01` | `4fb045dcfa805b1bd857550ae195894243b771f3808d764b129d1f042f906cc2` | (`Academia §3.5 #5`) Derived from `main-from-github/tank/v10/deps.sh`; changed only the L3 comment from `after conda activate base and cd "$HOME/tank"` to `from the agx-cool repository root (after optional Conda activation and cd "$REPO_ROOT")`. |

### 2.3 Previously Verified Prepared Files Retained Byte-for-Byte Unchanged (14 files)

- `docs/poker/MODEL.md` (`c7623c3dabc08741fd4cdce231b9762ad44b33cb`, SHA-256 `fe058ea6b79f6c35f7e6a3478b6cbd0931024fb7408a71afe60685872462a8ce`)
- `docs/poker/REPORT.md` (`30e845c5088f1276cc153b64a77d1ee5ab22a174`, SHA-256 `7b6b35b9a2d3ddec0e884b2b731dd1f890eaa5a63d965bbcbcb9d929b70613a3`)
- `poker/train/README.md` (`9f5a2ac64b8d0741fc9beb897a764ab374c9cd30`, SHA-256 `8991fb4c182a6ecd8661d5f491d3b83156103dbb614ff146394bb4fb2570351c`)
- `poker/train/test_components.py` (`85af2789df5b45ec77ca8c71d83f5f3297da27c1`, SHA-256 `a68a059b2752e37f50d1532b7e6d68fd2455f8b2bd35436c659d8f94d447ce7d`)
- `poker/train/train.py` (`ba05e764c2d10cb5f57cf26dd0bc24640dff3b3b`, SHA-256 `91bfe1126b0ee14b08e0d391861bdd4fdd12e75b01dd1b5ccf725ed9160f1099`)
- `poker/train/train_24h_4080.sbatch` (`cdf35aba3c2e6efb9b70fd75384d9c288e13e148`, SHA-256 `25d0b846fde15259787cfef3083e0074149e15697018a489c03e650ac994cb2e`)
- `poker/train/train_rnn_4080.sbatch` (`779e2d462e02f587870e89c3a7a7e9da9b9ae288`, SHA-256 `94047896664040e627d95a9df89e2dea83f42c68b6ad0a0092ebb8d3ba88cb88`)
- `tank/v10/finetune.sbatch` (`26f4151c23ce1750573b66d31f40be7206a0ede7`, SHA-256 `00fc54b7d5d6e7a2afb339eb32c8b64a2340c2faf3a57093624247c7bf5f1df3`)
- `tank/v10/probe.sbatch` (`a215aa1447e020d6389a220629464fe9c4d3ad57`, SHA-256 `e1392b1fd013ec4b56fa931b88e8ee899a5b97b2701d9fd29a55ee0fef4d5545`)
- `tank/v10/train.sbatch` (`614938463475a17dc3cdc91fd94a57bc92107dcb`, SHA-256 `f18bd98b9e5d989b77395775cad4cbaa37d4c7df410444fdbf3af2e265f368c4`)
- `tank/v10/tests/test_construct.py` (`4fd47bf730720d743d964851fb1da7d5d5c72690`, SHA-256 `c93b0f1915f578d89215123305a66a13c7e7b066efc1be895da40f788c3a35f2`)
- `tank/v10/tests/test_finetune.py` (`623c8fd184e5327c2d0c36dded3590375e69ce08`, SHA-256 `43528d6402b0e8dd624f44fed0aec92040b081b395335bd0ee12268732830db9`)
- `tank/v10/tests/test_job.py` (`f4d8144fd84643406a2e45e6c60d02029b986450`, SHA-256 `d10d36192721376cf28b4420a587c9c1d0f2beb7366142bbb65239f393d8178f`)
- `tank/v10/tests/test_job_wall.py` (`bd4e2bfe5cffba9c13f75777c2f96434bd91e640`, SHA-256 `d1cfc4522e7348ac4b5e981d3b7bca083b7e6d7f53361d2819701c5b9c238f24`)

---

## 3. Verification Summary

1. **Snapshot provenance & `b21585f2` isolation check:**
   - Verified `git hash-object` on all 5 new `main-from-github/` snapshots matches live GitHub `main` (`f6cfc1e4`) exactly: `17faee8b365afb6912fe15169bc36bb1faf997b9`, `c1c92cbc72278b3ffdd3101f3acbffb9aaa1cbac`, `3290039c09d5270a56dd6d84e08ffa8e35ac1e14`, `ff305b923de24fdea68da0cce139a32e8bc5738c`, and `37d5b7f2df857248f3004bdee111f5a7544ce218`.
   - Regex scan across all 21 `main-fixes/` files confirmed **zero** occurrences of `b21585f2`, `unidentified`, `2026-12-03`, `582b829e`, `playcheck`, `v12_all`, `v13_all`, `LIVE_ACTORS`, `continue.sbatch`, or `V13_CODE_HASH`.
2. **Shell & Python syntax check:**
   - `bash -n` passed on all **5/5** prepared `.sbatch` files (`exit 0`, mode `0755`) plus `main-fixes/tank/v10/deps.sh` (`exit 0`, mode `0644`).
   - `/workspace/pv/bin/python3 -m py_compile` passed on all **7/7** prepared `.py` files (`exit 0`); deleted only the temporary `main-fixes/**/__pycache__` directories created during that check (`find main-fixes -name '__pycache__'` empty afterward).
3. **Farm-path & non-instruction historical mention scan:**
   - Across all 21 files in `main-fixes/`, there are **zero** reproduction instructions containing `cd ~/poker`, `cd ~/tank`, `$HOME/poker`, `$HOME/tank`, `$HOME/anaconda3`, or `git checkout`.
   - The only `$HOME` / `~/poker` / `~/tank` occurrences inside `main-fixes/` are:
     1. Negative unit-test assertions (`self.assertNotIn(...)`) in `poker/train/test_components.py` and `tank/v10/tests/{test_job,test_job_wall,test_construct,test_finetune}.py`.
     2. `main-fixes/tank/v10/README.md:123` (`$HOME/.local/share/agx-tank-v10`), documenting `deps.py`'s portable per-user Node 20.20.2 cache location (not a farm checkout path).
   - Non-instruction historical records on `main` intentionally left unchanged outside `main-fixes/` (`Academia §3.5 #6–#7`):
     1. `docs/tank/REPORT.md` L78 (`$HOME/tank/runs/main1/weights/latest.bin` inside a dated historical log entry, not a submit step).
     2. Historical trace archives under `docs/tank/traces/` and `docs/poker/traces/` (archival records of completed runs).
4. **Isolated `main` + `main-fixes/` (21-file) overlay CPU unit tests (no GPU training):**
   - Overlaid all 21 `main-fixes/` files onto extracted exact `main` snapshots (`poker/sim` `d97bfa95`, `poker/train` `c7469949`, `poker/runscript.js` `54c0bca1`, `tank/sim` `497acf5e`, `tank/runscript.js` `eb639111`, `main-from-github/*`, and non-`b21585f2` `tank/v10` runtime helpers) and ran CPU unit tests via `/workspace/pv/bin/python3`:
     - `poker.sim`: **28/28 tests OK** (`0.244s`)
     - `poker.train` (`test_components`, `test_features`, `test_rnn`): **52/52 tests OK** (`13.550s`)
     - `tank.v10.tests` (`test_job.{Workers,Sbatch,Deps}`, `test_job_wall.ShippedCaps`, `test_construct.{BenchHost,Config}`, and full `test_finetune` suite across `PlaceWeights`, `Corpus`, `Update`, `Gates`, `Schedule`, `Loop` using prepared `main-fixes/tank/v10/finetune.py` and `deps.sh`): **56/56 tests OK** (`2.190s`)
     - Direct `tank.v10.finetune.assert_weights` missing-file check: verified exit message prints `runs/main1/weights/latest.bin` with zero `$HOME/tank`.
