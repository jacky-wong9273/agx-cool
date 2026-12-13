# Tank v13 Official-Trace Diagnosis and Simulator Continuation Setup

- **Date:** 2026-12-13 HKT (`Asia/Hong_Kong`)
- **Branch:** `agy/tank-v13-trace-continuation` (from `59ab3cb06313d665803afdaaef22f394111e248a`)
- **Scope:** AGX Cool Multiplayer Tank Battle (`tank-3-melee` / `rsi-tank-3.1`), Plan 1 implementation only.
- **Diagnosis outputs (saved under `docs/tank/`):**
  - Machine-readable summary: `docs/tank/V13_TRACE_DIAGNOSIS.json`
  - Markdown diagnosis report: `docs/tank/V13_TRACE_DIAGNOSIS.md`
- **Continuation config:** `tank/v10/config.continue_v13.json`

---

## 1. Paradigm & Guardrail Summary (Plan 1)

Live official MAIN version 13 (`code_hash = 3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`) plays `--loadout boost --mode argmax` with actor weights `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a`. Because every logged action in `--mode argmax` is already the live actor's own deterministic top choice (`agree_all = 0.9999955` across `222,461` audited v13 rows in `evidence/runs/finetune_official_2026-12-04_audit/finetune.json`, and `1.0` in CPU verification), argmax official traces carry zero counterfactual probability mass on alternative actions and cannot identify a policy-gradient or behavior-cloning update (`docs/tank/V10_FINETUNE_PARADIGM.md`, `evidence/FINETUNE_TRACE_AUDIT.md`).

Accordingly, Plan 1 keeps three roles strictly separated:
1. **Official v13 argmax traces stay on argmax and serve as a deterministic diagnosis**, never as actor training labels. The `verdict: "unidentified"` guard in `tank/v10/finetune.py` (`identification()`) remains intact and verified.
2. **Learning happens in `tank/sim` league continuation**, starting from **MAIN v13 actor weights `582b829e…`** (not from MAIN v12 `a9759ab1…` and **not** from MAIN v14 `continue_boost1` `ef6bef78…`), with **critic weights initialized from the Stage-2 league checkpoint `evidence/runs/main1/ckpt.pt`** (`10b973fe…`), because the v13 fine-tune saved actor weights only (`weights/latest.bin`) and has no `ckpt.pt`.
3. **Evaluation and safety bars stay unchanged:** `0 < lr < 3e-4`, seat bars `5.0s / 50.0ms / 1.0s`, pre-registered dev `play_check` against the v13 start (`boost:argmax`), and the 1,200-seed validation tip bar anchored against `a9759ab1…` (`ub < 0`, clean).

---

## 2. What Was Implemented

1. **Streaming Deterministic v13 Trace Diagnosis (`tank/v10/diagnose.py`):**
   - Streams official trace directories one match at a time (`O(1)` per-match memory footprint across `1.19M` decision rows) using `official.manifest_ids`, `official.training_paths` (skipping `excluded/` subdirectories), `official.admission(..., V13_CODE_HASH, "boost")`, and cross-window `job_id` deduplication.
   - Verifies byte-for-byte binary provenance: `evidence/runs/finetune_official_2026-12-01_adv/weights/latest.bin` hashes to `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a` and rebuilds the exact `487,860`-byte live export `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`.
   - Writes `docs/tank/V13_TRACE_DIAGNOSIS.json` and `docs/tank/V13_TRACE_DIAGNOSIS.md`.

