# Round 7020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.832e-04. entropy 0.0037.

Partition: 2 6 0 4 / 5 3 1 7

PPO: 0:-0.096 1:-0.110 2:0.026 3:-0.085 4:-0.179 5:-0.392 6:0.011 7:-0.013

Reward terms, mean per network seat: dense +5.88, taken_out -39.74, place -12.50, idle -2.38, star_denied -2.06, total -50.80, idle windows 4.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 258435473  ended tick 1200

2/pierce P3 14 (k0 s5 L2 d1) | 6/shield P2 18 (k0 s7 L2 d1) | 0/shield P1 22 (k2 s6 L2 d1) | 4/shield P4 10 (k2 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 5 | -78.30 |
| 1 | 6 net 6 free | shield | P2 | 18 | 0 | 7 | 2 | 1 | 0 | 2 | True | 1 | -20.18 |
| 2 | 0 net 0 locked | shield | P1 | 22 | 2 | 6 | 2 | 1 | 0 | 1 | True | 2 | 28.97 |
| 3 | 4 net 4 free | shield | P4 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 4 | -107.33 |

Highlights:
- t155 star bot 6 (seat 1)
- t166 star bot 6 (seat 1)
- t193 star bot 6 (seat 1)
- t327 died bot 4 (seat 3) lives left 2
- t327 kill bot 0 (seat 2) → bot 4 (seat 3)
- t358 star bot 0 (seat 2)
- t437 star bot 2 (seat 0)
- t462 star bot 2 (seat 0)
- t469 star bot 6 (seat 1)
- t475 died bot 2 (seat 0) lives left 2
- t475 kill bot 0 (seat 2) → bot 2 (seat 0)
- t611 star bot 0 (seat 2)
- t704 died bot 0 (seat 2) lives left 2
- t704 kill bot 4 (seat 3) → bot 0 (seat 2)
- t794 died bot 6 (seat 1) lives left 2
- t794 kill bot 4 (seat 3) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 101839404  ended tick 1200

5/shield P1 20 (k2 s4 L3 d0) | 3/cloak P3 5 (k1 s0 L1 d2) | 1/boost P4 2 (k0 s0 L1 d2) | 7/shield P2 7 (k1 s0 L2 d1)

m2 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 20 | 2 | 4 | 3 | 0 | 0 | 2 | True | 4 | 61.00 |
| 1 | 3 net 3 locked | cloak | P3 | 5 | 1 | 0 | 1 | 2 | 1 | 2 | True | 7 | -126.47 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 14 | -140.73 |
| 3 | 7 net 7 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 1 | -23.36 |

Highlights:
- t230 died bot 3 (seat 1) lives left 2 (own_bomb)
- t325 star bot 5 (seat 0)
- t385 died bot 1 (seat 2) lives left 2
- t385 kill bot 7 (seat 3) → bot 1 (seat 2)
- t639 died bot 3 (seat 1) lives left 1
- t639 kill bot 5 (seat 0) → bot 3 (seat 1)
- t774 star bot 5 (seat 0)
- t846 died bot 1 (seat 2) lives left 1
- t846 kill bot 3 (seat 1) → bot 1 (seat 2)
- t915 died bot 7 (seat 3) lives left 2
- t915 kill bot 5 (seat 0) → bot 7 (seat 3)
- t970 star bot 5 (seat 0)
- t1000 star bot 5 (seat 0)
