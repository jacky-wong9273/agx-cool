# 財多身子弱 richer-feature measurement

`measure.py` fits the tables policy declared in `docs/poker/traces/2026-11-14_caiduo_rich_protocol.json`.

The protocol file is the holdout, the feature ladder, and the 90% full-action bar. It was written before the new training downloads and before the fit. `score` reads discovery jobs only while fitting, then scores the holdout once.

This directory is not a submission. It does not edit `poker/runscript.js`. Do not concatenate it into the live template unless a score file records a pass against that bar.

```bash
python3 poker/caiduo_rich/measure.py selftest
python3 poker/caiduo_rich/measure.py score \
  --protocol docs/poker/traces/2026-11-14_caiduo_rich_protocol.json \
  --training-dir /path/to/training \
  --out docs/poker/traces/2026-11-14_caiduo_rich_score.json
```

Training jsonl files stay out of git. The export seat is `observation.me.player`.
