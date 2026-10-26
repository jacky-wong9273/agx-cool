# INTENT — Tank v8.12 break/star/path dial + 40k curriculum (Jacky GO via Tank Expert 2026-10-26)

**Status:** LOCKED (Jacky GO via Tank Game Expert 2026-10-26 Asia/Hong_Kong). AD defaults locked below where Expert restated high-level GO without alternate closed forms.  
**Base:** `train/tank-v8.11` @ `802f1d43` (#105 tip-artifact TEST LIVE).  
**Target after land:** `train/tank-v8.12` (PA lands after AD HARD-BLOCK PASS).  
**Tip:** late TEST only after `tip.json` + AD HARD-BLOCK PASS + Jacky tip go. **Not MAIN.** Soft hold tip / `--full` until PASS + land + Jacky cold.

## Why (Expert LIVE soft dig n=8 on v8.11 TEST tip)
- LIVE tip mean score **0.208** (places 2×2 / 3×1 / **4ths×5** — not 5ths) vs tip.json mean_place 1.0 — soft flags, not paste fail.
- Break farm: **129/387** shots → break (37% rico→break); **29%** of those with enemy Chebyshev≤3 (jobs e.g. `57e2fb3d`).
- Stars: **us 1 vs opp 99** — star under-valued / path not pulling hard enough near the star.
- Keep v8.11 parallel trunks + ability-on + trunk isolation (Jacky own words). MAIN held.

## Keep from v8.11 (no change unless conflict)
- Shared encoder + three parallel trunks; ability-on for move/shoot; ability skip-on-CD; three GAE streams; no summed-reward V.
- Repair force (repair loadout, hp < 3, ready).
- Move: life stepped −0.25/−0.75/−1; invalid −0.5; repair kit +(2.5−hp); grass idle; idle −0.05 (exempt grass ∪ path-closer); empty wave −1.
- Shoot: kill +3; own ricochet −3; rival-hit chip **none**.
- Ability: idle −0.2·e^{t/50}; active −2 once on cast tick + additives while effect up.
- Sample cadence + materialized `train.sbatch`; tip late-block / no early tip invent.
- Materialized `tank/v8` (no symlinks).

## Changes (Jacky locks)

### Term S' — Break dial (shoot trunk)
| Signal | Pay |
|--------|-----|
| Breakable | **+0.01** (was +0.05) |
| Break **with opponent in sight** | **additional −0.02** per break |

**In sight (locked):** living enemy with Chebyshev ≤ 3 **OR** axis LOS.  
**Axis LOS (AD default):** same row or same col; clear of solid / breakable walls between (reuse existing ricochet/LOS or arena line-of-sight helper if present; else implement clear axis scan). Net with opponent in sight: +0.01 − 0.02 = **−0.01**. No opponent in sight: **+0.01**.

### Term M' — Star scale
| Signal | Was (v8.11) | v8.12 |
|--------|-------------|-------|
| Star pickup (move) | +2 | **+6** (3×) |
| Ability active per star | +2 | **+6** (AD default: same star rule, scale all star terms) |
| Move half-share per active star | +1 | **+3** |
| Ability active per kill / move half | +3 / +1.5 | **unchanged** |

### Term P' — Dynamic path α/β (Δ-distance only; no mid-zero; no wave cap)
Open-tile BFS length to **live star**, else map center. Pay only on Δ.

**Locked AD formula:** `d` = path length **after** the step; `d_max` = documented fixed bound (prefer existing map path diameter const, else 40); `u = clip(d / d_max, 0, 1)`.

```
α(d) = α0 · exp(γ · (1 − u))   # exp↑ as d → 0 (toward live star)
β(d) = β0 · exp(γ · u)         # exp↓ as d → 0
α0 = 0.04, β0 = 0.06, γ = 1.0
```

Do **not** reintroduce mid-zero β dial or path wave cap.

### Term C' — Curriculum 40k + LR re-warm (4k / 28k / 8k)
| Block | Rounds | Mode |
|-------|--------|------|
| Path-warm | 0–4k | reuse v8.10/v8.11 path-warm / elevated path sheet if present; else elevate path α0/β0 only for this block and document |
| Standard | 4k–32k | nets-only (no teachers) |
| Teachers | 32k–40k | v5 + v6 + nets (same late mix as v8.11 late) |

**LR re-warm every 4k:** reset LR schedule / warm LR only — **no** weight reset, **no** optimizer-state reset.

`--curriculum v812` for this sheet; keep `v811` / `v810` / `v89` ablations.

## HARD-BLOCK gates (AD before PA land)
1. Break +0.01; −0.02 when opponent in sight (Chebyshev≤3 ∨ axis LOS); unit tests sign/trigger/opposite.
2. Star pickup +6; active star +6; move share +3; kill additives unchanged.
3. Path: Δ-only; dynamic α/β per locked formula; mid-zero unused; no wave cap.
4. Curriculum 40k (4k/28k/8k) + LR re-warm every 4k without weight/opt reset.
5. v8.11 trunks / ability-on / repair force / three GAE / sample cadence / tip late-block preserved.
6. `python3 -m unittest tank.v8.tests.test_v8` exit 0.
7. Docs: `docs/tank/v8/INTENT_v8_12.md`, update TRAINING.md / REPORT.md why/what citing LIVE dig (mean 0.208, 4ths×5, break farm, stars 1 vs 99).

## Success
Draft PR into `train/tank-v8.11` @ `802f1d43`. AD HARD-BLOCK → PA land `train/tank-v8.12` → Jacky cold `--full` → Expert soft-watch. Tip late TEST only. **No MAIN tip.**

## AD implementation notes (closed forms the lock left open)

These do not change the locked dials. They record the defaults used where the lock said "prefer existing" or "else elevate".

- **`d_max = 40`.** There is no named map-path diameter constant. `PATH_FAR` is `2 * MAP_SIZE` (42) and is the unreachable-cell sentinel, not a diameter. The 21-map corner-to-corner Manhattan span is 40, which is the lock's fallback. `u = clip(d / 40, 0, 1)`. A distance of `PATH_FAR` clips to `u = 1`.
- **Path-warm elevates α0/β0 only, four times, then anneals.** v8.11 has no elevated path sheet. v8.10's elevated sheet is the flat dial plus the mid-zero scale and the ±1 wave cap, which this cut does not bring back. Warm round 1 uses α0 = 0.16 and β0 = 0.24 (4 × 0.04 / 0.06, the same multiple v8.10 used). They anneal linearly to 0.04 / 0.06 by round 4000 and stay there. γ = 1 and `d_max` = 40 do not move. The exp formula stays on every round. No mid-zero. No wave cap.
- **LR.** Path-warm keeps the v8.10/v8.11 warm Adam peak 5e-3 and floor 5e-4. Nets-only cold-starts the train schedule (`--lr` 1e-3 to `--lr-end` 1e-4). Late stays on that train schedule. Every 4000-round block re-warms the learning rate (50-round linear ramp, then cosine). The first block of each schedule enters at LR 0. A later block enters at the previous block's last LR. Weights are not reset. Adam moments are not reset. The same optimizer objects run the whole way.
- **Sight timing.** "In sight" is sampled when the tile breaks, before that cell is opened, so the wall being broken still blocks axis LOS. Chebyshev ≤ 3 does not look at the wall. A dead seat does not count. Cloak and grass do not hide a seat from this dial.
- **`--full` selects v812.** `--curriculum v811`, `v810`, and `v89` stay. v8.12 uses the v8.11 parallel trunks, ability-on, repair force, three GAE streams, sample cadence, materialized `train.sbatch`, and late-only tip. No `tip.json` is written by this change.
