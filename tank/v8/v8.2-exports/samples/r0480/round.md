# Round 480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.949e-04. entropy 0.0096.

Partition: 1 2 0 4 / 3 7 6 5

PPO: 0:-0.140 1:-0.076 2:-0.163 3:-0.052 4:-0.112 5:-0.246 6:-0.027 7:-0.351

Reward terms, mean per network seat: dense +5.00, taken_out -27.28, place -12.50, idle -5.50, star_denied -1.59, total -41.87, idle windows 11.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 934689869  ended tick 1200

1/boost P2 10 (k2 s0 L2 d1) | 2/pierce P3 8 (k0 s2 L2 d1) | 0/shield P1 19 (k1 s5 L3 d0) | 4/shield P4 5 (k1 s0 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 12 | -38.76 |
| 1 | 2 net 2 locked | pierce | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 9 | -81.44 |
| 2 | 0 net 0 locked | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 3 | True | 7 | 58.00 |
| 3 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 13 | -112.30 |

Highlights:
- t323 star bot 2 (seat 1)
- t489 star bot 0 (seat 2)
- t557 star bot 0 (seat 2)
- t567 died bot 2 (seat 1) lives left 2
- t567 kill bot 0 (seat 2) → bot 2 (seat 1)
- t572 star bot 0 (seat 2)
- t614 star bot 0 (seat 2)
- t642 died bot 1 (seat 0) lives left 2
- t642 kill bot 4 (seat 3) → bot 1 (seat 0)
- t711 star bot 2 (seat 1)
- t797 died bot 4 (seat 3) lives left 2
- t797 kill bot 1 (seat 0) → bot 4 (seat 3)
- t1009 died bot 4 (seat 3) lives left 1
- t1009 kill bot 1 (seat 0) → bot 4 (seat 3)
- t1060 star bot 0 (seat 2)

## Match 2  seed 163718595  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 7/cloak P2 9 (k1 s0 L3 d0) | 6/shield P3 8 (k0 s3 L1 d2) | 5/shield P1 26 (k2 s7 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 16 | -117.12 |
| 1 | 7 net 7 free | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 11 | -5.00 |
| 2 | 6 net 6 free | shield | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 2 | True | 10 | -101.60 |
| 3 | 5 net 5 free | shield | P1 | 26 | 2 | 7 | 3 | 0 | 0 | 1 | True | 10 | 63.25 |

Highlights:
- t231 star bot 5 (seat 3)
- t314 died bot 3 (seat 0) lives left 2
- t314 kill bot 5 (seat 3) → bot 3 (seat 0)
- t335 star bot 6 (seat 2)
- t352 died bot 6 (seat 2) lives left 2
- t352 kill bot 7 (seat 1) → bot 6 (seat 2)
- t933 star bot 5 (seat 3)
- t1002 star bot 5 (seat 3)
- t1040 star bot 5 (seat 3)
- t1046 died bot 6 (seat 2) lives left 1
- t1046 kill bot 5 (seat 3) → bot 6 (seat 2)
- t1083 star bot 5 (seat 3)
- t1151 star bot 5 (seat 3)
- t1198 star bot 6 (seat 2)
- later star pickups omitted (kept the first 8)
