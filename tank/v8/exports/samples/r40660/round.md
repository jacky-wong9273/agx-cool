# Round 40660 / 50000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.667e-04. entropy 0.0097. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 6 8 9 7 / 1 2 4 3 / 5 0 10 11

PPO: 0:-0.120 1:-0.084 2:0.036 3:0.098 4:-0.067 5:-0.155 6:-0.111 7:-0.057 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +1.17, wave_move -6.42, idle_move -10541.50, idle_shoot -10541.50, idle_ability -10541.50, active_move +3.42, active_shoot +3.42, active_ability +3.42, move_star +5.17, move_life -4.33, move_path +5.19, move_unseen +0.92, move_repair +0.58, shoot_kill +4.75, shoot_hit +6.00, shoot_break +0.63, shoot_ricochet -1.00, total -31601.61, idle windows 0.0, shots 64.3, wasted 52.3, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 85440165  ended tick 1200

6/pierce P4 0 (k0 s0 L0 d3) | 8/pierce P2 7 (k1 s0 L2 d1) | 9/boost P1 12 (k2 s0 L3 d0) | 7/cloak P3 4 (k0 s1 L1 d2)

m1 tally  kills=3 deaths=6 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 68 | 67 | 0 | 0 | False | 0 | -14.27 |
| 1 | 8 edge-cleaner | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 10 | 8 | 0 | 3 | True | 0 | -267812.96 |
| 2 | 9 kill-focus | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 27 | 16 | 1 | 2 | True | 0 | -111505.62 |
| 3 | 7 net 7 cloak | cloak | P3 | 4 | 0 | 1 | 1 | 2 | 0 | 100 | 96 | 0 | 1 | True | 0 | -9.62 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.15 | -8.00 | -1.53 | -1.53 | -1.53 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +3.28 | +0.00 | +0.00 | +0.00 | +0.00 | +0.90 | +0.00 | -14.27 |
| 1 | 8 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.25 | -11.50 | -89269.89 | -89269.89 | -89269.89 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | +3.90 | +1.00 | +0.00 | +3.00 | +1.00 | +0.05 | +0.00 | -267812.96 |
| 2 | 9 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +3.35 | -8.50 | -37177.98 | -37177.98 | -37177.98 | +5.00 | +5.00 | +5.00 | +0.00 | +0.00 | +4.43 | +1.00 | +0.00 | +6.00 | +10.00 | +0.05 | -3.00 | -111505.62 |
| 3 | 7 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | -10.50 | -1.32 | -1.32 | -1.32 | +0.00 | +0.00 | +0.00 | +2.00 | -4.00 | +6.10 | +1.00 | -1.00 | +0.00 | +0.00 | +0.70 | +0.00 | -9.62 |

Highlights:
- t97 died bot 7 (seat 3) lives left 2
- t97 kill bot 9 (seat 2) → bot 7 (seat 3)
- t256 died bot 7 (seat 3) lives left 1
- t256 kill bot 8 (seat 1) → bot 7 (seat 3)
- t426 died bot 8 (seat 1) lives left 2
- t426 kill bot 9 (seat 2) → bot 8 (seat 1)
- t448 died bot 6 (seat 0) lives left 2 (own_bomb)
- t605 died bot 6 (seat 0) lives left 1 (own_bomb)
- t762 died bot 6 (seat 0) lives left 0 (own_bomb)
- t1012 star bot 7 (seat 3)

## Match 2  seed 222582454  ended tick 1200

1/boost P3 5 (k1 s1 L0 d3) | 2/pierce P4 2 (k0 s1 L0 d3) | 4/shield P1 16 (k2 s4 L1 d2) | 3/cloak P2 14 (k2 s2 L2 d1)

m2 tally  kills=5 deaths=9 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P3 | 5 | 1 | 1 | 0 | 3 | 1 | 32 | 30 | 0 | 0 | False | 0 | 4.11 |
| 1 | 2 net 2 pierce | pierce | P4 | 2 | 0 | 1 | 0 | 3 | 2 | 69 | 63 | 0 | 0 | False | 0 | -2.63 |
| 2 | 4 net 4 shield | shield | P1 | 16 | 2 | 4 | 1 | 2 | 1 | 105 | 95 | 0 | 2 | True | 0 | 30.92 |
| 3 | 3 net 3 cloak | cloak | P2 | 14 | 2 | 2 | 2 | 1 | 0 | 102 | 98 | 0 | 1 | True | 0 | 10.03 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.10 | -2.50 | -0.51 | -0.51 | -0.51 | +0.50 | +0.50 | +0.50 | +2.00 | -6.00 | +2.99 | +1.00 | +0.00 | +3.00 | +3.00 | +0.55 | +0.00 | +4.11 |
| 1 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.19 | -6.50 | -1.23 | -1.23 | -1.23 | +0.00 | +0.00 | +0.00 | +2.00 | -6.00 | +5.40 | +1.00 | +0.00 | +0.00 | +4.00 | +0.95 | +0.00 | -2.63 |
| 2 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +2.62 | -7.50 | -1.84 | -1.84 | -1.84 | +6.00 | +6.00 | +6.00 | +8.00 | -4.00 | +6.48 | +1.00 | -0.50 | +6.00 | +5.00 | +1.35 | +0.00 | +30.92 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.89 | -9.00 | -1.32 | -1.32 | -1.32 | +0.00 | +0.00 | +0.00 | +4.00 | -2.00 | +6.66 | +1.00 | +0.50 | +6.00 | +4.00 | +0.95 | +0.00 | +10.03 |

