# Round 4780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.812e-04. entropy 0.0057.

Partition: 0 6 2 4 / 7 1 3 5

PPO: 0:-0.046 1:-0.049 2:0.002 3:-0.103 4:0.071 5:-0.056 6:1.639 7:0.017

Reward terms, mean per network seat: dense +3.50, taken_out -28.75, place -12.50, idle -4.31, star_denied -0.94, total -43.00, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 331009512  ended tick 1200

0/shield P1 14 (k2 s1 L3 d0) | 6/shield P3 6 (k0 s3 L0 d3) | 2/pierce P2 10 (k2 s0 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 3 | 54.75 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 3 | 0 | 3 | 0 | 0 | False | 2 | -138.43 |
| 2 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 0 | False | 6 | 0.40 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -99.59 |

Highlights:
- t178 star bot 6 (seat 1)
- t264 star bot 6 (seat 1)
- t305 star bot 6 (seat 1)
- t340 died bot 6 (seat 1) lives left 2
- t340 kill bot 0 (seat 0) → bot 6 (seat 1)
- t403 star bot 0 (seat 0)
- t476 died bot 6 (seat 1) lives left 1
- t476 kill bot 2 (seat 2) → bot 6 (seat 1)
- t801 died bot 4 (seat 3) lives left 2
- t801 kill bot 2 (seat 2) → bot 4 (seat 3)
- t1032 died bot 6 (seat 1) lives left 0
- t1032 kill bot 0 (seat 0) → bot 6 (seat 1)
- t1199 died bot 2 (seat 2) lives left 2 (own_bomb)

## Match 2  seed 895781066  ended tick 1200

7/shield P3 9 (k1 s0 L3 d0) | 1/boost P4 7 (k1 s0 L2 d1) | 3/cloak P1 14 (k0 s6 L1 d2) | 5/shield P2 10 (k2 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 3 | -40.50 |
| 1 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 17 | -77.86 |
| 2 | 3 net 3 locked | cloak | P1 | 14 | 0 | 6 | 1 | 2 | 0 | 3 | True | 3 | -2.20 |
| 3 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 18 | -40.58 |

Highlights:
- t305 star bot 3 (seat 2)
- t362 star bot 3 (seat 2)
- t375 star bot 3 (seat 2)
- t550 died bot 3 (seat 2) lives left 2
- t550 kill bot 1 (seat 1) → bot 3 (seat 2)
- t661 star bot 3 (seat 2)
- t666 died bot 5 (seat 3) lives left 2
- t666 kill bot 7 (seat 0) → bot 5 (seat 3)
- t730 star bot 3 (seat 2)
- t922 died bot 3 (seat 2) lives left 1
- t922 kill bot 5 (seat 3) → bot 3 (seat 2)
- t1030 star bot 3 (seat 2)
- t1094 died bot 1 (seat 1) lives left 2
- t1094 kill bot 5 (seat 3) → bot 1 (seat 1)