2. **Cross-Actor Critic Loader Provenance & Checksum Support (`tank/v10/guard.py`, `tank/v10/train.py`):**
   - Inspected `init_from.critic.actor_sha256` in `guard.check_continuation` and `Trainer.start_from`:
     - `Trainer.start_from` reconstructs the actor saved inside `init_from.critic.checkpoint` (`ck["actor"]`) and requires `blob_sha(saved) == init_from.critic.actor_sha256`. It does **not** require `actor_sha256 == init_from.weights_sha256`, so no hash is faked: `init_from.weights_sha256` is v13 (`582b829e…`) while `init_from.critic.actor_sha256` is the true league actor saved in `main1/ckpt.pt` (`a9759ab1…`).
     - Added optional `init_from.critic.checkpoint_sha256` validation in `guard.check_continuation` and `guard.check_start` so the checkpoint file hash (`10b973fe78b12eed88dc726df4c130018dcf9d1fd61cd1754efb3339723a9e0c`) is verified before `torch.load` writes or touches any run state.
     - Updated `Trainer.start_from` so `run.json["initialization"]["critic"]` explicitly records `"actor_matches_start": false` and a provenance `"note"` stating that the critic weights were trained with actor `a9759ab1…`, not starting actor `582b829e…`, and are adapted during `critic_warmup_iterations` (`40` critic-only PPO iterations) before actor updates begin.

3. **v13 Continuation Config (`tank/v10/config.continue_v13.json`):**
   - Starts actor from v13 `evidence/runs/finetune_official_2026-12-01_adv/weights/latest.bin` (`582b829e…`, `trained_decisions = 2,000,194,298`) and critic from `evidence/runs/main1/ckpt.pt` (`10b973fe…`, `actor_sha256 = a9759ab1…`).
   - Preserves the funded 4,000-iteration budget (`40` critic-only warmup iterations, `20` linear actor-LR warmup iterations, `undo_kl_breach: true`, all LRs strictly inside `0 < lr < 3e-4`) and assigns strictly disjoint dev `play_check` seeds (`head_to_head` `2000–2999`, `calibration` `pool` `3000–3399`, `strong_anchors` `strong_pool` `3400–3799`).
   - Applies only curriculum adjustments backed directly by measured v13 official-trace findings (Section 4 below).

4. **Targeted CPU Tests (`tank/v10/tests/test_v13_continuation.py`):**
   - Verifies v13-only match admission, cross-window `job_id` deduplication, `excluded/v12/` filtering (including all `171` v13 matches and `117` skipped v12 files in `2026-12-03_08hkt`), and deterministic JSON/Markdown diagnosis output.
   - Verifies `config.continue_v13.json` passes `guard.check_config`, `guard.check_start`, and `status.inspect`, names v13 (`582b829e…`) and `main1/ckpt.pt` (`10b973fe…` / `a9759ab1…`), uses disjoint dev seeds, refuses a faked `actor_sha256 = 582b829e…` or bad `checkpoint_sha256`, and loads v13 actor + `main1` critic weights cleanly on CPU with cross-actor provenance recorded.
   - Verifies end-to-end on real v13 trace files + real v13 weights that `finetune.run` still stops with `verdict: "unidentified"`, `finetune_rows: 0`, and writes no updated weights.

---

## 3. Official MAIN v13 Trace Diagnosis Results (`2026-12-03_08hkt` – `2026-12-13_08hkt`)

Full tables and machine-readable fields are in `docs/tank/V13_TRACE_DIAGNOSIS.md` and `docs/tank/V13_TRACE_DIAGNOSIS.json`.

### 3.1 Corpus Scope and Per-Window Standing
- **Windows:** 9 official daily windows exist in `2026-12-03_08hkt` through `2026-12-13_08hkt` (`12-03`, `12-04`, `12-07`, `12-08`, `12-09`, `12-10`, `12-11`, `12-12`, `12-13`). In `2026-12-03_08hkt`, the `117` pre-cutover v12 matches under `excluded/v12/` are skipped and only the `171` post-cutover MAIN v13 matches (`83,145` rows) are admitted; each of the other 8 windows admits `288` MAIN v13 matches (`0` duplicates, `0` rejects).
- **Pooled totals:** **`2,475` unique v13 matches**, **`1,192,557` decision rows** (`481.84` decisions/match).
- **Live place distribution:** `1st = 550 (22.22%)`, `2nd = 715 (28.89%)`, `3rd = 607 (24.53%)`, `4th = 603 (24.36%)`; **mean place `2.5103 ± 0.0219`** (`sd = 1.0872`).
- **Match termination:** `1,840` `time_limit` (`74.34%`, tick `1200`) and `635` `last_standing` (`25.66%`).

