# Tank dig sc1 — tuned scripted controller (not a tip)

**Status (2026-11-05):** CPU-only build of the path in [OPINION_v8_fresh.md](OPINION_v8_fresh.md). Nothing was posted. MAIN, `tip.json`, and `tank/runscript.js` are untouched. The TEST candidates are built and checked; posting them waits on Jacky's tip-go ([TIP_PATH_sc1.md](TIP_PATH_sc1.md)).

**Result.** The tuned controller `sc1` clears every offline bar of the opinion on seed streams the tuner never saw:

| Check (sim, paired seeds × 4 rotations) | Seeds | Δ place | SE | Upper bound | Bar |
| --- | ---: | ---: | ---: | ---: | --- |
| `sc1` vs frozen MAIN v7 (`gate_v7` design, untouched stream) | 200 | **−1.211** | 0.046 | −1.136 | pass (< 0) |
| stock `controller.js` vs v7, same seeds | 200 | −0.571 | 0.053 | −0.484 | pass |
| `sc1` vs stock `controller.js`, mixture tables | 200 | **−0.818** | 0.047 | −0.740 | pass (< 0) |
| `sc1` vs v7, worst table type (field) | 69 | −0.906 | 0.083 | — | pass (no type worse than +0.10) |
| `sc1` vs controller, a leave-out bot at every table | 100 | −0.625 | 0.053 | −0.538 | pass |

`sc1` projects to 0.51 s of the 10 s seat budget in the worst recorded seat, with 0 throws. In an 8-bot round robin it places 1.34, against controller 2.01, v6 2.24, v5 2.32, and v7 2.45. These are simulator numbers. Whether they transfer to the live tier is what the TEST blocks in [TIP_PATH_sc1.md](TIP_PATH_sc1.md) measure, and nothing has been posted.

