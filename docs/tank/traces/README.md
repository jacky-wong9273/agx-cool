# tank traces

`main` does not store match dumps. Historical tank v8* training data stays on `train/tank-v8.*`.

`v812a_140032_r40000_softwatch.json` is a short cited summary of the closing v8.12a soft-watch. It is not a match dump. The why is `docs/tank/FINDINGS_v8_superseded.md`.

`opinion_v8_fresh_2026-11-05.json` summarizes the live v7 sample, the tier-adjusted ratings, and the sim gate and round robin behind `docs/tank/OPINION_v8_fresh.md`. It is not a match dump.

`sc1_2026-11-05.json` holds the sc1 dig behind `docs/tank/DIG_sc1.md`: engine hashes, the trainer freeze check, the opinion gate reproduction, the screen, the CMA-ES history, validation, the final gates, the round robin, the ablation, the TEST manifest, and the `tank/runscript.js` identity check. `sc1_params.json` is the tuned parameter set that `tank.scripted.build` renders into `tank/scripted/candidates/sc1.js`. Neither is a match dump.

Daily consolidate previously used `data/tank/` on `dev`. That path is retired for new runs.
