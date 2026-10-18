# warm 140 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 2.800e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 7 2 0 5 / 3 10 1 4 / 8 9 11 6

PPO: 0:0.004 1:0.031 2:-0.028 3:0.028 4:-0.116 5:0.047 6:-0.012 7:0.087 8:0.077 9:0.014 10:-0.065 11:0.011

Reward terms, mean per network seat: dense +20.08, taken_out -4.29, place +0.00, idle -5.46, star_denied -0.31, wasted -3.99, total +6.03, idle windows 10.9, shots 89.1, wasted 79.8, self hits 0.67.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 23318748  ended tick 1200

7/cloak P1 21 (k1 s7 L2 d1) | 2/pierce P3 9 (k1 s1 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 5/boost P2 18 (k2 s4 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 85 | 72 | 0 | 1 | True | 10 | 57.59 |
| 1 | 2 net 2 pierce | pierce | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 95 | 90 | 0 | 1 | True | 15 | -9.11 |
| 2 | 0 net 0 shield | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 86 | 77 | 0 | 2 | True | 15 | -22.51 |
| 3 | 5 net 5 boost | boost | P2 | 18 | 2 | 4 | 2 | 1 | 0 | 98 | 87 | 0 | 3 | True | 3 | 31.49 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +56.00 | +3.00 | -2.50 | -3.56 | +9.00 | -5.00 | -0.25 | +4.50 | -3.60 | +57.59 |
| 1 | 2 | +8.00 | +3.00 | -2.50 | -3.56 | -3.00 | -7.50 | -0.55 | +1.50 | -4.50 | -9.11 |
| 2 | 0 | +0.00 | +0.00 | -2.00 | -3.56 | -9.00 | -7.50 | -0.60 | +4.00 | -3.85 | -22.51 |
| 3 | 5 | +32.00 | +6.00 | -1.50 | -3.26 | +3.00 | -1.50 | -0.40 | +1.50 | -4.35 | +31.49 |

Highlights:
- t126 star bot 5 (seat 3)
- t191 star bot 5 (seat 3)
- t474 star bot 2 (seat 1)
- t692 star bot 7 (seat 0)
- t704 star bot 7 (seat 0)
- t735 died bot 0 (seat 2) lives left 2
- t735 kill bot 5 (seat 3) → bot 0 (seat 2)
- t746 died bot 2 (seat 1) lives left 2
- t746 kill bot 7 (seat 0) → bot 2 (seat 1)
- t749 star bot 5 (seat 3)
- t768 star bot 7 (seat 0)
- t856 star bot 7 (seat 0)
- t966 died bot 7 (seat 0) lives left 2
- t966 kill bot 5 (seat 3) → bot 7 (seat 0)
- t1137 died bot 5 (seat 3) lives left 2
- t1137 kill bot 2 (seat 1) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 603922807  ended tick 1200

3/cloak P4 2 (k0 s0 L1 d2) | 10/pierce P1 15 (k3 s0 L3 d0) | 1/boost P2 7 (k1 s0 L2 d1) | 4/shield P3 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 77 | 73 | 0 | 0 | False | 17 | -29.71 |
| 1 | 10 net 10 pierce | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 94 | 84 | 1 | 1 | True | 19 | 7.30 |
| 2 | 1 net 1 boost | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 93 | 81 | 0 | 2 | True | 8 | -4.11 |
| 3 | 4 net 4 shield | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 96 | 88 | 0 | 3 | True | 11 | -16.96 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +0.00 | +0.00 | -3.50 | -6.06 | -9.00 | -8.50 | +0.00 | +1.00 | -3.65 | -29.71 |
| 1 | 10 | +0.00 | +9.00 | -1.00 | +0.00 | +9.00 | -9.50 | +0.00 | +4.00 | -4.20 | +7.30 |
| 2 | 1 | +0.00 | +3.00 | -2.00 | -3.56 | +3.00 | -4.00 | +0.00 | +3.50 | -4.05 | -4.11 |
| 3 | 4 | +0.00 | +0.00 | -1.50 | -3.56 | -3.00 | -5.50 | +0.00 | +1.00 | -4.40 | -16.96 |

Highlights:
- t892 died bot 3 (seat 0) lives left 2
- t892 kill bot 1 (seat 2) → bot 3 (seat 0)
- t953 died bot 1 (seat 2) lives left 2
- t953 kill bot 10 (seat 1) → bot 1 (seat 2)
- t1078 died bot 4 (seat 3) lives left 2
- t1078 kill bot 10 (seat 1) → bot 4 (seat 3)
- t1175 died bot 3 (seat 0) lives left 1
- t1175 kill bot 10 (seat 1) → bot 3 (seat 0)

## Match 3  seed 288093614  ended tick 1200

8/shield P1 27 (k3 s6 L3 d0) | 9/boost P2 12 (k0 s5 L1 d2) | 11/cloak P4 7 (k1 s2 L0 d3) | 6/pierce P3 8 (k2 s0 L1 d2)

m3 tally  kills=6 deaths=7 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P1 | 27 | 3 | 6 | 3 | 0 | 0 | 85 | 75 | 0 | 1 | True | 10 | 58.90 |
| 1 | 9 net 9 boost | boost | P2 | 12 | 0 | 5 | 1 | 2 | 0 | 100 | 90 | 4 | 2 | True | 6 | 26.98 |
| 2 | 11 net 11 cloak | cloak | P4 | 7 | 1 | 2 | 0 | 3 | 1 | 80 | 75 | 1 | 0 | False | 7 | -12.44 |
| 3 | 6 net 6 pierce | pierce | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 80 | 65 | 2 | 2 | True | 10 | -15.02 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +48.00 | +9.00 | -1.00 | +0.00 | +9.00 | -5.00 | -0.35 | +3.00 | -3.75 | +58.90 |
| 1 | 9 | +40.00 | +0.00 | -4.00 | -7.12 | +3.00 | -3.00 | -0.40 | +3.00 | -4.50 | +26.98 |
| 2 | 11 | +16.00 | +3.00 | -4.50 | -10.14 | -9.00 | -3.50 | -0.55 | +0.00 | -3.75 | -12.44 |
| 3 | 6 | +0.00 | +6.00 | -4.00 | -7.12 | -3.00 | -5.00 | -0.65 | +2.00 | -3.25 | -15.02 |

Highlights:
- t221 star bot 9 (seat 1)
- t258 star bot 9 (seat 1)
- t349 star bot 8 (seat 0)
- t383 star bot 9 (seat 1)
- t412 star bot 9 (seat 1)
- t449 died bot 6 (seat 3) lives left 2
- t449 kill bot 8 (seat 0) → bot 6 (seat 3)
- t507 died bot 9 (seat 1) lives left 2
- t507 kill bot 6 (seat 3) → bot 9 (seat 1)
- t557 star bot 8 (seat 0)
- t596 star bot 8 (seat 0)
- t604 star bot 8 (seat 0)
- t728 died bot 11 (seat 2) lives left 2
- t728 kill bot 6 (seat 3) → bot 11 (seat 2)
- t1006 died bot 6 (seat 3) lives left 1
- t1006 kill bot 11 (seat 2) → bot 6 (seat 3)
- t1015 died bot 11 (seat 2) lives left 1 (own_shell)
- t1105 died bot 9 (seat 1) lives left 1
- t1105 kill bot 8 (seat 0) → bot 9 (seat 1)
- t1149 died bot 11 (seat 2) lives left 0
- t1149 kill bot 8 (seat 0) → bot 11 (seat 2)
- later star pickups omitted (kept the first 8)
