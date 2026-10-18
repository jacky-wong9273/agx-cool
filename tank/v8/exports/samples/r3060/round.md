# warm 3060 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.120e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 4 6 3 9 / 1 11 8 10 / 5 2 0 7

PPO: 0:0.072 1:0.010 2:0.097 3:0.276 4:0.126 5:0.027 6:0.079 7:0.093 8:-0.045 9:-0.067 10:0.035 11:0.235

Reward terms, mean per network seat: dense +106.42, taken_out -10.79, place +0.00, idle -0.29, star_denied -1.60, wasted -3.50, total +90.24, idle windows 0.6, shots 83.8, wasted 70.0, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 583393759  ended tick 1200

4/shield P1 47 (k3 s18 L1 d2) | 6/pierce P2 41 (k3 s15 L1 d2) | 3/cloak P4 14 (k0 s7 L0 d3) | 9/boost P3 32 (k2 s12 L1 d2)

m1 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P1 | 47 | 3 | 18 | 1 | 2 | 1 | 97 | 82 | 3 | 3 | True | 1 | 150.58 |
| 1 | 6 net 6 pierce | pierce | P2 | 41 | 3 | 15 | 1 | 2 | 0 | 105 | 87 | 0 | 1 | True | 0 | 120.18 |
| 2 | 3 net 3 cloak | cloak | P4 | 14 | 0 | 7 | 0 | 3 | 0 | 59 | 50 | 0 | 0 | False | 1 | 17.87 |
| 3 | 9 net 9 boost | boost | P3 | 32 | 2 | 12 | 1 | 2 | 0 | 103 | 89 | 0 | 3 | True | 1 | 87.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +144.00 | +9.00 | -3.00 | -7.12 | +9.00 | -0.50 | -1.70 | +5.00 | -4.10 | +150.58 |
| 1 | 6 | +120.00 | +9.00 | -4.50 | -7.12 | +3.00 | +0.00 | -1.85 | +6.00 | -4.35 | +120.18 |
| 2 | 3 | +56.00 | +0.00 | -5.00 | -19.98 | -9.00 | -0.50 | -1.15 | +0.00 | -2.50 | +17.87 |
| 3 | 9 | +96.00 | +6.00 | -3.00 | -7.12 | -3.00 | -0.50 | -2.00 | +5.50 | -4.45 | +87.43 |

Highlights:
- t82 star bot 6 (seat 1)
- t97 star bot 6 (seat 1)
- t106 star bot 9 (seat 3)
- t109 star bot 4 (seat 0)
- t126 star bot 6 (seat 1)
- t146 star bot 3 (seat 2)
- t153 died bot 3 (seat 2) lives left 2
- t153 kill bot 9 (seat 3) → bot 3 (seat 2)
- t164 star bot 4 (seat 0)
- t190 star bot 9 (seat 3)
- t271 died bot 6 (seat 1) lives left 2
- t271 kill bot 4 (seat 0) → bot 6 (seat 1)
- t351 died bot 3 (seat 2) lives left 1
- t351 kill bot 6 (seat 1) → bot 3 (seat 2)
- t426 died bot 4 (seat 0) lives left 2
- t426 kill bot 6 (seat 1) → bot 4 (seat 0)
- t632 died bot 6 (seat 1) lives left 1
- t632 kill bot 4 (seat 0) → bot 6 (seat 1)
- t657 died bot 3 (seat 2) lives left 0
- t657 kill bot 9 (seat 3) → bot 3 (seat 2)
- t704 died bot 9 (seat 3) lives left 2
- t704 kill bot 4 (seat 0) → bot 9 (seat 3)
- t894 died bot 9 (seat 3) lives left 1
- t894 kill bot 6 (seat 1) → bot 9 (seat 3)
- t908 died bot 4 (seat 0) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)

## Match 2  seed 920179359  ended tick 1200

1/boost P1 50 (k4 s18 L1 d2) | 11/cloak P4 22 (k0 s11 L0 d3) | 8/shield P3 28 (k2 s10 L1 d2) | 10/pierce P2 36 (k4 s12 L0 d3)

m2 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P1 | 50 | 4 | 18 | 1 | 2 | 0 | 103 | 80 | 1 | 1 | True | 0 | 153.73 |
| 1 | 11 net 11 cloak | cloak | P4 | 22 | 0 | 11 | 0 | 3 | 0 | 70 | 57 | 0 | 0 | False | 0 | 53.37 |
| 2 | 8 net 8 shield | shield | P3 | 28 | 2 | 10 | 1 | 2 | 0 | 102 | 86 | 0 | 1 | True | 1 | 70.53 |
| 3 | 10 net 10 pierce | pierce | P2 | 36 | 4 | 12 | 0 | 3 | 0 | 93 | 74 | 0 | 0 | False | 1 | 88.42 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +144.00 | +12.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.65 | +5.50 | -4.00 | +153.73 |
| 1 | 11 | +88.00 | +0.00 | -4.50 | -17.18 | -9.00 | +0.00 | -1.10 | +0.00 | -2.85 | +53.37 |
| 2 | 8 | +80.00 | +6.00 | -4.00 | -7.12 | -3.00 | -0.50 | -2.05 | +5.50 | -4.30 | +70.53 |
| 3 | 10 | +96.00 | +12.00 | -5.00 | -11.58 | +3.00 | -0.50 | -1.80 | +0.00 | -3.70 | +88.42 |

