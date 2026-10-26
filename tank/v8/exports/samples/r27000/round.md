# Round 27000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.589 1:-1.075 2:-1.596 3:165652992.000 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -19.00, idle_move -37.71, idle_shoot +0.00, idle_ability -3.74, active_move +0.75, active_shoot +0.00, active_ability -17.50, move_star +0.00, move_life -1.06, move_path -1.66, move_unseen +0.00, move_repair -0.12, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.49, shoot_ricochet +0.00, grass_move -60229.85, move_invalid +0.00, total -60304.16, idle windows 0.0, shots 83.0, wasted 75.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 852884696  ended tick 1200

0/shield P1 11 (k3 s0 L1 d2) | 1/boost P3 6 (k2 s0 L0 d3) | 2/pierce P2 8 (k2 s0 L1 d2) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 11 | 3 | 0 | 1 | 2 | 1 | 95 | 84 | 0 | 3 | True | 0 | -84.98 |
| 1 | 1 net 1 boost | boost | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 50 | 42 | 0 | 0 | False | 0 | -60.41 |
| 2 | 2 net 2 pierce | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 85 | 75 | 0 | 3 | True | 0 | -94.30 |
| 3 | 3 net 3 cloak | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 102 | 101 | 0 | 3 | True | 0 | -240976.97 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -46.25 | +0.00 | -3.74 | +1.50 | +0.00 | -17.00 | +0.00 | -1.00 | -2.50 | +0.00 | +0.00 | +9.00 | +0.00 | +0.80 | +0.00 | -6.79 | +0.00 | -84.98 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -14.00 | -31.75 | +0.00 | -4.83 | +1.50 | +0.00 | -13.00 | +0.00 | -2.00 | -2.38 | +0.00 | +0.00 | +6.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -60.41 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -49.55 | +0.00 | -3.72 | +0.00 | +0.00 | -22.00 | +0.00 | -1.00 | -1.88 | +0.00 | +0.00 | +6.00 | +0.00 | +0.35 | +0.00 | -1.50 | +0.00 | -94.30 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -23.30 | +0.00 | -2.69 | +0.00 | +0.00 | -18.00 | +0.00 | -0.25 | +0.12 | +0.00 | -0.50 | +0.00 | +0.00 | +0.75 | +0.00 | -240911.10 | +0.00 | -240976.97 |

Highlights:
- t208 died bot 2 (seat 2) lives left 2
- t208 kill bot 0 (seat 0) → bot 2 (seat 2)
- t415 died bot 0 (seat 0) lives left 2
- t415 kill bot 1 (seat 1) → bot 0 (seat 0)
- t433 died bot 1 (seat 1) lives left 2
- t433 kill bot 2 (seat 2) → bot 1 (seat 1)
- t484 died bot 2 (seat 2) lives left 1
- t484 kill bot 1 (seat 1) → bot 2 (seat 2)
- t618 died bot 1 (seat 1) lives left 1
- t618 kill bot 0 (seat 0) → bot 1 (seat 1)
- t810 died bot 1 (seat 1) lives left 0
- t810 kill bot 0 (seat 0) → bot 1 (seat 1)
- t834 died bot 3 (seat 3) lives left 2
- t834 kill bot 2 (seat 2) → bot 3 (seat 3)
- t1129 died bot 0 (seat 0) lives left 1 (own_bomb)
