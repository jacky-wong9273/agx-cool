# Tank v9 plan — sc2, DESIGN #1 only

**Status: sc2 and sc3 both FAIL, not live.** Live MAIN remains sc1, agx.cool tank version 8, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, file `tank/runscript.js`. The DESIGN #1 dig is `docs/tank/DIG_sc2.md`: early naked 110/800 against sc1 120/800 on stream `65_000_000` (half would be 60/800), place upper bound +0.063629, v7 upper bound −1.110. DESIGN #2 was then measured as sc3 (`docs/tank/DIG_sc3.md`): early naked 115/800, place upper bound +0.104879, prior skill on those deaths 115/115, v7 upper bound −1.112. Cast stacking stops. DESIGN #4 and weight-space stay closed. No tip.

Ask: Jacky GO 2026-11-07 ~21:29 HKT, plus the Tank Expert DESIGN note the same day. Soft pick: ship the measurement of **DESIGN #1 alone**. Stack DESIGN #2 only if that measurement still leaks early naked center deaths. Weight-space editing and CMA-ES stay deferred (DESIGN #5).

Evidence: `docs/tank/traces/2026-11-07_22hkt_v9_why.md` and `docs/tank/traces/2026-11-07_22hkt_v9/`.

## Problem

sc1 holds inside Euclidean 6 of center (`holdR` 6) and the ring-exit is off (`lowRetreatHp` 0). Casts require `skillCd === 0`, and a lined shot returns before the hp cast.

On 399 hash-verified sc1 matches the early-naked-center rate is **95/399**. The definition is the one in the 12:40, 16:24, and 20:31 weak-round notes: first death, last-alive tick &lt; 400, hp 1, `shieldHp` 0, stars 0, Chebyshev ≤ 4 from `[10, 10]`.

The window that prompted the ask, 48 matches created from `2026-11-07T08:20:28.538592Z` until `2026-11-07T12:20:20.850712Z`, is **9/48**. `skillCd` on those nine is 2–100 (mean 48.333), never 0. Place 1 in that window is 0/12. Place 4 is 4/13, mean stars 2.231 against place 1’s 9.833. The same parser reproduces the stored 20:31 rows on 50/50 checks (flag, place, sha256, tick, `skillCd`, cell, hp).

The four matches since that ledger (`2026-11-07T12:30:26.062688Z` through `734d10bb` at `14:15:11Z`) add **4/21**, again with `skillCd` never 0 and place 1 at 0/1. Decision faults on the 399 are 0. Outcome faults are 0.

Place across the 399:

| Place | n | Early naked | Mean stars | Mean stars if not early |
| --- | ---: | ---: | ---: | ---: |
| 1 | 106 | 11 | 8.019 | 8.295 (n=95) |
| 4 | 79 | 30 | 2.241 | 2.796 (n=49) |

Early matches finish mean place 2.853 and mean stars 3.463. Other matches finish mean place 2.266 and mean stars 5.763. Last place stays star-short after the early deaths are set aside (place 4 without the pattern: 2.796 stars, n=49). That residual is why DESIGN #4 stays queued. DESIGN #1 is first because the early death is concentrated in places 3 and 4 (32/110 and 30/79), and the place-4 matches that open this way finish at 1.333 mean stars (n=30).

## What to change (DESIGN #1)

Candidate file, on the dig branch, not in this plan: `tank/scripted/candidates/sc2.js`. Build it from the current `tank/runscript.js` bytes (the live sc1 file). Speech `"sc2"`. Leave `lowRetreatHp` at 0 so the existing block, which retreats after stars as well, stays off.

Insert one block after bomb escape and dodge, and before `shootIfLined`:

- Predicate: `hp <= 1`, shield effect down, `skillCd > 0`, `stars === 0`.
- If a repair kit is in `takeKit` range, take it (the existing helper).
- Otherwise path to a cell with Chebyshev **&gt; 4** from `floor(center)` that is not on a rival line inside 8. If the current cell is already that kind of cell, `aimOrWait`.
- Do not require a rival inside `retreatR`. `retreatR` stays 3.284 in `P` for a later experiment. This block does not read it.

Why this shape, from the 95:

