# Round 1320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.619e-04. entropy 0.0088.

Partition: 2 6 7 0 / 5 3 1 4

PPO: 0:-0.137 1:0.013 2:-0.044 3:-0.161 4:-0.338 5:-0.214 6:-0.627 7:-0.225

Reward terms, mean per network seat: dense +0.44, taken_out +0.00, place -12.50, idle -6.25, star_denied -0.38, total -18.69, idle windows 12.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 87523329  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 6/pierce P1 10 (k0 s2 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -42.83 |
| 1 | 6 net 6 free | pierce | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 4 | 51.50 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -44.83 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -39.33 |

Highlights:
- t270 star bot 6 (seat 1)
- t314 star bot 6 (seat 1)

## Match 2  seed 872750346  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 8 (k0 s1 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 4/shield P2 8 (k0 s1 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -59.50 |
| 1 | 3 net 3 locked | cloak | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 13 | 19.75 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -57.50 |
| 3 | 4 net 4 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 6 | 23.25 |

Highlights:
- t179 star bot 3 (seat 1)
- t437 star bot 4 (seat 3)
