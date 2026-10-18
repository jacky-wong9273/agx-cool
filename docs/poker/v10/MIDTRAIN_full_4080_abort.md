# v10 `full_4080` — budget abort (mid-train)

Half-trained checkpoint, kept for a later TEST tip only. **Not a MAIN tip. Not a final v10 paradigm ship. Not exported in this commit.** MAIN stays v9. A higher-budget retrain is still the finished v10 train.

Raw push was `8016c46` (“aborted full training due to limited training budget, push to test tip”). This note is the why and the what. The JSON trace stays in `best3.json`.

## Why

The 4080 job was started at the full v10 budget and stopped when the training budget ran out. `latest.pt` stores `args.hands` **20,000,000** (10,000,000 seat-hands per learnable bot) and `st.hands` **11,985,000**. That is ~12M of 20M table-hands (59.925% of the requested budget), not a finished 20M run. `args.resume` is false: this file is the first process, stopped mid-run, not a resumed continuation.

The weights stay on the branch so a TEST tip can be cut later from the Expert pick below. They do not replace the live runscript. MAIN stays v9: `poker/runscript.js` on `main` (`47d5317`, “Land poker MAIN v9 runscript net1_h4330000”) has code_hash `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`. This commit does not edit `poker/runscript.js` or `tank/runscript.js`.

A TEST tip happens only after that pick is exported and an AD tip-artifact passes. This commit does not run `export_js.py`, does not submit to agx.cool, and does not move MAIN or TEST.

## What

The out directory this job actually wrote is `poker/v10/runs/full_4080/`. `latest.pt` `args.out` is `runs/full_4080`. The planned names were `runs/full_4080_v10_10m_cuts` (the README command) and `runs/full_4080_v10_10m` (the Slurm default). Those names were not this job. The committed path stays `full_4080`.

Checkpoint fields (from `poker/v10/runs/full_4080/latest.pt`, not from a renamed copy):

| Field | Value |
| --- | --- |
| arch / version | `poker-v10` / `v10` |
| device | `cuda` |
| feat_bump | 0 |
| seed | 20261018 |
| args.hands | 20,000,000 |
| st.hands | 11,985,000 |
| st.it | 1,498,125 (`1498125 × --tables 8 = 11985000`) |
| table_hands | 11,985,000 |
| pairs | 5,992,500 |
| seat_hands_per_bot | 5,992,500 |
| learnable_seat_hands | 35,955,000 |
| frozen_seat_hands | 35,955,000 |

Cuts defaults are the ones in the checkpoint: `reward_cap_bb` 80, `spr_jam_cap_bb` 40, `heat_fold_bias` 0.15, escalators on, `size_aux_coef` 0.03, `feat_bump` 0. `frozen_paths` names the v8 continuous file `net1_h1440000_mbb+40.pt` and the discrete file `net4_h14000_mbb+232.pt`.

`poker/v10/runs/full_4080/best3.json` records the same counters (`table_hands` 11985000, `seat_hands_per_bot` 5992500) and is the trace. It stays in the run directory. It is not copied into `docs/poker/traces/`.

### Expert pick

The source for a later TEST tip is:

`poker/v10/runs/full_4080/latest.pt`

That file is the resume state at the abort (six nets, optimizers, PFSP, rng) at **11,985,000** table-hands. It is the pick. The early `league_best` snaps are not the pick.

`league_best` in `best3.json` is the top three greedy fixed-deal self-play scores among eligible snapshots. Those hands are about 125k–145k, early next to an 11.985M abort:

| score | net | hands | path |
| --- | --- | --- | --- |
| 5.2 | 0 | 125,000 | `runs/full_4080/snapshots/net0_h125000_mbb+5.pt` |
| 5.2 | 2 | 145,000 | `runs/full_4080/snapshots/net2_h145000_mbb+5.pt` |
| 5.075 | 4 | 130,000 | `runs/full_4080/snapshots/net4_h130000_mbb+5.pt` |

Per-net best3 leaders in the same file (greedy self-play mbb), also not the pick: net0 **5.2** at 125k, net1 **4.325** at 210k, net2 **5.2** at 145k, net3 **3.525** at 150k, net4 **5.075** at 130k, net5 **2.7** at 225k. Exact `vs` rows stay in the JSON.

Baselines at this eval (`best3.json` `baselines`: greedy mbb of the learnable seats against that opponent): v8 **−1.917**, H1-v7 **−1.333**, discrete v1 **−1.944**. Exact floats are in the JSON. These are an offline eval at the abort, not a leaderboard result, and not a reason to tip.

`flagged_spikes` are not picks and are not frozen opponents. Every row in this file is `early hands N < 50000` (N from 5,000 through 45,000, six nets). The gate is why they are listed: net5 at 5,000 hands scored **377.600**, net2 at 5,000 hands scored **−320.917**. The full array stays in `best3.json`.

Files kept under `poker/v10/runs/full_4080/`:

| Path | Role |
| --- | --- |
| `latest.pt` | Abort resume. Expert TEST-tip source. Not exported here. |
| `best3.json` | Trace: counters, per-net best3, `league_best`, baselines, `flagged_spikes`. |
| `gaussian_net0.pt` | Init weights for `--check`. Not a pick. |
| `snapshots/*.pt` | The 18 eligible greedy snapshots named in `best3.json`. |

`poker/v10/.gitignore` ignores `runs/**/eval.csv` only, so these files stay committed. `eval.csv` was not in the push.

Three tank logs that arrived in `8016c46` are removed from the tree: `tank/v8/exports/logs/train_20261017_105010Z.txt`, `train_20261017_163441Z.txt`, and `train_20261017_181034Z.txt`. No other `tank/` path was added by that commit. Tank training code is untouched.

## Status

- MAIN stays v9 (`c85b255a…`). This is not a MAIN tip.
- TEST tip only later, from `latest.pt`, after an export and an AD tip-artifact. This commit does not tip.
- Not a final v10 paradigm ship. The 20M train did not finish. Retrain later with a higher budget.
- `poker/runscript.js` and `tank/runscript.js` are unchanged by this commit.
