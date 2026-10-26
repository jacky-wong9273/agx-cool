# Round 5000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 5.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.722 1:-1.916 2:-1.448 3:0.013 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.50, idle_move -19.28, idle_shoot +0.00, idle_ability -1.98, active_move +0.38, active_shoot +0.00, active_ability -8.75, move_star +0.00, move_life -1.56, move_path -1.05, move_unseen +0.00, move_repair -0.25, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.49, shoot_ricochet -0.75, grass_move -0.21, move_invalid +0.00, total -34.96, idle windows 0.0, shots 39.8, wasted 33.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 803091709  ended tick 516

0/shield P1 9 (k3 s0 L0 d3) | 1/boost P3 3 (k1 s0 L0 d3) | 2/pierce P2 7 (k1 s0 L2 d1) | 3/cloak P4 3 (k1 s0 L0 d3)

m1 tally  kills=6 deaths=10 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 41 | 34 | 0 | 0 | False | 0 | -28.12 |
| 1 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 50 | 40 | 0 | 0 | False | 0 | -40.89 |
| 2 | 2 net 2 pierce | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 45 | 40 | 0 | 1 | True | 0 | -39.48 |
| 3 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 2 | 23 | 18 | 1 | 0 | False | 0 | -31.36 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -21.15 | +0.00 | -2.09 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -0.88 | +0.00 | +0.00 | +9.00 | +0.00 | +0.50 | +0.00 | +0.00 | +0.00 | -28.12 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -18.75 | +0.00 | -2.50 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.60 | +0.00 | -0.50 | +3.00 | +0.00 | +0.55 | +0.00 | -0.09 | +0.00 | -40.89 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.50 | +0.00 | -2.09 | +0.00 | +0.00 | -10.00 | +0.00 | -0.25 | -1.00 | +0.00 | -0.50 | +3.00 | +0.00 | +0.60 | +0.00 | -0.73 | +0.00 | -39.48 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -16.70 | +0.00 | -1.24 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.72 | +0.00 | +0.00 | +3.00 | +0.00 | +0.30 | -3.00 | +0.00 | +0.00 | -31.36 |

Highlights:
- t84 died bot 0 (seat 0) lives left 2 (own_bomb)
- t84 died bot 3 (seat 3) lives left 2 (own_bomb)
- t163 died bot 1 (seat 1) lives left 2
- t163 kill bot 0 (seat 0) → bot 1 (seat 1)
- t177 died bot 3 (seat 3) lives left 1 (own_bomb)
- t280 died bot 0 (seat 0) lives left 1
- t280 kill bot 1 (seat 1) → bot 0 (seat 0)
- t320 died bot 2 (seat 2) lives left 2
- t320 kill bot 3 (seat 3) → bot 2 (seat 2)
- t374 died bot 1 (seat 1) lives left 1
- t374 kill bot 0 (seat 0) → bot 1 (seat 1)
- t424 died bot 3 (seat 3) lives left 0
- t424 kill bot 2 (seat 2) → bot 3 (seat 3)
- t516 died bot 0 (seat 0) lives left 0 (own_bomb)
- t516 died bot 1 (seat 1) lives left 0
- t516 kill bot 0 (seat 0) → bot 1 (seat 1)
