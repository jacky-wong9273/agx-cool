# PLAN v8 — Plan A vs Plan B, and a recommendation (draft, 2026-11-05)

**Status:** draft for Jacky's review. Plans only, nothing implemented. No tip. MAIN held. `tank/runscript.js` untouched (sha256 `e2a26cd7…d1d1`).  
**Branch:** `train/tank-v8` @ seed `140f1aea`.  
**Plans:** [PLAN_v8_A_hybrid.md](PLAN_v8_A_hybrid.md) · [PLAN_v8_B_weightspace.md](PLAN_v8_B_weightspace.md)

Naming: the Expert's pick "**B**" in [FINDINGS](FINDINGS_v8_superseded.md) (rules for path and stars, a net for combat) is **Plan A** here. **Plan B** here is the pure weight-space net with no rules layer.

## Recommendation

**Run Plan A, with the amendments in its §3.** Do not run Plan B as the main line. If Jacky wants evidence on the pure-net question, run only Plan B's first compile stage (TB-W1 plus gate C2) on the harness Plan A builds anyway, with a hard stop if closed-loop agreement is below 95%.

Why:

1. **Plan A dominates Plan B in expected value.** Every combat edit Plan B could write, Plan A's residual can write too (H1–H7 are shared). Plan A starts exactly at v7 (gate G0). Plan B has to re-create v7 in weights before it can be better than v7, and that step alone has about a 20% chance.
2. **Plan A has a safety floor.** One-sided vetoes and a zero-residual identity mean the worst realistic outcome is "v7 parity, no tip". Plan B has no veto layer, so a single wrong weight can walk into a blast or fire into steel.
3. **Neither plan needs a GPU or PPO.** Both are CPU-only and share the same first steps: harness port, playtime dig, contact census. Choosing A now does not close off B.
4. **The honest odds are modest for both.** The most likely end state of Plan A is a hybrid that matches v7 and does not tip. The most likely end state of Plan B is a compile that fails closed loop. Keeping MAIN on v7 remains the default unless a gate says otherwise.

## Side by side

| | Plan A — hybrid | Plan B — pure WSP net |
| --- | --- | --- |
| Path, star, repair, survival | v7 code, verbatim | Net weights over perception features (BFS fields, line predicates) |
| Combat and ability | Residual net inside contact. Starts at zero, so the hybrid equals v7 | Net weights everywhere |
| Net size | ≈ 1.7k (width 16), ≈ 3.3k (width 32), cap 10k | ≈ 4.2k, cap 10k |
| Outside the net | v7, one-sided vetoes (blast, shell within 3 ticks, early trade, ricochet, star cell) | Platform legality only (masks, serializer, 16-command cap) |
| Hard step | Finding combat headroom over v7 | Compiling v7's full decision order into weights and surviving closed loop |
| Failure floor | v7 parity (G0) | Below v7, possibly far below |
| What a pass teaches | Where v7 loses fights, and an auditable, differentiable combat module | Whether a hand-written net can play the whole game |
| Lock conflicts | Amends L1 (gate, hull override), L3 (end rule, transitions reading), L4 (bar units) | Outside the Expert design by definition. Needs a ruling on the perception boundary (TB-Q1) |
| Compute | CPU. About 35 CPU-minutes per 1,600-match paired gate at the v8.12a rate | Same |

## Calibrated P(success)

Both plans use the same tiers and the same harness. These are subjective probabilities with ranges, and each plan doc lists its assumptions, failure modes, and what would move them.

| Tier | Plan A (WSP residual) | Plan B, perception allowed | Plan B, v8 encoder only |
| --- | ---: | ---: | ---: |
| S0 runs legal, within budget, parity | 0.95 | 0.90 | 0.95 |
| S1 Expert offline bars as locked (≈ v7 parity in the sim) | 0.50 | 0.20 | 0.01 |
| S2 paired gate beats v7 on fresh seeds | **0.30** | **0.07** | < 0.01 |
| S3 TEST n ≥ 50 beats v7's live 2.435 | **0.16** | **0.04** | < 0.01 |
| Not worse than v7 on TEST | 0.70 | not estimated (no floor) | — |

