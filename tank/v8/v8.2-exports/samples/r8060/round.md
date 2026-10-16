# Round 8060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.810e-04. entropy 0.0027.

Partition: 2 6 5 4 / 7 0 3 1

PPO: 0:0.002 1:-0.022 2:-0.090 3:0.059 4:-0.064 5:-0.165 6:0.110 7:-0.182

Reward terms, mean per network seat: dense +1.31, taken_out -6.93, place -12.50, idle -5.50, star_denied -0.75, total -24.36, idle windows 11.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 929914979  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 5/shield P1 16 (k0 s5 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -31.75 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 4 | -23.25 |
| 2 | 5 net 5 free | shield | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 2 | 57.00 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 12 | -111.62 |

Highlights:
- t378 star bot 5 (seat 2)
- t400 star bot 5 (seat 2)
- t446 died bot 4 (seat 3) lives left 2 (own_bomb)
- t781 star bot 5 (seat 2)
- t957 star bot 5 (seat 2)
- t1161 star bot 5 (seat 2)

## Match 2  seed 842776873  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 0/shield P1 12 (k0 s3 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | -6.75 |
| 1 | 0 net 0 locked | shield | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 9 | 50.50 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -81.80 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -47.25 |

Highlights:
- t994 star bot 0 (seat 1)
- t1000 star bot 0 (seat 1)
- t1033 died bot 3 (seat 2) lives left 2
- t1033 kill bot 7 (seat 0) → bot 3 (seat 2)
- t1050 star bot 0 (seat 1)
