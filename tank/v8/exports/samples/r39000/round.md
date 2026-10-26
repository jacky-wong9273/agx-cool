# Round 39000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.139 1:0.084 2:-1.472 3:-1.383 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.25, idle_move -32.82, idle_shoot +0.00, idle_ability -2.70, active_move +0.38, active_shoot +0.00, active_ability -13.75, move_star +0.00, move_life -1.50, move_path -2.43, move_unseen +0.00, move_repair +0.00, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.43, shoot_ricochet +0.00, grass_move -1.18, move_invalid +0.00, total -61.09, idle windows 0.0, shots 68.0, wasted 60.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 86546857  ended tick 1200

0/shield P1 11 (k3 s0 L1 d2) | 1/boost P3 6 (k2 s0 L0 d3) | 2/pierce P2 9 (k3 s0 L0 d3) | 3/cloak P4 5 (k1 s0 L1 d2)

m1 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 11 | 3 | 0 | 1 | 2 | 1 | 98 | 89 | 0 | 1 | True | 0 | -88.92 |
| 1 | 1 net 1 boost | boost | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 24 | 17 | 0 | 0 | False | 0 | -19.53 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 55 | 44 | 0 | 0 | False | 0 | -42.76 |
| 3 | 3 net 3 cloak | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 95 | 91 | 0 | 3 | True | 0 | -93.16 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -46.20 | +0.00 | -4.17 | +0.00 | +0.00 | -20.00 | +0.00 | -1.00 | -3.50 | +0.00 | +0.00 | +9.00 | +0.00 | +0.70 | +0.00 | -2.75 | +0.00 | -88.92 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -11.40 | +0.00 | -1.88 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -1.48 | +0.00 | +0.00 | +6.00 | +0.00 | +0.20 | +0.00 | -0.47 | +0.00 | -19.53 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -25.40 | +0.00 | -1.86 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.50 | +0.00 | +0.00 | +9.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -42.76 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -48.30 | +0.00 | -2.91 | +0.00 | +0.00 | -18.00 | +0.00 | -1.00 | -3.24 | +0.00 | +0.00 | +3.00 | +0.00 | +0.80 | +0.00 | -1.51 | +0.00 | -93.16 |

Highlights:
- t67 died bot 2 (seat 2) lives left 2
- t67 kill bot 1 (seat 1) → bot 2 (seat 2)
- t108 died bot 1 (seat 1) lives left 2
- t108 kill bot 2 (seat 2) → bot 1 (seat 1)
- t205 died bot 0 (seat 0) lives left 2 (own_bomb)
- t205 died bot 2 (seat 2) lives left 1
- t205 kill bot 0 (seat 0) → bot 2 (seat 2)
- t219 died bot 3 (seat 3) lives left 2
- t219 kill bot 1 (seat 1) → bot 3 (seat 3)
- t251 died bot 1 (seat 1) lives left 1
- t251 kill bot 2 (seat 2) → bot 1 (seat 1)
- t354 died bot 1 (seat 1) lives left 0
- t354 kill bot 2 (seat 2) → bot 1 (seat 1)
- t359 died bot 0 (seat 0) lives left 1
- t359 kill bot 3 (seat 3) → bot 0 (seat 0)
- t548 died bot 3 (seat 3) lives left 1
- t548 kill bot 0 (seat 0) → bot 3 (seat 3)
- t622 died bot 2 (seat 2) lives left 0
- t622 kill bot 0 (seat 0) → bot 2 (seat 2)
