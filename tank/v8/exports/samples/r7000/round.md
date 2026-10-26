# Round 7000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.486e-03. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:0.048 1:-0.800 2:-1.636 3:-1.406 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -20.25, idle_move -44.41, idle_shoot +0.00, idle_ability -4.27, active_move +0.38, active_shoot +0.00, active_ability -18.75, move_star +0.00, move_life -0.56, move_path -2.23, move_unseen +0.00, move_repair +0.00, shoot_kill +3.00, shoot_hit +0.00, shoot_break +0.29, shoot_ricochet +0.00, grass_move -1.57, move_invalid +0.00, total -88.38, idle windows 0.0, shots 53.5, wasted 48.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 455234346  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 1/boost P1 13 (k3 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P4 3 (k1 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 52 | 51 | 0 | 3 | True | 0 | -102.31 |
| 1 | 1 net 1 boost | boost | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 92 | 78 | 0 | 2 | True | 0 | -85.77 |
| 2 | 2 net 2 pierce | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 21 | 21 | 0 | 3 | True | 0 | -109.81 |
| 3 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 49 | 43 | 0 | 0 | False | 0 | -55.62 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -54.00 | +0.00 | -2.25 | +0.00 | +0.00 | -20.00 | +0.00 | +0.00 | -2.46 | +0.00 | +0.00 | +0.00 | +0.00 | +0.40 | +0.00 | +0.00 | +0.00 | -102.31 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -37.60 | +0.00 | -7.12 | +1.50 | +0.00 | -21.00 | +0.00 | -0.25 | -3.54 | +0.00 | +0.00 | +9.00 | +0.00 | +0.50 | +0.00 | -6.26 | +0.00 | -85.77 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -55.60 | +0.00 | -6.50 | +0.00 | +0.00 | -22.00 | +0.00 | +0.00 | -1.76 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -109.81 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -12.00 | -30.45 | +0.00 | -1.23 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.14 | +0.00 | +0.00 | +3.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -55.62 |

Highlights:
- t439 died bot 3 (seat 3) lives left 2
- t439 kill bot 1 (seat 1) → bot 3 (seat 3)
- t513 died bot 3 (seat 3) lives left 1
- t513 kill bot 1 (seat 1) → bot 3 (seat 3)
- t604 died bot 1 (seat 1) lives left 2
- t604 kill bot 3 (seat 3) → bot 1 (seat 1)
- t715 died bot 3 (seat 3) lives left 0
- t715 kill bot 1 (seat 1) → bot 3 (seat 3)
