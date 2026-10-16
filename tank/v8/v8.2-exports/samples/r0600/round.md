# Round 600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.921e-04. entropy 0.0095.

Partition: 6 3 7 5 / 0 1 4 2

PPO: 0:-0.091 1:-0.069 2:-0.096 3:-0.004 4:-0.352 5:-0.130 6:-0.181 7:-0.016

Reward terms, mean per network seat: dense +0.31, taken_out -20.88, place -12.50, idle -7.56, star_denied -0.16, total -40.78, idle windows 15.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1212330  ended tick 1200

6/shield P3 4 (k0 s0 L2 d1) | 3/cloak P4 0 (k0 s0 L0 d3) | 7/shield P1 13 (k1 s2 L3 d0) | 5/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 23 | -65.96 |
| 1 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -189.87 |
| 2 | 7 net 7 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 2 | 54.50 |
| 3 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 2 | True | 15 | -37.44 |

Highlights:
- t336 died bot 3 (seat 1) lives left 2
- t336 kill bot 5 (seat 3) → bot 3 (seat 1)
- t465 died bot 3 (seat 1) lives left 1
- t465 kill bot 7 (seat 2) → bot 3 (seat 1)
- t569 star bot 7 (seat 2)
- t597 died bot 3 (seat 1) lives left 0
- t597 kill bot 5 (seat 3) → bot 3 (seat 1)
- t677 star bot 7 (seat 2)
- t682 died bot 5 (seat 3) lives left 2 (own_bomb)
- t1061 died bot 6 (seat 0) lives left 2 (own_bomb)

## Match 2  seed 17208999  ended tick 1200

0/shield P1 6 (k0 s0 L3 d0) | 1/boost P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -19.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -19.00 |

Highlights: none recorded.