Whether WSP can write the intended weights is not the question; it can (about 0.9 per edit in Plan A). The question is whether those weights beat a hand-tuned v7. Under Plan A that depends on combat headroom. Under Plan B it depends on compiling everything v7 does and then also finding that headroom.

## Review findings that change the Expert design (from Plan A §3)

1. **Contact gate.** "Chebyshev ≤ 3 or axis LOS" misses diagonal shot lines, which shells use and v7 already counts. Use clear 8-direction lines within vision, plus incoming shells.
2. **Hull authority.** The star zone is the contact zone (star sites are the center and its ring of 3; v5, v6, and v7 all wait there). "The net may override move inside contact" therefore hands the star contest to the net. The net should score a filtered set of hull candidates, never move freely.
3. **The 257 → 127 transitions drop is a seating artefact.** Late rounds r39900 and r40000 seated 2 and 1 nets (`v812a_seating` @ `561ba1df`), which is 128.5 vs 127 decisions per net seat. That is flat, and about half the platform's mean of 274 calls per seat. Verify against `round.json` on the train host.
4. **The end rule is the platform's.** "Match ends when one seat is left or at tick 1200." Do not change it in the evaluation simulator. The playtime dig measures and attributes; survival belongs to the host.
5. **Bar units.**
   - "Stars ≥ 50% of teacher" is too lax when the host is a teacher; use 0.9 × v7′ paired.
   - "Place ≤ 2.5" is v7 parity inside the noise (sim v7 2.518 ± 0.056).
   - "Waste ≤ 70%" has no baseline and is gamed by not firing.
   - "Transitions ≥ 700" exceeds the 600-call ceiling per seat.
   - The paired gate against v7 is the decisive bar.
6. **Unused levers.** v7 never reads a rival's turret direction and never bombs. These are the most concrete targets for the residual.

## Shared first steps (either plan)

1. **TA-H0 / TB-H0.** Port the evaluation harness from `train/tank-v8.12` @ `561ba1df`: platform sim, maps, frozen v5/v6/v7 with the node bridge, `gate_v7` (JS candidates), `budget`, parity. No trainer. Acceptance: v7 fidelity reproduces 2.518 / 3.70★.
2. **TA-D0 playtime dig.** Alive ticks, calls, death causes, contact at death, end reasons, and v7's waste, damage, and kills.
3. **TA-D1 contact census.** The share of v7 calls in contact, per gate variant and per zone.

## Decisions for Jacky

| # | Decision | Recommended |
| --- | --- | --- |
| 1 | Plan A as the main line | yes |
| 2 | Plan A amendments to L1 (contact gate, hull candidates, one-sided vetoes) | yes |
| 3 | Plan A amendments to L3 and L4 (no end-rule change, re-based bars, paired gate decisive) | yes |
| 4 | TA-W2, a supervised hit-chance regression (CPU, not PPO) | optional; it is training |
| 5 | Plan B, perception boundary (TB-Q1) | yes, if Plan B runs at all |
| 6 | Plan B scope | only the TB-W1 + C2 probe, after the harness exists, with a stop at C2 < 95% |
| 7 | Tip path for whichever passes | unchanged: `tip.json` + AD HARD-BLOCK PASS + Jacky tip-go → TEST only, MAIN held |

## Open items not resolved here

- Whether the platform's QuickJS sandbox exposes a clock, for a CPU self-meter fallback. **UNVERIFIED.**
- v7's shell waste, damage dealt, and alive ticks in the sim. TA-D0 measures them; no number is on record.
- The seating reading of r39900 and r40000 needs confirming from `round.json` on the train host. The Slurm log is not in git.
