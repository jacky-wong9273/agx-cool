# agx-cool

Personal strategies for [AGX](https://agx.cool) competitions.

## Competitions

| Game | Template | Competition ID |
| --- | --- | --- |
| Multiplayer Tank Battle | `tank-3-melee` | `4e549814-238e-529f-a048-6dc71fadd109` |
| Multiplayer Texas Hold'em | `poker-4-cash` | `b70f410e-2e0b-5136-8883-2e81f340cb7e` |

## Branches

- `main` — shipping versions only. Every push to `main` is posted to agx.cool and logged in `docs/MAINLOG.md`.
- `dev` — development and local testing. Do not post from `dev`.

## Runscripts

- `tank/runscript.js` — shipping tank strategy (`act` / official kit + `onIdle`)
- `poker/runscript.js` — shipping poker strategy (`act`)

Official reference baselines live under `tank/baselines/` and `poker/baselines/` for study; they are not auto-submitted.

## Auth

Use account API key env `AGX_COOL_API_KEY` (Cursor secret `agx_cool_api_key` on the `agx-cool` environment).

## Trace / improvement data

After matches settle, pull per-job traces:

- `GET /api/v1/jobs/{job_id}/training.jsonl` — decision traces (optional `?seat=`)
- `GET /api/v1/jobs/{job_id}/replay.json` — public replay

## Reporting rule

For every commit that lands on `main`, append an entry to `docs/MAINLOG.md` covering **why**, **what changed**, and **what was posted** to agx.cool.
