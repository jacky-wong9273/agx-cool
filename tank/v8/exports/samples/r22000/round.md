# Round 22000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.194 1:-0.939 2:-1.882 3:-0.858 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.50, idle_move -36.11, idle_shoot +0.00, idle_ability -2.53, active_move +0.75, active_shoot +0.00, active_ability -14.00, move_star +0.00, move_life -1.50, move_path -1.51, move_unseen +0.00, move_repair -0.12, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.38, shoot_ricochet -0.75, grass_move -0.71, move_invalid +0.00, total -63.86, idle windows 0.0, shots 67.2, wasted 59.5, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 885722012  ended tick 1200

0/shield P1 20 (k6 s0 L1 d2) | 1/boost P2 6 (k2 s0 L0 d3) | 2/pierce P3 3 (k1 s0 L0 d3) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 20 | 6 | 0 | 1 | 2 | 0 | 98 | 85 | 0 | 3 | True | 0 | -74.12 |
| 1 | 1 net 1 boost | boost | P2 | 6 | 2 | 0 | 0 | 3 | 0 | 34 | 24 | 0 | 0 | False | 0 | -34.29 |
| 2 | 2 net 2 pierce | pierce | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 32 | 26 | 0 | 0 | False | 0 | -46.63 |
| 3 | 3 net 3 cloak | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 105 | 103 | 1 | 3 | True | 0 | -100.40 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -49.60 | +0.00 | -3.30 | +1.50 | +0.00 | -17.00 | +0.00 | -1.00 | -3.46 | +0.00 | +0.00 | +18.00 | +0.00 | +0.60 | +0.00 | -0.86 | +0.00 | -74.12 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -18.90 | +0.00 | -2.28 | +1.50 | +0.00 | -9.00 | +0.00 | -2.00 | -1.40 | +0.00 | +0.00 | +6.00 | +0.00 | +0.00 | +0.00 | -0.22 | +0.00 | -34.29 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -21.65 | +0.00 | -2.08 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.28 | +0.00 | -0.50 | +3.00 | +0.00 | +0.20 | +0.00 | -1.33 | +0.00 | -46.63 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -54.30 | +0.00 | -2.47 | +0.00 | +0.00 | -18.00 | +0.00 | -1.00 | +0.12 | +0.00 | +0.00 | +0.00 | +0.00 | +0.70 | -3.00 | -0.45 | +0.00 | -100.40 |

Highlights:
- t141 died bot 0 (seat 0) lives left 2
- t141 kill bot 2 (seat 2) → bot 0 (seat 0)
- t145 died bot 2 (seat 2) lives left 2
- t145 kill bot 0 (seat 0) → bot 2 (seat 2)
- t145 died bot 3 (seat 3) lives left 2
- t145 kill bot 0 (seat 0) → bot 3 (seat 3)
- t263 died bot 1 (seat 1) lives left 2
- t263 kill bot 0 (seat 0) → bot 1 (seat 1)
- t312 died bot 0 (seat 0) lives left 1
- t312 kill bot 1 (seat 1) → bot 0 (seat 0)
- t321 died bot 1 (seat 1) lives left 1
- t321 kill bot 0 (seat 0) → bot 1 (seat 1)
- t353 died bot 2 (seat 2) lives left 1
- t353 kill bot 1 (seat 1) → bot 2 (seat 2)
- t516 died bot 1 (seat 1) lives left 0
- t516 kill bot 0 (seat 0) → bot 1 (seat 1)
- t600 died bot 2 (seat 2) lives left 0
- t600 kill bot 0 (seat 0) → bot 2 (seat 2)
- t1048 died bot 3 (seat 3) lives left 1 (own_shell)
