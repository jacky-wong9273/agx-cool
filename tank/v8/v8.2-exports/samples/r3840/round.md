# Round 3840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.105e-04. entropy 0.0065.

Partition: 3 2 7 0 / 1 4 5 6

PPO: 0:-0.106 1:-0.064 2:-0.036 3:0.030 4:-0.492 5:1.621 6:0.013 7:-0.031

Reward terms, mean per network seat: dense +2.06, taken_out -17.17, place -12.50, idle -7.12, star_denied -0.56, total -35.30, idle windows 14.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 442741206  ended tick 1200

3/cloak P1 15 (k1 s3 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 7/pierce P2 10 (k0 s3 L2 d1) | 0/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 2 | 56.25 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -63.50 |
| 2 | 7 net 7 free | pierce | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 12 | -6.43 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -63.50 |

Highlights:
- t294 star bot 7 (seat 2)
- t300 star bot 7 (seat 2)
- t323 star bot 7 (seat 2)
- t763 star bot 3 (seat 0)
- t880 star bot 3 (seat 0)
- t1056 star bot 3 (seat 0)
- t1155 died bot 7 (seat 2) lives left 2
- t1155 kill bot 3 (seat 0) → bot 7 (seat 2)

## Match 2  seed 216200409  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 4/shield P2 9 (k1 s0 L3 d0) | 5/shield P3 5 (k1 s0 L1 d2) | 6/shield P1 10 (k2 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -99.99 |
| 1 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | -4.00 |
| 2 | 5 net 5 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 6 | -120.64 |
| 3 | 6 net 6 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 11 | 19.44 |

Highlights:
- t475 died bot 5 (seat 2) lives left 2
- t475 kill bot 6 (seat 3) → bot 5 (seat 2)
- t613 died bot 5 (seat 2) lives left 1
- t613 kill bot 4 (seat 1) → bot 5 (seat 2)
- t781 died bot 6 (seat 3) lives left 2
- t781 kill bot 5 (seat 2) → bot 6 (seat 3)
- t813 died bot 1 (seat 0) lives left 2
- t813 kill bot 6 (seat 3) → bot 1 (seat 0)
