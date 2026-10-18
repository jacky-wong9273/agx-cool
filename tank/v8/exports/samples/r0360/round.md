# warm 360 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.200e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 2 1 3 0 / 7 10 8 9 / 11 5 6 4

PPO: 0:-0.087 1:0.030 2:0.026 3:-0.012 4:0.100 5:0.159 6:-0.037 7:0.109 8:0.075 9:-0.005 10:-0.004 11:0.044

Reward terms, mean per network seat: dense +26.08, taken_out -5.12, place +0.00, idle -2.83, star_denied -0.41, wasted -4.09, total +13.63, idle windows 5.7, shots 93.8, wasted 81.8, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 532341504  ended tick 1200

2/pierce P3 7 (k1 s0 L2 d1) | 1/boost P1 16 (k4 s0 L2 d1) | 3/cloak P4 4 (k0 s2 L0 d3) | 0/shield P2 13 (k1 s3 L2 d1)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 100 | 91 | 0 | 1 | True | 10 | -12.86 |
| 1 | 1 net 1 boost | boost | P1 | 16 | 4 | 0 | 2 | 1 | 0 | 106 | 90 | 0 | 3 | True | 5 | 11.19 |
| 2 | 3 net 3 cloak | cloak | P4 | 4 | 0 | 2 | 0 | 3 | 0 | 59 | 55 | 1 | 0 | False | 4 | -18.74 |
| 3 | 0 net 0 shield | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 101 | 89 | 2 | 1 | True | 3 | 21.89 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +0.00 | +3.00 | -3.00 | -3.56 | -3.00 | -5.00 | -0.25 | +3.50 | -4.55 | -12.86 |
| 1 | 1 | +0.00 | +12.00 | -1.50 | -3.56 | +9.00 | -2.50 | -0.25 | +2.50 | -4.50 | +11.19 |
| 2 | 3 | +16.00 | +0.00 | -4.50 | -16.34 | -9.00 | -2.00 | -0.15 | +0.00 | -2.75 | -18.74 |
| 3 | 0 | +24.00 | +3.00 | -2.50 | -3.56 | +3.00 | -1.50 | -0.10 | +4.00 | -4.45 | +21.89 |

Highlights:
- t152 star bot 0 (seat 3)
- t209 star bot 0 (seat 3)
- t237 star bot 3 (seat 2)
- t363 star bot 3 (seat 2)
- t375 died bot 3 (seat 2) lives left 2
- t375 kill bot 1 (seat 1) → bot 3 (seat 2)
- t581 died bot 3 (seat 2) lives left 1
- t581 kill bot 1 (seat 1) → bot 3 (seat 2)
- t589 died bot 2 (seat 0) lives left 2
- t589 kill bot 0 (seat 3) → bot 2 (seat 0)
- t761 died bot 1 (seat 1) lives left 2
- t761 kill bot 2 (seat 0) → bot 1 (seat 1)
- t774 star bot 0 (seat 3)
- t839 died bot 3 (seat 2) lives left 0
- t839 kill bot 1 (seat 1) → bot 3 (seat 2)
- t1022 died bot 0 (seat 3) lives left 2
- t1022 kill bot 1 (seat 1) → bot 0 (seat 3)

## Match 2  seed 522207365  ended tick 1200

7/cloak P4 2 (k0 s1 L0 d3) | 10/pierce P3 9 (k1 s2 L1 d2) | 8/shield P1 29 (k3 s7 L3 d0) | 9/boost P2 15 (k3 s2 L1 d2)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P4 | 2 | 0 | 1 | 0 | 3 | 0 | 88 | 80 | 0 | 0 | False | 3 | -21.87 |
| 1 | 10 net 10 pierce | pierce | P3 | 9 | 1 | 2 | 1 | 2 | 0 | 101 | 83 | 0 | 2 | True | 4 | 4.73 |
| 2 | 8 net 8 shield | shield | P1 | 29 | 3 | 7 | 3 | 0 | 0 | 94 | 80 | 0 | 2 | True | 2 | 73.25 |
| 3 | 9 net 9 boost | boost | P2 | 15 | 3 | 2 | 1 | 2 | 0 | 98 | 78 | 0 | 3 | True | 4 | 14.48 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +8.00 | +0.00 | -5.00 | -9.82 | -9.00 | -1.50 | -0.55 | +0.00 | -4.00 | -21.87 |
| 1 | 10 | +16.00 | +3.00 | -3.50 | -7.12 | -3.00 | -2.00 | -0.50 | +6.00 | -4.15 | +4.73 |
| 2 | 8 | +56.00 | +9.00 | -1.00 | +0.00 | +9.00 | -1.00 | -0.25 | +5.50 | -4.00 | +73.25 |
| 3 | 9 | +16.00 | +9.00 | -3.00 | -7.12 | +3.00 | -2.00 | -0.50 | +3.00 | -3.90 | +14.48 |

