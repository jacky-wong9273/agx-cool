# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current MAIN tip (continuous-v2)

- **Status:** **continuous-v2 main** on the MAIN agx.cool poker account. Version **8**, `code_hash` `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5` (`98f0bbd2c6d1`), `created_at` `2026-10-16T10:58:17.637543+00:00`, `request_id` `e83e8a65-8067-5cc7-8675-4f93f59f12d1`. Entry `active`, `effective` `next_round` (`2026-10-16T11:00:00+00:00`–`11:10:00+00:00`). Replaces prior MAIN tip version **7** (H1-v7, `72dbc29446d3`). `poker/runscript.js` at `f534f58` is byte-identical to `poker/v9nn/export/net1_h1440000_cont.js` @ `9ad1ca86` (1,003,516 bytes). Architecture is continuous-v1: greedy MLP, 4-way class + size μ/logσ, weights inlined, 6-max. Checkpoint `net1_h1440000_mbb+40.pt` / training `e9db41c`, hands 1,440,000, greedy self-play mbb **+39.6035**. H1-v8 (`11db833`) remains parked. `dev` H1-v5 stays as it is. Git `main` held. `tank/` untouched. TEST already holds this hash as version 2 and was left alone.
- **Why:** The 2M run’s late continuous net1 at 1.44M hands is **+39.6035** greedy mbb (94.7% of that net’s peak +41.81 @ 115k, at ~72% of the anneal). Jacky’s live mix read of this policy: real bets, sensible. That is the MAIN ship. The prior MAIN tip stays version 7 in history only.
- **What:** Posted `poker/runscript.js` only, with the MAIN key `agx_cool_api_key`. Raise/bet size is z=μ mapped onto `[minRaiseTo, maxRaiseTo-1]` (z=0 is 1× pot). All-in stays legal when chips remain. AD tip-artifact PASS and land no-drift already PASS. Log: `docs/poker/REPORT.md`. Note: `docs/poker/EXPORT_net1_h1440000_2m.md`.
- **Entrypoint:** `act(view)` in `poker/runscript.js` (the existing AGX poker tip path).

## Current model (dev)

- **Status:** **H1-v5** on `dev` only. The live MAIN tip is continuous-v2 version **8** above. H1-v8 (`11db833`, Expert re-smoke PASS, PR #36) remains parked. Job `eb595415` (H1-v4, agx version 5): **−157.500** mbb/hand, legal **0/252**, rank **6/6**. Clears T30 (−363.542, Δ **+206.042**) and H1-v3 (−690, Δ **+532.5**) and is still cellar. Learn: `docs/poker/LEARN_H1v4_eb595415.md`. This tip branch’s `poker/runscript.js` is the continuous net1 export above.
- **Why:** After our opens the field folds about 87%. The H1-v4 blocker mix (~9%, BTN/SB only) under-fired (one raise in that job). CO/BTN can open wider and take the uncontested pots. Jam purity stays. No jam retune.
- **What:** H1-v4 lines, two changes. **CO/BTN unopened** keep the medium band (77–JJ, AQ, AJs+, KQs at `to=clamp(300)`) and also open **ATs–A2s, KQo, KJs, QJs, ATo**. UTG stays tight (no 77–88). HJ/SB/BB do not open those extras. Unlabeled seats stay on the tight UTG band. **Blocker 3bet** from **CO, BTN, or SB** (`view.me.position` strings in the `eb595415` trace; LEARN lists CO next to BTN/SB), only vs exactly one open with `toCall ≤ 3 × view.level.bb`, blocker class ATs–A2s or KQo, hash of hole cards + pot + street, ~21% (`mix < 0.21`) min-raise to `clamp(minRaiseTo)`. A miss, or `canRaise` false, folds or checks. Not a jam. Premium jam QQ+/AK unchanged. Postflop unchanged.
- **Not on main** until the Expert preferred bar (not cellar / aiming #1). Job `eb595415` clears T30 and is still rank 6/6, so it is not that bar. Tip v5 stays. `tank/` untouched. This change does not submit to agx.cool.
- **Entrypoint:** `act(view)` on `dev` (`poker/runscript.js` there). This tip branch’s runscript is the continuous net1 export, which is MAIN version 8.
- **Trainer:** `poker/v9nn/` remains the offline 6-max trainer (`--seats 6`, research `--seats 4` off the tip path). Notes: `docs/poker/v9nn/README.md`. The live tip is the net1 @ 1.44M export copied onto `poker/runscript.js`. Git `main` held.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| continuous-v2 main | `f534f58` | Late continuous net1 at 1.44M hands (+39.6035 greedy) plus Jacky’s live mix read (real bets, sensible) replaces MAIN version 7 | MAIN agx version **8**, `code_hash` `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5`. Export `poker/v9nn/export/net1_h1440000_cont.js` @ `9ad1ca86`, same bytes in `poker/runscript.js`. Continuous-v1 head. H1-v8 `11db833` parked. TEST version 2 already has this hash and was left alone. `main` held. `tank/` untouched. |
| net1 h1440000 cont | tip branch `f534f58` | Same bytes, prepared before the MAIN post | AD tip-artifact PASS. Was the TEST-candidate note. Now the MAIN version 8 row above. |
| H1-v5 | `dev` | Warmer CO/BTN/SB blocker ~21%; wider CO/BTN opens | Not posted. Learn `docs/poker/LEARN_H1v4_eb595415.md` from job `eb595415` (−157.500, rank 6/6, legal 0/252, Δ T30 +206.042, Δ H1-v3 +532.5). Local smoke: UTG 77/88 fold; CO/BTN open ATs/A5s/A2s/KQo/KJs/QJs/ATo to 300; those extras fold from UTG/HJ/SB (BB checks when `toCall` is 0); CO/BTN/SB blocker vs min-open **2333/11280 (20.68%)**; UTG/HJ/BB, unlabeled, and fatter opens 0. QQ+/AK still jam. Git `main` stays T30 until Expert preferred bar / #1. Tip v5 stays. |
| H1-v4 | `dev` `5dc72a5` | UTG drops 77–88; blocker 3bet ~9% only BTN/SB vs a min-open | Learn `docs/poker/LEARN_H1v3_191812ca.md` from job `191812ca` (−690.000 vs T30 −363.542, Δ −326.458, legal 0/246). Local smoke: UTG 77/88 fold; BTN/SB blocker vs min-open **994/11280 (8.81%)**; other seats and fatter opens 0. Later feedback tip agx version 5, job `eb595415` (−157.500, rank 6/6). Superseded on `dev` by H1-v5. Tip v5 stays live until a later submit. |
| H1-v3 | `dev` `429ffab` (superseded) | Sized blocker 3bet ~12% vs a single open | Feedback tip agx version **4** (`b20e3f7faa12`, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`). First match `191812ca` **−690** mbb/hand, seat 4, legal 0/246. Blocker mix 0/4. Cite `docs/poker/LEARN_H1v2_v3traces.md`, `docs/poker/LEARN_H1v3_191812ca.md`, and `docs/poker/REPORT.md`. Git `main` stays T30. |
| H1-v2 | `dev` (superseded) | T30 learn: premium jam + medium open | Was the tip v3 code. Cite `docs/poker/LEARN_T30.md`. Not the `dev` tip after H1-v3. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
