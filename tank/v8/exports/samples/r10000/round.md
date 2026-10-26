# Round 10000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 5.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.468 1:-1.190 2:-1.256 3:-1.612 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -15.50, idle_move -39.84, idle_shoot +0.00, idle_ability -4.71, active_move +0.75, active_shoot +0.00, active_ability -16.50, move_star +0.00, move_life -1.75, move_path -1.80, move_unseen +0.00, move_repair -0.12, shoot_kill +8.25, shoot_hit +0.00, shoot_break +0.45, shoot_ricochet +0.00, grass_move -0.48, move_invalid +0.00, total -71.25, idle windows 0.0, shots 72.5, wasted 63.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1021749861  ended tick 1134

0/shield P1 12 (k4 s0 L0 d3) | 1/boost P2 12 (k4 s0 L0 d3) | 2/pierce P3 8 (k2 s0 L1 d2) | 3/cloak P4 3 (k1 s0 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 12 | 4 | 0 | 0 | 3 | 0 | 59 | 50 | 0 | 0 | False | 0 | -80.48 |
| 1 | 1 net 1 boost | boost | P2 | 12 | 4 | 0 | 0 | 3 | 0 | 66 | 54 | 0 | 0 | False | 0 | -58.19 |
| 2 | 2 net 2 pierce | pierce | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 100 | 92 | 0 | 1 | True | 0 | -92.84 |
| 3 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 65 | 59 | 0 | 0 | False | 0 | -53.51 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -17.00 | -47.10 | +0.00 | -4.58 | +0.00 | +0.00 | -20.00 | +0.00 | -2.00 | -1.82 | +0.00 | +0.00 | +12.00 | +0.00 | +0.25 | +0.00 | -0.23 | +0.00 | -80.48 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -36.15 | +0.00 | -7.40 | +3.00 | +0.00 | -12.00 | +0.00 | -2.00 | -2.84 | +0.00 | +0.00 | +12.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -58.19 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -49.30 | +0.00 | -4.15 | +0.00 | +0.00 | -22.00 | +0.00 | -1.00 | -1.68 | +0.00 | +0.00 | +6.00 | +0.00 | +0.45 | +0.00 | -0.16 | +0.00 | -92.84 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -26.80 | +0.00 | -2.72 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -0.86 | +0.00 | -0.50 | +3.00 | +0.00 | +0.90 | +0.00 | -1.52 | +0.00 | -53.51 |

Highlights:
- t285 died bot 3 (seat 3) lives left 2
- t285 kill bot 1 (seat 1) → bot 3 (seat 3)
- t447 died bot 1 (seat 1) lives left 2
- t447 kill bot 0 (seat 0) → bot 1 (seat 1)
- t527 died bot 0 (seat 0) lives left 2
- t527 kill bot 3 (seat 3) → bot 0 (seat 0)
- t541 died bot 3 (seat 3) lives left 1
- t541 kill bot 1 (seat 1) → bot 3 (seat 3)
- t702 died bot 2 (seat 2) lives left 2
- t702 kill bot 1 (seat 1) → bot 2 (seat 2)
- t728 died bot 3 (seat 3) lives left 0
- t728 kill bot 1 (seat 1) → bot 3 (seat 3)
- t775 died bot 1 (seat 1) lives left 1
- t775 kill bot 0 (seat 0) → bot 1 (seat 1)
- t792 died bot 0 (seat 0) lives left 1
- t792 kill bot 2 (seat 2) → bot 0 (seat 0)
- t803 died bot 2 (seat 2) lives left 1
- t803 kill bot 0 (seat 0) → bot 2 (seat 2)
- t917 died bot 1 (seat 1) lives left 0
- t917 kill bot 0 (seat 0) → bot 1 (seat 1)
- t1134 died bot 0 (seat 0) lives left 0
- t1134 kill bot 2 (seat 2) → bot 0 (seat 0)
