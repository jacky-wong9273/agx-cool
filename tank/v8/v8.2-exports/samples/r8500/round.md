# Round 8500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.491e-04. entropy 0.0024.

Partition: 1 3 6 2 / 4 0 7 5

PPO: 0:-0.031 1:-0.039 2:0.128 3:-0.052 4:0.134 5:0.036 6:-0.032 7:0.580

Reward terms, mean per network seat: dense +2.56, taken_out -5.02, place -12.50, idle -7.31, star_denied -1.03, total -23.30, idle windows 14.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 79127025  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 3/cloak P1 24 (k0 s9 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -48.58 |
| 1 | 3 net 3 locked | cloak | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 2 | True | 4 | 65.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 7 | -39.08 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -46.58 |

Highlights:
- t287 star bot 3 (seat 1)
- t306 star bot 3 (seat 1)
- t621 star bot 3 (seat 1)
- t679 star bot 3 (seat 1)
- t700 star bot 3 (seat 1)
- t770 star bot 3 (seat 1)
- t844 star bot 3 (seat 1)
- t856 star bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 392030981  ended tick 1200

4/shield P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1) | 5/shield P1 13 (k1 s2 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -30.50 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -33.00 |
| 2 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 9 | -106.68 |
| 3 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 7 | 52.50 |

Highlights:
- t488 died bot 7 (seat 2) lives left 2
- t488 kill bot 5 (seat 3) → bot 7 (seat 2)
- t1053 star bot 5 (seat 3)
- t1100 star bot 5 (seat 3)
