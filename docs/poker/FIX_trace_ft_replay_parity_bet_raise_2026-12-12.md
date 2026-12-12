# Fix & verification: `trace_ft` replay parity on official platform legal vocabulary

Date: 2026-12-12 HKT. Branch: `agy/poker-trace-ft-parity-fix` (from PR #261 head `903f64a7`).
No training started, no tip, no merge, `poker/runscript.js` and tank code untouched.

## Verified root cause across all 985 official v12 jobs

Corpus inspected (read-only): `/workspace/poker-ft-prep/corpus_v12_through_2026-12-11_08hkt/` (`985` complete `job` / `training` / `replay` triples through `2026-12-11T08:00:00+08:00`, all live MAIN v12 `source_hash` `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`).

Comparing `traces.canonical(act.view)` against `traces.canonical(decision.observation)` across all `396,983` own decisions in the `985` jobs before the fix:

- **Non-`legal` / non-`canRaise` field differences:** `0` of `396,983`. Every other field — including `minRaiseTo`, `maxRaiseTo`, `toCall`, `pot`, `players`, `me`, `recent`, and `actions[].type` (`119,111` history `"bet"` entries across the corpus) — matched `100%`.
- **Disagreement 1 (`legal` only — `81,446` own decisions, present in `985/985` jobs):** On unopened postflop streets (`toCall == 0`, `curbet == 0`, `minRaiseTo < maxRaiseTo`), `poker.sim` set `legal = ['check', 'bet', 'allin']`, whereas the official export always sets `legal = ['check', 'raise', 'allin']` (`'bet'` never appears in official `legal`).
  - Citations:
    - `ffc8420d-941c-407e-bb8b-e6d738441b1f`: `training/ffc8420d-941c-407e-bb8b-e6d738441b1f_training.jsonl:15` vs `replay/ffc8420d-941c-407e-bb8b-e6d738441b1f_replay.json:$.streams.public_events[207]` (flop, `toCall = 0`, `minRaiseTo = 100`, `maxRaiseTo = 9784`; policy requested `{"type": "raise", "to": 524}`, replay logged `action = "bet", to = 524`).
    - `000d65c4-14a5-40ab-bd4b-da5b055ec4b6`: `training/000d65c4-14a5-40ab-bd4b-da5b055ec4b6_training.jsonl:4` vs `$.streams.public_events[24]` (flop, `toCall = 0`, `minRaiseTo = 100`, `maxRaiseTo = 9750`).
- **Disagreement 2 (`canRaise` and `legal` — `1,079` own decisions across `614/985` jobs):** On pure-shove spots (`minRaiseTo == maxRaiseTo` and `me.stack > toCall`, with raising open and at least one other seat `"in"`), `poker.sim` required `max_to >= full_min` and `min_to <= max_to - 1` and therefore set `canRaise = False` and omitted `'raise'` from `legal`, whereas the official platform sets `canRaise = True` and includes `'raise'` in `legal`:
  - `1,045` facing a bet with `maxRaiseTo < curbet + last_raise` (short shove above `curbet`): e.g. `ffc8420d-941c-407e-bb8b-e6d738441b1f` `training/..._training.jsonl:312` vs `$.streams.public_events[3101]` (turn, `toCall = 4608`, `minRaiseTo = maxRaiseTo = stack = 6335`) and `00340ba6-a214-43ff-81d6-69e039f616eb` `training/..._training.jsonl:211` vs `$.streams.public_events[2148]` (`toCall = 4942`, `minRaiseTo = maxRaiseTo = stack = 7710`).
  - `5` facing a bet with `maxRaiseTo == curbet + last_raise` (exact full min-raise shove): e.g. `0fb3ab5c-b0f0-4769-bc51-b83ffa8e8cf8` `training/..._training.jsonl:141` vs `$.streams.public_events[1442]` (`toCall = 3463`, `minRaiseTo = maxRaiseTo = stack = 6926`).
  - `28` unopened street (`toCall == 0`) with `stack < 100`: e.g. `022e602d-c26a-451c-88e3-f5cb7e0e9c78` `training/..._training.jsonl:243` vs `$.streams.public_events[2537]` (`toCall = 0`, `minRaiseTo = maxRaiseTo = stack = 1`).
  - `1` unopened street (`toCall == 0`) with `stack == 100`: `544b18c5-6794-4e83-abb3-f4bf88c9ba10` `training/..._training.jsonl:170` vs `$.streams.public_events[1527]` (`toCall = 0`, `minRaiseTo = maxRaiseTo = stack = 100`).
- **Already agreeing before the fix (`314,458` own decisions):** `309,756` normal facing-bet spots (`toCall > 0, minRaiseTo < maxRaiseTo`), `1,929` BB preflop option spots (`toCall == 0, curbet == 100, minRaiseTo < maxRaiseTo`, e.g. `000d65c4...:258`), and `2,773` cover-call spots (`me.stack == toCall`, `canRaise = False`, `legal = ['fold', 'call', 'allin']`, e.g. `000d65c4...:391`).

## Fix

- `poker/train/traces.py`: added `normalize_legal(view, *, raise_open=None)` and applied it to the rebuilt `Act.view` (and `Act.legal_types`) in `_replay_hand(..., raise_open=bool(table.raise_ok[chair]))`:
  - `canRaise` is `True` iff raising is open to the acting seat, at least one other seat is `"in"`, and `me.stack > toCall`.
  - `legal` is `(['fold', 'call'] if toCall > 0 else ['check']) + (['raise'] if canRaise else []) + (['allin'] if me.stack > 0 else [])`.
  - `pair_own_decisions` strict canonical JSON parity check is unchanged.
  - Because `Act.view` is normalized, `field` rows rebuilt from the replay (`field_label`, `actions.legal_mask`, and `EncoderRNN` `MIN_RAISE_COLUMNS`) now use the same `canRaise` / `legal` vocabulary that live policies receive on `own` rows.
  - `official.official_view`, `selfplay_rnn.py`, and `export_rnn.py` are untouched (live v12 `best.pt` weights sha256 `631283ea…` still renders `sample/int8` code sha256 `4dcd1948…`).
- `poker/train/trace_fixture.py`: updated synthetic trace fixture generation to emit the official `canRaise` / `legal` vocabulary and translate platform `"raise"` actions back to `poker.sim` actions.
- `poker/train/test_traces.py`: added `OfficialVocabularyTest` verifying replay parity, `own_label`, `field_label`, `EncoderRNN` masks/min-raise features, pure-shove `auto` exclusion, and closed-action (`raise_open=False` / `others_in == 0`) handling against literal hardcoded official `canRaise` / `legal` observations built without calling `normalize_legal`.

## Verification results

1. **Unit tests (`/workspace/pv/bin/python3 -B -m unittest`):**
   - `poker.train.test_traces` (with `POKER_TRACE_DIR=/workspace/poker-ft-prep/corpus_v12_through_2026-12-11_08hkt`): `31` tests, **OK**.
   - `poker.train.test_features`, `poker.train.test_components`, `poker.train.test_rnn`, `poker.train.test_trainer`: `54` tests, **OK**.
   - `poker.train.test_export`: `24` tests (`9` skipped without `quickjs`), **OK**.
2. **Full 985-job corpus replay parity (`python -m poker.train.trace_ft build --dry-run --workers 8` with init `/workspace/poker-ft-prep/restore/best.pt`):**
   - **`985 / 985` jobs pass parity (`jobs_ok: 985`, `jobs_refused: 0`, `0` remaining parity mismatches).**
   - Counts: `own_decisions: 396,983`, `field_decisions: 1,681,401`, `behavior_identified: 985`.
3. **Full 985-job streaming `own_label` + `EncoderRNN` + `sample/int8` behavior-support check:**
   - `usable_jobs: 985 / 985`, `total_own: 396,983`, `own_label` unlabelled rows: `0`, `total_outside_support: 0`, `total_auto: 37`, `total_usable: 396,806`.
   - All `37` `auto: True` rows are pure-shove decisions where live v12 sampled `RAISE0` (`to = maxRaiseTo - 1`) and the platform either clamped `to` up to `maxRaiseTo` (`33` rows, e.g. `11966cce-4207-489b-893e-dacb47433b7c` line `419`) or auto-checked `to = 0` when `maxRaiseTo == 1` (`4` rows, e.g. `1361dea7-81fc-4830-9ae2-cbc8ca5ada5f` line `138`); `own_label` maps them to `RAISE0` (inside `sample/int8` support) and `trace_data` excludes their seat-hands via `auto: True`.
4. **End-to-end non-dry-run `trace_ft build` + `load_dataset` checks (written to `/tmp` and removed; nothing written into git):**
   - `ffc8420d-941c-407e-bb8b-e6d738441b1f`: `jobs_ok: 1`, `own_decisions: 472`, `own_usable: 472`, `field_decisions: 2,048`, `support.z: 0.891`.
   - First `20` corpus jobs (`--limit 20`): `jobs_ok: 20`, `own_decisions: 8,018`, `own_usable: 8,018`, `field_decisions: 33,427`, `behavior_identified: 20`.
   - Pure-shove `auto: True` jobs `11966cce-4207-489b-893e-dacb47433b7c` and `1361dea7-81fc-4830-9ae2-cbc8ca5ada5f`: `jobs_ok: 2`, `own_decisions: 807`, `own_usable: 794`, `own_auto: 2`, `own_outside_support: 0`.

## What remains unverified

- **Single-process full 985-job `.npz` build (`trace_ft build` without `--dry-run` / `--limit`):** Holding all `1,681,401` encoded field rows, `396,983` encoded own rows, and row dicts in memory simultaneously and concatenating `field.npz` requires ~8.5–9.5 GiB RAM, exceeding this VM's `4.0 GiB` available RAM (`0 B` swap). Must be run on the 4080 training host.
- **Stage-A fine-tune training (`trace_ft train`), JS export of a fine-tuned checkpoint, and official match evaluation:** Not run per instructions.
- **Multi-layer odd-chip remainder in `poker.sim.holdem.settle` outside the 985-job v12 corpus:** Spot-checking an older v11 window surfaced `2026-12-03_08hkt/replay/0192bf8b-8cd4-4dd4-900b-6509229a9866_replay.json` hand `126` (`$.streams.public_events[3379]`), a 3-way tied showdown with folded `50` and `100` blind layers (`30,150` pot), where the platform settled `[10050, 10050, 10050]` as one main pot while `poker.sim.holdem.settle` splits per contribution layer (`[10051, 10050, 10049]`). Zero of the `985` v12 jobs hit that settlement case; `poker/sim` was left untouched.
