# Tank sc42 — banked-star suppress on the cooldown line-exit

The measurement on stream `77_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc42_2026-11-09/prereg.json` (sha256 `ebe00c05f8b3d85b06ad661c282159478c5d34c45707493614285355b4b8a145`) in commit `38d1f422c209ba6c6298328fef38050f46df030a` before any match on that stream. Commit `486c043a41e13fef93ff7c0f65bf622c2be820b6` put the candidate, the scorer, and the tests on that same hash and was pushed before any `77_000_000` output existed.

`closes_family` is false. This dig does not tip MAIN or TEST. The verdict is **INCONCLUSIVE**.

## Why

sc40, archived by PR #179, is sc1 plus a turret-blind clear-line exit at Chebyshev 2. The exit runs only after a shot, and only while the skill is on cooldown. On the locked 5400-seed stream `75_000_000` the place label versus sc1 was **I** (delta +0.006342592592592592, upper bound +0.015313694008074641). Versus sc35 the label was **H**. Stars versus sc1 fell (upper bound −0.06334285139931309).

sc41, archived by PR #181, is that exit except when `pickup('star')[0]` has a route of length at most `starSteps`. On stream `76_000_000` the place label versus sc1 was **I** (delta +0.002384259259259259, upper bound +0.010364193633300812). The star upper bound was +0.016459353389542984, so the clear star drop did not repeat. Deaths were descriptively higher (lower bound +0.003701130156111416). The lever was not null. That result does not close the family and it does not tip.

sc42 is the sc41 exit with one more predicate: do not call `exitAimed` when `(me.stars|0)` is not 0. A star already in hand stays in hand. When the tank is unbanked and the first star is not takeable, the exit still runs.

Stream `75_000_000` is `confirmatory_consumed` by sc40. Stream `76_000_000` is `confirmatory_consumed` by sc41. This dig does not replay either stream and does not reopen 65M, 73M, or 74M. Stream `77_000_000` is the fresh stream.

## What

`tank/scripted/candidates/sc42.js` is sc1 plus the two helpers sc40 copied from `tank/scripted/candidates/sc39d.js`. `aimedOn` is 227 bytes, sha256 `d92f2e22295475da27a687d5dc6fb1b77e56d681884517d44a90dedab3edec48`. `exitAimed` is 801 bytes, sha256 `ad8906d2b35d16e41780055e5380433fb4aa750f3560359dc1fad5583388c763`. The function text matches sc39d and sc40 on this parent, and it matches the sc41 helpers at PR #181 head `b5652a587ce488e8827c4242706fceaaf5f5fab0`. The parameters that differ from sc1 are the speech `sc42` and the aim keys: `aimGuard` 1, `aimR` 2, `aimAvoid` 0, `aimRace` 0, `aimBlind` 1, `aimCdGate` 1. `ammoSteps` stays 999. `starSteps` stays 27. `starRace` stays 0. `lineStep`, the repair keys, and the fire keys stay at the sc1 values.

The guard runs only when the shield effect is absent, `shieldHp` is 0, the skill is on cooldown, and the tank is not spawn-guarded. It sits after `shootIfLined`. Inside that block the exit requires both an untaken star and an unbanked tank:

```js
if (exposed) {
  const starPu = pickup(game, 'star')[0];
  let takingStar = false;
  if (starPu) {
    const scell = cellOf(starPu);
    const sr = route(me, game, me.cell, atCell(scell), avoid);
    takingStar = !!sr && sr.dist <= P.starSteps;
  }
  if (!takingStar && (me.stars|0) === 0) {
    const A = aimedOn(game, rivals, me.cell[0], me.cell[1]);
    if (A.length && exitAimed(me, game, avoid, rivals, A)) return;
  }
}
```

Three count-only assignments sit on those branches and do not queue a command. `__sc42Exit` increments when `exitAimed` has already queued the step on the unbanked branch. `__sc42BankedSuppress` increments when `(me.stars|0)` is not 0, the first star is not takeable, and `aimedOn` at radius 2 is non-empty. `exitAimed` is not called on that branch. The count does not prove `exitAimed` would have found a safe cell. `__sc42StarHold` increments when the star route is within `starSteps` and `aimedOn` is non-empty. That hold is descriptive and is not a pass gate. The `aimAvoid` loop from sc40 remains after the gate and does nothing at `aimAvoid` 0. The pre-shot `aimRace` block remains and does nothing at `aimRace` 0.

The file is 20,804 bytes, sha256 `b724f29626d03748030faefc590f81851f60cce7e0f60968d6e5d73631b5ddb7`. It is not stacked on sc35.

## Hypothesis

On a naked cooldown decision with a clear line at distance 1 or 2, sc42 steps off only when sc1's own first star is not takeable and the tank is not already holding a star. When a star is banked, sc42 keeps the sc1 command instead of stepping off. The exit should still fire on some decisions where `stars` is 0. The net place effect versus sc1 is the question. A place label of I or H does not tip. A null lever does not tip.

