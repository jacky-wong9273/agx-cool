# Round 3460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.594e-04. entropy 0.0069.

Partition: 5 3 0 7 / 1 6 2 4

PPO: 0:-0.033 1:-0.076 2:-0.016 3:-0.142 4:-0.112 5:-0.109 6:0.003 7:0.026

Reward terms, mean per network seat: dense +1.56, taken_out -14.21, place -12.50, idle -4.44, star_denied -0.38, total -29.96, idle windows 8.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 450115888  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 0/shield P1 13 (k3 s0 L2 d1) | 7/pierce P4 3 (k1 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -31.50 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 4 | -22.00 |
| 2 | 0 net 0 locked | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 5 | 12.15 |
| 3 | 7 net 7 free | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 7 | -123.87 |

Highlights:
- t409 died bot 0 (seat 2) lives left 2
- t409 kill bot 7 (seat 3) → bot 0 (seat 2)
- t532 died bot 7 (seat 3) lives left 2
- t532 kill bot 0 (seat 2) → bot 7 (seat 3)
- t1011 died bot 7 (seat 3) lives left 1
- t1011 kill bot 0 (seat 2) → bot 7 (seat 3)
- t1158 died bot 7 (seat 3) lives left 0
- t1158 kill bot 0 (seat 2) → bot 7 (seat 3)

## Match 2  seed 477250180  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 6/shield P2 10 (k0 s3 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0) | 4/shield P1 11 (k1 s1 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -59.00 |
| 1 | 6 net 6 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 4 | -10.69 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 5 | -54.00 |
| 3 | 4 net 4 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 10 | 49.25 |

Highlights:
- t250 star bot 4 (seat 3)
- t363 star bot 6 (seat 1)
- t550 star bot 6 (seat 1)
- t613 star bot 6 (seat 1)
- t1048 died bot 6 (seat 1) lives left 2
- t1048 kill bot 4 (seat 3) → bot 6 (seat 1)
