# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model (dev)

- **Status:** **H1-v4** on `dev` only. Not posted to agx.cool. Git `main` is still T30. Job `191812ca` (H1-v3, agx version 4) is a **GATE MISS**: **−690.000** mbb/hand vs T30 **−363.542** (Δ **−326.458**), legal **0/246**. Not a ranked claim and not a `main` ship.
- **Why:** The any-position ~12% blocker 3bet fired **0/4** and did not cause the miss. Medium opens were fine (7/7 at `to=300`). The field was jam-heavy (18 decisions with `toCall` ≥ 2000; opponent raises dwarf calls). The tip-v3 overfold read was table-specific. Learn: `docs/poker/LEARN_H1v3_191812ca.md`.
- **What:** H1-v2 lines (premium jam QQ+/AK; medium open `to=clamp(300)`; face a raise → jam/call premium else fold; postflop trips+ or short-SPR top pair+), with two changes. **UTG** (`view.me.position === 'UTG'`; unlabeled seats too) drops **77–88** from the medium open; 99–JJ, AQ, AJs+, KQs stay. HJ/CO/BTN/SB/BB keep 77–88. **Blocker 3bet** only from **BTN or SB**, only vs exactly one open that is a **min-open** (`toCall ≤ 3 × view.level.bb`), blocker class (ATs–A2s or KQo) hash-mixes a min-raise ~9% (`mix < 0.09`, hole cards + pot + street). Else fold/check. Unopened blockers stay fold. No jam retune. The H1-v3 any-position ~12% mix is gone.
- **Not on main** until mbb is above T30 (−363.542) again. Job `191812ca` is not that match. `tank/` untouched. This change does not submit to agx.cool (PA is re-tipping H1-v2 live separately).
- **Entrypoint:** `act(view)` in `poker/runscript.js`

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1-v4 | `dev` `5dc72a5` | UTG drops 77–88; blocker 3bet ~9% only BTN/SB vs a min-open | Not posted. Learn `docs/poker/LEARN_H1v3_191812ca.md` from job `191812ca` (−690.000 vs T30 −363.542, Δ −326.458, legal 0/246). Local smoke: UTG 77/88 fold; BTN/SB blocker vs min-open **994/11280 (8.81%)**; other seats and fatter opens 0. Git `main` stays T30 until mbb > T30 again. |
| H1-v3 | `dev` `429ffab` (superseded) | Sized blocker 3bet ~12% vs a single open | Feedback tip agx version **4** (`b20e3f7faa12`, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`). First match `191812ca` **−690** mbb/hand, seat 4, legal 0/246. Blocker mix 0/4. Cite `docs/poker/LEARN_H1v2_v3traces.md`, `docs/poker/LEARN_H1v3_191812ca.md`, and `docs/poker/REPORT.md`. Git `main` stays T30. |
| H1-v2 | `dev` (superseded) | T30 learn: premium jam + medium open | Was the tip v3 code. Cite `docs/poker/LEARN_T30.md`. Not the `dev` tip after H1-v3. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
