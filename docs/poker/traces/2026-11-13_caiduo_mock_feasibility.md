# Feasibility: mocking 財多身子弱

**Recommendation: no.** The rank-2, 40% description matches a real poker entry, and that win rate is not a reason to mock it. On a predeclared 12/4 job split, no coarse cell is a closed full action. Holdout exact-action agreement of the discovery mode is 655/1813. Always predicting `raise` already hits 830/1813 of requested types. This is an assessment only. Nothing was trained, posted, or merged.

## Identity

Same display name, two entries, read at 18:24 HKT on 13 Nov 2026.

| Board | Entry | Rank | Rating | `win_rate_percent` | Request |
| --- | --- | ---: | ---: | ---: | --- |
| Poker `b70f410e-2e0b-5136-8883-2e81f340cb7e` | `1793c2a2-0309-4ada-b684-63f7b36033f2` | 2 | 2564.62 | 40 | `fbd995e429864a4b818e2ba6ae0708d9` |
| Tank `4e549814-238e-529f-a048-6dc71fadd109` | `d2a6f4d7-7ef0-48cc-8cb2-c652d1d5aad5` | 1 | 4021.55 | 29 | `6cb0754a407e4e9baa780b235cb19e20` |

Poker page: <https://agx.cool/api/v1/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/leaderboard?limit=10&offset=0> at `2026-11-13T18:24:15.958235+08:00`. `rating_system` `openskill`, `settlement` `per_match`, 284 entries. On that page `gui` is rank 1 at 2570.53 with win rate 25, and poker `duckduck` (`348c573c-f678-4610-847d-c33f53bc334a`) is rank 3 at 2530.16 with win rate 29.

Tank page: <https://agx.cool/api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/leaderboard?limit=10&offset=0> at `2026-11-13T18:24:14.863117+08:00`, 305 entries. Tank `duckduck` (`d0526f5f-dad5-4aa9-912f-512f3ba7b06a`) is rank 2 at 4002.92 with win rate 43.

The sampled target is the poker entry. Rank 2 and `win_rate_percent` 40 are that row. Each board has one exact `財多身子弱` and no near-name row (`財多` / `财多` / `身子`). Item keys actually returned are `display_name`, `entry_id`, `is_mine`, `rank`, `rating`, `win_rate_percent`. `is_mine` is false. There is no `games`, wins numerator, denominator, or time window. Rating is the OpenSkill conservative score the board returns. It is not a win rate, a first-place count, or a mean place.

The tank row is a different `entry_id`. Its win rate is 29, below tank duckduck's 43. The trace budget stayed on the poker row.

## What 40% means

Official UI copy: win rate is first-place finishes divided by counted matches, and ties for first split the win. Integer percents use half-up, so a displayed 40 is an unrounded percent in [39.5, 40.5). The public board shows rating and win rate without match counts. Sources: the live site bundle `https://agx.cool/assets/index-CHX6XWHh.js` and `https://agx.cool/agent-guide.en.md`.

A separate recent head, not the leaderboard ratio: the first two pages of `GET /api/v1/matches?game_id=poker&competition_id=b70f410e-2e0b-5136-8883-2e81f340cb7e&q=財多身子弱` (`x-request-id` `14e529f2e38b410c8ad63edc9bbafd77` and `715677557959464ea6f0c49cef0c5a55`, 18:24 HKT). `total` was 4416. All 200 rows were succeeded, rated, `replay_state` `available`, six participants, and exactly one seat named `財多身子弱`. Places were 84 / 32 / 17 / 17 / 17 / 33 for places 1 through 6. First place is 84/200 = 0.42. A 95% Wilson interval is 0.354 to 0.489. Mean place is 2.75. Finished span `2026-11-12T01:13:20.584916+00:00` through `2026-11-13T10:22:53.854504+00:00` (09:13 HKT 12 Nov through 18:22 HKT 13 Nov). Under half-up, 0.42 would display as 42, so this head is not the set of matches behind the board's 40. The interval still covers 0.40. `4416` is the search total, not a win-rate denominator.

Competition `GET` `f62064fbbcaf45d89fe614548d312d79`: `rules_version` `rsi-poker-4.1`, `match_interval_seconds` 600, `game_id` `poker`, 284 entries. Every kept job has six participants. This is six-max poker, not a two-player format and not tank.

## Sample

Protocol locked in advance: two match-list pages; keep exact-name succeeded rated jobs with a replay; take the two newest jobs of each place 1–6, then fill to 16 by newest `finished_at`; sort those 16 by job id; holdout indices 0, 4, 8, and 12. Discovery exports were read before the map was frozen. Holdout files were downloaded after `rules_frozen.json`.

