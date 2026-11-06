# agx-cool

Personal strategies for [AGX](https://agx.cool) competitions.

## Competitions

| Game | Template | Competition ID |
| --- | --- | --- |
| Multiplayer Tank Battle | `tank-3-melee` | `4e549814-238e-529f-a048-6dc71fadd109` |
| Multiplayer Texas Hold'em | `poker-4-cash` | `b70f410e-2e0b-5136-8883-2e81f340cb7e` |

## Branches

- `main` — shipping tip runscripts plus one source folder per paradigm. A push that changes a tip runscript is posted to agx.cool. A layout-only push is not a tip: do not post it.
- `dev` — development and local testing. Do not post from `dev`.
- `train/poker-v10`, `train/tank-v8.7` — one training revision each. Data stays on that branch, inside the version folder. Do not merge a train branch into `main`.

## Layout (2026-10-18)

`main` holds `poker/v8`, `poker/v9`, `poker/v10`, and `tank/v8` through `tank/v8.7`. At that layout, the tip files on `main` were `poker/runscript.js` (then MAIN v9, sha256 `c85b255a1ced…`) and `tank/runscript.js` (v8.6 TEST file, sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`). The layout commit did not replace those bytes. On 2026-11-06 the tank tip file was replaced with sc1, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (see `docs/tank/REPORT.md`). Match dumps and checkpoints are not stored on `main`.

Copying `poker/` or `tank/` from the matching train branch is enough to train. `sbatch` scripts live in the version folder and use Unix LF endings. Poker logs every 1000 hands. Tank logs every 100 rounds. The first log line is a version banner.

## Runscripts

- `tank/runscript.js` — shipping tank strategy (`act` / official kit + `onIdle`)
- `poker/runscript.js` — shipping poker strategy (`act`)

Official reference baselines live under `tank/baselines/` and `poker/baselines/` for study; they are not auto-submitted.

## Auth

Use account API key env `AGX_COOL_API_KEY` (Cursor secret `agx_cool_api_key` on the `agx-cool` environment).

## Documentation

Model, report, and traces are split by competition:

| Competition | Model | Report + results | Traces |
| --- | --- | --- | --- |
| Tank | [docs/tank/MODEL.md](docs/tank/MODEL.md) | [docs/tank/REPORT.md](docs/tank/REPORT.md) | [docs/tank/traces/](docs/tank/traces/) |
| Poker | [docs/poker/MODEL.md](docs/poker/MODEL.md) | [docs/poker/REPORT.md](docs/poker/REPORT.md) | [docs/poker/traces/](docs/poker/traces/) |

Index: [docs/README.md](docs/README.md). Standing rules: [docs/RULES.md](docs/RULES.md). `docs/MAINLOG.md` is a stub pointing at the per-competition reports.

## Trace / improvement data

Do not commit match dumps or checkpoints on `main`. Training outputs live on that revision’s train branch, inside the version folder (`poker/v10/runs/`, `tank/v8.7/exports/`).

Daily consolidate previously wrote `data/poker/` and `data/tank/` on `dev`. New data belongs in the version folder on the train branch. The consolidate routine is updated separately.

## Reporting rule

For every commit that lands on `main`, append an entry to the affected competition’s report (`docs/tank/REPORT.md` or `docs/poker/REPORT.md`) covering **why**, **what changed**, and **data-driven results** (plus trace paths).