Highlights:
- t260 star bot 10 (seat 1)
- t298 star bot 10 (seat 1)
- t332 star bot 7 (seat 0)
- t389 died bot 7 (seat 0) lives left 2
- t389 kill bot 10 (seat 1) → bot 7 (seat 0)
- t401 died bot 10 (seat 1) lives left 2
- t401 kill bot 9 (seat 3) → bot 10 (seat 1)
- t505 star bot 9 (seat 3)
- t626 died bot 9 (seat 3) lives left 2
- t626 kill bot 8 (seat 2) → bot 9 (seat 3)
- t751 star bot 8 (seat 2)
- t780 died bot 10 (seat 1) lives left 1
- t780 kill bot 9 (seat 3) → bot 10 (seat 1)
- t868 star bot 8 (seat 2)
- t868 died bot 7 (seat 0) lives left 1
- t868 kill bot 9 (seat 3) → bot 7 (seat 0)
- t906 star bot 8 (seat 2)
- t941 star bot 8 (seat 2)
- t1044 died bot 9 (seat 3) lives left 1
- t1044 kill bot 8 (seat 2) → bot 9 (seat 3)
- t1165 died bot 7 (seat 0) lives left 0
- t1165 kill bot 8 (seat 2) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 490541084  ended tick 1200

11/cloak P2 9 (k1 s2 L1 d2) | 5/boost P1 30 (k0 s12 L3 d0) | 6/pierce P3 8 (k0 s2 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0)

m3 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P2 | 9 | 1 | 2 | 1 | 2 | 2 | 92 | 85 | 2 | 3 | True | 11 | 3.27 |
| 1 | 5 net 5 boost | boost | P1 | 30 | 0 | 12 | 3 | 0 | 0 | 106 | 93 | 1 | 2 | True | 1 | 103.15 |
| 2 | 6 net 6 pierce | pierce | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 102 | 89 | 0 | 1 | True | 5 | 4.29 |
| 3 | 4 net 4 shield | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 79 | 68 | 0 | 1 | True | 16 | -19.20 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +16.00 | +3.00 | -3.00 | -6.78 | +3.00 | -5.50 | -0.70 | +1.50 | -4.25 | +3.27 |
| 1 | 5 | +96.00 | +0.00 | -2.00 | +0.00 | +9.00 | -0.50 | -0.20 | +5.50 | -4.65 | +103.15 |
| 2 | 6 | +16.00 | +0.00 | -2.50 | -3.56 | -3.00 | -2.50 | -0.70 | +5.00 | -4.45 | +4.29 |
| 3 | 4 | +0.00 | +0.00 | -1.00 | +0.00 | -9.00 | -8.00 | -0.80 | +3.00 | -3.40 | -19.20 |

Highlights:
- t122 star bot 5 (seat 1)
- t205 star bot 5 (seat 1)
- t347 star bot 6 (seat 2)
- t508 star bot 5 (seat 1)
- t526 star bot 5 (seat 1)
- t568 star bot 5 (seat 1)
- t582 star bot 11 (seat 0)
- t608 star bot 11 (seat 0)
- t716 died bot 11 (seat 0) lives left 2 (own_shell)
- t920 died bot 6 (seat 2) lives left 2
- t920 kill bot 11 (seat 0) → bot 6 (seat 2)
- t1139 died bot 11 (seat 0) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)
