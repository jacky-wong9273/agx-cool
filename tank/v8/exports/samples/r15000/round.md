# Round 15000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.926 1:-0.818 2:-1.830 3:-0.961 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -4.50, idle_move -14.20, idle_shoot +0.00, idle_ability -0.98, active_move +0.38, active_shoot +0.00, active_ability -6.75, move_star +0.00, move_life -1.56, move_path -1.45, move_unseen +0.00, move_repair +0.00, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.29, shoot_ricochet +0.00, grass_move -0.97, move_invalid +0.00, total -23.00, idle windows 0.0, shots 27.0, wasted 19.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 198767989  ended tick 426

0/shield P1 13 (k3 s0 L2 d1) | 1/boost P4 3 (k1 s0 L0 d3) | 2/pierce P2 9 (k3 s0 L0 d3) | 3/cloak P3 6 (k2 s0 L0 d3)

m1 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 13 | 3 | 0 | 2 | 1 | 1 | 35 | 29 | 0 | 2 | True | 0 | -20.35 |
| 1 | 1 net 1 boost | boost | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 25 | 21 | 0 | 0 | False | 0 | -26.32 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 11 | 4 | 0 | 0 | False | 0 | -20.00 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 37 | 25 | 0 | 0 | False | 0 | -25.34 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -16.10 | +0.00 | -1.25 | +1.50 | +0.00 | -5.00 | +0.00 | -0.25 | -1.66 | +0.00 | +0.00 | +9.00 | +0.00 | +0.50 | +0.00 | -1.09 | +0.00 | -20.35 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -11.15 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.48 | +0.00 | +0.00 | +3.00 | +0.00 | +0.00 | +0.00 | -1.87 | +0.00 | -26.32 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -13.70 | +0.00 | -1.45 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.90 | +0.00 | +0.00 | +9.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -20.00 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -15.85 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -1.76 | +0.00 | +0.00 | +6.00 | +0.00 | +0.60 | +0.00 | -0.93 | +0.00 | -25.34 |

Highlights:
- t53 died bot 2 (seat 2) lives left 2
- t53 kill bot 1 (seat 1) → bot 2 (seat 2)
- t114 died bot 3 (seat 3) lives left 2
- t114 kill bot 2 (seat 2) → bot 3 (seat 3)
- t128 died bot 1 (seat 1) lives left 2
- t128 kill bot 0 (seat 0) → bot 1 (seat 1)
- t189 died bot 2 (seat 2) lives left 1
- t189 kill bot 3 (seat 3) → bot 2 (seat 2)
- t208 died bot 0 (seat 0) lives left 2 (own_bomb)
- t228 died bot 1 (seat 1) lives left 1
- t228 kill bot 2 (seat 2) → bot 1 (seat 1)
- t276 died bot 3 (seat 3) lives left 1
- t276 kill bot 2 (seat 2) → bot 3 (seat 3)
- t359 died bot 2 (seat 2) lives left 0
- t359 kill bot 0 (seat 0) → bot 2 (seat 2)
- t373 died bot 1 (seat 1) lives left 0
- t373 kill bot 3 (seat 3) → bot 1 (seat 1)
- t426 died bot 3 (seat 3) lives left 0
- t426 kill bot 0 (seat 0) → bot 3 (seat 3)
