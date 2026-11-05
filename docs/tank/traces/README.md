# tank traces

`main` does not store match dumps. Historical tank v8* training data stays on `train/tank-v8.*`.

`v812a_140032_r40000_softwatch.json` is a short cited summary of the closing v8.12a soft-watch. It is not a match dump. The why is `docs/tank/FINDINGS_v8_superseded.md`.

`opinion_v8_fresh_2026-11-05.json` summarizes the live v7 sample, the tier-adjusted ratings, and the sim gate and round robin behind `docs/tank/OPINION_v8_fresh.md`. It is not a match dump.

Daily consolidate previously used `data/tank/` on `dev`. That path is retired for new runs.