- 94/95 were already inside Chebyshev 4 at the first hp 1 of that life. 0/95 crossed into the ring while already naked. The exit is the part that matches the traces. A refuse-to-enter check would have seen no crossing to refuse.
- 94/95 had already issued a `skill` command earlier that life, and only 10/95 had `skillCd === 0` on a later naked ring decision. The shield was spent before the death. DESIGN #2 (pre-cast on approach) has nothing to cast on most of these lives. It stays stacked behind #1.
- A literal `lowRetreatHp = 1` also retreats when stars are already banked. 239/245 first deaths that are hp 1, shield down, skill on cooldown, and inside the ring, but outside this definition, already have stars, including 76 place-1 matches. Those are the deaths wins also take.
- The same literal block requires a rival within 3.284. `47e21603` (one of the 20:31 nine) had no rival cell, so that block would not have run.
- Safe cells in the current block are Chebyshev &gt; 3. Six of the 95 died at Chebyshev 4, so a stop on that ring is still an early naked death. The 20:31 nine are all Chebyshev ≤ 3. The exit used here clears Chebyshev 4.
- 29/95 last commands are `fire` or `aim fire`. `shootIfLined` returns before today’s retreat block, so those decisions would still shoot. The new block sits above the shot.
- Repair was visible on the last life row in 13/95, and in 2/9 of the 20:31 window. DESIGN #3 (kit-first while naked at 1 hp) is the `takeKit` line inside this block. It is not a separate candidate.

On the 20:31 nine, ticks from first hp 1 to the death are 0, 0, 2, 4, 4, 6, 8, 19, 19. Across 95 the median is 8, and 49/95 die within 8 ticks. The exit has that interval and no longer warning. Eligibility is not survival. The offline gate below is what decides whether the exit actually cuts the death.

## What stays off this dig

| DESIGN | Disposition |
| --- | --- |
| #1 cooldown exit while stars are 0 | This candidate. |
| #2 center pre-cast on approach | Second dig only if #1’s early-naked rate stays above half of sc1. |
| #3 kit-first while naked at 1 hp | Inside #1 via `takeKit`. No separate file. |
| #4 starRace / hold retune | Only after #1–#3 have passed place and place-4 stars are still short by the soft bar. The 49 place-4 matches without an early naked death average 2.796 stars. |
| #5 weight-space / CMA-ES | Deferred until Jacky asks Claude. |

`approachR` stays 0. `holdR` stays 6 for lives that already have a star or have hp above 1. Poker stays untouched.

## Offline measurement

Tooling is `tank/scripted` at `33e31710` (`evaluate.py`, `harness.py`, the frozen engine). That package is not on `main`. The dig branch carries it and the two candidate files. It leaves `tank/runscript.js` as sc1 until a later tip-go.

Seeds are the DIG sc1 paired stream, which the tuner never used for the final pick:

```text
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc2.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 200 --min-seeds 200 --seed-base 65000000
```

`65_000_000` is `PAIRED_SEED_BASE` in `evaluate.py`. Each seed is four rotations. The SE unit is the seed. `z` is the harness constant `V812A_PICK_Z` (1.645), same as DIG sc1.

`evaluate.py` reports place, stars, kills, deaths, and errors. It does not report early naked center. The dig adds a counter on the candidate seat and the reference seat, using the same definition as the traces: walk that seat’s observations, take the last one before `me.deaths` increases, and flag the match when that observation has tick &lt; 400, hp 1, `shieldHp` 0, stars 0, and Chebyshev ≤ 4 from cell `[10, 10]`. Rate = flagged matches / matches. Apply it to both seats on the same seeds.

Also run the frozen v7 gate sc1 already passed, with sc2 in the candidate seat:

```text
python3 -m tank.scripted.evaluate gate \
  --cand tank/scripted/candidates/sc2.js \
  --seeds 200 --min-seeds 200 --seed-base 63000000
```

`63_000_000` is `HELDOUT_GATE_SEED_BASE`, the DIG sc1 final gate versus frozen v7.

### PASS (all of these)

- Early-naked rate of sc2 ≤ half the early-naked rate of sc1 on the same ≥ 200 paired seeds.
- Mean place of sc2 ≤ mean place of sc1, and the upper bound of (sc2 place − sc1 place) ≤ 0.
- Harness `errors` sum to 0 on sc2.
- Versus frozen v7 on stream `63_000_000`: upper bound of (sc2 place − v7 place) &lt; 0, the same bar sc1 passed (sc1’s published upper bound on that stream was −1.136).

