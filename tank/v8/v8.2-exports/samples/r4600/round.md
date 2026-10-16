# Round 4600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.065e-04. entropy 0.0059.

Partition: 0 5 6 3 / 4 1 7 2

PPO: 0:-0.067 1:-0.050 2:-0.050 3:-0.074 4:-0.143 5:-0.032 6:-0.094 7:0.143

Reward terms, mean per network seat: dense +0.38, taken_out -14.04, place -12.50, idle -7.06, star_denied -0.09, total -33.32, idle windows 14.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 490414660  ended tick 1200

0/shield P1 9 (k1 s0 L3 d0) | 5/shield P2 6 (k0 s0 L3 d0) | 6/shield P4 2 (k0 s0 L1 d2) | 3/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 6 | 49.00 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -31.50 |
| 2 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 6 | -119.86 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -31.00 |

Highlights:
- t493 died bot 6 (seat 2) lives left 2 (own_bomb)
- t1036 died bot 6 (seat 2) lives left 1
- t1036 kill bot 0 (seat 0) → bot 6 (seat 2)

## Match 2  seed 758533086  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 1/boost P2 7 (k1 s0 L2 d1) | 7/shield P1 9 (k1 s1 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -59.25 |
| 1 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -28.57 |
| 2 | 7 net 7 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 6 | 13.39 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -58.75 |

Highlights:
- t584 died bot 7 (seat 2) lives left 2
- t584 kill bot 1 (seat 1) → bot 7 (seat 2)
- t723 star bot 7 (seat 2)
- t924 died bot 1 (seat 1) lives left 2
- t924 kill bot 7 (seat 2) → bot 1 (seat 1)
