# Round 8300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.627e-04. entropy 0.0025.

Partition: 1 0 3 7 / 4 5 6 2

PPO: 0:-0.143 1:0.074 2:0.116 3:0.028 4:-0.025 5:-0.377 6:-0.049 7:-0.176

Reward terms, mean per network seat: dense +0.75, taken_out -11.22, place -12.50, idle -8.56, star_denied -0.09, total -31.63, idle windows 17.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 396608145  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3) | 7/shield P1 15 (k3 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |
| 2 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 12 | -160.29 |
| 3 | 7 net 7 free | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 16 | 51.00 |

Highlights:
- t459 died bot 3 (seat 2) lives left 2
- t459 kill bot 7 (seat 3) → bot 3 (seat 2)
- t734 died bot 3 (seat 2) lives left 1
- t734 kill bot 7 (seat 3) → bot 3 (seat 2)
- t983 died bot 3 (seat 2) lives left 0
- t983 kill bot 7 (seat 3) → bot 3 (seat 2)

## Match 2  seed 117263127  ended tick 1200

4/shield P2 6 (k0 s0 L3 d0) | 5/shield P1 8 (k0 s1 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -42.58 |
| 1 | 5 net 5 free | shield | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 5 | 49.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -41.08 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |

Highlights:
- t305 star bot 5 (seat 1)
