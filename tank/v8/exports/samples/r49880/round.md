# Round 49880 / 50000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.013e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 1 11 4 / 7 0 2 10 / 6 9 8 3

PPO: 0:-0.062 1:-0.158 2:0.443 3:0.084 4:-0.015 5:0.029 6:0.086 7:0.156 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.92, wave_move -4.54, idle_move -79.39, idle_shoot -79.39, idle_ability -79.39, active_move +3.38, active_shoot +3.38, active_ability +3.38, move_star +5.33, move_life -4.50, move_path +4.17, move_unseen +0.92, move_repair +0.08, shoot_kill +5.75, shoot_hit +6.33, shoot_break +0.64, shoot_ricochet -0.75, total -213.69, idle windows 0.0, shots 50.5, wasted 40.1, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 258334812  ended tick 942

5/boost P2 11 (k3 s1 L0 d3) | 1/boost P3 2 (k0 s1 L0 d3) | 11/shield P1 46 (k4 s15 L2 d1) | 4/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=7 deaths=10 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P2 | 11 | 3 | 1 | 0 | 3 | 0 | 71 | 58 | 0 | 0 | False | 0 | 19.89 |
| 1 | 1 net 1 boost | boost | P3 | 2 | 0 | 1 | 0 | 3 | 1 | 58 | 52 | 0 | 0 | False | 0 | 7.40 |
| 2 | 11 v6 | shield | P1 | 46 | 4 | 15 | 2 | 1 | 0 | 62 | 32 | 1 | 3 | True | 0 | -11.70 |
| 3 | 4 net 4 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 83 | 72 | 0 | 0 | False | 0 | -7.57 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.43 | -4.50 | -1.85 | -1.85 | -1.85 | +3.00 | +3.00 | +3.00 | +2.00 | -6.00 | +5.60 | +1.00 | +3.00 | +9.00 | +5.00 | +0.90 | +0.00 | +19.89 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.33 | -4.50 | -1.54 | -1.54 | -1.54 | +3.00 | +3.00 | +3.00 | +2.00 | -6.00 | +4.78 | +1.00 | +0.00 | +0.00 | +4.00 | +1.40 | +0.00 | +7.40 |
| 2 | 11 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +2.60 | -0.50 | -37.89 | -37.89 | -37.89 | +13.00 | +13.00 | +13.00 | +30.00 | -2.00 | +5.08 | +1.00 | +0.50 | +12.00 | +17.00 | +0.30 | -3.00 | -11.70 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.23 | -8.50 | -1.53 | -1.53 | -1.53 | +0.50 | +0.50 | +0.50 | +0.00 | -6.00 | +5.85 | +1.00 | +0.00 | +0.00 | +2.00 | +0.95 | +0.00 | -7.57 |

Highlights:
- t54 star bot 11 (seat 2)
- t63 died bot 5 (seat 0) lives left 2
- t63 kill bot 11 (seat 2) → bot 5 (seat 0)
- t121 star bot 11 (seat 2)
- t160 star bot 11 (seat 2)
- t207 star bot 11 (seat 2)
- t265 died bot 1 (seat 1) lives left 2 (own_bomb)
- t269 star bot 11 (seat 2)
- t317 died bot 4 (seat 3) lives left 2
- t317 kill bot 11 (seat 2) → bot 4 (seat 3)
- t318 star bot 11 (seat 2)
- t374 star bot 11 (seat 2)
- t438 died bot 5 (seat 0) lives left 1
- t438 kill bot 11 (seat 2) → bot 5 (seat 0)
- t442 star bot 1 (seat 1)
- t570 died bot 1 (seat 1) lives left 1
- t570 kill bot 5 (seat 0) → bot 1 (seat 1)
- t570 died bot 11 (seat 2) lives left 2
- t570 kill bot 5 (seat 0) → bot 11 (seat 2)
- t658 died bot 4 (seat 3) lives left 1 (own_bomb)
- t684 died bot 1 (seat 1) lives left 0
- t684 kill bot 5 (seat 0) → bot 1 (seat 1)
- t783 died bot 5 (seat 0) lives left 0
- t783 kill bot 11 (seat 2) → bot 5 (seat 0)
- t942 died bot 4 (seat 3) lives left 0 (own_bomb)
- later star pickups omitted (kept the first 8)

## Match 2  seed 953401410  ended tick 667

7/cloak P4 2 (k0 s1 L0 d3) | 0/shield P2 5 (k1 s1 L0 d3) | 2/pierce P3 3 (k1 s0 L0 d3) | 10/shield P1 44 (k6 s10 L3 d0)

