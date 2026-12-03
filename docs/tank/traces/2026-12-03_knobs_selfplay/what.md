# Fine-tune knobs and self-play: second-pass evidence, 3 Dec 2026

`evidence.py` reads the three fly records, `docs/tank/traces/2026-12-03_finetune_review/review.json`
and the official v11 and v12 own-seat exports. It uses no weights, no network and no API. The analysis
is in `docs/tank/V10_FINETUNE_PARADIGM.md` sections 10 and 11.

```bash
python3 docs/tank/traces/2026-12-03_knobs_selfplay/evidence.py > docs/tank/traces/2026-12-03_knobs_selfplay/evidence.json
```

| Key | What |
|---|---|
| `flies` | Per fly: objective, lr schedule (lr, warmup epochs, end lr), minibatch, epochs planned and run, stop reason, KL after, held-out NLL, held-out decisions changed, play readings |
| `readings` | The four 200-seed play readings: z, one-sided p of "worse", the mean and its se as if independent, and the chance of two or more significantly worse readings under no effect |
| `information` | Effective rows (rows over the integrated autocorrelation time of the advantage target), minibatch share, KL relative to one league iteration, decisions changed per match |
| `live_scaling` | Live MAIN v11 (the same Stage 2 league at iteration 2123, 576,038,551 decisions) against v12 (iteration 7340, 2,000,107,094 decisions): mean place, se, difference, detectable difference |
| `continuation_check` | Arithmetic for the in-run frozen-seat check of the continuation; the assumptions are named in the record |

`critic_init.py` (added with the code, after the analysis) measures what a fresh critic reads before training under the shipped Gaussian initialisation, He-normal, and the earlier uniform layers with a zero value head. It plays three smoke matches with a random actor and needs no GPU (paradigm section 13 item 4).

```bash
PYTHONPATH=. python3 docs/tank/traces/2026-12-03_knobs_selfplay/critic_init.py > docs/tank/traces/2026-12-03_knobs_selfplay/critic_init.json
```

The v11 facts come from `docs/tank/traces/tank-v10-wall-2123-2026-11-20-main/why.md` on
`origin/cursor/tank-v10-wall-2123-main-tip-4b88`, commit `b6ba4e5`. That receipt is not on this branch.
Its export hash `f597fd34…` is the `source_hash` of the 41 v11 exports in
`docs/tank/traces/2026-12-01_08hkt/excluded/v11/`.
