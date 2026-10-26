# Round 70000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-2.011 1:-0.663 2:-1.339 3:-1.406 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -3.75, idle_move -11.65, idle_shoot +0.00, idle_ability -0.98, active_move +0.00, active_shoot +0.00, active_ability -7.00, move_star +0.00, move_life -1.75, move_path -0.05, move_unseen +0.00, move_repair +0.00, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.30, shoot_ricochet +0.00, grass_move -0.15, move_invalid +0.00, total -18.28, idle windows 0.0, shots 31.8, wasted 26.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 401629802  ended tick 398

0/shield P1 9 (k3 s0 L0 d3) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P4 5 (k1 s0 L1 d2) | 3/cloak P3 6 (k2 s0 L0 d3)

m1 tally  kills=9 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 9 | 3 | 0 | 0 | 3 | 0 | 29 | 22 | 0 | 0 | False | 0 | -12.86 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 1 | 31 | 22 | 0 | 0 | False | 0 | -20.50 |
| 2 | 2 net 2 pierce | pierce | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 38 | 35 | 0 | 3 | True | 0 | -25.00 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 29 | 27 | 0 | 0 | False | 0 | -14.77 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -10.10 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.40 | +0.00 | +0.00 | +9.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -12.86 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -13.75 | +0.00 | -1.45 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.52 | +0.00 | +0.00 | +9.00 | +0.00 | +0.25 | +0.00 | -0.03 | +0.00 | -20.50 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -13.55 | +0.00 | -1.45 | +0.00 | +0.00 | -8.00 | +0.00 | -1.00 | +0.58 | +0.00 | +0.00 | +3.00 | +0.00 | +0.60 | +0.00 | -0.18 | +0.00 | -25.00 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -9.20 | +0.00 | -0.62 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | +0.12 | +0.00 | +0.00 | +6.00 | +0.00 | +0.30 | +0.00 | -0.37 | +0.00 | -14.77 |

Highlights:
- t57 died bot 0 (seat 0) lives left 2
- t57 kill bot 1 (seat 1) → bot 0 (seat 0)
- t83 died bot 3 (seat 3) lives left 2
- t83 kill bot 1 (seat 1) → bot 3 (seat 3)
- t119 died bot 1 (seat 1) lives left 2
- t119 kill bot 0 (seat 0) → bot 1 (seat 1)
- t141 died bot 2 (seat 2) lives left 2 (own_bomb)
- t188 died bot 0 (seat 0) lives left 1
- t188 kill bot 3 (seat 3) → bot 0 (seat 0)
- t196 died bot 3 (seat 3) lives left 1
- t196 kill bot 0 (seat 0) → bot 3 (seat 3)
- t230 died bot 1 (seat 1) lives left 1 (own_bomb)
- t284 died bot 2 (seat 2) lives left 1
- t284 kill bot 0 (seat 0) → bot 2 (seat 2)
- t288 died bot 0 (seat 0) lives left 0
- t288 kill bot 3 (seat 3) → bot 0 (seat 0)
- t294 died bot 3 (seat 3) lives left 0
- t294 kill bot 1 (seat 1) → bot 3 (seat 3)
- t398 died bot 1 (seat 1) lives left 0
- t398 kill bot 2 (seat 2) → bot 1 (seat 1)