m2 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P4 | 2 | 0 | 1 | 0 | 3 | 0 | 60 | 51 | 0 | 0 | False | 0 | -1.28 |
| 1 | 0 net 0 shield | shield | P2 | 5 | 1 | 1 | 0 | 3 | 1 | 34 | 31 | 0 | 0 | False | 0 | 7.21 |
| 2 | 2 net 2 pierce | pierce | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 31 | 27 | 0 | 0 | False | 0 | 0.35 |
| 3 | 10 v5 | shield | P1 | 44 | 6 | 10 | 3 | 0 | 0 | 40 | 21 | 1 | 1 | True | 0 | 52.78 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | -4.00 | -1.03 | -1.03 | -1.03 | +0.00 | +0.00 | +0.00 | +2.00 | -6.00 | +4.35 | +1.00 | -0.50 | +0.00 | +4.00 | +0.90 | +0.00 | -1.28 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.40 | -1.50 | -0.20 | -0.20 | -0.20 | +0.50 | +0.50 | +0.50 | +2.00 | -6.00 | +2.67 | +1.00 | +0.00 | +3.00 | +4.00 | +0.75 | +0.00 | +7.21 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.30 | -2.50 | -0.20 | -0.20 | -0.20 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +2.41 | +1.00 | +0.00 | +3.00 | +2.00 | +0.75 | +0.00 | +0.35 |
| 3 | 10 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.85 | -0.50 | -11.37 | -11.37 | -11.37 | +10.50 | +10.50 | +10.50 | +20.00 | +0.00 | +2.78 | +1.00 | +0.00 | +18.00 | +15.00 | +0.25 | -3.00 | +52.78 |

Highlights:
- t54 star bot 10 (seat 3)
- t98 died bot 0 (seat 1) lives left 2
- t98 kill bot 2 (seat 2) → bot 0 (seat 1)
- t100 died bot 2 (seat 2) lives left 2
- t100 kill bot 10 (seat 3) → bot 2 (seat 2)
- t118 star bot 10 (seat 3)
- t162 star bot 10 (seat 3)
- t211 star bot 10 (seat 3)
- t223 died bot 2 (seat 2) lives left 1
- t223 kill bot 10 (seat 3) → bot 2 (seat 2)
- t233 died bot 7 (seat 0) lives left 2
- t233 kill bot 10 (seat 3) → bot 7 (seat 0)
- t235 died bot 0 (seat 1) lives left 1 (own_bomb)
- t255 star bot 10 (seat 3)
- t317 star bot 10 (seat 3)
- t327 died bot 2 (seat 2) lives left 0
- t327 kill bot 0 (seat 1) → bot 2 (seat 2)
- t355 star bot 0 (seat 1)
- t369 died bot 0 (seat 1) lives left 0
- t369 kill bot 10 (seat 3) → bot 0 (seat 1)
- t405 star bot 10 (seat 3)
- t486 died bot 7 (seat 0) lives left 1
- t486 kill bot 10 (seat 3) → bot 7 (seat 0)
- t667 died bot 7 (seat 0) lives left 0
- t667 kill bot 10 (seat 3) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 270744216  ended tick 1200

6/pierce P2 5 (k1 s1 L0 d3) | 9/boost P1 25 (k7 s0 L2 d1) | 8/pierce P3 4 (k0 s0 L2 d1) | 3/cloak P4 4 (k0 s2 L0 d3)

m3 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P2 | 5 | 1 | 1 | 0 | 3 | 0 | 57 | 53 | 0 | 0 | False | 0 | -0.72 |
| 1 | 9 kill-focus | boost | P1 | 25 | 7 | 0 | 2 | 1 | 0 | 34 | 11 | 0 | 3 | True | 0 | -1501.56 |
| 2 | 8 edge-cleaner | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 4 | 3 | 1 | 3 | True | 0 | -1122.52 |
| 3 | 3 net 3 cloak | cloak | P4 | 4 | 0 | 2 | 0 | 3 | 0 | 72 | 70 | 0 | 0 | False | 0 | -6.56 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.55 | -3.50 | -1.02 | -1.02 | -1.02 | +0.00 | +0.00 | +0.00 | +2.00 | -6.00 | +3.84 | +1.00 | -1.50 | +3.00 | +2.00 | +0.95 | +0.00 | -0.72 |
| 1 | 9 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +3.50 | -6.00 | -524.71 | -524.71 | -524.71 | +10.00 | +10.00 | +10.00 | +0.00 | -2.00 | +4.93 | +1.00 | +0.00 | +21.00 | +20.00 | +0.15 | +0.00 | -1501.56 |
| 2 | 8 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | -12.00 | -369.86 | -369.86 | -369.86 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | +3.81 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | -3.00 | -1122.52 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.55 | -6.50 | -1.44 | -1.44 | -1.44 | +0.00 | +0.00 | +0.00 | +4.00 | -6.00 | +3.90 | +1.00 | -0.50 | +0.00 | +1.00 | +0.30 | +0.00 | -6.56 |

Highlights:
- t58 died bot 6 (seat 0) lives left 2
- t58 kill bot 9 (seat 1) → bot 6 (seat 0)
- t86 star bot 3 (seat 3)
- t246 died bot 6 (seat 0) lives left 1
- t246 kill bot 9 (seat 1) → bot 6 (seat 0)
- t349 died bot 3 (seat 3) lives left 2
- t349 kill bot 9 (seat 1) → bot 3 (seat 3)
- t478 star bot 3 (seat 3)
- t521 died bot 3 (seat 3) lives left 1
- t521 kill bot 9 (seat 1) → bot 3 (seat 3)
- t574 died bot 9 (seat 1) lives left 2
- t574 kill bot 6 (seat 0) → bot 9 (seat 1)
- t600 star bot 6 (seat 0)
- t665 died bot 6 (seat 0) lives left 0
- t665 kill bot 9 (seat 1) → bot 6 (seat 0)
- t795 died bot 8 (seat 2) lives left 2
- t795 kill bot 9 (seat 1) → bot 8 (seat 2)
- t819 died bot 3 (seat 3) lives left 0
- t819 kill bot 9 (seat 1) → bot 3 (seat 3)
