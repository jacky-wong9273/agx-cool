# PLAN v8-A — Expert hybrid: v7 rules plus a ≤10k residual combat net (draft, 2026-11-05)

**Status:** draft plan for Jacky's review. Nothing here is implemented. No trainer, no simulator port, no GPU job, no `tip.json`.  
**Branch:** `train/tank-v8`, forked from `seed/v8-v11-hybrid` @ `140f1aea` (seed PR [#118](https://github.com/jacky-wong9273/agx-cool/pull/118), still open).  
**Tip:** none. `tank/runscript.js` is not edited (sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`). MAIN stays held.  
**Companions:** [PLAN_v8_B_weightspace.md](PLAN_v8_B_weightspace.md) (pure net, no rules) and [PLAN_v8_COMPARE.md](PLAN_v8_COMPARE.md) (A vs B, recommendation).

Code references are `train/tank-v8.12` @ `561ba1df` unless marked. "v7" is `tank/v8/frozen/v7.js` on that branch (git blob `023fa633`, sha256 `f3cc65aa…`). It is the bot live on the MAIN account: n = 2,294, mean place **2.435 ± 0.025**, **6.01** stars per match ([FINDINGS](FINDINGS_v8_superseded.md); INTENT v8.12 Amendment A). Places are 1-indexed.

## Approve / reject checklist

| ID | Item | Order | Amends an Expert lock? | Jacky |
| --- | --- | --- | --- | --- |
| TA-H0 | Port the evaluation harness (platform sim, maps, frozen v5/v6/v7, node bridge, `gate_v7`, `budget`, parity) from `561ba1df`. No trainer, reward, or clone code | must, first | no | ☐ |
| TA-D0 | Playtime dig: measurement and attribution only, no end-rule change | must, before any hybrid code | yes, L3 (§3.3) | ☐ |
| TA-D1 | Contact census: share of v7 calls inside each contact-gate variant, split by star zone | must, before hybrid code | no | ☐ |
| TA-M1 | One host, **v7 verbatim**, for path, star, repair, ammo, spawn, and early survival | must | no (picks one teacher) | ☐ |
| TA-M2 | Seam at v7's turret/hull split. Residual output starts at zero, so the hybrid equals v7 on every call (G0) | must | no (adds) | ☐ |
| TA-M3 | Contact gate is Chebyshev ≤ 3, **or a clear 8-direction shot line** to a visible rival, **or** an enemy shell crossing our cell within 4 ticks | must | yes, L1 "axis LOS" | ☐ |
| TA-M4 | Arbitration: rule vetoes only remove options. Inside contact the net picks the hull move from a filtered candidate set and never moves freely | must | yes, L1 "net may override move" | ☐ |
| TA-M5 | Residual net with shared per-candidate scorers: about 1.7k parameters at width 16, about 3.3k at width 32, capped at 10k | must | no (within L2) | ☐ |
| TA-M6 | Fire candidates are only directions with a visible, unguarded rival on a clear line, which makes breakable farming impossible by construction | must | no (within L2) | ☐ |
| TA-W1 | Weight-space edits H1–H7. Each is named, truth-table tested, and paired-A/B'd against W0 on development seeds | must | no (L2 "Claude may edit residual weights") | ☐ |
| TA-W2 | Supervised calibration of the per-direction hit estimate from simulated shot outcomes (CPU regression, no PPO) | optional | yes, it is training (needs own-words GO) | ☐ |
| TA-G1 | Re-base the offline bars to paired readings against v7′ in the same seat (§3.4) | must | yes, L4 numbers | ☐ |
| TA-G2 | Paired gate against v7 on **fresh** held seeds, plus a reported robustness table against the four official baselines | must, before tip | no (strengthens L4) | ☐ |
| TA-T | Tip path unchanged: `tip.json` + AD HARD-BLOCK PASS + Jacky tip-go → TEST only. MAIN held | keep | no | ☐ agree |

---

## 1. Sources

- **Expert opinion** [bc-c2a57afb](https://cursor.com/agents/bc-c2a57afb-7304-5583-b277-02a40ee757c2) (2026-11-05, opinion only). It picks **B, hybrid**: "rules/search until contact, current combat/ability policy only inside contact range". It says to land the playtime fix before re-scoring and to keep MAIN held until the hybrid clears stars and place offline.
- **Expert DESIGN locks** (L1–L5 below), as relayed in Jacky's GO through the AGX Cool PA on 2026-11-05. These locks size the net at ~10k and set the offline bars.
- [FINDINGS_v8_superseded.md](FINDINGS_v8_superseded.md) and the soft-watch excerpt [traces/v812a_140032_r40000_softwatch.json](traces/v812a_140032_r40000_softwatch.json).
- v8.12a measurements on the build VM, CPU only: `docs/tank/v8/TRAINING.md` @ `561ba1df` ("Measured on the build VM", "v8.4 size cut and the seat CPU budget", "Rules review", "Match end").
- The live `tank/runscript.js` on this branch. This is the v8.6 `net_08` decision net, 348 → 128 → 128 with six heads and 64,151 parameters, `FIRE_GUARD` on and `wait` on any fault. Plan A reuses its JS layer runtime (`prepLayer`, `linear`, `relu`, finiteness checks) and its `fireHazard` ricochet check. The file itself stays untouched.

## 2. Expert locks as given

| Lock | Text (condensed) |
| --- | --- |
| **L1** split | Rules/teachers always own path-to-live-star (BFS/Δ), the star contest, spawn priority, early survival, and forfeit/playtime policy. The net owns only combat (aim/fire/hold) and ability pick/timing inside contact. Contact is Chebyshev ≤ 3 **or** axis line of sight. Outside contact the bot is pure rules. Inside contact the net may override move/shoot/ability; rules veto illegal actions and may force a star grab on the star cell. No free-roam pathing or open-map star hunting for the net (that is what burned v8.9–v8.12a). |
| **L2** net scope | MUST: shoot vs hold under contact, waste cut, ability timing, micro-strafe. MUST NOT: global path to star, map-center camping, breakable farming as a reward proxy, long-horizon place optimisation. Tiny observation (no full-map grid). MLP ≤ ~10k parameters. Claude may edit the weights/init of this small net only; rules are code. |
| **L3** playtime first | Dig playtime first (v812a-140032: transitions 257 → 127; late 0★ vs teachers 4.7–11.5). Measure ticks and early ends, fix the end condition / keep living bots in the contest, and only then train the residual combat net. |
| **L4** offline PASS | Before any tip, pass offline against frozen v5/v6/v7: stars/match ≥ 50% of teacher, place ≤ 2.5, waste ≤ 70%, transitions median ≥ ~700 after the playtime fix. Tip gate: `tip.json` + AD PASS + Jacky tip-go → TEST only. MAIN held. |
| **L5** findings | v8.11 TEST ~0.208 live score, mostly 4ths. Breakable farm. v8.12a star-starved. Call the teachers for path and star. Do not re-PPO them. |

## 3. Review of the locks

Summary: **keep the split, the tip gate, and the "no PPO on teachers" rule.** Five things need to change before code: the contact gate, net authority over the hull, how the 257 → 127 reading is interpreted, the "fix the end condition" step, and the units of three offline bars.

### 3.1 L1 — keep the split; narrow the gate and the override

**(a) The star zone is the contact zone, so L1 contradicts itself near the star.** Star sites are the center `(10, 10)` and the axial ring of 3 around it (`STAR_CELLS`). v7 waits within Chebyshev 3 of the center when no star is live (`chooseWait`, `WAIT_RING = 3`) and walks to the star otherwise. v6 uses the same wait ring, and v5 stages at Chebyshev 2–3 of center. Star contests therefore happen where the farmers converge: within Chebyshev 3 of each other or on a shot line. Under L1 as written, "inside contact the net may override move" hands hull movement to the net at the exact moment and place where the star contest is decided. That is the surface the v8 nets lost on (0★ vs 4.7–11.5). It also contradicts L1's own first clause, "rules always own the star contest".

*Change (TA-M4):* the net never moves the hull freely. Inside contact it scores a **filtered candidate set**: v7's proposed step, `wait`, and up to two perpendicular side-steps. A candidate is dropped if it is illegal, enters a live blast cross, enters a cell an enemy shell crosses within 3 ticks, or, while v7's hull tag is `star`, adds more than one route step to the live star. On the star cell the only hull candidate is `wait`, because pickup needs a stationary tank. That is L1's "force star grab", made exact.

**(b) "Axis LOS" misses half the shot lines.** Shells fly in 8 directions (`HEAD8`). v7's `lineDir` counts diagonals, and its own hit table gives diagonal shots at range ≤ 2 a 0.37–0.58 hit chance. A rival on a clear diagonal at range 4 can kill us, yet the axis-only gate calls that "no contact". The axis-LOS definition came from the v8.12 break-pay dial (`V812_SIGHT_CHEB = 3` or axis LOS), which was a reward-shaping trigger, not a control boundary.

*Change (TA-M3):* contact is Chebyshev ≤ 3, **or** a clear 8-direction shot line (v7 `lineDir`) to a visible, unguarded rival, **or** an enemy shell crossing our cell within 4 ticks (v7 `incomingShell`, shells move 1 cell per tick). Range is bounded by vision: the platform shows rivals within 8 cells (`VISION_RANGE = 8`). The axis-only variant stays available as an ablation arm in TA-D1.

**(c) Rule vetoes must be one-sided.** v7 already carries survival rules that sit inside the net's domain: no unshielded shot on ticks 0–120 (`EARLY_TRADE`), a forced shield when a shell lands within 3 ticks, a blast escape, and dodge. Expert L1 puts early survival with the rules and fire/hold with the net, so the overlap needs a precedence rule. *Change:* a veto can only remove options. On ticks ≤ 120 with the shield down, the net may hold but not fire. With a shell landing within 3 ticks and the shield ready, the cast is forced. Discretionary casts (a lined rival within 5, a contested star, hp ≤ 2 with a rival within 6) go to the net. The ricochet guard (`fireHazard`, from the live runscript) removes fire directions that are steel duds or bounce back onto us.

**(d) Spawn priority and forfeit policy have no net content.** v7 has no logic for its own spawn guard (it only ignores *rivals* under `spawn_guard`). Adding a spawn rush is a rule change to the host. It would need its own v7-vs-v7′ gate and is out of scope here. The only forfeit seen on the platform is the CPU budget: the v8.2 tip lost its seat to `budget_exhausted` at ticks 785 and 663 (jobs `58ceb87b`, `ee749840`). "Forfeit policy" for the hybrid is therefore gate G1 (budget). An optional self-meter fallback to pure v7 is possible only if the runner exposes a clock. The node bridge sandbox exposes `Date`; the platform's QuickJS sandbox is **UNVERIFIED**.

### 3.2 L2 — keep, with four precisions

- **"Waste cut" collides with a deliberate v7 behaviour.** v7's `FIRE_FLOOR = [1, 0.30, 0.18, 0.10, 0]` fires at *any* hit chance on a full magazine, because a full magazine wastes the 12-tick regen. Those shells cost nothing in ammo and would still count as waste. A raw waste % also falls to zero by never firing. *Change:* define waste as shells fired **below a full magazine** that do not damage a rival (shield absorbs count as damage, as in the sim's `damage dealt`). Always report it next to damage dealt and kills.
- **No breakable farming, by construction rather than by dial.** Plan A has no reward, so the guarantee is structural (TA-M6): the residual's fire candidates are only directions with a visible, unguarded rival on a clear line. A shell aimed at a brick is not an option the net can pick. Reward dials never closed the farm: v8.11 (break +0.05) put 129 of 387 live shots into breakables, and v8.12a (+0.01, −0.02 in sight) still ended at 90–93% waste.
- **"No map-center camping" applies to the net, not to the host.** v7's center presence (the D3 wait ring) is how it takes stars. The lock must not leak into the host.
- **Observation and size.** Tank maps are 21 × 21 (`MAP_SIZE = 21`, all 32 recorded platform maps). The lock's "no full 26×26" reads as "no full-map grid input", and Plan A agrees. The spec in §4.3 needs about 1.7k–3.3k parameters. More parameters would not help weight-space programming: the limit is how many rules Claude can author and test, not capacity.

### 3.3 L3 — measure first, but re-read the evidence and do not change the end rule

**(a) The 257 → 127 drop is most likely a seating artefact, not a collapse.** v8.12a plays one match per round. In the late block, round n seats block `(n − 32001) mod 35` of the 4-of-7 cycle over {net0..net3, v5, v6, v7}, rotated by `offset mod 4` (`v812a_seating`, `train.py` @ `561ba1df`). Evaluated:

| Round | Block | Seats | Net seats | Transitions | Per net seat |
| --- | ---: | --- | ---: | ---: | ---: |
| r39900 | 24 | v7, net1, net2, v5 | 2 | 257 | 128.5 |
| r40000 | 19 | v7, net0, v5, v6 | 1 | 127 | 127 |

Per net seat the count is flat. Both readings are single matches. Check on the train host: the `seating` field of each round's `round.json`.

**(b) It is still low.** Across 32 platform replays, seats were called 78–578 times (mean **274**). The ceiling is 600 (calls at least 2 ticks apart over 1,200 ticks). About 128 decisions per net seat means the v8 nets acted for roughly half as long as an average platform seat. That is a net survival problem. Plan A hands survival to v7.

**(c) The end condition is a platform rule.** agx.cool's tank page: "The match ends when one seat is left or at tick 1200" (quoted in `TRAINING.md`, "Rules review"). The simulator's `_contest_over` mirrors it. Changing it in the evaluation simulator would make every gate score a game nobody plays. *Change (TA-D0):* the playtime dig measures and attributes; it does not change the end rule. If an RL or regression stage is ever approved for the residual, it samples **contact windows** rather than whole matches. A combat exchange resolves in a few ticks (shells move 1 cell per tick, hulls 3 ticks per cell), so match length stops mattering for that learner.

**(d) "Transitions median ≥ ~700" has no workable unit.** Per seat it is above the 600-call ceiling. Per match across four seats it sits below the platform norm (about 4 × 274 ≈ 1,100) and mostly measures the other three bots. *Change:* report per seat-match alive ticks and calls for the hybrid against v7′ in the same seat, plus the match end tick and an end-reason histogram (tick cap, sole survivor, same-tick wipe).

TA-D0 metrics, per seat-match, on `[v7, v5, v6, v7′]` × 200 seeds × 4 rotations: alive ticks; calls; death ticks; elimination tick; match end tick and reason; cause of each death (rival shell, own ricochet, own bomb, rival bomb); for each death, whether we were in contact (TA-M3) for the preceding 6 ticks; v7's shell waste (as redefined above), damage dealt, and kills. If the v8.12a late exports are reachable on the train host, the same metrics on `[net, v7, v5, v6]` are a useful contrast. They are not needed for Plan A.

### 3.4 L4 — keep the gate; re-base three numbers

| Bar as locked | Problem | Re-based bar (TA-G1) |
| --- | --- | --- |
| stars ≥ 50% of teacher | The host *is* a teacher. A 50% bar lets the net burn half of v7's star income and still pass | stars/match ≥ **0.9 ×** v7′ in the paired seat (same seed and rotation), one-sided at 1.645 SE |
| place ≤ 2.5 | v7 itself reads **2.518 ± 0.056** in the sim (M5 fidelity, 200 × `[v7, v5, v6, v7′]`), and four v7 copies average 2.500. The bar is "v7 parity" inside the noise | Diagnostic only. The decisive bar is the paired gate (G4): mean Δ + 1.645·SE < 0, Δ = place(hybrid) − place(v7′) |
| waste ≤ 70% | No teacher waste is on record (soft-watch: "—"), and raw waste is gamed by not firing | waste (below full magazine) ≤ v7′'s, with damage dealt and kills not lower by more than 1.645 SE |
| transitions ≥ ~700 | No workable unit (§3.3d) | Alive ticks per seat-match ≥ v7′'s − 1.645 SE |

The paired gate is already calibrated. v7 against v7 gives Δ = 0 on all 800 pairs. The v8.11 TEST tip fails by about 30 SE (mean Δ +1.229, SE 0.041) in the same direction live measured (`TRAINING.md` @ `561ba1df`).

Two caveats carry over:

- **Sim fidelity.** Sim v7 takes 3.70★ vs 6.01★ live (−38%) while its place is within 1.5 SE of live. Star conclusions from the sim are weaker than place conclusions. The hybrid's star layer is v7 verbatim, so the caveat hits both sides of the paired gate equally.
- **Opponent mix.** v5, v6, and v7 are all shield star-farmers. Live opponents are other entrants. TA-G2 adds a reported, ungated table against the four official baselines in `tank/baselines/` (controller shield, rusher boost, sniper pierce, ambusher cloak).

### 3.5 L5 — agree

Use one host, not a per-call blend of teachers. Each teacher keeps its own per-match state (`S` in v7: route targets, idle counter, rivals seen as hunters). Mixing hosts call by call breaks those plans. v7 is the host because it is the measured live bar. v5 (the strongest sim star farmer at 5.6–5.7★ in the clone rollouts) is an ablation host, not a blend.

### 3.6 What the locks leave out

- **Identity at init.** With a zero residual, the hybrid is exactly v7 (G0, 100% action parity). That makes "do no harm" a test rather than a hope. Every later edit is a measured delta from v7.
- **Seed hygiene.** Weight-space edits are chosen on development seeds. The final gate runs on fresh held seeds. Otherwise trying H1–H7 and keeping the winners is a garden of forking paths.
- **Unused observations.** v7 never reads a rival's `turret` direction, which is in every rival blob, and never bombs. These are the most concrete levers for a combat residual (H1, H2, H7).
- **Fallback on fault.** The live runscript returns `wait` on any non-finite value. In a hybrid, a residual fault must fall back to **v7's plan**, never to `wait`.

## 4. Design (locks as amended in §3)

### 4.1 Layers

```
act(o) ─► kit ─► v7.propose(me, rivals, game)   (v7 decide(), refactored to propose-then-emit; G0 proves no change)
                  │  turret plan: cast?, aim d, fire?
                  │  hull plan:   tag (star/escape/dodge/D1…D5/hold…), first step
                  ├─ contact? (TA-M3) ── no ──► emit v7 plan
                  └─ yes ─► features x ─► residual r_θ(x)
                            final(k) = κ·[k = v7's choice] + r_θ(k), argmax over the allowed set (TA-M4, TA-M6)
                            vetoes (§3.1c) can only remove options ─► emit
```

v7's `decide` queues commands as it goes. The seam needs a refactor into "propose, then emit" that leaves every output unchanged. G0 is the proof.

### 4.2 Who owns what

| Decision | Outside contact | Inside contact |
| --- | --- | --- |
| Route, star, repair, ammo, wait ring, ring exit, unstick | v7 | v7 proposes. Net picks from {v7 step, `wait`, ≤ 2 side-steps} after filters (§3.1a) |
| On the star cell | v7 (`wait`, pickup) | same, forced |
| Blast escape, dodge of a shell landing in ≤ 3 ticks | v7 | v7, forced |
| Fire / hold | v7 | net: {hold} ∪ {d : unguarded rival on a clear line d, no ricochet hazard} |
| Aim (pre-aim when not firing) | v7 | net, 8 directions |
| Shield | v7 | forced on a shell landing in ≤ 3 ticks; every other cast is the net's |
| Ticks 0–120 with the shield down | v7 holds fire | net may hold, may not fire |
| Bomb | never (v7) | optional H7, only with an escape route out of the cross before the fuse |
| Loadout | `shield` | — |

### 4.3 Residual net (TA-M5)

The inputs are computed in JS from the same `game` object v7 sees. They are a deterministic function of the current observation and v7's plan.

| Group | Size | Contents |
| --- | ---: | --- |
| Context `c` | 16 | hp/3, lives/3, shield up, shield ticks left/30, skill ready, ammo/4, fire ready, moving, early (tick ≤ 120), v7 `low`, on star, v7 tag is `star`, nearest incoming-shell eta/4, rivals lined on us within 4, within 8, v7 `contestedStar` |
| Per fire direction `f_d` (×8, shared weights) | 10 | rival on clear line, Chebyshev/8, rival hp/3, rival shield up, motion along / across the line, **rival turret on us**, v7 hit chance (`HIT` table), ricochet hazard, full magazine |
| Per hull candidate `g_k` (≤ 5, shared weights) | 10 | is v7's step, is `wait`, Δ route steps to the live star, lines onto destination within 4, within 8, shell crosses destination within 3 ticks, keeps our shot line on the target, leaves the aimed rival's line, grass, Δ Chebyshev to nearest rival |

Scorers, each with ReLU and zero-initialised output layers:

| Scorer | Shape | Params (width 16) |
| --- | --- | ---: |
| Fire/aim per direction | `[f_d, c]` 26 → 16 → 2 (fire score, aim score) | 466 |
| Hold | `c` 16 → 16 → 1 | 289 |
| Skill | `[c, top-rival f]` 26 → 16 → 2 | 466 |
| Hull per candidate | `[g_k, c]` 26 → 16 → 1 | 449 |
| **Total** |  | **≈ 1.67k** (≈ 3.3k at width 32; cap 10k) |

Shared per-direction and per-candidate weights mean one rule is written once, not 8 times. The 4-fold symmetry of the recorded maps makes that sharing natural.

**Identity.** `final(k) = κ·[k = v7's choice] + r_θ(k)` with κ = 8. At zero output weights the argmax is v7's choice on every call. An edit changes behaviour only where its unit output exceeds κ, so every override is visible in the weights.

**Runtime.** Reuse the live runscript's `prepLayer`, `linear` (zero-skipping), and `relu` with their finiteness checks. On a fault, emit v7's plan. CPU is not a constraint: the 64k-parameter v8.4 trunk projects 2.31–2.99 s of the 10 s seat budget with load headroom, and this residual is about 40× smaller. v7's route fields are the larger cost, and G1 measures them.

### 4.4 How weight-space programming writes the residual

A hidden unit is a named conjunction over mostly binary features. `h = ReLU(Σ a_i x_i − (m − 1))` with `a_i = 1` on the m chosen inputs equals 1 only when all m are 1. A threshold on a continuous feature uses a ReLU pair as a ramp. The unit's output edge is ±(κ + δ) onto one candidate's score. One hypothesis is one to three such units.

Each edit ships with:

1. a truth-table unit test in Python and JS (inputs → chosen action);
2. a paired A/B against W0 (zero residual) on **development** seeds (200 × 4 rotations);
3. a one-line rationale tied to v7 code or a finding.

Edits that do not move Δ below zero on development seeds are reverted.

| ID | Edit | Evidence | Main risk |
| --- | --- | --- | --- |
| H1 | Discretionary shield only when a lined rival within 5 also has its **turret on us**, or a shell is incoming. v7 casts on any lined rival within 5 (`threat`) | v7 never reads `r.turret`. The shield lasts 30 ticks on a 120-tick cooldown, so an early cast can expire before the shot | A late cast against a 1-cell-per-tick shell |
| H2 | Side-step off a line when that rival's turret is on us and our fire is not ready. v7's D2 side-step only runs with the shield down and no cast wanted | v6 deaths were 16/17 inside Chebyshev 3, all at hp 1 on open ground with the shield down (PR #27) | Costs star tempo if the filter is loose |
| H3 | Below a full magazine, hold a low-odds shot when an hp-1 rival is within 6 and may line up next call | v7 cut the reserve from 2 to 1 (`AMMO_RESERVE`) | Fewer chip hits |
| H4 | Target choice: prefer a rival with 1 life left, then the lowest hp. v7 scores `2·hp − 3·p + shield` | A kill on a last life removes a farmer (3 points plus denial) | Small effect |
| H5 | Pre-aim at the rival whose motion crosses our lines soonest. v7 aims at the nearest | Saves the 1-tick aim delay before fire (`shotCells`) | Small effect |
| H6 | At a full magazine, skip the low-odds free shot while we stand on grass | A shot reveals a grass tank for 5 ticks (`REVEAL_TICKS`), and v7 fires at any hit chance on a full magazine | Fewer free kills |
| H7 (opt.) | Bomb at Chebyshev ≤ 1 with an escape out of the cross before the fuse (as in the official rusher/ambusher `bombAndRun`) | v7 never bombs. Bomb damage 2, radius 2 | Own-bomb deaths (about 19% of v8 deaths) |

**TA-W2 (optional, needs GO).** Replace the per-direction hit chance input (v7's `HIT` table: 2 geometries × 3 motions × 4 distance bands) with a logistic fit on simulated shot outcomes, using rival turret, exact range, shield, and our motion. Labels are objective (did this shell damage a rival), the fit is CPU regression, and there is no RL credit assignment. This is the one place where a learned component plausibly beats hand-written code. It is training, so it needs Jacky's own-words GO.

### 4.5 Stages (scope, not schedule)

1. **TA-H0 harness.** From `561ba1df` into `tank/v8/` on this branch: `sim.py` (platform engine), `arena.py`, `platform_maps.json`, `ricochet.py`, game constants, `frozen/{v5,v6,v7}.js` + `bridge.js` + `PROVENANCE.md`, `gate_v7.py` (JS candidates only, torch removed), `budget.py`, and the matching tests. Not `train.py`, `reward.py`, `bc.py`, or `model.py`. Acceptance: v7 fidelity reproduces 2.518 / 3.70 on the same seeds.
2. **TA-D0 + TA-D1** (CPU): the playtime and contact census tables.
3. **Hybrid shell.** Refactor v7 into propose/emit, add the W0 residual, pass G0 and G1.
4. **TA-W1** H1–H7 on development seeds.
5. **TA-W2**, only with GO.
6. **Final offline gates** on fresh held seeds (G2–G5).
7. **Tip path** (TA-T).

At the v8.12a reading rate (100 matches in about 130 s) one paired gate is 1,600 matches, about 35 CPU-minutes single-threaded. No GPU is needed at any stage.

### 4.6 Offline gates

| Gate | Check | Pass |
| --- | --- | --- |
| G0 parity | W0 hybrid vs v7 on recorded and simulated calls, JS and Python mirror | **100%** identical command lists |
| G1 budget | `budget.py` on the hybrid file | 600-call projection ≤ 5 s of 10 s (×3.2 platform, ×1.5 load); slowest call and init within their limits at ×4.8 |
| G2 fidelity | `--fidelity 200` after the port | v7 2.518 ± 0.056 / 3.70★ reproduced |
| G3 Expert bars (re-based, §3.4) | `[hybrid, v7, v5, v6]` × 200 fresh seeds × 4 rotations, paired with v7′ | stars ≥ 0.9 × v7′; waste ≤ v7′ with damage not lower; alive ticks ≥ v7′; place ≤ 2.5 reported |
| G4 paired gate | `gate_v7.py --cand hybrid.js` on fresh seeds | mean Δ + 1.645·SE < 0, n ≥ 200 seeds × 4 rotations |
| G5 robustness | 1-vs-3 v7 table, and each official baseline in mixed tables | reported, not gated. A large loss to any baseline blocks the tip-go request |

## 5. Calibrated P(success): weight-space programming of the residual under Plan A

"Weight-space programming" (WSP) here means Claude writes the residual's weights by hand (§4.4), with no PPO and at most the optional TA-W2 regression.

| Tier | Meaning | P | Range |
| --- | --- | ---: | --- |
| S0 | W0 hybrid equals v7 (G0) and fits the budget (G1) | **0.95** | 0.90–0.98 |
| — | WSP can implement each intended edit exactly (truth tables pass in JS and Python) | **0.90** | 0.85–0.95 |
| S1 | Expert bars as locked (place ≤ 2.5, stars ≥ 50% teacher, waste ≤ 70%), with the transitions bar re-defined | **0.50** | 0.35–0.65 |
| S2 | Paired gate beats v7 on fresh seeds (G4) | **0.30** | 0.20–0.40 |
| S3 | TEST, n ≥ 50 live, mean place below v7's 2.435 | **0.16** | 0.10–0.25 |
| S-safe | TEST not worse than v7 by more than 1 SE | **0.70** | 0.60–0.80 |

**Assumptions.**

- The host is v7 verbatim and G0 holds.
- The simulator's combat physics are close to the platform's. Shells, hits, shields, and cadence were measured on 32 replays and 28 training traces (`platform_check`). The star rate is not close (−38%).
- The paired-gate SE stays near 0.04 places at 200 seeds × 4 rotations, as for the v8.11 tip. Passing then needs a true effect of about −0.07 places or better.
- No PPO.

**Why these numbers.**

- The technique is not the bottleneck. With engineered features a decision list compiles into ReLU units exactly, so S0 and the "edit as intended" row are high.
- The bottleneck is **headroom**: how much place v7 leaves on the table inside contact that a few hand-written overrides can recover. Adjacent places are 15.85, 8.0, and 3.55 points apart (TRAINING.md, "Rules review"), about 9 on average. As a crude conversion, +1 point per match moves expected place by about 0.1, so −0.07 places needs about +0.6 points per match: roughly +0.2 kills (3 points each) or −0.3 deaths (2 points each, plus the farming lost while respawning). That has to come from about 6–7 targeted edits without costing star tempo. Plausible, not likely, so S2 ≈ 0.3.
- S3 discounts S2 by about 0.55 for sim-to-live transfer: a 38% star-rate gap and a different opponent mix.
- S1 is near a coin flip because v7 itself sits at place 2.518 against a 2.5 bar, and v7's waste is unmeasured.

**Failure modes, roughly by weight.**

1. **Little combat headroom** (≈ 45% of failures). v7's turret logic is already hand-tuned: a hit table, a magazine floor, early-trade suppression, and a shield on threat. Overrides trade kills for deaths about evenly.
2. **Star tempo leak** (≈ 20%). Side-steps and holds inside the star zone cost arrival ticks, and stars fall below 0.9 × v7′.
3. **Sim-to-live gap** (≈ 15%). Edits tuned against v5/v6/v7 in the sim do not transfer to live opponents.
4. **Forking paths** (≈ 10%). A development-seed winner regresses on fresh seeds.
5. **Edit interaction and budget surprises** (≈ 10%). Units overlap in non-additive ways, or v7's route fields plus features push the slowest call.

**What would move the estimate.**

- TA-D0 finds most of v7's lost lives in contact with the shield ready or a rival turret visible: S2 rises toward 0.4.
- TA-D1 finds contact covers more than 60% of v7's calls inside the star zone: S2 falls, and the hull scorer should be dropped (turret and skill only).
- H1 or H2 alone shows Δ ≤ −0.03 on development seeds: S2 rises.

## 6. Falsifiers

- **G0 < 100%.** The refactor changed v7. Stop and fix before any edit.
- **TA-D0: v7's deaths are mostly outside contact** (long shots, own ricochets, bombs). The residual is aimed at the wrong window. Re-plan before TA-W1.
- **TA-D1: contact covers > 60% of v7 calls within Chebyshev 3 of center.** The "small residual" premise is wrong for the hull. Drop the hull scorer and keep turret and skill only.
- **No single edit among H1–H7 beats W0 on development seeds by more than 1 SE.** Combat headroom over v7 is small. Stop Plan A at v7 parity and do not request a tip.
- **G2 fails after the port.** The harness is wrong. Every later number is void.

## 7. Not in this plan

No PPO, behaviour clone, reward sheet, or GPU job. No `tip.json`. No edit to `tank/runscript.js` or to the v5/v6/v7 bytes. No MAIN flip. No end-rule change in the simulator. No import of `exports/`, `runs/`, or `data/tank/` from the `train/tank-v8.*` branches.
