# warm 540 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.080e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 2 5 0 3 / 11 4 10 1 / 9 7 8 6

PPO: 0:0.155 1:0.145 2:0.065 3:0.210 4:0.084 5:0.116 6:0.123 7:0.172 8:0.024 9:-0.078 10:0.022 11:0.090

Reward terms, mean per network seat: dense +64.08, taken_out -6.34, place +0.00, idle -0.75, star_denied -1.06, wasted -3.65, total +52.28, idle windows 1.5, shots 83.8, wasted 73.0, self hits 0.75.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 13831640  ended tick 1200

2/pierce P2 18 (k2 s4 L2 d1) | 5/boost P3 17 (k1 s4 L3 d0) | 0/shield P1 34 (k0 s14 L3 d0) | 3/cloak P4 10 (k0 s5 L0 d3)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P2 | 18 | 2 | 4 | 2 | 1 | 1 | 105 | 93 | 2 | 1 | True | 3 | 31.64 |
| 1 | 5 net 5 boost | boost | P3 | 17 | 1 | 4 | 3 | 0 | 0 | 104 | 96 | 0 | 2 | True | 1 | 28.55 |
| 2 | 0 net 0 shield | shield | P1 | 34 | 0 | 14 | 3 | 0 | 0 | 45 | 41 | 0 | 1 | True | 1 | 123.80 |
| 3 | 3 net 3 cloak | cloak | P4 | 10 | 0 | 5 | 0 | 3 | 0 | 73 | 66 | 0 | 0 | False | 1 | 10.12 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +32.00 | +6.00 | -2.50 | -3.56 | +3.00 | -1.50 | -1.15 | +4.00 | -4.65 | +31.64 |
| 1 | 5 | +32.00 | +3.00 | -0.50 | +0.00 | -3.00 | -0.50 | -1.15 | +3.50 | -4.80 | +28.55 |
| 2 | 0 | +112.00 | +0.00 | -1.00 | +0.00 | +9.00 | -0.50 | -0.65 | +7.00 | -2.05 | +123.80 |
| 3 | 3 | +40.00 | +0.00 | -4.50 | -12.68 | -9.00 | -0.50 | -0.90 | +1.00 | -3.30 | +10.12 |

Highlights:
- t139 star bot 3 (seat 3)
- t173 star bot 3 (seat 3)
- t196 star bot 5 (seat 1)
- t205 star bot 5 (seat 1)
- t363 star bot 0 (seat 2)
- t451 star bot 0 (seat 2)
- t451 died bot 3 (seat 3) lives left 2
- t451 kill bot 5 (seat 1) → bot 3 (seat 3)
- t519 star bot 2 (seat 0)
- t593 star bot 0 (seat 2)
- t662 died bot 3 (seat 3) lives left 1
- t662 kill bot 2 (seat 0) → bot 3 (seat 3)
- t878 died bot 2 (seat 0) lives left 2 (own_shell)
- t1022 died bot 3 (seat 3) lives left 0
- t1022 kill bot 2 (seat 0) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 829957072  ended tick 1200

11/cloak P3 15 (k1 s6 L0 d3) | 4/shield P1 43 (k3 s15 L2 d1) | 10/pierce P4 10 (k2 s2 L0 d3) | 1/boost P2 26 (k2 s9 L1 d2)

m2 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P3 | 15 | 1 | 6 | 0 | 3 | 0 | 81 | 69 | 2 | 0 | False | 1 | 24.21 |
| 1 | 4 net 4 shield | shield | P1 | 43 | 3 | 15 | 2 | 1 | 0 | 38 | 27 | 0 | 1 | True | 2 | 130.74 |
| 2 | 10 net 10 pierce | pierce | P4 | 10 | 2 | 2 | 0 | 3 | 0 | 86 | 71 | 1 | 0 | False | 1 | -10.36 |
| 3 | 1 net 1 boost | boost | P2 | 26 | 2 | 9 | 1 | 2 | 1 | 108 | 93 | 2 | 3 | True | 2 | 68.08 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +48.00 | +3.00 | -4.50 | -14.34 | -3.00 | -0.50 | -1.00 | +0.00 | -3.45 | +24.21 |
| 1 | 4 | +120.00 | +9.00 | -2.50 | -3.56 | +9.00 | -1.00 | -0.85 | +2.00 | -1.35 | +130.74 |
| 2 | 10 | +16.00 | +6.00 | -4.50 | -13.46 | -9.00 | -0.50 | -1.35 | +0.00 | -3.55 | -10.36 |
| 3 | 1 | +72.00 | +6.00 | -4.00 | -7.12 | +3.00 | -1.00 | -1.15 | +5.00 | -4.65 | +68.08 |

