# What is in this directory

77 official MAIN matches, own seat only.

- Window: `2026-11-30T11:25:18.337566+08:00` through `2026-11-30T18:05:06.314368+08:00` (created_at of the first and last included job).
- First pull started `2026-11-30T17:54:37.787357+08:00`. Closing pull `2026-11-30T18:06:45.862695+08:00` to `2026-11-30T18:07:34.159978+08:00`. The closing pull resumed files already on disk and added the rounds that landed during the download.
- 37,303 decision rows. Places: 17 first, 25 second, 21 third, 14 fourth. Row counts: 8,554 / 12,888 / 10,092 / 5,769.
- `jobs/{id}.json`, `training/{id}_training.jsonl`, `replay/{id}_replay.json`. Checksums, request ids, opponents, and source URLs are in `manifest.json`.
- Largest file 4,770,861 bytes. Training bytes 33,373,993. Replay bytes 326,276,643.
- A label pass of all 77 training files through `tank/v10/agent.js` (zero weights, 4 processes) labelled every match. 0 rows were unsayable. 31,534 rows have a positive place weight. The 5,769 fourth-place rows are stored and carry weight 0. Replay files were not labelled.

One gap inside the window: no `mine=true` job between `b7a2f214-93ce-4ffa-8202-887a50888800` at 14:15:09 HKT and `44c3535d-8bd2-476a-9bfa-c0e41fe578c4` at 14:40:17 HKT (25.1 minutes, the 14:20, 14:25, 14:30, and 14:35 HKT rounds).

The fine-tune reads `training.jsonl` only. Opponent display names stay on the job records. Opponent actions in `replay.json` are not labels.

How to train: `docs/tank/FLY_v10_official_finetune.md`.
