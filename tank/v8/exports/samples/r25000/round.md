# Round 25000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.382 1:-0.923 2:-2.103 3:-0.923 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -19.00, idle_move -47.34, idle_shoot +0.00, idle_ability -4.33, active_move +0.38, active_shoot +0.00, active_ability -18.25, move_star +0.00, move_life -1.06, move_path -2.02, move_unseen +0.00, move_repair +0.00, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.40, shoot_ricochet +0.00, grass_move -0.12, move_invalid +0.00, total -86.09, idle windows 0.0, shots 56.5, wasted 52.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 936533328  ended tick 1200

0/shield P1 22 (k6 s0 L2 d1) | 1/boost P3 3 (k1 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P2 6 (k0 s0 L3 d0)

m1 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 22 | 6 | 0 | 2 | 1 | 0 | 60 | 47 | 0 | 2 | True | 0 | -74.42 |
| 1 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 35 | 32 | 0 | 0 | False | 0 | -64.83 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 28 | 28 | 0 | 0 | False | 0 | -102.39 |
| 3 | 3 net 3 cloak | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 103 | 103 | 0 | 3 | True | 0 | -102.74 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -17.00 | -52.35 | +0.00 | -4.82 | +1.50 | +0.00 | -17.00 | +0.00 | -0.25 | -3.10 | +0.00 | +0.00 | +18.00 | +0.00 | +0.60 | +0.00 | +0.00 | +0.00 | -74.42 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -30.55 | +0.00 | -3.76 | +0.00 | +0.00 | -16.00 | +0.00 | -2.00 | -2.52 | +0.00 | +0.00 | +3.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -64.83 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -47.40 | +0.00 | -6.48 | +0.00 | +0.00 | -22.00 | +0.00 | -2.00 | -2.38 | +0.00 | +0.00 | +0.00 | +0.00 | +0.25 | +0.00 | -0.37 | +0.00 | -102.39 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -59.05 | +0.00 | -2.26 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -0.08 | +0.00 | +0.00 | +0.00 | +0.00 | +0.75 | +0.00 | -0.10 | +0.00 | -102.74 |

Highlights:
- t145 died bot 1 (seat 1) lives left 2
- t145 kill bot 0 (seat 0) → bot 1 (seat 1)
- t195 died bot 0 (seat 0) lives left 2
- t195 kill bot 1 (seat 1) → bot 0 (seat 0)
- t205 died bot 1 (seat 1) lives left 1
- t205 kill bot 0 (seat 0) → bot 1 (seat 1)
- t786 died bot 1 (seat 1) lives left 0
- t786 kill bot 0 (seat 0) → bot 1 (seat 1)
- t964 died bot 2 (seat 2) lives left 2
- t964 kill bot 0 (seat 0) → bot 2 (seat 2)
- t1053 died bot 2 (seat 2) lives left 1
- t1053 kill bot 0 (seat 0) → bot 2 (seat 2)
- t1141 died bot 2 (seat 2) lives left 0
- t1141 kill bot 0 (seat 0) → bot 2 (seat 2)
