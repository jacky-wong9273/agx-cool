# v8.12a checks on the build VM (2026-11-01)

CPU only (4 cores, no GPU, no Slurm). No training run. Each JSON is the `--out` of the command next to it, run from the repo root on `train/tank-v8.12` with the v8.12a commits. `OMP_NUM_THREADS=1`.

| File | Command | Result |
| --- | --- | --- |
| `gate_calib_a_v7_self.json` | `python3 -m tank.v8.gate_v7 --cand v7 --seeds 200` | Δ = 0 on all 800 pairs, SE 0, UCB 0: no pass (exit 1), since the rule is strictly below 0. 1-vs-3 v7 mean place 2.500 |
| `gate_calib_b_v811_tip.json` | `python3 -m tank.v8.gate_v7 --cand tank/v8/exports/best.js --seeds 200` | fail (exit 1), as required: mean Δ +1.229, SE 0.041, UCB +1.295 over 200 seeds × 4 rotations |
| `fidelity_v7_200.json` | `python3 -m tank.v8.gate_v7 --fidelity 200` | v7 place 2.518 ± 0.056, 3.70 stars/match, last 25%; exit 1 on the preset rule (place ≤ 2.50 and stars ≥ 3.0) |
| `bc_pilot_200.json` | `python3 -m tank.v8.bc --out /tmp/bc_pilot200 --matches 200` | parity 98.2% (pass); greedy clone 0.21 stars/match (fail, bar 3); exit 1 |
| `bc_1000.json` | `python3 -m tank.v8.bc --out /tmp/bc_1000 --matches 1000 --workers 3` | 1.24M samples; parity 98.2% (pass); held move / aim accuracy 0.754 / 0.856; greedy clone 0.19 stars/match, place 3.82 (fail, bar 3); exit 1 |
| `train_v812a_3round_cpu.txt` | `python3 -m tank.v8.train --full --rounds 3 --eval-every 0 --sample-every 0 --device cpu` | banner, round lines, `ppo-diag`, `v812a-counters`; round 3 seats v5 (`teacher_stars/match=19.000`) |

`tank/v8/exports/best.js` is the v8.11 TEST tip (`net_00` r77600, live 3.375), sha256 `56c787a5eb07…`. v7 is `tank/v8/frozen/v7.js`, sha256 `f3cc65aa0dbb…`. Gate seeds start at 61,000,000, clone rollouts at 63,000,000, and clone eval at 64,000,000.