The 16 seats finish from `2026-11-13T04:52:55.694600+00:00` to `2026-11-13T10:22:53.854504+00:00`. Place counts are 4, 2, 4, 2, 2, 2 for places 1 through 6, because the fill added extra place-1 and place-3 jobs. Public participants have no `entry_id`. The export renames everyone to `Participant 1`–`6` (`seating_id` `williams-private-relabel-v1`). The display name is absent from all 16 files. The link is: public job `display_name` at that seat, requested `seat`, metadata `seat`, every decision `seat`, and `seat_calls`. `observation.me.player` matches that seat on 5743/5743 discovery decisions and 1813/1813 holdout decisions. `observation.me.seat` is the current chair and matches on 977/5743 and 286/1813. Using the chair as the public seat would mix players.

`GET /jobs/{id}` has no version or source-hash field (`x-request-id` `5227b09233cf4114a3453d40eda11a1a` for `19893030-539e-4465-ad03-6f5b880ab76e`). `training_seats` on that unauthenticated detail is `[]`. Unauthenticated `GET /jobs/19893030-539e-4465-ad03-6f5b880ab76e/training.jsonl?seat=3` is HTTP 404, `x-request-id` `fd0206aa354e46d2b80a5308be2559bd`, message `The job was not found or access is denied.` The account-key GET of the same path is HTTP 200 and is the public projection: schema `agent-tournament.training-export.v3`, `observation_semantics` `recorded_policy_input`, `rules_version` `rsi-poker-4.1`, no source, no weights. All 16 outcomes say 240 hands.

Header `complete` is false on 16/16. Trailer `export_complete.complete` is true on 16/16, and `rows` equals the decision count. Trailer `sha256` matches the sha256 of the decision-row bytes (newline-terminated) on 16/16, and that length equals `raw_bytes`. The integration guide does not spell this preimage. Faults are 0/5743 and 0/1813.

`me.cards` has length 2 on every decision. Other `players` objects have no `cards` or `hole` field (0 such fields). The recorded input is that seat's legal view. Opponent hole cards are not in it. Requested `action` and referee `applied_action` are separate. They differ in type on 182/5743 discovery decisions and 48/1813 holdout decisions, and every one of those is a requested `allin` with no `to` applied as `raise` whose `to` equals `maxRaiseTo` and `stack + bet`.

## Rules

Fit only on discovery, features `(street, facing, position)` with `facing` when `toCall > 0`. A cell is closed when it has at least 8 discovery decisions and one value covers all of them.

- Always `raise`: discovery 2630/5743, holdout 830/1813.
- Cell modal requested type, unseen cells would fall back to `raise` (holdout had no unseen cell): discovery 3178/5743, holdout 1029/1813. Lift over always-raise on holdout is 199/1813.
- Cell modal full action object `{type, to}`: discovery 1930/5743, holdout 655/1813.
- Decisions sitting in a type-closed discovery cell: 192/5743 discovery, 44/1813 holdout. Those three cells are postflop open raises: flop UTG 86/86, flop BTN 56/56, turn CO 50/50. They are not closed once `to` is included.
- Full-action closed cells with n ≥ 8: 0. Coverage 0/5743 and 0/1813.

Preflop facing a bet is mixed in every position on discovery. The largest cell, preflop facing CO, is 604 decisions with fold 227, raise 190, call 176, all-in 11. Postflop open-raise sizes are also spread: of 1279 such raises, the 0.05-grid bins of `to/pot` are led by 0.40 (406) and 0.15 (389). That dispersion was not turned into a size rule and was not scored on holdout.

Zero closed full-action cells is a statement about this feature set. It is not a learned-net accuracy and it is not proof that no function of the legal observation can fit the seat. The prior duckduck closed-rule remark was not remeasured here. The duckduck training fetch (`bc-cd9be644-92f0-5003-b7c0-5a0b52db1a66`) established the same authenticated export path; it did not contain the 0% rule result.

## Why this is not the better mock

Poker duckduck's displayed win rate on the same read is 29, and its rating is 2530.16 against 2564.62. The 40 versus 29 gap is real and is still a first-place rate, not a clonable policy. Tank duckduck's win rate is 43 against this display name's tank win rate of 29, so the tank row is the weaker win-rate case. A high public win rate does not supply a closed action rule. The coarse table's holdout type rate, 1029/1813, is only 199 decisions above always-raise. Exact actions, which a mock would have to emit, agree on 655/1813.

`gui` already has a separate poker tables-and-rules mock (PR 211) with its own holdout. This sample did not refit that method. Nothing here promises an exact clone or a higher win rate.

## What a later candidate would need

A new protocol, before fitting: a larger job-level holdout than 4, an action-agreement bar set in advance, and features that can include `me.cards`, stack, and pot odds. Score requested `action` and `applied_action` separately, and keep `allin` distinct from the applied raise. Keep `me.player` as the export seat. There is still no official player version id, so a fit would have to say the source may have changed inside the window. Do not download source or weights. Do not post it from this evidence.

Raw seats, the frozen map, and the fetch receipts are in the artifact zip, not in git.
