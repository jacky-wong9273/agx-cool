# Round 5080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.388e-04. entropy 0.0054.

Partition: 7 3 5 1 / 2 4 0 6

PPO: 0:-0.083 1:-0.071 2:-0.103 3:0.061 4:0.168 5:-0.389 6:0.514 7:-0.459

Reward terms, mean per network seat: dense +2.94, taken_out -19.31, place -12.50, idle -5.50, star_denied -0.94, total -35.31, idle windows 11.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 305197247  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 3/cloak P1 14 (k0 s6 L1 d2) | 5/shield P3 9 (k1 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 11 | -25.00 |
| 1 | 3 net 3 locked | cloak | P1 | 14 | 0 | 6 | 1 | 2 | 0 | 3 | True | 1 | 4.46 |
| 2 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 9 | -24.00 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -70.50 |

Highlights:
- t161 died bot 3 (seat 1) lives left 2
- t161 kill bot 7 (seat 0) → bot 3 (seat 1)
- t284 star bot 3 (seat 1)
- t529 star bot 3 (seat 1)
- t625 star bot 3 (seat 1)
- t660 star bot 3 (seat 1)
- t953 star bot 3 (seat 1)
- t1000 star bot 3 (seat 1)
- t1129 died bot 3 (seat 1) lives left 1
- t1129 kill bot 5 (seat 2) → bot 3 (seat 1)

## Match 2  seed 383766981  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 0/shield P1 13 (k1 s4 L1 d2) | 6/shield P2 10 (k2 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -60.50 |
| 1 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -63.00 |
| 2 | 0 net 0 locked | shield | P1 | 13 | 1 | 4 | 1 | 2 | 0 | 2 | True | 4 | -8.58 |
| 3 | 6 net 6 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 4 | -35.37 |

Highlights:
- t121 star bot 0 (seat 2)
- t293 star bot 0 (seat 2)
- t336 died bot 0 (seat 2) lives left 2
- t336 kill bot 6 (seat 3) → bot 0 (seat 2)
- t577 star bot 0 (seat 2)
- t605 died bot 6 (seat 3) lives left 2
- t605 kill bot 0 (seat 2) → bot 6 (seat 3)
- t882 star bot 0 (seat 2)
- t946 died bot 0 (seat 2) lives left 1
- t946 kill bot 6 (seat 3) → bot 0 (seat 2)
