# warm 3040 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.080e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 4 7 10 5 / 3 2 1 0 / 6 9 11 8

PPO: 0:0.178 1:0.089 2:0.167 3:-0.082 4:-0.011 5:0.097 6:0.061 7:0.033 8:0.096 9:0.126 10:0.172 11:0.112

Reward terms, mean per network seat: dense +96.38, taken_out -9.97, place +0.00, idle -0.50, star_denied -1.55, wasted -3.20, total +81.16, idle windows 1.0, shots 77.7, wasted 63.9, self hits 0.67.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 312574431  ended tick 1200

4/shield P3 27 (k1 s11 L1 d2) | 7/cloak P2 32 (k2 s12 L1 d2) | 10/pierce P4 26 (k2 s10 L0 d3) | 5/boost P1 49 (k3 s18 L2 d1)

m1 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P3 | 27 | 1 | 11 | 1 | 2 | 0 | 79 | 70 | 0 | 3 | True | 0 | 77.32 |
| 1 | 7 net 7 cloak | cloak | P2 | 32 | 2 | 12 | 1 | 2 | 0 | 44 | 38 | 0 | 3 | True | 1 | 98.03 |
| 2 | 10 net 10 pierce | pierce | P4 | 26 | 2 | 10 | 0 | 3 | 0 | 69 | 60 | 0 | 0 | False | 0 | 51.96 |
| 3 | 5 net 5 boost | boost | P1 | 49 | 3 | 18 | 2 | 1 | 0 | 76 | 64 | 0 | 2 | True | 0 | 156.09 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +88.00 | +3.00 | -3.00 | -6.68 | -3.00 | +0.00 | -2.00 | +4.50 | -3.50 | +77.32 |
| 1 | 7 | +96.00 | +6.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.95 | +7.50 | -1.90 | +98.03 |
| 2 | 10 | +80.00 | +6.00 | -4.50 | -17.34 | -9.00 | +0.00 | -1.20 | +1.00 | -3.00 | +51.96 |
| 3 | 5 | +144.00 | +9.00 | -2.50 | -3.56 | +9.00 | +0.00 | -1.65 | +5.00 | -3.20 | +156.09 |

Highlights:
- t96 star bot 10 (seat 2)
- t124 star bot 10 (seat 2)
- t182 star bot 5 (seat 3)
- t183 star bot 4 (seat 0)
- t187 star bot 10 (seat 2)
- t201 star bot 4 (seat 0)
- t210 star bot 5 (seat 3)
- t213 star bot 7 (seat 1)
- t334 died bot 10 (seat 2) lives left 2
- t334 kill bot 5 (seat 3) → bot 10 (seat 2)
- t400 died bot 7 (seat 1) lives left 2
- t400 kill bot 4 (seat 0) → bot 7 (seat 1)
- t407 died bot 4 (seat 0) lives left 2
- t407 kill bot 10 (seat 2) → bot 4 (seat 0)
- t529 died bot 5 (seat 3) lives left 2
- t529 kill bot 10 (seat 2) → bot 5 (seat 3)
- t615 died bot 10 (seat 2) lives left 1
- t615 kill bot 7 (seat 1) → bot 10 (seat 2)
- t789 died bot 10 (seat 2) lives left 0
- t789 kill bot 7 (seat 1) → bot 10 (seat 2)
- t893 died bot 7 (seat 1) lives left 1
- t893 kill bot 5 (seat 3) → bot 7 (seat 1)
- t1144 died bot 4 (seat 0) lives left 1
- t1144 kill bot 5 (seat 3) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 206982623  ended tick 1200

3/cloak P4 12 (k0 s5 L1 d2) | 2/pierce P3 25 (k1 s11 L0 d3) | 1/boost P1 51 (k1 s23 L1 d2) | 0/shield P2 30 (k4 s7 L2 d1)

m2 tally  kills=6 deaths=8 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P4 | 12 | 0 | 5 | 1 | 2 | 0 | 109 | 88 | 0 | 3 | True | 0 | 19.93 |
| 1 | 2 net 2 pierce | pierce | P3 | 25 | 1 | 11 | 0 | 3 | 2 | 69 | 57 | 3 | 0 | False | 1 | 64.41 |
| 2 | 1 net 1 boost | boost | P1 | 51 | 1 | 23 | 1 | 2 | 0 | 77 | 61 | 0 | 3 | True | 1 | 186.68 |
| 3 | 0 net 0 shield | shield | P2 | 30 | 4 | 7 | 2 | 1 | 0 | 82 | 65 | 0 | 2 | True | 6 | 62.74 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +40.00 | +0.00 | -3.50 | -7.12 | -9.00 | +0.00 | -2.05 | +6.00 | -4.40 | +19.93 |
| 1 | 2 | +88.00 | +3.00 | -6.00 | -12.64 | -3.00 | -0.50 | -1.60 | +0.00 | -2.85 | +64.41 |
| 2 | 1 | +184.00 | +3.00 | -3.50 | -7.12 | +9.00 | -0.50 | -1.15 | +6.00 | -3.05 | +186.68 |
| 3 | 0 | +56.00 | +12.00 | -2.50 | -3.56 | +3.00 | -3.00 | -1.95 | +6.00 | -3.25 | +62.74 |

