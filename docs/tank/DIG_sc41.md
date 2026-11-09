# Tank sc41 — star-preserving cooldown line-exit

The measurement on stream `76_000_000` is not in this commit. The bytes, the comparison, and the stopping rule are locked by `docs/tank/traces/sc41_2026-11-09/prereg.json` before any match on that stream.

`closes_family` is false. This dig does not tip MAIN or TEST.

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

Not in this commit.
