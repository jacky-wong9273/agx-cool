# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model (dev)

- **Status:** **H1-v3** on `dev` only — tip v3 learn applied (2026-10-14). Not on `main`. Not a ranked claim.
- **Why:** Tip v3 H1-v2 pool (jobs `52c90d1c`, `359a1699`, `bfa5d3c7`) had legal 0/715 and pooled +25.4 mbb, but blocker 3bets were 0/38. See `docs/poker/LEARN_H1v2_v3traces.md`.
- **What:** H1-v2 lines kept (premium jam QQ+/AK; medium open `to=clamp(300)`; face raise → jam/call premium else fold; postflop trips+ or short-SPR top pair+). **Added:** facing exactly one open, blocker class (ATs–A2s or KQo) hash-mixes a min-raise ~12% when `canRaise`. Unopened blockers stay fold. No jam retune.
- **Not on main** until a feedback match holds mbb vs T30.
- Live `main` tip remains **T30**.
- **Entrypoint:** `act(view)` in `poker/runscript.js`

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1-v3 | `dev` | Sized blocker 3bet ~12% vs a single open | On `dev` only. Cite `docs/poker/LEARN_H1v2_v3traces.md` (jobs `52c90d1c`, `359a1699`, `bfa5d3c7`). Not posted. Live `main` stays T30. |
| H1-v2 | `dev` (superseded) | T30 learn: premium jam + medium open | Was the tip v3 code. Cite `docs/poker/LEARN_T30.md`. Not the `dev` tip after H1-v3. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
