# Round 49000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.148 1:-0.258 2:-1.506 3:-1.518 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.25, idle_move -16.15, idle_shoot +0.00, idle_ability -1.78, active_move +0.38, active_shoot +0.00, active_ability -7.25, move_star +0.00, move_life -1.75, move_path -1.42, move_unseen +0.00, move_repair -0.12, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.33, shoot_ricochet +0.00, grass_move -0.45, move_invalid +0.00, total -29.72, idle windows 0.0, shots 32.2, wasted 25.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 934409782  ended tick 526

0/shield P3 0 (k0 s0 L0 d3) | 1/boost P2 8 (k2 s0 L1 d2) | 2/pierce P1 9 (k3 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=5 deaths=11 suicides=6

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 0 | 0 | 0 | 0 | 3 | 2 | 42 | 35 | 0 | 0 | False | 0 | -42.53 |
| 1 | 1 net 1 boost | boost | P2 | 8 | 2 | 0 | 1 | 2 | 2 | 38 | 28 | 0 | 3 | True | 0 | -28.26 |
| 2 | 2 net 2 pierce | pierce | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 37 | 27 | 1 | 0 | False | 0 | -23.42 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 12 | 10 | 0 | 0 | False | 0 | -24.68 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.80 | +0.00 | -1.87 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -2.18 | +0.00 | +0.00 | +0.00 | +0.00 | +0.45 | +0.00 | -0.12 | +0.00 | -42.53 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -16.80 | +0.00 | -2.09 | +1.50 | +0.00 | -7.00 | +0.00 | -1.00 | -1.30 | +0.00 | -0.50 | +6.00 | +0.00 | +0.25 | +0.00 | -1.32 | +0.00 | -28.26 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -16.40 | +0.00 | -1.88 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.32 | +0.00 | +0.00 | +9.00 | +0.00 | +0.55 | +0.00 | -0.37 | +0.00 | -23.42 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -10.60 | +0.00 | -1.25 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.88 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -24.68 |

Highlights:
- t65 died bot 3 (seat 3) lives left 2
- t65 kill bot 2 (seat 2) → bot 3 (seat 3)
- t144 died bot 1 (seat 1) lives left 2 (own_bomb)
- t144 died bot 2 (seat 2) lives left 2 (own_bomb)
- t197 died bot 3 (seat 3) lives left 1
- t197 kill bot 2 (seat 2) → bot 3 (seat 3)
- t229 died bot 0 (seat 0) lives left 2
- t229 kill bot 2 (seat 2) → bot 0 (seat 0)
- t296 died bot 3 (seat 3) lives left 0
- t296 kill bot 1 (seat 1) → bot 3 (seat 3)
- t297 died bot 1 (seat 1) lives left 1 (own_bomb)
- t297 died bot 2 (seat 2) lives left 1 (own_bomb)
- t372 died bot 0 (seat 0) lives left 1 (own_bomb)
- t446 died bot 2 (seat 2) lives left 0
- t446 kill bot 1 (seat 1) → bot 2 (seat 2)
- t526 died bot 0 (seat 0) lives left 0 (own_bomb)
