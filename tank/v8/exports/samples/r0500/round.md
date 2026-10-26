# Round 500 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.909e-03. entropy 0.0098. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-2.417 1:-1.714 2:-1.374 3:-1.182 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -10.75, idle_move -28.31, idle_shoot +0.00, idle_ability -1.70, active_move +0.38, active_shoot +0.00, active_ability -11.25, move_star +0.00, move_life -1.75, move_path -0.60, move_unseen +0.00, move_repair +0.00, shoot_kill +3.00, shoot_hit +0.00, shoot_break +0.51, shoot_ricochet +0.00, grass_move -0.23, move_invalid +0.00, total -50.71, idle windows 0.0, shots 60.0, wasted 55.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1006453092  ended tick 806

0/shield P2 5 (k1 s0 L1 d2) | 1/boost P1 9 (k3 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P3 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=11 suicides=7

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 5 | 1 | 0 | 1 | 2 | 0 | 72 | 65 | 0 | 3 | True | 0 | -61.79 |
| 1 | 1 net 1 boost | boost | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 47 | 40 | 0 | 0 | False | 0 | -34.86 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 46 | 44 | 0 | 0 | False | 0 | -41.20 |
| 3 | 3 net 3 cloak | cloak | P3 | 0 | 0 | 0 | 0 | 3 | 3 | 75 | 73 | 0 | 0 | False | 0 | -64.97 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -33.25 | +0.00 | -1.86 | +0.00 | +0.00 | -14.00 | +0.00 | -1.00 | -1.70 | +0.00 | +0.00 | +3.00 | +0.00 | +0.30 | +0.00 | -0.28 | +0.00 | -61.79 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -26.15 | +0.00 | -1.64 | +1.50 | +0.00 | -9.00 | +0.00 | -2.00 | +0.08 | +0.00 | +0.00 | +9.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -34.86 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -18.50 | +0.00 | -1.65 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.24 | +0.00 | +0.00 | +0.00 | +0.00 | +0.85 | +0.00 | -0.66 | +0.00 | -41.20 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -14.00 | -35.35 | +0.00 | -1.65 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -0.52 | +0.00 | +0.00 | +0.00 | +0.00 | +0.55 | +0.00 | +0.00 | +0.00 | -64.97 |

Highlights:
- t141 died bot 2 (seat 2) lives left 2 (own_bomb)
- t185 died bot 0 (seat 0) lives left 2
- t185 kill bot 1 (seat 1) → bot 0 (seat 0)
- t291 died bot 3 (seat 3) lives left 2 (own_bomb)
- t327 died bot 1 (seat 1) lives left 2
- t327 kill bot 0 (seat 0) → bot 1 (seat 1)
- t358 died bot 2 (seat 2) lives left 1 (own_bomb)
- t408 died bot 1 (seat 1) lives left 1 (own_bomb)
- t476 died bot 0 (seat 0) lives left 1
- t476 kill bot 1 (seat 1) → bot 0 (seat 0)
- t499 died bot 3 (seat 3) lives left 1 (own_bomb)
- t507 died bot 2 (seat 2) lives left 0
- t507 kill bot 1 (seat 1) → bot 2 (seat 2)
- t592 died bot 1 (seat 1) lives left 0 (own_bomb)
- t806 died bot 3 (seat 3) lives left 0 (own_bomb)