### 3.2 Where Places Are Lost
1. **Unambiguous Pre-End Life-Runout Eliminations (`743 / 2,475 = 30.02%` of matches; `70.32%` of all 4th places):**
   - Because a living v10 seat sends single-tick packets and is called every `DECISION_GAP = 2` ticks, `last_lives == 1` with `outcome.steps - last_decision_tick > 2` marks exact pre-end 3rd-death elimination:
     - Eliminated `> 40` ticks before match end: **`666` matches (`26.91%`)**, mean place **`3.4775 ± 0.0280`**, places `9 / 63 / 195 / 399` (`66.17%` of all 4th places).
     - Eliminated `3..40` ticks before match end: **`77` matches (`3.11%`)**, mean place **`2.9610 ± 0.1037`**, places `5 / 18 / 29 / 25` (`4.15%` of all 4th places).
     - Combined pre-end eliminations: **`743` matches (`30.02%`)**, mean place **`3.4240 ± 0.0278`**, places `14 / 81 / 224 / 424` (**`424 / 603 = 70.32%` of all 4th places** and **`224 / 607 = 36.90%` of all 3rd places**).
     - Final-tick `last_standing` 1-life showdowns (`last_lives == 1, gap <= 2`): **`246` matches (`9.94%`)**, mean place `2.1951 ± 0.0600` (`64 / 95 / 62 / 25`).
     - Confirmed survivors (`time_limit` alive/respawning or `last_standing` `last_lives >= 2`): **`1,486` matches (`60.04%`)**, mean place **`2.1057 ± 0.0251`** (`472 / 539 / 321 / 154`).
     - *(Under the 3 Dec review heuristic `not winner of last_standing, or (time_limit and last_lives<=1 and gap>40)`, `911 / 2,475 = 36.81%` matches trigger, reproducing `{1: 0, 2: 13, 3: 20, 4: 29}` on `2026-12-03_08hkt`.)*

2. **Early Life-Loss Cascade, Elimination Order, and Point-Lead Throws:**
   - **First-half life-runout (`last_decision_tick <= 600`):** **`54` matches (`2.18%`)**, mean place **`3.9259`** (`50 / 54 = 92.59%` 4th place, `4` 3rd place, `0` top-2; e.g., `2026-12-04_08hkt` job `8aba6756-70e9-4d57-b8c1-62452aa8dd70` at line `168` tick `413`, and `7087dd98-3155-441f-9f76-83fddd149637` at line `181` tick `447`).
   - **Third-quarter life-runout (`601..900`):** **`319` matches (`12.89%`)**, mean place **`3.5768`** (`212` 4th places).
   - **First tank eliminated at the table (`3` rivals still alive at our final decision):** **`414` matches**, mean place **`3.7246`**, producing **`323 / 603` (`53.57%`)** of all 4th-place finishes across the entire 9-day corpus.
   - **Early non-terminal deaths:** Losing Life 1 by tick `300` occurs in **`790 / 2,475` (`31.92%`)** matches and worsens mean place by **`+0.4813`** (`2.8380` vs `2.3567`, 4th-place rate `36.71%` vs `18.58%`). Losing Life 2 by tick `600` occurs in **`548 / 2,475` (`22.14%`)** matches and worsens mean place by **`+0.7907`** (`3.1259` vs `2.3352`, 4th-place rate `48.54%`).
   - **Lead throws:** v13 reached a `>= 6`-point lead over all three rivals in `545` matches (`>= 4`-pt lead in `809`), yet finished 3rd/4th in `44` (`126` for `>= 4` pts), with `27 / 44` (`71 / 126`) caused by pre-end life-runout elimination (e.g., `2026-12-03_08hkt` job `3b0cfd76-42e6-445d-a722-38bc866526cc`, `+9`-pt lead `15` vs `[6,6,4]` at line `75` tick `166`, eliminated after tick `923` for 4th).

