# warm 4140 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.280e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 10 8 3 1 / 5 6 7 0 / 4 2 9 11

PPO: 0:0.039 1:0.021 2:0.018 3:0.010 4:0.174 5:0.233 6:0.015 7:0.120 8:0.080 9:0.059 10:-0.147 11:0.124

Reward terms, mean per network seat: dense +110.88, taken_out -8.79, place +0.00, idle -0.29, star_denied -1.87, wasted -3.92, total +96.01, idle windows 0.6, shots 90.8, wasted 78.4, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 585698634  ended tick 1181

10/pierce P4 18 (k2 s6 L0 d3) | 8/shield P3 39 (k3 s15 L0 d3) | 3/cloak P1 49 (k5 s16 L1 d2) | 1/boost P2 49 (k1 s23 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P4 | 18 | 2 | 6 | 0 | 3 | 0 | 82 | 74 | 0 | 0 | False | 0 | 20.00 |
| 1 | 8 net 8 shield | shield | P3 | 39 | 3 | 15 | 0 | 3 | 0 | 102 | 91 | 0 | 0 | False | 3 | 103.70 |
| 2 | 3 net 3 cloak | cloak | P1 | 49 | 5 | 16 | 1 | 2 | 0 | 98 | 79 | 0 | 3 | True | 0 | 138.23 |
| 3 | 1 net 1 boost | boost | P2 | 49 | 1 | 23 | 0 | 3 | 0 | 99 | 83 | 0 | 0 | False | 0 | 172.63 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +48.00 | +6.00 | -4.50 | -14.60 | -9.00 | +0.00 | -2.20 | +0.00 | -3.70 | +20.00 |
| 1 | 8 | +120.00 | +9.00 | -4.50 | -9.50 | -3.00 | -1.50 | -2.25 | +0.00 | -4.55 | +103.70 |
| 2 | 3 | +128.00 | +15.00 | -3.00 | -7.12 | +6.00 | +0.00 | -2.20 | +5.50 | -3.95 | +138.23 |
| 3 | 1 | +184.00 | +3.00 | -4.50 | -9.92 | +6.00 | +0.00 | -1.80 | +0.00 | -4.15 | +172.63 |

Highlights:
- t54 star bot 3 (seat 2)
- t62 star bot 1 (seat 3)
- t72 star bot 1 (seat 3)
- t86 star bot 10 (seat 0)
- t106 star bot 3 (seat 2)
- t116 star bot 1 (seat 3)
- t155 star bot 1 (seat 3)
- t164 star bot 1 (seat 3)
- t346 died bot 3 (seat 2) lives left 2
- t346 kill bot 10 (seat 0) → bot 3 (seat 2)
- t373 died bot 1 (seat 3) lives left 2
- t373 kill bot 8 (seat 1) → bot 1 (seat 3)
- t449 died bot 10 (seat 0) lives left 2
- t449 kill bot 3 (seat 2) → bot 10 (seat 0)
- t542 died bot 8 (seat 1) lives left 2
- t542 kill bot 1 (seat 3) → bot 8 (seat 1)
- t645 died bot 10 (seat 0) lives left 1
- t645 kill bot 3 (seat 2) → bot 10 (seat 0)
- t734 died bot 1 (seat 3) lives left 1
- t734 kill bot 3 (seat 2) → bot 1 (seat 3)
- t825 died bot 8 (seat 1) lives left 1
- t825 kill bot 10 (seat 0) → bot 8 (seat 1)
- t926 died bot 10 (seat 0) lives left 0
- t926 kill bot 8 (seat 1) → bot 10 (seat 0)
- t1094 died bot 3 (seat 2) lives left 1
- t1094 kill bot 8 (seat 1) → bot 3 (seat 2)
- t1160 died bot 1 (seat 3) lives left 0
- t1160 kill bot 3 (seat 2) → bot 1 (seat 3)
- t1181 died bot 8 (seat 1) lives left 0
- t1181 kill bot 3 (seat 2) → bot 8 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 685916971  ended tick 1200

5/boost P1 38 (k2 s16 L0 d3) | 6/pierce P3 34 (k0 s15 L2 d1) | 7/cloak P4 17 (k1 s7 L0 d3) | 0/shield P2 37 (k3 s12 L2 d1)

m2 tally  kills=6 deaths=8 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 38 | 2 | 16 | 0 | 3 | 1 | 89 | 74 | 1 | 0 | False | 1 | 119.28 |
| 1 | 6 net 6 pierce | pierce | P3 | 34 | 0 | 15 | 2 | 1 | 0 | 99 | 89 | 0 | 3 | True | 0 | 110.24 |
| 2 | 7 net 7 cloak | cloak | P4 | 17 | 1 | 7 | 0 | 3 | 0 | 90 | 78 | 0 | 0 | False | 1 | 27.81 |
| 3 | 0 net 0 shield | shield | P2 | 37 | 3 | 12 | 2 | 1 | 1 | 109 | 97 | 1 | 2 | True | 1 | 98.69 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +128.00 | +6.00 | -5.00 | -13.12 | +9.00 | -0.50 | -1.40 | +0.00 | -3.70 | +119.28 |
| 1 | 6 | +120.00 | +0.00 | -2.00 | -3.56 | -3.00 | +0.00 | -1.75 | +5.00 | -4.45 | +110.24 |
| 2 | 7 | +56.00 | +3.00 | -4.50 | -11.24 | -9.00 | -0.50 | -2.05 | +0.00 | -3.90 | +27.81 |
| 3 | 0 | +96.00 | +9.00 | -3.00 | -3.56 | +3.00 | -0.50 | -1.90 | +4.50 | -4.85 | +98.69 |

Highlights:
- t65 star bot 6 (seat 1)
- t103 died bot 5 (seat 0) lives left 2
- t103 kill bot 7 (seat 2) → bot 5 (seat 0)
- t133 star bot 0 (seat 3)
- t160 star bot 6 (seat 1)
- t166 star bot 0 (seat 3)
- t169 star bot 6 (seat 1)
- t197 star bot 5 (seat 0)
- t209 star bot 0 (seat 3)
- t214 star bot 5 (seat 0)
- t273 died bot 0 (seat 3) lives left 2 (own_shell)
- t342 died bot 7 (seat 2) lives left 2
- t342 kill bot 5 (seat 0) → bot 7 (seat 2)
- t418 died bot 5 (seat 0) lives left 1
- t418 kill bot 0 (seat 3) → bot 5 (seat 0)
- t565 died bot 7 (seat 2) lives left 1
- t565 kill bot 0 (seat 3) → bot 7 (seat 2)
- t863 died bot 6 (seat 1) lives left 2
- t863 kill bot 5 (seat 0) → bot 6 (seat 1)
- t1000 died bot 5 (seat 0) lives left 0 (own_shell)
- t1094 died bot 7 (seat 2) lives left 0
- t1094 kill bot 0 (seat 3) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 920409309  ended tick 1200

4/shield P3 26 (k2 s8 L2 d1) | 2/pierce P2 35 (k3 s11 L2 d1) | 9/boost P1 43 (k1 s20 L0 d3) | 11/cloak P4 22 (k0 s11 L0 d3)

m3 tally  kills=6 deaths=8 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P3 | 26 | 2 | 8 | 2 | 1 | 1 | 103 | 91 | 1 | 3 | True | 0 | 60.79 |
| 1 | 2 net 2 pierce | pierce | P2 | 35 | 3 | 11 | 2 | 1 | 0 | 84 | 71 | 0 | 1 | True | 0 | 93.44 |
| 2 | 9 net 9 boost | boost | P1 | 43 | 1 | 20 | 0 | 3 | 1 | 85 | 71 | 1 | 0 | False | 0 | 152.97 |
| 3 | 11 net 11 cloak | cloak | P4 | 22 | 0 | 11 | 0 | 3 | 0 | 50 | 43 | 0 | 0 | False | 1 | 54.35 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +64.00 | +6.00 | -1.50 | -3.56 | -3.00 | +0.00 | -2.10 | +5.50 | -4.55 | +60.79 |
| 1 | 2 | +88.00 | +9.00 | -2.50 | -3.56 | +3.00 | +0.00 | -1.95 | +5.00 | -3.55 | +93.44 |
| 2 | 9 | +160.00 | +3.00 | -4.50 | -9.48 | +9.00 | +0.00 | -1.50 | +0.00 | -3.55 | +152.97 |
| 3 | 11 | +88.00 | +0.00 | -4.50 | -16.20 | -9.00 | -0.50 | -1.30 | +0.00 | -2.15 | +54.35 |

Highlights:
- t68 star bot 9 (seat 2)
- t69 star bot 2 (seat 1)
- t92 star bot 11 (seat 3)
- t134 star bot 2 (seat 1)
- t179 star bot 2 (seat 1)
- t184 star bot 9 (seat 2)
- t218 star bot 2 (seat 1)
- t220 star bot 11 (seat 3)
- t323 died bot 11 (seat 3) lives left 2
- t323 kill bot 2 (seat 1) → bot 11 (seat 3)
- t416 died bot 9 (seat 2) lives left 2 (own_shell)
- t595 died bot 11 (seat 3) lives left 1
- t595 kill bot 2 (seat 1) → bot 11 (seat 3)
- t631 died bot 2 (seat 1) lives left 2
- t631 kill bot 4 (seat 0) → bot 2 (seat 1)
- t767 died bot 9 (seat 2) lives left 1
- t767 kill bot 2 (seat 1) → bot 9 (seat 2)
- t846 died bot 11 (seat 3) lives left 0
- t846 kill bot 9 (seat 2) → bot 11 (seat 3)
- t950 died bot 4 (seat 0) lives left 2 (own_shell)
- t1182 died bot 9 (seat 2) lives left 0
- t1182 kill bot 4 (seat 0) → bot 9 (seat 2)
- later star pickups omitted (kept the first 8)
