# Tank sc39 aimed-line dig — streams 74_000_000 (exploration), 75_000_000 untouched

**Verdict: NO-GO.** The preregistered screen stopped the shape at its turret control. No sc39 arm is a MAIN or TEST candidate. sc35 (sha256 `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`) stays the only MAIN candidate from this branch, and its release is still gated on live TEST v4 (`docs/tank/RELEASE_sc35.md`). MAIN is still sc1 version 8, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. Nothing here claims a live effect.

Branch `cursor/tank-eval-labels-sc39-986d`, parent main `ab08d077aed2adb23f84a861ad0aafbb99c41b4a`. Rows, verdicts and run records: `docs/tank/traces/sc39_aimline_2026-11-09/`.

## Why this shape

The Claude review of sc2–sc38 (`CLAUDE_REVIEW_FINDINGS.md` section 7.2, an agent artifact outside the repo) found that the live weak-round hp losses on MAIN mostly came while sc1 was naked on cooldown and a rival's turret already pointed down a clear line at it. That evidence is 36 hp losses from 4 selected weak rounds. Selection on bad outcomes can manufacture such a pattern, so the dig measured the signal on unselected offline matches before building behaviour (Stage 2a), then screened arms, with a confirmatory run on the reserved stream only after a passing screen.

## Stage 2a: is the signal there offline?

Preregistration `stage2a_prereg.json` (sha256 `b7e99853fda4cbeb06fbd6038c86a601e814781fa9a16f0abdf4a6b5b8d00750`), commit `5424c85c8809dcd25b76b1276d355f68f5d52885`, pushed 05:36:12Z, run started 05:36:21Z. sc35 vs sc1 on 74M × 400 seeds; sc35 seat rows are the unit, clustered by seed. The observer (`harness.AimedLine`) reads observations and post-tick hp only; `tests/test_aimline.py` replays 73M seeds 0–2 and requires every stored confirmatory field to be identical.

| Gate | Bar | sc35 rows | Pass |
| --- | --- | --- | --- |
| S1 reach | aimed share ≥ 0.02 | 0.0602 | yes |
| S2 hazard | hr_aimed ≥ 2 and LB90 log hr > 0 | 4.76 (LB90 4.65) | yes |
| S3 turret information | LB90 log hr_turret > 0 | 1.40 (LB90 1.37) | yes |
| S4 preventable share | pre-shot share ≥ 0.20 | 0.539 | yes |
| S5 not only bad matches | hr_aimed ≥ 1.5 in both place strata | 4.90 (place 1), 4.49 (worse) | yes |

p(hp loss within 6 ticks) is 0.275 after an aimed naked-cooldown decision, 0.196 after a lined-only one and 0.039 after a clear one (0.058 for lined-only and clear together, the hr_aimed denominator). The association holds in matches sc35 won, so it is not only the weak-match selection of the live evidence. It is an association; Stage 2a cannot show that stepping out prevents the loss.

As a by-product the same run is sc35 vs sc1 on fresh seeds: Δ +0.009375, UB +0.0203. That is recorded in the sc35 release files as post-lock evidence; it does not change the locked TEST gate.

## Arms

`tank/scripted/candidates/sc39.js` is the sc35 bytes plus `P.aim*` keys that default off, two helpers (`aimedOn`, `exitAimed`) and two `onIdle` blocks around `shootIfLined`. With `aimGuard 0` every command equals sc35 (`tests/test_sc39.py`). The arms change only `P` keys and `speech`:

| Arm | File sha256 | Change |
| --- | --- | --- |
| A | `2ba115b695c6baab29f5aab54d018826991288ad01d7d9e6400768065e8ab4e5` | naked on cooldown and aimed at: step to an unaimed neighbour, after own shot |
| B | `402e613a96c4d410ec50c02a3b39aacb4ae5b649ed7223afcb4bc8aa2d324f34` | A, and aimed neighbour cells are blocked for the rest of the decision's pathing |
| C | `46ad13622ecf01089ed349d05b83d119fcbbda2aa4928ecc1da0230d6ea3c1ad` | A, and step out before own shot when not already facing the shooter |
| D | `e113807471b59e632171dca4f6c61ef8e85366280fd1f25626b2c3df26b1d528` | A turret-blind: any clear line counts (control) |
| E | `d55b21ac716afbee5b31f06a4edd244b783015ae3c7808803c0e7917e56001df` | A without the skillCd > 0 gate (control) |

Arm bytes were pushed in `126742399d07ef2258256ee0d6e24fbc56b0bcc6` (05:52:50Z) before the screen started.

## Screen

Each arm vs sc35 on 74M × 400 seeds, the same tables as Stage 2a. The sc35 rows are the stored Stage 2a rows; the screen also replays sc35 on seeds 0–1 and stops if any replayed row differs from the stored one (none did). Δ = arm − sc35 place, negative is better, seed-clustered SE.

| Arm | Δ | SE | UB | LB | Label (5-arm family) | p_aimed (sc35 0.2746) | Stars Δ | Deaths Δ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | −0.0175 | 0.0218 | +0.0183 | −0.0533 | I | 0.2469 | −0.14 | −0.063 |
| B | −0.0194 | 0.0239 | +0.0199 | −0.0586 | I | 0.2329 | −0.36 | −0.176 |
| C | +0.1469 | 0.0248 | +0.1876 | +0.1061 | H (Bonferroni) | 0.2769 | −0.27 | +0.083 |
| D | −0.0313 | 0.0221 | +0.0051 | −0.0676 | I | 0.2449 | −0.15 | −0.114 |
| E | +0.0500 | 0.0235 | +0.0886 | +0.0114 | H (nominal) | 0.2460 | −0.41 | −0.029 |

