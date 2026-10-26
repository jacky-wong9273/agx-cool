# Round 6000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.603e-03. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.543 1:-1.287 2:-1.984 3:-1.785 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -23.75, idle_move -52.11, idle_shoot +0.00, idle_ability -5.50, active_move +0.00, active_shoot +0.00, active_ability -21.00, move_star +0.00, move_life -0.06, move_path -2.82, move_unseen +0.00, move_repair +0.00, shoot_kill +0.00, shoot_hit +0.00, shoot_break +0.44, shoot_ricochet +0.00, grass_move -0.18, move_invalid +0.00, total -104.99, idle windows 0.0, shots 77.2, wasted 74.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 406634515  ended tick 1200

0/shield P1 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 2/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 11 | 9 | 0 | 3 | True | 0 | -107.26 |
| 1 | 1 net 1 boost | boost | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 101 | 98 | 0 | 1 | True | 0 | -107.44 |
| 2 | 2 net 2 pierce | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 103 | 99 | 0 | 3 | True | 0 | -104.20 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 94 | 92 | 0 | 3 | True | 0 | -101.04 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -53.90 | +0.00 | -6.94 | +0.00 | +0.00 | -20.00 | +0.00 | +0.00 | -2.42 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -107.26 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -49.05 | +0.00 | -7.57 | +0.00 | +0.00 | -24.00 | +0.00 | -0.25 | -4.02 | +0.00 | +0.00 | +0.00 | +0.00 | +0.45 | +0.00 | +0.00 | +0.00 | -107.44 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -53.50 | +0.00 | -2.46 | +0.00 | +0.00 | -22.00 | +0.00 | +0.00 | -2.34 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | +0.00 | -0.10 | +0.00 | -104.20 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -52.00 | +0.00 | -5.03 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -2.50 | +0.00 | +0.00 | +0.00 | +0.00 | +1.10 | +0.00 | -0.62 | +0.00 | -101.04 |

Highlights:
- t440 died bot 1 (seat 1) lives left 2 (own_bomb)
