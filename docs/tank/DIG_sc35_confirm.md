# Tank sc35 confirmatory measurement — stream 73_000_000

**Verdict: PASS.** TEST tank is version 4, sha256 `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`. MAIN stays sc1 version 8, sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. This file does not claim a live MAIN rating change.

The design was locked before any match on this stream. Lock commit `f793cc0ac8ba5bac7ccd7f6dedd990b791a00f7b` at `2026-11-09T04:19:32+00:00`. Preregistration `docs/tank/traces/sc35_confirm_2026-11-09/prereg.json`, sha256 `bd2902b3bb3d5ace902adebc9a6c19652d77e0115d3d5a95ff2a318a95add695`. The run started at `2026-11-09T04:20:07Z`. Parent main is `130e73f0921102c950808c21f306ad68ac049506`.

`tank/scripted/candidates/sc35.js` is the exact blob from `cursor/tank-sc35-20261109-29eb` (`2360316e5cd2bb5b5b6d835de097146d570aaa2b`), sha256 `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`, 18,023 bytes. The behaviour delta versus sc1 is `P.speech` `"sc35"` and `P.ammoSteps` 16. Header comments differ. Every other `P` value is the sc1 value. `approachR` stays 0, `stride` stays 1, `lineStep` stays 1, and the cast path is unchanged. `ammoSteps` was not retuned on this stream.

`tank/runscript.js` is still the sc1 bytes. `poker/runscript.js` is still sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`.

## Why

PR #169 measured these bytes on stream `65_000_000`, 200 seeds. Place mean was 1.43875 versus sc1 1.4575, upper bound −0.002799028534422557. Early-naked was 121/800 versus 120/800, and that one-match gap was the kill. The audit of that kill is McNemar p = 1.0 on 3 versus 2 discordant matches. The place pass was on a reused stream. This measurement is the confirmatory run on the reserved stream.

## Bar

Locked in the preregistration:

1. Place upper bound of (sc35 − sc1), z = 1.645, one-sided, on the 1600 seed-means, is ≤ 0. The SE is the harness SE: sample standard deviation of the seed-means with divisor n − 1, divided by sqrt(n).
2. Errors and fallbacks are 0 on both sides.
3. The lever is non-null. An outcome row is `place`, `stars`, `kills`, `deaths`, `early_naked`, and `stars_at_first_death`. Identical 6400/6400 rows is a null lever.
4. Early-naked is informational. The count, the discordant pairs, and stars, kills, and deaths are recorded. Early-naked does not decide the verdict.

A place upper bound above 0, a fault, a null lever, or a broken harness is a FAIL. The harness `pass` field is `ucb < 0` only. The verdict above is the preregistered bar. The recomputed mean, SE, and upper bound match the harness fields.

## Command

```
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc35.js \
  --ref  tank/scripted/candidates/sc1.js \
  --seeds 1600 --seed-base 73000000 --workers 4
