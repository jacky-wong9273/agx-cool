# Round 6460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.508e-04. entropy 0.0042.

Partition: 1 0 5 6 / 2 3 7 4

PPO: 0:0.088 1:0.030 2:0.002 3:-0.123 4:-0.474 5:-0.016 6:0.139 7:-0.041

Reward terms, mean per network seat: dense +6.38, taken_out -10.00, place -12.50, idle -3.88, star_denied -2.34, total -22.34, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 184937068  ended tick 1200

1/boost P4 9 (k1 s0 L3 d0) | 0/shield P2 12 (k0 s3 L3 d0) | 5/shield P1 13 (k1 s3 L2 d1) | 6/shield P3 10 (k0 s3 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 18 | -69.25 |
| 1 | 0 net 0 locked | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 2 | 3.50 |
| 2 | 5 net 5 free | shield | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 9 | 22.10 |
| 3 | 6 net 6 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 5 | -59.77 |

Highlights:
- t150 star bot 6 (seat 3)
- t306 star bot 5 (seat 2)
- t329 star bot 5 (seat 2)
- t365 star bot 5 (seat 2)
- t639 star bot 6 (seat 3)
- t650 star bot 6 (seat 3)
- t653 star bot 0 (seat 1)
- t774 died bot 5 (seat 2) lives left 2
- t774 kill bot 1 (seat 0) → bot 5 (seat 2)
- t828 star bot 0 (seat 1)
- t941 died bot 6 (seat 3) lives left 2
- t941 kill bot 5 (seat 2) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 288372437  ended tick 1200

2/pierce P2 14 (k0 s4 L3 d0) | 3/cloak P4 6 (k0 s1 L2 d1) | 7/shield P3 13 (k1 s2 L3 d0) | 4/shield P1 24 (k0 s9 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 14 | 0 | 4 | 3 | 0 | 0 | 2 | True | 5 | 1.50 |
| 1 | 3 net 3 locked | cloak | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 8 | -98.58 |
| 2 | 7 net 7 free | shield | P3 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 11 | -42.50 |
| 3 | 4 net 4 free | shield | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 3 | True | 4 | 64.25 |

Highlights:
- t219 star bot 2 (seat 0)
- t305 star bot 2 (seat 0)
- t345 star bot 7 (seat 2)
- t372 star bot 7 (seat 2)
- t378 star bot 4 (seat 3)
- t527 star bot 4 (seat 3)
- t573 star bot 4 (seat 3)
- t600 star bot 4 (seat 3)
- t754 died bot 3 (seat 1) lives left 2
- t754 kill bot 7 (seat 2) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)
