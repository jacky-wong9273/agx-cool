# Round 61000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:0.196 1:-1.314 2:-1.245 3:-1.433 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.75, idle_move -17.39, idle_shoot +0.00, idle_ability -1.34, active_move +0.38, active_shoot +0.00, active_ability -8.25, move_star +0.00, move_life -1.75, move_path -1.73, move_unseen +0.00, move_repair +0.12, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.34, shoot_ricochet +0.00, grass_move -1.53, move_invalid +0.00, total -31.91, idle windows 0.0, shots 41.8, wasted 33.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 174051551  ended tick 666

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P1 9 (k3 s0 L0 d3) | 2/pierce P2 9 (k3 s0 L0 d3) | 3/cloak P3 8 (k2 s0 L1 d2)

m1 tally  kills=8 deaths=11 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 33 | 30 | 0 | 0 | False | 0 | -24.67 |
| 1 | 1 net 1 boost | boost | P1 | 9 | 3 | 0 | 0 | 3 | 1 | 30 | 20 | 0 | 0 | False | 0 | -15.08 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 3 | 0 | 0 | 3 | 1 | 43 | 35 | 0 | 0 | False | 0 | -42.59 |
| 3 | 3 net 3 cloak | cloak | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 61 | 49 | 0 | 3 | True | 0 | -45.28 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -10.80 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -1.18 | +0.00 | -0.50 | +0.00 | +0.00 | +0.45 | +0.00 | -1.23 | +0.00 | -24.67 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -12.60 | +0.00 | -0.82 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -1.16 | +0.00 | +0.00 | +9.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -15.08 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -22.15 | +0.00 | -2.07 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -2.20 | +0.00 | +1.50 | +9.00 | +0.00 | +0.30 | +0.00 | -2.97 | +0.00 | -42.59 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -24.00 | +0.00 | -2.07 | +0.00 | +0.00 | -10.00 | +0.00 | -1.00 | -2.38 | +0.00 | -0.50 | +6.00 | +0.00 | +0.60 | +0.00 | -1.93 | +0.00 | -45.28 |

Highlights:
- t95 died bot 0 (seat 0) lives left 2
- t95 kill bot 1 (seat 1) → bot 0 (seat 0)
- t100 died bot 1 (seat 1) lives left 2 (own_bomb)
- t176 died bot 2 (seat 2) lives left 2
- t176 kill bot 1 (seat 1) → bot 2 (seat 2)
- t188 died bot 1 (seat 1) lives left 1
- t188 kill bot 2 (seat 2) → bot 1 (seat 1)
- t188 died bot 3 (seat 3) lives left 2
- t188 kill bot 2 (seat 2) → bot 3 (seat 3)
- t235 died bot 0 (seat 0) lives left 1 (own_bomb)
- t312 died bot 2 (seat 2) lives left 1 (own_bomb)
- t349 died bot 0 (seat 0) lives left 0
- t349 kill bot 1 (seat 1) → bot 0 (seat 0)
- t356 died bot 1 (seat 1) lives left 0
- t356 kill bot 3 (seat 3) → bot 1 (seat 1)
- t459 died bot 3 (seat 3) lives left 1
- t459 kill bot 2 (seat 2) → bot 3 (seat 3)
- t666 died bot 2 (seat 2) lives left 0
- t666 kill bot 3 (seat 3) → bot 2 (seat 2)
