# warm 260 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 5.200e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 11 9 10 4 / 1 0 6 3 / 8 2 5 7

PPO: 0:-0.031 1:0.050 2:0.074 3:-0.024 4:-0.021 5:0.028 6:0.022 7:0.045 8:-0.067 9:0.057 10:0.012 11:-0.048

Reward terms, mean per network seat: dense +21.25, taken_out -2.80, place +0.00, idle -4.38, star_denied -0.34, wasted -4.10, total +9.63, idle windows 8.8, shots 92.7, wasted 82.1, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 422152611  ended tick 1200

11/cloak P3 9 (k1 s0 L3 d0) | 9/boost P4 2 (k0 s1 L0 d3) | 10/pierce P1 19 (k1 s5 L3 d0) | 4/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 92 | 82 | 0 | 1 | True | 14 | -9.90 |
| 1 | 9 net 9 boost | boost | P4 | 2 | 0 | 1 | 0 | 3 | 0 | 89 | 80 | 2 | 0 | False | 10 | -27.97 |
| 2 | 10 net 10 pierce | pierce | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 95 | 81 | 2 | 1 | True | 5 | 46.40 |
| 3 | 4 net 4 shield | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 89 | 75 | 0 | 2 | True | 9 | -1.11 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +0.00 | +3.00 | -1.00 | +0.00 | -3.00 | -7.00 | -0.30 | +2.50 | -4.10 | -9.90 |
| 1 | 9 | +8.00 | +0.00 | -5.50 | -12.22 | -9.00 | -5.00 | -0.25 | +0.00 | -4.00 | -27.97 |
| 2 | 10 | +40.00 | +3.00 | -2.00 | +0.00 | +9.00 | -2.50 | -0.05 | +3.00 | -4.05 | +46.40 |
| 3 | 4 | +0.00 | +6.00 | -3.00 | -3.56 | +3.00 | -4.50 | -0.30 | +5.00 | -3.75 | -1.11 |

Highlights:
- t499 star bot 10 (seat 2)
- t559 star bot 10 (seat 2)
- t559 died bot 9 (seat 1) lives left 2
- t559 kill bot 4 (seat 3) → bot 9 (seat 1)
- t697 star bot 9 (seat 1)
- t699 died bot 9 (seat 1) lives left 1
- t699 kill bot 11 (seat 0) → bot 9 (seat 1)
- t716 died bot 4 (seat 3) lives left 2
- t716 kill bot 10 (seat 2) → bot 4 (seat 3)
- t791 star bot 10 (seat 2)
- t871 star bot 10 (seat 2)
- t990 star bot 10 (seat 2)
- t1045 died bot 9 (seat 1) lives left 0
- t1045 kill bot 4 (seat 3) → bot 9 (seat 1)

## Match 2  seed 92091245  ended tick 1200

1/boost P3 12 (k0 s4 L2 d1) | 0/shield P4 2 (k0 s0 L1 d2) | 6/pierce P2 20 (k2 s4 L3 d0) | 3/cloak P1 23 (k1 s7 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 101 | 90 | 0 | 2 | True | 1 | 19.89 |
| 1 | 0 net 0 shield | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 91 | 79 | 0 | 3 | True | 13 | -28.32 |
| 2 | 6 net 6 pierce | pierce | P2 | 20 | 2 | 4 | 3 | 0 | 0 | 98 | 85 | 0 | 1 | True | 2 | 38.20 |
| 3 | 3 net 3 cloak | cloak | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 90 | 78 | 2 | 1 | True | 5 | 62.70 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +32.00 | +0.00 | -2.50 | -3.56 | -3.00 | -0.50 | -0.55 | +2.50 | -4.50 | +19.89 |
| 1 | 0 | +0.00 | +0.00 | -3.00 | -7.12 | -9.00 | -6.50 | -0.75 | +2.00 | -3.95 | -28.32 |
| 2 | 6 | +32.00 | +6.00 | -1.50 | +0.00 | +3.00 | -1.00 | -0.55 | +4.50 | -4.25 | +38.20 |
| 3 | 3 | +56.00 | +3.00 | -2.00 | +0.00 | +9.00 | -2.50 | -0.40 | +3.50 | -3.90 | +62.70 |

Highlights:
- t146 star bot 1 (seat 0)
- t169 star bot 1 (seat 0)
- t240 star bot 1 (seat 0)
- t356 star bot 3 (seat 3)
- t414 died bot 0 (seat 1) lives left 2
- t414 kill bot 6 (seat 2) → bot 0 (seat 1)
- t453 star bot 6 (seat 2)
- t477 star bot 1 (seat 0)
- t599 star bot 3 (seat 3)
- t697 died bot 0 (seat 1) lives left 1
- t697 kill bot 3 (seat 3) → bot 0 (seat 1)
- t699 star bot 6 (seat 2)
- t973 died bot 1 (seat 0) lives left 2
- t973 kill bot 6 (seat 2) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 861127747  ended tick 1200

8/shield P3 9 (k1 s0 L3 d0) | 2/pierce P1 13 (k1 s2 L3 d0) | 5/boost P2 10 (k0 s4 L1 d2) | 7/cloak P4 6 (k0 s0 L3 d0)

m3 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 81 | 74 | 0 | 2 | True | 12 | -8.00 |
| 1 | 2 net 2 pierce | pierce | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 85 | 74 | 0 | 1 | True | 7 | 24.60 |
| 2 | 5 net 5 boost | boost | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 104 | 94 | 0 | 3 | True | 11 | 18.08 |
| 3 | 7 net 7 cloak | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 97 | 93 | 0 | 3 | True | 16 | -18.95 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +0.00 | +3.00 | -0.50 | +0.00 | -3.00 | -6.00 | -0.30 | +2.50 | -3.70 | -8.00 |
| 1 | 2 | +16.00 | +3.00 | -2.00 | +0.00 | +9.00 | -3.50 | -0.20 | +6.00 | -3.70 | +24.60 |
| 2 | 5 | +32.00 | +0.00 | -3.00 | -7.12 | +3.00 | -5.50 | -0.10 | +3.50 | -4.70 | +18.08 |
| 3 | 7 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -8.00 | -0.30 | +3.00 | -4.65 | -18.95 |

Highlights:
- t477 star bot 5 (seat 2)
- t553 star bot 2 (seat 1)
- t575 star bot 5 (seat 2)
- t594 star bot 5 (seat 2)
- t676 star bot 5 (seat 2)
- t705 died bot 5 (seat 2) lives left 2
- t705 kill bot 2 (seat 1) → bot 5 (seat 2)
- t959 star bot 2 (seat 1)
- t1064 died bot 5 (seat 2) lives left 1
- t1064 kill bot 8 (seat 0) → bot 5 (seat 2)
