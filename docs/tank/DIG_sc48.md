# Tank sc48 — early cooldown hold

The measurement on stream `83_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc48_2026-11-10/prereg.json` (sha256 `65a85de4281585ce4e7632c581eab352ad8557465a670099893eb25b45723e2e`) in commit `df4813293cf36aeae7a55057e7afaa164c730028` before any match on that stream. The candidate, the scorer, and the hold-command counters were pushed in `33a9ed7b56492cb36a6b36a0bc58f0dde092121f` before any `83_000_000` output existed.

`closes_family` is false. The verdict is **NO-GO_HARM**. This dig does not tip MAIN or TEST. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST stays sc45 version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. This file claims no live improvement.

## Why

sc47 on stream `82_000_000` is `confirmatory_consumed` (place label H, delta +0.3869444444444444, lower bound +0.3768515259403759, PR #192). Walking out after a banked star, with the shield down and the skill on cooldown, was the wrong repair. This file does not restack `bankedCdLeave` and does not invent a milder leave. The 6/46 strict early-naked cell from the 08:46 HKT keep is still unfixed: tick under 400, hp 1, shield down, stars 0, Chebyshev at most 4, and `skillCd` never 0.

sc46 on stream `81_000_000` is `confirmatory_consumed` (place label I) and is not reopened. This file does not stack `oneCast` 0. sc45 on stream `80_000_000` is TEST version 6 with `dodge` 0. This file keeps `dodge` at 1. sc43 keeps `repairSteps` at 16. sc44 keeps `turnAware` at 1. `ammoSteps` stays 999. The sc40–sc42 line-exit family stays open.

sc48 is the sc1 bytes plus one gate. `P.earlyCdHold` goes from absent to 1. `floor(center)` is computed once at the top of `onIdle` and reused. After the unchanged sc1 combat head, `earlyCdHold` with the shield down, `skillCd` > 0, tick < 400, and cheb <= 4 calls `aimOrWait` and returns. That hold stays in the band. It does not `goFor` a cell with cheb > 4. The predicate fires at stars 0. When the predicate is false, the remainder of `onIdle` is the sc1 tail. Fire, dodge, bombs, casts, and the router stay sc1.

## What

`tank/scripted/candidates/sc48.js` is `tank/scripted/candidates/sc1.js` with speech `sc48`, `P.earlyCdHold` 1, and the gate above. Every other `P` value is the sc1 value, including `dodge` 1, `oneCast` 1, `turnAware` 1, `repairSteps` 16, `ammoSteps` 999, `skillOnThreat` 1, `repairFirstHp` 1, `ammoAt` 1, `repairHp` 2, `holdR` 6, `coverWait` 1, and `lineStep` 1. The banked cooldown leave is absent.

The file is 17,915 bytes, sha256 `d0d15059fe040d0df5f445cb41faee2efc47295be258708d1d89bf97efe4f12a`. The count assignments queue nothing. `hold_cmd_hash` folds the sanitized command on every call whose observation meets shield down, `skillCd` > 0, tick < 400, and cheb(cell, floor(center)) <= 4, on both sides. The lever is a difference in that hash. A skip count above 0 does not by itself make the lever non-null. `skill_multi_cmd_hash` stays. `leave_cmd_hash` stays on the merged sc47 harness and is not this lever.

## Hypothesis

Staying in the band and suppressing the star, kit, line, and cover walks while naked on cooldown before tick 400 might improve place versus sc1 without the farm exit sc47 abandoned. The gate fires at stars 0 so it can touch the strict early-naked cell. The measured answer is no. Place is worse, and the early-naked rate rises. The star cost is real and smaller than sc47's star delta of −2.26. Combat-head deaths stay on the sc1 path for ticks that return before the gate. The death interval includes 0.

## Protocol

Stream `83_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD is the same 0.44138757910420257 used by sc40 through sc47. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc48 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35, sc43, sc45, sc46, and sc47 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Identical command hashes, and a full command-hash difference whose hold hash still matches, are STOPPED-as-null. A reference hold count, a hold-hash difference with no star skip, kit skip, line skip, cover skip, or hold-take, or a leave take under the gate, blocks an otherwise passing place result. Rows that never meet the predicate must keep sc1's `cmd_hash`. The runner is `run.sh`.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `4eeee5288c33c13783914725ab12dfa459f9eb9d152319c4f3d5317eef04cbf8`. Twenty-four matches, 9,370 calls, 0 throws, `checks.ok` true. Max act time is 1.9726919999998316 ms. Seat time at 600 calls is 0.3620650763731093 s. `91_000_000` is budget only.

Parent at the cut: `3df80048b57e3f15a1cc0b16c1c4be69bdacfc83`.

## Result

The preregistration commit is `df4813293cf36aeae7a55057e7afaa164c730028`. The alignment commit is `33a9ed7b56492cb36a6b36a0bc58f0dde092121f`. The preregistration sha256 is `65a85de4281585ce4e7632c581eab352ad8557465a670099893eb25b45723e2e`. The run started at `2026-11-10T09:15:22Z` and the evaluate process ended at `2026-11-10T11:01:32Z`. The evaluate progress clock at 43200 of 43200 tasks is 4765 seconds. The harness exit code is 1 because the place upper bound is not below 0. That exit is the measurement. The seed count stays 5400. Archive finished at `2026-11-10T11:05:06Z` and the verdict was written at `2026-11-10T11:05:08Z`.

The comparison used seeds `83000000` through `83005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, SE, lower bound, and upper bound exactly, and the early-naked seed mean, SE, and upper bound exactly. The candidate's place mean is 1.5855787037037037. sc1's is 1.475625.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc48 − sc1 | 1.5855787037037037 − 1.475625 | +0.1099537037037037 | 0.006892482193336829 | +0.09861557049566462 | +0.12129183691174279 | H |

The primary label is **H**. The lower bound is above 0 at z = 1.645 and at the one-test Bonferroni z of 1.6448536269514715, so the label strength is fw and `retire_setting` is true. `closes_family` is false. Release status is **NO-GO_HARM**. Nothing is tipped. MAIN stays sc1 version 8. TEST stays sc45 version 6.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 21,386 of 21,600 paired rows. `hold_cmd_hash` differs on the same 21,386 rows. Outcome rows differ on 21,311. Localization rows are 0. The lever is not null. Skip counts do not replace that hash.

| Count | sc48 | sc1 |
| --- | ---: | ---: |
| Hold entries | 1,225,476 (21,419 rows) | 0 |
| Star skips | 438,040 (21,191 rows) | 0 |
| Kit skips | 194,549 (13,761 rows) | 0 |
| Line skips | 8,310 (5,822 rows) | 0 |
| Cover skips | 32,763 (14,165 rows) | 0 |
| Leave takes | 0 | 0 |
| Hold-observation calls | 1,443,955 | 1,127,300 |

sc1's sc48 skip, hold-take, and leave counts are 0. The hold hash differs, and the candidate records star skips, kit skips, line skips, cover skips, and hold entries, so the integrity checks do not fire. No `goFor` with cheb > 4 was counted under the gate. The place harm is the measurement of staying in the band.

The early-naked flag is up. The rate difference is +0.18189814814814814 (5,373 rows only on sc48, 1,444 only on sc1, McNemar p 0.0) and the upper bound is +0.18786833844444778, above the locked margin of 0.01. Row counts are 7,222 versus 3,293. The flag does not change the place label. The place label is already H, so the flag does not select BLOCKED.

Stars, kills, and deaths are descriptive. Versus sc1, the seed-clustered star delta is −0.9214351851851852 (SE 0.026084932809266683, lower bound −0.9643448996564289, upper bound −0.8785254707139415). Means are 4.788379629629629 versus 5.7098148148148145. That drop is smaller than sc47's star delta of −2.2614814814814816. Kills are +0.017777777777777778 (SE 0.01276827839267688, upper bound +0.038781595733731244). Deaths are +0.004861111111111111 (SE 0.00795062835229756, lower bound −0.008217672528418376, upper bound +0.017939894750640596). The death interval includes 0. The lock does not use those counts as a pass bar.

sc35, sc43, sc45, sc46, and sc47 were not run on this stream. The line-exit family is not closed. `dodge`, `oneCast`, the kit cap, and `turnAware` are not closed. Stream `83_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `be733bd4afea3795d297002fe646b3880b8c55ac2bcb9b88dd5a6d174726711c` (181,362,470 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.

## STOPPED_NOT_REOPENED

These exact moves stay closed:

- `turnAware` 0, sc44 on stream `79_000_000`, place label H.
- `bankedCdLeave`, sc47 on stream `82_000_000`, place label H, lower bound +0.3768515259403759, prereg lock `217430c611d7266580144f08e7bc7d8961e9a4d9`, alignment `6dbd16a5b91c27771e392aa091dd289ee99a1731`, prereg sha256 `0058bc20f5458a41e54a8139e9c0fe764d0dda30be433d630c81dc79d189949b`, verdict `docs/tank/traces/sc47_2026-11-10/verdict.json`, PR #192. No milder leave.
- sc2 kit-or-leave on a naked 0-star cooldown.
- `earlyCdHold`, this measurement, place label H. The predicate is not widened and the tick bound stays `< 400`.

Parks still unused: `repairSteps` 8→4, and `retreatR` alone.

Still open, and not closed by this file: the sc40–sc42 line-exit family, `dodge` 0 as the live TEST bytes, `oneCast` 0 (sc46 label I), and the `repairSteps` 8 kit cap (sc43). `closes_family` is false.
