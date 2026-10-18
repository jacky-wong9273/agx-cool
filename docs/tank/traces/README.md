# Multiplayer Tank Battle — traces

Drop exported AGX traces here (one folder or file set per job/match).

Preferred:

- `training.jsonl` from `GET /api/v1/jobs/{job_id}/training.jsonl`
- `replay.json` from `GET /api/v1/jobs/{job_id}/replay.json`

Name files `YYYY-MM-DD_<jobId>_training.jsonl` (and matching replay). Index them in `../REPORT.md`.

## v7 evidence (indexed, not re-copied)

v7 is built from two draft branches. The blobs stay there.

- PR #27, `cursor/tank-v6-live-tip-19fe`: `2026-10-15_v6_<jobId>_{training.jsonl,replay.json,job.json}` for the eight live v6 matches, plus `2026-10-15_v6_5ad16ec5f35e_submission.json`. Job ids are the trace-index row in `../REPORT.md`.
- PR #28, `cursor/tank-v7-leads` @ `efe1fb5`: `docs/tank/analysis/2026-10-15_v7_leads.md` and the tables under `docs/tank/analysis/data/`. Raw 500-match replays were not committed there either.