Highlights:
- t160 star bot 1 (seat 2)
- t213 star bot 1 (seat 2)
- t240 star bot 2 (seat 1)
- t262 star bot 3 (seat 0)
- t266 star bot 1 (seat 2)
- t342 star bot 1 (seat 2)
- t351 star bot 3 (seat 0)
- t361 star bot 2 (seat 1)
- t436 died bot 1 (seat 2) lives left 2
- t436 kill bot 0 (seat 3) → bot 1 (seat 2)
- t486 died bot 3 (seat 0) lives left 2
- t486 kill bot 0 (seat 3) → bot 3 (seat 0)
- t739 died bot 2 (seat 1) lives left 2
- t739 kill bot 0 (seat 3) → bot 2 (seat 1)
- t881 died bot 1 (seat 2) lives left 1
- t881 kill bot 2 (seat 1) → bot 1 (seat 2)
- t910 died bot 2 (seat 1) lives left 1 (own_shell)
- t983 died bot 3 (seat 0) lives left 1
- t983 kill bot 0 (seat 3) → bot 3 (seat 0)
- t1024 died bot 2 (seat 1) lives left 0 (own_shell)
- t1030 died bot 0 (seat 3) lives left 2
- t1030 kill bot 1 (seat 2) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 3  seed 22111640  ended tick 1089

6/pierce P3 21 (k1 s9 L0 d3) | 9/boost P1 44 (k6 s12 L1 d2) | 11/cloak P4 12 (k0 s6 L0 d3) | 8/shield P2 27 (k1 s12 L0 d3)

m3 tally  kills=8 deaths=11 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 21 | 1 | 9 | 0 | 3 | 1 | 80 | 66 | 1 | 0 | False | 1 | 48.56 |
| 1 | 9 net 9 boost | boost | P1 | 44 | 6 | 12 | 1 | 2 | 1 | 95 | 76 | 2 | 1 | True | 1 | 113.23 |
| 2 | 11 net 11 cloak | cloak | P4 | 12 | 0 | 6 | 0 | 3 | 1 | 57 | 48 | 1 | 0 | False | 1 | 12.37 |
| 3 | 8 net 8 shield | shield | P2 | 27 | 1 | 12 | 0 | 3 | 0 | 95 | 74 | 1 | 0 | False | 0 | 82.61 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +72.00 | +3.00 | -4.50 | -15.84 | -3.00 | -0.50 | -1.30 | +2.00 | -3.30 | +48.56 |
| 1 | 9 | +96.00 | +18.00 | -4.00 | -7.12 | +9.00 | -0.50 | -1.35 | +7.00 | -3.80 | +113.23 |
| 2 | 11 | +48.00 | +0.00 | -4.50 | -20.18 | -9.00 | -0.50 | -1.05 | +2.00 | -2.40 | +12.37 |
| 3 | 8 | +96.00 | +3.00 | -5.00 | -11.34 | +3.00 | +0.00 | -1.35 | +2.00 | -3.70 | +82.61 |

Highlights:
- t70 star bot 8 (seat 3)
- t78 star bot 11 (seat 2)
- t80 star bot 8 (seat 3)
- t105 star bot 8 (seat 3)
- t107 star bot 11 (seat 2)
- t142 star bot 11 (seat 2)
- t168 star bot 6 (seat 0)
- t172 star bot 8 (seat 3)
- t174 died bot 6 (seat 0) lives left 2
- t174 kill bot 9 (seat 1) → bot 6 (seat 0)
- t292 died bot 11 (seat 2) lives left 2
- t292 kill bot 9 (seat 1) → bot 11 (seat 2)
- t364 died bot 9 (seat 1) lives left 2 (own_shell)
- t509 died bot 11 (seat 2) lives left 1
- t509 kill bot 8 (seat 3) → bot 11 (seat 2)
- t569 died bot 8 (seat 3) lives left 2
- t569 kill bot 9 (seat 1) → bot 8 (seat 3)
- t572 died bot 6 (seat 0) lives left 1 (own_shell)
- t647 died bot 11 (seat 2) lives left 0 (own_shell)
- t770 died bot 9 (seat 1) lives left 1
- t770 kill bot 6 (seat 0) → bot 9 (seat 1)
- t827 died bot 8 (seat 3) lives left 1
- t827 kill bot 9 (seat 1) → bot 8 (seat 3)
- t864 died bot 6 (seat 0) lives left 0
- t864 kill bot 9 (seat 1) → bot 6 (seat 0)
- t1089 died bot 8 (seat 3) lives left 0
- t1089 kill bot 9 (seat 1) → bot 8 (seat 3)
- later star pickups omitted (kept the first 8)
