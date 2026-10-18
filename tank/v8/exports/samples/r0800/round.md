# warm 800 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.600e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 11 9 8 2 / 10 3 1 0 / 6 5 7 4

PPO: 0:0.063 1:-0.027 2:0.231 3:-0.008 4:-0.004 5:-0.018 6:0.181 7:0.012 8:-0.060 9:0.521 10:-0.003 11:0.253

Reward terms, mean per network seat: dense +71.75, taken_out -11.20, place +0.00, idle -0.46, star_denied -1.09, wasted -3.06, total +55.95, idle windows 0.9, shots 72.3, wasted 61.2, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 128074589  ended tick 1200

11/cloak P3 24 (k2 s9 L0 d3) | 9/boost P4 13 (k1 s5 L0 d3) | 8/shield P2 25 (k1 s10 L1 d2) | 2/pierce P1 33 (k3 s10 L2 d1)

m1 tally  kills=7 deaths=9 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P3 | 24 | 2 | 9 | 0 | 3 | 0 | 82 | 64 | 0 | 0 | False | 1 | 51.56 |
| 1 | 9 net 9 boost | boost | P4 | 13 | 1 | 5 | 0 | 3 | 0 | 61 | 52 | 0 | 0 | False | 2 | 6.00 |
| 2 | 8 net 8 shield | shield | P2 | 25 | 1 | 10 | 1 | 2 | 2 | 77 | 70 | 2 | 3 | True | 0 | 76.68 |
| 3 | 2 net 2 pierce | pierce | P1 | 33 | 3 | 10 | 2 | 1 | 0 | 93 | 80 | 0 | 2 | True | 0 | 92.24 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +72.00 | +6.00 | -4.50 | -14.14 | -3.00 | -0.50 | -1.10 | +0.00 | -3.20 | +51.56 |
| 1 | 9 | +40.00 | +3.00 | -4.50 | -19.00 | -9.00 | -1.00 | -0.90 | +0.00 | -2.60 | +6.00 |
| 2 | 8 | +80.00 | +3.00 | -3.00 | -7.12 | +3.00 | +0.00 | -1.20 | +5.50 | -3.50 | +76.68 |
| 3 | 2 | +80.00 | +9.00 | -2.00 | -3.56 | +9.00 | +0.00 | -1.20 | +5.00 | -4.00 | +92.24 |

Highlights:
- t64 star bot 8 (seat 2)
- t101 star bot 2 (seat 3)
- t107 star bot 8 (seat 2)
- t135 star bot 11 (seat 0)
- t160 star bot 11 (seat 0)
- t227 star bot 11 (seat 0)
- t253 star bot 11 (seat 0)
- t264 star bot 8 (seat 2)
- t332 died bot 2 (seat 3) lives left 2
- t332 kill bot 11 (seat 0) → bot 2 (seat 3)
- t382 died bot 11 (seat 0) lives left 2
- t382 kill bot 9 (seat 1) → bot 11 (seat 0)
- t415 died bot 9 (seat 1) lives left 2
- t415 kill bot 2 (seat 3) → bot 9 (seat 1)
- t433 died bot 8 (seat 2) lives left 2 (own_shell)
- t605 died bot 9 (seat 1) lives left 1
- t605 kill bot 11 (seat 0) → bot 9 (seat 1)
- t677 died bot 11 (seat 0) lives left 1
- t677 kill bot 8 (seat 2) → bot 11 (seat 0)
- t706 died bot 9 (seat 1) lives left 0
- t706 kill bot 2 (seat 3) → bot 9 (seat 1)
- t949 died bot 11 (seat 0) lives left 0
- t949 kill bot 2 (seat 3) → bot 11 (seat 0)
- t976 died bot 8 (seat 2) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)

## Match 2  seed 121006626  ended tick 1033

10/pierce P2 26 (k4 s7 L0 d3) | 3/cloak P3 23 (k3 s6 L1 d2) | 1/boost P1 28 (k2 s11 L0 d3) | 0/shield P4 22 (k2 s8 L0 d3)

m2 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P2 | 26 | 4 | 7 | 0 | 3 | 0 | 56 | 48 | 0 | 0 | False | 1 | 46.11 |
| 1 | 3 net 3 cloak | cloak | P3 | 23 | 3 | 6 | 1 | 2 | 0 | 71 | 58 | 0 | 3 | True | 1 | 44.68 |
| 2 | 1 net 1 boost | boost | P1 | 28 | 2 | 11 | 0 | 3 | 0 | 87 | 75 | 0 | 0 | False | 1 | 80.08 |
| 3 | 0 net 0 shield | shield | P4 | 22 | 2 | 8 | 0 | 3 | 0 | 89 | 76 | 0 | 0 | False | 1 | 38.54 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +56.00 | +12.00 | -4.50 | -16.64 | +3.00 | -0.50 | -0.85 | +0.00 | -2.40 | +46.11 |
| 1 | 3 | +48.00 | +9.00 | -3.00 | -7.12 | -3.00 | -0.50 | -1.30 | +5.50 | -2.90 | +44.68 |
| 2 | 1 | +88.00 | +6.00 | -4.50 | -13.12 | +9.00 | -0.50 | -1.05 | +0.00 | -3.75 | +80.08 |
| 3 | 0 | +64.00 | +6.00 | -4.50 | -12.46 | -9.00 | -0.50 | -1.20 | +0.00 | -3.80 | +38.54 |

