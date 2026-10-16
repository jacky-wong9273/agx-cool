# Round 4400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.344e-04. entropy 0.0060.

Partition: 2 1 5 3 / 4 6 7 0

PPO: 0:0.012 1:0.006 2:-0.051 3:0.039 4:0.700 5:-0.123 6:0.486 7:-0.003

Reward terms, mean per network seat: dense +1.81, taken_out -20.50, place -12.50, idle -4.69, star_denied -0.66, total -36.53, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 837621925  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P2 7 (k1 s0 L2 d1) | 5/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 13 (k1 s3 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -60.25 |
| 1 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 4 | -48.73 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 12 | -56.75 |
| 3 | 3 net 3 locked | cloak | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 1 | 13.99 |

Highlights:
- t158 star bot 3 (seat 3)
- t223 died bot 1 (seat 1) lives left 2
- t223 kill bot 3 (seat 3) → bot 1 (seat 1)
- t422 died bot 3 (seat 3) lives left 2
- t422 kill bot 1 (seat 1) → bot 3 (seat 3)
- t915 star bot 3 (seat 3)
- t995 star bot 3 (seat 3)

## Match 2  seed 236682807  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 6/boost P4 4 (k0 s0 L2 d1) | 7/shield P2 6 (k0 s0 L3 d0) | 0/shield P1 20 (k2 s4 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 23 | -103.68 |
| 1 | 6 net 6 free | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 10 | -94.80 |
| 2 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -4.00 |
| 3 | 0 net 0 locked | shield | P1 | 20 | 2 | 4 | 3 | 0 | 0 | 2 | True | 3 | 62.00 |

Highlights:
- t274 star bot 0 (seat 3)
- t302 star bot 0 (seat 3)
- t521 died bot 4 (seat 0) lives left 2
- t521 kill bot 0 (seat 3) → bot 4 (seat 0)
- t569 star bot 0 (seat 3)
- t598 star bot 0 (seat 3)
- t607 died bot 6 (seat 1) lives left 2
- t607 kill bot 0 (seat 3) → bot 6 (seat 1)
