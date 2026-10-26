# Round 80000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 0 3 4

PPO: 0:-1.143 1:skip 2:skip 3:-1.524 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -7.25, idle_move -26.79, idle_shoot +0.00, idle_ability -17.35, active_move +1.88, active_shoot +0.00, active_ability -10.25, move_star +11.50, move_life -1.31, move_path -1.31, move_unseen +0.00, move_repair +3.12, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.58, shoot_ricochet +0.00, grass_move -10.68, move_invalid +0.00, total -54.12, idle windows 0.0, shots 53.8, wasted 31.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 582105950  ended tick 1200

5/shield P2 22 (k2 s7 L1 d2) | 0/shield P3 0 (k0 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3) | 4/shield P1 45 (k3 s16 L2 d1)

m1 tally  kills=5 deaths=9 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P2 | 22 | 2 | 7 | 1 | 2 | 0 | 57 | 16 | 0 | 3 | True | 0 | -102.60 |
| 1 | 0 net 0 shield | shield | P3 | 0 | 0 | 0 | 0 | 3 | 1 | 44 | 38 | 0 | 0 | False | 0 | -33.92 |
| 2 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 47 | 44 | 0 | 0 | False | 0 | -35.64 |
| 3 | 4 v5 | shield | P1 | 45 | 3 | 16 | 2 | 1 | 0 | 67 | 28 | 0 | 1 | True | 0 | -44.31 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -33.75 | +0.00 | -36.89 | +4.50 | +0.00 | -11.00 | +14.00 | -1.00 | -1.30 | +0.00 | +3.50 | +6.00 | +0.00 | +0.30 | +0.00 | -33.95 | +0.00 | -102.60 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -14.00 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.56 | +0.00 | -0.50 | +0.00 | +0.00 | +0.60 | +0.00 | -1.64 | +0.00 | -33.92 |
| 2 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -16.65 | +0.00 | -1.45 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.80 | +0.00 | +0.00 | +0.00 | +0.00 | +0.80 | +0.00 | -0.54 | +0.00 | -35.64 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -42.75 | +0.00 | -30.23 | +3.00 | +0.00 | -14.00 | +32.00 | -0.25 | -2.58 | +0.00 | +9.50 | +9.00 | +0.00 | +0.60 | +0.00 | -6.61 | +0.00 | -44.31 |

Highlights:
- t58 star bot 4 (seat 3)
- t83 died bot 3 (seat 2) lives left 2 (own_bomb)
- t106 star bot 4 (seat 3)
- t152 died bot 0 (seat 1) lives left 2
- t152 kill bot 5 (seat 0) → bot 0 (seat 1)
- t176 star bot 5 (seat 0)
- t179 died bot 4 (seat 3) lives left 2
- t179 kill bot 5 (seat 0) → bot 4 (seat 3)
- t211 star bot 5 (seat 0)
- t238 died bot 3 (seat 2) lives left 1 (own_bomb)
- t279 star bot 4 (seat 3)
- t322 star bot 5 (seat 0)
- t334 died bot 0 (seat 1) lives left 1 (own_bomb)
- t370 star bot 5 (seat 0)
- t375 died bot 5 (seat 0) lives left 2
- t375 kill bot 4 (seat 3) → bot 5 (seat 0)
- t406 star bot 4 (seat 3)
- t455 died bot 0 (seat 1) lives left 0
- t455 kill bot 4 (seat 3) → bot 0 (seat 1)
- t465 died bot 3 (seat 2) lives left 0 (own_bomb)
- t757 died bot 5 (seat 0) lives left 1
- t757 kill bot 4 (seat 3) → bot 5 (seat 0)
- later star pickups omitted (kept the first 8)
