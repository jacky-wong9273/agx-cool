# Tank dig sc1 — tuned scripted controller (not a tip)

**Status (2026-11-05):** CPU-only build of the path in [OPINION_v8_fresh.md](OPINION_v8_fresh.md). Nothing was posted. MAIN, `tip.json`, and `tank/runscript.js` are untouched. The TEST candidates are built and checked; posting them waits on Jacky's tip-go ([TIP_PATH_sc1.md](TIP_PATH_sc1.md)).

@@RESULTS_SUMMARY@@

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

@@FREEZE@@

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
| module | `hitFloor`: v7 hit-table floor (scale) | 0 (off) | 0–2 |
| module | `earlyNoTrade`: no unshielded shot until tick | 0 (off) | 0–200 |
| module | `starRace`: skip a star a rival wins | off | off / on |
| module | `starRaceMargin`: ... race margin | 0 (off) | -2–6 |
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

The four `ctrl_*` bots are `sc.js` with fixed off-default values, fixed before any tuning: `ctrl_tight` {fireRange 5, approachR 4, holdR 2}, `ctrl_wide` {10, 9, 4}, `ctrl_turtle` {approachR 0, skillHp 3, repairHp 3}, and `ctrl_route` {turnAware, stride 2}. They stand in for modified controller copies. The opinion proposed 40/30/30 (field/ctrl/tier). This run uses 35/30/35 because the tier type is the one the TEST control compares against. Ambusher and edge are leave-out bots and never enter a tuning table. The gates report tables with them separately.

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
| screen | 69,000,000 | one-knob screen |
| tuning | 70,000,000 + | CMA-ES generations |
| round robin | 71,000,000 | every 4-of-8 table |
| call recording | 91,000,000 + | parity, budget, and build checks |

The gate is the `gate_v7` design. For seed s and rotation r, A = rotate([cand, v7, v5, v6], r) and B = rotate([v7′, v7, v5, v6], r) share a match seed, and Δ = place_A(cand) − place_B(v7′). The SE unit is the seed (the mean over its 4 rotations), z = 1.645, and a pass needs at least 200 seeds and an upper bound below 0. Paired comparisons against a reference use the same design on mixture tables.

@@RESULTS@@

## Reproduce

```bash
pip install --user numpy quickjs          # CPU only; node >= 18 on PATH
python3 -m unittest tank.scripted.tests.test_scripted -v
TANK_V812_TREE=/path/to/train-tank-v8.12 python3 -m tank.scripted.freeze_check --seeds 25
python3 -m tank.scripted.evaluate gate --cand controller --seeds 200 --one-v-three 100     # opinion numbers
python3 -m tank.scripted.tune screen --tables 96 --out runs/screen.json
python3 -m tank.scripted.tune cma --gens 36 --tables 80 --sigma 0.2 --out runs/cma
@@REPRO@@
```
