# First fine-tune fly, as reported

`first_run.json` holds the figures Jacky reported from the first official-trace fine-tune, `runs/finetune_official_2026-12-01/` on the GPU host. That fly ran the 966ea71 trainer with the 3e-5 / 4-epoch config. The run directory, its log and its weights are not in git. The output weights have sha256 `446804c9981e4ed6be6fe525ae1690c6608b17a78abf7ebf9921b62262a3ff89`. They stay where they are as the conservative baseline.

`reported` is copied as given. `derived` is arithmetic on those figures and on the 966ea71 code, with the line each derivation reads. Nothing in `derived` was measured on the farm.

The review that reads this file is `docs/tank/V10_FINETUNE_REVIEW.md`.
