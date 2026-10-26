# Round 12000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.747 1:-1.262 2:-1.459 3:-1.529 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -10.75, idle_move -28.84, idle_shoot +0.00, idle_ability -3.24, active_move +0.75, active_shoot +0.00, active_ability -12.00, move_star +0.50, move_life -1.75, move_path -2.09, move_unseen +0.00, move_repair -0.12, shoot_kill +7.50, shoot_hit +0.00, shoot_break +0.34, shoot_ricochet +0.00, grass_move -0.20, move_invalid +0.00, total -49.91, idle windows 0.0, shots 47.8, wasted 39.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 388778066  ended tick 1089

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P2 8 (k2 s0 L1 d2) | 2/pierce P1 14 (k4 s1 L0 d3) | 3/cloak P4 6 (k2 s0 L0 d3)

m1 tally  kills=10 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 2 | 16 | 11 | 0 | 0 | False | 0 | -17.82 |
| 1 | 1 net 1 boost | boost | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 75 | 66 | 0 | 1 | True | 0 | -84.43 |
| 2 | 2 net 2 pierce | pierce | P1 | 14 | 4 | 1 | 0 | 3 | 0 | 71 | 56 | 0 | 0 | False | 0 | -76.39 |
| 3 | 3 net 3 cloak | cloak | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 29 | 24 | 0 | 0 | False | 0 | -21.00 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -13.40 | +0.00 | -1.90 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -1.02 | +0.00 | +0.00 | +6.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -17.82 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -18.00 | -43.35 | +0.00 | -6.06 | +1.50 | +0.00 | -19.00 | +0.00 | -1.00 | -4.30 | +0.00 | -0.50 | +6.00 | +0.00 | +0.40 | +0.00 | -0.12 | +0.00 | -84.43 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -16.00 | -46.05 | +0.00 | -4.15 | +0.00 | +0.00 | -20.00 | +2.00 | -2.00 | -2.44 | +0.00 | +0.00 | +12.00 | +0.00 | +0.60 | +0.00 | -0.35 | +0.00 | -76.39 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -12.55 | +0.00 | -0.83 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.62 | +0.00 | +0.00 | +6.00 | +0.00 | +0.35 | +0.00 | -0.35 | +0.00 | -21.00 |

Highlights:
- t85 died bot 0 (seat 0) lives left 2 (own_bomb)
- t125 died bot 3 (seat 3) lives left 2
- t125 kill bot 2 (seat 2) → bot 3 (seat 3)
- t175 died bot 0 (seat 0) lives left 1 (own_bomb)
- t213 died bot 2 (seat 2) lives left 2
- t213 kill bot 0 (seat 0) → bot 2 (seat 2)
- t213 kill bot 3 (seat 3) → bot 2 (seat 2)
- t250 died bot 3 (seat 3) lives left 1
- t250 kill bot 0 (seat 0) → bot 3 (seat 3)
- t309 star bot 2 (seat 2)
- t357 died bot 0 (seat 0) lives left 0
- t357 kill bot 3 (seat 3) → bot 0 (seat 0)
- t369 died bot 3 (seat 3) lives left 0
- t369 kill bot 2 (seat 2) → bot 3 (seat 3)
- t618 died bot 2 (seat 2) lives left 1
- t618 kill bot 1 (seat 1) → bot 2 (seat 2)
- t775 died bot 1 (seat 1) lives left 2
- t775 kill bot 2 (seat 2) → bot 1 (seat 1)
- t918 died bot 1 (seat 1) lives left 1
- t918 kill bot 2 (seat 2) → bot 1 (seat 1)
- t1089 died bot 2 (seat 2) lives left 0
- t1089 kill bot 1 (seat 1) → bot 2 (seat 2)
