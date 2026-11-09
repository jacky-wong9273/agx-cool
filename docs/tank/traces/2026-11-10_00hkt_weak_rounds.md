# sc1 fresh window (candidate note, 2026-11-10 00:00 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted. The final `/me` read was 2026-11-10 00:48 HKT.

The keep decision is in `2026-11-10_00hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 47 hashed matches in the rate window, and on the five succeeded matches hashed after the freeze. The early 1 hp center death with the shield down is the same candidate as the 21:15 HKT note. It is still unfixed. The offline sc2 through sc41 results are stopped. sc40 is archived on main by PR #179 as NO-GO_HARM. sc41 is archived on main by PR #181 as place label I. sc35 is on TEST as version 4, and the locked live gate this cycle passes G0–G3 (n=140). That pass is MAIN-eligible and is not a live improvement. This cycle does not tip MAIN. The in-flight sc42 dig is a separate lane and is not scored here.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-09T12:25:07.696761+00:00` and before `2026-11-09T16:20:29.073486+00:00`. That is 47 matches, ordinals 950–996 in `2026-11-10_00hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 9 | 7.778 | 4.000 | 1.444 | 1.556 | 30.667 | 0 | 567.333 | 3.556 | 17.111 | 13/13 |
| 2 | 14 | 5.500 | 2.429 | 1.643 | 1.357 | 21.000 | 2 | 441.692 | 1.692 | 13.071 | 21/23 |
| 3 | 13 | 4.000 | 2.308 | 1.923 | 1.077 | 17.077 | 4 | 304.615 | 0.923 | 14.154 | 24/25 |
| 4 | 11 | 2.273 | 1.000 | 2.000 | 1.000 | 9.545 | 6 | 225.636 | 0.727 | 10.818 | 22/22 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 12 of these in the 47. Place 1 holds 0. Place 2 holds 2. Place 3 holds 4. Place 4 holds 6. `skillCd` on the 12 runs from 4 to 114 (sum 635, mean 52.917) and is never 0. The shield effect map is empty on all 12, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these 12.

Place 4 is the short star line (mean stars 2.273 on n=11) and dies earlier (mean first-death tick 225.636 on all 11) than wins (mean stars 7.778 on n=9, mean first-death tick 567.333 on all 9). Wins also die at hp 1 on 13 of 13 deaths. One place-2 match never died: `692894b3-88d8-4750-9dbd-e223ff54f62d`, final stars 7, kills 1, deaths 0, hp 1, lives 3, score 23. The other 46 matches have a first death. Place 2’s mean first-death tick is over those 13.

The same shield-cooldown center death also shows up after a star has already been collected. Of the first deaths before tick 400 that are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`, 13 already have at least one star. `skillCd` on those 13 runs from 3 to 95 (sum 551, mean 42.385) and is never 0. The shield effect map is empty on all 13. Place 1 holds 2, place 2 holds 3, place 3 holds 6, and place 4 holds 2.

Four other first deaths before tick 400 are neither the strict naked cell nor the starred cooldown cell:

- `66eed12f-f1b6-4379-bbbc-7d31acd24a51` (place 4, tick 128, hp 1, stars 0, `skillCd` 52, shieldHp 0, effects {}, cell `[14,4]`, Chebyshev 6, commands `turn go`).
- `a0d7fa99-df46-48b7-8aa8-9051a2eaf0ec` (place 2, tick 338, hp 1, stars 2, `skillCd` 116, shieldHp 2, effects {"shield": 26}, cell `[9,10]`, Chebyshev 1, commands `turn go`).
- `297007e3-3776-476d-a1d6-aaec290a1e00` (place 2, tick 269, hp 1, stars 1, `skillCd` 42, shieldHp 0, effects {}, cell `[18,14]`, Chebyshev 8, commands `turn go`).
- `a65d3db8-9075-4598-ab6c-2ba189e427a2` (place 3, tick 254, hp 1, stars 1, `skillCd` 83, shieldHp 0, effects {}, cell `[15,16]`, Chebyshev 6, commands `go`).

No strict early-naked death in this window has `skillCd` 0. Deaths that are not at hp 1 are why place 1 is 13/13, place 2 is 21/23, place 3 is 24/25, and place 4 is 22/22.

