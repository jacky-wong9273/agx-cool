# Round 26000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.598 1:-0.993 2:-2.497 3:13605879.000 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.25, idle_move -31.47, idle_shoot +0.00, idle_ability -3.23, active_move +0.00, active_shoot +0.00, active_ability -16.50, move_star +0.00, move_life -1.56, move_path -1.75, move_unseen +0.00, move_repair -0.25, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.53, shoot_ricochet +0.00, grass_move -141787.15, move_invalid +0.00, total -141849.64, idle windows 0.0, shots 74.5, wasted 62.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 39656787  ended tick 1157

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P1 9 (k3 s0 L0 d3) | 2/pierce P4 6 (k2 s0 L0 d3) | 3/cloak P2 7 (k1 s0 L2 d1)

m1 tally  kills=8 deaths=10 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 73 | 60 | 0 | 0 | False | 0 | -66.18 |
| 1 | 1 net 1 boost | boost | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 37 | 32 | 0 | 0 | False | 0 | -27.44 |
| 2 | 2 net 2 pierce | pierce | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 88 | 70 | 0 | 0 | False | 0 | -91.71 |
| 3 | 3 net 3 cloak | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 100 | 87 | 0 | 1 | True | 0 | -567213.22 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -36.15 | +0.00 | -4.60 | +0.00 | +0.00 | -16.00 | +0.00 | -2.00 | -2.14 | +0.00 | -1.00 | +6.00 | +0.00 | +0.90 | +0.00 | -0.18 | +0.00 | -66.18 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -15.60 | +0.00 | -2.95 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.14 | +0.00 | +0.00 | +9.00 | +0.00 | +0.25 | +0.00 | +0.00 | +0.00 | -27.44 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -49.15 | +0.00 | -3.31 | +0.00 | +0.00 | -22.00 | +0.00 | -2.00 | -2.50 | +0.00 | +0.00 | +6.00 | +0.00 | +0.25 | +0.00 | +0.00 | +0.00 | -91.71 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -25.00 | +0.00 | -2.05 | +0.00 | +0.00 | -18.00 | +0.00 | -0.25 | -1.22 | +0.00 | +0.00 | +3.00 | +0.00 | +0.70 | +0.00 | -567148.40 | +0.00 | -567213.22 |

Highlights:
- t129 died bot 1 (seat 1) lives left 2 (own_bomb)
- t129 died bot 3 (seat 3) lives left 2
- t129 kill bot 1 (seat 1) → bot 3 (seat 3)
- t197 died bot 0 (seat 0) lives left 2
- t197 kill bot 1 (seat 1) → bot 0 (seat 0)
- t325 died bot 1 (seat 1) lives left 1 (own_bomb)
- t424 died bot 1 (seat 1) lives left 0
- t424 kill bot 0 (seat 0) → bot 1 (seat 1)
- t431 died bot 2 (seat 2) lives left 2
- t431 kill bot 1 (seat 1) → bot 2 (seat 2)
- t532 died bot 0 (seat 0) lives left 1
- t532 kill bot 2 (seat 2) → bot 0 (seat 0)
- t676 died bot 2 (seat 2) lives left 1
- t676 kill bot 0 (seat 0) → bot 2 (seat 2)
- t893 died bot 0 (seat 0) lives left 0
- t893 kill bot 2 (seat 2) → bot 0 (seat 0)
- t1157 died bot 2 (seat 2) lives left 0
- t1157 kill bot 3 (seat 3) → bot 2 (seat 2)