```

The harness is the sc35-branch tree `2360316e5cd2bb5b5b6d835de097146d570aaa2b`. Maps sha256 `786b0716a88e52789146295acee88a8bded9fb0c800504c5f81820042dae91b2`, the same blob as `33e3171002a154a945d362228be1a3d98d2f07d5`. Workers are 4, which is the CLI default and the machine's `nproc`. Wall time 1183 seconds. The progress line reached 12800/12800 at 1182 seconds. Exit code 0.

A one-seed boot on seed base 1 checked that the node bridge starts. That boot is discarded. It is not this result.

## Result

| Check | Result |
| --- | --- |
| Place mean sc35 | 1.469140625 |
| Place mean sc1 | 1.475703125 |
| Delta | −0.0065625 |
| SE | 0.003266973150650793 |
| Upper bound | −0.0011883291671794458 |
| Place upper bound ≤ 0 | Yes |
| Errors / fallbacks | 0 / 0 on both sides |
| Differing outcome rows | 468 / 6400 (300 seeds) |
| Null lever | No |
| Early-naked | 983 versus 986 of 6400. Both 963, only sc35 20, only sc1 23. Exact two-sided McNemar p 0.7607916425613439. Continuity-corrected chi-square 0.09302325581395349, p 0.7603683300552028. Informational. |
| Stars median | 5 and 5. Means 5.59640625 versus 5.57. Sums 35817 versus 35648. |
| Kills | Mean 4.018125 versus 4.00875. Sums 25716 versus 25656. |
| Deaths | Mean 1.335 versus 1.3353125. Sums 8544 versus 8546. |
| Harness exit | 0. Harness `pass` is true because the upper bound is below 0. |

Place sums are 9402.5 and 9444.5. The match-delta sum is −42. Seed-mean minimum −1.5, maximum 0.75, and 158 of 1600 seed-means are nonzero. Match deltas: −3 on 9, −2 on 23, −1 on 84, 0 on 6194, +1 on 70, +2 on 15, +3 on 5.

Long ammo-chase takes, which are accounting and not a pass bar, are 0 on sc35 and 1357 on sc1. Long refusals are 2384 on sc35 and 0 on sc1. Chase-at-1 is 32391 versus 33856. The cap is the behaviour that moved.

Table-type seed-mean deltas, also not a separate bar: ctrl −0.01406926406926407 on 462 seeds, field −0.003064798598949212 on 571, tier −0.003968253968253968 on 567. The sniper slice point delta is +0.016666666666666666 on 105 seeds (SE 0.008469582146353015). The decision statistic remains the pooled upper bound.

QuickJS budget on stream `91_000_000`, 24 matches, 8526 calls, before the tip: throws 0, worst seat 0.5041602288000048 s, 600-call projection 0.4174910514342012 s, `ok` true under the 3 s tip bar. `quickjs` 1.19.4.

## TEST tip

Posted with `python3 -m tank.scripted.post sc35 --post` from the harness tree, key `agx_cool_test_api_key`. `TIP_GO` was `1388f59bc67d`, the first 12 hex of the verified sha256, which is that script's file-identity lock. The pre-check `GET /me/competitions` (`x-request-id` `dcdd70841f324bdab398483d7a694243`) showed TEST tank version 3 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1` and TEST poker version 3 `799ebfe66d31`.

POST **202** `admission_checking` (`x-request-id` `dc71e1bb01fb48db8a5b80e90c926e69`, `request_id` `0e54418a-ec15-5e01-ba74-1535ae18b81f`, `source_sha256` `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`). GET status passed (`x-request-id` `0ff6be68057b41819470260f7ffde9a2`; an earlier poll was still `checking`, `x-request-id` `e4019f5db13640fc8176cc4a74a9fd11`). Confirm POST **201** (`x-request-id` `a4f7f4a53e60498095eac57a016372eb`) at `2026-11-09T04:43:20.007861+00:00`, version **4**, `code_hash` `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`, `code_hash_short` `1388f59bc67d`, entry `active`, `effective` `next_round`.

`GET /me/competitions/4e549814-238e-529f-a048-6dc71fadd109/versions/4` (`x-request-id` `70aed3e0038f49b4bbd8ea0685903f03`) returns source sha256 `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`, 18,023 bytes, equal to the candidate file. Notes `TEST sc35 1388f59bc67d (tank/scripted)`. A later `GET /me/competitions` (`x-request-id` `a1ebd0972bc342f5b9e60ac17d839c1b`) shows TEST tank version 4 and TEST poker still version 3.

A read of the MAIN account (`x-request-id` `02269734a61b44dfa056bb616e1eface`) still shows tank version 8 `ea180f6d482e` and poker version 10 `9fb1d1cdee0b`. Nothing was posted with the MAIN key.

## What this leaves in place

Live MAIN benefit is not claimed. The shipping file stays sc1. The next reading of this candidate is a live TEST window, which this dig does not score. Aimed-line work stays unopened. Streams `74_000_000` and `75_000_000` stay unused. Rows: `docs/tank/traces/sc35_confirm_2026-11-09/`.
