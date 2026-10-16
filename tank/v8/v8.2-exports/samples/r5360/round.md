# Round 5360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.993e-04. entropy 0.0052.

Partition: 0 6 3 2 / 5 4 1 7

PPO: 0:-0.133 1:-0.113 2:-0.067 3:-0.071 4:-0.095 5:-0.373 6:0.208 7:-0.079

Reward terms, mean per network seat: dense +2.06, taken_out -11.85, place -12.50, idle -5.88, star_denied -0.66, total -28.82, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 302574010  ended tick 1200

0/shield P1 18 (k2 s3 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 3/cloak P3 6 (k0 s0 L3 d0) | 2/pierce P2 8 (k0 s2 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 3 | True | 5 | 58.50 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -99.94 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -52.25 |
| 3 | 2 net 2 locked | pierce | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 15 | -16.07 |

Highlights:
- t326 star bot 0 (seat 0)
- t330 star bot 2 (seat 3)
- t413 star bot 2 (seat 3)
- t432 star bot 0 (seat 0)
- t799 died bot 6 (seat 1) lives left 2
- t799 kill bot 0 (seat 0) → bot 6 (seat 1)
- t1082 died bot 2 (seat 3) lives left 2
- t1082 kill bot 0 (seat 0) → bot 2 (seat 3)
- t1122 star bot 0 (seat 0)

## Match 2  seed 240290997  ended tick 1200

5/shield P1 10 (k0 s2 L3 d0) | 4/shield P2 7 (k1 s0 L2 d1) | 1/boost P3 7 (k1 s0 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 7 | 50.00 |
| 1 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -31.87 |
| 2 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 2 | -66.43 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -72.50 |

Highlights:
- t179 star bot 5 (seat 0)
- t230 star bot 5 (seat 0)
- t276 died bot 1 (seat 2) lives left 2
- t276 kill bot 4 (seat 1) → bot 1 (seat 2)
- t1075 died bot 4 (seat 1) lives left 2
- t1075 kill bot 1 (seat 2) → bot 4 (seat 1)
