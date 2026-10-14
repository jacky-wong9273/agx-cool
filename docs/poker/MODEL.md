# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** temporary blindfold all-in TEST on `main` (not H1, not the probabilistic TAG).
- **Hypothesis in play:** shove whenever `allin` is legal; else `safeLegal` (`clampTo` a max bet/raise when `canRaise`, else call only if already committed or pot odds are trivial, else fold). Measures deterministic opponents.
- **Entrypoint:** `act(view)`
- **Loadout / mix notes:** no mix. Ignores hole cards. H1 stays off this shipping file.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
