# Round 28000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.311 1:-0.540 2:-1.688 3:-0.747 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.25, idle_move -15.60, idle_shoot +0.00, idle_ability -1.51, active_move +0.38, active_shoot +0.00, active_ability -8.25, move_star +0.00, move_life -1.75, move_path -0.79, move_unseen +0.00, move_repair -0.25, shoot_kill +8.25, shoot_hit +0.00, shoot_break +0.24, shoot_ricochet -0.75, grass_move -0.81, move_invalid +0.00, total -26.09, idle windows 0.0, shots 32.0, wasted 21.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 395932396  ended tick 622

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P3 9 (k3 s0 L0 d3) | 2/pierce P1 14 (k4 s0 L1 d2) | 3/cloak P2 12 (k4 s0 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 14 | 9 | 0 | 0 | False | 0 | -20.48 |
| 1 | 1 net 1 boost | boost | P3 | 9 | 3 | 0 | 0 | 3 | 0 | 52 | 43 | 0 | 0 | False | 0 | -38.30 |
| 2 | 2 net 2 pierce | pierce | P1 | 14 | 4 | 0 | 1 | 2 | 0 | 35 | 19 | 0 | 3 | True | 0 | -35.21 |
| 3 | 3 net 3 cloak | cloak | P2 | 12 | 4 | 0 | 0 | 3 | 0 | 27 | 13 | 1 | 0 | False | 0 | -10.37 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -7.85 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.18 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | -1.09 | +0.00 | -20.48 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.45 | +0.00 | -4.19 | +1.50 | +0.00 | -11.00 | +0.00 | -2.00 | -1.60 | +0.00 | -1.00 | +9.00 | +0.00 | +0.60 | +0.00 | -1.17 | +0.00 | -38.30 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -23.25 | +0.00 | -1.23 | +0.00 | +0.00 | -12.00 | +0.00 | -1.00 | -0.96 | +0.00 | +0.00 | +12.00 | +0.00 | +0.20 | +0.00 | -0.97 | +0.00 | -35.21 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -10.85 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.42 | +0.00 | +0.00 | +12.00 | +0.00 | +0.10 | -3.00 | +0.00 | +0.00 | -10.37 |

Highlights:
- t82 died bot 0 (seat 0) lives left 2
- t82 kill bot 3 (seat 3) → bot 0 (seat 0)
- t135 died bot 3 (seat 3) lives left 2
- t135 kill bot 1 (seat 1) → bot 3 (seat 3)
- t162 died bot 1 (seat 1) lives left 2
- t162 kill bot 3 (seat 3) → bot 1 (seat 1)
- t175 died bot 0 (seat 0) lives left 1
- t175 kill bot 2 (seat 2) → bot 0 (seat 0)
- t218 died bot 3 (seat 3) lives left 1
- t218 kill bot 2 (seat 2) → bot 3 (seat 3)
- t276 died bot 2 (seat 2) lives left 2
- t276 kill bot 3 (seat 3) → bot 2 (seat 2)
- t286 died bot 0 (seat 0) lives left 0
- t286 kill bot 3 (seat 3) → bot 0 (seat 0)
- t292 died bot 3 (seat 3) lives left 0
- t292 kill bot 1 (seat 1) → bot 3 (seat 3)
- t352 died bot 1 (seat 1) lives left 1
- t352 kill bot 2 (seat 2) → bot 1 (seat 1)
- t558 died bot 2 (seat 2) lives left 1
- t558 kill bot 1 (seat 1) → bot 2 (seat 2)
- t622 died bot 1 (seat 1) lives left 0
- t622 kill bot 2 (seat 2) → bot 1 (seat 1)