Highlights:
- t89 star bot 0 (seat 3)
- t139 star bot 10 (seat 0)
- t150 star bot 1 (seat 2)
- t210 star bot 10 (seat 0)
- t212 star bot 0 (seat 3)
- t216 star bot 1 (seat 2)
- t242 died bot 3 (seat 1) lives left 2
- t242 kill bot 10 (seat 0) → bot 3 (seat 1)
- t257 star bot 1 (seat 2)
- t258 star bot 10 (seat 0)
- t284 died bot 0 (seat 3) lives left 2
- t284 kill bot 10 (seat 0) → bot 0 (seat 3)
- t299 died bot 1 (seat 2) lives left 2
- t299 kill bot 10 (seat 0) → bot 1 (seat 2)
- t340 died bot 10 (seat 0) lives left 2
- t340 kill bot 0 (seat 3) → bot 10 (seat 0)
- t524 died bot 10 (seat 0) lives left 1
- t524 kill bot 3 (seat 1) → bot 10 (seat 0)
- t666 died bot 0 (seat 3) lives left 1
- t666 kill bot 10 (seat 0) → bot 0 (seat 3)
- t685 died bot 1 (seat 2) lives left 1
- t685 kill bot 3 (seat 1) → bot 1 (seat 2)
- t824 died bot 10 (seat 0) lives left 0
- t824 kill bot 1 (seat 2) → bot 10 (seat 0)
- t895 died bot 3 (seat 1) lives left 1
- t895 kill bot 1 (seat 2) → bot 3 (seat 1)
- t1000 died bot 1 (seat 2) lives left 0
- t1000 kill bot 0 (seat 3) → bot 1 (seat 2)
- t1033 died bot 0 (seat 3) lives left 0
- t1033 kill bot 3 (seat 1) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 3  seed 501587427  ended tick 1200

6/pierce P4 10 (k0 s5 L0 d3) | 5/boost P2 31 (k1 s13 L1 d2) | 7/cloak P3 26 (k4 s7 L0 d3) | 4/shield P1 31 (k3 s9 L2 d1)

m3 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P4 | 10 | 0 | 5 | 0 | 3 | 0 | 61 | 52 | 0 | 0 | False | 1 | 4.75 |
| 1 | 5 net 5 boost | boost | P2 | 31 | 1 | 13 | 1 | 2 | 0 | 24 | 20 | 1 | 2 | True | 1 | 105.33 |
| 2 | 7 net 7 cloak | cloak | P3 | 26 | 4 | 7 | 0 | 3 | 1 | 73 | 61 | 2 | 0 | False | 1 | 43.15 |
| 3 | 4 net 4 shield | shield | P1 | 31 | 3 | 9 | 2 | 1 | 0 | 94 | 78 | 0 | 3 | True | 1 | 82.29 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +40.00 | +0.00 | -4.50 | -17.80 | -9.00 | -0.50 | -0.85 | +0.00 | -2.60 | +4.75 |
| 1 | 5 | +104.00 | +3.00 | -3.50 | -7.12 | +6.00 | -0.50 | -1.05 | +5.50 | -1.00 | +105.33 |
| 2 | 7 | +56.00 | +12.00 | -4.50 | -12.70 | -3.00 | -0.50 | -1.10 | +0.00 | -3.05 | +43.15 |
| 3 | 4 | +72.00 | +9.00 | -1.50 | -3.56 | +6.00 | -0.50 | -1.25 | +6.00 | -3.90 | +82.29 |

Highlights:
- t114 star bot 6 (seat 0)
- t145 star bot 5 (seat 1)
- t145 star bot 4 (seat 3)
- t155 star bot 5 (seat 1)
- t174 star bot 7 (seat 2)
- t202 star bot 7 (seat 2)
- t209 star bot 5 (seat 1)
- t227 star bot 6 (seat 0)
- t228 died bot 5 (seat 1) lives left 2
- t228 kill bot 7 (seat 2) → bot 5 (seat 1)
- t235 died bot 6 (seat 0) lives left 2
- t235 kill bot 7 (seat 2) → bot 6 (seat 0)
- t450 died bot 5 (seat 1) lives left 1
- t450 kill bot 4 (seat 3) → bot 5 (seat 1)
- t500 died bot 7 (seat 2) lives left 2 (own_shell)
- t557 died bot 4 (seat 3) lives left 2
- t557 kill bot 7 (seat 2) → bot 4 (seat 3)
- t645 died bot 6 (seat 0) lives left 1
- t645 kill bot 7 (seat 2) → bot 6 (seat 0)
- t647 died bot 7 (seat 2) lives left 1
- t647 kill bot 5 (seat 1) → bot 7 (seat 2)
- t766 died bot 6 (seat 0) lives left 0
- t766 kill bot 4 (seat 3) → bot 6 (seat 0)
- t1021 died bot 7 (seat 2) lives left 0
- t1021 kill bot 4 (seat 3) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)
