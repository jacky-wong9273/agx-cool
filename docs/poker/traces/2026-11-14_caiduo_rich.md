# Richer features for 財多身子弱: the 90% bar fails

**Result: fail.** The predeclared bar asked for exact requested-action agreement of at least 90% and 0 legality faults, on both the expanded holdout and the original four holdout jobs. The expanded holdout is **3950/7838** exact, with **0** legality faults. The original four are **912/1813** exact, with **0** legality faults. Type-only agreement is **5556/7838** and **1289/1813**. This commit is a measurement. It does not add a bot, does not edit `poker/runscript.js`, and does not include a tip recipe.

The policy and the split were sealed in `2026-11-14_caiduo_rich_protocol.json` at `2026-11-14T02:09:23.528697+08:00`, before the new training downloads and before the fit. `poker/caiduo_rich/measure.py` then fit discovery only and scored the holdout once. Counts below are that single score.

## Identity

Poker rank 2 on the live board is still the target entry.

| Read | Value |
| --- | --- |
| Display name | 財多身子弱 |
| Competition | poker-4-cash / `rsi-poker-4.1`, `b70f410e-2e0b-5136-8883-2e81f340cb7e` |
| Entry | `1793c2a2-0309-4ada-b684-63f7b36033f2` |
| Rank, rating, win rate | 2, 2576.61, 40 |
| `is_mine` | false |
| Request | `GET /api/v1/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/leaderboard?limit=10&offset=0` |
| `x-request-id` | `706111b61ca142fdb0a82531f03c073d` |
| `Date` | Fri, 13 Nov 2026 18:03:48 GMT |
| Fetched | `2026-11-14T02:03:49.033930+08:00` |

The same page has `rating_system` `openskill`, `settlement` `per_match`, and `total` 284. A full scan of those 284 rows (`x-request-id` `068c268469ad4bdf89bd1bc5346d43ee`, `3fd6691a03c642689465b363ac971161`, `8a1aec43aeee41b083f8fb4b13fd7073`) found one exact name and zero near-name rows (`財多`, `财多`, `身子`).

The same display name on tank is a different entry and was not sampled. Tank `GET /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/leaderboard?limit=10&offset=0` at `x-request-id` `b7de3e42a84a4690ba5cc11d2640f83a`, `2026-11-14T02:03:49.851573+08:00`, shows entry `d2a6f4d7-7ef0-48cc-8cb2-c652d1d5aad5` at rank 6, rating 3720.58, win rate 29. At 18:24 HKT on 13 Nov that tank row was rank 1. The poker entry id is unchanged from that earlier read. Its rating moved from 2564.62 to 2576.61. Rank and win rate stayed 2 and 40.

`GET /jobs/19893030-539e-4465-ad03-6f5b880ab76e` (`x-request-id` `5e5c848da0ff4806af10212e5a58d8f1`, Fri, 13 Nov 2026 18:02:19 GMT) has no source hash and no player version id. The source may have changed inside the sampled window. Live poker MAIN stays GUI-MOCK-1 v11. This branch does not change it.

## Sample

Unauthenticated `GET /jobs/19893030-539e-4465-ad03-6f5b880ab76e/training.jsonl?seat=3` is HTTP 404, `x-request-id` `2197ddba81754359ab5c3b10c6ecf0a0`, message `任务不存在或无权访问`. The account-key GET is the public projection, schema `agent-tournament.training-export.v3`. Opponent source and weights were not downloaded.

The locked 16-file zip sha256 is `84fb054822b5ccf6ef8c8c8e3d74873ec5789f54457a0638142a24b8f295395c` (637117 bytes), matching `2026-11-13_caiduo_trace_manifest.json` on PR 214. All 16 training sha256 values match that manifest. Fresh account-key GETs of those same 16 files in this run match again (`locked_16_match` 16, mismatches empty).

Match list: four pages of `GET /api/v1/matches?game_id=poker&competition_id=b70f410e-2e0b-5136-8883-2e81f340cb7e&q=財多身子弱&limit=100`, offsets 0, 100, 200, 300. `x-request-id` `39eaf38dc5934b2a8dcd9c05b4047c3a`, `57a505cd4cd549bd8c914b22207433f7`, `48e41085620947efa94c4545b5c45d32`, `4d04e978814746c285d7af7743ed6dd6`. Search `total` was 4462. All 400 rows were succeeded, rated, replay available, six participants, and exactly one exact-name seat.

Selection, written before download: the 8 newest jobs of each place 1–6, union the original 16. Place is `result.ranks[seat] + 1`. That union is 54 jobs (38 beyond the original 16). Finished span `2026-11-12T22:43:14.939321+00:00` through `2026-11-13T18:03:19.176703+00:00`. Place counts are 12, 8, 8, 8, 8, 10 for places 1 through 6.

Holdout rule, also written before download: sort by job id, take indices `i % 4 == 0`, and union the original four ids `030bee54-25ce-4eaa-82e6-2d1215bccef6`, `437cfc0a-a1df-48f6-9cac-da5224ce5c9e`, `63b30272-66da-46fd-986d-25d28f335a97`, `8008d0e0-739a-4ccd-8225-674d768bdad5`. Holdout is 17 jobs. Discovery is 37. The original four sit inside the 17 and are scored again on their own. PR 214 stays unmerged.

