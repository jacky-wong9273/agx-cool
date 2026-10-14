# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** H1 on `dev` only (not a `main` ship).
- **Hypothesis in play:** H1 = deterministic TAG shell. Mix next after metrics. Rare flats still fold; 3bet size = `minRaiseTo` floor; postflop check/fold/call only.
- **Connectors:** suited-connector gate is `rLo>=2` (54s+) after this patch (was `rLo>=3`).
- **Entrypoint:** `act(view)` in `poker/runscript.js`
- **Loadout / mix notes:** chart is deterministic until metrics exist; mix frequencies are the next step.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Mix next after metrics. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
