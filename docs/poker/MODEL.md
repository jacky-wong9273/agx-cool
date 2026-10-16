# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model (dev)

- **Status:** **H1-v5** on `dev` only. Not posted to agx.cool. Git `main` is still T30. H1-v4 tip **v5** (`4003acc`) stays live. Job `eb595415` (H1-v4, agx version 5): **−157.500** mbb/hand, legal **0/252**, rank **6/6**. Clears T30 (−363.542, Δ **+206.042**) and H1-v3 (−690, Δ **+532.5**) and is still cellar. Learn: `docs/poker/LEARN_H1v4_eb595415.md`. Not a `main` ship.
- **Why:** After our opens the field folds about 87%. The H1-v4 blocker mix (~9%, BTN/SB only) under-fired (one raise in that job). CO/BTN can open wider and take the uncontested pots. Jam purity stays. No jam retune.
- **What:** H1-v4 lines, two changes. **CO/BTN unopened** keep the medium band (77–JJ, AQ, AJs+, KQs at `to=clamp(300)`) and also open **ATs–A2s, KQo, KJs, QJs, ATo**. UTG stays tight (no 77–88). HJ/SB/BB do not open those extras. Unlabeled seats stay on the tight UTG band. **Blocker 3bet** from **CO, BTN, or SB** (`view.me.position` strings in the `eb595415` trace; LEARN lists CO next to BTN/SB), only vs exactly one open with `toCall ≤ 3 × view.level.bb`, blocker class ATs–A2s or KQo, hash of hole cards + pot + street, ~21% (`mix < 0.21`) min-raise to `clamp(minRaiseTo)`. A miss, or `canRaise` false, folds or checks. Not a jam. Premium jam QQ+/AK unchanged. Postflop unchanged.
- **Not on main** until the Expert preferred bar (not cellar / aiming #1). Job `eb595415` clears T30 and is still rank 6/6, so it is not that bar. Tip v5 stays. `tank/` untouched. This change does not submit to agx.cool.
- **Entrypoint:** `act(view)` in `poker/runscript.js`
- **Not this model:** `poker/v9nn/` is an offline 6-max self-play trainer with a continuous raise size (`--seats 6`, research `--seats 4` off the tip path). It does not replace `act`, it is not posted, and it is not a `main` ship. Notes: `docs/poker/v9nn/README.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1-v5 | `dev` | Warmer CO/BTN/SB blocker ~21%; wider CO/BTN opens | Not posted. Learn `docs/poker/LEARN_H1v4_eb595415.md` from job `eb595415` (−157.500, rank 6/6, legal 0/252, Δ T30 +206.042, Δ H1-v3 +532.5). Local smoke: UTG 77/88 fold; CO/BTN open ATs/A5s/A2s/KQo/KJs/QJs/ATo to 300; those extras fold from UTG/HJ/SB (BB checks when `toCall` is 0); CO/BTN/SB blocker vs min-open **2333/11280 (20.68%)**; UTG/HJ/BB, unlabeled, and fatter opens 0. QQ+/AK still jam. Git `main` stays T30 until Expert preferred bar / #1. Tip v5 stays. |
| H1-v4 | `dev` `5dc72a5` | UTG drops 77–88; blocker 3bet ~9% only BTN/SB vs a min-open | Learn `docs/poker/LEARN_H1v3_191812ca.md` from job `191812ca` (−690.000 vs T30 −363.542, Δ −326.458, legal 0/246). Local smoke: UTG 77/88 fold; BTN/SB blocker vs min-open **994/11280 (8.81%)**; other seats and fatter opens 0. Later feedback tip agx version 5, job `eb595415` (−157.500, rank 6/6). Superseded on `dev` by H1-v5. Tip v5 stays live until a later submit. |
| H1-v3 | `dev` `429ffab` (superseded) | Sized blocker 3bet ~12% vs a single open | Feedback tip agx version **4** (`b20e3f7faa12`, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`). First match `191812ca` **−690** mbb/hand, seat 4, legal 0/246. Blocker mix 0/4. Cite `docs/poker/LEARN_H1v2_v3traces.md`, `docs/poker/LEARN_H1v3_191812ca.md`, and `docs/poker/REPORT.md`. Git `main` stays T30. |
| H1-v2 | `dev` (superseded) | T30 learn: premium jam + medium open | Was the tip v3 code. Cite `docs/poker/LEARN_T30.md`. Not the `dev` tip after H1-v3. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
