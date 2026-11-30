# Why this directory exists

Jacky asked for the official MAIN traces from the live tank-v10.0 tip, on the fine-tune branch, so the 1 Dec 2026 morning job can train on them.

Live official MAIN was read from `GET /api/v1/me/competitions` and `GET /api/v1/me/competitions/4e549814-238e-529f-a048-6dc71fadd109/versions/12` during this pull. It is version 12, code hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`, 487860 bytes, created `2026-11-30T03:22:33.382754+00:00` (11:22:33 HKT). `submission-check` for that hash returned `passed`.

`GET /versions/12` does not return `request_id` or `effective`. The confirm that created this `created_at` and this code hash is request `07641e74-cd08-59fa-a730-f0e4c13abcd9`, effective `next_round`, target round `2026-11-30T03:25:00Z` (11:25 HKT). The corpus agrees: the first included job is `6a00b17d-cd67-4adb-a6b9-b4a255192d20` at `2026-11-30T03:25:18Z`.

The five jobs before that, `2c9e2525`, `638240b2`, `bd4213a3`, `d085ab77`, and `51d0d576` (the 03:20Z round), are official MAIN version 11, code hash `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a`. Their ids and hashes are in `manifest.json`. Their bodies are not in this directory.

Official TEST was read with the TEST key and left out. It is still version 8, code hash `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`. No TEST file was saved.

Match ids came from authenticated `GET /api/v1/jobs?mine=true` for this competition. Each included job is `GET /api/v1/jobs/{id}` and `GET /api/v1/jobs/{id}/training.jsonl`. `replay.json` was fetched with no key. The public newest-1000 feed, `score_history`, and the version-rating history were not the match source.

This pull is not the 08:00 HKT daily collector. That routine was not created or edited.
