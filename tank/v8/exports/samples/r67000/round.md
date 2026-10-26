# Round 67000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.878 1:-0.566 2:-1.202 3:-1.459 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.75, idle_move -15.04, idle_shoot +0.00, idle_ability -1.25, active_move +0.75, active_shoot +0.00, active_ability -6.00, move_star +0.00, move_life -1.75, move_path -1.21, move_unseen +0.00, move_repair +0.00, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.43, shoot_ricochet -3.00, grass_move -0.66, move_invalid +0.00, total -28.22, idle windows 0.0, shots 34.5, wasted 28.2, self hits 1.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 272686230  ended tick 453

0/shield P1 9 (k3 s0 L0 d3) | 1/boost P4 0 (k0 s0 L0 d3) | 2/pierce P2 8 (k2 s0 L1 d2) | 3/cloak P3 6 (k2 s0 L0 d3)

m1 tally  kills=7 deaths=11 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 38 | 31 | 0 | 0 | False | 0 | -13.30 |
| 1 | 1 net 1 boost | boost | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 29 | 25 | 3 | 0 | False | 0 | -39.86 |
| 2 | 2 net 2 pierce | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 1 | 43 | 37 | 1 | 3 | True | 0 | -33.31 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 28 | 20 | 0 | 0 | False | 0 | -26.42 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -14.15 | +0.00 | -1.66 | +3.00 | +0.00 | -2.00 | +0.00 | -2.00 | -0.96 | +0.00 | +0.00 | +9.00 | +0.00 | +0.15 | +0.00 | -0.68 | +0.00 | -13.30 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -13.45 | +0.00 | -1.03 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.52 | +0.00 | +0.00 | +0.00 | +0.00 | +0.45 | -9.00 | -0.31 | +0.00 | -39.86 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -15.45 | +0.00 | -1.89 | +0.00 | +0.00 | -8.00 | +0.00 | -1.00 | -1.38 | +0.00 | +0.00 | +6.00 | +0.00 | +0.70 | -3.00 | -1.29 | +0.00 | -33.31 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -17.10 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -1.96 | +0.00 | +0.00 | +6.00 | +0.00 | +0.40 | +0.00 | -0.35 | +0.00 | -26.42 |

Highlights:
- t130 died bot 1 (seat 1) lives left 2 (own_shell)
- t135 died bot 3 (seat 3) lives left 2
- t135 kill bot 0 (seat 0) → bot 3 (seat 3)
- t178 died bot 0 (seat 0) lives left 2 (own_bomb)
- t210 died bot 2 (seat 2) lives left 2
- t210 kill bot 3 (seat 3) → bot 2 (seat 2)
- t217 died bot 1 (seat 1) lives left 1
- t217 kill bot 2 (seat 2) → bot 1 (seat 1)
- t268 died bot 0 (seat 0) lives left 1 (own_bomb)
- t300 died bot 3 (seat 3) lives left 1
- t300 kill bot 0 (seat 0) → bot 3 (seat 3)
- t307 died bot 2 (seat 2) lives left 1 (own_bomb)
- t381 died bot 1 (seat 1) lives left 0
- t381 kill bot 0 (seat 0) → bot 1 (seat 1)
- t407 died bot 0 (seat 0) lives left 0
- t407 kill bot 3 (seat 3) → bot 0 (seat 0)
- t453 died bot 3 (seat 3) lives left 0
- t453 kill bot 2 (seat 2) → bot 3 (seat 3)
