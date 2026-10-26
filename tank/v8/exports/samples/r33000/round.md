# Round 33000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.568 1:-1.373 2:-0.138 3:-1.015 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.25, idle_move -14.83, idle_shoot +0.00, idle_ability -1.46, active_move +1.12, active_shoot +0.00, active_ability -5.75, move_star +0.00, move_life -1.75, move_path -1.52, move_unseen +0.00, move_repair -0.12, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.35, shoot_ricochet +0.00, grass_move -0.77, move_invalid +0.00, total -23.97, idle windows 0.0, shots 33.5, wasted 27.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 426205726  ended tick 499

0/shield P2 8 (k2 s0 L1 d2) | 1/boost P1 12 (k4 s0 L0 d3) | 2/pierce P3 6 (k2 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=8 deaths=11 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 39 | 32 | 0 | 3 | True | 0 | -26.05 |
| 1 | 1 net 1 boost | boost | P1 | 12 | 4 | 0 | 0 | 3 | 1 | 40 | 29 | 0 | 0 | False | 0 | -20.92 |
| 2 | 2 net 2 pierce | pierce | P3 | 6 | 2 | 0 | 0 | 3 | 2 | 40 | 33 | 0 | 0 | False | 0 | -31.39 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 15 | 14 | 0 | 0 | False | 0 | -17.51 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -18.15 | +0.00 | -1.87 | +3.00 | +0.00 | -4.00 | +0.00 | -1.00 | -1.24 | +0.00 | +0.00 | +6.00 | +0.00 | +0.25 | +0.00 | -1.04 | +0.00 | -26.05 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -16.15 | +0.00 | -1.65 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -2.34 | +0.00 | -0.50 | +12.00 | +0.00 | +0.65 | +0.00 | -1.43 | +0.00 | -20.92 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -17.20 | +0.00 | -2.09 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.82 | +0.00 | +0.00 | +6.00 | +0.00 | +0.35 | +0.00 | -0.63 | +0.00 | -31.39 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -7.80 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.66 | +0.00 | +0.00 | +0.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -17.51 |

Highlights:
- t76 died bot 3 (seat 3) lives left 2
- t76 kill bot 1 (seat 1) → bot 3 (seat 3)
- t124 died bot 2 (seat 2) lives left 2 (own_bomb)
- t158 died bot 1 (seat 1) lives left 2 (own_bomb)
- t158 died bot 3 (seat 3) lives left 1
- t158 kill bot 1 (seat 1) → bot 3 (seat 3)
- t216 died bot 0 (seat 0) lives left 2
- t216 kill bot 2 (seat 2) → bot 0 (seat 0)
- t232 died bot 3 (seat 3) lives left 0
- t232 kill bot 2 (seat 2) → bot 3 (seat 3)
- t271 died bot 1 (seat 1) lives left 1
- t271 kill bot 0 (seat 0) → bot 1 (seat 1)
- t328 died bot 2 (seat 2) lives left 1 (own_bomb)
- t415 died bot 0 (seat 0) lives left 1
- t415 kill bot 1 (seat 1) → bot 0 (seat 0)
- t469 died bot 2 (seat 2) lives left 0
- t469 kill bot 1 (seat 1) → bot 2 (seat 2)
- t499 died bot 1 (seat 1) lives left 0
- t499 kill bot 0 (seat 0) → bot 1 (seat 1)
