# warm 300 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.000e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 7 1 0 2 / 11 10 5 4 / 6 3 9 8

PPO: 0:0.037 1:-0.074 2:0.010 3:-0.037 4:0.002 5:0.013 6:-0.015 7:-0.028 8:0.013 9:-0.033 10:0.039 11:-0.018

Reward terms, mean per network seat: dense +20.62, taken_out -2.08, place +0.00, idle -5.83, star_denied -0.33, wasted -4.16, total +8.23, idle windows 11.7, shots 91.2, wasted 83.2, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 746858928  ended tick 1200

7/cloak P4 4 (k0 s0 L2 d1) | 1/boost P3 14 (k0 s4 L3 d0) | 0/shield P1 17 (k1 s4 L3 d0) | 2/pierce P2 15 (k1 s4 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 86 | 81 | 0 | 2 | True | 6 | -19.21 |
| 1 | 1 net 1 boost | boost | P3 | 14 | 0 | 4 | 3 | 0 | 0 | 102 | 97 | 0 | 1 | True | 8 | 22.75 |
| 2 | 0 net 0 shield | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 91 | 85 | 1 | 1 | True | 13 | 38.35 |
| 3 | 2 net 2 pierce | pierce | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 87 | 80 | 0 | 1 | True | 8 | 28.54 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +0.00 | +0.00 | -2.50 | -3.56 | -9.00 | -3.00 | -0.60 | +3.50 | -4.05 | -19.21 |
| 1 | 1 | +32.00 | +0.00 | -1.00 | +0.00 | -3.00 | -4.00 | -0.40 | +4.00 | -4.85 | +22.75 |
| 2 | 0 | +32.00 | +3.00 | -1.00 | +0.00 | +9.00 | -6.50 | -0.40 | +6.50 | -4.25 | +38.35 |
| 3 | 2 | +32.00 | +3.00 | -2.50 | -3.56 | +3.00 | -4.00 | -0.40 | +5.00 | -4.00 | +28.54 |

Highlights:
- t527 star bot 2 (seat 3)
- t598 star bot 1 (seat 1)
- t611 star bot 2 (seat 3)
- t661 star bot 2 (seat 3)
- t744 died bot 7 (seat 0) lives left 2
- t744 kill bot 2 (seat 3) → bot 7 (seat 0)
- t765 star bot 2 (seat 3)
- t815 star bot 0 (seat 2)
- t833 star bot 1 (seat 1)
- t848 died bot 2 (seat 3) lives left 2
- t848 kill bot 0 (seat 2) → bot 2 (seat 3)
- t881 star bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 732971413  ended tick 1200

11/cloak P4 4 (k0 s0 L2 d1) | 10/pierce P3 11 (k1 s2 L2 d1) | 5/boost P1 15 (k1 s3 L3 d0) | 4/shield P2 13 (k1 s3 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 81 | 74 | 0 | 2 | True | 14 | -24.66 |
| 1 | 10 net 10 pierce | pierce | P3 | 11 | 1 | 2 | 2 | 1 | 0 | 79 | 73 | 0 | 3 | True | 18 | -0.01 |
| 2 | 5 net 5 boost | boost | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 103 | 93 | 0 | 3 | True | 8 | 29.10 |
| 3 | 4 net 4 shield | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 95 | 84 | 0 | 3 | True | 6 | 21.49 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +0.00 | +0.00 | -2.50 | -3.56 | -9.00 | -7.00 | -0.40 | +1.50 | -3.70 | -24.66 |
| 1 | 10 | +16.00 | +3.00 | -1.50 | -3.56 | -3.00 | -9.00 | -0.30 | +2.00 | -3.65 | -0.01 |
| 2 | 5 | +24.00 | +3.00 | +0.00 | +0.00 | +9.00 | -4.00 | -0.25 | +2.00 | -4.65 | +29.10 |
| 3 | 4 | +24.00 | +3.00 | -1.50 | -3.56 | +3.00 | -3.00 | -0.25 | +4.00 | -4.20 | +21.49 |

Highlights:
- t303 star bot 4 (seat 3)
- t332 star bot 4 (seat 3)
- t409 star bot 5 (seat 2)
- t410 star bot 10 (seat 1)
- t421 star bot 4 (seat 3)
- t459 star bot 10 (seat 1)
- t459 died bot 4 (seat 3) lives left 2
- t459 kill bot 10 (seat 1) → bot 4 (seat 3)
- t474 star bot 5 (seat 2)
- t511 star bot 5 (seat 2)
- t522 died bot 10 (seat 1) lives left 2
- t522 kill bot 5 (seat 2) → bot 10 (seat 1)
- t653 died bot 11 (seat 0) lives left 2
- t653 kill bot 4 (seat 3) → bot 11 (seat 0)

## Match 3  seed 219455930  ended tick 1200

6/pierce P3 6 (k0 s1 L2 d1) | 3/cloak P4 6 (k0 s1 L2 d1) | 9/boost P1 14 (k0 s4 L3 d0) | 8/shield P2 9 (k1 s0 L3 d0)

m3 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 93 | 84 | 0 | 3 | True | 11 | -11.51 |
| 1 | 3 net 3 cloak | cloak | P4 | 6 | 0 | 1 | 2 | 1 | 1 | 92 | 84 | 3 | 2 | True | 12 | -11.51 |
| 2 | 9 net 9 boost | boost | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 103 | 88 | 0 | 1 | True | 13 | 33.00 |
| 3 | 8 net 8 shield | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 83 | 75 | 0 | 3 | True | 23 | -7.55 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +8.00 | +0.00 | -1.50 | -3.56 | -6.00 | -5.50 | -0.25 | +1.50 | -4.20 | -11.51 |
| 1 | 3 | +8.00 | +0.00 | -2.00 | -3.56 | -6.00 | -6.00 | -0.25 | +2.50 | -4.20 | -11.51 |
| 2 | 9 | +32.00 | +0.00 | -1.50 | +0.00 | +9.00 | -6.50 | -0.10 | +4.50 | -4.40 | +33.00 |
| 3 | 8 | +0.00 | +3.00 | -0.50 | +0.00 | +3.00 | -11.50 | -0.30 | +2.50 | -3.75 | -7.55 |

Highlights:
- t609 star bot 3 (seat 1)
- t617 star bot 6 (seat 0)
- t817 died bot 3 (seat 1) lives left 2 (own_shell)
- t939 died bot 6 (seat 0) lives left 2
- t939 kill bot 8 (seat 3) → bot 6 (seat 0)
- t949 star bot 9 (seat 2)
- t1002 star bot 9 (seat 2)
- t1124 star bot 9 (seat 2)
- t1167 star bot 9 (seat 2)
