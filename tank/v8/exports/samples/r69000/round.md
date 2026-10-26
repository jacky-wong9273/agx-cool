# Round 69000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.283 1:0.024 2:-1.294 3:-1.141 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -8.25, idle_move -21.94, idle_shoot +0.00, idle_ability -1.87, active_move +0.75, active_shoot +0.00, active_ability -8.00, move_star +0.50, move_life -1.75, move_path -1.19, move_unseen +0.00, move_repair -0.25, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.39, shoot_ricochet +0.00, grass_move -0.15, move_invalid +0.00, total -38.01, idle windows 0.0, shots 50.2, wasted 45.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 848757948  ended tick 841

0/shield P1 9 (k3 s0 L0 d3) | 1/boost P3 3 (k1 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P2 7 (k1 s1 L1 d2)

m1 tally  kills=5 deaths=11 suicides=6

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 73 | 65 | 0 | 0 | False | 0 | -53.20 |
| 1 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 24 | 18 | 0 | 0 | False | 0 | -15.40 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 28 | 27 | 0 | 0 | False | 0 | -25.20 |
| 3 | 3 net 3 cloak | cloak | P2 | 7 | 1 | 1 | 1 | 2 | 2 | 76 | 73 | 0 | 2 | True | 0 | -58.24 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -12.00 | -34.05 | +0.00 | -2.69 | +1.50 | +0.00 | -11.00 | +0.00 | -2.00 | -1.70 | +0.00 | -0.50 | +9.00 | +0.00 | +0.40 | +0.00 | -0.16 | +0.00 | -53.20 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -9.15 | +0.00 | -1.27 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -0.78 | +0.00 | +0.00 | +3.00 | +0.00 | +0.30 | +0.00 | +0.00 | +0.00 | -15.40 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -11.05 | +0.00 | -1.47 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.56 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | -0.16 | +0.00 | -25.20 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -33.50 | +0.00 | -2.07 | +0.00 | +0.00 | -12.00 | +2.00 | -1.00 | -1.70 | +0.00 | -0.50 | +3.00 | +0.00 | +0.80 | +0.00 | -0.27 | +0.00 | -58.24 |

Highlights:
- t114 died bot 1 (seat 1) lives left 2 (own_bomb)
- t141 died bot 2 (seat 2) lives left 2 (own_bomb)
- t165 died bot 0 (seat 0) lives left 2 (own_bomb)
- t165 died bot 1 (seat 1) lives left 1
- t165 kill bot 0 (seat 0) → bot 1 (seat 1)
- t216 died bot 3 (seat 3) lives left 2 (own_bomb)
- t229 died bot 2 (seat 2) lives left 1
- t229 kill bot 1 (seat 1) → bot 2 (seat 2)
- t271 died bot 1 (seat 1) lives left 0
- t271 kill bot 0 (seat 0) → bot 1 (seat 1)
- t317 star bot 3 (seat 3)
- t319 died bot 0 (seat 0) lives left 1 (own_bomb)
- t319 died bot 2 (seat 2) lives left 0
- t319 kill bot 0 (seat 0) → bot 2 (seat 2)
- t431 died bot 3 (seat 3) lives left 1 (own_bomb)
- t841 died bot 0 (seat 0) lives left 0
- t841 kill bot 3 (seat 3) → bot 0 (seat 0)
