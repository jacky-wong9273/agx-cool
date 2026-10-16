# Round 8520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.478e-04. entropy 0.0023.

Partition: 5 1 3 7 / 4 6 0 2

PPO: 0:-0.033 1:0.009 2:-0.049 3:0.011 4:0.699 5:-0.062 6:-0.131 7:-0.087

Reward terms, mean per network seat: dense +3.50, taken_out -10.06, place -12.50, idle -7.50, star_denied -1.31, total -27.88, idle windows 15.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 662813878  ended tick 1200

5/shield P3 9 (k1 s0 L3 d0) | 1/boost P2 10 (k0 s3 L2 d1) | 3/cloak P1 24 (k0 s9 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 13 | -47.50 |
| 1 | 1 net 1 locked | boost | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 11 | -38.53 |
| 2 | 3 net 3 locked | cloak | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 1 | True | 1 | 65.75 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -71.50 |

Highlights:
- t213 star bot 3 (seat 2)
- t264 star bot 3 (seat 2)
- t337 star bot 3 (seat 2)
- t345 star bot 1 (seat 1)
- t350 star bot 3 (seat 2)
- t530 star bot 3 (seat 2)
- t631 star bot 3 (seat 2)
- t648 died bot 1 (seat 1) lives left 2
- t648 kill bot 5 (seat 0) → bot 1 (seat 1)
- t660 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 199170870  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 6/shield P2 6 (k0 s0 L3 d0) | 0/shield P1 13 (k1 s2 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 23 | -119.24 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.50 |
| 2 | 0 net 0 locked | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 8 | 53.00 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.50 |

Highlights:
- t174 star bot 0 (seat 2)
- t261 died bot 4 (seat 0) lives left 2
- t261 kill bot 0 (seat 2) → bot 4 (seat 0)
- t270 star bot 0 (seat 2)