3. **Live All-Boost Field Mismatch (`93.21%` boost rivals), 1-HP Attrition, Self-Hits, and Survivor Point Deficits:**
   - **Live loadout composition:** Across `7,424 / 7,425` observed rival seat-instances (`131` distinct opponents), **`6,920` (`93.21%`)** activate `boost` and only **`294` (`3.96%`)** activate `shield`. **`2,014 / 2,475` (`81.37%`)** live matches seat **3 boost rivals (4-boost melee)**, where v13 places **`2.5328`** (`30.59%` pre-end elimination) compared to **`2.2907`** (`23.64%` elimination) when `>= 1` `shield` rival is present (`258` matches, `10.42%`).
   - **1-HP attrition & multi-rival crossfire:** Across `4,946` analyzed deaths (`4,203` logged non-terminal + `743` pre-end terminal), **`4,650` (`94.02%`)** occur from `hp == 1`, **`1,999` (`40.42%`)** occur with `2+` visible rivals (`496 = 10.03%` from `0` visible rivals / unseen trajectory), and `253 / 2,559` (`9.89%`) occur within `<= 100` ticks of respawning.
   - **Self-inflicted ricochet & bomb damage:** v13 takes **`1,064` self-hits** (`1,014` own ricocheted-shell hits + `50` own-bomb hits) across **`828 / 2,475` (`33.45%`)** matches (`mean_place = 2.5592` vs `2.4857`), including **`180` confirmed non-terminal self-kills** (`['died', -1]`) across `177` matches (e.g., `2026-12-03_08hkt` jobs `0ea1ea80-c57b-4c13-97a3-c08207cd29eb` line `231`, `2b16f4cd-01a6-4b23-9d24-d85cbb9eee84` line `134`, `40a75a2a-8dfc-4949-a0c3-101400046a7d` line `333`).
   - **Survivor point-race deficits:** Among `1,486` confirmed survivors, **`1,014` (`68.24%`)** finish 2nd–4th due to lower kills and stars (`1st`: `27.99` pts = `2.85` kills + `7.97` stars; `4th`: `12.14` pts = `0.89` kills + `3.45` stars; e.g., `2026-12-03_08hkt` job `1565bcc8-dbe9-45b0-81af-4e645ab6c484`, 4th at tick `1200` with `8` pts vs `29`). Even in the `124` `last_standing` matches where v13 was unambiguously sole survivor (`last_lives >= 2`), **`37` (`29.84%`)** lost 1st place on points to an eliminated rival (e.g., `2026-12-04_08hkt` job `710ee903-b012-4bb5-9567-be5ae5a397cd`, sole survivor at tick `1006` with `2` lives / `10` pts, placed 4th behind `27 / 18 / 14`).

---

## 4. Continuation Start and Diagnosis-Backed Curriculum (`tank/v10/config.continue_v13.json`)

### 4.1 Actor and Critic Sources
- **Starting actor (`init_from.weights`):** `evidence/runs/finetune_official_2026-12-01_adv/weights/latest.bin`
  - `weights_sha256`: `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a` (MAIN v13, `trained_decisions = 2,000,194,298`).
  - Copied to `weights/frozen.bin` (`boost:argmax`) for `frozen` tables and used as the `start` reference arm of the dev `play_check`.
- **Starting critic (`init_from.critic`):** `evidence/runs/main1/ckpt.pt`
  - `checkpoint_sha256`: `10b973fe78b12eed88dc726df4c130018dcf9d1fd61cd1754efb3339723a9e0c`
  - `actor_sha256`: `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4` (Stage-2 league actor at iteration `7340`, **not** v13).
  - Warmed up for `critic_warmup_iterations = 40` (`train_actor = False`) before `actor_warmup_iterations = 20` and `3,960` total actor updates (`undo_kl_breach: true`, `lr_actor = 1e-4`, `lr_critic = 2.5e-4`, `lr_min = 1e-5`, `lr_max = 2.5e-4`, all `< 3e-4`).

