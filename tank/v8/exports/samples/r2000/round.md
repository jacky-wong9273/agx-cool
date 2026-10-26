# Round 2000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.486e-03. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.177 1:-1.627 2:-1.858 3:-1.483 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.00, idle_move -23.61, idle_shoot +0.00, idle_ability -2.45, active_move +0.75, active_shoot +0.00, active_ability -9.50, move_star +0.00, move_life -1.50, move_path -1.71, move_unseen +0.00, move_repair -0.25, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.44, shoot_ricochet +0.00, grass_move -0.60, move_invalid +0.00, total -41.44, idle windows 0.0, shots 41.5, wasted 31.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 513044482  ended tick 720

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P1 15 (k5 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P2 9 (k1 s0 L3 d0)

m1 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 1 | 30 | 28 | 0 | 0 | False | 0 | -33.78 |
| 1 | 1 net 1 boost | boost | P1 | 15 | 5 | 0 | 0 | 3 | 0 | 63 | 37 | 0 | 0 | False | 0 | -37.46 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 19 | 8 | 0 | 0 | False | 0 | -36.28 |
| 3 | 3 net 3 cloak | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 54 | 53 | 0 | 3 | True | 0 | -58.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -21.25 | +0.00 | -1.44 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -1.48 | +0.00 | +0.00 | +6.00 | +0.00 | +0.55 | +0.00 | -0.66 | +0.00 | -33.78 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -27.05 | +0.00 | -3.34 | +1.50 | +0.00 | -11.00 | +0.00 | -2.00 | -2.30 | +0.00 | -0.50 | +15.00 | +0.00 | +0.55 | +0.00 | -0.32 | +0.00 | -37.46 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -16.10 | +0.00 | -2.09 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.14 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -36.28 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -30.05 | +0.00 | -2.93 | +0.00 | +0.00 | -12.00 | +0.00 | +0.00 | -1.92 | +0.00 | -0.50 | +3.00 | +0.00 | +0.60 | +0.00 | -1.43 | +0.00 | -58.23 |

Highlights:
- t69 died bot 2 (seat 2) lives left 2
- t69 kill bot 1 (seat 1) → bot 2 (seat 2)
- t206 died bot 0 (seat 0) lives left 2 (own_bomb)
- t276 died bot 1 (seat 1) lives left 2
- t276 kill bot 0 (seat 0) → bot 1 (seat 1)
- t286 died bot 2 (seat 2) lives left 1
- t286 kill bot 1 (seat 1) → bot 2 (seat 2)
- t356 died bot 0 (seat 0) lives left 1
- t356 kill bot 1 (seat 1) → bot 0 (seat 0)
- t405 died bot 1 (seat 1) lives left 1
- t405 kill bot 0 (seat 0) → bot 1 (seat 1)
- t416 died bot 2 (seat 2) lives left 0
- t416 kill bot 1 (seat 1) → bot 2 (seat 2)
- t546 died bot 0 (seat 0) lives left 0
- t546 kill bot 1 (seat 1) → bot 0 (seat 0)
- t720 died bot 1 (seat 1) lives left 0
- t720 kill bot 3 (seat 3) → bot 1 (seat 1)
