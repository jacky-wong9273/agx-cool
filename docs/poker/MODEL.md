# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status (Jacky 2026-10-14):** **T30 blindfold 30% split** — landed on `main` (`23e4a71ce4b3c50243f163160753fb516a0d0336`) / agx.cool **before** H1 TAG.
- **Rule:** proxy winprob `p`; if `p <= 0.30` → **fold or check only**; if `p > 0.30` → **allin** (else safeLegal).
- **Winprob proxy (O(1)):** preflop = official-style `p4Preflop` score / 20; postflop = `p4Strength`-style made+draw heuristic (not Monte-Carlo equity).
- **Entrypoint:** `act(view)`
- **Contract locks:** always `{type}`; raise key `to` only; emit `allin`; O(1); no cross-rotation memory; empty `legal` → safeLegal.
- **Shipped path:** `poker/runscript.js` (draft was `/workspace/agx-poker-t30/runscript.js`).

### Future H1 direction (Jacky)

Evolve from this base: **probabilistic all-in by street / hand strength** (not the prior TAG chart-first path on `main`). H1 TAG shell may remain on `dev` for experiments only until Jacky re-prioritizes.

### Parked: H1 deterministic TAG shell (`dev`)

| Pos | Open chart |
| --- | --- |
| UTG / HJ / BB | **tight:** 77+, ATs+, KQs, AQ+ |
| CO / BTN / SB | **wide:** 22+, Axs, suited broadways (both ≥T), suited connectors **54s+**, AJ+/KQ offsuit |

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v0 | main templates | — | Official example_code |
| blindfold-v1 | `main` `51b2ff1` | temporary always-shove | Posted version 1; replaced by T30 |
| H1-v1 | `dev` `00c5991` / patched `84f2a33` | deterministic TAG shell | Parked on `dev` only; not this `main` ship |
| T30 | `main` `23e4a71ce4b3c50243f163160753fb516a0d0336` | blindfold 30% winprob split | Jacky override 2026-10-14 — shipped |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
