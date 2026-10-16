# Round 1260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.653e-04. entropy 0.0089.

Partition: 7 6 4 3 / 5 1 0 2

PPO: 0:-0.022 1:0.013 2:0.069 3:-0.205 4:-0.135 5:-0.049 6:0.562 7:-0.373

Reward terms, mean per network seat: dense +1.69, taken_out -9.04, place -12.50, idle -5.19, star_denied -0.75, total -25.79, idle windows 10.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 109144529  ended tick 1200

7/shield P3 9 (k1 s0 L3 d0) | 6/shield P1 10 (k0 s3 L2 d1) | 4/shield P2 10 (k0 s2 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 21 | -49.25 |
| 1 | 6 net 6 free | shield | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 10 | 41.78 |
| 2 | 4 net 4 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 9 | -1.25 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 21 | -121.89 |

Highlights:
- t158 died bot 3 (seat 3) lives left 2 (own_bomb)
- t336 star bot 4 (seat 2)
- t386 star bot 6 (seat 1)
- t400 star bot 6 (seat 1)
- t403 star bot 4 (seat 2)
- t450 star bot 6 (seat 1)
- t1120 died bot 6 (seat 1) lives left 2
- t1120 kill bot 7 (seat 0) → bot 6 (seat 1)

## Match 2  seed 799419809  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 1/boost P2 9 (k1 s0 L3 d0) | 0/shield P1 12 (k0 s3 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -45.75 |
| 1 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 8 | -2.25 |
| 2 | 0 net 0 locked | shield | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 2 | 54.50 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 3 | -82.23 |

Highlights:
- t120 star bot 0 (seat 2)
- t221 star bot 0 (seat 2)
- t250 star bot 0 (seat 2)
- t984 died bot 2 (seat 3) lives left 2
- t984 kill bot 1 (seat 1) → bot 2 (seat 3)
