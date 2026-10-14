# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model (dev)

- **Status:** **H1-v2** on `dev` only — T30 learn applied (2026-10-14).
- **Why:** T30 (−363 mbb, 0 faults) jammed ~19% including speculative hands; see `docs/poker/LEARN_T30.md`.
- **What:** premium-only jam (QQ+/AK); medium open `to=clamp(300)` (77–JJ, AQ, AJs+, KQs); face raise → jam/call premium else fold; postflop all-in only trips+ or short-SPR top pair+; else check/fold/call.
- **Not on main** until mbb beats T30 and REPORT cites learn note.
- Live `main` tip remains **T30**.
- **Entrypoint:** `act(view)` in `poker/runscript.js`

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1-v2 | `dev` | T30 learn: premium jam + medium open | On `dev` only. Cite `docs/poker/LEARN_T30.md`. Not posted. Live `main` stays T30. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
