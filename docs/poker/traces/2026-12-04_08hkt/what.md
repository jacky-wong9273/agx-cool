# What is in this corpus

Bodies were collected from the official MAIN API with the MAIN key only, then arranged on disk at `/workspace/poker-official-traces/2026-12-04_08hkt`. No row was invented. Official TEST bodies were not saved.

- jobs/ and training/: 141 live official MAIN v11 matches whose training exports carry code hash `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. These are the train-set files.
- excluded/unknown/jobs/ and excluded/unknown/training/: 2 official own-entry matches (`bee9c254-5eb1-45c8-86c1-fa7513fabd55` and `f7f6c80a-e61c-4490-986e-414c1d256ba5`) whose training exports omitted source_hash. Inventoried, not trained.
- jobs_index.json: the mine=true list rows inside the window.
- manifest.json: collection inventory, per-job sha256, gaps, and HTTP results. The 143 listed jobs are complete triples (143/143, 0 HTTP failures). fetch_status is not a complete official window: 1 of 144 expected 10-minute slots is missing (`2026-12-03T23:40:00+08:00`). The live_main.effective_next_round_hkt field in that file came from competitions next_round.start_at and is not the time version 11 became live.
- manifest.md and receipt.json: the collection note and compact receipt.
- Replay sha256 values are recorded in the manifest. Replay files stay on the box under replay/ and are not in git, following the prior official-MAIN fine-tune corpus convention.

Official poker rounds in this window were every 10 minutes, from 2026-12-03T08:00 through 2026-12-04T07:50 HKT, except the missing 23:40 HKT 3 Dec slot.

This corpus does not tip, merge, start a GPU job, or edit runscript.js.
