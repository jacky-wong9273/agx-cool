# PLAN v8-B — Pure weight-space net, no rules layer (draft, 2026-11-05)

**Status:** draft plan for Jacky's review. Nothing here is implemented. No trainer, no simulator port, no GPU job, no `tip.json`.  
**Branch:** `train/tank-v8`, forked from `seed/v8-v11-hybrid` @ `140f1aea` (seed PR [#118](https://github.com/jacky-wong9273/agx-cool/pull/118), still open).  
**Tip:** none. `tank/runscript.js` is not edited (sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`). MAIN stays held.  
**Companions:** [PLAN_v8_A_hybrid.md](PLAN_v8_A_hybrid.md) (Expert hybrid, with the review of the Expert locks) and [PLAN_v8_COMPARE.md](PLAN_v8_COMPARE.md).

**The question.** Can Claude write, by hand, the weights of a small neural net that plays the whole tank game well enough to tip? There is no rules layer: no path, star, or combat code, and no veto. Only platform legality sits outside the net. "Weight-space programming" (WSP) here means every weight is authored and unit-tested by Claude. No PPO, no behaviour clone, no gradient step.

Code references are `train/tank-v8.12` @ `561ba1df` unless marked. "v7" is `tank/v8/frozen/v7.js` there, the MAIN-account live bot (mean place 2.435 ± 0.025, 6.01★/match, n = 2,294).

## Approve / reject checklist

| ID | Item | Order | Jacky |
| --- | --- | --- | --- |
| TB-Q1 | **Decision: the perception boundary (§1.2).** May the encoder compute BFS distance fields and shot-line predicates, as long as it never picks an action? This plan recommends yes. With "no", P(success) is about 1% (§6) | decide first | ☐ yes ☐ no |
| TB-H0 | Evaluation harness, shared with Plan A's TA-H0 (platform sim, maps, frozen v5/v6/v7, node bridge, `gate_v7`, `budget`) | must, first | ☐ |
| TB-M1 | Outer layer is platform legality only: the legal masks, the turn+go serializer, and the 16-command cap reused from the live runscript. `FIRE_GUARD` is **not** a veto here; its ricochet check becomes an input feature | must | ☐ |
| TB-M2 | Candidate-scoring architecture with shared weights: hull ×5, turret ×8 plus hold, util ×3, and a bias-only loadout head. About **4.2k** parameters, capped at 10k | must | ☐ |
| TB-M3 | Perception encoder (§2.2), with per-match memory features (idle ticks on cell, last hull action, rivals seen as hunters) | must | ☐ |
| TB-W1 | Compile stage 1: a controller-level decision list with 6 tiers. Closed-loop check | must | ☐ |
| TB-W2 | Compile stage 2: v7's full decision order. Open-loop and closed-loop agreement with v7 in shadow | must | ☐ |
| TB-W3 | Improvement edits: Plan A's H1–H7 applied inside the pure net | after W2 passes | ☐ |
| TB-G | Gates: compile gates C0–C3, then Plan A's G1, G2, G4, G5 | must, before tip | ☐ |
| TB-T | Tip path: `tip.json` + AD HARD-BLOCK PASS + Jacky tip-go → TEST only. MAIN held | keep | ☐ agree |

---

## 1. Constraints

### 1.1 What may sit outside the net

Only what the platform requires (agx.cool tank rules as recorded in `TRAINING.md` @ `561ba1df`, and the live runscript):

- **Response shape.** `{commands, speech, loadout?}`, at most 16 commands, from `go`, `turn`, `wait`, `aim`, `fire`, `skill`, `bomb`. The loadout is sent on `o.first`.
- **Legality.**
  - `go` only into `.` or `g`, and not into a cell a rival holds or is leaving (`blockedCell`).
  - `fire` needs ammo ≥ 1 and `fireCd` ≤ 0. `skill` needs `skillCd` = 0. `bomb` needs `bombCd` = 0 and no live own bomb.
  - The live runscript's `legalMasks` and `commandsFromHeads` already implement exactly this. They are reused as-is.
- **CPU.** 10 s cumulative per seat, 200 ms per call, 2 s init, 4 MiB source, 128 MiB heap. A seat that exhausts the budget forfeits (`budget_exhausted`, seen at ticks 785 and 663 on the v8.2 tip).

Everything else is an argmax over net scores. That includes when to fire, where to move, when to cast, and whether to take the star. There is no if/else policy outside the net.

`FIRE_GUARD` (no fire that is a steel dud or can bounce back) is a safety rule, not platform legality. In Plan B it becomes an input: the ricochet hazard for each aim direction, computed by the live runscript's `fireHazard`. A large negative weight then reproduces the guard inside the net.

### 1.2 The perception boundary (TB-Q1)

A feature may be any deterministic function of the current observation, the cached map, and this seat's own earlier observations. **It must not choose an action.**

- **Allowed:** the BFS route distance from a cell to the live star; "an enemy shell crosses cell X within 3 ticks"; "rival r has a clear 8-direction line onto cell X"; the ticks we have stood on this cell.
- **Allowed, and important:** *per-candidate consequence* features, such as "this hull move changes the route distance to the star by −1". The net still decides whether to close on the star, retreat, strafe, or wait. This is how action-feature Q-functions are usually built.
- **Not allowed:** any feature that is already a decision. Examples: "v7's chosen step", "should shield now", or a priority order.

This boundary moves a lot of v7's *knowledge* into perception. Plan B is pure in the sense Jacky asked for (no rule decides) but not free of hand-written game logic. If Jacky rules that BFS fields and line predicates count as rules, Plan B falls back to the v8 encoder, and §6 explains why that variant has ~1% odds.

### 1.3 Why the live runscript's encoder is not enough

The live 348-feature encoder (`encodeObs`) sees tiles only in a 5 × 5 window (`MAP_R = 2`) and the star only as a relative `(dx, dy)`. The star sites sit in the walled middle of 4-fold symmetric maps, and 4.4% of interior cells on the recorded platform maps are steel, before bricks and mounds. Greedy `(dx, dy)` steering hits walls.

That encoder was unchanged from v8.4 through v8.12a (`encode_obs`; nets of 57–64k parameters). With 40k rounds of PPO, and with a behaviour clone on 1.24M teacher samples, it produced 0–0.2★ per match. The clone's held move accuracy on teacher states was 0.75, and in closed loop it took 0.19★ ([FINDINGS](FINDINGS_v8_superseded.md) §4). WSP on the same inputs cannot route through walls it cannot see.

## 2. Architecture

### 2.1 Candidate scorers with shared weights (TB-M2)

Every weight is written by hand, so the architecture is chosen to be *authorable*. Each decision is an argmax over candidates of `s(φ(state, candidate))`. One small scorer serves each decision type, with weights shared across candidates. A rule is written once and applies to all four hull directions or all eight turret directions. The recorded maps are 4-fold symmetric, so this sharing loses nothing.

| Head | Candidates | Scorer | Params |
| --- | --- | --- | ---: |
| Hull | `wait`, N, E, S, W (masked by legality) | `[φ_k (16), c (20)]` → 32 → 16 → 1 | 1,729 |
| Turret, per direction | aim `d` and optionally fire, `d` = 0..7 | `[f_d (12), c (20)]` → 32 → 16 → 2 (fire score, aim score) | 1,618 |
| Hold | do not fire | `c (20)` → 16 → 1 | 353 |
| Util | none, skill, bomb | `[u (8), c (20)]` → 16 → 3 | 515 |
| Loadout | shield / boost / pierce / cloak | bias only | 4 |
| **Total** |  |  | **4,219** |

The output is serialized by the live runscript's `commandsFromHeads` (skill or bomb, aim, fire, then turns + `go` or `wait`). One hull step per call is enough: calls come at least 2 ticks apart and a cell takes 3 ticks to drive.

**Why not 50k.** WSP is limited by how many rules Claude can author and test, not by capacity. A 50k net written by hand is mostly zeros. Size only matters if a later gradient stage is approved, and that is the v8 line again. CPU is not binding: the 64k v8.4 trunk projects 2.31–2.99 s of the 10 s budget with load headroom. The BFS fields in §2.2 (about seven per call over a 21 × 21 grid) are measured in G1.

### 2.2 Encoder (TB-M3)

| Group | Size | Contents |
| --- | ---: | --- |
| Context `c` | 20 | hp, lives, shield up / ticks left, skill ready, ammo, fire ready, moving, early (tick ≤ 120), tick/1200, star live, route steps to star, our ETA minus the best rival ETA to the star, a rival has a line onto the star, rival within 1 of a star we stand next to, route steps to the nearest repair and ammo, idle ticks on this cell (memory), a hunter-type rival seen within 2 (memory), visible rivals |
| Hull candidate `φ_k` | 16 | legal, Δ route to star, lands on star, Δ route to repair, Δ route to ammo, Δ route to the nearest covered cell (no rival line onto it), Δ Chebyshev to center, destination in a blast cross, a shell crosses the destination within 3 ticks, rival lines onto the destination within 4 / within 8, 1-hp ring threat at the destination, grass, same as last hull action, no turn needed, leaves the line of the rival aiming at us |
| Turret direction `f_d` | 12 | unguarded rival on a clear line, range, rival hp, rival shield up, motion along / across the line, rival turret on us, hit-chance prior (v7's empirical `HIT` table as a fixed input), ricochet hazard, first solid on the line is breakable, magazine full, fire ready |
| Util `u` | 8 | shell lands within 3 ticks, a rival within 5 has a line on us, contested star, hunter within 2, hp ≤ 2 with a rival within 6, early with a rival within 4, a bomb escape route exists, rival adjacent |

The BFS sources are the star, repair kits, ammo boxes, covered cells, and blast-free cells. Each field is one multi-source BFS over at most 441 cells.

## 3. How weight-space programming encodes path, star, and combat

**Exact decision lists in ReLU units.** For binary inputs, `ReLU(x₁ + … + x_m − (m − 1))` is the AND of m inputs. `min(1, Σ xᵢ)`, built from a ReLU pair, is the OR. Each scorer's output is `Σ_t M_t · u_t`. Each `u_t ∈ [0, 1]` is a gated utility. The tier weights `M_t` are spaced so that a higher tier outweighs the sum of all lower tiers (for example 1000, 100, 10, 1, 0.1). The argmax then reproduces a lexicographic priority list exactly. This is the same idea as compiling programs into transformer weights (Tracr), on a much smaller scale.

**Hull tiers (compiled from v7's `decide` order).**

| Tier | M | Utility on a hull candidate | v7 source |
| --- | ---: | --- | --- |
| Hard survival | −1000 | destination in a blast; a shell crosses the destination within 3 ticks while the shield is down | `escape`, `dodge` |
| Escape | +1000 | standing in a blast and the candidate leaves it | `escape` |
| Ring exit | +100 | low (hp ≤ 1, shield down and cooling) with a ring threat: breaks the threat line, then Δ repair < 0, then outward | `leaveRing`, D2, D4, R1 |
| Star | +100 | star live and not (low ∧ hot ∧ no lead): −Δ route to star; `wait` on the star cell | `star`, D1 `lead` |
| Side-step | +10 | shield down, no cast wanted, a rival within 4 has a line on us and is not our shot: leaves that line | D2 |
| Repair | +10 | hp ≤ 2 and the star is not ours by ETA: −Δ route to repair | D4 |
| Ammo | +5 | ammo below reserve: −Δ route to ammo | `ammo` |
| Wait ring | +1 | no star: −Δ to a covered cell within Chebyshev 3 of center | D3, D5 |
| Unstick | +0.5 | idle ≥ 30 ticks: any non-`wait` | `unstick` |
| Tie-break | +0.05 / +0.01 | same as last action / no turn needed | `stepOff` prefers the current hull |

**Turret.**

- A fire candidate in direction `d` is gated by: rival on line ∧ fire ready ∧ no ricochet hazard ∧ not (early ∧ shield down).
- Its score is the hit prior minus the magazine floor (a one-hot ammo input times `FIRE_FLOOR`), plus v7's target terms (−2·hp, −shield, +3·p).
- The hold scorer is the zero line: fire wins only when the prior clears the floor.
- With no fire, the aim score is minus the range, which pre-aims at the nearest rival.

**Skill.** A shield cast is ready ∧ OR(shell within 3 ticks, rival lined within 5, contested star, hunter near, hp ≤ 2 with a rival within 6, early with a rival within 4). That is v7's `wantShield` as one OR unit.

**Combat improvements** come after compile parity (TB-W3). They are Plan A's H1–H7 (rival turret on us, side-step off an aimed line, hold for a finisher, last-life targeting, pre-aim, no free shot from grass, guarded bomb), each written as extra units in these scorers.

**Known hard spots.**

- **Ties and dither.** Two candidates with the same Δ route score the same. The tie-break tier and the memory features exist to stop the away-and-back dither that v8.12a had to count.
- **Route-dependent goals.** v7's ring nest, covered cell, and wait cell are goals defined by predicates. Each needs its own BFS field, so each is a v7 concept moved into perception (§1.2).
- **No memory in an MLP.** v7 keeps per-match state (`S`: idle counter, rivals seen as hunters or shields, staging). The encoder supplies that state as features.

## 4. Stages (scope, not schedule)

1. **TB-H0.** The same harness as Plan A's TA-H0.
2. **TB-Q1 ruling,** then the encoder with unit tests against hand-built boards.
3. **TB-W1 controller-lite.** Six tiers: hard survival, escape, star, shoot-lined, repair, center. This is roughly the official `controller.js` priority list. It is the cheapest test of whether compiled weights survive closed loop.
4. **TB-W2 full v7 order.** The tiers in §3, with compile gates C1 and C2.
5. **TB-W3** improvement edits, on development seeds.
6. **Final offline gates** on fresh held seeds, then the tip path.

## 5. Offline evaluation

The harness is Plan A's. The compile gates are added because the behaviour clone's small per-step errors compounded in closed loop. Its held move accuracy on teacher states was 0.75, waits were 57% of the teachers' move labels, and when it played it drifted into standing still at 0.19★.

| Gate | Check | Pass |
| --- | --- | --- |
| C0 | Truth-table tests per tier and per head, JS and Python | 100% |
| C1 open loop | B's choice vs v7's on v7's own states (`[v7, v5, v6, v7′]`), per v7 tag | ≥ 97% hull, ≥ 97% turret, ≥ 97% skill, on non-tie states |
| C2 closed loop | B plays. v7 is queried in shadow on **B's** states (measurement only, no training) | ≥ 95% hull agreement; no tag below 85% |
| C3 outcomes | `[B, v7, v5, v6]` paired with v7′, 200 × 4 rotations | After TB-W1: stars ≥ 0.5 × v7′, place ≤ 3.0. After TB-W2: Plan A's re-based bars (stars ≥ 0.9 × v7′, waste and alive ticks no worse) |
| G1, G2, G4, G5 | Budget, fidelity, paired gate vs v7 on fresh seeds, robustness vs official baselines | as in Plan A §4.6 |

C2 measures agreement on the states the policy itself visits. That is where the clone failed, and C1 alone cannot see it.

## 6. Calibrated P(success) of pure WSP

Two variants are scored: **B-perc**, where TB-Q1 is yes (perception fields allowed), and **B-raw**, which uses the live 348-feature v8 encoder only.

| Tier | Meaning | B-perc | Range | B-raw |
| --- | --- | ---: | --- | ---: |
| S0 | Legal, within budget, JS/Python parity | **0.90** | 0.85–0.95 | 0.95 |
| S1a | Controller level: stars ≥ 0.5 × v7′ and place ≤ 3.0 | **0.45** | 0.30–0.60 | 0.05 |
| S1 | Expert bars as locked (≈ v7 parity in the sim) | **0.20** | 0.10–0.30 | 0.01 |
| S2 | Paired gate beats v7 on fresh seeds | **0.07** | 0.03–0.12 | < 0.01 |
| S3 | TEST, n ≥ 50, mean place below v7's live 2.435 | **0.04** | 0.02–0.07 | < 0.01 |

**Assumptions.** These match Plan A §5: the same harness and the same sim fidelity (place good, star rate −38%), a paired-gate SE near 0.04 places, and no gradient training. In addition, the TB-Q1 perception fields are bug-free.

**Why these numbers.**

- **S1a.** The official controller's `onIdle` is about 30 lines of priority logic: shield on threat, dodge, shoot lined, star, repair, ammo, center. A compiled version is within WSP reach. First versions usually break in closed loop on details the sim enforces: pickup only when stationary, rival-held cells, call cadence. Hence 0.45.
- **S1.** This needs v7-level completeness. That means the D1 hot-star rule, the D2 side-step, the ring exit, the safe-repair radius, and the early-trade hold. Those took three shipped rule versions (v5 → v6 → v7) with live traces to get right in *code*. Getting all of them into weights without a place-costing bug: 0.2.
- **S2.** Plan A puts "beats v7, given v7 parity" at about 0.3. B reaches v7 parity with P ≈ 0.2 and has no vetoes to catch a bad edit, which costs about 15% of the remaining odds: 0.2 × 0.3 × 0.85 ≈ 0.05. It is set at 0.07 because the two events are positively correlated: a compile clean enough to reach v7 parity is also more likely to take the H1–H7 edits cleanly.
- **S3.** S2 times about 0.55 for sim-to-live transfer.
- **B-raw.** A 5 × 5 tile window cannot route around walls to the center star. A behaviour clone on 1.24M teacher samples with that encoder reached 0.19★. Hand-written weights on the same inputs cannot see more than the data did.

**Failure modes (B-perc), roughly by weight.**

1. **Incomplete compile** (≈ 40%). A missing or mis-ordered tier gives a systematic closed-loop failure, such as standing still, the clone's failure mode.
2. **Closed-loop drift and dither** (≈ 25%). Ties and near-ties flip between calls.
3. **Perception bugs** (≈ 15%). Errors in BFS, shot-line, or shell-crossing features. There is no veto layer to absorb them.
4. **Headroom** (≈ 10%). A faithful v7 compile has the same small combat headroom as Plan A.
5. **Sim-to-live** (≈ 10%).

**What would move the estimate.** TB-W1 passing C2 (≥ 95% closed-loop agreement) with stars ≥ 0.5 × v7′ on the first compile would raise S1 to about 0.35. A C2 failure at stage 1 means the full compile will not converge, and Plan B should stop.

## 7. Risks compared with Plan A

| Risk | Plan B | Plan A |
| --- | --- | --- |
| Rebuild before improve | Must re-create v7 in weights before it can be better | Starts at v7 exactly (G0) |
| Safety floor | None: a wrong weight can fire into steel or step into a blast | One-sided vetoes catch those |
| Logic location | v7's predicates move into perception; the priority order lives in weights | v7's code stays code |
| If WSP stalls | The only upgrade is gradient training of the whole policy, the v8 line again | Stop at v7 parity; nothing is lost |
| Upside not available to A | None in principle. Any edit B can make, A's residual can make too | — |

## 8. Not in this plan

No PPO, behaviour clone, evolution strategy, reward sheet, or GPU job. No `tip.json`. No edit to `tank/runscript.js` or to the v5/v6/v7 bytes. No MAIN flip. No import of `exports/`, `runs/`, or `data/tank/` from the `train/tank-v8.*` branches.
