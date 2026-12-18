# What is in this corpus

Bodies were collected from the official MAIN API with the MAIN key only, then arranged on disk at `/workspace/poker-official-traces/2026-12-03_08hkt`. No row was invented. Official TEST bodies were not saved.

- jobs/ and training/: 143 live official MAIN v11 matches whose training exports carry code hash `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. These are the train-set files.
- excluded/unknown/jobs/ and excluded/unknown/training/: 1 official own-entry match (`ade76086-ce72-4739-9ccb-ea4f6f4b1667`) whose training export omitted source_hash. Inventoried, not trained.
- jobs_index.json: the mine=true list rows inside the window.
- manifest.json: collection inventory, per-job sha256, gaps, and HTTP results. fetch_status is `complete` (144/144 complete job+training+replay triples). The live_main.effective_next_round_hkt field in that file came from competitions next_round.start_at and is not the time version 11 became live.
- manifest.md and receipt.json: the collection note and compact receipt.
- Replay sha256 values are recorded in the manifest. Replay files stay on the box under replay/ and are not in git, following the prior official-MAIN fine-tune corpus convention.

0 of 144 expected 10-minute official slots have no mine=true job. Official poker rounds in this window were every 10 minutes, from 2026-12-02T08:00 through 2026-12-03T07:50 HKT.

This corpus does not tip, merge, start a GPU job, or edit runscript.js.
