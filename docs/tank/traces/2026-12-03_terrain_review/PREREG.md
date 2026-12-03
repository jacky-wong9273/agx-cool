# Terrain complexity on official MAIN traces: pre-declared plan

Committed on its own, before the analysis script exists and before any outcome is read against
any map measure. The question, the measure, the bins, the outcomes, the tests and the decision
rule below are fixed by this commit. Later files in this directory implement it and report it;
a deviation from this text is listed in `what.md` as a deviation.

## Question

Jacky's observation: the more complicated the terrain, the weaker the live v10 actor is. Test it
on official MAIN traces only, observe-only, with no weights.

## Data

| Actor | Corpus | Matches (manifest) |
|---|---|---|
| v12, code hash `0330b221…` | `docs/tank/traces/2026-12-01_08hkt` (`jobs/`, `training/`) | 231 |
| v12 | `docs/tank/traces/2026-12-03_08hkt/excluded/v12` | 117 |
| v13, code hash `3f7fbae5…` | `docs/tank/traces/2026-12-03_08hkt` (`jobs/`, `training/`) | 171 |

- `2026-12-02_08hkt` does not exist in this repository (local tree, `main`, and the remote
  branches were searched on 3 Dec 2026).
- v11 (`2026-12-01_08hkt/excluded/v11`, 41 matches, code hash `f597fd34…`) is not a live v10
  league export described in this repository and is out of scope. It may be used to debug the
  script; it is not reported as evidence.
- Unit: one match, our one seat. Admission is the rule of
  `docs/tank/traces/2026-12-03_finetune_review/review.py`: `tank.v10.clones.parse` succeeds and
  the seat's `source_hash` equals the actor's code hash.

## Map

The map of a match is the `map` of our first observation (export line 2), before any terrain is
destroyed. The script compares it with `tank.sim.mapgen.generate(seed)` (seed from the metadata
line) and reports every mismatch. Maps are four-fold rotationally symmetric, so every seat sees
the same terrain up to rotation, and every measure below is rotation-invariant.

## Complexity measures (fixed here)

Interior: the 19 × 19 = 361 cells inside the steel border.

- **Primary, C: blocked share.** The share of interior cells whose tile blocks tanks: steel `s`,
  brick `b`, mound `m`, water `w` (`PASSABLE` is `.g` in `tank/sim/rules.py`).
- Secondary, reported but not used by the decision rule:
  - **S1 detour.** Mean, over ordered pairs of distinct passable cells in the component that
    holds the spawns, of the BFS route length (4-neighbour, through `.` and `g`) divided by the
    Manhattan distance.
  - **S2 sight clutter.** Share of interior cells that block sight (`OPAQUE` = `bms`).
  - **S3 spawn route.** BFS route length from spawn (2, 2) to the centre star site (10, 10); the
    same for every seat by symmetry.
  - **S4 grass.** Share of interior cells that are `g`.
- **Bins.** Terciles of C over the pooled admitted official maps (v12 and v13), cut points from
  the C values alone. A value equal to a cut point goes to the lower bin.

## Outcomes (our seat, fixed here)

- **Primary: place**, 1 (best) to 4, the competition rank of the outcome record (`place_of`, as
  `review.py`).
- Secondary:
  - win (place 1) and fourth (place 4);
  - deaths: `me.deaths` on the last decision row (a final death after our last decision is not
    seen), and eliminated (the `review.py` rule);
  - stars: `me.stars` on the last decision row, and the tick of our first `["pickup", "star"]`
    event (matches without one are counted separately);
  - kills (`me.kills`) and points (`me.score`) on the last decision row;
  - path failures: `["rejected", "go", reason]` events per 100 decision rows, by reason;
  - **stalled go:** among decision rows where we are alive (our `board` entry has alive 1) and
    the applied action contains `go`, the share where our `cell` at the first later row with
    tick ≥ t + 8 is unchanged and `me.deaths` is unchanged. A move takes 3 ticks (2 under
    boost) and a turn at most 1, so 8 ticks is room for a turn and two moves. Rows without
    such a later row are dropped.
- The output has one record per match (job id, actor, file, seed, every measure, every outcome),
  and every example cited in prose carries the job id, the file, the line and the tick.

## Tests (fixed here)

1. **Primary.** OLS of place on z(C) (z over the pooled admitted maps) with an actor indicator,
   matches as units, HC1 robust standard errors. The observation is **supported** when the
   slope is above 0 (worse place on more blocked maps) and its two-sided 95% interval excludes
   0. The same slope is reported per actor.
2. **Terciles.** Per actor and pooled: mean and se of every outcome per C tercile, and the
   high − low difference with an unpaired se.
3. **Secondary measures.** The test-1 slope for each of S1–S4 on place, with Holm adjustment
   over the four.
4. **Training maps.** C and S1–S4 for the train-stream seeds the Stage 2 run used (config
   `seed` 1, stream indices 2,500,000 + n, `guard.match_index`): a fixed sample of 4,000 seeds,
   every 600th index from 2,500,000. Compared with the official maps by quantiles and a
   two-sample Kolmogorov–Smirnov statistic.
5. **Power, stated before the data.** With about 519 matches and a place sd of about 1.1, the se
   of the slope is about 0.05 place per sd of C. A slope near 0.1 place per sd is detected at
   95% two-sided about half the time, and 0.14 about 80% of the time.

## Decision rule (fixed here)

A terrain lever is justified only if test 1 supports the observation, the slope has the same
sign in v12 and in v13, and a secondary outcome shows where the loss comes from. Which lever:

- **Training did not see such maps** (KS p < 0.01, or the official upper tail of C beyond the
  training 99th percentile): a curriculum or weighting on map complexity.
- **Training saw them at the official rate and the actor is still weaker there:** a weighting of
  complex maps in a continuation run is the bounded closed lever left; a features change (the
  9 × 9 window, route features) is documented and not implemented without a simulator test.
- **Path failures (stalled go, `blocked_terrain`) rise with C:** a code-side route or option fix,
  a scripted closed lever with a simulator test.

If test 1 does not support the observation, no terrain lever is implemented, and the estimate,
its interval and the power above are reported.
