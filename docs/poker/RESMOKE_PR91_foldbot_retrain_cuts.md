# Expert re-smoke — PR #91 foldbot retrain cuts (PA landed)

**Verdict: PASS** — Jacky may train after PA land (already on `train/poker-v10`).

| Field | Value |
| --- | --- |
| When | 2026-10-20 ~19:00 HKT (Asia/Hong_Kong) |
| PR | https://github.com/jacky-wong9273/agx-cool/pull/91 |
| PR head (pre-merge) | `54498a5a160ccac399502a7aa5c8bfb692f093ce` (verified) |
| **Live tip (PA land)** | **`train/poker-v10` @ `5cc38749828abb2037c399c4ff64e36cb2b260e9`** |
| Merge | squash/merge of #91 onto base `db781900e74d4eae986991349c074c9b1f921874` |
| Files in merge | only `poker/v10/{DESIGN.md,README.md,schedule.py,test_cuts.py,train.py}` |
| Tip / MAIN | **No tip.** MAIN v9 held. `poker/runscript.js` untouched. |
| Blob parity | Landed tip file blobs == PR head blobs (schedule `d64167420b56…`, train `0116366cdb77…`, test_cuts `0e974339f25b…`, DESIGN `4914104cc9b1…`, README `d9a0b21d174e…`) |

Locked INTENT: `/workspace/learn_draft/INTENT_v10_foldbot_retrain_cuts.md` (A/B/C).

Local checkout used for smoke: `/workspace/pr91_landed/poker/v10` (MCP raw reads @ `5cc38749`, git-blob SHA verified).

---

## Tests run

From `/workspace/pr91_landed/poker/v10` with `/workspace/pv/bin/python` (torch 2.14.1+cpu):

| Suite | Result |
| --- | --- |
| `python test_cuts.py` | **EXIT 0** — `cuts ok` (includes A/B/C unit scenarios + defaults/wiring + heat1=0 refused) |
| `python test_gae.py` | EXIT 0 — `gae ok` |
| `python test_h1v7.py` | EXIT 0 — `h1v7 ok` (node parity skipped: H1-v7 blob not in sparse tree) |
| `python test_league.py` | EXIT 1 — missing `export/smoke_gaussian_net0.js` only (pre-existing env asset; **not** a foldbot-cut blocker) |

Supplemental CPU check (schedule API only): four Term A scenarios + heat frac 0/1 + explore floors + ent-bonus OFF signature → `CPU_CHECK_ALL_PASS`.

---

## Term A — fold_dist_abort — **PASS**

**Locked:** hands≥5_000_000 AND rolling dist[f]≥0.85 for K=3 consecutive windows → `stop_reason=fold_dist_abort`, fail-closed, no tip from aborted live.

| Scenario | Result | Evidence |
| --- | --- | --- |
| Fire @ 6M, dist f=0.90 × K=3 | PASS | `test_cuts.py:417` `test_fold_dist_abort_fires_at_6m_for_k3`; `schedule.py:72-104` `observe_fold_window` |
| Under-5M (4M / 4_999_999) no abort | PASS | `test_cuts.py:456` `test_fold_dist_abort_does_not_fire_at_4m`; floor `schedule.py:17` `FOLD_DIST_MIN_HANDS = 5_000_000` |
| dist[f]=0.84 no abort | PASS | `test_cuts.py:464`; thresh `schedule.py:18` `FOLD_DIST_THRESH = 0.85` |
| Healthy opposite dist[f]=0.50 continue | PASS | `test_cuts.py:472` |

Fail-closed wiring (train loop):

- Constants / reason: `schedule.py:17-20` (`FOLD_DIST_K = 3`, `STOP_FOLD_DIST = "fold_dist_abort"`)
- Decision payload: exit_code=1, tippable=False, promote_latest=False, write_export=False — `schedule.py:92-103`
- Train observes rolling window then aborts before export: `train.py:728` `observe_fold_window` → `train.py:731` `_fail_closed_fold_abort` → export at `train.py:799` (`728 < 731 < 799`)
- Abort handler: `train.py:461-476` — `save_latest()`, `raise SystemExit(msg)`, **no** `export_net0` in handler
- Resume refuse: `train.py:341-345` + `schedule.py:113-119` `checkpoint_blocks_resume`
- `latest.pt` marked not tippable: `train.py:455-457` `payload["tippable"] = False` when `stop_reason` set
- DESIGN documents scenarios: `DESIGN.md:178-180`