Mean opponent rating on this cycle's frozen board is 2298.75 in the fresh window (141 rated opponents, 47 jobs) and 1947.49 in the v7 block (150 rated opponents). Across the 996 sc1 jobs the mean is 2330.77 (2988 opponents). The fresh mean place is 2.553 (120/47) against v7's 2.38. On the refit the fresh point rating is 2240 and refit v7 is 2090. The one-sided lower bound of (fresh − v7) is −250 on seed 7 and −170 on seed 11, so this window does not show a significant improvement. The rollback bound on (v7 − fresh) is −480 and −500. The platform rank was 135 at the opening read (rating 2334.15) and 136 at the closing `/me` (rating 2333.35). That platform move is not the rollback statistic. The place-4 short-star line, and the 12 strict cooldown deaths, are the match-level signal.

The largest gap inside the 47 is 320.905 seconds, between `28d54620-971d-43bf-b47d-d6e7e982fffb` and `716d2db0-afbb-47e9-8bdf-93194ca2a937`. That is the ordinary five-minute cadence. No gap inside the window is longer than 360 seconds. No opponent rating is missing on the frozen board. Three fresh matches face the duplicate name `test2`: `ef1ff5b0-3860-4e7d-8f9e-2538d993952f` (place 3), `df3fadbf-0af1-4f9e-ac5a-9740d783881e` (place 4, also a strict early-naked death), and `3d78d633-41bc-49d6-b4ac-2606c6444d35` (place 1). Dropping duplicate-name matches leaves the fresh point at 2260 (n=44) against v7 at 2050 (n=44), and the (v7 − fresh) bound stays below zero (−550 on seed 7, −580 on seed 11).

## The 12 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `c136625b-a85b-4486-a83e-32336e2772fb` | 3 | 215 | 94 | 1 | go | [10,9] |
| `aa40120e-96bf-48ef-bdd5-6c7152945029` | 2 | 143 | 51 | 1 | turn go | [11,10] |
| `a94cd573-5916-4fcd-88c2-938f9c38224e` | 4 | 169 | 10 | 2 | fire | [10,8] |
| `bf59cd55-2c47-4cb3-aea8-876ebf276330` | 4 | 118 | 110 | 1 | go | [11,11] |
| `7732f884-4f9e-4e9e-b0ed-ccaacd1f97ee` | 3 | 141 | 59 | 2 | turn go | [7,8] |
| `d0aefa42-ebd1-432e-be28-3c3d88ac9e52` | 3 | 197 | 114 | 1 | turn go | [11,11] |
| `c9b04f79-0035-47d3-a20b-d857c4183bcf` | 4 | 163 | 42 | 3 | wait wait | [13,10] |
| `2c83d416-f05b-4e87-a563-76c5385dd5bb` | 2 | 271 | 4 | 1 | go | [9,8] |
| `50ed37ec-6a29-43f2-81b5-7ad66cdbeeb8` | 4 | 219 | 5 | 2 | turn go | [11,9] |
| `8281130e-dc24-4f5d-8f8e-ff38e8f9e8c4` | 4 | 128 | 50 | 1 | go | [11,14] |
| `df3fadbf-0af1-4f9e-ac5a-9740d783881e` | 4 | 162 | 45 | 1 | go | [11,7] |
| `987c0b82-4cf4-41b1-8f41-9aece62a2159` | 3 | 135 | 51 | 2 | turn go | [10,10] |

Commands on these 12 are `go` (5), `turn go` (5), `fire` (1), `wait wait` (1). Nearest rival is 1 on 7, 2 on 4, 3 on 1.

## After the freeze

Five succeeded MAIN matches after the rate freeze are outside the 12/47 count. None of them is a strict early-naked center death.

- `dfec0a42-7af5-46cb-a375-fa558f907f65` place 4, tick 112, stars 1, `skillCd` 45, Chebyshev 1, hp 1, shieldHp 0, cell [11,9], commands `fire`. starred center cooldown first death. Final stars 5, score 15.
- `c49c0b3d-e057-438f-ae90-015851892eeb` place 2, tick 216, stars 1, `skillCd` 20, Chebyshev 3, hp 1, shieldHp 0, cell [11,13], commands `turn go`. starred center cooldown first death. Final stars 6, score 26.
- `ec13b339-4136-487c-a582-64a0e978167d` place 3, tick 665, stars 2, `skillCd` 5, Chebyshev 3, hp 1, shieldHp 0, cell [8,13], commands `turn go`. not an early center cooldown death. Final stars 2, score 9.
- `6b2ca7b4-2711-493d-9c68-350838755318` place 1, tick 442, stars 2, `skillCd` 86, Chebyshev 4, hp 1, shieldHp 0, cell [14,11], commands `go`. not an early center cooldown death. Final stars 10, score 28.
- `0cf900c8-7bfb-49af-9d83-b431b5cd7313` place 3, tick 91, stars 1, `skillCd` 69, Chebyshev 3, hp 1, shieldHp 0, cell [7,9], commands `go`. starred center cooldown first death. Final stars 2, score 12.

