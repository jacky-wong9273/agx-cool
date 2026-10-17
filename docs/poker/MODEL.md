# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status (2026-10-17):** **LIVE** MAIN v9 continuous `net1_h4330000`. agx.cool poker version **9**, platform `code_hash` `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`, `code_hash_short` `c85b255a1ced` (`code_hash` label `c85b255a1ced1048`, first 16 hex). Posted from `main` `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b`. Tank was not posted.
- **Why:** Jacky GO to land the continuous net and skip TEST. Offline greedy **+49.3245 mbb** at 4,330,000 hands on `poker/v9nn/runs/full_4080_20m/snapshots/net1_h4330000_mbb+49.pt`. AD tip-artifact PASS: illegal actions 0, continuous-v1, all-in stays legal when chips remain and `canRaise` is false. Artifact is [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58).
- **What:** `act(view)` is the inlined continuous-v1 net (MLP 120→256→256 → 4 class logits + size μ/logσ), greedy argmax, legal-action mask. Raise/bet size maps z=μ onto `[minRaiseTo, maxRaiseTo-1]` (z=0 is 1× pot). All-in stays available while chips remain, including when `canRaise` is false.
- **Entrypoint:** `act(view)` in `poker/runscript.js`
- **Contract locks:** always `{type}`; raise key `to` only; emit `allin`; the mask follows `legal`.
- **Bytes:** byte copy of `poker/v9nn/export/net1_h4330000_cont.js` from PR #58. sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`. `code_hash` `c85b255a1ced1048` (first 16 hex). Live tip is version **9**; platform `code_hash` is that full sha256 and `code_hash_short` is `c85b255a1ced`. Tank code and `docs/tank/` are outside this ship. Prior `main` runscript was H1-v2, sha256 `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| MAIN v9 `net1_h4330000` | `main` `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b`; export [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58); land [PR #59](https://github.com/jacky-wong9273/agx-cool/pull/59) | continuous-v1 greedy net; skip TEST | Greedy +49.3245 mbb @ 4,330,000 hands. sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`. AD tip-artifact PASS and land no-drift PASS. **LIVE** agx version **9**, `code_hash_short` `c85b255a1ced`, `created_at` `2026-10-17T02:15:06.394388+00:00`. |
| H1-v2 | `main` from `dev` `239956b` | LEARN_T30: premium jam, medium open 300, tight postflop | Gate match `bbbcf543-8bab-4213-93d2-679e30149ace`: legal 0/252, +258.333 mbb/hand, Δ +621.875 vs T30. Git bytes replaced by MAIN v9 on this land. |
| T30 | `main` `23e4a71ce4b3c50243f163160753fb516a0d0336` | blindfold 30% winprob split | −363.542 mbb/hand. Superseded on `main` by H1-v2. |
| blindfold-v1 | `main` `51b2ff1` | temporary always-shove | Posted version 1; replaced by T30 |
| H1-v1 | `dev` `00c5991` / patched `84f2a33` | deterministic TAG shell | Parked on `dev`; not this `main` ship |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