---

## Term B — heat_fold_bias anneal — **PASS**

**Locked:** `heat_fold_bias = lin(heat0=0.15, heat1=0.03, frac)`; DESIGN must say heat **anneals** (not "does not anneal").

| Check | Result | Evidence |
| --- | --- | --- |
| HEAT0=0.15, HEAT1=0.03 | PASS | `schedule.py:14-15` |
| Own `lin` (not `aux_coef`) | PASS | `schedule.py:40-49`; unit opposite vs `aux_coef` in `test_cuts.py:480` |
| frac=0 → 0.15, frac=1 → 0.03, monotonic down | PASS | `test_cuts.py:480` `test_heat_fold_bias_anneals_to_residual` |
| heat1=0 refused when heat on | PASS | `train.py:175-178`; `test_cuts.py:585` `test_heat_end_zero_is_refused` |
| PPO uses annealed `heat_b` | PASS | `train.py:379` / `train.py:635` `heat_b = heat_fold_bias(...)`; loss `train.py` uses `heat_fold_loss(..., heat_b, ...)` not constant flag |
| DESIGN says anneals; "does not anneal" gone | PASS | `DESIGN.md:152` `lin(0.15, 0.03, frac)`; `DESIGN.md:168` "The heat bias anneals…"; grep `"does not anneal"` → **absent** |
| README operator table | PASS | `README.md:51` `0.15 → 0.03`; `README.md:59` |

Argparse: `--heat-fold-bias` default HEAT0, `--heat-fold-bias-end` default HEAT1 — `train.py:124-125`.

---

## Term C — explore floors + ent-bonus OFF — **PASS**

**Locked:** ent1=0.008, eps1=0.05, temp1=1.0; ent-bonus OFF.

| Check | Result | Evidence |
| --- | --- | --- |
| schedule constants | PASS | `schedule.py:8` ENT1=0.008; `:12` EPS1=0.05; `:10` TEMP1=1.0 |
| explore_schedule(frac=1) | PASS | `schedule.py:52-61`; `test_cuts.py:507` |
| argparse defaults | PASS | `train.py:115` `--ent1`→ENT1; `:119` `--eps1`→EPS1; `:117` `--temp1`→TEMP1 (AST/runtime: 0.008 / 0.05 / 1.0) |
| Opposite old 0.002/0.01 rejected by unit | PASS | `test_cuts.py:507` |
| ent-bonus OFF | PASS | `explore_schedule` args are only frac/ent/eps/temp clocks (`schedule.py:52-55` docstring: "Fold mass does not add an extra entropy bonus"); no fold-mass arg |
| DESIGN / README | PASS | `DESIGN.md:105` ends 0.008 / 0.05 / 1.0 + "Fold mass does not add a further entropy bonus"; `README.md:39` |

Wire into loop: `train.py:376` / `:633` `explore_schedule(...)`.

---

## Defaults summary (train.py)

| Flag | Default |
| --- | --- |
| `--ent0` / `--ent1` | 0.02 → **0.008** |
| `--eps0` / `--eps1` | 0.15 → **0.05** |
| `--temp0` / `--temp1` | 1.3 → **1.0** |
| `--heat-fold-bias` / `--heat-fold-bias-end` | **0.15 → 0.03** |

---

## Blockers

**None** for Terms A/B/C.

Notes (non-blocking):

- `test_league.py` needs a local `export/smoke_gaussian_net0.js` asset; unrelated to foldbot cuts.
- Box has no push; no tip performed; MAIN untouched.

---

## Train command (Jacky 4080)

On landed branch **`train/poker-v10`** @ `5cc38749` (or later tip of that branch), from `poker/v10/`:

```bash
python train.py --hands 20000000 --seats 6 --device cuda --out runs/full_4080_v10_foldfix_abc
```

(Defaults already carry A/B/C; no extra flags required.)
