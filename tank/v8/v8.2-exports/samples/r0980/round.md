# Round 980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.789e-04. entropy 0.0091.

Partition: 3 4 5 0 / 6 1 2 7

PPO: 0:-0.109 1:-0.121 2:-0.035 3:0.014 4:-0.332 5:-0.041 6:1.032 7:-0.028

Reward terms, mean per network seat: dense +2.81, taken_out -27.11, place -12.50, idle -3.75, star_denied -0.84, total -41.40, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 309773188  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 4/shield P1 12 (k2 s0 L3 d0) | 5/pierce P3 6 (k0 s0 L3 d0) | 0/shield P2 10 (k0 s3 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 15 | -84.44 |
| 1 | 4 net 4 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 18 | 45.75 |
| 2 | 5 net 5 free | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 2 | -42.25 |
| 3 | 0 net 0 locked | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 2 | -31.74 |

Highlights:
- t186 star bot 0 (seat 3)
- t251 star bot 0 (seat 3)
- t653 star bot 0 (seat 3)
- t662 died bot 0 (seat 3) lives left 2
- t662 kill bot 4 (seat 1) → bot 0 (seat 3)
- t1031 died bot 3 (seat 0) lives left 2
- t1031 kill bot 4 (seat 1) → bot 3 (seat 0)

## Match 2  seed 611890190  ended tick 1200

6/shield P4 5 (k1 s0 L1 d2) | 1/boost P2 10 (k2 s0 L2 d1) | 2/pierce P3 6 (k0 s2 L1 d2) | 7/shield P1 18 (k2 s4 L2 d1)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 6 | -122.60 |
| 1 | 1 net 1 locked | boost | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 7 | -28.08 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 2 | 1 | 2 | 1 | 3 | True | 7 | -106.65 |
| 3 | 7 net 7 free | shield | P1 | 18 | 2 | 4 | 2 | 1 | 0 | 1 | True | 3 | 38.85 |

Highlights:
- t332 died bot 6 (seat 0) lives left 2
- t332 kill bot 7 (seat 3) → bot 6 (seat 0)
- t429 died bot 2 (seat 2) lives left 2
- t429 kill bot 6 (seat 0) → bot 2 (seat 2)
- t565 star bot 2 (seat 2)
- t821 died bot 1 (seat 1) lives left 2
- t821 kill bot 7 (seat 3) → bot 1 (seat 1)
- t924 died bot 2 (seat 2) lives left 1 (own_bomb)
- t935 died bot 7 (seat 3) lives left 2
- t935 kill bot 1 (seat 1) → bot 7 (seat 3)
- t1042 died bot 6 (seat 0) lives left 1
- t1042 kill bot 1 (seat 1) → bot 6 (seat 0)
- t1056 star bot 2 (seat 2)
- t1058 star bot 7 (seat 3)
- t1095 star bot 7 (seat 3)
- t1100 star bot 7 (seat 3)
- t1121 star bot 7 (seat 3)
