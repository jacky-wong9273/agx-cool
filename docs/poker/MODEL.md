# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

Train note (2026-11-05 seed): poker v11 / Amendment B is not the next train. Why: [FINDINGS_v11_superseded.md](FINDINGS_v11_superseded.md). `poker/runscript.js` was not edited by that seed. MAIN v10 stays LIVE.

Train note (2026-11-06): Plan A is implemented in `poker/v11a/` on `cursor/impl-poker-v11-plan-a-20261106-a79e`: rules, the H1-v7′ teacher, and a 7,750-parameter residual. Only the untrained W0 and W1 draft weights exist. No candidate passes G1 or G2, and W2/W3 are not run. **Not a tip.** Record: [IMPL_v11_A_planA.md](IMPL_v11_A_planA.md). Evidence: [traces/2026-11-06_planA_evidence/](traces/2026-11-06_planA_evidence/). `poker/runscript.js` is unchanged and MAIN v10 stays LIVE.

## Current model

- **Status (2026-10-26):** **LIVE** MAIN tip v10 `net3_h505000_mbb+96`. agx.cool poker version **10**, platform `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, `code_hash_short` `9fb1d1cdee0b` (`code_hash` label `9fb1d1cdee0b6443`, first 16 hex). `created_at` `2026-10-26T08:08:42.275352+00:00`. `request_id` `c8759a6f-2b67-5591-b7c4-f80c01071563`. Jacky OVERRIDE despite Expert (d) soft HOLD. Skip TEST this once. Tank was not posted. Prior LIVE tip was MAIN v9 continuous `net1_h4330000` (version **9**, `c85b255a1ced1048`).
- **Soft-watch ROLLBACK (2026-11-02):** FLIP KEEP→ROLLBACK at n=1021 (604→1021, +417). Mean 833.425 → **839.52** mbb/hand; last25 **1496.03**. faults=0; VPIP/PFR 24.7%/24.3%; premium folds **1/6096 FAIL**. `fat_dom` false; core abs10k<15 mean **+139.524** (n=564); fat-tail WARN huge10/job≈16.3 war2/job≈28.7. Last tracked `5450a727` @ 10:10Z; skipped unfinished `1d9a3f6c` @ 10:30Z. `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md`. **Docs land only — tip stays LIVE** (platform version **10**) until Jacky tip-go / override.
- **Soft-watch KEEP (2026-10-29):** n=435; mean **+806.843** mbb/hand; faults=0; VPIP/PFR 24.8%/24.4%; premium folds 0/2640; fat-tail WARN, `fat_dom` false; core abs10k<15 mean **+124.548** (n=253). `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md`. Tip unchanged (platform version **10**).
- **Why:** Jacky OVERRIDE to ship the v10 net3 checkpoint labeled +96 mbb at hand 505000 and skip TEST. Do not tip #106 +92.
- **What:** `act(view)` is the inlined poker-v10 net (single-layer GRU 120→128, then Linear→GELU → 4 class logits + size μ/logσ), greedy argmax, legal-action mask. Each call replays the GRU from h=0 over this seat's decision sequence. No platform-persisted hidden state. Raise/bet size is z=μ.
- **Entrypoint:** `act(view)` in `poker/runscript.js`
- **Contract locks:** always `{type}`; raise key `to` only; emit `allin`; the mask follows `legal`.
- **Bytes:** byte copy of `poker/v10/export/net3_h505000_mbb+96.js` from `train/poker-v10` `b8fc33d7b14f70258af258b340f869e512aecae2` (same blob as `cursor/v10-main-tip-net3-h505000-caa1` @ `e7c66f0c`). sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. `code_hash` `9fb1d1cdee0b6443`. Size 1184992 bytes. Tank code and `docs/tank/` are outside this ship. Prior `main` runscript was MAIN v9, sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v11-A Plan A W0 / W1 draft (**not a tip**) | `cursor/impl-poker-v11-plan-a-20261106-a79e` (code `poker/v11a/`) | Rules own legality, the size menu, the premium floor and the jam floor; H1-v7′ is the teacher; a residual of ≤10k params adds Δ | Untrained. Exports `planA_W0_identity.js` `6d751151…` and `planA_W1_draft.js` `742fd491…` are harness inputs, not runscripts. G1 and G2 FAIL on development seeds; W2/W3 need Jacky's yes. Not posted. [IMPL_v11_A_planA.md](IMPL_v11_A_planA.md) |
| MAIN v10 `net3_h505000_mbb+96` | export `train/poker-v10` `b8fc33d7b14f70258af258b340f869e512aecae2`; tip branch `cursor/v10-main-tip-net3-h505000-caa1` @ `e7c66f0c` | Jacky OVERRIDE despite Expert (d) soft HOLD; skip TEST once | +96 mbb label @ hand 505000 (net3). sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. `code_hash` `9fb1d1cdee0b6443`. **LIVE** agx version **10**, `code_hash_short` `9fb1d1cdee0b`, `created_at` `2026-10-26T08:08:42.275352+00:00`, `request_id` `c8759a6f-2b67-5591-b7c4-f80c01071563`. Not #106 +92. Tank not tipped. |
| MAIN v9 `net1_h4330000` | `main` `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b`; export [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58); land [PR #59](https://github.com/jacky-wong9273/agx-cool/pull/59) | continuous-v1 greedy net; skip TEST | Greedy +49.3245 mbb @ 4,330,000 hands. sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`. AD tip-artifact PASS and land no-drift PASS. **LIVE** agx version **9**, `code_hash_short` `c85b255a1ced`, `created_at` `2026-10-17T02:15:06.394388+00:00`. Superseded on `main` by MAIN v10 `net3_h505000`. |
| H1-v2 | `main` from `dev` `239956b` | LEARN_T30: premium jam, medium open 300, tight postflop | Gate match `bbbcf543-8bab-4213-93d2-679e30149ace`: legal 0/252, +258.333 mbb/hand, Δ +621.875 vs T30. Git bytes replaced by MAIN v9 on this land. |
| T30 | `main` `23e4a71ce4b3c50243f163160753fb516a0d0336` | blindfold 30% winprob split | −363.542 mbb/hand. Superseded on `main` by H1-v2. |
| blindfold-v1 | `main` `51b2ff1` | temporary always-shove | Posted version 1; replaced by T30 |
| H1-v1 | `dev` `00c5991` / patched `84f2a33` | deterministic TAG shell | Parked on `dev`; not this `main` ship |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
