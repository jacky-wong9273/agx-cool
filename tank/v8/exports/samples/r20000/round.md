# Round 20000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.986 1:-0.822 2:-1.203 3:-1.630 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -12.50, idle_move -29.29, idle_shoot +0.00, idle_ability -3.23, active_move +0.75, active_shoot +0.00, active_ability -14.00, move_star +0.00, move_life -1.31, move_path -1.64, move_unseen +0.00, move_repair -0.50, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.49, shoot_ricochet +0.00, grass_move -3.16, move_invalid +0.00, total -58.39, idle windows 0.0, shots 54.8, wasted 46.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 931631924  ended tick 1200

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P2 8 (k2 s0 L1 d2) | 2/pierce P1 10 (k2 s0 L2 d1) | 3/cloak P4 6 (k2 s0 L0 d3)

m1 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 1 | 41 | 31 | 0 | 0 | False | 0 | -30.57 |
| 1 | 1 net 1 boost | boost | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 91 | 82 | 0 | 3 | True | 0 | -87.23 |
| 2 | 2 net 2 pierce | pierce | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 69 | 63 | 0 | 2 | True | 0 | -94.31 |
| 3 | 3 net 3 cloak | cloak | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 18 | 10 | 0 | 0 | False | 0 | -21.45 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -19.40 | +0.00 | -1.65 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -1.24 | +0.00 | -0.50 | +6.00 | +0.00 | +0.25 | +0.00 | -0.52 | +0.00 | -30.57 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -20.00 | -38.65 | +0.00 | -6.27 | +1.50 | +0.00 | -21.00 | +0.00 | -1.00 | -2.98 | +0.00 | -0.50 | +6.00 | +0.00 | +1.10 | +0.00 | -5.43 | +0.00 | -87.23 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -44.70 | +0.00 | -3.94 | +0.00 | +0.00 | -22.00 | +0.00 | -0.25 | -1.62 | +0.00 | -0.50 | +6.00 | +0.00 | +0.40 | +0.00 | -6.70 | +0.00 | -94.31 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -14.40 | +0.00 | -1.05 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.70 | +0.00 | -0.50 | +6.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -21.45 |

Highlights:
- t136 died bot 3 (seat 3) lives left 2
- t136 kill bot 1 (seat 1) → bot 3 (seat 3)
- t141 died bot 1 (seat 1) lives left 2
- t141 kill bot 3 (seat 3) → bot 1 (seat 1)
- t175 died bot 0 (seat 0) lives left 2
- t175 kill bot 3 (seat 3) → bot 0 (seat 0)
- t272 died bot 3 (seat 3) lives left 1
- t272 kill bot 0 (seat 0) → bot 3 (seat 3)
- t298 died bot 0 (seat 0) lives left 1 (own_bomb)
- t376 died bot 3 (seat 3) lives left 0
- t376 kill bot 0 (seat 0) → bot 3 (seat 3)
- t518 died bot 0 (seat 0) lives left 0
- t518 kill bot 2 (seat 2) → bot 0 (seat 0)
- t758 died bot 2 (seat 2) lives left 2
- t758 kill bot 1 (seat 1) → bot 2 (seat 2)
- t927 died bot 1 (seat 1) lives left 1
- t927 kill bot 2 (seat 2) → bot 1 (seat 1)
