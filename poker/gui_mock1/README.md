# GUI-MOCK-1

Tables-and-rules trace imitation of `gui` for `rsi-poker-4.1` / poker-4-cash (`b70f410e-2e0b-5136-8883-2e81f340cb7e`).

This is a review candidate. It does not replace `poker/runscript.js` and it is not a tip.

## What ships

- `bot.js` — `act(view)`. Legal mask, size snap, deterministic mix.
- `tables.js` — frequencies fit on the 16 train jobs only.
- `extract.py` — player-id extractor. Keeps `event["player"] == gui` participant index.
- `fit.py` — rebuilds `tables.js` from `decisions.jsonl`. Refuses to fit if no holdout rows were skipped.
- `eval.js` — scores a decision dump. The locked holdout is not used to fit.
- `test_policy.js` — synthetic mask checks. No replays.

## Replay rule

Official public replays use Williams reseating. Each rotation's `A` array maps physical seat to participant id, and `act` events carry both `seat` and `player`. Gui's participant index is the roster seat of `display_name == "gui"`. Filtering on a fixed physical seat equal to that index mixes in opponents.

Raw replays are not in git. Put them in `$HOME/v11a_out/gui_mock1_manual/replays/{job_id}.json` (gitignored if copied under this directory). `training.jsonl` is not used.

```bash
python3 poker/gui_mock1/extract.py
python3 poker/gui_mock1/fit.py
node poker/gui_mock1/test_policy.js
node poker/gui_mock1/eval.js "$HOME/v11a_out/gui_mock1_manual/decisions.jsonl" holdout
```

Holdout jobs, locked before scoring: `fadf517c-8832-4385-8cfd-c8ff8eeacd16`, `f1ad6a64-4f7b-4ecf-9416-c883e489f29f`, `480629e8-852a-4814-9a88-4a4a2e7249c0`, `fd936ea8-229f-41e2-89d8-80abffb2ae63`.

See `REPORT.md` for the fidelity numbers.
