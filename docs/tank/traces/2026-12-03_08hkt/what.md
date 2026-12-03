# What is in this corpus

Bodies were collected from the official MAIN API with the MAIN key only, then arranged on disk at `/workspace/tank-v10-official-traces/2026-12-03_08hkt`. No row was invented. Official TEST bodies were not saved.

- jobs/ and training/: 171 live official MAIN v13 matches. These are the train-set files.
- excluded/v12/jobs/ and excluded/v12/training/: 117 v12 matches (hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`). Inventoried, not trained.
- jobs_index.json: the mine=true list rows inside the window.
- manifest.json: collection inventory, per-job sha256, gaps, and HTTP results. fetch_status is `complete` (288/288 complete job+training+replay triples).
- manifest.md and receipt.json: the collection note and compact receipt.
- Replay sha256 values are recorded in the manifest. Replay files stay on the box under replay/ and are not in git, following the prior official-MAIN fine-tune corpus convention.

0 of 288 expected 5-minute official slots have no mine=true job. The list is in manifest.json under missing_slots_hkt.

This corpus does not tip, merge, start a GPU job, or edit runscript.js.

