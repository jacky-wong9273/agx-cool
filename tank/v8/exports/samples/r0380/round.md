# warm 380 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.600e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 11 1 4 2 / 5 0 6 7 / 10 9 3 8

PPO: 0:0.026 1:0.012 2:0.018 3:0.049 4:0.178 5:0.034 6:0.178 7:-0.129 8:-0.059 9:-0.035 10:0.144 11:0.021

Reward terms, mean per network seat: dense +38.54, taken_out -4.56, place +0.00, idle -2.83, star_denied -0.59, wasted -3.92, total +26.64, idle windows 5.7, shots 88.2, wasted 78.3, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 445024812  ended tick 1200

11/cloak P4 6 (k0 s1 L2 d1) | 1/boost P2 20 (k0 s7 L3 d0) | 4/shield P1 23 (k1 s7 L3 d0) | 2/pierce P3 15 (k1 s4 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 90 | 84 | 0 | 2 | True | 5 | -8.16 |
| 1 | 1 net 1 boost | boost | P2 | 20 | 0 | 7 | 3 | 0 | 0 | 94 | 87 | 0 | 1 | True | 5 | 55.55 |
| 2 | 4 net 4 shield | shield | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 68 | 64 | 0 | 1 | True | 9 | 63.70 |
| 3 | 2 net 2 pierce | pierce | P3 | 15 | 1 | 4 | 2 | 1 | 0 | 101 | 92 | 0 | 3 | True | 5 | 25.09 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +8.00 | +0.00 | -2.50 | -3.56 | -9.00 | -2.50 | -0.90 | +6.50 | -4.20 | -8.16 |
| 1 | 1 | +56.00 | +0.00 | -2.50 | +0.00 | +3.00 | -2.50 | -0.60 | +6.50 | -4.35 | +55.55 |
| 2 | 4 | +56.00 | +3.00 | -1.50 | +0.00 | +9.00 | -4.50 | -0.60 | +5.50 | -3.20 | +63.70 |
| 3 | 2 | +32.00 | +3.00 | -1.50 | -3.56 | -3.00 | -2.50 | -0.75 | +6.00 | -4.60 | +25.09 |

Highlights:
- t273 star bot 1 (seat 1)
- t455 star bot 2 (seat 3)
- t480 star bot 11 (seat 0)
- t505 star bot 2 (seat 3)
- t547 star bot 4 (seat 2)
- t555 star bot 2 (seat 3)
- t624 star bot 4 (seat 2)
- t635 star bot 4 (seat 2)
- t685 died bot 2 (seat 3) lives left 2
- t685 kill bot 4 (seat 2) → bot 2 (seat 3)
- t1000 died bot 11 (seat 0) lives left 2
- t1000 kill bot 2 (seat 3) → bot 11 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 140969678  ended tick 1200

5/boost P1 24 (k4 s4 L2 d1) | 0/shield P4 8 (k0 s2 L2 d1) | 6/pierce P3 13 (k1 s5 L0 d3) | 7/cloak P2 14 (k0 s5 L2 d1)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 24 | 4 | 4 | 2 | 1 | 0 | 103 | 90 | 0 | 3 | True | 3 | 43.34 |
| 1 | 0 net 0 shield | shield | P4 | 8 | 0 | 2 | 2 | 1 | 0 | 84 | 73 | 1 | 3 | True | 10 | -2.91 |
| 2 | 6 net 6 pierce | pierce | P3 | 13 | 1 | 5 | 0 | 3 | 1 | 65 | 57 | 2 | 0 | False | 2 | 15.83 |
| 3 | 7 net 7 cloak | cloak | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 93 | 81 | 0 | 2 | True | 2 | 37.84 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +32.00 | +12.00 | -2.50 | -3.56 | +9.00 | -1.50 | -0.60 | +3.00 | -4.50 | +43.34 |
| 1 | 0 | +16.00 | +0.00 | -2.00 | -3.56 | -9.00 | -5.00 | -0.70 | +5.00 | -3.65 | -2.91 |
| 2 | 6 | +40.00 | +3.00 | -4.50 | -15.52 | -3.00 | -1.00 | -0.30 | +0.00 | -2.85 | +15.83 |
| 3 | 7 | +40.00 | +0.00 | -2.00 | -3.56 | +3.00 | -1.00 | -0.55 | +6.00 | -4.05 | +37.84 |

Highlights:
- t216 star bot 6 (seat 2)
- t339 star bot 6 (seat 2)
- t370 star bot 0 (seat 1)
- t386 star bot 6 (seat 2)
- t444 star bot 6 (seat 2)
- t450 died bot 5 (seat 0) lives left 2
- t450 kill bot 6 (seat 2) → bot 5 (seat 0)
- t472 star bot 7 (seat 3)
- t511 star bot 7 (seat 3)
- t549 died bot 6 (seat 2) lives left 2
- t549 kill bot 5 (seat 0) → bot 6 (seat 2)
- t588 star bot 7 (seat 3)
- t775 died bot 7 (seat 3) lives left 2
- t775 kill bot 5 (seat 0) → bot 7 (seat 3)
- t804 died bot 6 (seat 2) lives left 1 (own_shell)
- t842 died bot 0 (seat 1) lives left 2
- t842 kill bot 5 (seat 0) → bot 0 (seat 1)
- t880 died bot 6 (seat 2) lives left 0
- t880 kill bot 5 (seat 0) → bot 6 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 146058832  ended tick 1200

10/pierce P1 25 (k1 s9 L2 d1) | 9/boost P3 10 (k2 s0 L2 d1) | 3/cloak P2 13 (k3 s1 L1 d2) | 8/shield P4 10 (k0 s4 L1 d2)

m3 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 95 | 79 | 0 | 1 | True | 4 | 77.24 |
| 1 | 9 net 9 boost | boost | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 96 | 85 | 0 | 1 | True | 4 | -7.01 |
| 2 | 3 net 3 cloak | cloak | P2 | 13 | 3 | 1 | 1 | 2 | 0 | 89 | 74 | 0 | 3 | True | 11 | 5.03 |
| 3 | 8 net 8 shield | shield | P4 | 10 | 0 | 4 | 1 | 2 | 0 | 80 | 74 | 1 | 2 | True | 8 | 14.18 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +72.00 | +3.00 | -2.50 | -3.56 | +9.00 | -2.00 | -0.25 | +5.50 | -3.95 | +77.24 |
| 1 | 9 | +0.00 | +6.00 | -2.50 | -3.56 | -6.00 | -2.00 | -0.70 | +6.00 | -4.25 | -7.01 |
| 2 | 3 | +8.00 | +9.00 | -3.00 | -7.12 | +3.00 | -5.50 | -0.65 | +5.00 | -3.70 | +5.03 |
| 3 | 8 | +32.00 | +0.00 | -3.50 | -7.12 | -6.00 | -4.00 | -0.50 | +7.00 | -3.70 | +14.18 |

Highlights:
- t191 star bot 10 (seat 0)
- t254 star bot 8 (seat 3)
- t259 star bot 10 (seat 0)
- t285 star bot 10 (seat 0)
- t313 star bot 8 (seat 3)
- t341 star bot 8 (seat 3)
- t430 star bot 10 (seat 0)
- t526 star bot 10 (seat 0)
- t549 died bot 9 (seat 1) lives left 2
- t549 kill bot 3 (seat 2) → bot 9 (seat 1)
- t559 died bot 8 (seat 3) lives left 2
- t559 kill bot 10 (seat 0) → bot 8 (seat 3)
- t614 died bot 3 (seat 2) lives left 2
- t614 kill bot 9 (seat 1) → bot 3 (seat 2)
- t808 died bot 8 (seat 3) lives left 1
- t808 kill bot 3 (seat 2) → bot 8 (seat 3)
- t895 died bot 10 (seat 0) lives left 2
- t895 kill bot 3 (seat 2) → bot 10 (seat 0)
- t975 died bot 3 (seat 2) lives left 1
- t975 kill bot 9 (seat 1) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