### 4.2 Every Curriculum Change vs. `config.continue_boost.json` Mapped to Measured Evidence

| Config Key | `config.continue_boost.json` | `config.continue_v13.json` | Measured v13 Diagnosis Justification |
|---|---|---|---|
| `learner_loadouts` | `{"boost": 1.0}` | `{"boost": 1.0}` (unchanged) | Live export ships `boost` exclusively. |
| `past_loadouts` | `boost 0.60`, `0.10` each other skill | `boost 0.88, shield 0.06, pierce 0.02, cloak 0.02, repair 0.02` | `93.21%` (`6,920/7,424`) of live rival seats run `boost` and `3.96%` (`294/7,424`) run `shield`; keeps `>= 2%` floor on every non-boost skill to prevent counter-skill forgetting. |
| `league` table shares (`self / frozen / past / anchors / farm`) | `0.30 / 0.20 / 0.25 / 0.20 / 0.05` (`~57.2%` 4-boost tables) | `0.35 / 0.25 / 0.25 / 0.12 / 0.03` (`~78.4%` 4-boost tables) | `81.37%` (`2,014/2,475`) of live matches are 4-boost tables where v13 loses places (`2.5328` mean place, `30.59%` pre-end elimination vs `2.2907` against shield tables), `70.32%` of 4th places are pre-end life run-outs, and `68.24%` of survivors lose point races to peer boost racers. Retaining `15%` scripted tables guards `calibration` and `strong_anchors`. |
| `anchor_weights` (`hunter / rusher / sniper`) | `1.5 / 1.5 / 1.5` (with `sc45: 3.0, sc51: 3.0, sc35: 2.0, sc1: 2.0, …`) | `3.0 / 2.5 / 2.0` (championship `sc45/sc51/sc35/sc1` weights kept) | All `sc*`/`v*`/`controller` anchors play `shield`; upweighting `hunter` (`boost`), `rusher` (`boost`), and `sniper` (`pierce` 2-damage shots, matching the `447` 2-damage rival hits in traces) raises fast boost/2-damage survival pressure inside scripted tables from `27.3%` to `38.5%`. |
| `play_check` dev seeds | `5000–5999` / `6000–6399` / `6400–6799` | `2000–2999` / `3000–3399` / `3400–3799` | Strictly disjoint dev seed ranges across all continuation and fine-tune configs. |

*(Note for GPU farm submission: in this repository snapshot the artifacts reside under `evidence/runs/…`; on `$HOME/tank` where `evidence/runs/…` is checked out or staged at those relative paths, `CONFIG=tank/v10/config.continue_v13.json CONT=runs/continue_v13_1 sbatch tank/v10/continue.sbatch` runs unmodified while keeping `REF=runs/main1/weights/latest.bin` `a9759ab1…` as the 1,200-seed validation tip bar.)*

---

## 5. What Was NOT Run

- **No GPU training job or `sbatch` submission** was started; `config.continue_v13.json` was validated on CPU only and has not been trained.
- **No actor gradient update on argmax official traces** was performed, and the `verdict: "unidentified"` guard in `tank/v10/finetune.py` was not loosened or removed.
- **Version 14 (`continue_boost1`, weights `ef6bef78…`) was not used** as the continuation start or trace base.
- **`runs/continue_2026-12-03` was not resumed, evaluated, or exported.**
- **`tank/v10/SPLIT_LOCK.json` and `tank/runscript.js` were not edited**, seat bars (`5.0s / 50.0ms / 1.0s`) and `0 < lr < 3e-4` were not loosened, no symlinks were added, and nothing was pushed, merged, opened as a PR, or tipped/submitted to `agx.cool`.