## Protocol

Stream `77_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD recomputed from `screen_D.json` is 0.44138757910420257. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400, the same size sc40 and sc41 used. One primary test, sc42 against sc1, scored by `labels.decide` with `confirmatory=True`. sc35 is not run. sc41 is not played on this stream. sc40 is not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Stars, deaths, kills, exit counts, banked-suppress counts, and exits on rows whose final star total is 0 are descriptive. A star upper bound below 0 does not block PASS. That is a difference from the sc41 lock, and it was written in the preregistration before the run. Errors and fallbacks must be 0. Identical command hashes are implementation-null. Exits and banked suppressions must both be above 0 for a place pass. The runner is `run.sh`.

`75_000_000` and `76_000_000` are not touched except to record their existing statuses. A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `07c74ed72fc10f2ed1bcff8fabf261ed1d4c6d8ba32c4ed4a1fc992819681514`. Twenty-four matches, 8,355 calls, 0 throws, `checks.ok` true. Max act time is 2.4534449999999985 ms.

Parent at the cut: `607315282d67ac012ddc4e177ab438e215c4ede4`.

## Result

The preregistration commit is `38d1f422c209ba6c6298328fef38050f46df030a`. The alignment commit is `486c043a41e13fef93ff7c0f65bf622c2be820b6`. The preregistration sha256 is `ebe00c05f8b3d85b06ad661c282159478c5d34c45707493614285355b4b8a145`. The run started at `2026-11-09T15:04:57Z` and the evaluate process ended at `2026-11-09T17:20:16Z`. The harness progress clock is 4297 seconds. The harness exit code is 1 because its pass bit is only an upper bound below 0. Archive finished at `2026-11-09T17:20:18Z` and the verdict was written at `2026-11-09T17:20:19Z`.

The comparison used seeds `77000000` through `77005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards with `evaluate.se` and matched the harness fields exactly. A separate script that does not import the scorer reproduced the mean, the SE, and the upper bound exactly, which is inside the locked relative tolerance of 1e-12. The candidate's place mean is 1.4747222222222223. sc1's is 1.4752314814814815.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc42 − sc1 | 1.4747222222222223 − 1.4752314814814815 | −0.0005092592592592592 | 0.0029873664663720126 | −0.005423477096441221 | +0.0044049585779227015 | I |

The primary label is **I**. The interval includes a small improvement and a small harm. That is inconclusive. It is not a pass, and it is not proof that the banked suppress is safe. `closes_family` is false. Release status is **INCONCLUSIVE**. Nothing is tipped. MAIN stays sc1 version 8. TEST stays sc35 version 4. PA does not get a TEST tip from an inconclusive place label.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 3,591 of 21,600 paired rows, and outcome rows differ on 3,440. The exit fired 14,137 times, on 7,008 of the 21,600 candidate rows. The banked-suppress counter fired 98,396 times, on 20,181 rows. That counter is a banked star, a first star that is not takeable, and a non-empty radius-2 line. It does not prove `exitAimed` would have found a safe step. The star-hold counter fired 48,410 times, on 18,045 rows. That counter is descriptive. The reference counters stayed at 0. The lever is not null. A non-null lever does not make an inconclusive place result a pass. The harness report still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed.

Rows whose final star total is 0 number 332. The exit counter is positive on 303 of them, and those rows hold 1,001 of the exit increments. Every exit increment is itself a decision where `(me.stars|0) === 0`, so the exit still fires on unbanked decisions. Those counts were not a pass gate.

The early-naked flag is down. The rate difference is −0.00009259259259259259 (475 rows only on sc42, 477 only on sc1, McNemar p 0.9741472028012864) and the upper bound is +0.002284421084420152, under the locked margin of 0.01.

Stars, kills, and deaths are descriptive and were not place gates. Versus sc1, the seed-clustered star delta is +0.004861111111111111 (SE 0.009814517901774185, upper bound +0.021005993059529646, lower bound −0.011283770837307423). The descriptive stars-down flag, an upper bound below 0, did not fire. The point estimate is slightly positive, and the interval includes a loss of about 0.011 stars. Kills are −0.00625 (SE 0.004681541964454472, upper bound +0.0014511365315276062). Deaths are −0.0008333333333333334 (SE 0.0030205373712742056, lower bound −0.005802117309079402, upper bound +0.004135450642412735). The death interval includes both a small drop and a small rise. None of those three counts was a pass bar.

sc35 was not run. sc41 was not played on this stream. sc40 was not played on this stream. The cooldown line-exit family is not closed. These bytes are not promoted, and stream `77_000_000` is consumed.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST sc35 version 4 stays `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`. Nothing was posted. No follow-on design is opened here.
