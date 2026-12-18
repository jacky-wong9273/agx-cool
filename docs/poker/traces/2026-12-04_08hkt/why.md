# Why this directory is the train set

The fine-tune train set is our live official MAIN version-11 matches from 2026-12-03T08:00:00+08:00 through 2026-12-04T08:00:00+08:00 (inclusive start, exclusive end, Asia/Hong_Kong). Version 11 is code hash `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. That version was created 2026-11-13T13:15:22+08:00 and did not change in this window. Do not treat competitions next_round.start_at as the version effective time.

The 141 v11 matches, 47172 decision rows (place 1: 14, place 2: 9, place 3: 17, place 4: 13, place 5: 39, place 6: 49), are the train set. Each of those training exports carries this code hash.

Two additional official MAIN own-entry matches are inventoried and excluded, because their training metadata omitted source_hash, so the live version cannot be verified from the export. Files are under `excluded/unknown/` and included_in_corpus is false. Both job+training+replay triples are complete:

- job `bee9c254-5eb1-45c8-86c1-fa7513fabd55` at 2026-12-04T03:00:02+08:00, seat 3, place 5, 442 decision rows, training schema agent-tournament.training-export.v3, export_complete true
- job `f7f6c80a-e61c-4490-986e-414c1d256ba5` at 2026-12-04T07:20:02+08:00, seat 5, place 5, 420 decision rows, training schema agent-tournament.training-export.v3, export_complete true

This window is not slot-complete: 1 of 144 expected 10-minute official slots has no mine=true job (`2026-12-03T23:40:00+08:00`). The 143 listed own-entry jobs were all fetched. Do not claim the full official window corpus is complete.
