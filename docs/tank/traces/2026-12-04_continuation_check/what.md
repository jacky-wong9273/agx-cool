# What: review of the continuation's in-run check, 2026-12-04

Checkout: `a7547537f42d05f51e22346f78e53325229cd082`, the tip of `cursor/tank-v10-finetune-paradigm-review-1ea0`. The review that reads these files is `docs/tank/V10_CONTINUATION_CHECK.md`.

No GPU job was run. No run directory was resumed, written or exported. Every match below was played on a 4-CPU VM with `tank.sim`, on dev seeds only: match seed `121,000,000 + i` for dev index `i`.

## Files

| Path | Role |
|---|---|
| `reported.py` | Writes `run_reported.json`. It plays no match. Its inputs are the figures of `runs/continue_2026-12-03/run.json` as reported from the Windows snapshot of the farm tree. That run directory is not in the repository. |
| `run_reported.json` | `run`: the run as reported. That covers the config at `a7547537`, preflight, host, initialization, iteration 240, 65,654,851 run decisions, the check record, and the sha256 of `frozen.bin`, `latest.bin` and `snap_000240.bin`. `derived`: the check recomputed. It also holds the variance split, the tables per iteration, the throughput, the utility-to-place scale, the power at this se, and the weights behind the window. |
| `measure.py` | Writes `measure.json`. It plays the matches below with the four actors in `actors` and resumes from a partial `measure.json`. |
| `measure.json` | `E1_frozen_tables`: the old statistic. That is the frozen seat's utility at `frozen` tables (three seats playing the learner's weights, one the frozen weights with boost and argmax), under the conditions that separate loadout, sampling and temperature. It also includes three league-history pairs. `E1_contrasts`: paired differences of those conditions. `E2_paired`: `evaluate.play_arms` and `summarize` in the export form (boost, argmax). There are four kinds: the identity, v13 against the league, the league (7340) against 2123, and 2123 against 1100. Each is read head to head (`field:<reference>`) and against the calibration pool. Per-seed rows are kept. |
| `design.py` | Writes `design.json`. It plays no match; every figure is arithmetic on `run_reported.json` and `measure.json`. |
| `design.json` | `old_statistic_at_the_start`: the run's baseline and window against an independent reading of the start's own value. `old_statistic_decomposition`: loadout, sampling and sharpening. `league_history`: rates per 1,000 iterations of the old statistic, head to head and on the pool, plus per-seed sd and sensitivity. `old_check_power_at_the_late_league_rate`. `revised_check_and_bar`: head-to-head power at 400–1500 seeds, futility cost, and the bar's power. `farm_cost`: hours per look and per run. `plan_operating_characteristics`: the documented plan simulated with every look's decision. It uses the shared start arm, five true-rate scenarios, interim harm z 1.645 against 2.576, and shared noise 0.5 and 0.9 as sensitivity. The simulation uses 400,000 draws and numpy seed 0. |

## Actors (`measure.json` `actors`)

| Key | Weights sha256 | Iteration | Trained decisions | Source export |
|---|---|---|---|---|
| `it1100` | `243461ee…` | 1100 | 297,636,126 | `docs/tank/traces/tank-v10-observe-1100-2026-11-19-main/tank_v10_export_observe.js` at `6f234e09` |
| `it2123` | `786d222c…` | 2123 | 576,038,551 | `docs/tank/traces/tank-v10-wall-2123-2026-11-20-main/tank_v10_export_wall.js` at `b6ba4e55` (live MAIN v11) |
| `league` | `a9759ab1…` | 7340 | 2,000,107,094 | `docs/tank/traces/tank-v10-2e9-2026-11-30-main/tank_v10_export.js` at `f29e5668` (live MAIN v12; the continuation's start and the bar's reference) |
| `v13` | `582b829e…` | – | 2,000,194,298 | `docs/tank/traces/2026-12-02_v10_finetune_main_tip/tank_v10_finetune_export.js` at `f19aa80c` (live MAIN v13) |

Each actor's weights were cut from its export's blob and checked against the sha256 above before any match. `agent.js` `28babbd7…` and `sim.py` `0eee3c6f…` are the files of this checkout.

## Dev indices used

| Indices | Use |
|---|---|
| 10000–11999 | E1, the six start conditions (2,000 tables each) |
| 10000–10999 | E1, the three league-history pairs (1,000 tables each) |
| 12000–12049 | E2, the identity (50 seeds) |
| 12000–12599 | E2, v13 against the league (600 seeds, both readings) |
| 13000–13399 | E2, league against 2123 and 2123 against 1100 (400 seeds, both readings) |

The pre-registered checks of `V10_CONTINUATION_CHECK.md` use dev 15000–16399 (continuation) and 17000–18399 (fine-tune), which this research did not play. Dev 0–199 belongs to the earlier screens and gates.

## Reproduce

```bash
python3 docs/tank/traces/2026-12-04_continuation_check/reported.py
python3 docs/tank/traces/2026-12-04_continuation_check/measure.py   # about 1.3 hours on 4 CPUs; resumes
python3 docs/tank/traces/2026-12-04_continuation_check/design.py
```
