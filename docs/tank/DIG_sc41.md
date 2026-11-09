# Tank sc41 — star-preserving cooldown line-exit

The measurement on stream `76_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc41_2026-11-09/prereg.json` (sha256 `45cdacd59b94b20f5ffc3d17dbf7ab09210df8d8495c037ef3a161eab92912ea`) in commit `f836d0b7049846a4e680ccd9783e73ca56fb529f` before any match on that stream.

`closes_family` is false. This dig does not tip MAIN or TEST. The verdict is **INCONCLUSIVE**.

## Why

sc40, PR 179 head `4268adb6f0eb814936561a7b75795ee3dd24db2f`, is sc1 plus a turret-blind clear-line exit at Chebyshev 2. The exit runs only after a shot, and only while the skill is on cooldown. On the locked 5400-seed stream `75_000_000` the place label versus sc1 was **I** (delta +0.006342592592592592, SE 0.0054535570914784485, upper bound +0.015313694008074641). Versus sc35 the label was **H** (lower bound +0.0009526112108751116). That second comparison also changes `ammoSteps` from 16 to 999, so it does not isolate the exit. Stars versus sc1 fell: delta −0.09777777777777778, upper bound −0.06334285139931309. The sc40 note left a later question: an exit that does not give up a star already being taken, on its own preregistration and a fresh stream.

Stream `75_000_000` is `confirmatory_consumed`. This dig does not replay it. Stream `76_000_000` is the fresh stream.

## What

`tank/scripted/candidates/sc41.js` is sc1 plus the two helpers sc40 copied from `tank/scripted/candidates/sc39d.js`. `aimedOn` is 227 bytes, sha256 `d92f2e22295475da27a687d5dc6fb1b77e56d681884517d44a90dedab3edec48`. `exitAimed` is 801 bytes, sha256 `ad8906d2b35d16e41780055e5380433fb4aa750f3560359dc1fad5583388c763`. The function text matches sc39d on this parent. The parameters that differ from sc1 are the speech `sc41` and the aim keys: `aimGuard` 1, `aimR` 2, `aimAvoid` 0, `aimRace` 0, `aimBlind` 1, `aimCdGate` 1. `ammoSteps` stays 999. `starSteps` stays 27. `starRace` stays 0. `lineStep`, the repair keys, and the fire keys stay at the sc1 values.

The guard runs only when the shield effect is absent, `shieldHp` is 0, the skill is on cooldown, and the tank is not spawn-guarded. It sits after `shootIfLined`. Inside that block the sc40 unconditional exit is replaced by the star gate:

```js
if (exposed) {
  const starPu = pickup(game, 'star')[0];
  let takingStar = false;
  if (starPu) {
    const scell = cellOf(starPu);
    const sr = route(me, game, me.cell, atCell(scell), avoid);
    takingStar = !!sr && sr.dist <= P.starSteps;
  }
  if (!takingStar) {
    const A = aimedOn(game, rivals, me.cell[0], me.cell[1]);
    if (A.length && exitAimed(me, game, avoid, rivals, A)) return;
  }
}
```

Two count-only assignments sit on those branches and do not queue a command. `__sc41Exit` increments when `exitAimed` has already queued the step. `__sc41StarHold` increments when the star route is within `starSteps` and `aimedOn` at radius 2 is non-empty, so the exit was not attempted. The hold count does not prove `exitAimed` would have found a safe cell. The `aimAvoid` loop from sc40 remains after the gate and does nothing at `aimAvoid` 0. The pre-shot `aimRace` block remains and does nothing at `aimRace` 0.

The file is 20,469 bytes, sha256 `b626080f212e70ad133c2079121077a5180635a2db7c9b9ed9825daccbc7ad8a`. It is not stacked on sc35.

## Hypothesis

On a naked cooldown decision with a clear line at distance 1 or 2, sc41 steps off only when sc1's own first star is not takeable. When that star's route is within 27 steps, sc41 keeps sc1's later star step. The star loss that showed up on sc40 should not repeat as a clear drop. The exit should still fire on some decisions that have no takeable star. The net place effect versus sc1 is the question. A place win that still collects clearly fewer stars is not a pass under the lock.

