# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model (dev)

- **Status:** **H1-v4** is the `dev` code and the live feedback tip (agx version **5**, from `4003acc`). Git `main` is still T30. Job `eb595415` (seat 0, 240 hands): legal **0/252**, **−157.500** mbb/hand, rank 6/6. Δ vs T30 (−363.542) **+206.042**. Δ vs H1-v3 (−690) **+532.5**. Decision: **HOLD main** — tip v5 stays (clears T30, and the H1-v3 bleed is fixed) but the preferred bar / #1 is not met. Not a ranked claim and not a `main` ship.
- **Why:** Expert opponent-read (`williams-private-relabel-v1`) says overfold is still true (~87% fold to our opens, steal 13/18). The blocker mix was ice-cold (1× KQo 3bet; folded Axs/Kxs/Qxs). Under-aggression: 6 raise + 3 allin / 252 acts. Learn: `docs/poker/LEARN_H1v4_eb595415.md`.
- **What (live, tip v5):** H1-v2 lines (premium jam QQ+/AK; medium open `to=clamp(300)`; face a raise → jam/call premium else fold; postflop trips+ or short-SPR top pair+), with two H1-v4 changes. **UTG** (`view.me.position === 'UTG'`; unlabeled seats too) drops **77–88** from the medium open; 99–JJ, AQ, AJs+, KQs stay. HJ/CO/BTN/SB/BB keep 77–88. **Blocker 3bet** only from **BTN or SB**, only vs exactly one open that is a **min-open** (`toCall ≤ 3 × view.level.bb`), blocker class (ATs–A2s or KQo) hash-mixes a min-raise ~9% (`mix < 0.09`, hole cards + pot + street). Else fold/check. Unopened blockers stay fold. No jam retune.
- **Next on `dev`:** **H1-v5** (not coded in the learn commit). Warm the late blocker 3bet frequency and widen CO/BTN opens to harvest the folds. Keep QQ+/AK jam purity. `poker/runscript.js` is unchanged until that cut. `tank/` untouched.
- **Not on main.** HOLD until the preferred bar holds. Tip v5 stays live in the meantime.
- **Entrypoint:** `act(view)` in `poker/runscript.js`

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1-v5 | `dev` (next, not coded) | Warm late blocker 3bet freq; widen CO/BTN opens; keep QQ+/AK jam purity | Not posted. Learn `docs/poker/LEARN_H1v4_eb595415.md` from job `eb595415`. Overfold still true (~87% fold to our opens, steal 13/18). Blocker mix ice-cold. Do not loosen jams. |
| H1-v4 | `dev` `4003acc` (live tip v5) | UTG drops 77–88; blocker 3bet ~9% only BTN/SB vs a min-open | Feedback tip agx version **5** (`4a0008f6fca3`, `request_id` `198244db-b249-5d67-a306-10691a80a546`). Job `eb595415` **−157.500** mbb/hand, seat 0, legal 0/252, rank 6/6. Δ vs T30 **+206.042**; Δ vs H1-v3 **+532.5**. **HOLD main** — tip v5 stays; preferred bar / #1 not met. Learn `docs/poker/LEARN_H1v3_191812ca.md` (the cut) and `docs/poker/LEARN_H1v4_eb595415.md` (this match). Local smoke: UTG 77/88 fold; BTN/SB blocker vs min-open **994/11280 (8.81%)**. Git `main` stays T30. |
| H1-v3 | `dev` `429ffab` (superseded) | Sized blocker 3bet ~12% vs a single open | Feedback tip agx version **4** (`b20e3f7faa12`, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`). First match `191812ca` **−690** mbb/hand, seat 4, legal 0/246. Blocker mix 0/4. Cite `docs/poker/LEARN_H1v2_v3traces.md`, `docs/poker/LEARN_H1v3_191812ca.md`, and `docs/poker/REPORT.md`. Git `main` stays T30. |
| H1-v2 | `dev` (superseded) | T30 learn: premium jam + medium open | Was the tip v3 code. Cite `docs/poker/LEARN_T30.md`. Not the `dev` tip after H1-v3. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
