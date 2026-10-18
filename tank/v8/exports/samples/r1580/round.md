# warm 1580 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.160e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 8 1 10 3 / 11 4 5 6 / 9 0 7 2

PPO: 0:0.267 1:0.461 2:-0.018 3:0.234 4:0.098 5:0.016 6:0.236 7:0.107 8:0.029 9:0.148 10:-0.083 11:0.192

Reward terms, mean per network seat: dense +80.58, taken_out -7.75, place +0.00, idle -0.46, star_denied -1.31, wasted -3.02, total +68.05, idle windows 0.9, shots 68.4, wasted 60.3, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 660086061  ended tick 1200

8/shield P4 15 (k1 s4 L2 d1) | 1/boost P3 24 (k0 s12 L0 d3) | 10/pierce P2 26 (k2 s8 L2 d1) | 3/cloak P1 41 (k3 s15 L1 d2)

m1 tally  kills=6 deaths=7 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P4 | 15 | 1 | 4 | 2 | 1 | 0 | 104 | 96 | 0 | 2 | True | 3 | 17.89 |
| 1 | 1 net 1 boost | boost | P3 | 24 | 0 | 12 | 0 | 3 | 1 | 65 | 59 | 1 | 0 | False | 0 | 66.84 |
| 2 | 10 net 10 pierce | pierce | P2 | 26 | 2 | 8 | 2 | 1 | 0 | 83 | 78 | 0 | 3 | True | 2 | 66.33 |
| 3 | 3 net 3 cloak | cloak | P1 | 41 | 3 | 15 | 1 | 2 | 0 | 94 | 82 | 0 | 2 | True | 1 | 127.58 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +32.00 | +3.00 | -2.00 | -3.56 | -9.00 | -1.50 | -1.75 | +5.50 | -4.80 | +17.89 |
| 1 | 1 | +96.00 | +0.00 | -5.00 | -17.36 | -3.00 | +0.00 | -0.85 | +0.00 | -2.95 | +66.84 |
| 2 | 10 | +64.00 | +6.00 | -1.50 | -3.22 | +3.00 | -1.00 | -1.55 | +4.50 | -3.90 | +66.33 |
| 3 | 3 | +120.00 | +9.00 | -3.50 | -7.12 | +9.00 | -0.50 | -1.20 | +6.00 | -4.10 | +127.58 |

Highlights:
- t68 star bot 8 (seat 0)
- t83 star bot 3 (seat 3)
- t117 died bot 1 (seat 1) lives left 2
- t117 kill bot 3 (seat 3) → bot 1 (seat 1)
- t118 star bot 3 (seat 3)
- t138 star bot 3 (seat 3)
- t215 star bot 1 (seat 1)
- t215 star bot 3 (seat 3)
- t248 star bot 8 (seat 0)
- t274 star bot 1 (seat 1)
- t312 died bot 8 (seat 0) lives left 2
- t312 kill bot 3 (seat 3) → bot 8 (seat 0)
- t407 died bot 3 (seat 3) lives left 2
- t407 kill bot 10 (seat 2) → bot 3 (seat 3)
- t430 died bot 1 (seat 1) lives left 1
- t430 kill bot 10 (seat 2) → bot 1 (seat 1)
- t788 died bot 1 (seat 1) lives left 0 (own_shell)
- t940 died bot 3 (seat 3) lives left 1
- t940 kill bot 8 (seat 0) → bot 3 (seat 3)
- t1139 died bot 10 (seat 2) lives left 2
- t1139 kill bot 3 (seat 3) → bot 10 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 105498633  ended tick 1083

11/cloak P4 13 (k1 s5 L0 d3) | 4/shield P2 31 (k5 s7 L1 d2) | 5/boost P1 32 (k2 s13 L0 d3) | 6/pierce P3 20 (k2 s7 L0 d3)

m2 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P4 | 13 | 1 | 5 | 0 | 3 | 0 | 48 | 41 | 0 | 0 | False | 0 | 7.30 |
| 1 | 4 net 4 shield | shield | P2 | 31 | 5 | 7 | 1 | 2 | 0 | 86 | 65 | 1 | 2 | True | 1 | 63.38 |
| 2 | 5 net 5 boost | boost | P1 | 32 | 2 | 13 | 0 | 3 | 0 | 97 | 80 | 0 | 0 | False | 0 | 98.09 |
| 3 | 6 net 6 pierce | pierce | P3 | 20 | 2 | 7 | 0 | 3 | 1 | 69 | 55 | 1 | 0 | False | 0 | 33.49 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +40.00 | +3.00 | -4.50 | -19.20 | -9.00 | +0.00 | -0.95 | +0.00 | -2.05 | +7.30 |
| 1 | 4 | +56.00 | +15.00 | -3.50 | -7.12 | +3.00 | -0.50 | -1.25 | +5.00 | -3.25 | +63.38 |
| 2 | 5 | +104.00 | +6.00 | -4.50 | -11.46 | +9.00 | +0.00 | -0.95 | +0.00 | -4.00 | +98.09 |
| 3 | 6 | +56.00 | +6.00 | -4.50 | -17.36 | -3.00 | +0.00 | -0.90 | +0.00 | -2.75 | +33.49 |

