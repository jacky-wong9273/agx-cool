# Standing rules (Jacky)

1. Ship only from `main`. Every shipping version is a `main` push.
2. A `main` push that updates a shipping `runscript.js` is posted to agx.cool (for the affected competition, as recorded in its `REPORT.md`). Documentation- or reproduction-only updates do not post a new competition tip.
3. Develop and test on `dev` (or other non-`main` branches). Never post from `dev`.
4. **Competition documentation is split by game** — keep `docs/tank/` and `docs/poker/` separate (shared reproduction guides live in `docs/TRAINING_SBATCH.md` and `docs/reproduction/`):
   - `MODEL.md` — current submitted algorithm / hypothesis / entrypoint (`poker/runscript.js` MAIN v12 `act(view)`; `tank/runscript.js` MAIN v13 direct `act(o)`), plus clearly labelled model history
   - `REPORT.md` — why, what changed, data-driven results, and trace history index
   - reports cite results; intermediate checkpoints (`runs/`, `export/`) and bulk replay dumps are not committed on `main` (exception: the verified official MAIN v12 `training.jsonl` windows under `docs/tank/traces/2026-12-01_08hkt/` and `docs/tank/traces/2026-11-30_oneshot_official_main/` committed as the reproducible input for Tank v13 fine-tuning)
5. Prefer traces to drive the next improvement.
6. Ask Jacky before direction, scope, or spend changes.
7. Current reproducible source trees live on consolidated `main`:
   - Poker MAIN v12: `poker/sim/` and `poker/train/`
   - Tank MAIN v13: `tank/sim/` and `tank/v10/`
   - Earlier revision folders (`poker/v8`..`poker/v10`, `tank/v8`..`tank/v8.7`, `tank/scripted/`) are retained as historical archives; historical per-revision `train/*` branches are never merged directly over `main` tip runscripts.
8. All five current Slurm reproduction wrappers submit from the `agx-cool` repository root and write runtime outputs under gitignored `runs/` (`docs/TRAINING_SBATCH.md`, `docs/reproduction/README.md`).
9. Train logs: poker every 1000 hands, tank every 100 rounds/matches. The first line names the version.
