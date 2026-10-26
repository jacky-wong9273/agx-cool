# Round 50000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.273 1:-0.588 2:-1.408 3:-1.295 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.75, idle_move -15.83, idle_shoot +0.00, idle_ability -1.30, active_move +0.38, active_shoot +0.00, active_ability -7.25, move_star +0.00, move_life -1.75, move_path -1.48, move_unseen +0.00, move_repair +0.00, shoot_kill +7.50, shoot_hit +0.00, shoot_break +0.26, shoot_ricochet +0.00, grass_move -1.56, move_invalid +0.00, total -26.77, idle windows 0.0, shots 31.8, wasted 25.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 961542417  ended tick 574

0/shield P2 9 (k3 s0 L0 d3) | 1/boost P4 6 (k2 s0 L0 d3) | 2/pierce P3 6 (k2 s0 L0 d3) | 3/cloak P1 11 (k3 s0 L1 d2)

m1 tally  kills=10 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 37 | 30 | 0 | 0 | False | 0 | -20.52 |
| 1 | 1 net 1 boost | boost | P4 | 6 | 2 | 0 | 0 | 3 | 2 | 22 | 19 | 0 | 0 | False | 0 | -14.00 |
| 2 | 2 net 2 pierce | pierce | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 26 | 21 | 0 | 0 | False | 0 | -38.87 |
| 3 | 3 net 3 cloak | cloak | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 42 | 33 | 0 | 2 | True | 0 | -33.71 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -13.65 | +0.00 | -2.10 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -1.14 | +0.00 | +0.00 | +9.00 | +0.00 | +0.25 | +0.00 | -2.38 | +0.00 | -20.52 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -8.55 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -1.14 | +0.00 | +0.00 | +6.00 | +0.00 | +0.10 | +0.00 | +0.00 | +0.00 | -14.00 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -21.80 | +0.00 | -1.87 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.50 | +0.00 | +0.00 | +6.00 | +0.00 | +0.25 | +0.00 | -0.94 | +0.00 | -38.87 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -19.30 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -1.00 | -2.12 | +0.00 | +0.00 | +9.00 | +0.00 | +0.45 | +0.00 | -2.92 | +0.00 | -33.71 |

Highlights:
- t84 died bot 1 (seat 1) lives left 2 (own_bomb)
- t145 died bot 1 (seat 1) lives left 1
- t145 kill bot 0 (seat 0) → bot 1 (seat 1)
- t164 died bot 3 (seat 3) lives left 2
- t164 kill bot 0 (seat 0) → bot 3 (seat 3)
- t182 died bot 2 (seat 2) lives left 2
- t182 kill bot 1 (seat 1) → bot 2 (seat 2)
- t187 died bot 0 (seat 0) lives left 2
- t187 kill bot 1 (seat 1) → bot 0 (seat 0)
- t265 died bot 1 (seat 1) lives left 0 (own_bomb)
- t293 died bot 0 (seat 0) lives left 1
- t293 kill bot 2 (seat 2) → bot 0 (seat 0)
- t327 died bot 2 (seat 2) lives left 1
- t327 kill bot 3 (seat 3) → bot 2 (seat 2)
- t416 died bot 3 (seat 3) lives left 1
- t416 kill bot 0 (seat 0) → bot 3 (seat 3)
- t435 died bot 0 (seat 0) lives left 0
- t435 kill bot 2 (seat 2) → bot 0 (seat 0)
- t435 kill bot 3 (seat 3) → bot 0 (seat 0)
- t574 died bot 2 (seat 2) lives left 0
- t574 kill bot 3 (seat 3) → bot 2 (seat 2)