### Soft

Place-4 mean stars of sc2 are at most 0.5 below place-4 mean stars of sc1 on the paired stream. Missing this soft bar does not by itself authorize a starRace edit. It schedules DESIGN #4 only after #1–#3 have otherwise passed.

### FAIL (any one kills the candidate)

- Mean place of sc2 is worse than sc1 by ≥ 0.15.
- Median stars of sc2 are at least 2 below median stars of sc1.
- Early-naked rate of sc2 is above half of sc1’s rate on that stream (unchanged, or not cut enough).
- The v7 gate upper bound is ≥ 0.
- Any harness error.

A fail stops the candidate. DESIGN #2 is opened only for the early-rate fail, as a new offline file (`sc3`), still without a post. A place fail does not get a second knob in the same dig.

## TEST, then MAIN

Optional TEST, only after the offline PASS, and only on a separate Jacky tip-go for the TEST key. Entry `testing-jw2`. One block of at least 50 rated matches of `sc2.js`, compared with `tank.scripted.live.rate` against a preceding sc1 block on that entry or, if sc1 was never on TEST, against the frozen MAIN sc1 window of 50. Pass the TEST block when the sc2 point rating is above the sc1 block and the one-sided 90% lower bound of (sc2 − sc1) is above 0, with decision faults 0 and outcome faults 0. sc1 itself skipped TEST on Jacky’s MAIN tip-go. This plan does not assume that skip for v9.

MAIN is a further tip-go. It is the first time `tank/runscript.js` may be replaced, and the replacement is the exact `sc2.js` bytes. Poker is not in the post. `./scripts/submit.sh tank` uses the MAIN key. Pre-register the keep rule before that post:

- Window: succeeded rated MAIN jobs for `jacky-wong9273` whose assigned version is the sc2 confirm (`effective: next_round`; drop the in-flight sc1 round). Score at 50 matches.
- Control: the last 50 rated sc1 matches before the switch, source hash `ea180f6d…`.
- v7 control: the frozen block `b2f7cad3` `2026-11-06T00:55:03.223805Z` through `6d317fa3` `2026-11-06T05:00:03.028690Z`.
- Tool: `tank.scripted.live.rate` arithmetic from `33e31710` (scale grid 50..2000 step 25, rating grid 0..4500 step 10, 300 bootstraps, isolated seeds 7 and 11).
- Keep sc2 when its point rating is above the sc1 block and the one-sided 90% lower bound of (sc2 − sc1) is above 0 on both seeds, and the point rating is also above the v7 block.
- Roll back to the sc1 bytes (sha256 `ea180f6d…`, today’s `tank/runscript.js`) when the sc2 point rating is below sc1 and the lower bound of (sc1 − sc2) is above 0 on both seeds.
- Roll back to `tank/v7_control.js` (sha256 `2ed1c7b4cbe94a9be677246ef62ac90d67b5102578cef0376e99a5cce9d5fa11`) when the sc2 point rating is also below v7 and the lower bound of (v7 − sc2) is above 0 on both seeds.
- A decision fault, an outcome fault, or a source hash other than the posted sc2 hash on a succeeded MAIN export in the window rolls back to the sc1 bytes on the same day.

Until that tip-go, the live keep rule stays the one in `docs/tank/traces/2026-11-07_20hkt_keep.json`: sc1 stays while fresh windows do not fall through v7.

## How MODEL.md and REPORT.md move

This plan’s edits are labeled proposed. The current-model section still names version 8 and `ea180f6d…`.

After the offline dig, append the paired table (place delta, SE, upper bound, early-naked rates, star medians, errors) under the proposed v9 section. A fail records the kill and leaves the current model on sc1.

After a MAIN tip-go and confirm, the current-model section becomes sc2 / version 9 with the new sha256, and sc1 moves to the history table as the previous live file. REPORT gains a why/what/results entry with the admission ids. That entry does not exist yet.

## Jacky decision this plan asks for

Run the offline sc2 dig above. Keep the live tip on sc1. Do not stack DESIGN #2 until that dig’s early-naked rate misses the half bar.
