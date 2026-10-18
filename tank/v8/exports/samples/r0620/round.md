# warm 620 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.240e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 0 7 9 6 / 4 1 3 10 / 5 2 8 11

PPO: 0:-0.067 1:0.043 2:0.968 3:-0.004 4:0.102 5:0.079 6:-0.001 7:0.049 8:0.183 9:0.100 10:0.027 11:0.058

Reward terms, mean per network seat: dense +77.88, taken_out -6.62, place +0.00, idle -1.92, star_denied -1.21, wasted -3.17, total +64.95, idle windows 3.8, shots 71.1, wasted 63.4, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 301276610  ended tick 1200

0/shield P4 21 (k1 s7 L2 d1) | 7/cloak P1 32 (k2 s11 L2 d1) | 9/boost P2 30 (k0 s14 L1 d2) | 6/pierce P3 26 (k2 s8 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 21 | 1 | 7 | 2 | 1 | 0 | 71 | 59 | 0 | 2 | True | 5 | 43.34 |
| 1 | 7 net 7 cloak | cloak | P1 | 32 | 2 | 11 | 2 | 1 | 0 | 66 | 56 | 0 | 2 | True | 2 | 97.69 |
| 2 | 9 net 9 boost | boost | P2 | 30 | 0 | 14 | 1 | 2 | 0 | 29 | 27 | 0 | 3 | True | 8 | 105.23 |
| 3 | 6 net 6 pierce | pierce | P3 | 26 | 2 | 8 | 2 | 1 | 0 | 99 | 89 | 0 | 3 | True | 8 | 58.39 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +56.00 | +3.00 | -3.00 | -3.56 | -9.00 | -2.50 | -1.65 | +7.00 | -2.95 | +43.34 |
| 1 | 7 | +88.00 | +6.00 | -2.50 | -3.56 | +9.00 | -1.00 | -1.45 | +6.00 | -2.80 | +97.69 |
| 2 | 9 | +112.00 | +0.00 | -3.00 | -7.12 | +3.00 | -4.00 | -1.30 | +7.00 | -1.35 | +105.23 |
| 3 | 6 | +64.00 | +6.00 | -2.00 | -3.56 | -3.00 | -4.00 | -1.60 | +7.00 | -4.45 | +58.39 |

Highlights:
- t215 star bot 7 (seat 1)
- t259 star bot 9 (seat 2)
- t298 star bot 9 (seat 2)
- t322 star bot 0 (seat 0)
- t327 star bot 9 (seat 2)
- t337 star bot 9 (seat 2)
- t375 star bot 9 (seat 2)
- t389 star bot 7 (seat 1)
- t529 died bot 9 (seat 2) lives left 2
- t529 kill bot 7 (seat 1) → bot 9 (seat 2)
- t773 died bot 0 (seat 0) lives left 2
- t773 kill bot 7 (seat 1) → bot 0 (seat 0)
- t862 died bot 7 (seat 1) lives left 2
- t862 kill bot 6 (seat 3) → bot 7 (seat 1)
- t951 died bot 6 (seat 3) lives left 2
- t951 kill bot 0 (seat 0) → bot 6 (seat 3)
- t1096 died bot 9 (seat 2) lives left 1
- t1096 kill bot 6 (seat 3) → bot 9 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 40352735  ended tick 1200

4/shield P1 28 (k0 s13 L1 d2) | 1/boost P2 20 (k2 s5 L2 d1) | 3/cloak P4 15 (k1 s5 L1 d2) | 10/pierce P3 20 (k2 s5 L2 d1)

m2 tally  kills=5 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P1 | 28 | 0 | 13 | 1 | 2 | 0 | 24 | 19 | 0 | 3 | True | 0 | 107.68 |
| 1 | 1 net 1 boost | boost | P2 | 20 | 2 | 5 | 2 | 1 | 1 | 58 | 52 | 1 | 2 | True | 2 | 41.19 |
| 2 | 3 net 3 cloak | cloak | P4 | 15 | 1 | 5 | 1 | 2 | 0 | 94 | 88 | 1 | 2 | True | 3 | 21.83 |
| 3 | 10 net 10 pierce | pierce | P3 | 20 | 2 | 5 | 2 | 1 | 1 | 104 | 93 | 3 | 1 | True | 6 | 38.14 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +104.00 | +0.00 | -3.00 | -7.12 | +9.00 | +0.00 | -0.75 | +6.50 | -0.95 | +107.68 |
| 1 | 1 | +40.00 | +6.00 | -2.50 | -3.56 | +0.00 | -1.00 | -1.15 | +6.00 | -2.60 | +41.19 |
| 2 | 3 | +40.00 | +3.00 | -4.00 | -7.12 | -9.00 | -1.50 | -1.15 | +6.00 | -4.40 | +21.83 |
| 3 | 10 | +40.00 | +6.00 | -2.50 | -3.56 | +0.00 | -3.00 | -1.15 | +7.00 | -4.65 | +38.14 |

Highlights:
- t285 star bot 4 (seat 0)
- t311 star bot 4 (seat 0)
- t342 died bot 1 (seat 1) lives left 2 (own_shell)
- t361 star bot 4 (seat 0)
- t443 star bot 4 (seat 0)
- t540 star bot 4 (seat 0)
- t544 star bot 3 (seat 2)
- t557 star bot 1 (seat 1)
- t582 died bot 4 (seat 0) lives left 2
- t582 kill bot 3 (seat 2) → bot 4 (seat 0)
- t607 star bot 3 (seat 2)
- t636 died bot 3 (seat 2) lives left 2
- t636 kill bot 1 (seat 1) → bot 3 (seat 2)
- t817 died bot 3 (seat 2) lives left 1
- t817 kill bot 10 (seat 3) → bot 3 (seat 2)
- t921 died bot 10 (seat 3) lives left 2 (own_shell)
- t1074 died bot 4 (seat 0) lives left 1
- t1074 kill bot 1 (seat 1) → bot 4 (seat 0)
- t1074 kill bot 10 (seat 3) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 524861828  ended tick 1200

5/boost P1 47 (k3 s17 L2 d1) | 2/pierce P4 9 (k1 s3 L0 d3) | 8/shield P2 28 (k2 s11 L0 d3) | 11/cloak P3 24 (k2 s7 L2 d1)

m3 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 47 | 3 | 17 | 2 | 1 | 0 | 55 | 45 | 0 | 1 | True | 3 | 149.64 |
| 1 | 2 net 2 pierce | pierce | P4 | 9 | 1 | 3 | 0 | 3 | 0 | 67 | 63 | 0 | 0 | False | 3 | -9.34 |
| 2 | 8 net 8 shield | shield | P2 | 28 | 2 | 11 | 0 | 3 | 0 | 84 | 76 | 0 | 0 | False | 4 | 71.97 |
| 3 | 11 net 11 cloak | cloak | P3 | 24 | 2 | 7 | 2 | 1 | 0 | 102 | 94 | 0 | 3 | True | 2 | 53.69 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +136.00 | +9.00 | -2.50 | -3.56 | +9.00 | -1.50 | -1.05 | +6.50 | -2.25 | +149.64 |
| 1 | 2 | +24.00 | +3.00 | -4.50 | -18.34 | -9.00 | -1.50 | -0.85 | +1.00 | -3.15 | -9.34 |
| 2 | 8 | +88.00 | +6.00 | -4.50 | -14.88 | +3.00 | -2.00 | -0.85 | +1.00 | -3.80 | +71.97 |
| 3 | 11 | +56.00 | +6.00 | -1.50 | -3.56 | -3.00 | -1.00 | -1.55 | +7.00 | -4.70 | +53.69 |

Highlights:
- t166 star bot 11 (seat 3)
- t176 star bot 2 (seat 1)
- t232 star bot 8 (seat 2)
- t241 star bot 2 (seat 1)
- t242 star bot 8 (seat 2)
- t256 star bot 5 (seat 0)
- t292 star bot 5 (seat 0)
- t303 star bot 8 (seat 2)
- t335 died bot 2 (seat 1) lives left 2
- t335 kill bot 5 (seat 0) → bot 2 (seat 1)
- t338 died bot 5 (seat 0) lives left 2
- t338 kill bot 11 (seat 3) → bot 5 (seat 0)
- t417 died bot 8 (seat 2) lives left 2
- t417 kill bot 11 (seat 3) → bot 8 (seat 2)
- t591 died bot 8 (seat 2) lives left 1
- t591 kill bot 2 (seat 1) → bot 8 (seat 2)
- t606 died bot 2 (seat 1) lives left 1
- t606 kill bot 5 (seat 0) → bot 2 (seat 1)
- t731 died bot 11 (seat 3) lives left 2
- t731 kill bot 8 (seat 2) → bot 11 (seat 3)
- t739 died bot 2 (seat 1) lives left 0
- t739 kill bot 8 (seat 2) → bot 2 (seat 1)
- t912 died bot 8 (seat 2) lives left 0
- t912 kill bot 5 (seat 0) → bot 8 (seat 2)
- later star pickups omitted (kept the first 8)
