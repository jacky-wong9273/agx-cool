# Round 8960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.238e-04. entropy 0.0019.

Partition: 6 4 0 5 / 2 7 3 1

PPO: 0:-0.007 1:-0.096 2:0.015 3:-0.025 4:0.086 5:-0.032 6:-0.079 7:0.078

Reward terms, mean per network seat: dense +5.44, taken_out -18.53, place -12.50, idle -3.88, star_denied -1.78, total -31.24, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 262716016  ended tick 1200

6/shield P2 11 (k1 s1 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 0/shield P1 27 (k1 s10 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 2 | 1.00 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 8 | -117.35 |
| 2 | 0 net 0 locked | shield | P1 | 27 | 1 | 10 | 2 | 1 | 0 | 3 | True | 0 | 50.48 |
| 3 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 12 | -80.77 |

Highlights:
- t65 died bot 4 (seat 1) lives left 2
- t65 kill bot 0 (seat 2) → bot 4 (seat 1)
- t221 star bot 6 (seat 0)
- t404 star bot 0 (seat 2)
- t432 star bot 0 (seat 2)
- t500 star bot 0 (seat 2)
- t553 star bot 0 (seat 2)
- t600 star bot 0 (seat 2)
- t650 star bot 0 (seat 2)
- t680 died bot 5 (seat 3) lives left 2
- t680 kill bot 6 (seat 0) → bot 5 (seat 3)
- t761 star bot 0 (seat 2)
- t933 died bot 0 (seat 2) lives left 2
- t933 kill bot 5 (seat 3) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 746777458  ended tick 1200

2/pierce P2 9 (k1 s0 L3 d0) | 7/shield P3 8 (k0 s2 L2 d1) | 3/cloak P1 19 (k1 s6 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | -7.00 |
| 1 | 7 net 7 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 1 | True | 2 | -67.67 |
| 2 | 3 net 3 locked | cloak | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 0 | 44.35 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -73.00 |

Highlights:
- t304 star bot 3 (seat 2)
- t350 star bot 3 (seat 2)
- t380 star bot 3 (seat 2)
- t401 star bot 3 (seat 2)
- t624 star bot 3 (seat 2)
- t829 died bot 7 (seat 1) lives left 2
- t829 kill bot 3 (seat 2) → bot 7 (seat 1)
- t962 star bot 7 (seat 1)
- t964 star bot 3 (seat 2)
- t974 died bot 3 (seat 2) lives left 2
- t974 kill bot 2 (seat 0) → bot 3 (seat 2)
- t1111 star bot 7 (seat 1)
