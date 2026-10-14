# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status (2026-10-14):** **H1-v2** on `main`, copied from `dev` `239956b` (`239956b683eebf6fa3d23656862de0ec5458041b`). Tank code and `docs/tank/` are not part of this ship. No H1-v3 strategy changes.
- **Why:** `docs/poker/LEARN_T30.md` (match `22b9d6d5-69a6-4f9a-b683-28a7928e5660`): T30 `p > 0.30` jammed ~19% of decisions and scored **−363.542 mbb/hand** (legal faults 0). Gate match `bbbcf543-8bab-4213-93d2-679e30149ace`: legal **0/252**, **+258.333 mbb/hand** vs T30 −363.542, **Δ +621.875**.
- **What:** premium jam only (QQ+/AK); medium open `to=clamp(300)` (77–JJ, AQ, AJs+, KQs) and does not jam; facing a raise → jam or call premium, else fold; postflop all-in only trips+ or short SPR with top pair+; otherwise check, fold, or call.
- **Entrypoint:** `act(view)` in `poker/runscript.js`
- **Contract locks:** always `{type}`; raise key `to` only; emit `allin`; O(1); no cross-rotation memory; empty `legal` → safeLegal.
- **Bytes:** same `poker/runscript.js` as `239956b`. sha256 `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525`. Live agx.cool poker tip is version **3** (`code_hash_short` `f11ce8d102c5`). A resubmit of these bytes from `main` returned HTTP 409 (versions are immutable).

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1-v2 | `main` from `dev` `239956b` | LEARN_T30: premium jam, medium open 300, tight postflop | Gate match `bbbcf543-8bab-4213-93d2-679e30149ace`: legal 0/252, +258.333 mbb/hand, Δ +621.875 vs T30. No H1-v3. |
| T30 | `main` `23e4a71ce4b3c50243f163160753fb516a0d0336` | blindfold 30% winprob split | −363.542 mbb/hand. Superseded on `main` by H1-v2. |
| blindfold-v1 | `main` `51b2ff1` | temporary always-shove | Posted version 1; replaced by T30 |
| H1-v1 | `dev` `00c5991` / patched `84f2a33` | deterministic TAG shell | Parked on `dev`; not this `main` ship |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
