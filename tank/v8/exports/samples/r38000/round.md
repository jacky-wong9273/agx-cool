# Round 38000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.047 1:-0.491 2:-1.756 3:-1.444 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.00, idle_move -12.19, idle_shoot +0.00, idle_ability -1.09, active_move +0.75, active_shoot +0.00, active_ability -6.00, move_star +0.00, move_life -1.75, move_path -1.26, move_unseen +0.00, move_repair +0.00, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.26, shoot_ricochet -0.75, grass_move -1.04, move_invalid +0.00, total -22.06, idle windows 0.0, shots 33.8, wasted 22.5, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 72575073  ended tick 434

0/shield P1 14 (k4 s0 L1 d2) | 1/boost P2 12 (k4 s0 L0 d3) | 2/pierce P3 0 (k0 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=8 deaths=11 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 14 | 4 | 0 | 1 | 2 | 1 | 40 | 22 | 0 | 2 | True | 0 | -16.21 |
| 1 | 1 net 1 boost | boost | P2 | 12 | 4 | 0 | 0 | 3 | 1 | 40 | 27 | 1 | 0 | False | 0 | -20.42 |
| 2 | 2 net 2 pierce | pierce | P3 | 0 | 0 | 0 | 0 | 3 | 1 | 33 | 25 | 0 | 0 | False | 0 | -30.11 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 22 | 16 | 0 | 0 | False | 0 | -21.51 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -13.25 | +0.00 | -1.45 | +1.50 | +0.00 | -5.00 | +0.00 | -1.00 | -1.16 | +0.00 | +0.00 | +12.00 | +0.00 | +0.10 | +0.00 | -1.95 | +0.00 | -16.21 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -13.25 | +0.00 | -1.23 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -1.90 | +0.00 | +0.00 | +12.00 | +0.00 | +0.45 | -3.00 | -0.98 | +0.00 | -20.42 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -12.25 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.16 | +0.00 | +0.00 | +0.00 | +0.00 | +0.35 | +0.00 | -1.23 | +0.00 | -30.11 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -10.00 | +0.00 | -0.84 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.82 | +0.00 | +0.00 | +0.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -21.51 |

Highlights:
- t84 died bot 2 (seat 2) lives left 2 (own_bomb)
- t101 died bot 3 (seat 3) lives left 2
- t101 kill bot 1 (seat 1) → bot 3 (seat 3)
- t152 died bot 1 (seat 1) lives left 2 (own_bomb)
- t173 died bot 0 (seat 0) lives left 2 (own_bomb)
- t173 died bot 3 (seat 3) lives left 1
- t173 kill bot 0 (seat 0) → bot 3 (seat 3)
- t239 died bot 2 (seat 2) lives left 1
- t239 kill bot 1 (seat 1) → bot 2 (seat 2)
- t270 died bot 1 (seat 1) lives left 1
- t270 kill bot 0 (seat 0) → bot 1 (seat 1)
- t281 died bot 3 (seat 3) lives left 0
- t281 kill bot 0 (seat 0) → bot 3 (seat 3)
- t356 died bot 0 (seat 0) lives left 1
- t356 kill bot 1 (seat 1) → bot 0 (seat 0)
- t379 died bot 2 (seat 2) lives left 0
- t379 kill bot 1 (seat 1) → bot 2 (seat 2)
- t434 died bot 1 (seat 1) lives left 0
- t434 kill bot 0 (seat 0) → bot 1 (seat 1)