Highlights:
- t113 star bot 11 (seat 0)
- t169 star bot 1 (seat 3)
- t210 star bot 1 (seat 3)
- t255 star bot 11 (seat 0)
- t298 star bot 4 (seat 1)
- t303 star bot 11 (seat 0)
- t305 died bot 11 (seat 0) lives left 2
- t305 kill bot 4 (seat 1) → bot 11 (seat 0)
- t346 died bot 10 (seat 2) lives left 2
- t346 kill bot 11 (seat 0) → bot 10 (seat 2)
- t371 star bot 4 (seat 1)
- t391 star bot 4 (seat 1)
- t577 died bot 11 (seat 0) lives left 1
- t577 kill bot 10 (seat 2) → bot 11 (seat 0)
- t672 died bot 4 (seat 1) lives left 2
- t672 kill bot 1 (seat 3) → bot 4 (seat 1)
- t686 died bot 1 (seat 3) lives left 2
- t686 kill bot 10 (seat 2) → bot 1 (seat 3)
- t761 died bot 10 (seat 2) lives left 1
- t761 kill bot 4 (seat 1) → bot 10 (seat 2)
- t939 died bot 11 (seat 0) lives left 0
- t939 kill bot 1 (seat 3) → bot 11 (seat 0)
- t983 died bot 10 (seat 2) lives left 0
- t983 kill bot 4 (seat 1) → bot 10 (seat 2)
- t1059 died bot 1 (seat 3) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)

## Match 3  seed 491801965  ended tick 1200

9/boost P3 20 (k0 s8 L2 d1) | 7/cloak P4 15 (k3 s2 L1 d2) | 8/shield P1 33 (k3 s10 L2 d1) | 6/pierce P2 22 (k0 s10 L1 d2)

m3 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P3 | 20 | 0 | 8 | 2 | 1 | 0 | 101 | 87 | 0 | 1 | True | 1 | 54.49 |
| 1 | 7 net 7 cloak | cloak | P4 | 15 | 3 | 2 | 1 | 2 | 0 | 75 | 68 | 1 | 1 | True | 2 | 4.58 |
| 2 | 8 net 8 shield | shield | P1 | 33 | 3 | 10 | 2 | 1 | 0 | 94 | 82 | 1 | 1 | True | 2 | 90.84 |
| 3 | 6 net 6 pierce | pierce | P2 | 22 | 0 | 10 | 1 | 2 | 0 | 96 | 83 | 0 | 2 | True | 1 | 70.73 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +64.00 | +0.00 | -2.50 | -3.56 | -3.00 | -0.50 | -1.10 | +5.50 | -4.35 | +54.49 |
| 1 | 7 | +16.00 | +9.00 | -4.00 | -7.12 | -9.00 | -1.00 | -1.40 | +5.50 | -3.40 | +4.58 |
| 2 | 8 | +80.00 | +9.00 | -2.50 | -3.56 | +9.00 | -1.00 | -1.00 | +5.00 | -4.10 | +90.84 |
| 3 | 6 | +80.00 | +0.00 | -3.50 | -7.12 | +3.00 | -0.50 | -1.00 | +4.00 | -4.15 | +70.73 |

Highlights:
- t93 star bot 9 (seat 0)
- t181 star bot 9 (seat 0)
- t202 star bot 6 (seat 3)
- t221 star bot 9 (seat 0)
- t257 star bot 9 (seat 0)
- t258 star bot 6 (seat 3)
- t259 star bot 7 (seat 1)
- t261 died bot 9 (seat 0) lives left 2
- t261 kill bot 7 (seat 1) → bot 9 (seat 0)
- t276 star bot 8 (seat 2)
- t496 died bot 7 (seat 1) lives left 2
- t496 kill bot 8 (seat 2) → bot 7 (seat 1)
- t562 died bot 8 (seat 2) lives left 2
- t562 kill bot 7 (seat 1) → bot 8 (seat 2)
- t828 died bot 6 (seat 3) lives left 2
- t828 kill bot 8 (seat 2) → bot 6 (seat 3)
- t871 died bot 7 (seat 1) lives left 1
- t871 kill bot 8 (seat 2) → bot 7 (seat 1)
- t1027 died bot 6 (seat 3) lives left 1
- t1027 kill bot 7 (seat 1) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
