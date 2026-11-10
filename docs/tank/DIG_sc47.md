# Tank sc47 — banked-CD leave

The measurement on stream `82_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc47_2026-11-10/prereg.json` (sha256 `0058bc20f5458a41e54a8139e9c0fe764d0dda30be433d630c81dc79d189949b`) in commit `217430c611d7266580144f08e7bc7d8961e9a4d9` before any match on that stream. The candidate, the scorer, and the leave-command counters were pushed in `6dbd16a5b91c27771e392aa091dd289ee99a1731` before any `82_000_000` output existed.

`closes_family` is false. The verdict is **NO-GO_HARM**. This dig does not tip MAIN or TEST. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST stays sc45 version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. This file claims no live improvement.

## Why

sc46 on stream `81_000_000` is `confirmatory_consumed` (place label I) and is not reopened. This file does not stack `oneCast` 0. sc45 on stream `80_000_000` was PASS S+ with `dodge` 0 and is TEST version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. This file does not stack `dodge` 0. sc43 on stream `78_000_000` was PASS S+ with `repairSteps` 8. This file keeps `repairSteps` at 16 and `ammoSteps` at 999. sc44 on stream `79_000_000` was NO-GO_HARM with `turnAware` 0. This file keeps `turnAware` at 1. Those streams stay closed. The preregistration file is unchanged. Its rollback sentence was locked when parent `22b4195f6f3a1474de6f072adc083b344b45a48a` did not list `81_000_000`. This registry lists that stream as `confirmatory_consumed` by sc46, and this measurement does not reopen it.

sc47 is the sc1 bytes plus one gate. `P.bankedCdLeave` goes from absent to 1. When `P.bankedCdLeave && (me.stars|0) >= 1 && !shieldUp && me.skillCd > 0`, that `onIdle` skips the star take, skips the inbound center hold, and does not run `coverWait`. If Chebyshev to the floored center is at most 4, it `goFor`s an unlined cell with `cheb([x,y],c) > 4 && !lined(game, rivals, x, y)`, search cap 300, and returns on success. If it is already outside that band, or the leave path fails, it `aimOrWait`s and returns. The predicate-false path is the sc1 hold, `coverWait`, and `aimOrWait` tail. Fire, dodge, kits, ammo, `lineStep`, casts, and the router stay sc1. `dodge` stays 1. `oneCast` stays 1. `holdR` stays 6. There is no `exitAimed`, no `aimedOn`, and no banked line-exit suppress.

## What

`tank/scripted/candidates/sc47.js` is `tank/scripted/candidates/sc1.js` with speech `sc47`, `P.bankedCdLeave` 1, and the gate above. Every other `P` value is the sc1 value, including `dodge` 1, `oneCast` 1, `turnAware` 1, `repairSteps` 16, `ammoSteps` 999, `skillOnThreat` 1, `repairFirstHp` 1, `ammoAt` 1, `repairHp` 2, `holdR` 6, and `coverWait` 1.

The file is 18,759 bytes, sha256 `81d27703761279ee2c0ec7905c3af7bdd4ac8497a2a404387aaf389f5aa14e15`. The count assignments queue nothing. `leave_cmd_hash` folds the sanitized command step of every call whose observation meets `(stars|0) >= 1 && !shield && skillCd > 0`, on both sides. The lever is a difference in that hash. A leave-take count above 0 does not by itself make the lever non-null.

## Hypothesis

The place effect of the banked-CD leave versus sc1 is the question. A null file, a place label H, or an inconclusive interval does not tip. A place upper bound below 0, with faults at 0, the early-naked margin held, and command hashes differing on predicate-true ticks, would be a PASS. Early-naked may stay flat, because the gate does not fire at zero stars. Stars, kills, and deaths are descriptive and do not change the place label.

## Protocol

