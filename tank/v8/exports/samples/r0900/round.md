# Round 900 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.680e-03. entropy 0.0094. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.209 1:-1.272 2:-1.340 3:-1.490 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -8.00, idle_move -20.56, idle_shoot +0.00, idle_ability -1.72, active_move +0.00, active_shoot +0.00, active_ability -9.00, move_star +0.00, move_life -1.50, move_path -0.37, move_unseen +0.00, move_repair +0.38, shoot_kill +0.75, shoot_hit +0.00, shoot_break +0.26, shoot_ricochet +0.00, grass_move -0.21, move_invalid +0.00, total -39.97, idle windows 0.0, shots 36.0, wasted 33.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 855992780  ended tick 592

0/shield P3 0 (k0 s0 L0 d3) | 1/boost P2 0 (k0 s0 L0 d3) | 2/pierce P1 9 (k1 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=1 deaths=9 suicides=8

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 0 | 0 | 0 | 0 | 3 | 3 | 44 | 43 | 0 | 0 | False | 0 | -42.43 |
| 1 | 1 net 1 boost | boost | P2 | 0 | 0 | 0 | 0 | 3 | 2 | 16 | 14 | 0 | 0 | False | 0 | -22.46 |
| 2 | 2 net 2 pierce | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 46 | 40 | 0 | 1 | True | 0 | -49.46 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 38 | 38 | 0 | 0 | False | 0 | -45.51 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -21.90 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | +0.24 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -42.43 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -8.60 | +0.00 | -1.46 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.70 | +0.00 | +0.00 | +0.00 | +0.00 | +0.30 | +0.00 | +0.00 | +0.00 | -22.46 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -28.90 | +0.00 | -1.44 | +0.00 | +0.00 | -12.00 | +0.00 | +0.00 | -0.04 | +0.00 | +0.00 | +3.00 | +0.00 | +0.20 | +0.00 | -0.28 | +0.00 | -49.46 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -22.85 | +0.00 | -3.15 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.96 | +0.00 | +1.50 | +0.00 | +0.00 | +0.50 | +0.00 | -0.55 | +0.00 | -45.51 |

Highlights:
- t82 died bot 3 (seat 3) lives left 2 (own_bomb)
- t104 died bot 1 (seat 1) lives left 2 (own_bomb)
- t196 died bot 1 (seat 1) lives left 1
- t196 kill bot 2 (seat 2) → bot 1 (seat 1)
- t202 died bot 0 (seat 0) lives left 2 (own_bomb)
- t235 died bot 3 (seat 3) lives left 1 (own_bomb)
- t268 died bot 1 (seat 1) lives left 0 (own_bomb)
- t353 died bot 0 (seat 0) lives left 1 (own_bomb)
- t503 died bot 0 (seat 0) lives left 0 (own_bomb)
- t592 died bot 3 (seat 3) lives left 0 (own_bomb)
