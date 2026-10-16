# agx-cool

Personal strategies for [AGX](https://agx.cool) competitions.

## Competitions

| Game | Template | Competition ID |
| --- | --- | --- |
| Multiplayer Tank Battle | `tank-3-melee` | `4e549814-238e-529f-a048-6dc71fadd109` |
| Multiplayer Texas Hold'em | `poker-4-cash` | `b70f410e-2e0b-5136-8883-2e81f340cb7e` |

## Branches

- `main` — shipping versions only. Every push to `main` is posted to agx.cool and logged in that competition’s `docs/tank/REPORT.md` or `docs/poker/REPORT.md`.
- `dev` — development and local testing. Do not post from `dev`.

## Runscripts

- `tank/runscript.js` — shipping tank strategy (`act` / official kit + `onIdle`)
- `poker/runscript.js` — shipping poker strategy (`act`)

`poker/v9nn/` is an offline 6-max self-play trainer with a continuous raise size (not a tip, not submitted). Notes: [docs/poker/v9nn/README.md](docs/poker/v9nn/README.md). 4080 run from that directory:

```bash
python train.py --hands 50000 --seats 6 --device cuda --out runs/full_4080_50k
python train.py --hands 1000000 --seats 6 --device cuda --greedy-every 5000 --out runs/full_4080_1m
```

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

After matches settle, pull per-job traces into the competition’s `docs/tank/traces/` or `docs/poker/traces/` folder:

- `GET /api/v1/jobs/{job_id}/training.jsonl` — decision traces (optional `?seat=`)
- `GET /api/v1/jobs/{job_id}/replay.json` — public replay

## Reporting rule

For every commit that lands on `main`, append an entry to the affected competition’s report (`docs/tank/REPORT.md` or `docs/poker/REPORT.md`) covering **why**, **what changed**, and **data-driven results** (plus trace paths).
