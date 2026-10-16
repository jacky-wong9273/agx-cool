# Round 7260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.567e-04. entropy 0.0035.

Partition: 1 2 4 6 / 3 0 7 5

PPO: 0:0.131 1:-0.015 2:0.054 3:0.108 4:-0.165 5:-0.015 6:0.134 7:0.006

Reward terms, mean per network seat: dense +3.50, taken_out -19.26, place -12.50, idle -3.19, star_denied -1.12, total -32.57, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 659705540  ended tick 1200

1/boost P2 12 (k0 s3 L3 d0) | 2/pierce P3 9 (k1 s1 L2 d1) | 4/shield P4 9 (k1 s0 L3 d0) | 6/shield P1 12 (k0 s4 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 13 | -2.75 |
| 1 | 2 net 2 locked | pierce | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 1 | True | 2 | -59.89 |
| 2 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 9 | -63.50 |
| 3 | 6 net 6 free | shield | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 3 | 16.08 |

Highlights:
- t191 star bot 2 (seat 1)
- t412 star bot 6 (seat 3)
- t529 star bot 6 (seat 3)
- t575 died bot 6 (seat 3) lives left 2
- t575 kill bot 2 (seat 1) → bot 6 (seat 3)
- t854 star bot 6 (seat 3)
- t951 died bot 2 (seat 1) lives left 2
- t951 kill bot 4 (seat 2) → bot 2 (seat 1)
- t1007 star bot 1 (seat 0)
- t1089 star bot 1 (seat 0)
- t1103 star bot 1 (seat 0)
- t1173 star bot 6 (seat 3)

## Match 2  seed 83443567  ended tick 1200

3/cloak P2 12 (k2 s0 L3 d0) | 0/shield P4 2 (k0 s0 L1 d2) | 7/shield P1 17 (k1 s4 L3 d0) | 5/shield P3 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 8 | 0.50 |
| 1 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 3 | -141.74 |
| 2 | 7 net 7 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 4 | 58.50 |
| 3 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 9 | -67.77 |

Highlights:
- t206 died bot 0 (seat 1) lives left 2
- t206 kill bot 3 (seat 0) → bot 0 (seat 1)
- t733 star bot 7 (seat 2)
- t773 died bot 0 (seat 1) lives left 1
- t773 kill bot 3 (seat 0) → bot 0 (seat 1)
- t848 star bot 7 (seat 2)
- t850 star bot 7 (seat 2)
- t905 star bot 7 (seat 2)
- t933 died bot 5 (seat 3) lives left 2
- t933 kill bot 7 (seat 2) → bot 5 (seat 3)
