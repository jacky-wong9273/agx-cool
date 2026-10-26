# Round 51000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.506 1:-1.355 2:-1.337 3:-1.366 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -4.50, idle_move -13.71, idle_shoot +0.00, idle_ability -1.46, active_move +1.12, active_shoot +0.00, active_ability -5.25, move_star +0.00, move_life -1.75, move_path -1.16, move_unseen +0.00, move_repair -0.12, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.27, shoot_ricochet -1.50, grass_move -0.51, move_invalid +0.00, total -21.82, idle windows 0.0, shots 32.0, wasted 23.2, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 70635447  ended tick 439

0/shield P1 18 (k6 s0 L0 d3) | 1/boost P4 2 (k0 s0 L1 d2) | 2/pierce P2 6 (k2 s0 L0 d3) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=9 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 18 | 6 | 0 | 0 | 3 | 1 | 40 | 27 | 0 | 0 | False | 0 | -1.43 |
| 1 | 1 net 1 boost | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 29 | 26 | 0 | 3 | True | 0 | -36.19 |
| 2 | 2 net 2 pierce | pierce | P2 | 6 | 2 | 0 | 0 | 3 | 1 | 36 | 25 | 1 | 0 | False | 0 | -32.03 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 23 | 15 | 1 | 0 | False | 0 | -17.62 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -16.30 | +0.00 | -1.45 | +4.50 | +0.00 | +1.00 | +0.00 | -2.00 | -1.04 | +0.00 | +0.00 | +18.00 | +0.00 | +0.05 | +0.00 | -0.18 | +0.00 | -1.43 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -14.20 | +0.00 | -2.31 | +0.00 | +0.00 | -10.00 | +0.00 | -1.00 | -1.82 | +0.00 | -0.50 | +0.00 | +0.00 | +0.55 | +0.00 | -0.90 | +0.00 | -36.19 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -15.05 | +0.00 | -1.88 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.46 | +0.00 | +0.00 | +6.00 | +0.00 | +0.30 | -3.00 | -0.95 | +0.00 | -32.03 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -9.30 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.32 | +0.00 | +0.00 | +3.00 | +0.00 | +0.20 | -3.00 | +0.00 | +0.00 | -17.62 |

Highlights:
- t89 died bot 0 (seat 0) lives left 2 (own_bomb)
- t89 died bot 3 (seat 3) lives left 2
- t89 kill bot 0 (seat 0) → bot 3 (seat 3)
- t149 died bot 3 (seat 3) lives left 1
- t149 kill bot 0 (seat 0) → bot 3 (seat 3)
- t155 died bot 2 (seat 2) lives left 2
- t155 kill bot 0 (seat 0) → bot 2 (seat 2)
- t220 died bot 0 (seat 0) lives left 1
- t220 kill bot 2 (seat 2) → bot 0 (seat 0)
- t238 died bot 1 (seat 1) lives left 2
- t238 kill bot 3 (seat 3) → bot 1 (seat 1)
- t269 died bot 3 (seat 3) lives left 0
- t269 kill bot 0 (seat 0) → bot 3 (seat 3)
- t276 died bot 2 (seat 2) lives left 1
- t276 kill bot 0 (seat 0) → bot 2 (seat 2)
- t409 died bot 1 (seat 1) lives left 1
- t409 kill bot 0 (seat 0) → bot 1 (seat 1)
- t439 died bot 0 (seat 0) lives left 0
- t439 kill bot 2 (seat 2) → bot 0 (seat 0)
- t439 died bot 2 (seat 2) lives left 0 (own_bomb)
