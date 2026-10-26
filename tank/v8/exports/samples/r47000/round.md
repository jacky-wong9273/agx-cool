# Round 47000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.029 1:-1.228 2:-1.733 3:-1.439 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -3.00, idle_move -12.18, idle_shoot +0.00, idle_ability -0.93, active_move +0.75, active_shoot +0.00, active_ability -5.50, move_star +0.00, move_life -1.75, move_path -1.40, move_unseen +0.00, move_repair -0.25, shoot_kill +7.50, shoot_hit +0.00, shoot_break +0.42, shoot_ricochet +0.00, grass_move -0.67, move_invalid +0.00, total -17.00, idle windows 0.0, shots 32.5, wasted 25.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 726222051  ended tick 447

0/shield P1 20 (k6 s0 L1 d2) | 1/boost P4 0 (k0 s0 L0 d3) | 2/pierce P2 9 (k3 s0 L0 d3) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 20 | 6 | 0 | 1 | 2 | 0 | 42 | 27 | 0 | 1 | True | 0 | -2.80 |
| 1 | 1 net 1 boost | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 40 | 37 | 0 | 0 | False | 0 | -37.11 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 26 | 19 | 0 | 0 | False | 0 | -13.48 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 22 | 18 | 0 | 0 | False | 0 | -14.60 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -15.35 | +0.00 | -1.03 | +3.00 | +0.00 | -2.00 | +0.00 | -1.00 | -1.20 | +0.00 | +0.00 | +18.00 | +0.00 | +0.40 | +0.00 | -1.62 | +0.00 | -2.80 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -14.80 | +0.00 | -1.65 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -2.18 | +0.00 | -1.00 | +0.00 | +0.00 | +0.50 | +0.00 | -0.98 | +0.00 | -37.11 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -9.30 | +0.00 | -0.83 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -1.70 | +0.00 | +0.00 | +9.00 | +0.00 | +0.45 | +0.00 | -0.10 | +0.00 | -13.48 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -9.25 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.50 | +0.00 | +0.00 | +3.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -14.60 |

Highlights:
- t39 died bot 3 (seat 3) lives left 2
- t39 kill bot 0 (seat 0) → bot 3 (seat 3)
- t57 died bot 2 (seat 2) lives left 2
- t57 kill bot 0 (seat 0) → bot 2 (seat 2)
- t71 died bot 0 (seat 0) lives left 2
- t71 kill bot 2 (seat 2) → bot 0 (seat 0)
- t136 died bot 1 (seat 1) lives left 2
- t136 kill bot 0 (seat 0) → bot 1 (seat 1)
- t138 died bot 3 (seat 3) lives left 1
- t138 kill bot 2 (seat 2) → bot 3 (seat 3)
- t154 died bot 2 (seat 2) lives left 1
- t154 kill bot 0 (seat 0) → bot 2 (seat 2)
- t221 died bot 0 (seat 0) lives left 1
- t221 kill bot 3 (seat 3) → bot 0 (seat 0)
- t259 died bot 3 (seat 3) lives left 0 (own_bomb)
- t274 died bot 1 (seat 1) lives left 1
- t274 kill bot 2 (seat 2) → bot 1 (seat 1)
- t274 died bot 2 (seat 2) lives left 0
- t274 kill bot 0 (seat 0) → bot 2 (seat 2)
- t447 died bot 1 (seat 1) lives left 0
- t447 kill bot 0 (seat 0) → bot 1 (seat 1)