Highlights:
- t142 died bot 1 (seat 0) lives left 2 (own_bomb)
- t179 star bot 4 (seat 2)
- t208 died bot 1 (seat 0) lives left 1
- t208 kill bot 3 (seat 3) → bot 1 (seat 0)
- t262 star bot 4 (seat 2)
- t329 star bot 3 (seat 3)
- t332 died bot 3 (seat 3) lives left 2
- t332 kill bot 4 (seat 2) → bot 3 (seat 3)
- t353 star bot 1 (seat 0)
- t385 died bot 1 (seat 0) lives left 0
- t385 kill bot 3 (seat 3) → bot 1 (seat 0)
- t396 died bot 4 (seat 2) lives left 2
- t396 kill bot 1 (seat 0) → bot 4 (seat 2)
- t463 star bot 2 (seat 1)
- t513 died bot 2 (seat 1) lives left 2
- t513 kill bot 4 (seat 2) → bot 2 (seat 1)
- t655 died bot 2 (seat 1) lives left 1 (own_bomb)
- t780 died bot 4 (seat 2) lives left 1 (own_bomb)
- t869 died bot 2 (seat 1) lives left 0 (own_bomb)
- t924 star bot 4 (seat 2)
- t1002 star bot 3 (seat 3)
- t1163 star bot 4 (seat 2)

## Match 3  seed 839921644  ended tick 1120

5/boost P3 6 (k0 s3 L0 d3) | 0/shield P4 5 (k1 s1 L0 d3) | 10/shield P2 29 (k5 s6 L1 d2) | 11/shield P1 39 (k5 s12 L0 d3)

m3 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P3 | 6 | 0 | 3 | 0 | 3 | 0 | 73 | 64 | 0 | 0 | False | 0 | 15.98 |
| 1 | 0 net 0 shield | shield | P4 | 5 | 1 | 1 | 0 | 3 | 0 | 46 | 35 | 0 | 0 | False | 0 | 5.00 |
| 2 | 10 v5 | shield | P2 | 29 | 5 | 6 | 1 | 2 | 0 | 70 | 25 | 0 | 3 | True | 0 | 26.35 |
| 3 | 11 v6 | shield | P1 | 39 | 5 | 12 | 0 | 3 | 0 | 70 | 31 | 3 | 0 | False | 0 | 33.45 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.90 | -5.50 | -1.64 | -1.64 | -1.64 | +4.50 | +4.50 | +4.50 | +6.00 | -6.00 | +6.10 | +1.00 | +2.00 | +0.00 | +2.00 | +0.90 | +0.00 | +15.98 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.07 | -2.50 | -1.02 | -1.02 | -1.02 | +0.00 | +0.00 | +0.00 | +2.00 | -6.00 | +4.00 | +1.00 | +0.00 | +3.00 | +6.00 | +0.50 | +0.00 | +5.00 |
| 2 | 10 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.97 | -2.50 | -18.49 | -18.49 | -18.49 | +11.50 | +11.50 | +11.50 | +12.00 | -4.00 | +6.04 | +1.00 | -0.50 | +15.00 | +19.00 | +0.30 | +0.00 | +26.35 |
| 3 | 11 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +2.47 | -2.50 | -21.25 | -21.25 | -21.25 | +13.50 | +13.50 | +13.50 | +24.00 | -6.00 | +6.88 | +1.00 | +6.50 | +15.00 | +18.00 | +0.35 | -9.00 | +33.45 |

Highlights:
- t56 star bot 5 (seat 0)
- t107 star bot 5 (seat 0)
- t128 died bot 11 (seat 3) lives left 2
- t128 kill bot 10 (seat 2) → bot 11 (seat 3)
- t169 star bot 0 (seat 1)
- t195 died bot 0 (seat 1) lives left 2
- t195 kill bot 10 (seat 2) → bot 0 (seat 1)
- t216 died bot 10 (seat 2) lives left 2
- t216 kill bot 11 (seat 3) → bot 10 (seat 2)
- t224 star bot 5 (seat 0)
- t265 star bot 11 (seat 3)
- t311 star bot 11 (seat 3)
- t318 died bot 0 (seat 1) lives left 1
- t318 kill bot 11 (seat 3) → bot 0 (seat 1)
- t365 star bot 11 (seat 3)
- t406 died bot 10 (seat 2) lives left 1
- t406 kill bot 11 (seat 3) → bot 10 (seat 2)
- t416 star bot 11 (seat 3)
- t484 died bot 5 (seat 0) lives left 2
- t484 kill bot 0 (seat 1) → bot 5 (seat 0)
- t522 died bot 0 (seat 1) lives left 0
- t522 kill bot 11 (seat 3) → bot 0 (seat 1)
- t635 died bot 5 (seat 0) lives left 1
- t635 kill bot 11 (seat 3) → bot 5 (seat 0)
- t767 died bot 5 (seat 0) lives left 0
- t767 kill bot 10 (seat 2) → bot 5 (seat 0)
- t920 died bot 11 (seat 3) lives left 1
- t920 kill bot 10 (seat 2) → bot 11 (seat 3)
- t1120 died bot 11 (seat 3) lives left 0
- t1120 kill bot 10 (seat 2) → bot 11 (seat 3)
- later star pickups omitted (kept the first 8)
