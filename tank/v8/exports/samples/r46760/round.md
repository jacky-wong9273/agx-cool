# Round 46760 / 50000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.600e-04. entropy 0.0076. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 2 8 7 / 9 10 4 6 / 3 5 11 1

PPO: 0:0.094 1:-0.015 2:0.520 3:-0.047 4:-0.053 5:0.052 6:-0.086 7:-0.138 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +1.08, wave_move -5.04, idle_move -2192998.11, idle_shoot -2192998.11, idle_ability -2192998.11, active_move +6.12, active_shoot +6.12, active_ability +6.12, move_star +6.33, move_life -4.50, move_path +4.53, move_unseen +0.75, move_repair +0.38, shoot_kill +5.75, shoot_hit +7.00, shoot_break +0.49, shoot_ricochet -0.25, total -6578959.44, idle windows 0.0, shots 58.0, wasted 45.0, self hits 0.08.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 262696287  ended tick 1200

0/shield P4 0 (k0 s0 L0 d3) | 2/pierce P1 14 (k4 s1 L0 d3) | 8/pierce P2 6 (k0 s0 L3 d0) | 7/cloak P3 6 (k0 s1 L2 d1)

m1 tally  kills=4 deaths=7 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 51 | 46 | 0 | 0 | False | 0 | -10.73 |
| 1 | 2 net 2 pierce | pierce | P1 | 14 | 4 | 1 | 0 | 3 | 3 | 84 | 71 | 0 | 0 | False | 0 | 27.89 |
| 2 | 8 edge-cleaner | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | True | 0 | -78947774.47 |
| 3 | 7 net 7 cloak | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 103 | 100 | 0 | 3 | True | 0 | -4.27 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.15 | -5.50 | -1.13 | -1.13 | -1.13 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +3.56 | +0.00 | +0.00 | +0.00 | +0.00 | +0.45 | +0.00 | -10.73 |
| 1 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +3.30 | -5.50 | -1.84 | -1.84 | -1.84 | +3.50 | +3.50 | +3.50 | +2.00 | -6.00 | +4.32 | +1.00 | +0.00 | +12.00 | +11.00 | +0.80 | +0.00 | +27.89 |
| 2 | 8 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.75 | -12.00 | -26315922.32 | -26315922.32 | -26315922.32 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +3.74 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -78947774.47 |
| 3 | 7 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.60 | -8.00 | -1.95 | -1.95 | -1.95 | +0.00 | +0.00 | +0.00 | +2.00 | -2.00 | +5.07 | +1.00 | -0.50 | +0.00 | +3.00 | +0.40 | +0.00 | -4.27 |

Highlights:
- t192 died bot 0 (seat 0) lives left 2
- t192 kill bot 2 (seat 1) → bot 0 (seat 0)
- t289 star bot 2 (seat 1)
- t340 died bot 0 (seat 0) lives left 1
- t340 kill bot 2 (seat 1) → bot 0 (seat 0)
- t392 died bot 2 (seat 1) lives left 2 (own_bomb)
- t560 died bot 0 (seat 0) lives left 0
- t560 kill bot 2 (seat 1) → bot 0 (seat 0)
- t609 died bot 7 (seat 3) lives left 2
- t609 kill bot 2 (seat 1) → bot 7 (seat 3)
- t732 died bot 2 (seat 1) lives left 1 (own_bomb)
- t756 star bot 7 (seat 3)
- t957 died bot 2 (seat 1) lives left 0 (own_bomb)

## Match 2  seed 894356021  ended tick 913

9/boost P2 18 (k6 s0 L0 d3) | 10/shield P1 41 (k3 s14 L2 d1) | 4/shield P4 0 (k0 s0 L0 d3) | 6/pierce P3 0 (k0 s0 L0 d3)

m2 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 kill-focus | boost | P2 | 18 | 6 | 0 | 0 | 3 | 0 | 56 | 12 | 0 | 0 | False | 0 | 39.41 |
| 1 | 10 v5 | shield | P1 | 41 | 3 | 14 | 2 | 1 | 0 | 65 | 24 | 0 | 3 | True | 0 | 52.74 |
| 2 | 4 net 4 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 68 | 66 | 0 | 0 | False | 0 | -12.97 |
| 3 | 6 net 6 pierce | pierce | P3 | 0 | 0 | 0 | 0 | 3 | 0 | 26 | 22 | 0 | 0 | False | 0 | -0.31 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.00 | -3.50 | -10.73 | -10.73 | -10.73 | +11.50 | +11.50 | +11.50 | +0.00 | -6.00 | +5.50 | +1.00 | +0.00 | +18.00 | +21.00 | +0.10 | +0.00 | +39.41 |
| 1 | 10 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +2.57 | -1.00 | -21.78 | -21.78 | -21.78 | +19.00 | +19.00 | +19.00 | +28.00 | -2.00 | +4.84 | +1.00 | +2.50 | +9.00 | +16.00 | +0.15 | +0.00 | +52.74 |
| 2 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.03 | -8.00 | -1.54 | -1.54 | -1.54 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +4.37 | +0.00 | +0.00 | +0.00 | +0.00 | +1.25 | +0.00 | -12.97 |
| 3 | 6 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -1.50 | -0.41 | -0.41 | -0.41 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +2.07 | +1.00 | +3.00 | +0.00 | +2.00 | +0.35 | +0.00 | -0.31 |

