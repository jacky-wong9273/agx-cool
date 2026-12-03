# Terrain complexity on official MAIN traces, 3 Dec 2026

Observe-only. Official own-seat `training.jsonl` exports and job json; no weights, no network, no API.
The analysis is in `docs/tank/V10_FINETUNE_PARADIGM.md` section 12.

## Order of commits

| Commit | What | Outcomes read? |
|---|---|---|
| `22e770f` | `PREREG.md` alone: measure, bins, outcomes, tests, decision rule | no |
| `f63a97e` | `terrain.py` and `maps.json` (maps only: generator parity, measures, training-map comparison, tercile cuts) | no |
| later | `terrain.json` (the pre-declared analysis), `explore.json` (follow-ups, not pre-declared), this file | yes |

`terrain.py` was debugged on the v11 corpus (`terrain.py debug`), which `PREREG.md` puts out of scope.

## Files

| File | Written by | Keys |
|---|---|---|
| `PREREG.md` | hand | the plan |
| `terrain.py` | hand | modes `maps`, `outcomes`, `explore`, `debug` |
| `maps.json` | `terrain.py maps` | `map_matches_generator`, `official`, `training`, `official_vs_training_ks`, `tercile_cuts_C`, `extremes` |
| `terrain.json` | `terrain.py outcomes` | everything in `maps.json`, plus `primary`, `per_actor`, `secondary_measures`, `outcome_slopes_on_zC`, `terciles`, `path`, `matches_table` (one record per match, with `at.file` and line pointers) |
| `explore.json` | `terrain.py explore` | `stall_kinds`, `stall_kind_share_of_go_rows_by_C_tercile`, `place_on_stall_and_C`, `most_blocked_tenth` |

Line numbers count from 1, and line 1 of an export is the metadata record. So decision row `i` (0-based)
is line `i + 2`, and every map is read from line 2.

## Reproduce

```bash
python3 docs/tank/traces/2026-12-03_terrain_review/terrain.py maps > docs/tank/traces/2026-12-03_terrain_review/maps.json
python3 docs/tank/traces/2026-12-03_terrain_review/terrain.py outcomes > docs/tank/traces/2026-12-03_terrain_review/terrain.json
python3 docs/tank/traces/2026-12-03_terrain_review/terrain.py explore > docs/tank/traces/2026-12-03_terrain_review/explore.json
```

Each of the first two takes about 50 s on this VM; most of it is the 4,000 training maps.

## Results in one place

- 519 of 519 official maps equal `tank.sim.mapgen.generate(seed)` (`maps.json` `map_matches_generator`).
- **Same distribution in training.** Blocked share C on official maps and on 4,000 Stage 2 train seeds:
  - mean 0.2684 against 0.2680;
  - every listed quantile from q25 to q99 is equal;
  - KS D 0.022, p 0.976 (`official_vs_training_ks.C`).
- **Primary.** Place on z(C) with an actor indicator: slope −0.0014 place per sd, HC1 se 0.0459, 95%
  interval [−0.091, +0.089]. Not supported (`terrain.json` `primary`).
  - Per actor: v12 +0.0024 (se 0.058), v13 −0.0089 (se 0.074).
  - The signs differ (`per_actor`, `same_sign_v12_v13` false).
- **Path.** `blocked_terrain` rejections of `go`: 0 in 248,404 decision rows; `blocked_tank`: 717
  (`path.rejected_go_total`).
- **Stalled go** rises with C: +0.0064 share per sd, se 0.0010 (`outcome_slopes_on_zC.stalled_go_share`).
  - 9,657 of the 9,693 stalled rows are reversals (`explore.json` `stall_kinds`).
