# Tank sc40 — cooldown clear-line exit at radius 2

The measurement on stream `75_000_000` is not in this commit. The bytes, the comparisons, and the stopping rule are locked by `docs/tank/traces/sc40_2026-11-09/prereg.json` before any match on that stream.

## Why

Live sc1 still dies at 1 hp in the center with the shield down and the skill on cooldown. On the 12:43 HKT window, 9 of 48 fresh matches are that strict early-naked shape, and `skillCd` on all 9 is between 18 and 96, so the sc1 cast cannot fire. A clear line at one or two cells is a different event from a clear line farther out.

The 12hkt training exports archived under `docs/tank/traces/sc40_2026-11-09/live/` give these naked-cooldown loss rates. Loss means an hp drop or death whose observing tick falls in `[t, t+6)`. The denominator is naked-cooldown decisions in the selected matches, not a population rate.

| Band | Decisions | Losses | Rate |
| --- | ---: | ---: | ---: |
| Clear line, any distance | 3315 | 129 | 0.0389 |
| Lined, Chebyshev 1 | 195 | 60 | 0.3077 |
| Lined, Chebyshev 2 | 140 | 19 | 0.1357 |
| Lined, Chebyshev 3 | 78 | 4 | 0.0513 |
| Lined, Chebyshev 4–5 | 73 | 4 | 0.0548 |

Distance 3 and beyond sits next to the clear-line baseline. Radius 5, which is the sc39d setting, would spend steps on those farther lines. Radius 2 is the band where the lined rate is actually elevated. That choice is locked here. It is not a radius search on stream `75_000_000`.

PR 176, now `083de93`, already ran the five-arm screen on stream `74_000_000`. The selected turret-aware arm lost its required comparison with the turret-blind control, so this dig does not use turret aim. Stepping off the line before a shot was harmful on that screen. Leaving the cooldown gate off was harmful on that screen. Those two constraints stay: the exit is after `shootIfLined`, and it runs only while `skillCd > 0`. The screen's place estimate for the blind arm is exploratory. It is not a pass and it is not a prior for this test.

sc35 is the current TEST file and is not the base. Its confirmatory interval against sc1 on stream `73_000_000` was negative, and the extra `74_000_000` interval was positive. The pooled question is not settled. sc40 therefore keeps sc1's `ammoSteps` of 999. The primary reference is sc1. sc35 is measured so a harm finding against the TEST file is visible. It cannot grant the pass.

## What

`tank/scripted/candidates/sc40.js` is sc1 plus two functions copied from `tank/scripted/candidates/sc39d.js` at `4c6497fd2bb560c9b9e8e308399098727b7c95be`. `aimedOn` is 227 bytes, sha256 `d92f2e22295475da27a687d5dc6fb1b77e56d681884517d44a90dedab3edec48`. `exitAimed` is 801 bytes, sha256 `ad8906d2b35d16e41780055e5380433fb4aa750f3560359dc1fad5583388c763`. The function text matches. The parameters that differ from sc39d are the base (`ammoSteps` 999, not 16), the speech `sc40`, and `aimR` 2 instead of 5. `aimGuard` is 1, `aimBlind` is 1, `aimRace` is 0, `aimAvoid` is 0, and `aimCdGate` is 1.

The guard runs only when the shield effect is absent, `shieldHp` is 0, the skill is on cooldown, and the tank is not spawn-guarded. It looks for any clear line inside Chebyshev 2, ignoring the rival turret. If a safe orthogonal step exists, it takes one step. A shot that `shootIfLined` can take happens first. At distance 3 the candidate matches sc1 on the decision cases. With `skillCd` 0 it still casts. With a live shield it does not step away.

The file is 19,729 bytes, sha256 `5f302cc7af14226cac0735d9ad64aba34442862d84739f3b4819fdd4586a1daa`. No earlier candidate in this repo or in PR 176 uses the name sc40.

## Causal expectation

On a naked cooldown decision with a clear line at distance 1 or 2, and a passable cell that leaves every such line, sc40 spends the turn stepping off instead of continuing the sc1 route. That should remove some close-line hp losses. It should also give up some star and ammo steps on those same turns. Distance 1 often has no orthogonal cell that is off the line, so many of those decisions stay on the sc1 command. The net place effect is the question. A radius of 2 should move fewer decisions than radius 5, so both the loss reduction and the star cost should be smaller than the explored blind arm.

## Traces

Twenty-seven own-entry MAIN training exports are in `live/training/`, with checksums, source ids, URLs, and HKT timestamps in `live/training_manifest.json`. Every file hashes to sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, version id `d7d4a927-d205-4c3b-a7f6-eb753309e16d`. Nine are strict early-naked matches and twelve are place 1. Thirteen replays are in `live/replay/`: the nine early deaths and four of the wins. `live/mechanism_summary.json` and `live/mechanism_deaths.json` are the band counts and the per-death line readout. They are not a rate for the whole ladder.

The QuickJS budget on the locked file is `budget.json`, sha256 `43ac60f5977df765808dd47c77a69c6d5686b294722b22b4edd989480632aaee`. Twenty-four matches on seed base `91_000_000`, 0 throws, `checks.ok` true. Max act time is 2.36 ms.

## Protocol

Stream `75_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD is 0.44138757910420254 from the 400 seed means in `screen_D.json`. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5354 seeds. The lock is 5400. One primary test, sc40 against sc1, scored by `labels.decide` with `confirmatory=True`. sc35 is a harm report. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Errors and fallbacks must be 0. Identical command hashes are implementation-null. The runner is `run.sh`. Shards, not a second sample size, are how the rows are stored.

`76_000_000` is untouched. Stream `65_000_000` and stream `74_000_000` are not confirmation. A 16-seed wall-clock check on `65_000_000` was used only to see that the harness finishes; its place result was not kept.

## What this commit does not do

It does not edit `tank/runscript.js`. It does not post MAIN or TEST. It does not treat an offline result as a live rating. The result commit, after the locked run, is the one that can say whether the primary bound cleared.