Highlights:
- t45 died bot 6 (seat 3) lives left 2
- t45 kill bot 9 (seat 0) → bot 6 (seat 3)
- t68 star bot 10 (seat 1)
- t89 died bot 9 (seat 0) lives left 2
- t89 kill bot 10 (seat 1) → bot 9 (seat 0)
- t108 star bot 10 (seat 1)
- t154 died bot 6 (seat 3) lives left 1
- t154 kill bot 9 (seat 0) → bot 6 (seat 3)
- t158 star bot 10 (seat 1)
- t208 star bot 10 (seat 1)
- t257 star bot 10 (seat 1)
- t277 died bot 4 (seat 2) lives left 2
- t277 kill bot 9 (seat 0) → bot 4 (seat 2)
- t300 died bot 6 (seat 3) lives left 0
- t300 kill bot 9 (seat 0) → bot 6 (seat 3)
- t302 star bot 10 (seat 1)
- t366 star bot 10 (seat 1)
- t477 died bot 9 (seat 0) lives left 1
- t477 kill bot 10 (seat 1) → bot 9 (seat 0)
- t495 star bot 10 (seat 1)
- t543 died bot 4 (seat 2) lives left 1 (own_bomb)
- t766 died bot 4 (seat 2) lives left 0
- t766 kill bot 9 (seat 0) → bot 4 (seat 2)
- t767 died bot 10 (seat 1) lives left 2
- t767 kill bot 9 (seat 0) → bot 10 (seat 1)
- t913 died bot 9 (seat 0) lives left 0
- t913 kill bot 10 (seat 1) → bot 9 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 291027182  ended tick 1165

3/cloak P4 3 (k1 s0 L0 d3) | 5/boost P2 13 (k3 s2 L0 d3) | 11/shield P1 54 (k4 s19 L2 d1) | 1/boost P3 8 (k2 s1 L0 d3)

m3 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 101 | 95 | 0 | 0 | False | 0 | -7.27 |
| 1 | 5 net 5 boost | boost | P2 | 13 | 3 | 2 | 0 | 3 | 0 | 51 | 40 | 0 | 0 | False | 0 | 50.52 |
| 2 | 11 v6 | shield | P1 | 54 | 4 | 19 | 2 | 1 | 0 | 45 | 25 | 1 | 1 | True | 0 | 108.21 |
| 3 | 1 net 1 boost | boost | P3 | 8 | 2 | 1 | 0 | 3 | 0 | 46 | 39 | 0 | 0 | False | 0 | 18.04 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.33 | -10.50 | -1.53 | -1.53 | -1.53 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +7.05 | +1.00 | +0.00 | +3.00 | +2.00 | +0.45 | +0.00 | -7.27 |
| 1 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.80 | -2.00 | -1.33 | -1.33 | -1.33 | +11.00 | +11.00 | +11.00 | +4.00 | -6.00 | +4.02 | +1.00 | +0.00 | +9.00 | +10.00 | +0.70 | +0.00 | +50.52 |
| 2 | 11 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +3.25 | -0.50 | -11.81 | -11.81 | -11.81 | +25.00 | +25.00 | +25.00 | +38.00 | -2.00 | +5.65 | +1.00 | +0.00 | +12.00 | +14.00 | +0.25 | -3.00 | +108.21 |
| 3 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.23 | -2.50 | -0.92 | -0.92 | -0.92 | +3.50 | +3.50 | +3.50 | +2.00 | -6.00 | +4.13 | +1.00 | -0.50 | +6.00 | +5.00 | +0.95 | +0.00 | +18.04 |

Highlights:
- t53 died bot 5 (seat 1) lives left 2
- t53 kill bot 3 (seat 0) → bot 5 (seat 1)
- t65 star bot 11 (seat 2)
- t116 star bot 11 (seat 2)
- t186 star bot 11 (seat 2)
- t195 died bot 1 (seat 3) lives left 2
- t195 kill bot 11 (seat 2) → bot 1 (seat 3)
- t226 died bot 3 (seat 0) lives left 2
- t226 kill bot 5 (seat 1) → bot 3 (seat 0)
- t227 star bot 11 (seat 2)
- t256 died bot 5 (seat 1) lives left 1
- t256 kill bot 1 (seat 3) → bot 5 (seat 1)
- t290 star bot 1 (seat 3)
- t313 star bot 11 (seat 2)
- t321 died bot 11 (seat 2) lives left 2
- t321 kill bot 1 (seat 3) → bot 11 (seat 2)
- t368 star bot 5 (seat 1)
- t382 died bot 1 (seat 3) lives left 1
- t382 kill bot 5 (seat 1) → bot 1 (seat 3)
- t415 star bot 11 (seat 2)
- t510 died bot 1 (seat 3) lives left 0
- t510 kill bot 5 (seat 1) → bot 1 (seat 3)
- t549 died bot 5 (seat 1) lives left 0
- t549 kill bot 11 (seat 2) → bot 5 (seat 1)
- t768 died bot 3 (seat 0) lives left 1
- t768 kill bot 11 (seat 2) → bot 3 (seat 0)
- t1165 died bot 3 (seat 0) lives left 0
- t1165 kill bot 11 (seat 2) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
