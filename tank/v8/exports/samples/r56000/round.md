# Round 56000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.815 1:-1.075 2:-1.686 3:-0.744 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.25, idle_move -14.91, idle_shoot +0.00, idle_ability -1.40, active_move +0.38, active_shoot +0.00, active_ability -7.25, move_star +0.00, move_life -1.56, move_path -0.94, move_unseen +0.00, move_repair -0.25, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.33, shoot_ricochet +0.00, grass_move -0.43, move_invalid +0.00, total -26.04, idle windows 0.0, shots 31.2, wasted 25.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 367398477  ended tick 511

0/shield P2 7 (k1 s0 L2 d1) | 1/boost P3 3 (k1 s0 L0 d3) | 2/pierce P1 15 (k5 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=7 deaths=10 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 42 | 40 | 0 | 3 | True | 0 | -33.83 |
| 1 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 27 | 25 | 0 | 0 | False | 0 | -24.96 |
| 2 | 2 net 2 pierce | pierce | P1 | 15 | 5 | 0 | 0 | 3 | 1 | 39 | 21 | 0 | 0 | False | 0 | -25.66 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 17 | 14 | 0 | 0 | False | 0 | -19.71 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -19.40 | +0.00 | -2.08 | +1.50 | +0.00 | -7.00 | +0.00 | -0.25 | -1.36 | +0.00 | -1.00 | +3.00 | +0.00 | +0.70 | +0.00 | -0.94 | +0.00 | -33.83 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -10.75 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.10 | +0.00 | +0.00 | +3.00 | +0.00 | +0.30 | +0.00 | -0.59 | +0.00 | -24.96 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -20.40 | +0.00 | -2.50 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.96 | +0.00 | +0.00 | +15.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -25.66 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -9.10 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.32 | +0.00 | +0.00 | +0.00 | +0.00 | +0.10 | +0.00 | -0.18 | +0.00 | -19.71 |

Highlights:
- t51 died bot 3 (seat 3) lives left 2
- t51 kill bot 2 (seat 2) → bot 3 (seat 3)
- t123 died bot 3 (seat 3) lives left 1
- t123 kill bot 2 (seat 2) → bot 3 (seat 3)
- t163 died bot 1 (seat 1) lives left 2 (own_bomb)
- t163 died bot 2 (seat 2) lives left 2
- t163 kill bot 1 (seat 1) → bot 2 (seat 2)
- t248 died bot 1 (seat 1) lives left 1
- t248 kill bot 2 (seat 2) → bot 1 (seat 1)
- t278 died bot 3 (seat 3) lives left 0
- t278 kill bot 2 (seat 2) → bot 3 (seat 3)
- t281 died bot 2 (seat 2) lives left 1 (own_bomb)
- t325 died bot 0 (seat 0) lives left 2 (own_bomb)
- t353 died bot 1 (seat 1) lives left 0
- t353 kill bot 2 (seat 2) → bot 1 (seat 1)
- t511 died bot 2 (seat 2) lives left 0
- t511 kill bot 0 (seat 0) → bot 2 (seat 2)
