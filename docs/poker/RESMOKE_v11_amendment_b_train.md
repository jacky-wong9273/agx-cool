# Expert re-smoke — Amendment B §5b train code

**Verdict: PASS.** Train code at `01ba2985` matches INTENT Amendment B §5b HARD-BLOCK gates B1–B4, B7, and the B5 deferral. Unit suites below exited 0. One operational WARN. No GPU result.

This note is a train-code re-smoke. It does not tip, does not flip MAIN, does not start a 20M run, and does not resume a pilot checkpoint into training.

| Field | Value |
| --- | --- |
| When | 2026-11-04 13:06–13:07 HKT (05:06–05:07 UTC) |
| Landed SHA | `01ba29852c4004afc3785bb7d36aa1aa50de72ff` |
| Subject | `poker-v11 Amendment B: composite fold gate, esc5 in C, esc floor 0.20 (#116)` |
| Parent (pre-#116) | `2e03d5dbf68c1a7effa32df261ba6bef51f77074` — docs Amendment B §5b (#114) |
| Branch checked | `train/poker-v11` (remote tip matched this SHA at review time) |
| Diff | `git diff 2e03d5db 01ba2985 -- poker/v11` — 12 files, +446 / −57 |
| INTENT | `docs/poker/INTENT_v11.md` Amendment B §5b; DESIGN delta `docs/poker/DESIGN_v11.md` §8 |
| Tree | `poker/v11/` only. `poker/runscript.js` is not in this diff. |
| Runtime | Python 3.12.3, torch 2.15.0+cu132 on CPU, node v22.23.4. stderr empty on every suite. |

#116 did not edit the INTENT status banner. That banner still says hold code. `poker/v11/DESIGN.md` records Jacky GO 2026-11-04. The gates below were checked against the §5b table, not against the banner.

---

## What was checked

Pre-#116 (`2e03d5db`): composite was the mean of four panels, `esc5x5` was diagnostic, admission summed premium folds over every scored panel, escalator floor was 0.40, `--pfsp-power` was 1, `--pfsp-mbb-scale` was 10000, and the B5 flags were already off (`--reward-cap-bb` 0, `--spr-jam-cap-bb` 0, `--heat-fold-bias` 0, `--size-aux-coef` 0.03).

| Gate | §5b pass condition | Result | Where |
| --- | --- | --- | --- |
| B1 | 0 composite premium folds enters `best:` even if diagnostic folds are above 0. One composite-panel fold rejects. Tip fold check is the same composite count. | **PASS** | `panel_eval.split_fold_gates`, `pool_admits`, `tip_fold_hard_ok`. `train.py` sets `gate = gates["pool_admit"]` on confirm and on the screen. Screen passes an empty diagnostic list. |
| B2 | Plain mean of h1v7x5, v8x5, v10x5, mixed5, esc5x5. Leaving esc5 out is a different number. No war-weight argument. | **PASS** | `MAIN_PANELS` is those five. `DIAG_PANELS` is `discrete_v1x5`, `esc3x5`, `esc4x5`. `composite()` divides by `len(rows)` and has no weight parameter. `--panels` defaults to `MAIN_PANELS`. |
| B3 | Do not drop `v10x5` on n=4 Spearman 0.40. | **PASS** | `pilot_compare.drop_v10x5_decision` returns False for (4, 0.40) and for (40, 0.10). `v10x5` stays in `MAIN_PANELS`. |
| B4 | Floor 0.20, cap 1.50, power 1, scale 10000. Floor does not pin a raw weight already above 0.20. Scale 2500 is absent. Clamp is esc ids only. | **PASS** | `--escalator-floor` default 0.20, `--escalator-cap` 1.50, `--pfsp-power` 1, `--pfsp-mbb-scale` 10000. `test_escalator_pfsp_floor_and_cap`. `adjust_escalator_weights` copies every non-esc id through, so `v10_live` is outside the clamp. |
| B5 | Deferred. Do not flip spr-jam, size-aux, heat, or reward-cap. | **PASS** (nothing added) | Defaults unchanged from `2e03d5db`. `test_b5_deferred_rails_stay_off` rejects a `--soft-size` / `soft_size_rail` flag. No such flag is in `train.py`. |
| B6 | This land does not tip. Composite LCB is not a tip go. | **PASS** for the train land | `TIP_EXPORT = False`. `train.py` exits at startup if that flag is true. `tip_fold_hard_ok` is stored on the confirm row. `train.py` has no `tip.json` write. Admission does not test LCB90 > 0. |
| B7 | Refuse RESUME when saved `--hands` differs. Same `--hands` is allowed. A missing saved hands value does not trip the check. | **PASS** | `league.resume_hands_mismatch`, called from `train.py` before `load_state_dict`. See the process probe below. |
| R1–R3 | −0.02 / −0.20 / +0.01 | **PASS** | `test_rnn_fold.py`, `test_cuts.py` defaults. |
| Export standing unit | illegal 0, GRU+GELU, KiB/CPU gates on the unit export | **PASS** as a unit, not a tip of the three A2 nets | `test_rnn_fold.py` print below. `node test_mask.js`. |
| Re-rank hygiene | Dedupe `panel.csv` / `eval.csv` before a re-rank assert | **PASS** | `panel_eval.dedupe_appended_csv`. `test_amendment_b_split_gate_and_five_panel_mean` dedupes, then reads `*_pf`. The helper does not rewrite the files. `pilot_compare.load_arm` reads `best3.json` and the confirm npz, not those CSVs. |

`pilot_m7.sbatch` and `train.sbatch` / `slurm_train_body.sh` do not pass `--panels`, `--escalator-floor`, `--pfsp-power`, `--pfsp-mbb-scale`, `--reward-cap-bb`, `--spr-jam-cap-bb`, or `--heat-fold-bias`. A submit therefore takes the defaults above. A2 in the pilot sbatch is still `--tables 128 --accum 16 --adv-norm batch`.

`--init-from` is unchanged: weights only, fresh optimizers, and it refuses to combine with `--resume` on an existing `latest.pt`. The hands check does not apply to it. §5b allows `--init-from` of the 2M checkpoint only when Jacky names the file. This re-smoke did not pass `--init-from`.

---

## Logged panel arithmetic (CSV only)

Recomputed from `poker/v11/runs/pilot_m7_A2/panel.csv` after `dedupe_appended_csv`. This is the logged confirm columns. It is not a new deal replay and not a GPU smoke.

A2 `panel.csv`: 151 raw lines, 76 after dedupe. A2 `eval.csv`: 4002 raw lines, header repeated twice; 2001 lines and one header after dedupe. The files on disk were left as they are.

`split_fold_gates` on the deduped confirm rows:

| Confirm | Old `premium_folds` / `gate` | Composite folds | Diag folds | 4-panel LCB90 | 5-panel LCB90 | `pool_admit` |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| net2 @ 2,000,000 | 4 / 0 | 0 | 4 | +669.6275 | −18.1879 | True |
| net5 @ 2,000,000 | 4 / 0 | 0 | 4 | +620.8452 | −60.2132 | True |
| net1 @ 2,000,000 | 0 / 1 | 0 | 0 | +584.7365 | −84.4043 | True |
| net2 @ 1,250,560 | 0 / 1 | 0 | 0 | +565.2154 | −102.2812 | True |
| net5 @ 500,224 | 0 / 1 | 0 | 0 | +577.9781 | −110.9158 | True |

A1 `net5 @ 2,000,000`: `v10x5_pf` = 1, composite folds = 1, `pool_admit` False. That confirm stays out.

Split-gate top 3 by LCB is net2 @ 2M, net5 @ 2M, net1 @ 2M on both the four-panel mean and the five-panel mean. Best LCB moves +669.6275 → −18.1879. Those two 2M nets are not in `snapshots/` (`net2_h2000000*` and `net5_h2000000*` are absent). The test inserts the five-panel row into an empty league with `path` None and does not write a file.

The files that are in `snapshots/` are the old summed-gate saves:

- `net1_h2000000_lcb+585.pt` (logged 4-panel LCB +584.7365)
- `net5_h500224_lcb+578.pt` (+577.9781)
- `net2_h1250560_lcb+565.pt` (+565.2154)

Among those three, five-panel LCB order is net1 @ 2M, then net2 @ 1.25M (−102.2812), then net5 @ 500k (−110.9158). That is a swap of the second and third saved files relative to the filename order. It is a different trio from the split-gate top 3. §2 smoke stays on the three saved files.

Logged `esc5x5_d` on these five confirms is between −2684.7 and −2585.2, inside the INTENT span −2783..−2491. This re-smoke did not recompute that span from deals.

The on-disk `premium_folds` column of these pre-#116 rows is the old summed count. net2 @ 2M shows 4 there while the composite count is 0. A re-rank has to use `premium_folds_from_panel_csv_row` (`*_pf`), which is what the unit test does. The new writer stores the composite count in `premium_folds` and the diagnostic count in `diag_premium_folds`.

---

## Unit tests

From `poker/v11/`, 2026-11-04 13:06–13:07 HKT. Each command’s stderr was 0 bytes.

| Command | Exit | Stdout |
| --- | ---: | --- |
| `python3 test_v11.py` | 0 | `v11 ok` |
| `python3 test_cuts.py` | 0 | `cuts ok` |
| `python3 test_gae.py` | 0 | `gae ok` |
| `python3 test_league.py` | 0 | `mixed tables ok decisions=94 learn=56 frozen_pool=['h1v7', 'v8', 'discrete_v1']` then `league ok` |
| `python3 test_h1v7.py` | 0 | `node parity ok views=106` then `h1v7 ok` |
| `python3 test_rnn_fold.py` | 0 | see below |
| `node test_mask.js` | 0 | `mask ok: allin without canRaise, z=0 is 1x pot, passive consults legal` |

`test_rnn_fold.py` stdout, verbatim:

```
acceptance +EV adv(raise)=0.047500 adv(fold)=-0.020000
parity over 91 views: feature max-abs 2.29e-07, seq max-abs 2.29e-07, logit max-abs 7.52e-08, size max-abs 4.70e-07, hidden max-abs 1.23e-06, size-map mismatches 0, action mismatches 0, illegal actions 0, JS act mean 0.265 ms/call max 6.523 ms, source 1163 KiB (cap 4096 KiB, mean budget 20.0 ms, worst budget 50.0 ms)
AGX export 1162.9 KiB / 4096 KiB, act mean 0.265 ms worst 6.523 ms, H=128 gelu_err=5.47e-07 h_err=1.48e-06
rnn fold ok
```

That export measurement is the standing GRU unit (`H=128`, GELU, illegal 0, under 4096 KiB and the 20 / 50 ms act gates) on this CPU. It is not an export of the three A2 snapshots.

`test_v11.py` is the suite that locks B1 (A2 net2 @ 2M enters, A1 net5 @ 2M rejects), B2 (five-panel mean, including the logged +669.6 → −18.2 check within 0.15), B3, B6 (`TIP_EXPORT` false), B7, and the dedupe. `test_cuts.py` locks B4 and B5.

---

## B7 process probe

Copied `poker/v11/runs/pilot_m7_A2/latest.pt` to `/tmp/b7probe/latest.pt`. Did not point `--out` at the pilot directory. The three pilot checkpoints each store `args.hands` 2000000 (`A0`, `A1`, `A2`).

```
python3 train.py --hands 20000000 --resume --out /tmp/b7probe --device cpu --seats 6 --no-v8 --no-discrete
```

Exit 1. Stdout:

```
======== VERSION poker-v11 ========
frozen MAIN v10 (pinned) <- /agent/repos/agx-cool/poker/v11/frozen/v10_live_net3_h505000.pt
refusing to resume /tmp/b7probe/latest.pt: checkpoint --hands 2000000 != this process --hands 20000000. Do not RESUME a pilot 2M latest.pt into 20M. A longer run is a fresh --out.
```

`--no-v8` and `--no-discrete` only skipped two frozen loads on the way to the check. The refusal is `resume_hands_mismatch`. The process did not enter the training loop. Same `--hands` was not launched: `resume_hands_mismatch(20_000_000, 20_000_000)` is None in `test_b7_resume_does_not_extend_pilot_budget`.

### WARN

A finished pilot directory with `RESUME=1` and the same `HANDS=2000000` is not refused. The check treats equal `--hands` as a queue kill of that job. After the loop, `train.py` always calls `panel_eval(final=True)`. On a checkpoint that already sits at 2,000,000 hands the loop body does not run, and that final panel still runs, under the new five-panel default, appending onto the existing CSV and able to rewrite `best:`. This re-smoke did not launch that resume. Do not point `RESUME=1` at `runs/pilot_m7_A2` (or A0/A1). A longer run is a fresh `--out`.

---

## RTX 4080 smoke for INTENT §2

No exact CLI for platform (d) + war counters on the three A2 snapshots exists in this repo.

Searched `train/poker-v11` (`docs/poker`, `poker/v11` Python, sbatch, and JS) and `origin/main` (`*.py`, `*.js`, `*.sh`, `docs/poker`). No script takes these `.pt` files and reports platform (d) mbb plus war counters. `huge10` / `war2` appear in soft-watch markdown, not in a scorer. Seed **9102** is named in INTENT B6. The only in-repo use of 9102 as a match seed is `origin/main:poker/v10/train.py`, the in-loop `greedy_baseline("h1v7", a.baseline_hands, 9102)` with `--baseline-hands` default 60. v11 removed that path (`test_v11.py` asserts `greedy_baseline` is gone). That call is not a smoke of these snapshots. The ≥4 further seeds are described as seeds Expert freezes. They are not listed in INTENT, DESIGN, DIG, REVIEW, or any script, so this note does not number them. `91020001` in `test_v11.py` is the offline 5×H1-v7 review reproduction (3,000 deals), a different measurement.

Smoke these three files only. They are present under `poker/v11/runs/pilot_m7_A2/snapshots/` at this SHA:

1. `poker/v11/runs/pilot_m7_A2/snapshots/net1_h2000000_lcb+585.pt`
2. `poker/v11/runs/pilot_m7_A2/snapshots/net5_h500224_lcb+578.pt`
3. `poker/v11/runs/pilot_m7_A2/snapshots/net2_h1250560_lcb+565.pt`

`export_net0.pt` exists under each pilot arm and is outside this list. Split-gate net2 @ 2M and net5 @ 2M were never written to `snapshots/`. No (d) mbb and no war counter was measured here.
