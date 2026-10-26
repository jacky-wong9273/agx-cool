# Round 54000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.919 1:-0.835 2:-1.482 3:-1.404 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -18.75, idle_move -36.64, idle_shoot +0.00, idle_ability -4.23, active_move +0.38, active_shoot +0.00, active_ability -17.25, move_star +0.00, move_life -0.88, move_path -1.87, move_unseen +0.00, move_repair +0.00, shoot_kill +2.25, shoot_hit +0.00, shoot_break +0.61, shoot_ricochet +0.00, grass_move -4.62, move_invalid +0.00, total -81.00, idle windows 0.0, shots 68.2, wasted 65.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1003087822  ended tick 1200

0/shield P1 10 (k2 s0 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 2/pierce P3 3 (k1 s0 L0 d3) | 3/cloak P2 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=7 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 100 | 96 | 0 | 1 | True | 0 | -89.04 |
| 1 | 1 net 1 boost | boost | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 89 | 89 | 0 | 3 | True | 0 | -103.05 |
| 2 | 2 net 2 pierce | pierce | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 49 | 45 | 0 | 0 | False | 0 | -38.13 |
| 3 | 3 net 3 cloak | cloak | P2 | 4 | 0 | 0 | 2 | 1 | 1 | 35 | 31 | 0 | 1 | True | 0 | -93.76 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -51.85 | +0.00 | -4.17 | +1.50 | +0.00 | -17.00 | +0.00 | -0.25 | -2.52 | +0.00 | +0.00 | +6.00 | +0.00 | +0.25 | +0.00 | +0.00 | +0.00 | -89.04 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -47.00 | +0.00 | -6.71 | +0.00 | +0.00 | -24.00 | +0.00 | -1.00 | -2.84 | +0.00 | +0.00 | +0.00 | +0.00 | +0.50 | +0.00 | +0.00 | +0.00 | -103.05 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -18.85 | +0.00 | -1.44 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.44 | +0.00 | +0.00 | +3.00 | +0.00 | +1.20 | +0.00 | -1.59 | +0.00 | -38.13 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -28.85 | +0.00 | -4.59 | +0.00 | +0.00 | -18.00 | +0.00 | -0.25 | -1.68 | +0.00 | +0.00 | +0.00 | +0.00 | +0.50 | +0.00 | -16.89 | +0.00 | -93.76 |

Highlights:
- t137 died bot 2 (seat 2) lives left 2
- t137 kill bot 0 (seat 0) → bot 2 (seat 2)
- t143 died bot 1 (seat 1) lives left 2 (own_bomb)
- t153 died bot 3 (seat 3) lives left 2 (own_bomb)
- t298 died bot 1 (seat 1) lives left 1 (own_bomb)
- t338 died bot 0 (seat 0) lives left 2
- t338 kill bot 2 (seat 2) → bot 0 (seat 0)
- t356 died bot 2 (seat 2) lives left 1 (own_bomb)
- t543 died bot 2 (seat 2) lives left 0
- t543 kill bot 0 (seat 0) → bot 2 (seat 2)