`tank/runscript.js` on `main` (`1c8454a`) is the v8.6 `net_08` TEST file, sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`, not MAIN v7 (`f3cc65aa…`). See §7.

## 1. Why

The opinion found that the stock official `controller.js` beats MAIN v7 in the platform sim (Δ −0.54 places, 200 paired seeds). Controller-greeting seats also beat v7 live. It recommended a scripted controller whose thresholds are set by derivative-free search on simulated place, against a pool shaped like the live field, with no reward shaping, no net, and no GPU. This dig builds that path and measures it.

## 2. What was built

Everything is under `tank/scripted/`. It is a package that imports nothing from the trainer trees.

| Piece | File | What it does |
| --- | --- | --- |
| Frozen instrument | `engine/` | v8.12a platform engine from `train/tank-v8.12@561ba1d`, byte copies except the import path ([PROVENANCE](../../tank/scripted/engine/PROVENANCE.md), hashes in `FROZEN.json`) |
| Field bots | `bots/` | frozen v5, v6, v7 (MAIN `f3cc65aa…`), edge, hunter; rusher, sniper, ambusher, and controller come from `tank/baselines/` |
| Match runner | `harness.py`, `bridge.js` | one 4-seat platform match, 1200 ticks, first-call loadout, `fallback_act`, `sanitize_commands`; a worker pool |
| Freeze check | `freeze_check.py` | replays gate tables through the trainer's `play_round` and the harness and requires identical outcomes |
| Parameterized controller | `sc.js`, `params.py` | `controller.js` with 24 thresholds lifted into one `P` block, plus 11 v5–v7 pieces as default-off modules; the search space and its unit-cube encoding |
| Call checks | `callcheck.js`, `checks.py` | reply parity of two modules on recorded observations; QuickJS CPU projection against the platform budget |
| Pool | `pool.py` | roster and table mixture shaped like the live sample; two leave-out bots |
| Tuner | `tune.py`, `cmaes.py` | one-knob screen; CMA-ES on mean simulated place |
| Gates | `evaluate.py` | `gate_v7` design vs frozen v7; paired vs any reference by table kind and opponent; leave-out tables; round robin |
| TEST files | `build.py` | renders `controller_transfer.js`, `v7_control.js`, `v7_control_end.js`, `sc1.js` and a manifest of hashes and checks |
| TEST poster | `post.py` | dry run by default; posts one manifest file to TEST only with `TIP_GO=<sha12>`; never MAIN |
| Live measure | `live.py` | read-only public jobs and board fetch; tier-adjusted rating per block with a one-sided bound on block differences |
| Tests | `tests/test_scripted.py` | frozen hashes, params round trip, CMA on a sphere, sc = controller parity, render parity, budget, seeded replay; the trainer freeze check when `TANK_V812_TREE` is set |

### 2a. The instrument

The harness reproduces the held-eval path of the v8.12 trainer for scripted seats: the platform engine, the 32 recorded platform maps, platform shell rules, and 1200 ticks. The match seed is `Random(src).randrange(1 << 30)`. Every seat starts on shield and takes its module's first-call `loadout`. A reply that throws or has no commands becomes one wait. The reward sheet is `place_only` and does not touch physics or standings.

There is one intended difference from the trainer. Each seat's `Math.random` is seeded from (match seed, seat), so rusher, sniper, and ambusher replay exactly. The trainer left them unseeded, so their matches never replayed there.

**Freeze check.** The harness was run against the trainer's `play_round` on the gate tables (A, B, and 1v3), seed base 61,000,000:

| Candidate seat | Seeds | Matches | Identical |
| --- | ---: | ---: | ---: |
| controller | 25 | 300 | 300 |
| edge (pierce) | 6 | 72 | 72 |
| hunter (boost) | 6 | 72 | 72 |

"Identical" means the same match seed, and the same place, score, stars, kills, deaths, lives, shots, final hp, alive ticks, and loadout for all four seats. On the trainer's own path, edge played on pierce and hunter on boost. So the gate applies native loadouts, which corrects the opinion's §1c note.

**The opinion's gate, reproduced on the harness.** Controller vs v7 on seeds 61,000,000 + 0…199 gives Δ −0.53625, SE 0.05026, upper bound −0.4536, and 1.8975 ± 0.0483 against three v7s. Those are the same numbers as the opinion's trainer run (−0.536, 0.050, 1.90 ± 0.05). Per rotation: −0.49, −0.655, −0.545, −0.455.

Throughput on this 4-core VM is about 8 gate matches/s and 12 mixture matches/s. Node runs the bots and dominates the cost.

### 2b. `sc.js`, the parameterized controller

At its defaults, `sc.js` gives the same reply as `tank/baselines/controller.js` on every recorded call. The parity check below covers controller's own trajectories and v7's. The decision order is controller's, with each module inserted where its v5–v7 original acted:

greet → shield on threat → escape bombs → dodge → (no-trade window) fire → shield on hp or on a lined rival → (low-hp retreat) → (kit before star) → star (cap, race) → (step off a line) → kit → crate → approach a firing line → hold the center (covered wait) → aim and wait.

| Group | Knob | Default (= controller) | Search range |
| --- | --- | --- | --- |
| core | `threatLook`: shell lookahead (half-cell steps) | 8 | 2–14 |
| core | `threatR`: incoming radius | 0.6 | 0.3–1 |
| core | `skillOnThreat`: shield on incoming shell | on | off / on |
| core | `skillHp`: shield at hp ≤ | 2 | 0–3 |
| core | `skillRivalD`: ... with a rival within | none | 1–12 or none |
| core | `oneCast`: one cast per call | off | off / on |
| core | `dodge`: sidestep incoming shell | on | off / on |
| core | `dodgeShielded`: dodge while shielded | off | off / on |
| core | `fireRange`: fire range | 7 | 2–12 |
| core | `fireCdMax`: fire when fireCd ≤ | 1 | 0–4 |
| core | `fireAmmoMin`: fire when ammo ≥ | 1 | 1–3 |
| core | `skipGuarded`: skip spawn-guarded targets | off | off / on |
| core | `skipShielded`: skip shielded targets | off | off / on |
| core | `starSteps`: star route cap | none | 4–40 or none |
| core | `repairHp`: kit at hp ≤ | 2 | 0–3 |
| core | `repairSteps`: kit route cap | none | 2–30 or none |
| core | `ammoAt`: crate at ammo ≤ | 2 | 0–3 |
| core | `ammoSteps`: crate route cap | none | 2–30 or none |
| core | `approachR`: approach a firing line within | 6 | 0–12 |
| core | `approachCenterR`: ... on cells within this of center | 4 | 1–10 |
| core | `approachHpMin`: ... at hp ≥ | 0 | 0–3 |
| core | `holdR`: center hold radius | 2.5 | 0.5–6 |
| core | `waitTicks`: idle wait | 2 | 1–4 |
| core | `stride`: route cells per call | 1 | 1–3 |
| module | `skillLineR`: shield when a lined rival is within | 0 (off) | 0–8 |
| module | `hitFloor`: v5–v7 hit-table floor (scale) | 0 (off) | 0–2 |
| module | `earlyNoTrade`: no unshielded shot until tick | 0 (off) | 0–200 |
| module | `starRace`: skip a star a rival wins | off | off / on |
| module | `starRaceMargin`: ... race margin | 0 | −2 to 6 |
| module | `repairFirstHp`: kit before star at hp ≤ | 0 (off) | 0–2 |
| module | `turnAware`: turn-aware routing | off | off / on |
| module | `lineStep`: step off a rival line within | 0 (off) | 0–8 |
| module | `lowRetreatHp`: low-hp retreat at hp ≤ | 0 (off) | 0–2 |
| module | `retreatR`: ... rival within | 4 | 1–8 |
| module | `coverWait`: covered wait cell in the hold | off | off / on |

The defaults are exactly controller's constants. For example, controller shoots a lined rival within 7 when `fireCd <= 1`, shields on any shell projected within 0.6 over 8 half-steps or at hp ≤ 2 with a rival in sight, and holds within 2.5 of the center. Modules are off at their defaults. Their sources in the v5–v7 headers:

- `turnAware`: the v5–v7 route cost (3 ticks per straight cell, plus turns).
- `hitFloor`: the v5–v7 measured hit table.
- `skillLineR`: v5's shield on contact (`SHIELD_RANGE` 5).
- `repairFirstHp`: v6 D1, a kit instead of the star at 1 hp.
- `lineStep`: v6/v7 D2, stepping off a close line after the shield drops.
- `coverWait`: v6's waiting cell that minimizes open lines.
- `earlyNoTrade`: v7's no unshielded shot on ticks 0–120.
- `lowRetreatHp`/`retreatR`: v7's ring exit at 1 hp.
- `starRace`: new here; it skips a star that a rival reaches first.

### 2c. The pool

The 2026-11-05 live sample (348 seats in 90 public replays) is 86% shield. 59% of all seats are silent custom shield bots, and 10% speak the controller greeting. Boost is 6%, repair 3%, cloak 3%, and pierce 2%. Each tuning table is the candidate plus three opponents drawn by table type:

| Type | Share | Opponents |
| --- | ---: | --- |
| tier | 35% | v7, v6, v5 (our own tier: silent shield star farmers) |
| ctrl | 30% | three of: controller ×2, `ctrl_tight`, `ctrl_wide`, `ctrl_turtle`, `ctrl_route` |
| field | 35% | three by weight: v5/v6/v7 0.13 each, controller 0.12, each `ctrl_*` 0.05, rusher 0.08, hunter 0.06, sniper 0.06, ambusher 0.05, edge 0.04 |

The four `ctrl_*` bots are `sc.js` with fixed off-default values, fixed before any tuning: `ctrl_tight` {fireRange 5, approachR 4, holdR 2}, `ctrl_wide` {10, 9, 4}, `ctrl_turtle` {approachR 0, skillHp 3, repairHp 3}, and `ctrl_route` {turnAware, stride 2}. They stand in for modified controller copies. The opinion proposed 40/30/30 (field/ctrl/tier), and this run uses 35/30/35. The difference is small. With the leave-out bots removed, field tables draw v5–v7 and the controller family at 78% of their weight. So under either split about 92% of opponent seats are those shield bots, close to the live 86% shield share. Ambusher and edge are leave-out bots and never enter a tuning table. The gates report tables with them separately.

### 2d. The tuner

Fitness is the candidate's mean place (1 is best, 4 is worst) over the generation's tables, with each table played once at a random seat. Nothing else enters: no stars, kills, or shaping terms.

- `screen`: every one-knob move in a fixed list of 45, plus stock controller, all on the same 96 tables (paired).
- `cma`: CMA-ES (μ/μ_w, λ) in the unit cube of the 35 knobs, starting at the controller defaults. Defaults: σ₀ 0.2, λ 14, 80 fresh tables per generation, 36 generations. All λ candidates, the current mean, and stock controller play the same tables, so the per-generation "mean − controller" track is paired. Out-of-cube points are clipped and charged the squared distance. Seeds 70,000,000 + 10,000 × generation.

### 2e. The gates and seed streams

| Stream | Seed base | Used by |
| --- | ---: | --- |
| opinion gate (`gate_v7`) | 61,000,000 | reproduction of the opinion's controller vs v7 |
| final gate vs v7 | 63,000,000 | the picked candidate and stock controller, once |
| validation | 64,000,000 | choosing among tuned candidates |
| paired vs controller / vs v7 | 65,000,000 | final paired comparisons by table type and opponent |
| leave-out tables | 66,000,000 | a leave-out bot in every table |
| ablation | 68,000,000 | reverting one tuned knob at a time |
| screen | 69,000,000 | one-knob screen |
| tuning | 70,000,000 + | CMA-ES generations |
| round robin | 71,000,000 | every 4-of-8 table |
| call recording | 91,000,000 + | parity, budget, and build checks |

The gate is the `gate_v7` design. For seed s and rotation r, A = rotate([cand, v7, v5, v6], r) and B = rotate([v7′, v7, v5, v6], r) share a match seed, and Δ = place_A(cand) − place_B(v7′). The SE unit is the seed (the mean over its 4 rotations), z = 1.645, and a pass needs at least 200 seeds and an upper bound below 0. Paired comparisons against a reference use the same design on mixture tables.

## 3. Results

All numbers are simulated place (1 is best, 4 is worst). Δ is candidate minus reference, so negative is better. Every source file is in `traces/sc1_2026-11-05.json`.

### 3a. Parity and budget

- `sc.js` at its defaults vs `controller.js` on controller's own trajectories: 30 matches, 6,812 calls, **0 mismatches**, 0 throws. The tests also replay v7 trajectories through both.
- `sc1.js` in QuickJS over 24 recorded matches (8,526 calls): worst seat **0.51 s** projected (× 3.2 × 1.5) of the 10 s budget, 0.45 s at the 600-call ceiling, slowest call 3.4 ms local (16 ms projected, limit 200 ms), and 0 throws.

### 3b. One-knob screen (96 shared tables)

Stock controller placed 2.31 on these tables. Each row moves one knob off the controller value:

| Move | Δ place | SE |
| --- | ---: | ---: |
| `dodge` off | −0.458 | 0.135 |
| `approachR` 6 → 0 (never walk onto a firing line) | −0.344 | 0.125 |
| `skillLineR` 0 → 4 (shield when a lined rival is within 4) | −0.323 | 0.123 |
| `starSteps` none → 12 | −0.177 | 0.076 |
| `repairFirstHp` 0 → 1 | −0.177 | 0.080 |
| `skillRivalD` none → 4 | −0.135 | 0.041 |
| … 36 other moves, all within ±2 SE … | | |
| `waitTicks` 2 → 4 | +0.094 | 0.039 |
| `stride` 1 → 2 | +0.260 | 0.134 |
| `skipShielded` on | +0.333 | 0.137 |

Combining the six moves at or below −2 SE gives the `screen6` candidate in §3d.

### 3c. CMA-ES

36 generations × (14 candidates + mean + controller) × 80 tables = 46,080 matches in 68 minutes. σ went from 0.20 to 0.10. On each generation's fresh tables, the paired "mean − controller" averaged −0.26 over generations 0–5, −0.50 over 12–17, and −0.66 over 30–35. Over the last six generations the mean placed 1.51 against controller's 2.17, with 0 errors. The per-generation history (with the mean's parameters) is in the trace.

### 3d. Picking the candidate (validation stream 64,000,000; 150 seeds × 4 rotations; paired vs controller)

| Candidate | Δ vs controller | SE | tier | ctrl | field |
| --- | ---: | ---: | ---: | ---: | ---: |
| **CMA-ES mean, generation 36 → `sc1`** | **−0.730** | 0.046 | −0.69 | −0.84 | −0.67 |
| CMA-ES mean, generation 18 | −0.515 | 0.050 | −0.44 | −0.67 | −0.45 |
| `screen6` (the six screen moves combined) | −0.525 | 0.055 | −0.51 | −0.55 | −0.52 |

The pick rule, fixed before the run, was the lowest Δ with 0 errors. The final gates below ran once, on streams no candidate had touched.

### 3e. Final gates

**vs frozen v7 (`gate_v7` design, stream 63,000,000, 200 seeds × 4 rotations):**

| | Place | Stars | Kills | Deaths | Lives left |
| --- | ---: | ---: | ---: | ---: | ---: |
| `sc1` in the candidate seat | **1.413** | 4.29 | 4.33 | 1.02 | 1.98 |
| v7′ in the same seat | 2.624 | 3.45 | 2.54 | 2.67 | 0.33 |
| stock controller in the candidate seat (its own run) | 2.053 | 3.92 | 3.34 | 2.03 | 0.97 |

- `sc1`: Δ −1.211, SE 0.046, upper bound −1.136, **pass**. Per rotation: −1.285, −1.275, −1.270, −1.015. Against three v7s: 1.448 ± 0.035.
- Stock controller: Δ −0.571, SE 0.053, upper bound −0.484, pass. Against three v7s: 1.90.

**Paired on mixture tables (stream 65,000,000, 200 seeds × 4 rotations, leave-out bots allowed):**

| Table type | Seeds | `sc1` − controller | `sc1` − v7 |
| --- | ---: | ---: | ---: |
| tier [v7, v6, v5] | 71 | −0.690 ± 0.077 | −1.278 ± 0.081 |
| ctrl (controller family) | 60 | −1.050 ± 0.088 | −1.225 ± 0.093 |
| field | 69 | −0.746 ± 0.075 | −0.906 ± 0.083 |
| **all** | 200 | **−0.818 ± 0.047** (upper bound −0.740) | **−1.134 ± 0.050** |

On these tables `sc1` took 5.75 stars, 4.03 kills, and 1.32 deaths per match. Controller in the same seat took 4.17, 2.97, and 2.32. Against controller, every opponent's tables are negative. The weakest are sniper (−0.39 ± 0.14, 9 seeds), edge (−0.63 ± 0.17, 6), ambusher (−0.65 ± 0.14, 13), and hunter (−0.66 ± 0.16, 14). The strongest is `ctrl_turtle` (−1.18 ± 0.10, 44).

**Leave-out tables (stream 66,000,000, 100 seeds × 4 rotations):** ambusher or edge sits in every table, and the tuner never saw either. `sc1` − controller is −0.625 ± 0.053 (upper bound −0.538). On ambusher tables it is −0.59 ± 0.08 (55 seeds), and on edge tables −0.68 ± 0.08 (47).

**Round robin (every 4-of-8 table, 6 seeds × 4 rotations, 1,680 matches, native loadouts, stream 71,000,000):**

| Bot | Place | SE | Stars | Kills | Deaths |
| --- | ---: | ---: | ---: | ---: | ---: |
| **sc1** | **1.344** | 0.022 | 6.61 | 4.23 | 1.38 |
| controller | 2.005 | 0.033 | 5.53 | 2.96 | 2.47 |
| v6 | 2.237 | 0.036 | 5.51 | 2.49 | 2.74 |
| v5 | 2.317 | 0.036 | 5.40 | 2.18 | 2.79 |
| v7 | 2.449 | 0.037 | 5.09 | 2.12 | 2.76 |
| rusher | 3.013 | 0.031 | 0.87 | 2.55 | 2.88 |
| sniper | 3.139 | 0.029 | 1.21 | 2.13 | 2.85 |
| ambusher | 3.496 | 0.024 | 0.29 | 1.64 | 2.64 |

The order of the other seven matches the opinion's round robin.

### 3f. Ablation (stream 68,000,000, 96 tables)

Each tuned knob was reverted to its controller value alone and played paired against `sc1`. Controller itself was +0.573 ± 0.140 behind on these tables. No single revert explains that gap: the largest costs are `approachR` back to 6 (+0.15 ± 0.14), `holdR` back to 2.5 (+0.15 ± 0.12), and `oneCast` off (+0.05 ± 0.03). Everything else is within ±0.12, so the gain comes from the combination. Two reverts look slightly better than `sc1`, but inside the noise: `ammoAt` back to 2 (−0.12 ± 0.10) and `dodgeShielded` off (−0.12 ± 0.07). They are candidates for a later dig, not a reason to edit `sc1` after the final gates.

## 4. What `sc1` does differently from controller

The full values are in [`traces/sc1_params.json`](traces/sc1_params.json). In words:

- **Posture.** It never walks onto a rival's firing line (`approachR` 0). It holds anywhere within 6 of the center instead of 2.5, and in the hold it steps to a cell no visible rival has a line onto (`coverWait`). Routes are turn-aware.
- **Fire.** Range is 8.4 (was 7). It queues a shot when `fireCd <= 2` (was 1). It skips shots below 0.58 × the v7 hit-table floor. It holds unshielded fire until tick 21.
- **Shield.** It looks 14 half-steps ahead for shells (was 8) with a tighter 0.45 radius (was 0.6). It casts at hp 1 (was 2) with a rival within 9.4, or when a rival within 2 has a clear line. It queues one cast per call and dodges even while shielded.
- **Pickups.** It takes stars within 27 route cells and kits within 16 (both were unlimited), restocks ammo at 1 shell (was 2), and takes a kit before a star at 1 hp.
- **Inert.** `approachCenterR` and `approachHpMin` do nothing with `approachR` 0. `starRaceMargin` does nothing with `starRace` off, and `retreatR` does nothing with `lowRetreatHp` off. `skillRivalD` 9.4 measured 0.000 in the ablation.

It dies about once per match where v7 dies 2.7 times, and it ends with about 2 lives where v7 ends with 0.3. That matches the opinion's reading of v7's live losses: it lost the fights, not only the stars.

## 5. Verdict, risks, and deviations

**Offline bar (opinion §2): all three pass.** (1) Upper bound vs v7 is −1.136 < 0. (2) Upper bound vs stock controller is −0.740 < 0, so the tuned file, not the template, is the candidate. (3) The worst table type vs v7 is field at −0.906, so no type is worse than +0.10. The budget is 0.51 s, under the 3 s bar, with 0 throws.

**Risks:**

- **Pool mismatch.** The gain is mostly a posture change (wide hold, no approach, patient fire). It is measured against our own star farmers, the official baselines, and four guessed controller variants. A live field of equally patient bots could blunt it. The weakest opponent results are against sniper and edge, the two pierce bots, on few seeds. They point the same way. The TEST transfer block exists to check the sim's direction on the live tier before the tuned file is trusted.
- **Selection.** Three candidates were compared on the validation stream, and the final gates used fresh streams once. The ablation stream was used after the gates, only to explain `sc1`, not to change it.
- **TEST-tier compression and drift.** The A–B–C–A′ plan with a same-tier v7 control is the guard ([TIP_PATH_sc1.md](TIP_PATH_sc1.md)).

My P(beat v7 on LIVE TEST over 50+ matches), as defined in opinion §6, moves from about 0.65 to about 0.7. The candidate now clears the offline bar by measurement rather than by assumption. The sim-to-live transfer is still unmeasured, and it is the dominant term.

**Deviations from the opinion's plan:**

- Mixture 35/30/35 (tier/ctrl/field) instead of 30/30/40.
- 35 knobs (24 core + 11 modules) instead of about 25.
- CMA-ES λ = 14 on 80 tables per generation instead of 16 × 400. Rank noise stayed workable because all candidates share the generation's tables.
- `Math.random` is seeded per seat.
- A closing v7 control block (A′) was added to the TEST plan.
- The 3 s budget bar applies to new candidates. The unchanged v7 control files are held to the platform limits, since their 600-call projection is 4.5 s.

## 6. What is ready and what waits on tip-go

| Ready (this branch) | Waits on Jacky's tip-go |
| --- | --- |
| frozen instrument, freeze check, tests | TEST post of `v7_control.js`, then `controller_transfer.js` (transfer check) |
| `sc.js` + search space, screen, CMA-ES, ablation | TEST post of `sc1.js`, then `v7_control_end.js` |
| gates, validation, final numbers, traces | MAIN: the `tank/runscript.js` swap on `main`, `submit.sh`, the keep or rollback rule |
| four built TEST files + manifest; `post.py` dry run (refuses without `TIP_GO`) | |
| `live.py` read-only fetch and block rating (reproduces the opinion's 1750 / 1160) | |

## 7. `tank/runscript.js` identity (read-only)

| Ref | sha256 | Bytes | Identity |
| --- | --- | ---: | --- |
| `origin/main` `1c8454a`, last change `82cbdcb` (2026-10-18, "Land tank v8.6 net_08 best.js → tank/runscript.js (TEST tip)") | `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1` | 777,605 | **v8.6 `net_08` TEST net**, not v7 |
| `origin/seed/v8-v11-hybrid` | `e2a26cd7…` (same file) | 777,605 | same |
| MAIN v7 (agx version 7, posted from `922598a`) | `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719` | 38,272 | `tank/scripted/bots/v7.js` |

`./scripts/submit.sh tank` from `main` today would post the 0-star net to MAIN. Neither this branch nor this dig changes that file. There is no `tip.json` on `main` or on this seed.

## Reproduce

```bash
pip install --user numpy quickjs          # CPU only; node >= 18 on PATH
python3 -m unittest tank.scripted.tests.test_scripted -v
TANK_V812_TREE=/path/to/train-tank-v8.12 python3 -m tank.scripted.freeze_check --seeds 25
python3 -m tank.scripted.evaluate gate --cand controller --seeds 200 --one-v-three 100     # opinion numbers
python3 -m tank.scripted.tune screen --tables 96 --out runs/screen.json
python3 -m tank.scripted.tune cma --gens 36 --tables 80 --sigma 0.2 --out runs/cma
python3 -m tank.scripted.evaluate paired --cand params:runs/cma/final.json --cand-name cma36 --ref controller \
  --seeds 150 --min-seeds 150 --seed-base 64000000 --out runs/val_cma36.json                # validation (also cma18, screen6)
P=params:docs/tank/traces/sc1_params.json
python3 -m tank.scripted.evaluate gate   --cand $P --cand-name sc1 --seeds 200 --one-v-three 100 --seed-base 63000000
python3 -m tank.scripted.evaluate gate   --cand controller --seeds 200 --one-v-three 100 --seed-base 63000000
python3 -m tank.scripted.evaluate paired --cand $P --cand-name sc1 --ref controller --seeds 200 --seed-base 65000000
python3 -m tank.scripted.evaluate paired --cand $P --cand-name sc1 --ref v7 --seeds 200 --seed-base 65000000
python3 -m tank.scripted.evaluate paired --cand $P --cand-name sc1 --ref controller --seeds 100 --min-seeds 100 \
  --seed-base 66000000 --force-holdout
python3 -m tank.scripted.evaluate rr --bots "sc1=$P,controller,v5,v6,v7,rusher,sniper,ambusher" --seeds 6
python3 -m tank.scripted.tune ablate --params docs/tank/traces/sc1_params.json --tables 96 --seed-base 68000000 --out runs/ablate.json
python3 -m tank.scripted.build --tuned docs/tank/traces/sc1_params.json                    # TEST files + manifest
python3 -m tank.scripted.post sc1                                                         # dry run only
```
