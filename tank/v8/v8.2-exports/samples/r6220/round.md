# Round 6220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.818e-04. entropy 0.0044.

Partition: 5 0 2 1 / 6 4 7 3

PPO: 0:-0.017 1:-0.128 2:-0.003 3:-0.002 4:-0.023 5:-0.026 6:0.187 7:-0.029

Reward terms, mean per network seat: dense +4.06, taken_out -9.48, place -12.50, idle -4.06, star_denied -1.59, total -23.57, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 427014696  ended tick 1200

5/shield P1 15 (k1 s3 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1) | 2/pierce P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 3 | True | 0 | 58.50 |
| 1 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 2 | -103.14 |
| 2 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -28.25 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 5 | -23.75 |

Highlights:
- t514 died bot 0 (seat 1) lives left 2
- t514 kill bot 5 (seat 0) → bot 0 (seat 1)
- t832 star bot 5 (seat 0)
- t854 star bot 5 (seat 0)
- t881 star bot 5 (seat 0)

## Match 2  seed 196796240  ended tick 1200

6/shield P2 12 (k0 s4 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 29 (k1 s10 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 4 | -34.91 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -63.50 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -64.00 |
| 3 | 3 net 3 locked | cloak | P1 | 29 | 1 | 10 | 3 | 0 | 0 | 2 | True | 2 | 70.50 |

Highlights:
- t206 star bot 6 (seat 0)
- t404 star bot 3 (seat 3)
- t484 star bot 3 (seat 3)
- t533 star bot 3 (seat 3)
- t604 died bot 6 (seat 0) lives left 2
- t604 kill bot 3 (seat 3) → bot 6 (seat 0)
- t605 star bot 3 (seat 3)
- t743 star bot 6 (seat 0)
- t764 star bot 6 (seat 0)
- t793 star bot 6 (seat 0)
- later star pickups omitted (kept the first 8)
