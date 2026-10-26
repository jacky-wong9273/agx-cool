# Round 35000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.225 1:-0.687 2:-1.415 3:0.049 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.50, idle_move -26.96, idle_shoot +0.00, idle_ability -2.01, active_move +0.00, active_shoot +0.00, active_ability -14.00, move_star +0.00, move_life -1.25, move_path -1.38, move_unseen +0.00, move_repair +0.00, shoot_kill +3.00, shoot_hit +0.00, shoot_break +0.41, shoot_ricochet -0.75, grass_move -10.63, move_invalid +0.00, total -68.07, idle windows 0.0, shots 65.0, wasted 58.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 730170667  ended tick 1200

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P3 3 (k1 s0 L0 d3) | 2/pierce P1 11 (k3 s0 L1 d2) | 3/cloak P2 6 (k0 s0 L3 d0)

m1 tally  kills=4 deaths=8 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 43 | 40 | 0 | 0 | False | 0 | -44.14 |
| 1 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 3 | 17 | 17 | 0 | 0 | False | 0 | -22.33 |
| 2 | 2 net 2 pierce | pierce | P1 | 11 | 3 | 0 | 1 | 2 | 1 | 97 | 77 | 1 | 1 | True | 0 | -111.74 |
| 3 | 3 net 3 cloak | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 103 | 98 | 0 | 1 | True | 0 | -94.06 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -20.90 | +0.00 | -1.24 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.64 | +0.00 | +0.00 | +0.00 | +0.00 | +0.35 | +0.00 | -0.71 | +0.00 | -44.14 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -10.35 | +0.00 | -1.45 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.68 | +0.00 | +0.00 | +3.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -22.33 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -20.00 | -46.20 | +0.00 | -3.50 | +0.00 | +0.00 | -22.00 | +0.00 | -1.00 | -1.86 | +0.00 | +0.00 | +9.00 | +0.00 | +0.50 | -3.00 | -23.68 | +0.00 | -111.74 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -30.40 | +0.00 | -1.84 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -2.34 | +0.00 | +0.00 | +0.00 | +0.00 | +0.65 | +0.00 | -18.13 | +0.00 | -94.06 |

Highlights:
- t114 died bot 1 (seat 1) lives left 2 (own_bomb)
- t205 died bot 1 (seat 1) lives left 1 (own_bomb)
- t231 died bot 0 (seat 0) lives left 2
- t231 kill bot 2 (seat 2) → bot 0 (seat 0)
- t297 died bot 1 (seat 1) lives left 0 (own_bomb)
- t297 died bot 2 (seat 2) lives left 2
- t297 kill bot 1 (seat 1) → bot 2 (seat 2)
- t441 died bot 0 (seat 0) lives left 1
- t441 kill bot 2 (seat 2) → bot 0 (seat 0)
- t442 died bot 2 (seat 2) lives left 1 (own_bomb)
- t575 died bot 0 (seat 0) lives left 0
- t575 kill bot 2 (seat 2) → bot 0 (seat 0)
