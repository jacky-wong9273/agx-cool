# Round 60000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.698 1:-0.708 2:-1.791 3:-1.298 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -11.00, idle_move -27.82, idle_shoot +0.00, idle_ability -1.71, active_move +0.38, active_shoot +0.00, active_ability -11.25, move_star +0.50, move_life -1.56, move_path -1.36, move_unseen +0.00, move_repair +0.00, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.31, shoot_ricochet +0.00, grass_move -0.59, move_invalid +0.00, total -50.35, idle windows 0.0, shots 49.0, wasted 45.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 589740287  ended tick 1080

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P2 6 (k2 s0 L0 d3) | 2/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P1 6 (k0 s1 L2 d1)

m1 tally  kills=5 deaths=10 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 2 | 94 | 91 | 0 | 0 | False | 0 | -82.05 |
| 1 | 1 net 1 boost | boost | P2 | 6 | 2 | 0 | 0 | 3 | 2 | 36 | 28 | 0 | 0 | False | 0 | -17.95 |
| 2 | 2 net 2 pierce | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 1 | 24 | 23 | 0 | 0 | False | 0 | -17.50 |
| 3 | 3 net 3 cloak | cloak | P1 | 6 | 0 | 1 | 2 | 1 | 0 | 42 | 41 | 0 | 3 | True | 0 | -83.90 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -43.25 | +0.00 | -2.90 | +0.00 | +0.00 | -18.00 | +0.00 | -2.00 | -2.48 | +0.00 | +0.00 | +6.00 | +0.00 | +0.65 | +0.00 | -1.07 | +0.00 | -82.05 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -13.65 | +0.00 | -1.03 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -0.82 | +0.00 | +0.00 | +6.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -17.95 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -7.80 | +0.00 | -0.62 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.20 | +0.00 | +0.00 | +3.00 | +0.00 | +0.25 | +0.00 | -1.13 | +0.00 | -17.50 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -46.60 | +0.00 | -2.27 | +0.00 | +0.00 | -16.00 | +2.00 | -0.25 | -1.92 | +0.00 | +0.00 | +0.00 | +0.00 | +0.30 | +0.00 | -0.15 | +0.00 | -83.90 |

Highlights:
- t81 died bot 1 (seat 1) lives left 2 (own_bomb)
- t91 died bot 2 (seat 2) lives left 2
- t91 kill bot 0 (seat 0) → bot 2 (seat 2)
- t119 died bot 0 (seat 0) lives left 2
- t119 kill bot 1 (seat 1) → bot 0 (seat 0)
- t150 star bot 3 (seat 3)
- t190 died bot 3 (seat 3) lives left 2
- t190 kill bot 2 (seat 2) → bot 3 (seat 3)
- t199 died bot 2 (seat 2) lives left 1
- t199 kill bot 1 (seat 1) → bot 2 (seat 2)
- t225 died bot 1 (seat 1) lives left 1
- t225 kill bot 0 (seat 0) → bot 1 (seat 1)
- t234 died bot 0 (seat 0) lives left 1 (own_bomb)
- t281 died bot 2 (seat 2) lives left 0 (own_bomb)
- t381 died bot 1 (seat 1) lives left 0 (own_bomb)
- t1080 died bot 0 (seat 0) lives left 0 (own_bomb)