## Protocol

Stream `76_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD recomputed from `screen_D.json` is 0.44138757910420257. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400, the same size sc40 used. One primary test, sc41 against sc1, scored by `labels.decide` with `confirmatory=True`. sc35 is not run. sc40 is not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Stars are descriptive: an upper bound below 0 blocks PASS. Errors and fallbacks must be 0. Identical command hashes are implementation-null. Exits and star-holds must both be above 0. The runner is `run.sh`.

`75_000_000` is not touched except to record that sc40 already consumed it. A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `ac825bbfc3f192730dbdc6dce8b2ac8d4e111a9f215fda2e26968c3e9372797d`. Twenty-four matches, 7,980 calls, 0 throws, `checks.ok` true. Max act time is 2.6032740000001553 ms.

Parent at the cut: `1372fd7769ab82208c809114e2287207a9ac6249`.

## Result

The lock commit is `f836d0b7049846a4e680ccd9783e73ca56fb529f`. The preregistration sha256 is `45cdacd59b94b20f5ffc3d17dbf7ab09210df8d8495c037ef3a161eab92912ea`. That commit also contains the scorer and the counter wiring, and it was pushed before any `76_000_000` output existed. The run started at `2026-11-09T12:05:14Z` and the verdict was written at `2026-11-09T14:27:01Z`. The evaluate progress clock is 4155 seconds. The harness exit code is 1 because its pass bit is only an upper bound below 0.

The comparison used seeds `76000000` through `76005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards with `evaluate.se` and matched the harness fields. A separate script that does not import the scorer reproduced the mean exactly and the SE and upper bound to a relative difference below 1e-15, inside the locked 1e-12 bar. The candidate's place mean is 1.476712962962963. sc1's is 1.4743287037037036.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc41 − sc1 | 1.476712962962963 − 1.4743287037037036 | +0.002384259259259259 | 0.0048510239355875695 | −0.005595675114782293 | +0.010364193633300812 | I |

The primary label is **I**. The interval includes a small improvement and a larger harm. That is inconclusive. It is not a pass, and it is not proof that the gated exit is safe. `closes_family` is false. Release status is **INCONCLUSIVE**. Nothing is tipped. MAIN stays sc1 version 8. TEST stays sc35 version 4.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 14,775 of 21,600 paired rows, and outcome rows differ on 13,618. The exit fired 76,604 times, on 20,279 of the 21,600 candidate rows. The star-hold counter fired 48,394 times, on 18,134 rows. That counter is a takeable star together with a non-empty radius-2 line. It does not prove `exitAimed` would have found a safe step. The reference counters stayed at 0. The lever is not null. A non-null lever does not make an inconclusive place result a pass. The harness report still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed.

The early-naked flag is down. The rate difference is +0.0018981481481481482 (512 rows only on sc41, 471 only on sc1, McNemar p 0.2020015992106665) and the upper bound is +0.004300275123243173, under the locked margin of 0.01.

Stars, kills, and deaths are descriptive and were not place gates. Versus sc1, the seed-clustered star delta is −0.013518518518518518 (SE 0.018223630339247114, upper bound +0.016459353389542984, lower bound −0.043496390426580024). The locked stars-down bar is an upper bound below 0. It did not fire. This is not the sc40 clear drop, whose upper bound was −0.06334285139931309. The point estimate is still slightly negative, and the interval includes a loss about as large as 0.043 stars. Kills are −0.00986111111111111 (SE 0.008057711503945554, upper bound +0.0033938243128793268). Deaths are +0.012592592592592593 (SE 0.00540514433828643, lower bound +0.003701130156111416). Deaths are higher, and that bound is above 0. That count was not a pass bar. It is part of why this file is not treated as safe.

sc35 was not run. sc40 was not played on this stream. The cooldown line-exit family is not closed. These bytes are not promoted, and stream `76_000_000` is consumed.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST sc35 version 4 stays `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`. Nothing was posted. No follow-on design is opened here.
