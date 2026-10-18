# warm 340 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.800e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 8 3 1 10 / 5 4 6 7 / 0 9 11 2

PPO: 0:-0.062 1:0.020 2:-0.047 3:0.052 4:0.038 5:0.036 6:0.023 7:-0.089 8:0.035 9:0.129 10:0.031 11:0.013

Reward terms, mean per network seat: dense +31.08, taken_out -3.26, place +0.00, idle -2.92, star_denied -0.50, wasted -4.05, total +20.36, idle windows 5.8, shots 90.8, wasted 80.9, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 768707016  ended tick 1200

8/shield P2 10 (k0 s3 L2 d1) | 3/cloak P4 8 (k0 s3 L1 d2) | 1/boost P3 10 (k2 s1 L1 d2) | 10/pierce P1 23 (k3 s4 L3 d0)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 86 | 72 | 0 | 1 | True | 3 | 16.94 |
| 1 | 3 net 3 cloak | cloak | P4 | 8 | 0 | 3 | 1 | 2 | 0 | 90 | 77 | 0 | 3 | True | 10 | -2.87 |
| 2 | 1 net 1 boost | boost | P3 | 10 | 2 | 1 | 1 | 2 | 0 | 99 | 81 | 0 | 3 | True | 7 | -0.67 |
| 3 | 10 net 10 pierce | pierce | P1 | 23 | 3 | 4 | 3 | 0 | 0 | 100 | 87 | 0 | 1 | True | 6 | 45.80 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +24.00 | +0.00 | -2.50 | -3.56 | +0.00 | -1.50 | -0.40 | +4.50 | -3.60 | +16.94 |
| 1 | 3 | +24.00 | +0.00 | -3.50 | -7.12 | -9.00 | -5.00 | -0.40 | +2.00 | -3.85 | -2.87 |
| 2 | 1 | +8.00 | +6.00 | -3.50 | -7.12 | +0.00 | -3.50 | -0.50 | +4.00 | -4.05 | -0.67 |
| 3 | 10 | +32.00 | +9.00 | -1.00 | +0.00 | +9.00 | -3.00 | -0.35 | +4.50 | -4.35 | +45.80 |

Highlights:
- t230 star bot 1 (seat 2)
- t252 star bot 8 (seat 0)
- t263 star bot 8 (seat 0)
- t349 star bot 10 (seat 3)
- t365 star bot 8 (seat 0)
- t450 star bot 10 (seat 3)
- t600 died bot 1 (seat 2) lives left 2
- t600 kill bot 10 (seat 3) → bot 1 (seat 2)
- t673 died bot 8 (seat 0) lives left 2
- t673 kill bot 1 (seat 2) → bot 8 (seat 0)
- t705 died bot 3 (seat 1) lives left 2
- t705 kill bot 10 (seat 3) → bot 3 (seat 1)
- t741 star bot 10 (seat 3)
- t977 star bot 3 (seat 1)
- t1031 died bot 1 (seat 2) lives left 1
- t1031 kill bot 10 (seat 3) → bot 1 (seat 2)
- t1107 died bot 3 (seat 1) lives left 1
- t1107 kill bot 1 (seat 2) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 321595771  ended tick 1200

