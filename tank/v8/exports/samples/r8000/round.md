# Round 8000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 2.082e-03. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.617 1:-1.137 2:-1.038 3:-1.628 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -19.00, idle_move -40.29, idle_shoot +0.00, idle_ability -5.18, active_move +0.38, active_shoot +0.00, active_ability -18.75, move_star +0.00, move_life -1.31, move_path -2.00, move_unseen +0.00, move_repair -0.12, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.43, shoot_ricochet +0.00, grass_move -5.13, move_invalid +0.00, total -84.24, idle windows 0.0, shots 75.8, wasted 65.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1053021571  ended tick 1200

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P1 16 (k4 s0 L2 d1) | 2/pierce P3 8 (k2 s0 L1 d2) | 3/cloak P2 9 (k3 s0 L0 d3)

m1 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 40 | 35 | 0 | 0 | False | 0 | -98.77 |
| 1 | 1 net 1 boost | boost | P1 | 16 | 4 | 0 | 2 | 1 | 0 | 93 | 81 | 0 | 1 | True | 0 | -88.17 |
| 2 | 2 net 2 pierce | pierce | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 99 | 90 | 0 | 1 | True | 0 | -92.57 |
| 3 | 3 net 3 cloak | cloak | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 71 | 54 | 0 | 0 | False | 0 | -57.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -37.05 | +0.00 | -4.17 | +0.00 | +0.00 | -20.00 | +0.00 | -2.00 | -2.64 | +0.00 | +0.00 | +0.00 | +0.00 | +0.50 | +0.00 | -10.41 | +0.00 | -98.77 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -20.00 | -47.70 | +0.00 | -8.61 | +1.50 | +0.00 | -21.00 | +0.00 | -0.25 | -3.52 | +0.00 | +0.00 | +12.00 | +0.00 | +0.15 | +0.00 | -0.74 | +0.00 | -88.17 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -20.00 | -49.55 | +0.00 | -4.16 | +0.00 | +0.00 | -20.00 | +0.00 | -1.00 | -0.74 | +0.00 | +0.00 | +6.00 | +0.00 | +0.20 | +0.00 | -3.32 | +0.00 | -92.57 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -26.85 | +0.00 | -3.77 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -1.10 | +0.00 | -0.50 | +9.00 | +0.00 | +0.85 | +0.00 | -6.06 | +0.00 | -57.43 |

Highlights:
- t339 died bot 2 (seat 2) lives left 2
- t339 kill bot 3 (seat 3) → bot 2 (seat 2)
- t429 died bot 2 (seat 2) lives left 1
- t429 kill bot 3 (seat 3) → bot 2 (seat 2)
- t502 died bot 3 (seat 3) lives left 2
- t502 kill bot 2 (seat 2) → bot 3 (seat 3)
- t658 died bot 3 (seat 3) lives left 1
- t658 kill bot 2 (seat 2) → bot 3 (seat 3)
- t770 died bot 1 (seat 1) lives left 2
- t770 kill bot 3 (seat 3) → bot 1 (seat 1)
- t811 died bot 0 (seat 0) lives left 2
- t811 kill bot 1 (seat 1) → bot 0 (seat 0)
- t869 died bot 3 (seat 3) lives left 0
- t869 kill bot 1 (seat 1) → bot 3 (seat 3)
- t1059 died bot 0 (seat 0) lives left 1
- t1059 kill bot 1 (seat 1) → bot 0 (seat 0)
- t1199 died bot 0 (seat 0) lives left 0
- t1199 kill bot 1 (seat 1) → bot 0 (seat 0)
