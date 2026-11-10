# Tank sc45 — dodge off

The measurement on stream `80_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc45_2026-11-09/prereg.json` (sha256 `62d1d0906bc67534b70058b9ea763879d1f8c3c8b8f174c4528ba94cecc64c0b`) in commit `4db9246c645f651a85ab88101c873d45e5129567` before any match on that stream. The candidate, the scorer, and the incoming-command counters were pushed in `424df0e151264428767e8fae16c0a3a509f30a2d` before any `80_000_000` output existed.

`closes_family` is false. The verdict is **PASS**. This dig does not tip MAIN or TEST. An offline PASS is left for PA to TEST-tip these bytes. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST stays sc43 version 5 `7696c1ab49949aea930efa65d36ecfc3da9e61e1ac09a73f47874f8746f9c50a`. This file claims no live MAIN improvement.

## Why

The cooldown line-exit family is still open. sc40 on stream `75_000_000` was NO-GO_HARM: place label I versus sc1 (delta +0.006342592592592592, upper bound +0.015313694008074641) and H versus sc35. sc41 on stream `76_000_000` was I (delta +0.002384259259259259, upper bound +0.010364193633300812). sc42 on stream `77_000_000` was I (delta −0.0005092592592592592, upper bound +0.0044049585779227015). Those three stay open. This dig does not reopen `aimedOn`, `exitAimed`, or the banked suppress, and it does not replay those streams.

sc43 on stream `78_000_000` was PASS S+ with `repairSteps` 8 and is TEST version 5. This file keeps `repairSteps` at 16 and `ammoSteps` at 999. sc44 on stream `79_000_000` was NO-GO_HARM with `turnAware` 0. This file keeps `turnAware` at 1. Stream `79_000_000` stays the sc44 confirmatory_consumed row, and this dig does not rewrite it.

sc45 is the sc1 bytes with one parameter change. `dodge` goes from 1 to 0. `dodge()` still calls `incoming()`. The gate `P.dodge && (P.dodgeShielded || !shieldUp) && dodge(...)` does not return. `dodgeShielded` stays 1. This is not sc28, which only set `dodgeShielded` to 0.

## What

`tank/scripted/candidates/sc45.js` is `tank/scripted/candidates/sc1.js` with two `P` edits. Speech is `sc45`. `dodge` is 0. The body after `// @@P_END` is the sc1 body. `turnAware` stays 1, `dodgeShielded` stays 1, `repairSteps` stays 16, and `ammoSteps` stays 999. The fire, skill, star, and wait keys stay at the sc1 values.

The file is 17,631 bytes, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. It contains no aim helper and no counter. The incoming and dodge counts live in the bridge. `incoming_calls` increments when the existing `incoming()` return is a shell. The harness folds that call's command step into `incoming_cmd_hash`. `__dodgeWould` copies `dodge()` without `drive()`. `dodge_would` and `dodge_refused` are soft. `dodge_shield_*` stays the shielded-only counter and is not the lever.

## Hypothesis

Turning `dodge` off removes both the shielded dodge and the naked dodge. The net place effect versus sc1 is the question. A null file, a place label H, or an inconclusive interval does not tip. A place upper bound below 0, with faults at 0, the early-naked flag down, the integrity counts holding, and a non-null lever, is a PASS. The lever is a difference in `incoming_cmd_hash`. A `dodge_refused` count above 0 does not by itself make the lever non-null. Stars, kills, and deaths are descriptive and do not change that label.

## Protocol

Stream `80_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD recomputed from `screen_D.json` is 0.44138757910420257. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc45 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35, sc40, sc41, sc42, sc43, and sc44 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Identical command hashes, and a full command-hash difference whose incoming hash still matches, are STOPPED-as-null. A candidate `dodge()` return, a reference refusal, a mismatch, or a would-count that disagrees with the return or the refusal blocks an otherwise passing place result. The runner is `run.sh`.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `d68355492f136c7c25fb1b7d6fa1aa5e204cc6d6e543e858ccd69d801d0cebb2`. Twenty-four matches, 8,021 calls, 0 throws, `checks.ok` true. Max act time is 2.6040080000000465 ms. Seat time at 600 calls is 0.47520639333668724 s.

Parent at the cut: `13dee1e86cebf64e8fda065800771002697b245a`.

## Result

The preregistration commit is `4db9246c645f651a85ab88101c873d45e5129567`. The alignment commit is `424df0e151264428767e8fae16c0a3a509f30a2d`. The preregistration sha256 is `62d1d0906bc67534b70058b9ea763879d1f8c3c8b8f174c4528ba94cecc64c0b`. The run started at `2026-11-09T23:23:01Z` and the verdict was written at `2026-11-10T00:46:08Z`. The evaluate progress clock is 4457 seconds. The harness exit code is 0 because the place upper bound is below 0.

The comparison used seeds `80000000` through `80005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, SE, lower bound, and upper bound exactly, and the early-naked seed mean, SE, and upper bound exactly. The candidate's place mean is 1.3798611111111112. sc1's is 1.4740972222222222.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc45 − sc1 | 1.3798611111111112 − 1.4740972222222222 | −0.09423611111111112 | 0.005979228678809892 | −0.10407194228775339 | −0.08440027993446884 | S+ |

The primary label is **S+**. Release status is **PASS**. `closes_family` is false. This dig does not tip. PA may TEST-tip these bytes. MAIN stays sc1 version 8. TEST stays sc43 version 5.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 20,859 of 21,600 paired rows. `incoming_cmd_hash` differs on the same 20,859 rows. Outcome rows differ on 20,237. The lever is not null.

| Count | sc45 | sc1 |
| --- | ---: | ---: |
| Would-dodge | 136,314 | 110,964 |
| Dodge refusals | 136,314 (21,156 rows) | 0 |
| `dodge()` returns | 0 | 110,964 (21,156 rows) |
| Naked refusals | 100,619 (20,707 rows) | 0 |
| Shielded refusals | 35,695 | 0 |
| Shielded `dodge()` returns | 0 | 25,841 |
| Dodge mismatches | 0 | 0 |
| `incoming()` shells | 180,668 | 154,027 |

sc45's would-count equals its refusal count, and sc1's would-count equals its return count. The mismatch count is 0, so the dry read agrees with the gate. The integrity checks hold.

The early-naked flag is down. The rate difference is −0.013888888888888888 (1,102 rows only on sc45, 1,402 only on sc1, McNemar p 2.2019991006567745e-09) and the upper bound is −0.010105628090538776, under the locked margin of 0.01. Row counts are 2,968 versus 3,268. The place label is unchanged.

Stars, kills, and deaths are descriptive. Versus sc1, the seed-clustered star delta is +0.3772685185185185 (SE 0.024337445176106524, lower bound +0.33723342120382327, upper bound +0.41730361583321374). Means are 5.97 versus 5.592731481481482. Kills are +0.11245370370370371 (SE 0.01115184901134436, lower bound +0.09410891208004224). Deaths are −0.12643518518518518 (SE 0.007069270086972697, upper bound −0.1148062358921151). Means are 1.2224074074074074 versus 1.3488425925925926. The lock does not use those counts as a pass bar.

sc35, sc43, and sc44 were not run. The line-exit family is not closed. Stream `80_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `4d45a90b8aacf4dd6e961d601bd11cdcde4217c3c2df805bb2cec49afd9d334e` (156,710,568 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.
