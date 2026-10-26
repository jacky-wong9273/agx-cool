# Round 9000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.381e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.991 1:-1.171 2:-1.260 3:-0.922 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -10.50, idle_move -24.73, idle_shoot +0.00, idle_ability -2.65, active_move +1.12, active_shoot +0.00, active_ability -10.75, move_star +0.00, move_life -1.75, move_path -1.54, move_unseen +0.00, move_repair +0.00, shoot_kill +8.25, shoot_hit +0.00, shoot_break +0.34, shoot_ricochet +0.00, grass_move -1.68, move_invalid +0.00, total -43.89, idle windows 0.0, shots 58.5, wasted 45.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 951089058  ended tick 1002

0/shield P1 15 (k5 s0 L0 d3) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P3 8 (k2 s0 L1 d2) | 3/cloak P4 3 (k1 s0 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 15 | 5 | 0 | 0 | 3 | 0 | 45 | 27 | 0 | 0 | False | 0 | -19.48 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 87 | 70 | 0 | 0 | False | 0 | -63.26 |
| 2 | 2 net 2 pierce | pierce | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 88 | 75 | 0 | 3 | True | 0 | -77.22 |
| 3 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 14 | 8 | 0 | 0 | False | 0 | -15.57 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -17.85 | +0.00 | -1.44 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -1.08 | +0.00 | +0.00 | +15.00 | +0.00 | +0.10 | +0.00 | -1.71 | +0.00 | -19.48 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -15.00 | -33.05 | +0.00 | -5.23 | +3.00 | +0.00 | -14.00 | +0.00 | -2.00 | -2.96 | +0.00 | +0.00 | +9.00 | +0.00 | +0.55 | +0.00 | -3.58 | +0.00 | -63.26 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -18.00 | -40.10 | +0.00 | -3.74 | +0.00 | +0.00 | -18.00 | +0.00 | -1.00 | -1.60 | +0.00 | +0.00 | +6.00 | +0.00 | +0.65 | +0.00 | -1.43 | +0.00 | -77.22 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -7.90 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.52 | +0.00 | +0.00 | +3.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -15.57 |

Highlights:
- t55 died bot 0 (seat 0) lives left 2
- t55 kill bot 1 (seat 1) → bot 0 (seat 0)
- t68 died bot 3 (seat 3) lives left 2
- t68 kill bot 0 (seat 0) → bot 3 (seat 3)
- t130 died bot 1 (seat 1) lives left 2
- t130 kill bot 0 (seat 0) → bot 1 (seat 1)
- t161 died bot 3 (seat 3) lives left 1
- t161 kill bot 0 (seat 0) → bot 3 (seat 3)
- t216 died bot 0 (seat 0) lives left 1
- t216 kill bot 3 (seat 3) → bot 0 (seat 0)
- t232 died bot 3 (seat 3) lives left 0
- t232 kill bot 2 (seat 2) → bot 3 (seat 3)
- t243 died bot 2 (seat 2) lives left 2
- t243 kill bot 1 (seat 1) → bot 2 (seat 2)
- t284 died bot 1 (seat 1) lives left 1
- t284 kill bot 0 (seat 0) → bot 1 (seat 1)
- t426 died bot 2 (seat 2) lives left 1
- t426 kill bot 0 (seat 0) → bot 2 (seat 2)
- t529 died bot 0 (seat 0) lives left 0
- t529 kill bot 1 (seat 1) → bot 0 (seat 0)
- t1002 died bot 1 (seat 1) lives left 0
- t1002 kill bot 2 (seat 2) → bot 1 (seat 1)
