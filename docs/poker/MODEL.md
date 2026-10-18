# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Tip-test candidate (this branch)

- **Status:** **v10 net1 @ 11,985,000 table-hands** on this tip branch only. `poker/runscript.js` is byte-identical to `poker/v10/export/net1_h11985000_cont.js` (sha256 `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, 895,553 bytes). Continuous 4-way greedy MLP (120→256→256 + size μ/logσ), weights inlined, seats 6. Source checkpoint `poker/v10/runs/full_4080/latest.pt` sha256 `4a662c4beb86e29e41e66aeadee631b86b83e7582a8cb3e5895b93774d328cab` (same bytes at `8016c46` and `06c2c98`). Greedy fixed-deal rank of nets 0–5 was inconclusive (every decision a preflop fold; scores match a forced fold), so the pick is **net1**. Not posted. PA tips TEST after an AD tip-artifact PASS. Git `main` stays v9 (`c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`). `tank/` logs from `8016c46` are not on this branch.
- **Entrypoint:** `act(view)` in `poker/runscript.js` (the existing AGX poker tip path).
- **Note:** [v10/EXPORT_net1_h11985000.md](v10/EXPORT_net1_h11985000.md). `--check` illegal actions **0**, action mismatches **0**. The exporter process still exits 1 because absolute logit/size error exceeds 1e-4 on exploded weights. That is recorded in the export note.

## Current model (dev)

- **Status:** **H1-v5** on `dev` only. Not posted to agx.cool. Git `main` is still T30. H1-v4 tip **v5** (`4003acc`) stays live. Job `eb595415` (H1-v4, agx version 5): **−157.500** mbb/hand, legal **0/252**, rank **6/6**. Clears T30 (−363.542, Δ **+206.042**) and H1-v3 (−690, Δ **+532.5**) and is still cellar. Learn: `docs/poker/LEARN_H1v4_eb595415.md`. Not a `main` ship.
- **Why:** After our opens the field folds about 87%. The H1-v4 blocker mix (~9%, BTN/SB only) under-fired (one raise in that job). CO/BTN can open wider and take the uncontested pots. Jam purity stays. No jam retune.
- **What:** H1-v4 lines, two changes. **CO/BTN unopened** keep the medium band (77–JJ, AQ, AJs+, KQs at `to=clamp(300)`) and also open **ATs–A2s, KQo, KJs, QJs, ATo**. UTG stays tight (no 77–88). HJ/SB/BB do not open those extras. Unlabeled seats stay on the tight UTG band. **Blocker 3bet** from **CO, BTN, or SB** (`view.me.position` strings in the `eb595415` trace; LEARN lists CO next to BTN/SB), only vs exactly one open with `toCall ≤ 3 × view.level.bb`, blocker class ATs–A2s or KQo, hash of hole cards + pot + street, ~21% (`mix < 0.21`) min-raise to `clamp(minRaiseTo)`. A miss, or `canRaise` false, folds or checks. Not a jam. Premium jam QQ+/AK unchanged. Postflop unchanged.
- **Not on main** until the Expert preferred bar (not cellar / aiming #1). Job `eb595415` clears T30 and is still rank 6/6, so it is not that bar. Tip v5 stays. `tank/` untouched. This change does not submit to agx.cool.
- **Entrypoint:** `act(view)` on `dev` (`poker/runscript.js` there). This tip branch’s runscript is the v10 net1 export above, not H1-v5.
- **Not this model:** The v10 trainer does not post and does not edit `main`. This tip branch copies the net1 export onto `poker/runscript.js` for a TEST candidate only. Notes: `docs/poker/v10/README.md`, `docs/poker/v10/EXPORT_net1_h11985000.md`. Git `main` stays v9.

## Offline trainer versions (not a tip)

Jacky’s names for the neural line. This change does not move MAIN or TEST.

**Mid-train abort (2026-10-18).** The v10 4080 run stopped at 11,985,000 table-hands under `poker/v10/runs/full_4080/` (~12M of the 20M table-hand budget). Expert’s source for a later TEST tip is `latest.pt`, not the early `league_best` snaps (~125k–145k). This is not a tip and not a finished v10 ship. MAIN stays v9 (`poker/runscript.js` code_hash `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`). Write-up: [v10/MIDTRAIN_full_4080_abort.md](v10/MIDTRAIN_full_4080_abort.md).

| Name | What it is | This PR |
| --- | --- | --- |
| **v8** | Live MAIN. Continuous `net1_h1440000` (arch `continuous-v1`), code_hash `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5`, agx version 8. Export notes: `docs/poker/EXPORT_net1_h1440000_2m.md`. | Left alone. Wired only as a frozen opponent if the `.pt` or the export `.js` is on disk. |
| **v9** | Finish of the current continuous-v1 20M train (`poker/v9nn/`, same paradigm as v8). Tips after v8 when that best3 lands. | Not re-implemented. Do not resume a v9 `latest.pt` into v10. |
| **v10** | New paradigm under `poker/v10/`: frozen league + PFSP, GAE(λ) + clipped PPO, the same continuous raise head, two 6-max tables per pair. Train-ready. Tip held until trained weights and an AD tip-artifact. | This change. A budget abort at ~12M table-hands is recorded under `poker/v10/runs/full_4080/` and is not a tip. Notes: `docs/poker/v10/README.md`, `docs/poker/v10/MIDTRAIN_full_4080_abort.md`. |

`poker/v9nn/` remains the continuous-v1 trainer (6-max, chip-delta, all-in when `canRaise` is false). It is not a ship. Notes: `docs/poker/v9nn/README.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v10 net1 h11985000 | tip branch only | Abort `latest.pt` net1 after an inconclusive greedy rank of nets 0–5 | Export `poker/v10/export/net1_h11985000_cont.js`, same bytes in `poker/runscript.js`. sha256 `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`. Seats 6. Checkpoint sha256 `4a662c4b…`. Not posted. `main` stays v9 `c85b255a…`. |
| H1-v5 | `dev` | Warmer CO/BTN/SB blocker ~21%; wider CO/BTN opens | Not posted. Learn `docs/poker/LEARN_H1v4_eb595415.md` from job `eb595415` (−157.500, rank 6/6, legal 0/252, Δ T30 +206.042, Δ H1-v3 +532.5). Local smoke: UTG 77/88 fold; CO/BTN open ATs/A5s/A2s/KQo/KJs/QJs/ATo to 300; those extras fold from UTG/HJ/SB (BB checks when `toCall` is 0); CO/BTN/SB blocker vs min-open **2333/11280 (20.68%)**; UTG/HJ/BB, unlabeled, and fatter opens 0. QQ+/AK still jam. Git `main` stays T30 until Expert preferred bar / #1. Tip v5 stays. |
| H1-v4 | `dev` `5dc72a5` | UTG drops 77–88; blocker 3bet ~9% only BTN/SB vs a min-open | Learn `docs/poker/LEARN_H1v3_191812ca.md` from job `191812ca` (−690.000 vs T30 −363.542, Δ −326.458, legal 0/246). Local smoke: UTG 77/88 fold; BTN/SB blocker vs min-open **994/11280 (8.81%)**; other seats and fatter opens 0. Later feedback tip agx version 5, job `eb595415` (−157.500, rank 6/6). Superseded on `dev` by H1-v5. Tip v5 stays live until a later submit. |
| H1-v3 | `dev` `429ffab` (superseded) | Sized blocker 3bet ~12% vs a single open | Feedback tip agx version **4** (`b20e3f7faa12`, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`). First match `191812ca` **−690** mbb/hand, seat 4, legal 0/246. Blocker mix 0/4. Cite `docs/poker/LEARN_H1v2_v3traces.md`, `docs/poker/LEARN_H1v3_191812ca.md`, and `docs/poker/REPORT.md`. Git `main` stays T30. |
| H1-v2 | `dev` (superseded) | T30 learn: premium jam + medium open | Was the tip v3 code. Cite `docs/poker/LEARN_T30.md`. Not the `dev` tip after H1-v3. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
