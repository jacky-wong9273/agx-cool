# Round 46000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.270 1:-1.279 2:-0.010 3:-0.987 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.25, idle_move -13.66, idle_shoot +0.00, idle_ability -0.93, active_move +1.12, active_shoot +0.00, active_ability -5.25, move_star +0.00, move_life -1.75, move_path -1.40, move_unseen +0.00, move_repair +0.00, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.50, shoot_ricochet +0.00, grass_move -0.73, move_invalid +0.00, total -20.60, idle windows 0.0, shots 37.0, wasted 28.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 730491889  ended tick 489

0/shield P1 14 (k4 s0 L1 d2) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P3 6 (k2 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=9 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 14 | 4 | 0 | 1 | 2 | 1 | 45 | 28 | 0 | 1 | True | 0 | -14.62 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 1 | 49 | 41 | 0 | 0 | False | 0 | -30.15 |
| 2 | 2 net 2 pierce | pierce | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 37 | 26 | 0 | 0 | False | 0 | -21.51 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 17 | 17 | 0 | 0 | False | 0 | -16.11 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -17.10 | +0.00 | -1.03 | +3.00 | +0.00 | -2.00 | +0.00 | -1.00 | -1.74 | +0.00 | +0.00 | +12.00 | +0.00 | +0.35 | +0.00 | -1.10 | +0.00 | -14.62 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -16.45 | +0.00 | -1.23 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -2.38 | +0.00 | +0.00 | +9.00 | +0.00 | +0.80 | +0.00 | -0.88 | +0.00 | -30.15 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -14.40 | +0.00 | -1.24 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -1.20 | +0.00 | +0.00 | +6.00 | +0.00 | +0.50 | +0.00 | -0.67 | +0.00 | -21.51 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -6.70 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.28 | +0.00 | +0.00 | +0.00 | +0.00 | +0.35 | +0.00 | -0.28 | +0.00 | -16.11 |

Highlights:
- t90 died bot 3 (seat 3) lives left 2
- t90 kill bot 0 (seat 0) → bot 3 (seat 3)
- t114 died bot 0 (seat 0) lives left 2
- t114 kill bot 2 (seat 2) → bot 0 (seat 0)
- t151 died bot 1 (seat 1) lives left 2 (own_bomb)
- t151 died bot 2 (seat 2) lives left 2
- t151 kill bot 1 (seat 1) → bot 2 (seat 2)
- t151 died bot 3 (seat 3) lives left 1
- t151 kill bot 1 (seat 1) → bot 3 (seat 3)
- t222 died bot 3 (seat 3) lives left 0
- t222 kill bot 2 (seat 2) → bot 3 (seat 3)
- t285 died bot 2 (seat 2) lives left 1
- t285 kill bot 1 (seat 1) → bot 2 (seat 2)
- t293 died bot 1 (seat 1) lives left 1
- t293 kill bot 0 (seat 0) → bot 1 (seat 1)
- t297 died bot 0 (seat 0) lives left 1 (own_bomb)
- t410 died bot 2 (seat 2) lives left 0
- t410 kill bot 0 (seat 0) → bot 2 (seat 2)
- t489 died bot 1 (seat 1) lives left 0
- t489 kill bot 0 (seat 0) → bot 1 (seat 1)
