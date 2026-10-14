# Tank v6 and top-player trace analysis (2026-10-14)

Correction 2026-10-14: damage-taken figures here counted shield-blocked hits (replay logs a damage-1 hit even when the shield absorbs it). Actual hp lost: v6 ~8.4/match, Anoxia D ~7.7/match. See 2026-10-14_penumbra.md (PR #22).

Status: analysis only. The items under "v7 leads" are **leads to confirm**, not decisions (no-overfitting rule: n is small and the fields are uneven).

## Data sources
- Our v6 traces (version 6, tipped about 19:45 HKT): PR #20, branch `cursor/tank-v6-feedback-tip-e377`, files `docs/tank/traces/2026-10-14_v6_<job>_{job.json,replay.json,training.jsonl}`.
  - 0fb4a326-a14e-443e-a250-7975a4b1c5fb
  - 5763ebf1-4f56-43c0-b438-3e9057a0ca9d
  - 7a873244-d5c5-44cc-8274-27ce7334c137
- Leaderboard: `GET https://agx.cool/api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/leaderboard`. Read 2026-10-14 about 20:33 HKT: #1 Anoxia D 87% (rating 3160.37), #2 hhx200405 39%, #3 Jason Su 23%, #4 Wade Gentry I 23%, #5 重生之KENNY 29%.
- Public job list: `GET https://agx.cool/api/v1/jobs?game_id=tank&public_only=true&status=succeeded&limit=100&offset={0..400}` (500 jobs).
- Replays: `GET https://agx.cool/api/v1/jobs/{job_id}/replay.json` (schema agx.public-replay.v1). The raw replays are not committed; fetch them again by id.
- PLAN_v6 §9 public matches (PR #19), full ids:
  - 7fc859a7-86a7-43cd-b0a9-b989de185024
  - 6ad18cf2-2491-4201-92a1-e53643708478
  - b0837ff1-303b-4b67-8852-c5faf71a9aaa
  - 0b639d1b-9c3f-49ec-acbe-623041d303b3
  - c297f4cb-c18d-44b5-970c-9894fc4506a6
  - a04f3b68-48b4-4a70-919d-e47477783543
  - 4307202c-7884-45a4-8485-06841d613d4e
- Anoxia D's 16 most recent public matches: full ids in `data/ids.txt` (lines 8–23; lines 1–7 are the PLAN_v6 set), newest first: c031f499-64fe-4596-a142-51848f1ff43d, 122c2175-5957-4f53-810c-2941814a8a84, ea7a7d7e-36c1-43a5-bf37-e1bba8448e59, b891dfff-932d-40a3-8820-d3bc61a92651, 6d6e5931-fa70-4066-a4fb-663710130cf7, ce03fe4d-a727-499a-af69-d37daa2d58d6, a69975fa-cec0-4767-8b6b-832c716a8d89, 7bea3250-f7fa-4d55-9669-fad1226ed11e, 66b92f59-4bba-4d64-9b68-1d4ea69ab84f, 99ac6236-5de2-41f0-8ee1-49ed2b12728e, cbb1511c-bd19-4631-bf4d-f9260e3b3deb, c8654da5-90df-4add-9c90-685e8c0fa1a8, and the full ids for 475609d9, d7262e01, 4188714b, dc40456b in ids.txt.
- Scripts: `scripts/an.py` (v6 per-star pass), `scripts/gen.py` (per-player metrics across all replays). Derived data: `data/stars.json`, `data/rows.json`, `data/ids.txt`. The scripts read local replay copies; the file paths in them point to box scratch files and need adjusting.

## Methods and definitions
- Our seat is 2 in all v6 jobs (`is_mine` in job.json). Ranks are 0-based (0 = 1st).
- Frames are deduplicated by `state.tick`. Event `frame` is the simulation tick (checked: a star spawned at tick 50 was picked up at event frame 66).
- Star spawn: first tick a new star `id` appears in `pickups`. Winner: the `pickup` event with that id.
- Distance: from cell (int x, int y) to the site, Chebyshev and Manhattan.
- **Contested, loose (an.py):** we won, or our Manhattan distance at pickup is lower than at spawn by more than 1, or we ended within 2.
- **Contested, strict (gen.py):** we won, or (alive at pickup and the Manhattan distance dropped by 2 or more). "Favoured" means our Manhattan distance at spawn was strictly lower than the nearest live rival's (ties count as unfavoured).
- Contest window: spawn → pickup + 10 ticks (hp and damage); deaths counted until pickup + 20.
- Shield up: `effects.shield` or `shield_hp > 0`.
- **Line of sight** (counterfactual): the collector is on the same row, column, or diagonal as us, and no `b`/`s`/`m` tile from the static map lies between us. Bricks destroyed during the match are ignored, and grass and water are treated as transparent.
- **Idle:** alive and (x, y) unchanged from the previous tick (an.py also requires `moving` to be false). The tile comes from `public_static` map tiles at our cell. "Open" = `.`, grass = `g`. Cells that read as `b` while we stand on them are probably destroyed bricks or edge rounding.
- Center time: Chebyshev distance of 3 or less from (10, 10).
- Wait share was not computed from training.jsonl decisions; idle share stands in for it.

## Findings: our v6 (3 matches, all 1st of 4 by last standing)
| job | place | score | stars | kills | deaths (ticks) | early <400 | shots/hits | idle share | idle `.`/`g`/other |
|---|---|---|---|---|---|---|---|---|---|
| 0fb4a326 | 1 | 46 | 13/14 | 6 | 2 (268, 453) | 1 | 39/15 (38%) | 34% | 171/12/65 |
| 5763ebf1 | 1 | 16 | 5/10 | 2 | 3 (381, 597, 858) | 1 | 45/9 (20%) | 37% | 89/161/48 |
| 7a873244 | 1 | 33 | 8/12 | 5 | 2 (211, 396) | 2 | 45/19 (42%) | 38% | 49/208/0 |
| total | 3 wins | 95 | 26/36 | 13 | 7 | 4 | 129/43 (33%) | 36% | 309/381/113 |

- **Contests:** we won 26 stars (+52 points). Loose test: 2 contested losses (5763 star 3, a distance tie with seat 1; 5763 star 84, we approached at 1 hp into a shielded seat 3 and died at tick 381). They cost about 2 hp and 1 death. The other losses were not contested, but 7a87 star 45 (cloak seat 1 killed us, tick 211) and star 87 (died at tick 396) still cost a life in the window.
- **Counterfactual "shoot the collector":** 7 rival pickups with us alive. All 7 collectors were within 8 cells (Chebyshev); 4 were on a clear line. 5 of 7 collectors had 3 hp, and both 2-hp collectors had shield up. 0 of 7 were killed by anyone within 20 ticks. It would not have paid.
- **Idle:** 309 ticks idle on open ground (about 14% of 2,201 alive ticks, 38% of idle). Damage while idle: 7 hp on open vs 3 hp on grass, about 0.023 vs 0.008 hp per tick.

## Findings: top players vs v6 (per-match averages, strict contest test)
| | Anoxia D (19) | hhx200405 (9) | Jason Su (8) | Wade Gentry I (11) | 重生之KENNY (7) | our v6 (3) |
|---|---|---|---|---|---|---|
| wins / avg place | 63% / 1.89 | 56% / 1.67 | 25% / 2.25 | 9% / 2.45 | 0% / 2.71 | 100% / 1.00 |
| loadout | shield | shield | shield | shield | shield | shield |
| score | 30.4 | 23.9 | 22.6 | 18.6 | 15.6 | 31.7 |
| stars / kills | 9.2 / 3.4 | 5.9 / 3.2 | 7.0 / 2.4 | 5.8 / 2.1 | 4.0 / 1.9 | 8.7 / 4.3 |
| deaths (early) | 2.0 (0.9) | 1.8 (0.8) | 2.2 (0.8) | 2.6 (0.7) | 2.0 (1.0) | 2.3 (1.3) |
| shots / hit rate | 50 / 35% | 47 / 35% | 49 / 24% | 54 / 28% | 49 / 31% | 43 / 33% |
| damage taken / blocks / skill uses | 13.3 / 5.6 / 6.3 | 12.8 / 3.6 / 3.9 | 13.9 / 5.2 / 6.0 | 15.7 / 6.3 / 6.5 | 14.0 / 5.0 / 6.6 | 12.7 / 4.7 / 5.7 |
| center ≤3 | 74% | 53% | 56% | 52% | 52% | 74% |
| grass | 14% | 27% | 15% | 19% | 19% | 27% |
| idle / idle on open | 36% / 29% | 53% / 36% | 47% / 38% | 44% / 34% | 41% / 31% | 36% / 14% |
| favoured spawns: approached / won | 95% / 95% (n=138) | 87% / 84% | 93% / 93% | 89% / 85% | 73% / 67% | 92% / 92% |
| unfavoured: approached / won | 69% / 22% (n=196) | 45% / 12% | 60% / 13% | 60% / 14% | 43% / 6% | 67% / 67% (n=21) |
| shield up at own pickup | 18% | 17% | 32% | 17% | 29% | 38% |
| lost contests → deaths within 20 ticks | 93 → 4 | 42 → 3 | 50 → 3 | 81 → 5 | 41 → 2 | 0 → 0 |
| skips: ended on grass, damage taken/dealt | 47: 9%, 35/31 | 67: 36%, 10/19 | 38: 21%, 7/6 | 56: 25%, 18/24 | 57: 30%, 24/25 | 5: 0%, 3/5 |

Why Anoxia D wins:
- 74% of their time is near center, so they are favoured on far more spawns than the others.
- They contest even unfavoured stars and steal 22% of them, about twice anyone else.
- Lost contests are cheap: 93 led to only 4 deaths.
- The shield is kept for fights (up at 18% of pickups, 5.6 blocks a match).
- Firing is average; the edge is stars (9.2 a match).
- After a skip they hold center rather than going to grass (only 9% end on grass).

## Caveats
- v6 is n=3 against weak fields (test accounts, low-kill rivals). The 100% wins and 67% unfavoured steal rate will not hold up.
- Anoxia D: the leaderboard says 87%, but public matches show 21/36 (58%), 12/19 in this sample, and the last 7 placings were 1, 4, 4, 4, 3, 2, 1. The leaderboard may count rated or private matches we can't see.
- The loose and strict contest tests differ (v6 has 2 vs 0 contested losses).
- Line of sight ignores destroyed terrain and shell travel time. Idle detection depends on sample-and-hold frames.

## v7 leads (to confirm in the sim and live; not decisions)
1. Keep contesting stars; losing them is cheap for us and for the top players.
2. Don't approach a star at 1 hp when a rival with shield up or cloak is within reach (the source of early deaths: 1.3 per match vs AD 0.9).
3. Don't hold to shoot the collector (0 of 7 kills; nobody in the top 5 manages it either).
4. Lower idle time on open ground (3× the damage rate of grass in our data). Note the tension: AD holds center on open ground. A/B "center hold" vs "grass fallback" after a skip.
5. Raise firing volume while holding center (43 vs AD 50) at the same hit rate.
