# IMPL v11-A — Plan A implementation (code, harness, evidence; untrained, not a tip)

**Date:** 2026-11-06. **Approval:** Jacky 2026-11-06 17:04 HKT, "Go ahead for plan a with Claude opus" (implementation only).  
**Branch:** `cursor/impl-poker-v11-plan-a-20261106-a79e`, forked from the plan tip `8b7343ac` ([PR #121](https://github.com/jacky-wong9273/agx-cool/pull/121), unmerged). PR base `train/poker-v11` @ `c026150c`.  
**Plan:** [PLAN_v11_A_hybrid.md](PLAN_v11_A_hybrid.md) with the COMPARE amendments. Plan B is not approved and is not implemented. B5 soft size is out.  
**Live state, untouched:** MAIN v10 `poker/runscript.js` sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (checked by `run_tests.py`). No tank file, live runscript, deployment or tip file is changed.  
**Code:** [`poker/v11a/`](../../poker/v11a/README.md). **Data:** [`traces/2026-11-06_planA_impl/`](traces/2026-11-06_planA_impl/) and the raw evidence [`traces/2026-11-06_planA_evidence/`](traces/2026-11-06_planA_evidence/). **Index:** [`traces/planA_impl_why_what.json`](traces/planA_impl_why_what.json).

## Status in one paragraph

Every Plan A component exists and is tested: rules, the H1-v7′ teacher, 49 features, the 7,750-parameter residual, the JS export with `explain()`, the H0 harness, probes C0–C3, W2/W3 scripts. Only two weight files exist. **W0** is all zeros, so the hybrid equals H1-v7′. **W1** is the compiled M1–M8 motif draft. Neither is trained or ablated, and **neither is a tip candidate**. No candidate passes G1 or G2. W2 (ablation) and W3 (supervised fit) were not run. They are Jacky-only steps.

## Why (trace-backed)

| Concern | Evidence (committed) | What this version does |
| --- | --- | --- |
| Premium folds are the ROLLBACK root | MAIN v10 hash-verified first-preflop premium spots: **0/120** folds in the initial window, which supersedes the earlier 62 (an AK/KA ordering bug, reproduced in `test_evidence`), and **0/93** in the new window. The historical 1/6096 live fold is not cleared by these windows. TEST v3: **98/99** first-decision premium folds, 32 AA/KK any-preflop folds (new window) | `fold` is not in A(view) inside the floor: AA/KK on every preflop decision, QQ/AK on the first. U2 grid plus every corpus premium spot: 0 folds |
| Large raises are mostly preflop | MAIN v10 new window: 1,404 sized raises, 1,010 preflop. Of those, 783 are above pot at SPR > 3 and 504 above 2× pot. Postflop above pot at SPR > 3: 180. Cap raises (maxRaiseTo − 1): 89, all at SPR ≤ 3. All-ins: 9, all at SPR ≤ 3. Pot-fraction p50 1.785, p90 10.356 (initial window: 1,081 / 704 / 219 / 111) | Preflop sizes are multiples of the current price (2.5×, 3×, pot), not a postflop pot cap. The size contract is a test. Above-pot is not asserted to be wrong. Probe C1 measures what the menu costs v10 |
| TEST v3 is pathological | Exact-bytes replay of `799ebfe6…` reproduces 10,137 of 10,137 recorded decisions. The only paths are `net_fold` 8,965 and `net_check_call` 1,172, with 0 passive fallbacks. Per-decision logit max-abs is 7.5e9–1.4e10 (v10: 0.2–52.8). cb15c2bc hand 94: AdAh facing 100, pot 150, `auto` false, path `net_fold` | Diagnostic only: path provenance plus a pathology detector that flags TEST v3 in both windows and does not flag v10 or Plan A. **No root cause is claimed.** TEST v3 is not a teacher, control or candidate |
| v10 `passive_` fallback provenance | Exact-bytes replay of `9fb1d1cd…` reproduces 12,789 of 12,789 decisions. Paths: `net_fold` 7,313, `net_check_call` 2,155, `net_raise` 3,303, `net_allin` 18. **0** `passive_*` | The node bridge labels every v10 / TEST v3 decision path from the exact bytes. Plan A's `explain(view)` gives its own path. `act(view)` returns `{type, to?}` only |

Counting rules:

- Only hash-verified schema-v2 exports count: 24 MAIN and 23 TEST files in the initial window, 17 MAIN and 16 TEST in the new one.
- The four hashless schema-v3 exports are excluded: 16b7a809, 2d39a0be, c9989b95 and d1005a28.
- MAIN and TEST are never pooled.
- The TEST initial-window figure of 113/123 comes from this implementation's counter. The supplied reports do not restate it.

## What

### Rule / net boundary

| Owner | Responsibility | Where |
| --- | --- | --- |
| Rules (R0–R6) | Legality and pot/SPR math. Discrete sizes: preflop RS = ⌊2.5·cur⌋, RM = 3·cur, RL = cur + pot + toCall; postflop cur + span/3, span/2 and span; clamped to [minRaiseTo, maxRaiseTo − 1] and deduped to the smaller class. Premium floor. Jam floor: `allin` only at SPR_eff ≤ 3. R6 fail-safe: non-finite Δ → k_T; an exception → check if free, else call inside the premium scope, else fold | `rules.py` |
| Teacher | H1-v7 (Python port; the JS is embedded from `f8cb1d2`, sha `72dbc294…`), projected onto A(view): its raise snaps to the nearest bucket, and a jam above SPR 3 → RL | `teacher.py` |
| Residual | 49 → 64 → 64 → 6 ReLU MLP, **7,750 parameters**, Δ clipped to ±4, prior margin κ = 2 nats. It has no size output and no class outside A(view), and argmax ties go to k_T | `phi.py`, `residual.py`, `policy.py` |
| Loader | Accepts only `weights/` files whose sha256 is in `weights/MANIFEST.json`. Refuses `poker/v11/runs/`. No resume | `residual.load_weights` |

### Weights (none trained)

| File | sha256 | Stage | Status |
| --- | --- | --- | --- |
| `weights/w0_identity.json` | `f842d96c…d7d5` | W0 | zeros, equals H1-v7′ (G0) |
| `weights/w1_draft.json` | `488d2a0d…997d` | W1 draft | M1–M8 compiled (42 L1 and 14 L2 units); M9 off as panel-specific. Authored from the plan's list before the probes ran, and not selected on any result. Unablated, untrained |

The exports `exports/planA_W0_identity.js` (`6d751151…`, 63.5 KiB) and `exports/planA_W1_draft.js` (`742fd491…`, 63.8 KiB) are harness inputs only. They are not runscripts.

## Tests (all pass; `python3 poker/v11a/run_tests.py --full --write`)

Results are in [`traces/2026-11-06_planA_impl/test_results.json`](traces/2026-11-06_planA_impl/test_results.json).

| Gate | Result |
| --- | --- |
| U1 / U3 / U4 | 10⁶ fuzz views plus the 718-view `cont_export` check set, for W0 and W1: 0 illegal actions, 0 totals off the menu, 0 jams above SPR 3, 0 R6 paths |
| U2 | Exhaustive premium grid, the named spots (TEST v3 BB QQ vs 220) and every corpus premium spot: 0 folds in scope |
| U5 / U6 / U9 | 7,750 parameters and 49 features. Δ ≡ 0 equals H1-v7′. Loader refusals hold |
| U7 parity | Python vs JS on 80,000 fuzz, 718 check and 22,926 recorded views (103,644 total), W0 and W1: 0 action, provenance and teacher mismatches; phi max-abs 2.2e-16, Δ max-abs 0 |
| U8 export | 63.8 KiB; no `Math.random`, `Date` or `require`. `act` mean 0.012–0.033 ms and p99 0.03–0.20 ms. Worst ≤ 5.0 ms on every set except W1 fuzz, which had one 46.2 ms call mid-run (call 7,981 of 80,000), under the 50 ms gate. A first pass under 4-process CPU load read 51.1 ms worst (mean 0.026 ms). Not root-caused; possibly a GC pause in the evaluation harness, which retains every output. Re-check at G3 |
| G0 | W0 on 103,644 views (≥ 10⁵): all `teacher` paths, JS = Python |
| Evidence | Zip sha `5c9fac8a…a58`, 2,581,339 bytes, 120 manifest files, 2 gz files restored to their original hashes. Corrected counts as above. Cross-checks 12a4ac10 (265/265) and cb15c2bc (318/318) show 0 mismatches; the 5 mismatches in 12a4ac10 were opening raises that the replay names `bet` |
| W2 / W3 checks | Label projection, gradient check (max relative error 4.6e-7), frozen-unit gradients exactly 0, motif compile equal to `w1_draft.json`. **0 optimizer steps, 0 matches** |
| Boundaries | `poker/runscript.js` = `9fb1d1cd…`. No `tank/`, live runscript, deployment or `scripts/` path changed against `train/poker-v11` |

## Offline readouts (evaluation only; no live-performance claim)

Regenerate them all with `python3 poker/v11a/readout.py`. Provenance (code commit, bot sha256s, commands, file sha256s) is in [`traces/2026-11-06_planA_impl/h0/READOUT_MANIFEST.json`](traces/2026-11-06_planA_impl/h0/READOUT_MANIFEST.json).

**Calibration.**

- #104 seed 9102 reproduces exactly with the `seq_mod6` deal derivation: −28,866 chips, −1,202.75 mbb/hand, 117 zero-chip hands, 63 raises sized 271..9927.
- The torch-era h1v7x5 reference also reproduces on the live JS bytes: −580.087 (SE 132.08), VPIP 25.11, committed per VPIP 11.19. The reference was −580.1 (SE 132.1).
- v10 against v10x5 reads 0.0 paired, but that is guaranteed by symmetry when every seat runs the same bot.

**G1 B6 smoke** (5 seeds × 240 hands vs 5×H1-v7; v10 on the same hands reads −268.5):

| Policy | mbb/hand | Paired vs v10 (SE) | VPIP / PFR | PF-fold | Premium folds | All-in > SPR 3 | G1 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| C2 = W0 | −15.8 | +252.6 (443.2) | 14.0 / 14.0 | 85.22% | 0 | 0 | FAIL (band, PF-fold) |
| W1 draft | −6.2 | +262.2 (442.8) | 15.83 / 15.75 | 83.29% | 0 | 0 | FAIL (PFR 15.75 < 15.8). Paired vs C2 +9.6 (SE 7.4) passes the mirror check |
| C3 = H1-v7 raw | −22.5 | +246.0 (443.2) | 14.0 / 14.0 | 85.22% | 0 | 21 | FAIL |
| C0 | −268.5 | 0.0 (0.0) | 25.83 / 24.33 | 72.74% | 0 | 0 | PASS |
| C1 | −123.3 | +145.1 (33.6) | 25.83 / 24.33 | 72.74% | 0 | 0 | PASS |
| C1′ | −215.4 | +53.0 (22.0) | 25.83 / 24.33 | 72.74% | 0 | 0 | PASS |

**G2 panels** (3,000 duplicate deals per panel × 6 rotations; development seed 7700; paired vs v10 LIVE):

| Policy | Composite (SE) | LCB90 | h1v7x5 | v8x5 | v9x5 | v10x5 | esc5x5 | mixed5 | base5 | G2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| C0 | 0.0 (0.0) | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | rows identical to v10: the floor never binds |
| C1 | −314.9 (54.9) | −405.2 | +103.5 | +405.2 | +349.9 | −26.0 | −358.8 | −637.7 | −2,040.4 | FAIL |
| C1′ | −204.9 (49.7) | −286.7 | +6.8 | +409.9 | +344.5 | +22.2 | −413.9 | −306.8 | −1,497.2 | FAIL |
| C2 = W0 | +94.7 (77.7) | −33.2 | +990.3 | +2,180.5 | +1,535.9 | +847.8 | −2,032.2 | −582.7 | −2,276.8 | FAIL |
| W1 draft | +128.0 (77.6) | +0.4 | +974.7 | +2,217.9 | +1,562.7 | +839.6 | −2,048.5 | −557.2 | −2,093.3 | FAIL (esc5x5, base5) |
| C3 | +380.3 (77.3) | +253.1 | +976.4 | +2,178.6 | +1,457.5 | +641.5 | −2,381.6 | −431.8 | +221.2 | FAIL (esc5x5) |

Every policy on every panel had 0 faults, 0 premium first-action folds and 0 floor-scope folds.

**Attribution** (`h0.py attribute`; paired mbb split by what the reference did in that hand, same deal and seat):

- **C1 vs v10.** The loss sits in hands where v10 made a preflop raise above pot at SPR > 3: −1,815 of −2,040 on base5, −652 of −638 on mixed5 (other classes net slightly positive), and −427 of −359 on esc5x5. The same class gains on v8x5 (+347), v9x5 (+334) and h1v7x5 (+100). The 2×-pot bucket (C1′) recovers part of it, leaving base5 at −1,438.
- **C2 vs C3.** Projection changes only the hands where H1-v7 went all-in: base5 −2,498 (n = 846 hands), esc5x5 +349, v10x5 +206.

**Field agreement** (untrained builds vs v10 LIVE's 12,789 recorded MAIN decisions, v10 projected onto A(view)): W0 67.7% overall, 74.2% preflop and 42.0% postflop. W1 67.6%, 73.9% and 42.6%. The plan's W3 targets are ≥ 95% preflop and ≥ 85% postflop, and its falsifier is < 80% preflop after W3.

### What the readouts trigger in the plan's own terms (for Jacky; not acted on)

- **§7, menu lock binding.** "C1 loses by more than 1 SE and C1′ does not recover it": C1 is −314.9, about −5.7 SE, and C1′ is −204.9, about −4.1 SE. The plan calls this the binding constraint and "a Jacky call". The loss is preflop above-pot sizing at SPR > 3, mostly against the baselines and the mixed pool.
- **§8, C0.** C0 reads exactly 0, so this falsifier did not fire.
- **§7, C2 vs v10.** C2 is +94.7 on the composite, within 500 of v10. Under §7 that would raise pure-WSP S2 toward 0.25. But these are development seeds, and esc5x5 (−2,032) and base5 (−2,277) each fail G2 by more than 2 SE.

## Remaining steps (Jacky only; none done here)

1. Decide the menu/jam-lock question C1 raises. The B5 soft size stays out unless Jacky reopens it.
2. Give W2 its yes, choose a fresh G2 seed base, and run `V11A_FRESH_SEED=<base> sbatch poker/v11a/w2.sbatch`. Review `w2_kept.json`, then commit and register it.
3. Give W3 its separate yes and run `sbatch poker/v11a/w3.sbatch` (`V11A_INIT` = the W2-kept file). Review the agreement, then commit and register it.
4. Run G1 and G2 on fresh seeds (`h0.py smoke` / `panelrows` + `merge`), then U7/U8 on the final weights (G3).
5. AD HARD-BLOCK, Expert re-smoke, and a tip-go for TEST only. MAIN v10 stays until a separate flip.

## Blockers and missing coverage

- **War counters** (abs5k, huge10, allin_our, war2) are computed with H0's own definitions. They are **UNVERIFIED** against the soft-watch tool, which is not in git.
- **`fat_dom`** (core-job mean positive) needs live jobs and is not computable offline.
- **Live soft-watch history.** The historical 1/6096 live premium fold predates these windows and is not re-derived here. No raw live trace was fetched; only the supplied zip was used.
- **Node on Jacky's node.** W2 and W3 need `node` ≥ 18 there, because v10 LIVE and v8/v9 are played from their exact JS bytes. This is unverified.
- **Seeds.** G2 numbers here are on development seeds. A fresh seed set decides (PLAN §5.4).