5/boost P4 14 (k0 s4 L3 d0) | 4/shield P1 20 (k0 s8 L2 d1) | 6/pierce P2 15 (k1 s3 L3 d0) | 7/cloak P3 14 (k0 s4 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P4 | 14 | 0 | 4 | 3 | 0 | 0 | 103 | 98 | 0 | 1 | True | 5 | 22.85 |
| 1 | 4 net 4 shield | shield | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 71 | 69 | 0 | 3 | True | 4 | 64.44 |
| 2 | 6 net 6 pierce | pierce | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 88 | 83 | 0 | 2 | True | 10 | 21.55 |
| 3 | 7 net 7 cloak | cloak | P3 | 14 | 0 | 4 | 3 | 0 | 0 | 102 | 96 | 0 | 2 | True | 11 | 19.95 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +32.00 | +0.00 | -1.00 | +0.00 | -6.00 | -2.50 | -0.75 | +6.00 | -4.90 | +22.85 |
| 1 | 4 | +64.00 | +0.00 | -1.50 | -3.56 | +9.00 | -2.00 | -0.55 | +2.50 | -3.45 | +64.44 |
| 2 | 6 | +24.00 | +3.00 | -0.50 | +0.00 | +3.00 | -5.00 | -0.80 | +2.00 | -4.15 | +21.55 |
| 3 | 7 | +32.00 | +0.00 | -0.50 | +0.00 | -6.00 | -5.50 | -0.75 | +5.50 | -4.80 | +19.95 |

Highlights:
- t474 star bot 4 (seat 1)
- t526 star bot 4 (seat 1)
- t552 star bot 4 (seat 1)
- t614 star bot 4 (seat 1)
- t695 star bot 4 (seat 1)
- t703 star bot 4 (seat 1)
- t728 star bot 7 (seat 3)
- t754 star bot 6 (seat 2)
- t983 died bot 4 (seat 1) lives left 2
- t983 kill bot 6 (seat 2) → bot 4 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 927246028  ended tick 1200

0/shield P2 13 (k1 s3 L2 d1) | 9/boost P4 9 (k1 s1 L2 d1) | 11/cloak P3 10 (k0 s4 L1 d2) | 2/pierce P1 14 (k2 s2 L2 d1)

m3 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 92 | 82 | 2 | 2 | True | 2 | 21.99 |
| 1 | 9 net 9 boost | boost | P4 | 9 | 1 | 1 | 2 | 1 | 0 | 99 | 89 | 1 | 3 | True | 3 | -6.46 |
| 2 | 11 net 11 cloak | cloak | P3 | 10 | 0 | 4 | 1 | 2 | 0 | 70 | 60 | 0 | 2 | True | 4 | 18.58 |
| 3 | 2 net 2 pierce | pierce | P1 | 14 | 2 | 2 | 2 | 1 | 1 | 89 | 77 | 1 | 1 | True | 5 | 22.19 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +24.00 | +3.00 | -2.00 | -3.56 | +3.00 | -1.00 | -0.35 | +3.00 | -4.10 | +21.99 |
| 1 | 9 | +8.00 | +3.00 | -1.50 | -3.56 | -9.00 | -1.50 | -0.45 | +3.00 | -4.45 | -6.46 |
| 2 | 11 | +32.00 | +0.00 | -3.50 | -7.12 | -3.00 | -2.00 | -0.30 | +5.50 | -3.00 | +18.58 |
| 3 | 2 | +16.00 | +6.00 | -2.50 | -3.56 | +9.00 | -2.50 | -0.40 | +4.00 | -3.85 | +22.19 |

Highlights:
- t356 star bot 0 (seat 0)
- t386 star bot 0 (seat 0)
- t463 died bot 11 (seat 2) lives left 2
- t463 kill bot 2 (seat 3) → bot 11 (seat 2)
- t519 star bot 2 (seat 3)
- t541 died bot 2 (seat 3) lives left 2 (own_shell)
- t800 star bot 9 (seat 1)
- t886 died bot 11 (seat 2) lives left 1
- t886 kill bot 9 (seat 1) → bot 11 (seat 2)
- t962 died bot 0 (seat 0) lives left 2
- t962 kill bot 2 (seat 3) → bot 0 (seat 0)
- t988 star bot 2 (seat 3)
- t1088 star bot 11 (seat 2)
- t1088 died bot 9 (seat 1) lives left 2
- t1088 kill bot 0 (seat 0) → bot 9 (seat 1)
- t1103 star bot 11 (seat 2)
- t1116 star bot 0 (seat 0)
- later star pickups omitted (kept the first 8)
