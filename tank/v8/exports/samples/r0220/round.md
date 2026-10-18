# warm 220 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.400e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 9 4 11 2 / 10 5 8 3 / 6 1 7 0

PPO: 0:0.046 1:0.006 2:0.045 3:0.073 4:-0.076 5:-0.010 6:-0.004 7:-0.048 8:-0.041 9:0.024 10:0.009 11:-0.034

Reward terms, mean per network seat: dense +22.58, taken_out -3.62, place +0.00, idle -4.71, star_denied -0.35, wasted -4.17, total +9.74, idle windows 9.4, shots 91.2, wasted 83.4, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 413125675  ended tick 1200

9/boost P4 0 (k0 s0 L0 d3) | 4/shield P2 15 (k1 s4 L2 d1) | 11/cloak P3 10 (k2 s0 L2 d1) | 2/pierce P1 22 (k2 s6 L2 d1)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 94 | 90 | 0 | 0 | False | 13 | -35.58 |
| 1 | 4 net 4 shield | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 70 | 60 | 1 | 3 | True | 9 | 26.64 |
| 2 | 11 net 11 cloak | cloak | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 92 | 76 | 1 | 3 | True | 12 | -10.86 |
| 3 | 2 net 2 pierce | pierce | P1 | 22 | 2 | 6 | 2 | 1 | 1 | 100 | 86 | 1 | 3 | True | 6 | 54.94 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +0.00 | +0.00 | -4.50 | -11.58 | -9.00 | -6.50 | -0.50 | +1.00 | -4.50 | -35.58 |
| 1 | 4 | +32.00 | +3.00 | -2.00 | -3.56 | +3.00 | -4.50 | -0.30 | +2.00 | -3.00 | +26.64 |
| 2 | 11 | +0.00 | +6.00 | -1.50 | -3.56 | -3.00 | -6.00 | -0.50 | +1.50 | -3.80 | -10.86 |
| 3 | 2 | +48.00 | +6.00 | -1.50 | -3.56 | +9.00 | -3.00 | -0.20 | +4.50 | -4.30 | +54.94 |

Highlights:
- t260 star bot 2 (seat 3)
- t261 died bot 9 (seat 0) lives left 2
- t261 kill bot 2 (seat 3) → bot 9 (seat 0)
- t321 star bot 2 (seat 3)
- t399 star bot 2 (seat 3)
- t480 star bot 2 (seat 3)
- t497 star bot 4 (seat 1)
- t506 star bot 4 (seat 1)
- t552 star bot 4 (seat 1)
- t595 star bot 2 (seat 3)
- t675 died bot 2 (seat 3) lives left 2 (own_shell)
- t766 died bot 9 (seat 0) lives left 1
- t766 kill bot 11 (seat 2) → bot 9 (seat 0)
- t955 died bot 4 (seat 1) lives left 2
- t955 kill bot 11 (seat 2) → bot 4 (seat 1)
- t1044 died bot 11 (seat 2) lives left 2
- t1044 kill bot 2 (seat 3) → bot 11 (seat 2)
- t1077 died bot 9 (seat 0) lives left 0
- t1077 kill bot 4 (seat 1) → bot 9 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 138044703  ended tick 1200

10/pierce P3 9 (k1 s0 L3 d0) | 5/boost P1 16 (k0 s6 L2 d1) | 8/shield P4 9 (k1 s0 L3 d0) | 3/cloak P2 16 (k0 s6 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 88 | 83 | 0 | 1 | True | 16 | -11.75 |
| 1 | 5 net 5 boost | boost | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 100 | 94 | 0 | 1 | True | 7 | 41.94 |
| 2 | 8 net 8 shield | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 97 | 93 | 0 | 1 | True | 11 | -10.25 |
| 3 | 3 net 3 cloak | cloak | P2 | 16 | 0 | 6 | 2 | 1 | 0 | 84 | 78 | 0 | 1 | True | 11 | 43.24 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +0.00 | +3.00 | -1.00 | +0.00 | -6.00 | -8.00 | -0.60 | +5.00 | -4.15 | -11.75 |
| 1 | 5 | +48.00 | +0.00 | -2.50 | -3.56 | +6.00 | -3.50 | -0.30 | +2.50 | -4.70 | +41.94 |
| 2 | 8 | +0.00 | +3.00 | -1.00 | +0.00 | -6.00 | -5.50 | -0.60 | +4.50 | -4.65 | -10.25 |
| 3 | 3 | +48.00 | +0.00 | -2.50 | -3.56 | +6.00 | -5.50 | -0.30 | +5.00 | -3.90 | +43.24 |

Highlights:
- t229 star bot 3 (seat 3)
- t248 star bot 3 (seat 3)
- t261 star bot 3 (seat 3)
- t383 star bot 3 (seat 3)
- t425 star bot 3 (seat 3)
- t433 star bot 5 (seat 1)
- t466 star bot 3 (seat 3)
- t496 died bot 3 (seat 3) lives left 2
- t496 kill bot 10 (seat 0) → bot 3 (seat 3)
- t574 star bot 5 (seat 1)
- t775 died bot 5 (seat 1) lives left 2
- t775 kill bot 8 (seat 2) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 956050870  ended tick 1200

6/pierce P3 7 (k1 s0 L2 d1) | 1/boost P1 15 (k1 s3 L3 d0) | 7/cloak P4 4 (k0 s1 L1 d2) | 0/shield P2 14 (k2 s2 L2 d1)

m3 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 84 | 78 | 0 | 2 | True | 4 | -8.76 |
| 1 | 1 net 1 boost | boost | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 103 | 94 | 0 | 3 | True | 5 | 34.65 |
| 2 | 7 net 7 cloak | cloak | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 91 | 86 | 2 | 3 | True | 13 | -20.93 |
| 3 | 0 net 0 shield | shield | P2 | 14 | 2 | 2 | 2 | 1 | 0 | 92 | 83 | 0 | 2 | True | 6 | 13.59 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +0.00 | +3.00 | -2.50 | -3.56 | -3.00 | -2.00 | -0.30 | +3.50 | -3.90 | -8.76 |
| 1 | 1 | +24.00 | +3.00 | -0.50 | +0.00 | +9.00 | -2.50 | -0.15 | +6.50 | -4.70 | +34.65 |
| 2 | 7 | +8.00 | +0.00 | -3.00 | -6.88 | -9.00 | -6.50 | -0.25 | +1.00 | -4.30 | -20.93 |
| 3 | 0 | +16.00 | +6.00 | -2.50 | -3.56 | +3.00 | -3.00 | -0.20 | +2.00 | -4.15 | +13.59 |

Highlights:
- t223 star bot 0 (seat 3)
- t467 star bot 7 (seat 2)
- t577 died bot 7 (seat 2) lives left 2
- t577 kill bot 0 (seat 3) → bot 7 (seat 2)
- t602 star bot 0 (seat 3)
- t658 died bot 0 (seat 3) lives left 2
- t658 kill bot 6 (seat 0) → bot 0 (seat 3)
- t707 star bot 1 (seat 1)
- t922 star bot 1 (seat 1)
- t952 star bot 1 (seat 1)
- t995 died bot 6 (seat 0) lives left 2
- t995 kill bot 0 (seat 3) → bot 6 (seat 0)
- t1134 died bot 7 (seat 2) lives left 1
- t1134 kill bot 1 (seat 1) → bot 7 (seat 2)
