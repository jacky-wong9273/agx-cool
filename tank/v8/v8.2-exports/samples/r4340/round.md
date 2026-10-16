# Round 4340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.427e-04. entropy 0.0061.

Partition: 1 6 4 3 / 0 5 7 2

PPO: 0:-0.087 1:-0.024 2:0.076 3:-0.150 4:0.431 5:-0.725 6:-0.027 7:-0.025

Reward terms, mean per network seat: dense +4.50, taken_out -21.09, place -12.50, idle -3.69, star_denied -1.59, total -34.37, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 57838150  ended tick 1200

1/boost P1 16 (k2 s2 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 3/cloak P2 12 (k0 s4 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 3 | True | 9 | 54.50 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -47.50 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 9 | -112.02 |
| 3 | 3 net 3 locked | cloak | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 2 | -43.07 |

Highlights:
- t168 star bot 1 (seat 0)
- t191 died bot 3 (seat 3) lives left 2
- t191 kill bot 1 (seat 0) → bot 3 (seat 3)
- t255 star bot 1 (seat 0)
- t362 died bot 4 (seat 2) lives left 2
- t362 kill bot 1 (seat 0) → bot 4 (seat 2)
- t924 star bot 3 (seat 3)
- t1088 star bot 3 (seat 3)
- t1101 star bot 3 (seat 3)
- t1187 star bot 3 (seat 3)

## Match 2  seed 1038978611  ended tick 1200

0/shield P3 8 (k0 s2 L2 d1) | 5/shield P1 24 (k0 s9 L3 d0) | 7/shield P2 9 (k1 s0 L3 d0) | 2/pierce P4 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 3 | -72.48 |
| 1 | 5 net 5 free | shield | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 3 | True | 2 | 66.00 |
| 2 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -7.75 |
| 3 | 2 net 2 locked | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 8 | -112.62 |

Highlights:
- t202 died bot 2 (seat 3) lives left 2
- t202 kill bot 7 (seat 2) → bot 2 (seat 3)
- t353 star bot 5 (seat 1)
- t400 star bot 5 (seat 1)
- t485 star bot 5 (seat 1)
- t500 star bot 5 (seat 1)
- t553 star bot 5 (seat 1)
- t612 star bot 5 (seat 1)
- t734 died bot 0 (seat 0) lives left 2
- t734 kill bot 2 (seat 3) → bot 0 (seat 0)
- t748 star bot 5 (seat 1)
- t750 star bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