Their places are 4, 2, 3, 1, 3. They are hashed and they are not in the bootstrap. Ordinals 997–1001.

## TEST version 4, informational

The locked TEST gate is scored in `2026-11-10_00hkt_test_gate.json`. These counts are not a promotion statistic. On the 140 scored TEST jobs, strict early-naked center deaths are 22. `skillCd` on those 22 runs from 7 to 88 (sum 1030, mean 46.818) and is never 0. Place 1 holds 11, place 2 holds 7, and place 3 holds 4. Contemporaneous MAIN sc1 has 32 of these deaths in 139 jobs. TEST mean stars are 9.829 and mean place is 1.457 (204/140). TEST opponents on this frozen board average 1639.99. Contemporaneous MAIN opponents average 2306.85. The star gap and the Bradley-Terry point of 3200 are the weak field. The platform TEST cell at the close is rank 174, rating 2116.73.

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `758cf5a4-86ad-43e3-b8bf-6c1fa3fa236a` | 1 | 192 | 16 | 1 | aim fire | [10,10] |
| `97c860cf-4847-41f2-8075-c7fb3f69733c` | 1 | 142 | 48 | 3 | aim | [8,9] |
| `46eb400f-2d30-40ca-8eab-c1f1804a8c91` | 1 | 169 | 16 | 2 | turn go | [10,8] |
| `60a57100-36cc-4b54-ae96-1e043312c913` | 2 | 129 | 38 | 1 | go | [11,12] |
| `182424e7-dede-432d-b706-ecbf3b2f5115` | 1 | 149 | 35 | 1 | turn go | [10,10] |
| `268287ad-8719-43bb-b544-068e77674ba6` | 2 | 121 | 34 | 1 | turn go | [14,9] |
| `e201621a-2d18-4488-bad6-e1aec8cf4bc3` | 1 | 107 | 85 | none visible | go | [10,8] |
| `0fa11e75-1629-4b8b-a5e9-77891cea0af8` | 2 | 168 | 62 | 1 | turn turn go | [12,7] |
| `7abd2a78-eca0-4160-af8a-c3e8457cc96c` | 1 | 125 | 51 | 2 | go | [11,9] |
| `559835e1-3d45-4604-b69a-679f7d60bee9` | 3 | 225 | 82 | 1 | aim fire | [10,9] |
| `2ef5dd0e-6c89-416d-b1ec-bb2cf81c8ae0` | 2 | 110 | 73 | 1 | turn go | [8,8] |
| `f6e13641-f5b8-4dcd-aa9d-a3661ed608ed` | 3 | 297 | 7 | 2 | turn go | [14,8] |
| `cf17e582-1780-4b77-b59f-da334d6a2d90` | 1 | 135 | 36 | 2 | fire | [10,11] |
| `f976c6b7-ce13-44cd-9cd8-bdc5e34a7014` | 2 | 169 | 73 | 1 | turn turn go | [12,9] |
| `a337d672-e6be-4d59-ac7e-4b7f0beefef1` | 1 | 205 | 20 | 1 | turn go | [11,7] |
| `7f3b8aee-feeb-4338-a788-421da383ff68` | 1 | 228 | 88 | 2 | turn go | [7,9] |
| `55b8714e-eb43-496f-8adb-cd97397455f7` | 1 | 155 | 56 | 1 | turn go | [11,12] |
| `9527ca23-f3d6-4375-b554-c2aa004b967e` | 2 | 150 | 26 | 1 | go | [9,11] |
| `21f8cd0f-b474-44b3-a7b6-a375fa3a5f6c` | 1 | 160 | 27 | none visible | aim | [7,10] |
| `8af0173e-af79-4b0c-bcc9-e3ffff6641d6` | 3 | 170 | 63 | 3 | turn go | [10,10] |
| `606a2eec-8627-478a-b3a2-e03d24756910` | 2 | 117 | 66 | 4 | turn go | [9,6] |
| `a0f6d9ef-ca60-4bef-b4bc-ac873141b503` | 3 | 158 | 28 | none visible | go | [8,8] |

Five later TEST jobs hash to the same version-4 bytes with faults 0 and sit outside this score. One of them, `4eb11848-6ceb-4df6-a429-5ac422e6e8e9`, is a further strict early-naked death and is not in the 22/140.

