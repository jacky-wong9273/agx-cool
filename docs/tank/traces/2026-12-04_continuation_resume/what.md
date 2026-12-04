# What: the funded continuation's budget, jobs and looks, 2026-12-04

Checkout: `4eb5abaf50974d634c1494296ea05b784b848dab`, the tip of `cursor/tank-main-traces-through-04dec-db24` (#260, stacked on #258 at `57359fd8`). The document that reads these files is `docs/tank/V10_CONTINUATION_RESUME.md`.

No GPU job was run. No match was played. No run directory was read, resumed, written or exported.

## Files

| Path | Role |
|---|---|
| `budget.py` | Writes `budget.json`. Every input is a key of `../2026-12-04_continuation_check/run_reported.json` or `design.json`; the plan simulation is `operating()` of `../2026-12-04_continuation_check/design.py`, loaded from that file and not copied. |
| `budget.json` | `bar_power_by_length`: the 1,200-seed bar's power at the late pool rate for 1,000 to 5,000 iterations. `budget`: hours, decisions and train-stream matches of 4,000 iterations at the failed run's measured throughput, and the headroom of the 1.2e9 decision cap. `plans`: five look schedules over 4,000 iterations, simulated under five true-rate scenarios, with the bar's power and the export probability. `chosen`: the plan `config.continue_funded.json` carries. `jobs`: the 48-hour jobs that 36 hours per train process gives, and the worst case of the last one. |

## Inputs and what they are

| Input | Figure | Source |
|---|---|---|
| seconds per iteration | 75.83 | `run_reported.json` `derived.throughput`: the failed continuation, 240 iterations on gpu-4080-401 with 4 workers |
| decisions per iteration | 273,562 | same |
| matches per iteration | 206.9 | same |
| late pool rate | −0.00491 place per 1,000 iterations | `design.json` `plan_operating_characteristics.rates_per_1000_iterations.p`: league 2123 → 7340 on the calibration pool, 400 dev seeds |
| late head-to-head rate | −0.0496 | `.h`, same seeds |
| bar se at 1,200 seeds | 0.00779 | `design.json` `revised_check_and_bar.bar.se` |
| look hours | 0.714 | `design.json` `farm_cost.look_hours`: 4,000 head-to-head matches at the training rate and 1,600 pool matches at 1.45/s with 4 workers (warm fly, `2026-12-02_finetune_warm/warm_run.json`) |
| shared noise between looks | head to head 0.067, pool 0.555 | `design.json` `plan_operating_characteristics.shared_share` |

## Reproduce

```bash
python3 docs/tank/traces/2026-12-04_continuation_resume/budget.py
```

It takes about two seconds and gives the same `budget.json` (400,000 draws, numpy seed 0).
