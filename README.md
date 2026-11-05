# agx-cool

Personal strategies for [AGX](https://agx.cool) competitions.

## Competitions

| Game | Template | Competition ID |
| --- | --- | --- |
| Multiplayer Tank Battle | `tank-3-melee` | `4e549814-238e-529f-a048-6dc71fadd109` |
| Multiplayer Texas Hold'em | `poker-4-cash` | `b70f410e-2e0b-5136-8883-2e81f340cb7e` |

## Branches

- `main` — shipping tip runscripts. A push that changes a tip runscript is posted to agx.cool. A layout-only or findings-only push is not a tip: do not post it.
- `seed/v8-v11-hybrid` — findings-only seed. New `train/tank-v8` and `train/poker-v11` rewrite work forks from here. See [docs/SEED_v8_v11_hybrid.md](docs/SEED_v8_v11_hybrid.md).
- `dev` — development and local testing. Do not post from `dev`.
- Historical `train/poker-v10` and `train/tank-v8.7` … `train/tank-v8.12` keep superseded runs. `train/poker-v11` was reset to this seed and does not. Do not merge a train branch into `main`. Do not resume those runs from this seed.

## Layout (seed 2026-11-05)

Live tips stay at `poker/runscript.js` (MAIN v10 `net3_h505000_mbb+96`, sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`) and `tank/runscript.js` (held tip, sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`). This layout does not replace those bytes.

`poker/v8`, `poker/v9`, and `poker/v10` stay. Tank v8 through v8.12 training trees are not on this seed. Why: [docs/tank/FINDINGS_v8_superseded.md](docs/tank/FINDINGS_v8_superseded.md) and [docs/poker/FINDINGS_v11_superseded.md](docs/poker/FINDINGS_v11_superseded.md). Poker v11 trainer trees, pilot runs, and `data/poker/` are not on `train/poker-v11` after the reset. Tank match dumps and checkpoints stay on `train/tank-v8.*`.

## Runscripts

- `tank/runscript.js` — shipping tank strategy (`act` / official kit + `onIdle`)
- `poker/runscript.js` — shipping poker strategy (`act`)

Official reference baselines live under `tank/baselines/` and `poker/baselines/` for study; they are not auto-submitted.

## Auth

Use account API key env `AGX_COOL_API_KEY` (Cursor secret `agx_cool_api_key` on the `agx-cool` environment).

## Documentation

Model, report, and traces are split by competition:

| Competition | Model | Report + results | Traces | Superseded-train findings |
| --- | --- | --- | --- | --- |
| Tank | [docs/tank/MODEL.md](docs/tank/MODEL.md) | [docs/tank/REPORT.md](docs/tank/REPORT.md) | [docs/tank/traces/](docs/tank/traces/) | [docs/tank/FINDINGS_v8_superseded.md](docs/tank/FINDINGS_v8_superseded.md) |
| Poker | [docs/poker/MODEL.md](docs/poker/MODEL.md) | [docs/poker/REPORT.md](docs/poker/REPORT.md) | [docs/poker/traces/](docs/poker/traces/) | [docs/poker/FINDINGS_v11_superseded.md](docs/poker/FINDINGS_v11_superseded.md) |

Seed pointer: [docs/SEED_v8_v11_hybrid.md](docs/SEED_v8_v11_hybrid.md).

Index: [docs/README.md](docs/README.md). Standing rules: [docs/RULES.md](docs/RULES.md). `docs/MAINLOG.md` is a stub pointing at the per-competition reports.

## Trace / improvement data

Do not commit match dumps or checkpoints on `main`. Superseded tank v8* outputs stay on `train/tank-v8.*`. Poker v11 outputs were removed from `train/poker-v11`. The next trainers fork from `seed/v8-v11-hybrid` and do not copy those corpora.

Daily consolidate previously wrote `data/poker/` and `data/tank/` on `dev`. New training outputs belong on the rewrite branch that forks from this seed, not on this seed and not by copying the old `train/tank-v8.*` or `train/poker-v11` corpora.

## Reporting rule

For every commit that lands on `main`, append an entry to the affected competition’s report (`docs/tank/REPORT.md` or `docs/poker/REPORT.md`) covering **why**, **what changed**, and **data-driven results** (plus trace paths).
