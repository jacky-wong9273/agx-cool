# Why this directory is the train set

The fine-tune train set is our live official MAIN version-11 matches from 2026-12-02T08:00:00+08:00 through 2026-12-03T08:00:00+08:00 (inclusive start, exclusive end, Asia/Hong_Kong). Version 11 is code hash `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. That version was created 2026-11-13T13:15:22+08:00 and did not change in this window. Do not treat competitions next_round.start_at as the version effective time.

The 143 v11 matches, 49093 decision rows (place 1: 19, place 2: 18, place 3: 10, place 4: 15, place 5: 40, place 6: 41), are the train set. Each of those training exports carries this code hash.

One additional official MAIN own-entry match is inventoried and excluded: job `ade76086-ce72-4739-9ccb-ea4f6f4b1667` at 2026-12-02T17:20:02+08:00, seat 5, place 4, 417 decision rows, training schema agent-tournament.training-export.v3, export_complete true. Its training metadata omitted source_hash, so the live version cannot be verified from the export. Files are under `excluded/unknown/` and included_in_corpus is false. The job+training+replay triple itself is complete.
