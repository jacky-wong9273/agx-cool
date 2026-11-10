# Tank sc46 — oneCast 0

The measurement on stream `81_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc46_2026-11-10/prereg.json` (sha256 `471a709fbb1424cf24a27898ccd39bc50e481eb2cc146bb8a88ea13128567912`) in commit `c8f880613ff7220ba9c9fdf8a284e6616ec15ecd` before any match on that stream. The candidate, the scorer, and the multi-gate skill counters were pushed in `9bc0c5e5191a30f39c36a252fafb4d3ea4d0101a` before any `81_000_000` output existed.

`closes_family` is false. The verdict is **INCONCLUSIVE**. This dig does not tip MAIN or TEST. An inconclusive place label does not authorize a TEST tip. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST is sc45 version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. The I label bars any tip. This file claims no live MAIN improvement.

## Why

The cooldown line-exit family is still open. sc40 on stream `75_000_000` was NO-GO_HARM: place label I versus sc1 and H versus sc35. sc41 on stream `76_000_000` was I (delta +0.002384259259259259, upper bound +0.010364193633300812). sc42 on stream `77_000_000` was I (delta −0.0005092592592592592, upper bound +0.0044049585779227015). Those three stay open. This dig does not reopen `aimedOn`, `exitAimed`, or the banked suppress, and it does not replay those streams.

sc43 on stream `78_000_000` was PASS S+ with `repairSteps` 8 and was TEST version 5 before the sc45 tip. This file keeps `repairSteps` at 16 and `ammoSteps` at 999. sc44 on stream `79_000_000` was NO-GO_HARM with `turnAware` 0. This file keeps `turnAware` at 1. sc45 on stream `80_000_000` is PASS S+ with `dodge` 0, archived on main and posted as TEST version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. This file keeps `dodge` at 1 and does not stack that ablation. Stream `80_000_000` stays `confirmatory_consumed` by sc45, and this dig does not rewrite it.

sc46 is the sc1 bytes with one parameter change. `oneCast` goes from 1 to 0. `castSkill` stays `if (!(P.oneCast && cast)) me.useSkill(); cast = true`. With `oneCast` 1 the first reached gate in an `onIdle` tick calls `useSkill()` and later gates in that tick are swallowed. With `oneCast` 0 every reached gate calls `useSkill()`. `dodge` stays 1. `turnAware` stays 1. `skillOnThreat` stays 1.

## What

`tank/scripted/candidates/sc46.js` is `tank/scripted/candidates/sc1.js` with two `P` edits. Speech is `sc46`. `oneCast` is 0. The body after `// @@P_END` is the sc1 body. `dodge` stays 1, `turnAware` stays 1, `repairSteps` stays 16, `ammoSteps` stays 999, `skillOnThreat` stays 1, `repairFirstHp` stays 1, `repairHp` stays 2, `ammoAt` stays 1, and `lineStep` stays 1. The fire, skill, star, and wait keys stay at the sc1 values.

The file is 17,630 bytes, sha256 `087ffd2a5fa84a4421a865e99b6d6236f385a15bc313e15448092ad36b1d12fc`. It contains no aim helper and no counter. The skill counts live in the bridge. The wrap reads the existing predicate `!(P.oneCast && cast)` before `cast` becomes true, then calls the same `useSkill` or skips it. `skill_gates` counts reached `castSkill` calls. `skill_queued` counts the calls where `useSkill` runs. `skill_swallowed` counts reached gates where `oneCast` already consumed the cast. `skill_multi` counts `onIdle` calls that reach a second gate. `skill_multi_queued` counts `useSkill` calls on that second-or-later gate. `skill_multi_swallowed` counts swallowed gates on that second-or-later gate. `skill_cast_mismatch` counts a disagreement between the predicate and the queue. The harness folds the command step of a call that reached a second gate into `skill_multi_cmd_hash`.

## Hypothesis

Turning `oneCast` off queues a skill command at every reached gate in the same tick. The engine keeps the first and can reject the rest on cooldown, so extra commands can occupy the 16-command queue. The net place effect versus sc1 is the question. A null file, a place label H, or an inconclusive interval does not tip. A place upper bound below 0, with faults at 0, the early-naked flag down, the integrity counts holding, and a non-null lever, is a PASS. The lever is a difference in `skill_multi_cmd_hash`. A `skill_multi_queued` count above 0 does not by itself make the lever non-null. Stars, kills, and deaths are descriptive and do not change that label.

## Protocol

