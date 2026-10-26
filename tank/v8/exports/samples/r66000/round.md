# Round 66000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.497 1:-0.909 2:0.090 3:-1.405 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -4.50, idle_move -11.09, idle_shoot +0.00, idle_ability -1.30, active_move +0.75, active_shoot +0.00, active_ability -5.50, move_star +0.00, move_life -1.75, move_path -0.30, move_unseen +0.00, move_repair -0.25, shoot_kill +7.50, shoot_hit +0.00, shoot_break +0.25, shoot_ricochet +0.00, grass_move -1.02, move_invalid +0.00, total -17.21, idle windows 0.0, shots 34.0, wasted 22.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 201713310  ended tick 418

0/shield P1 9 (k3 s0 L0 d3) | 1/boost P3 8 (k2 s0 L1 d2) | 2/pierce P2 9 (k3 s0 L0 d3) | 3/cloak P4 6 (k2 s0 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 9 | 3 | 0 | 0 | 3 | 0 | 37 | 22 | 0 | 0 | False | 0 | -13.10 |
| 1 | 1 net 1 boost | boost | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 38 | 20 | 0 | 3 | True | 0 | -23.08 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 3 | 0 | 0 | 3 | 1 | 40 | 33 | 0 | 0 | False | 0 | -22.69 |
| 3 | 3 net 3 cloak | cloak | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 21 | 16 | 0 | 0 | False | 0 | -9.97 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -11.80 | +0.00 | -1.27 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -0.56 | +0.00 | +0.00 | +9.00 | +0.00 | +0.10 | +0.00 | -1.08 | +0.00 | -13.10 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -12.75 | +0.00 | -1.66 | +1.50 | +0.00 | -7.00 | +0.00 | -1.00 | -0.12 | +0.00 | -1.00 | +6.00 | +0.00 | +0.25 | +0.00 | -1.30 | +0.00 | -23.08 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -13.50 | +0.00 | -1.45 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.32 | +0.00 | +0.00 | +9.00 | +0.00 | +0.60 | +0.00 | -1.02 | +0.00 | -22.69 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -6.30 | +0.00 | -0.83 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.22 | +0.00 | +0.00 | +6.00 | +0.00 | +0.05 | +0.00 | -0.67 | +0.00 | -9.97 |

Highlights:
- t68 died bot 3 (seat 3) lives left 2
- t68 kill bot 0 (seat 0) → bot 3 (seat 3)
- t105 died bot 0 (seat 0) lives left 2
- t105 kill bot 3 (seat 3) → bot 0 (seat 0)
- t143 died bot 2 (seat 2) lives left 2 (own_bomb)
- t143 died bot 3 (seat 3) lives left 1
- t143 kill bot 2 (seat 2) → bot 3 (seat 3)
- t159 died bot 1 (seat 1) lives left 2
- t159 kill bot 3 (seat 3) → bot 1 (seat 1)
- t221 died bot 3 (seat 3) lives left 0
- t221 kill bot 0 (seat 0) → bot 3 (seat 3)
- t261 died bot 2 (seat 2) lives left 1
- t261 kill bot 0 (seat 0) → bot 2 (seat 2)
- t292 died bot 0 (seat 0) lives left 1
- t292 kill bot 1 (seat 1) → bot 0 (seat 0)
- t362 died bot 1 (seat 1) lives left 1
- t362 kill bot 2 (seat 2) → bot 1 (seat 1)
- t378 died bot 0 (seat 0) lives left 0
- t378 kill bot 2 (seat 2) → bot 0 (seat 0)
- t418 died bot 2 (seat 2) lives left 0
- t418 kill bot 1 (seat 1) → bot 2 (seat 2)
