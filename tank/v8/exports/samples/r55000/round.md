# Round 55000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.352 1:-1.077 2:-1.487 3:-1.805 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.25, idle_move -33.80, idle_shoot +0.00, idle_ability -2.91, active_move +0.00, active_shoot +0.00, active_ability -14.50, move_star +0.00, move_life -1.31, move_path -1.47, move_unseen +0.00, move_repair -0.25, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.49, shoot_ricochet +0.00, grass_move -0.51, move_invalid +0.00, total -64.76, idle windows 0.0, shots 63.5, wasted 58.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 574416560  ended tick 1200

0/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 5 (k1 s0 L1 d2) | 2/pierce P1 6 (k2 s0 L0 d3) | 3/cloak P2 6 (k2 s0 L0 d3)

m1 tally  kills=5 deaths=9 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 102 | 100 | 0 | 2 | True | 0 | -104.70 |
| 1 | 1 net 1 boost | boost | P3 | 5 | 1 | 0 | 1 | 2 | 2 | 99 | 92 | 0 | 2 | True | 0 | -97.89 |
| 2 | 2 net 2 pierce | pierce | P1 | 6 | 2 | 0 | 0 | 3 | 0 | 36 | 32 | 0 | 0 | False | 0 | -30.65 |
| 3 | 3 net 3 cloak | cloak | P2 | 6 | 2 | 0 | 0 | 3 | 1 | 17 | 11 | 0 | 0 | False | 0 | -25.83 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -53.55 | +0.00 | -4.80 | +0.00 | +0.00 | -20.00 | +0.00 | -0.25 | -2.10 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -104.70 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -49.30 | +0.00 | -4.33 | +0.00 | +0.00 | -22.00 | +0.00 | -1.00 | -1.86 | +0.00 | -1.00 | +3.00 | +0.00 | +1.10 | +0.00 | -1.49 | +0.00 | -97.89 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -16.20 | +0.00 | -1.45 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.04 | +0.00 | +0.00 | +6.00 | +0.00 | +0.60 | +0.00 | -0.55 | +0.00 | -30.65 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -16.15 | +0.00 | -1.05 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.88 | +0.00 | +0.00 | +6.00 | +0.00 | +0.25 | +0.00 | +0.00 | +0.00 | -25.83 |

Highlights:
- t146 died bot 2 (seat 2) lives left 2
- t146 kill bot 3 (seat 3) → bot 2 (seat 2)
- t204 died bot 1 (seat 1) lives left 2 (own_bomb)
- t218 died bot 3 (seat 3) lives left 2 (own_bomb)
- t289 died bot 2 (seat 2) lives left 1
- t289 kill bot 3 (seat 3) → bot 2 (seat 2)
- t299 died bot 3 (seat 3) lives left 1
- t299 kill bot 2 (seat 2) → bot 3 (seat 3)
- t355 died bot 1 (seat 1) lives left 1 (own_bomb)
- t419 died bot 3 (seat 3) lives left 0
- t419 kill bot 2 (seat 2) → bot 3 (seat 3)
- t452 died bot 2 (seat 2) lives left 0
- t452 kill bot 1 (seat 1) → bot 2 (seat 2)
- t1057 died bot 0 (seat 0) lives left 2 (own_bomb)