Stream `82_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD is the same 0.44138757910420257 used by sc40 through sc46. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc47 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35, sc40, sc41, sc42, sc43, sc44, sc45, and sc46 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Identical command hashes, and a full command-hash difference whose leave hash still matches, are STOPPED-as-null. A reference sc47 count, or a leave-hash difference with no star skip, hold skip, cover skip, or leave take, blocks an otherwise passing place result. The runner is `run.sh`.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `cd4f782d41a7df701a19f338ae893319114d5b0552007177c07f9e6a48a05f6c`. Twenty-four matches, 10,039 calls, 0 throws, `checks.ok` true. Max act time is 2.676240999999635 ms. Seat time at 600 calls is 0.46397793861445236 s.

Parent at the cut: `22b4195f6f3a1474de6f072adc083b344b45a48a`.

## Result

The preregistration commit is `217430c611d7266580144f08e7bc7d8961e9a4d9`. The alignment commit is `6dbd16a5b91c27771e392aa091dd289ee99a1731`. The preregistration sha256 is `0058bc20f5458a41e54a8139e9c0fe764d0dda30be433d630c81dc79d189949b`. The run started at `2026-11-10T05:29:18Z` and the shell recorded the process exit at `2026-11-10T08:16:36Z`. The evaluate progress clock at 43200 of 43200 tasks is 5201 seconds. The harness exit code is 1 because the place upper bound is not below 0. That exit is the measurement. The seed count stays 5400.

The comparison used seeds `82000000` through `82005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, SE, lower bound, and upper bound exactly, and the early-naked seed mean, SE, and upper bound exactly. The candidate's place mean is 1.8663194444444444. sc1's is 1.479375.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc47 − sc1 | 1.8663194444444444 − 1.479375 | +0.3869444444444444 | 0.006135512768430709 | +0.3768515259403759 | +0.39703736294851294 | H |

The primary label is **H**. The lower bound is above 0 at z = 1.645 and at the one-test Bonferroni z of 1.6448536269514715, so the label strength is fw and that comparison's `retire_setting` flag is true. `closes_family` is false. Release status is **NO-GO_HARM**. Nothing is tipped. MAIN stays sc1 version 8. TEST stays sc45 version 6.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 21,184 of 21,600 paired rows. `leave_cmd_hash` differs on the same 21,184 rows. Outcome rows differ on 20,892. The lever is not null. Leave takes do not replace that hash.

| Count | sc47 | sc1 |
| --- | ---: | ---: |
| Predicate entries | 3,848,056 (21,237 rows) | 0 |
| Star skips | 1,396,457 (21,099 rows) | 0 |
| Hold skips | 847,780 (17,415 rows) | 0 |
| Cover skips | 97,934 (19,462 rows) | 0 |
| Leave takes | 216,007 (20,855 rows) | 0 |

sc1's sc47 counts are 0. The leave hash differs, and the candidate records star skips, hold skips, cover skips, and leave takes, so the integrity checks do not fire. The place harm is the measurement of this gate.

The early-naked flag is down. The rate difference is 0.0 (0 rows only on sc47, 0 only on sc1, McNemar p 1.0) and the upper bound is 0.0, under the locked margin of 0.01. Row counts are 3,362 versus 3,362. The margin held, and the rate stayed flat. The place label is unchanged. The place label is already H.

Stars, kills, and deaths are descriptive. Versus sc1, the seed-clustered star delta is −2.2614814814814816 (SE 0.026357951164683917, lower bound −2.3048403111473865, upper bound −2.2181226518155768). Means are 3.3827777777777777 versus 5.644259259259259. Kills are −0.5065740740740741 (SE 0.01103958417574591, upper bound −0.48841395810497207). Means are 3.495509259259259 versus 4.002083333333333. Deaths are −0.564675925925926 (SE 0.007022684560988058, upper bound −0.5531236098231006). Means are 0.7832870370370371 versus 1.347962962962963. The lock does not use those counts as a pass bar. A star upper bound below 0 does not select the status.

sc35, sc43, sc44, sc45, and sc46 were not run. The line-exit family is not closed. Stream `82_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `b7076fbe2f0b834248cdbd1eb86a8fe5f7708f5668e6d0752c5995136bf697b5` (168,781,192 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.