Highlights:
- t71 star bot 11 (seat 1)
- t113 star bot 1 (seat 0)
- t120 star bot 10 (seat 3)
- t130 star bot 11 (seat 1)
- t147 died bot 1 (seat 0) lives left 2
- t147 kill bot 10 (seat 3) → bot 1 (seat 0)
- t161 star bot 10 (seat 3)
- t182 star bot 11 (seat 1)
- t207 star bot 10 (seat 3)
- t208 star bot 11 (seat 1)
- t344 died bot 11 (seat 1) lives left 2
- t344 kill bot 10 (seat 3) → bot 11 (seat 1)
- t377 died bot 10 (seat 3) lives left 2
- t377 kill bot 1 (seat 0) → bot 10 (seat 3)
- t532 died bot 8 (seat 2) lives left 2
- t532 kill bot 10 (seat 3) → bot 8 (seat 2)
- t553 died bot 11 (seat 1) lives left 1
- t553 kill bot 1 (seat 0) → bot 11 (seat 1)
- t692 died bot 10 (seat 3) lives left 1
- t692 kill bot 1 (seat 0) → bot 10 (seat 3)
- t693 died bot 1 (seat 0) lives left 1
- t693 kill bot 10 (seat 3) → bot 1 (seat 0)
- t797 died bot 11 (seat 1) lives left 0
- t797 kill bot 8 (seat 2) → bot 11 (seat 1)
- t968 died bot 8 (seat 2) lives left 1
- t968 kill bot 1 (seat 0) → bot 8 (seat 2)
- t1077 died bot 10 (seat 3) lives left 0
- t1077 kill bot 8 (seat 2) → bot 10 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 3  seed 707207555  ended tick 1200

5/boost P1 47 (k3 s18 L1 d2) | 2/pierce P2 36 (k2 s15 L0 d3) | 0/shield P4 11 (k1 s4 L0 d3) | 7/cloak P3 34 (k4 s10 L1 d2)

m3 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 47 | 3 | 18 | 1 | 2 | 0 | 64 | 52 | 0 | 3 | True | 0 | 154.83 |
| 1 | 2 net 2 pierce | pierce | P2 | 36 | 2 | 15 | 0 | 3 | 0 | 75 | 70 | 0 | 0 | False | 0 | 108.90 |
| 2 | 0 net 0 shield | shield | P4 | 11 | 1 | 4 | 0 | 3 | 0 | 47 | 41 | 0 | 0 | False | 1 | -0.40 |
| 3 | 7 net 7 cloak | cloak | P3 | 34 | 4 | 10 | 1 | 2 | 0 | 88 | 72 | 0 | 1 | True | 1 | 77.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +144.00 | +9.00 | -3.00 | -7.12 | +9.00 | +0.00 | -1.45 | +7.00 | -2.60 | +154.83 |
| 1 | 2 | +120.00 | +6.00 | -4.50 | -11.70 | +3.00 | +0.00 | -1.40 | +1.00 | -3.50 | +108.90 |
| 2 | 0 | +32.00 | +3.00 | -4.50 | -19.20 | -9.00 | -0.50 | -1.15 | +1.00 | -2.05 | -0.40 |
| 3 | 7 | +80.00 | +12.00 | -4.00 | -7.12 | -3.00 | -0.50 | -1.85 | +5.50 | -3.60 | +77.43 |

Highlights:
- t73 star bot 2 (seat 1)
- t98 star bot 2 (seat 1)
- t143 star bot 2 (seat 1)
- t158 star bot 2 (seat 1)
- t168 star bot 0 (seat 2)
- t203 star bot 2 (seat 1)
- t213 star bot 5 (seat 0)
- t215 died bot 0 (seat 2) lives left 2
- t215 kill bot 5 (seat 0) → bot 0 (seat 2)
- t217 star bot 7 (seat 3)
- t229 died bot 7 (seat 3) lives left 2
- t229 kill bot 2 (seat 1) → bot 7 (seat 3)
- t422 died bot 0 (seat 2) lives left 1
- t422 kill bot 5 (seat 0) → bot 0 (seat 2)
- t492 died bot 2 (seat 1) lives left 2
- t492 kill bot 7 (seat 3) → bot 2 (seat 1)
- t503 died bot 7 (seat 3) lives left 1
- t503 kill bot 0 (seat 2) → bot 7 (seat 3)
- t619 died bot 2 (seat 1) lives left 1
- t619 kill bot 7 (seat 3) → bot 2 (seat 1)
- t696 died bot 5 (seat 0) lives left 2
- t696 kill bot 7 (seat 3) → bot 5 (seat 0)
- t696 died bot 0 (seat 2) lives left 0
- t696 kill bot 2 (seat 1) → bot 0 (seat 2)
- t1071 died bot 2 (seat 1) lives left 0
- t1071 kill bot 5 (seat 0) → bot 2 (seat 1)
- t1087 died bot 5 (seat 0) lives left 1
- t1087 kill bot 7 (seat 3) → bot 5 (seat 0)
- later star pickups omitted (kept the first 8)
