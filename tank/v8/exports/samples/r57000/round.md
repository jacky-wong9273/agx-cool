# Round 57000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.966 1:-0.702 2:-1.470 3:-1.589 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -8.00, idle_move -18.50, idle_shoot +0.00, idle_ability -2.67, active_move +0.00, active_shoot +0.00, active_ability -10.50, move_star +0.00, move_life -1.56, move_path -1.15, move_unseen +0.00, move_repair -0.38, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.51, shoot_ricochet +0.00, grass_move -1.79, move_invalid +0.00, total -40.29, idle windows 0.0, shots 45.0, wasted 41.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 435290067  ended tick 590

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P2 6 (k2 s0 L0 d3) | 2/pierce P1 10 (k2 s0 L2 d1) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=5 deaths=10 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 29 | 27 | 0 | 0 | False | 0 | -34.26 |
| 1 | 1 net 1 boost | boost | P2 | 6 | 2 | 0 | 0 | 3 | 1 | 49 | 45 | 0 | 0 | False | 0 | -41.15 |
| 2 | 2 net 2 pierce | pierce | P1 | 10 | 2 | 0 | 2 | 1 | 1 | 53 | 47 | 0 | 3 | True | 0 | -43.08 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 49 | 45 | 0 | 0 | False | 0 | -42.66 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -15.30 | +0.00 | -1.46 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.06 | +0.00 | -0.50 | +0.00 | +0.00 | +0.45 | +0.00 | -0.39 | +0.00 | -34.26 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.25 | +0.00 | -3.35 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.34 | +0.00 | +0.00 | +6.00 | +0.00 | +0.15 | +0.00 | -0.36 | +0.00 | -41.15 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -17.70 | +0.00 | -4.01 | +0.00 | +0.00 | -12.00 | +0.00 | -0.25 | -0.68 | +0.00 | +0.00 | +6.00 | +0.00 | +0.65 | +0.00 | -5.09 | +0.00 | -43.08 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.75 | +0.00 | -1.87 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.50 | +0.00 | -1.00 | +3.00 | +0.00 | +0.80 | +0.00 | -1.34 | +0.00 | -42.66 |

Highlights:
- t107 died bot 0 (seat 0) lives left 2 (own_bomb)
- t202 died bot 3 (seat 3) lives left 2 (own_bomb)
- t216 died bot 1 (seat 1) lives left 2 (own_bomb)
- t298 died bot 0 (seat 0) lives left 1
- t298 kill bot 1 (seat 1) → bot 0 (seat 0)
- t369 died bot 3 (seat 3) lives left 1
- t369 kill bot 1 (seat 1) → bot 3 (seat 3)
- t377 died bot 1 (seat 1) lives left 1
- t377 kill bot 3 (seat 3) → bot 1 (seat 1)
- t421 died bot 0 (seat 0) lives left 0 (own_bomb)
- t511 died bot 2 (seat 2) lives left 2 (own_bomb)
- t549 died bot 1 (seat 1) lives left 0
- t549 kill bot 2 (seat 2) → bot 1 (seat 1)
- t590 died bot 3 (seat 3) lives left 0
- t590 kill bot 2 (seat 2) → bot 3 (seat 3)