Stream `81_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD is the same 0.44138757910420257 used by sc40 through sc45. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc46 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35, sc40, sc41, sc42, sc43, sc44, and sc45 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Identical command hashes, and a full command-hash difference whose multi-gate hash still matches, are STOPPED-as-null. A candidate swallow, a reference second-skill queue, a zero candidate second-skill queue, a zero reference second-gate swallow, or a cast mismatch blocks an otherwise passing place result. The runner is `run.sh`.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `cfbc14b320cade618ba9f335124d988eba6ba6c468ac8c389b39dbd853da6550`. Twenty-four matches, 8,520 calls, 0 throws, `checks.ok` true. Max act time is 2.5962790000004787 ms. Seat time at 600 calls is 0.43480226400000055 s.

Parent at the cut: `40286760a79f87793bcf77cef5ba0ce7aa46ba0c`.

## Result

The preregistration commit is `c8f880613ff7220ba9c9fdf8a284e6616ec15ecd`. The alignment commit is `9bc0c5e5191a30f39c36a252fafb4d3ea4d0101a`. The preregistration sha256 is `471a709fbb1424cf24a27898ccd39bc50e481eb2cc146bb8a88ea13128567912`. The run started at `2026-11-10T01:04:45Z` and the evaluate process ended at `2026-11-10T04:19:01Z`. The evaluate progress clock at 43200 of 43200 tasks is 4922 seconds. The harness exit code is 1 because the place upper bound is not below 0. Archive finished at `2026-11-10T04:19:03Z` and the verdict was written at `2026-11-10T04:19:05Z`.

The comparison used seeds `81000000` through `81005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, SE, lower bound, and upper bound exactly, and the early-naked seed mean, SE, and upper bound exactly. The candidate's place mean is 1.4663425925925926. sc1's is 1.4656944444444444.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc46 − sc1 | 1.4663425925925926 − 1.4656944444444444 | +0.0006481481481481481 | 0.0021498451900347024 | −0.0028883471894589376 | +0.004184643485755234 | I |

The primary label is **I**. The interval includes a small improvement and a small harm. That is inconclusive. It is not a pass, and it is not proof that the extra skill commands are safe. `closes_family` is false. Release status is **INCONCLUSIVE**. Nothing is tipped. MAIN stays sc1 version 8. TEST is sc45 version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. The I label bars any tip. PA does not get a TEST tip from an inconclusive place label.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 4,333 of 21,600 paired rows. `skill_multi_cmd_hash` differs on the same 4,333 rows. Outcome rows differ on 2,990. The lever is not null. A non-null lever does not make an inconclusive place result a pass. The harness report still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed.

| Count | sc46 | sc1 |
| --- | ---: | ---: |
| Skill gates | 115,668 | 115,688 |
| Skills queued | 115,668 | 110,812 |
| Skills swallowed | 0 | 4,876 |
| Multi-gate ticks | 4,827 | 4,841 |
| Second-or-later skills queued | 4,858 | 0 |
| Second-or-later skills swallowed | 0 | 4,876 |
| Cast mismatches | 0 | 0 |
| Rows with a multi-gate tick | 4,333 | 4,333 |
| Rows that queued a second skill | 4,333 | 0 |
| Rows that swallowed a second gate | 0 | 4,333 |

sc46 queued a skill on every reached gate and swallowed none. sc1 queued no second skill and swallowed 4,876 second-or-later gates. The mismatch count is 0, so the wrap agrees with `castSkill`. The integrity checks hold. The place label is already I, so those checks do not change the status.

The early-naked flag is down. The rate difference is −4.6296296296296294e-05 (68 rows only on sc46, 69 only on sc1, McNemar p 1.0) and the upper bound is +0.0008516688456414625, under the locked margin of 0.01. The flag does not change the place label.

Stars, kills, and deaths are descriptive and were not place gates. Versus sc1, the seed-clustered star delta is +0.0038425925925925928 (SE 0.008000993276875274, upper bound +0.01700422653305242, lower bound −0.009319041347867232). The descriptive stars-down flag, an upper bound below 0, did not fire. Kills are +0.0025462962962962965 (SE 0.003513491288585014, upper bound +0.008325989466018644). Deaths are +0.0014351851851851852 (SE 0.0024529794157998695, lower bound −0.0025999659538056006, upper bound +0.005470336324175971). The death interval includes both a small drop and a small rise. None of those three counts was a pass bar.

sc35, sc43, sc44, and sc45 were not run. sc40, sc41, and sc42 were not played on this stream. The cooldown line-exit family is not closed. These bytes are not promoted, and stream `81_000_000` is consumed.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.
