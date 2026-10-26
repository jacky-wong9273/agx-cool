# Round 11000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.428 1:-1.212 2:-1.351 3:-1.846 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -4.00, idle_move -13.93, idle_shoot +0.00, idle_ability -1.19, active_move +0.38, active_shoot +0.00, active_ability -6.75, move_star +0.50, move_life -1.56, move_path -0.87, move_unseen +0.00, move_repair -0.25, shoot_kill +7.50, shoot_hit +0.00, shoot_break +0.40, shoot_ricochet +0.00, grass_move -1.34, move_invalid +0.00, total -21.12, idle windows 0.0, shots 31.2, wasted 21.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 712200793  ended tick 464

0/shield P1 15 (k3 s1 L2 d1) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P4 6 (k2 s0 L0 d3) | 3/cloak P3 6 (k2 s0 L0 d3)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 15 | 3 | 1 | 2 | 1 | 0 | 42 | 30 | 0 | 1 | True | 0 | -17.48 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 27 | 19 | 0 | 0 | False | 0 | -14.71 |
| 2 | 2 net 2 pierce | pierce | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 17 | 11 | 0 | 0 | False | 0 | -22.67 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 39 | 27 | 0 | 0 | False | 0 | -29.60 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -17.05 | +0.00 | -1.25 | +1.50 | +0.00 | -5.00 | +2.00 | -0.25 | -0.98 | +0.00 | -0.50 | +9.00 | +0.00 | +0.50 | +0.00 | -1.45 | +0.00 | -17.48 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -9.55 | +0.00 | -0.62 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.98 | +0.00 | -0.50 | +9.00 | +0.00 | +0.40 | +0.00 | -1.47 | +0.00 | -14.71 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -13.70 | +0.00 | -1.46 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.66 | +0.00 | +0.00 | +6.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -22.67 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -15.40 | +0.00 | -1.45 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.86 | +0.00 | +0.00 | +6.00 | +0.00 | +0.55 | +0.00 | -2.44 | +0.00 | -29.60 |

Highlights:
- t75 died bot 2 (seat 2) lives left 2
- t75 kill bot 1 (seat 1) → bot 2 (seat 2)
- t106 died bot 1 (seat 1) lives left 2
- t106 kill bot 3 (seat 3) → bot 1 (seat 1)
- t132 died bot 3 (seat 3) lives left 2
- t132 kill bot 0 (seat 0) → bot 3 (seat 3)
- t192 died bot 0 (seat 0) lives left 2
- t192 kill bot 1 (seat 1) → bot 0 (seat 0)
- t197 died bot 2 (seat 2) lives left 1
- t197 kill bot 1 (seat 1) → bot 2 (seat 2)
- t199 died bot 1 (seat 1) lives left 1
- t199 kill bot 3 (seat 3) → bot 1 (seat 1)
- t271 died bot 3 (seat 3) lives left 1
- t271 kill bot 2 (seat 2) → bot 3 (seat 3)
- t275 star bot 0 (seat 0)
- t326 died bot 1 (seat 1) lives left 0
- t326 kill bot 2 (seat 2) → bot 1 (seat 1)
- t360 died bot 2 (seat 2) lives left 0
- t360 kill bot 0 (seat 0) → bot 2 (seat 2)
- t464 died bot 3 (seat 3) lives left 0
- t464 kill bot 0 (seat 0) → bot 3 (seat 3)
