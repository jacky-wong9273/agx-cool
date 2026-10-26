# Round 100 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.999e-03. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.634 1:-0.540 2:-1.648 3:-0.655 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.00, idle_move -17.74, idle_shoot +0.00, idle_ability -1.30, active_move +0.00, active_shoot +0.00, active_ability -9.00, move_star +0.00, move_life -1.75, move_path -1.42, move_unseen +0.00, move_repair -0.38, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.19, shoot_ricochet +0.00, grass_move -1.96, move_invalid +0.00, total -34.09, idle windows 0.0, shots 28.5, wasted 26.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 546316022  ended tick 638

0/shield P1 11 (k3 s0 L1 d2) | 1/boost P4 0 (k0 s0 L0 d3) | 2/pierce P3 6 (k2 s0 L0 d3) | 3/cloak P2 6 (k2 s0 L0 d3)

m1 tally  kills=7 deaths=11 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 17 | 15 | 0 | 1 | True | 0 | -39.21 |
| 1 | 1 net 1 boost | boost | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 10 | 10 | 0 | 0 | False | 0 | -33.25 |
| 2 | 2 net 2 pierce | pierce | P3 | 6 | 2 | 0 | 0 | 3 | 2 | 32 | 30 | 0 | 0 | False | 0 | -18.84 |
| 3 | 3 net 3 cloak | cloak | P2 | 6 | 2 | 0 | 0 | 3 | 0 | 55 | 49 | 0 | 0 | False | 0 | -45.07 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -19.95 | +0.00 | -1.86 | +0.00 | +0.00 | -12.00 | +0.00 | -1.00 | -2.28 | +0.00 | -1.00 | +9.00 | +0.00 | +0.20 | +0.00 | -3.32 | +0.00 | -39.21 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -14.50 | +0.00 | -1.25 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.50 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -33.25 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -13.45 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.18 | +0.00 | +0.00 | +6.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -18.84 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -23.05 | +0.00 | -1.67 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.70 | +0.00 | -0.50 | +6.00 | +0.00 | +0.35 | +0.00 | -4.50 | +0.00 | -45.07 |

Highlights:
- t81 died bot 1 (seat 1) lives left 2
- t81 kill bot 0 (seat 0) → bot 1 (seat 1)
- t93 died bot 2 (seat 2) lives left 2 (own_bomb)
- t185 died bot 2 (seat 2) lives left 1 (own_bomb)
- t185 died bot 3 (seat 3) lives left 2
- t185 kill bot 2 (seat 2) → bot 3 (seat 3)
- t237 died bot 1 (seat 1) lives left 1 (own_bomb)
- t275 died bot 0 (seat 0) lives left 2
- t275 kill bot 2 (seat 2) → bot 0 (seat 0)
- t330 died bot 2 (seat 2) lives left 0
- t330 kill bot 3 (seat 3) → bot 2 (seat 2)
- t402 died bot 1 (seat 1) lives left 0 (own_bomb)
- t412 died bot 3 (seat 3) lives left 1
- t412 kill bot 0 (seat 0) → bot 3 (seat 3)
- t417 died bot 0 (seat 0) lives left 1
- t417 kill bot 3 (seat 3) → bot 0 (seat 0)
- t638 died bot 3 (seat 3) lives left 0
- t638 kill bot 0 (seat 0) → bot 3 (seat 3)
