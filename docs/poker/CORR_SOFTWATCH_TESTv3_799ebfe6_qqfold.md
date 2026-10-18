# Correction — TEST tip v3 softwatch (QQ fold / blind-bleed)

**When:** 2026-10-19 ~01:05 HKT  
**Retracts:** “NORMAL / looking good” confidence from `SOFTWATCH_TESTv3_799ebfe6_fold.md` + deep note EV-only framing.  
**MAIN:** still held v9 — no tip change.

## Jacky catch (confirmed)

| Field | Value |
| --- | --- |
| Job | `ce35b1b7-3c3f-45c4-a576-e8c7a6d47b7c` |
| created_at | 2026-10-18T16:50:02Z ≈ **00:50 HKT** |
| Seat | **5** (`testing-jw2`) |
| Net chips | **−5700** (score −237.5 mbb/hand) |
| Hand **111** | holes seat5 **Qd Qh**; BB posted 100; face open to **220** (seat1); **fold** (`auto=false`) |
| Cite | public replay `streams.public_events` hand=111; frames `state.holes[5]` at hand_start |

Same match premium PF (seat_idx): QQ 5 raise / **1 fold** (111); several AK folds (89, 96, 115 unopened or face-open 209).

## Blind-bleed note

−5400…−5700 chips ≈ paying SB+BB over 240 hands (40×(50+100)=6000). Can coexist with VPIP 19–34% if voluntary EV ≈ 0 and occasional premium folds — **not** proof of health.

## Train vs export

| Hypothesis | Verdict | Why |
| --- | --- | --- |
| Pure export always-fold | **No** | Voluntary raises/calls exist; QQ often raised when opening |
| Mask coerces fold | No — AD confirmed tip mask does not coerce fold. | Fold chosen with call/raise legal vs 220 |
| **Mid-abort TRAINING policy** | **Primary** | Net argmax folds QQ vs open; premium-protect train-only (absent from tip JS); greedy all-PF-fold rank was a real warning |
| Abs-logit export soft WARN | Secondary | Exploded weights from mid-abort → noisy logits, not a separate “export maps to fold” bug |

## Actions

- KEEP TEST only as broken probe; **do not** treat softwatch as PASS-healthy.
- HOLD MAIN v9.
- Full ~20M retrain required; consider **inference-time** premium protect (QQ+/AK) before next TEST tip.