Errors and fallbacks are 0 on every arm. Paired arm contrasts on the same tables (report only): B − A −0.0019 (SE 0.0238), D − A −0.0138 (0.0215), D − B −0.0119 (0.0233), C − A +0.1644 (z 6.8), E − A +0.0675 (z 3.3).

Preregistered rule, applied by `python3 -m tank.scripted.aimline select` (`screen_verdict.json`, unit-tested in `tests/test_aimline_stats.py`):

1. Implementation and mechanism gates: A, B pass. C fails the mechanism gate (its p_aimed rises).
2. Selection among A, B, C: B (lowest Δ).
3. Turret control: D −0.0313 is not worse than B −0.0194. **NO-GO: turret information not supported.**

The 75M confirmatory run therefore did not happen and 75M is unused. D was preregistered as a control and is not selectable; promoting it after seeing it win would be the adaptive pattern the relabel of sc2–sc38 removed.

## Implementation validity

The preregistered row-level check (rows with no trigger decision must keep the sc35 command hash) passed but was vacuous: every one of the 1600 rows per arm has at least one trigger decision. A decision-level audit was added after the lock; it can only demote an arm. For each arm, 8 seeds × 4 rotations are played twice with the arm seat recorded. Before the first decision whose commands differ the two matches are the same world, so that decision must satisfy the arm's trigger (`aimline.trigger_holds`).

| Arm | Matches | Diverged | Trigger at first divergence | Observations differ before it |
| --- | --- | --- | --- | --- |
| A | 32 | 31 | 31 | 0 |
| B | 32 | 31 | 31 | 0 |
| C | 32 | 31 | 31 | 0 |
| D | 32 | 30 | 30 | 0 |
| E | 32 | 32 | 32 | 0 |

The first version of this audit was wrong: the engine consumes the command queue in place, so the recorder stored lists that were emptied later and the audit compared empty lists. Commands are now stored serialized at decision time, and `tests/test_sc39.py` checks that the recorded commands hash to the row's `cmd_hash`. The row-level `cmd_hash` was never affected; it serialized at decision time from the start.

## What the screen does show

- Stepping out before your own shot is harmful (C, Bonferroni-strength), and dropping the cooldown gate is harmful (E). Both are useful negative results for later controllers: the guard must sit after `shootIfLined` and only while the shield is unavailable.
- A, B and D all lower the conditional hp-loss rate and deaths, and all lose stars. Their place deltas are within noise of each other and of sc35.
- The turret input did not add anything detectable to place on this benchmark, even though Stage 2a showed it adds hazard information. Exiting any clear line (D) did at least as well as exiting only aimed lines.

## Uncertainty and what this cannot show

The screen is exploration on a stream that Stage 2a also used, with five arms; selection inflates the best Δ. The scripted offline opponents are not the live field: offline sc1 places 1.476 on average and wins 65.1%, live sc1 places 2.477 and wins 25.1% over 856 jobs. A live benefit is not claimed for any arm.

## If someone reopens this

A turret-blind "line exit" (D bytes) is a new hypothesis generated on 74M, not a result. It would need its own pushed preregistration naming D's sha256 and a stream assigned by PA (75M is reserved for an aimed-line arm, which is now closed; any reuse needs a new preregistration). From the screen, the per-seed SD of Δ is about 0.44, so SE ≈ 0.011 at 1600 seeds, 0.0078 at 3200 and 0.0055 at 6400. If the true Δ is −0.015 (a shrunk guess given selection), the chance that UB < 0 is about 0.39, 0.61 and 0.86 respectively. 6400 seeds is about 51,200 matches, roughly 2.8 hours at the screen's throughput. It would not displace sc35's pending TEST v4 window.

## Reproduce

```
python3 -m tank.scripted.evaluate paired --cand tank/scripted/candidates/sc35.js --ref tank/scripted/candidates/sc1.js \
  --seeds 400 --seed-base 74000000 --workers 4 --out docs/tank/traces/sc39_aimline_2026-11-09/stage2a_paired.json
python3 -m tank.scripted.aimline stage2a --paired docs/tank/traces/sc39_aimline_2026-11-09/stage2a_paired.json
for A in A B C D E; do a=$(echo $A | tr A-Z a-z)
  python3 -m tank.scripted.aimline screen --trigger $A --arm-file tank/scripted/candidates/sc39$a.js \
    --ref-file tank/scripted/candidates/sc35.js --paired docs/tank/traces/sc39_aimline_2026-11-09/stage2a_paired.json \
    --ref-side cand --seeds 400 --seed-base 74000000 --workers 4 --out docs/tank/traces/sc39_aimline_2026-11-09/screen_$A.json
  python3 -m tank.scripted.aimline diverge --trigger $A --arm-file tank/scripted/candidates/sc39$a.js \
    --ref-file tank/scripted/candidates/sc35.js --seeds 8 --seed-base 74000000 \
    --out docs/tank/traces/sc39_aimline_2026-11-09/diverge_$A.json
done
python3 -m tank.scripted.aimline select --dir docs/tank/traces/sc39_aimline_2026-11-09 \
  --out docs/tank/traces/sc39_aimline_2026-11-09/screen_verdict.json
```
