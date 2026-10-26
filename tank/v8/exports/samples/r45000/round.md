# Round 45000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.286 1:-0.019 2:-3.311 3:-1.222 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.50, idle_move -13.35, idle_shoot +0.00, idle_ability -1.09, active_move +1.12, active_shoot +0.00, active_ability -5.25, move_star +0.00, move_life -1.56, move_path -1.14, move_unseen +0.00, move_repair +0.00, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.45, shoot_ricochet +0.00, grass_move -1.06, move_invalid +0.00, total -22.87, idle windows 0.0, shots 34.2, wasted 29.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 476721101  ended tick 521

0/shield P2 6 (k2 s0 L0 d3) | 1/boost P1 9 (k3 s0 L0 d3) | 2/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P3 4 (k0 s0 L2 d1)

m1 tally  kills=6 deaths=10 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 6 | 2 | 0 | 0 | 3 | 2 | 51 | 47 | 0 | 0 | False | 0 | -31.23 |
| 1 | 1 net 1 boost | boost | P1 | 9 | 3 | 0 | 0 | 3 | 1 | 25 | 16 | 0 | 0 | False | 0 | -5.41 |
| 2 | 2 net 2 pierce | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 13 | 11 | 0 | 0 | False | 0 | -13.63 |
| 3 | 3 net 3 cloak | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 48 | 43 | 0 | 2 | True | 0 | -41.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -17.00 | +0.00 | -1.23 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -1.84 | +0.00 | +0.00 | +6.00 | +0.00 | +0.35 | +0.00 | -2.01 | +0.00 | -31.23 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -1.00 | -7.95 | +0.00 | -0.62 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -0.82 | +0.00 | +0.00 | +9.00 | +0.00 | +0.20 | +0.00 | -0.72 | +0.00 | -5.41 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -8.40 | +0.00 | -0.62 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -0.78 | +0.00 | +0.00 | +3.00 | +0.00 | +0.10 | +0.00 | -0.43 | +0.00 | -13.63 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -20.05 | +0.00 | -1.88 | +0.00 | +0.00 | -8.00 | +0.00 | -0.25 | -1.12 | +0.00 | +0.00 | +0.00 | +0.00 | +1.15 | +0.00 | -1.08 | +0.00 | -41.23 |

Highlights:
- t58 died bot 2 (seat 2) lives left 2
- t58 kill bot 1 (seat 1) → bot 2 (seat 2)
- t83 died bot 1 (seat 1) lives left 2 (own_bomb)
- t147 died bot 2 (seat 2) lives left 1
- t147 kill bot 1 (seat 1) → bot 2 (seat 2)
- t176 died bot 0 (seat 0) lives left 2
- t176 kill bot 1 (seat 1) → bot 0 (seat 0)
- t223 died bot 1 (seat 1) lives left 1
- t223 kill bot 2 (seat 2) → bot 1 (seat 1)
- t251 died bot 3 (seat 3) lives left 2 (own_bomb)
- t270 died bot 2 (seat 2) lives left 0
- t270 kill bot 0 (seat 0) → bot 2 (seat 2)
- t282 died bot 1 (seat 1) lives left 0
- t282 kill bot 0 (seat 0) → bot 1 (seat 1)
- t299 died bot 0 (seat 0) lives left 1 (own_bomb)
- t521 died bot 0 (seat 0) lives left 0 (own_bomb)