Every export: trailer `complete` true, trailer sha256 equals the decision-row bytes, `raw_bytes` matches that length, `rows` matches the decision count, metadata seat equals the requested seat, and `me.player` equals that seat on every decision. Schema faults 0. Decision `fault` fields 0. Metadata `rules_version` is `rsi-poker-4.1` on 54/54 files. The observation's own `rules` string is `rsi-poker-4.0` on 17535/17535 discovery decisions and 7838/7838 holdout decisions. `me.seat` (the chair) equals `me.player` on 2936/17535 discovery decisions and 1291/7838 holdout decisions, so the chair is not the export seat.

Requested action and applied action differ on 717 decisions in the 54-job sample. All 717 are a requested `allin` with no `to`, applied as `raise`. The fit label is the requested object. Those two stay separate in the score.

## Policy that was scored

Legal fields only: street, `me.position`, the 169 hand class and the coarser hand group, this street's bet/raise/all-in count capped at 3, facing (`toCall > 0`), active-player bin, stack/pot bin, pot-odds bin, best five-card category, and a flop/turn flush-draw flag. The ladder and the minimum cell counts are in the protocol. A level is used only when the cell is large enough and its modal requested action is legal here. Ties break by count, then by type order fold, check, call, raise, bet, all-in.

`recent`, the chair, opponent source, and a neural net were left out of the sealed feature set. The ladder was chosen from leave-one-job-out on the original 12 discovery jobs (2467/5743 exact). That number was not the bar, and those four holdout jobs were not used to pick features. After the expanded score, the ladder was not edited.

## Scores

| Set | Exact requested action | Requested type | Exact applied action | Legality faults |
| --- | --- | ---: | ---: | ---: |
| Expanded holdout (17 jobs) | 3950/7838 | 5556/7838 | 3843/7838 | 0 |
| Original four, same policy | 912/1813 | 1289/1813 | 882/1813 | 0 |
| Discovery resubstitution | 10100/17535 | 13424/17535 | 9787/17535 | 0 |

Expanded holdout by street, exact requested action: preflop 3244/4636, flop 471/1836, turn 138/891, river 97/475. The original four: preflop 752/1081, flop 97/408, turn 38/203, river 25/121.

On the expanded holdout, every decision hit L1–L4. Fallback was 0. Among decisions where the seat and the policy both requested `raise`, the chip target `to` matched on 430/2036. The other gaps were 131 within 10 chips, 364 within 11–50, 455 within 51–200, and 656 larger than 200.

Discovery cells with at least 8 decisions, full requested action: the hand-class level L2 has 158 closed cells out of 460, and the cell modal covers 3396/4964 of the decisions in those cells. The coarser level L4 (street, position, raise count, facing) has 0 closed cells out of 81, modal coverage 7291/17497.

The prior coarse table on the same four jobs, from the unmerged PR 214 assessment, was 655/1813 exact and 1029/1813 on cell-modal type, against an always-`raise` type count of 830/1813. This ladder's 912/1813 exact and 1289/1813 type is higher on that frozen set. It is still below 90%.

## Why these features are not a mock

The 90% bar is an exact `{type, to}` match on actions the seat requested. Two separate facts put this ladder under that bar before any appeal to holdout noise.

On discovery, the L2 cells that already have at least 8 decisions agree with one full action on only 3396/4964 of those decisions. That is the modal ceiling of this hand-class key on the mass that is actually repeated. It is under 90%. Discovery resubstitution of the whole backoff policy is 10100/17535, also under 90%. Adding more seats of the same buckets does not turn a 68% modal into a 90% rule.

The holdout shows the same shape. Preflop exact agreement is 3244/4636. Flop, turn, and river are 471/1836, 138/891, and 97/475. Type agreement on the expanded holdout is 5556/7838, so the miss is not only raise sizing. Where the type is already `raise` on both sides, the size still misses on 1606/2036.

A fuller key does line up on discovery, and that is why a compact table is the wrong shape for a pass. Using hole cards, board, action history, stacks, pot, `toCall`, and button, 3 discovery keys still disagree (raise versus call on two keys, and raise-to 201 versus 203 on one). Adding `recent` plus the hand index makes all 17535 discovery keys unique, with 0 disagreements. That check was done after the score, on discovery only, and it did not change the fit. A key that includes the hand index will not recur in a later match. `recent` was already declared out of the sealed feature set. Neither fact is a deployable policy, and neither was scored as one.

Legality faults are 0 because every emitted action was inside `observation.legal`, and every emitted raise sat in `[minRaiseTo, maxRaiseTo)`. The failure is agreement with the seat.

## What remains

A later candidate needs its own written holdout, its own feature set, and the same 90% exact-action bar. The ladder in this protocol cannot clear that bar on its own repeated cells. There is still no player version id, so any later window has to say the source may have moved. Do not download source or weights. Do not post a submission from this score. PR 214 stays a separate docs note. Live `poker/runscript.js` and GUI-MOCK-1 v11 stay as they are.

Raw training files are not in git. `2026-11-14_caiduo_rich_manifest.json` records the 54 sha256 values, the fetch `x-request-id`s, and the hashes of this note, the protocol, the score, and `measure.py`.
