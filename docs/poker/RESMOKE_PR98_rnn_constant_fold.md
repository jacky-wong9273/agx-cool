# Expert re-smoke — PR #98 poker-v10 RNN + constant fold

**Verdict: PASS** — Jacky may train after PA land on `train/poker-v10`.

| Field | Value |
| --- | --- |
| When | 2026-10-21 ~16:12 HKT (Asia/Hong_Kong) |
| PR | https://github.com/jacky-wong9273/agx-cool/pull/98 |
| PR head | `ac2814593ca041acbe3010ad9887434bee87cd31` (verified; sole commit) |
| Commit parent | `5cc38749828abb2037c399c4ff64e36cb2b260e9` (PR #91 land / INTENT base) |
| PR base ref | `train/poker-v10` |
| Tip / MAIN | **No tip.** MAIN v9 held. `poker/runscript.js` untouched. AD never tips. |
| AD claim | HARD-BLOCK PASS (re-verified below) |

Locked INTENT: `/workspace/learn_draft/INTENT_v10_rnn_constant_fold.md`  
Local smoke tree: `/workspace/pr98_rnn_fold/poker/v10` (MCP raw @ `ac281459`, overlaid on PR #91 land unchanged deps).

---

## Tests run

From `/workspace/pr98_rnn_fold/poker/v10` with `/workspace/pv/bin/python` (torch 2.14.1+cpu) + `node` v20.19.2:

| Suite | Result |
| --- | --- |
| `python test_rnn_fold.py` | **EXIT 0** — `rnn fold ok` |
| `python test_cuts.py` | **EXIT 0** — `cuts ok` |
| `python test_gae.py` | **EXIT 0** — `gae ok` |
| `python test_h1v7.py` | **EXIT 0** — `h1v7 ok` (node parity skipped: H1-v7 blob not in sparse tree) |
| `python test_league.py` | **EXIT 0** — `league ok` (frozen pool h1v7; v8 ckpt absent → skipped load) |
| `node test_mask.js` | **EXIT 0** — `mask ok` |

`test_rnn_fold.py` acceptance print:

```
acceptance +EV adv(raise)=0.047500 adv(fold)=-0.020000
AGX export 1162.8 KiB / 4096 KiB, act mean 0.304 ms worst 7.147 ms, H=128 gelu_err=5.47e-07 h_err=1.48e-06
```

`cont_export.check` (n=40 → 91 views) also reported: feature 2.29e-7, seq 2.29e-7, logit 7.52e-08, size 4.70e-07, hidden 1.23e-06, 0 illegal / 0 action mismatches.

---

## INTENT §1 Architecture — **PASS**

| Term | Locked | Result | Evidence |
| --- | --- | --- | --- |
| A1 GRU | single-layer GRU | PASS | `model.py` `nn.GRU(..., num_layers=1)`; `test_one_gru_and_gelu` |
| A2 feat | 120-d, feat-bump 0 | PASS | `train.py --feat-bump` default 0 / refuse ≠0; `feat_dim()==120` |
| A3 H=128 | reset h each hand | PASS | `HIDDEN=128`; `test_hand_hidden_resets_between_hands` |
| A4 GELU | Linear(H→H)→GELU→heads; no ReLU trunk | PASS | `PokerNet.gelu`; no `nn.ReLU` in learnable trunk; ReLU only on frozen `ContinuousMLP` |
| A5 tip recompute | rebuild seq from history, h=0 | PASS | `sequence.py` + JS `decisionSeq_` / `forwardSeq_` in `cont_export.py`; platform does not store h |
| A6 ckpt migrate | MLP `.pt` refuse | PASS | `test_resume_refuses_mlp_checkpoint`; README migrate note |
| Params | — | 113,415 | matches AD / `trunk_param_count(120,128)` |

---

## INTENT §2 Rewards / safety — **PASS**

| ID | Locked | Result | Evidence |
| --- | --- | --- | --- |
| R1 | fold_penalty **−0.02** | PASS | `reward_xform.FOLD_PENALTY`; `test_ordinary_fold_is_r1_only` |
| R2 | free_check_fold **−0.20** (\|R2\|=10×\|R1\|); not stacked with R1 | PASS | `FREE_CHECK_FOLD_PENALTY`; `test_free_check_fold_is_r2_and_larger` |
| R3 | check_bonus **+0.01** (\|R3\|=0.5×\|R1\|); call does not get it | PASS | `CHECK_BONUS`; `test_check_beats_fold_on_the_same_spot` |
| R4 | raw chip Δ via GAE | PASS | last-step `train_delta/reward_scale`; `test_gae_does_not_dump_the_hand_on_t0` |
| R5 | clamp **OFF** (`reward-cap-bb` / `spr-jam-cap-bb` default 0) | PASS | `train.py` argparse defaults 0.0 |
| R6 | heat **OFF** default | PASS | `--heat-fold-bias` default 0.0; `heat_applied(0)` False; loss gated `if heat_applied(heat_b)` |
| R7 | `fold_dist_abort` keep 5M / 0.85 / K=3 | PASS | `schedule.py` constants; `test_fold_dist_abort_and_heat_default_off` + `test_cuts.py` |
| R8 | `roll_mbb` always raw | PASS | `test_roll_mbb_stays_raw` |
| Explore floors | ent1=0.008, eps1=0.05, temp1=1.0 | PASS | `schedule.ENT1/EPS1/TEMP1` |
| Acceptance (1)(2) | +EV raise > fold; check > free-check fold | PASS | printed `0.047500 > −0.020000`; suite asserts |

---

## Jacky HARD — production tip budget — **PASS** (blocking)

Only written source cap in tree: **4096 KiB** (`cont_export.AGX_SOURCE_CAP_KIB`). Act gates: mean **20 ms**, worst **50 ms**.

| Proof | Measured (this re-smoke) | Gate | Fit |
| --- | --- | --- | --- |
| Committed `export/smoke_gaussian_net0.js` | **1163.3 KiB** (1,191,255 B) | 4096 KiB | **PASS** |
| `test_rnn_fold` fresh export + `cont_export.check` | **1162.8 KiB**; mean **0.304 ms**; worst **7.147 ms** | 4096 / 20 / 50 | **PASS** |
| AD PR body (`--check` 718 views) | 1163 KiB; mean 0.159 ms; worst 6.677 ms | same | consistent (box CPU variance on mean/worst) |

H=128 **not** reduced. Production budget fit is **not** a FAIL.

---

## Residual WARNs (non-blocking)

1. **Check-back / R3 stack.** Narrow `--checkback-bonus` (default 0.02, annealed via `aux_coef`) and `--calldown-bonus` still add into `step["bonus"]`, which `learnable_returns` sums **on top of** R3 `shape_step_reward` for a check (`tables.py` rewards = bonus + R1–R3). Unchanged from prior tree; PR residual risk. Watch `checkback_rate` on the 20M run — not a HARD-BLOCK fail.
2. **Heat opt-in.** Default path is off. If `--heat-fold-bias > 0`, anneal toward `--heat-fold-bias-end` (default HEAT1=0.03) still applies. Do not turn heat back on as primary anti-war without Expert ACK.
3. Worst-case act (~7 ms) is the slowest multi-decision recompute in the fixture, not the steady mean (~0.3 ms). Still ≪ 50 ms.
4. MLP `latest.pt` will not `--resume`. Fresh `--out` required.

---

## Blockers

**None.** INTENT locked knobs match tree; HARD-BLOCK suites EXIT 0; AGX prod size/CPU fit measured.

No tip performed. MAIN v9 held. Box has no push.

---

## Train command (Jacky 4080) — after PA land

On landed branch **`train/poker-v10`** (PR #98 merged), from `poker/v10/`:

```bash
python train.py --hands 20000000 --seats 6 --device cuda --out runs/full_4080_v10_rnn_fold
```

*No tip from this re-smoke. MAIN v9 held.*
