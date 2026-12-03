# What is in this directory

The evidence behind `docs/tank/V10_FINETUNE_PARADIGM.md`. Nothing here was trained, exported, tipped or played on the farm. No weights are read.

- `review.py` reads the official own-seat exports of three windows and writes `review.json`:

      python3 docs/tank/traces/2026-12-03_finetune_review/review.py > docs/tank/traces/2026-12-03_finetune_review/review.json

  It uses the trainer's own parsers (`tank.v10.clones.parse`, `tank.v10.official.outcome_track`, `split_holdout`) and the league GAE (`tank.v10.ppo.gae`) with λ 0.98, so the advantages are the ones the third fly trained on. On this VM it takes about 20 s and its output is byte-identical between runs.
- `review.json` keys:
  - `corpora.{v12_1dec, v12_2dec, v13_2dec}`: per window, matches, rows, places, mean place with se, win rate, end reasons, points and kills at our last decision, `deaths` (deaths seen in our observations), `elimination` (our tank out of lives before the end; rule in the block), `field` (per opponent with at least 15 shared matches: how often we finish ahead or behind).
  - `place_differences`: unpaired live differences between windows, matches as units. Descriptive only.
  - `action_rates`: share of decisions holding each command type, per window, and v13 minus both v12 windows with z.
  - `advantage.{v13_2dec, v12_1dec}`: the normalised Φ-GAE advantage the third fly used, on the trainer's 80/20 split by time: mean by place, between- and within-match variance, autocorrelation by lag, integrated autocorrelation time, effective held-out rows, mean advantage binned by state-only features, the held-out R² of a state-only linear fit, and the most negative held-out decision with its file and line.
  - `live_power`: live matches per arm needed to see a given place difference.
  - `flies`: arithmetic on the three flies' reported figures (`../2026-12-01_finetune_first/first_run.json`, `../2026-12-02_finetune_warm/warm_run.json`, `adv_fly.json`) and `tank/v10/config.json`.
- `adv_fly.json`: the third (advantage) fly and its 200-seed dev screen, figures as reported in the 3 Dec review brief from `runs/finetune_official_2026-12-01_adv/finetune.json` (job 146788). The run directory is on the GPU host and not in git.

The windows:

| key | directory | code hash | matches |
|---|---|---|---|
| `v12_1dec` | `docs/tank/traces/2026-12-01_08hkt/` (30 Nov 08:00 to 1 Dec 08:00 HKT) | `0330b221…` (v12) | 231 |
| `v12_2dec` | `docs/tank/traces/2026-12-03_08hkt/excluded/v12/` (2 Dec 08:00 to 17:40 HKT) | `0330b221…` (v12) | 117 |
| `v13_2dec` | `docs/tank/traces/2026-12-03_08hkt/` (2 Dec 17:45 HKT to 3 Dec 08:00 HKT) | `3f7fbae5…` (v13) | 171 |

A line number in the doc is the 1-based line of the `training.jsonl` file; line 1 is the metadata record, so decision `i` (0-based) is line `i + 2`.
