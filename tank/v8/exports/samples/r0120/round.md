# warm 120 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 2.400e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 5 2 11 4 / 10 1 3 8 / 7 6 0 9

PPO: 0:0.043 1:0.070 2:-0.014 3:-0.101 4:0.016 5:0.059 6:-0.039 7:-0.029 8:0.162 9:-0.036 10:-0.022 11:0.034

Reward terms, mean per network seat: dense +20.33, taken_out -3.40, place +0.00, idle -4.50, star_denied -0.33, wasted -3.99, total +8.12, idle windows 9.0, shots 91.8, wasted 79.8, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 344732197  ended tick 1200

5/boost P1 18 (k0 s7 L2 d1) | 2/pierce P4 7 (k1 s0 L2 d1) | 11/cloak P2 18 (k2 s5 L1 d2) | 4/shield P3 10 (k2 s0 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 94 | 80 | 2 | 2 | True | 12 | 51.69 |
| 1 | 2 net 2 pierce | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 83 | 71 | 0 | 3 | True | 16 | -22.21 |
| 2 | 11 net 11 cloak | cloak | P2 | 18 | 2 | 5 | 1 | 2 | 0 | 93 | 78 | 0 | 0 | False | 6 | 35.87 |
| 3 | 4 net 4 shield | shield | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 87 | 74 | 0 | 2 | True | 10 | -10.86 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +56.00 | +0.00 | -2.00 | -3.56 | +6.00 | -6.00 | -0.25 | +5.50 | -4.00 | +51.69 |
| 1 | 2 | +0.00 | +3.00 | -1.50 | -3.56 | -9.00 | -8.00 | -0.60 | +1.00 | -3.55 | -22.21 |
| 2 | 11 | +40.00 | +6.00 | -3.00 | -5.88 | +6.00 | -3.00 | -0.35 | +0.00 | -3.90 | +35.87 |
| 3 | 4 | +0.00 | +6.00 | -2.00 | -3.56 | -3.00 | -5.00 | -0.60 | +1.00 | -3.70 | -10.86 |

Highlights:
- t304 star bot 11 (seat 2)
- t371 star bot 11 (seat 2)
- t483 star bot 11 (seat 2)
- t535 star bot 11 (seat 2)
- t591 died bot 11 (seat 2) lives left 2
- t591 kill bot 4 (seat 3) → bot 11 (seat 2)
- t685 star bot 5 (seat 0)
- t696 star bot 5 (seat 0)
- t808 died bot 5 (seat 0) lives left 2
- t808 kill bot 4 (seat 3) → bot 5 (seat 0)
- t976 star bot 5 (seat 0)
- t991 died bot 4 (seat 3) lives left 2
- t991 kill bot 11 (seat 2) → bot 4 (seat 3)
- t1004 star bot 5 (seat 0)
- t1063 died bot 2 (seat 1) lives left 2
- t1063 kill bot 11 (seat 2) → bot 2 (seat 1)
- t1184 died bot 11 (seat 2) lives left 1
- t1184 kill bot 2 (seat 1) → bot 11 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1029615331  ended tick 1200

10/pierce P3 7 (k1 s1 L1 d2) | 1/boost P2 15 (k1 s3 L3 d0) | 3/cloak P4 6 (k0 s1 L2 d1) | 8/shield P1 25 (k1 s8 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 95 | 84 | 0 | 3 | True | 11 | -11.76 |
| 1 | 1 net 1 boost | boost | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 101 | 83 | 0 | 2 | True | 8 | 21.85 |
| 2 | 3 net 3 cloak | cloak | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 93 | 79 | 1 | 2 | True | 9 | -14.61 |
| 3 | 8 net 8 shield | shield | P1 | 25 | 1 | 8 | 3 | 0 | 0 | 101 | 89 | 0 | 1 | True | 2 | 72.80 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +8.00 | +3.00 | -3.00 | -6.46 | -3.00 | -5.50 | -0.60 | +0.00 | -4.20 | -11.76 |
| 1 | 1 | +24.00 | +3.00 | -1.00 | +0.00 | +3.00 | -4.00 | -0.50 | +1.50 | -4.15 | +21.85 |
| 2 | 3 | +8.00 | +0.00 | -2.00 | -3.56 | -9.00 | -4.50 | -0.60 | +1.00 | -3.95 | -14.61 |
| 3 | 8 | +64.00 | +3.00 | -1.00 | +0.00 | +9.00 | -1.00 | -0.25 | +3.50 | -4.45 | +72.80 |

Highlights:
- t272 star bot 3 (seat 2)
- t399 died bot 3 (seat 2) lives left 2
- t399 kill bot 10 (seat 0) → bot 3 (seat 2)
- t454 star bot 8 (seat 3)
- t502 star bot 8 (seat 3)
- t514 star bot 1 (seat 1)
- t538 star bot 8 (seat 3)
- t683 star bot 8 (seat 3)
- t721 star bot 10 (seat 0)
- t746 star bot 1 (seat 1)
- t768 died bot 10 (seat 0) lives left 2
- t768 kill bot 8 (seat 3) → bot 10 (seat 0)
- t1155 died bot 10 (seat 0) lives left 1
- t1155 kill bot 1 (seat 1) → bot 10 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 698486916  ended tick 1200

7/cloak P3 6 (k0 s1 L2 d1) | 6/pierce P4 5 (k1 s0 L1 d2) | 0/shield P2 9 (k1 s0 L3 d0) | 9/boost P1 10 (k2 s0 L2 d1)

m3 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 82 | 75 | 0 | 2 | True | 5 | -6.31 |
| 1 | 6 net 6 pierce | pierce | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 78 | 69 | 1 | 2 | True | 11 | -22.62 |
| 2 | 0 net 0 shield | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 93 | 86 | 0 | 2 | True | 13 | -0.85 |
| 3 | 9 net 9 boost | boost | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 101 | 89 | 0 | 1 | True | 5 | 4.44 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +8.00 | +0.00 | -2.00 | -3.56 | -3.00 | -2.50 | +0.00 | +0.50 | -3.75 | -6.31 |
| 1 | 6 | +0.00 | +3.00 | -3.50 | -7.12 | -9.00 | -5.50 | -0.05 | +3.00 | -3.45 | -22.62 |
| 2 | 0 | +0.00 | +3.00 | -0.50 | +0.00 | +3.00 | -6.50 | -0.05 | +4.50 | -4.30 | -0.85 |
| 3 | 9 | +0.00 | +6.00 | -2.50 | -3.56 | +9.00 | -2.50 | -0.05 | +2.50 | -4.45 | +4.44 |

Highlights:
- t599 died bot 9 (seat 3) lives left 2
- t599 kill bot 6 (seat 1) → bot 9 (seat 3)
- t728 died bot 6 (seat 1) lives left 2
- t728 kill bot 9 (seat 3) → bot 6 (seat 1)
- t832 star bot 7 (seat 0)
- t923 died bot 7 (seat 0) lives left 2
- t923 kill bot 9 (seat 3) → bot 7 (seat 0)
- t1092 died bot 6 (seat 1) lives left 1
- t1092 kill bot 0 (seat 2) → bot 6 (seat 1)
