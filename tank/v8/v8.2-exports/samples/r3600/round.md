# Round 3600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.417e-04. entropy 0.0068.

Partition: 3 5 4 0 / 1 2 7 6

PPO: 0:-0.042 1:0.048 2:-0.100 3:-0.075 4:-0.004 5:0.360 6:0.329 7:-0.058

Reward terms, mean per network seat: dense +1.81, taken_out -16.84, place -12.50, idle -4.69, star_denied -0.66, total -32.87, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 959120267  ended tick 1200

3/cloak P1 10 (k0 s3 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1) | 4/shield P4 7 (k1 s0 L2 d1) | 0/shield P2 10 (k0 s2 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 3 | 24.94 |
| 1 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 3 | -97.42 |
| 2 | 4 net 4 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 1 | 0 | False | 13 | -56.54 |
| 3 | 0 net 0 locked | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 3 | 1.25 |

Highlights:
- t151 star bot 3 (seat 0)
- t264 died bot 5 (seat 1) lives left 2
- t264 kill bot 4 (seat 2) → bot 5 (seat 1)
- t344 star bot 0 (seat 3)
- t805 star bot 3 (seat 0)
- t831 died bot 3 (seat 0) lives left 2
- t831 kill bot 5 (seat 1) → bot 3 (seat 0)
- t1018 star bot 0 (seat 3)
- t1025 star bot 3 (seat 0)
- t1197 died bot 4 (seat 2) lives left 2 (own_bomb)

## Match 2  seed 13533118  ended tick 1200

1/boost P1 9 (k1 s0 L3 d0) | 2/pierce P3 7 (k1 s0 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0) | 6/shield P2 8 (k0 s2 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 23 | 41.00 |
| 1 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 8 | -64.52 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -70.50 |
| 3 | 6 net 6 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 1 | True | 2 | -41.17 |

Highlights:
- t216 star bot 6 (seat 3)
- t435 died bot 6 (seat 3) lives left 2
- t435 kill bot 2 (seat 1) → bot 6 (seat 3)
- t819 star bot 6 (seat 3)
- t937 died bot 2 (seat 1) lives left 2
- t937 kill bot 1 (seat 0) → bot 2 (seat 1)
