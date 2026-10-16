# Round 9960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.000e-04. entropy 0.0010.

Partition: 7 4 6 1 / 0 5 3 2

PPO: 0:0.117 1:-0.038 2:-0.005 3:0.101 4:1.192 5:-0.475 6:-0.012 7:-0.130

Reward terms, mean per network seat: dense +1.12, taken_out -24.75, place -12.50, idle -4.25, star_denied -0.28, total -40.65, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 239955877  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 6/shield P1 12 (k2 s0 L3 d0) | 1/boost P3 4 (k0 s1 L1 d2)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | -5.75 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 15 | -119.31 |
| 2 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 12 | 49.25 |
| 3 | 1 net 1 locked | boost | P3 | 4 | 0 | 1 | 1 | 2 | 0 | 1 | True | 5 | -127.70 |

Highlights:
- t68 died bot 4 (seat 1) lives left 2
- t68 kill bot 6 (seat 2) → bot 4 (seat 1)
- t86 star bot 1 (seat 3)
- t272 died bot 1 (seat 3) lives left 2
- t272 kill bot 6 (seat 2) → bot 1 (seat 3)
- t567 died bot 1 (seat 3) lives left 1
- t567 kill bot 7 (seat 0) → bot 1 (seat 3)

## Match 2  seed 637344404  ended tick 1200

0/shield P3 6 (k0 s0 L3 d0) | 5/shield P1 12 (k2 s0 L3 d0) | 3/cloak P2 6 (k0 s2 L1 d2) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 0 | -50.50 |
| 1 | 5 net 5 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 1 | 54.50 |
| 2 | 3 net 3 locked | cloak | P2 | 6 | 0 | 2 | 1 | 2 | 0 | 2 | True | 1 | -66.21 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -59.50 |

Highlights:
- t503 died bot 3 (seat 2) lives left 2
- t503 kill bot 5 (seat 1) → bot 3 (seat 2)
- t784 star bot 3 (seat 2)
- t842 died bot 3 (seat 2) lives left 1
- t842 kill bot 5 (seat 1) → bot 3 (seat 2)
- t1114 star bot 3 (seat 2)
