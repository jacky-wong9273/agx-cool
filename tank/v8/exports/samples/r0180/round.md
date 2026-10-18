# warm 180 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.600e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 5 7 2 8 / 9 10 4 3 / 6 11 1 0

PPO: 0:0.038 1:-0.040 2:0.043 3:-0.077 4:-0.073 5:-0.061 6:0.039 7:0.019 8:0.099 9:0.007 10:0.068 11:0.094

Reward terms, mean per network seat: dense +17.83, taken_out -3.98, place +0.00, idle -6.25, star_denied -0.26, wasted -4.13, total +3.21, idle windows 12.5, shots 92.1, wasted 82.7, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 597485  ended tick 1200

5/boost P3 6 (k0 s0 L3 d0) | 7/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P2 9 (k1 s0 L3 d0) | 8/shield P1 22 (k0 s8 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 103 | 99 | 0 | 3 | True | 22 | -16.85 |
| 1 | 7 net 7 cloak | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 90 | 81 | 0 | 3 | True | 18 | -25.51 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 95 | 88 | 0 | 2 | True | 17 | -6.30 |
| 3 | 8 net 8 shield | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 84 | 80 | 0 | 2 | True | 7 | 67.00 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | -0.50 | +0.00 | -3.00 | -11.00 | -0.40 | +3.00 | -4.95 | -16.85 |
| 1 | 7 | +0.00 | +0.00 | -1.50 | -3.56 | -9.00 | -9.00 | -0.40 | +2.00 | -4.05 | -25.51 |
| 2 | 2 | +0.00 | +3.00 | -1.00 | +0.00 | +3.00 | -8.50 | -0.40 | +2.00 | -4.40 | -6.30 |
| 3 | 8 | +64.00 | +0.00 | -0.50 | +0.00 | +9.00 | -3.50 | +0.00 | +2.00 | -4.00 | +67.00 |

Highlights:
- t298 star bot 8 (seat 3)
- t353 star bot 8 (seat 3)
- t622 star bot 8 (seat 3)
- t679 star bot 8 (seat 3)
- t725 star bot 8 (seat 3)
- t938 died bot 7 (seat 1) lives left 2
- t938 kill bot 2 (seat 2) → bot 7 (seat 1)
- t966 star bot 8 (seat 3)
- t1097 star bot 8 (seat 3)
- t1106 star bot 8 (seat 3)

## Match 2  seed 37717457  ended tick 1200

9/boost P1 19 (k1 s6 L2 d1) | 10/pierce P4 2 (k0 s0 L1 d2) | 4/shield P2 10 (k2 s0 L2 d1) | 3/cloak P3 8 (k2 s0 L1 d2)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 100 | 89 | 0 | 3 | True | 7 | 48.99 |
| 1 | 10 net 10 pierce | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 90 | 84 | 1 | 3 | True | 15 | -30.88 |
| 2 | 4 net 4 shield | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 88 | 71 | 1 | 3 | True | 11 | -4.39 |
| 3 | 3 net 3 cloak | cloak | P3 | 8 | 2 | 0 | 1 | 2 | 1 | 84 | 73 | 1 | 1 | True | 12 | -18.07 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +48.00 | +3.00 | -1.50 | -3.56 | +9.00 | -3.50 | +0.00 | +2.00 | -4.45 | +48.99 |
| 1 | 10 | +0.00 | +0.00 | -3.00 | -6.38 | -9.00 | -7.50 | -0.30 | -0.50 | -4.20 | -30.88 |
| 2 | 4 | +0.00 | +6.00 | -1.50 | -3.54 | +3.00 | -5.50 | -0.30 | +1.00 | -3.55 | -4.39 |
| 3 | 3 | +0.00 | +6.00 | -4.50 | -7.12 | -3.00 | -6.00 | -0.30 | +0.50 | -3.65 | -18.07 |

Highlights:
- t437 died bot 3 (seat 3) lives left 2
- t437 kill bot 4 (seat 2) → bot 3 (seat 3)
- t548 died bot 10 (seat 1) lives left 2
- t548 kill bot 3 (seat 3) → bot 10 (seat 1)
- t636 star bot 9 (seat 0)
- t649 star bot 9 (seat 0)
- t707 star bot 9 (seat 0)
- t782 star bot 9 (seat 0)
- t818 star bot 9 (seat 0)
- t858 star bot 9 (seat 0)
- t890 died bot 9 (seat 0) lives left 2
- t890 kill bot 4 (seat 2) → bot 9 (seat 0)
- t952 died bot 3 (seat 3) lives left 1 (own_shell)
- t1123 died bot 4 (seat 2) lives left 2
- t1123 kill bot 3 (seat 3) → bot 4 (seat 2)
- t1159 died bot 10 (seat 1) lives left 1
- t1159 kill bot 9 (seat 0) → bot 10 (seat 1)

## Match 3  seed 930554985  ended tick 1200

6/pierce P1 17 (k5 s0 L1 d2) | 11/cloak P4 5 (k1 s0 L1 d2) | 1/boost P3 7 (k1 s1 L1 d2) | 0/shield P2 16 (k0 s6 L2 d1)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P1 | 17 | 5 | 0 | 1 | 2 | 0 | 83 | 71 | 0 | 3 | True | 10 | 11.48 |
| 1 | 11 net 11 cloak | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 93 | 82 | 0 | 0 | False | 14 | -25.69 |
| 2 | 1 net 1 boost | boost | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 95 | 87 | 1 | 1 | True | 10 | -5.77 |
| 3 | 0 net 0 shield | shield | P2 | 16 | 0 | 6 | 2 | 1 | 0 | 100 | 87 | 0 | 2 | True | 7 | 44.54 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +0.00 | +15.00 | -3.00 | -7.12 | +9.00 | -5.00 | -0.35 | +6.50 | -3.55 | +11.48 |
| 1 | 11 | +0.00 | +3.00 | -3.50 | -5.74 | -9.00 | -7.00 | -0.35 | +1.00 | -4.10 | -25.69 |
| 2 | 1 | +8.00 | +3.00 | -4.00 | -7.12 | -3.00 | -5.00 | -0.30 | +7.00 | -4.35 | -5.77 |
| 3 | 0 | +48.00 | +0.00 | -2.00 | -3.56 | +3.00 | -3.50 | -0.05 | +7.00 | -4.35 | +44.54 |

Highlights:
- t330 died bot 1 (seat 2) lives left 2
- t330 kill bot 6 (seat 0) → bot 1 (seat 2)
- t458 died bot 0 (seat 3) lives left 2
- t458 kill bot 6 (seat 0) → bot 0 (seat 3)
- t462 died bot 6 (seat 0) lives left 2
- t462 kill bot 1 (seat 2) → bot 6 (seat 0)
- t782 star bot 0 (seat 3)
- t795 died bot 11 (seat 1) lives left 2
- t795 kill bot 6 (seat 0) → bot 11 (seat 1)
- t795 died bot 1 (seat 2) lives left 1
- t795 kill bot 6 (seat 0) → bot 1 (seat 2)
- t867 star bot 0 (seat 3)
- t932 died bot 6 (seat 0) lives left 1
- t932 kill bot 11 (seat 1) → bot 6 (seat 0)
- t1004 star bot 0 (seat 3)
- t1048 star bot 0 (seat 3)
- t1111 star bot 0 (seat 3)
- t1158 star bot 0 (seat 3)
- t1191 died bot 11 (seat 1) lives left 1
- t1191 kill bot 6 (seat 0) → bot 11 (seat 1)
- t1193 star bot 1 (seat 2)
