# Official MAIN tank traces — 2026-12-01 08:00 HKT daily rerun

- Window (HKT Asia/Hong_Kong): 2026-11-30T08:00:00+08:00 inclusive to 2026-12-01T08:00:00+08:00 exclusive
- Collection started: 2026-12-01T09:25:22.754534+08:00 HKT; completed (manifest rebuilt after training retries): 2026-12-01T09:52:33.549385+08:00 HKT
- First pass: 15/272 training.jsonl downloads failed with network/TLS status 0; all 15 retried serially and completed HTTP 200. Final corpus is 272/272 complete job+training+replay triples.
- Save path: `/workspace/tank-v10-official-traces/2026-12-01_08hkt`
- Live official MAIN: version 12, code_hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`, created 2026-11-30T11:22:33.382754+08:00, effective next_round 2026-11-30T11:25:00+08:00, version GET request_id `064bd9395dd640418cf57bb8f54f5127`
- Mid-window version change: True (v11 last job 2026-11-30T11:20:08.012703+08:00; v12 first job 2026-11-30T11:25:18.337566+08:00)
- v11 code_hash `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a` created 2026-11-20T11:56:25.125080+08:00
- Jobs / matches in window: 272
- Complete job+training+replay triples: 272 / 272
- Decision rows: 129317
- Places: {1: 62, 2: 72, 3: 76, 4: 62}
- By version: {"v11": {"matches": 41, "decision_rows": 19667, "places": {"1": 12, "2": 8, "3": 10, "4": 11}, "code_hash": "f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a"}, "v12": {"matches": 231, "decision_rows": 109650, "places": {"1": 50, "2": 64, "3": 66, "4": 51}, "code_hash": "0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe"}}
- Gaps: 16 of 288 expected 5-minute slots missing; prior 14:20–14:35 HKT 30 Nov gap still present: ['2026-11-30T14:20:00+08:00', '2026-11-30T14:25:00+08:00', '2026-11-30T14:30:00+08:00', '2026-11-30T14:35:00+08:00']
- Missing slots (HKT):
  - 2026-11-30T14:20:00+08:00
  - 2026-11-30T14:25:00+08:00
  - 2026-11-30T14:30:00+08:00
  - 2026-11-30T14:35:00+08:00
  - 2026-12-01T00:05:00+08:00
  - 2026-12-01T00:15:00+08:00
  - 2026-12-01T00:20:00+08:00
  - 2026-12-01T02:20:00+08:00
  - 2026-12-01T02:25:00+08:00
  - 2026-12-01T02:30:00+08:00
  - 2026-12-01T02:35:00+08:00
  - 2026-12-01T02:40:00+08:00
  - 2026-12-01T02:45:00+08:00
  - 2026-12-01T07:45:00+08:00
  - 2026-12-01T07:50:00+08:00
  - 2026-12-01T07:55:00+08:00
- HTTP failures / incomplete files: 0
- Oldest edge jobs:
  - d2969131-910f-4c00-a8fb-eb199d80349f 2026-11-30T08:00:13.450767+08:00 place=3 v11 rows=500
  - 9beab5c5-90fb-4245-a071-e340d2ca3b84 2026-11-30T08:05:05.998417+08:00 place=3 v11 rows=518
  - 3588d6f2-c117-4402-8d92-cc58ca744723 2026-11-30T08:10:09.966009+08:00 place=2 v11 rows=510
- Newest edge jobs:
  - f44f43f2-9d98-42e8-88c8-76c949fd06e9 2026-12-01T07:30:19.866964+08:00 place=1 v12 rows=533
  - 9d11229e-d47f-4019-b971-41e31eaf3dbf 2026-12-01T07:35:06.297202+08:00 place=3 v12 rows=467
  - 05086ea3-a34f-4d4e-9a8f-0b95a88b13d0 2026-12-01T07:40:17.353745+08:00 place=2 v12 rows=533
- This MAIN key's GET /api/v1/me/competitions returned only MAIN tank (4e549814-238e-529f-a048-6dc71fadd109) and a poker competition; official TEST was not present and no TEST bodies were saved.
- No API keys, tokens, or Authorization header values were written.

## On this branch

Version 12 is in `jobs/` and `training/` (231 matches, 109,650 rows) and is the train set. Version 11 is in `excluded/v11/` (41 matches, 19,667 rows) and is not trained. Replay files are not committed; their sha256 values are in `manifest.json`. Every training.jsonl sha256 matches the inventory, 272/272, with no missing or extra jobs. `fetch_status` is `complete`. Label pass: 231/231, unsayable 0, positive-weight 89,494, zero-weight 20,156.