Highlights:
- t75 star bot 5 (seat 2)
- t101 star bot 11 (seat 0)
- t105 star bot 5 (seat 2)
- t133 star bot 6 (seat 3)
- t149 star bot 4 (seat 1)
- t163 star bot 5 (seat 2)
- t202 star bot 6 (seat 3)
- t211 star bot 6 (seat 3)
- t235 died bot 5 (seat 2) lives left 2
- t235 kill bot 6 (seat 3) → bot 5 (seat 2)
- t297 died bot 11 (seat 0) lives left 2
- t297 kill bot 5 (seat 2) → bot 11 (seat 0)
- t342 died bot 4 (seat 1) lives left 2
- t342 kill bot 11 (seat 0) → bot 4 (seat 1)
- t407 died bot 6 (seat 3) lives left 2 (own_shell)
- t482 died bot 11 (seat 0) lives left 1
- t482 kill bot 6 (seat 3) → bot 11 (seat 0)
- t502 died bot 5 (seat 2) lives left 1
- t502 kill bot 4 (seat 1) → bot 5 (seat 2)
- t587 died bot 6 (seat 3) lives left 1
- t587 kill bot 4 (seat 1) → bot 6 (seat 3)
- t696 died bot 11 (seat 0) lives left 0
- t696 kill bot 4 (seat 1) → bot 11 (seat 0)
- t788 died bot 6 (seat 3) lives left 0
- t788 kill bot 4 (seat 1) → bot 6 (seat 3)
- t790 died bot 4 (seat 1) lives left 1
- t790 kill bot 5 (seat 2) → bot 4 (seat 1)
- t1083 died bot 5 (seat 2) lives left 0
- t1083 kill bot 4 (seat 1) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 964822538  ended tick 1200

9/boost P1 40 (k2 s14 L3 d0) | 0/shield P3 22 (k0 s8 L3 d0) | 7/cloak P4 22 (k0 s9 L2 d1) | 2/pierce P2 26 (k0 s11 L2 d1)

m3 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P1 | 40 | 2 | 14 | 3 | 0 | 0 | 102 | 97 | 0 | 3 | True | 1 | 127.25 |
| 1 | 0 net 0 shield | shield | P3 | 22 | 0 | 8 | 3 | 0 | 0 | 21 | 20 | 0 | 2 | True | 1 | 59.30 |
| 2 | 7 net 7 cloak | cloak | P4 | 22 | 0 | 9 | 2 | 1 | 0 | 31 | 31 | 0 | 3 | True | 1 | 62.24 |
| 3 | 2 net 2 pierce | pierce | P2 | 26 | 0 | 11 | 2 | 1 | 0 | 21 | 20 | 0 | 3 | True | 1 | 86.95 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +112.00 | +6.00 | +0.00 | +0.00 | +9.00 | -0.50 | -1.40 | +7.00 | -4.85 | +127.25 |
| 1 | 0 | +64.00 | +0.00 | -0.50 | +0.00 | -6.00 | -0.50 | -1.70 | +5.00 | -1.00 | +59.30 |
| 2 | 7 | +72.00 | +0.00 | -1.50 | -3.56 | -6.00 | -0.50 | -1.65 | +5.00 | -1.55 | +62.24 |
| 3 | 2 | +88.00 | +0.00 | -1.50 | -3.00 | +3.00 | -0.50 | -1.55 | +3.50 | -1.00 | +86.95 |

Highlights:
- t143 star bot 0 (seat 1)
- t201 star bot 0 (seat 1)
- t215 star bot 0 (seat 1)
- t253 star bot 9 (seat 0)
- t256 star bot 2 (seat 3)
- t292 star bot 0 (seat 1)
- t314 star bot 9 (seat 0)
- t322 star bot 0 (seat 1)
- t778 died bot 7 (seat 2) lives left 2
- t778 kill bot 9 (seat 0) → bot 7 (seat 2)
- t1150 died bot 2 (seat 3) lives left 2
- t1150 kill bot 9 (seat 0) → bot 2 (seat 3)
- later star pickups omitted (kept the first 8)
