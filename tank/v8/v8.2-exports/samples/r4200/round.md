# Round 4200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.620e-04. entropy 0.0062.

Partition: 0 6 2 4 / 3 5 1 7

PPO: 0:0.079 1:-0.067 2:0.031 3:0.071 4:-0.030 5:-0.137 6:0.025 7:0.211

Reward terms, mean per network seat: dense +5.00, taken_out -25.16, place -12.50, idle -4.88, star_denied -1.59, total -39.12, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 839337962  ended tick 1200

0/shield P2 9 (k1 s1 L2 d1) | 6/shield P1 12 (k2 s0 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2) | 4/shield P3 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 9 | 1 | 1 | 2 | 1 | 1 | 2 | True | 5 | -43.65 |
| 1 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 17 | 47.25 |
| 2 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 13 | -143.49 |
| 3 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 17 | -67.26 |

Highlights:
- t204 star bot 0 (seat 0)
- t335 died bot 0 (seat 0) lives left 2 (own_bomb)
- t403 died bot 2 (seat 2) lives left 2
- t403 kill bot 6 (seat 1) → bot 2 (seat 2)
- t734 died bot 2 (seat 2) lives left 1
- t734 kill bot 0 (seat 0) → bot 2 (seat 2)
- t991 died bot 4 (seat 3) lives left 2
- t991 kill bot 6 (seat 1) → bot 4 (seat 3)

## Match 2  seed 374272149  ended tick 1200

3/cloak P1 23 (k1 s9 L1 d2) | 5/shield P2 13 (k1 s3 L2 d1) | 1/boost P3 12 (k2 s0 L3 d0) | 7/shield P4 12 (k0 s4 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 23 | 1 | 9 | 1 | 2 | 0 | 1 | True | 2 | 15.39 |
| 1 | 5 net 5 free | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 6 | -6.39 |
| 2 | 1 net 1 locked | boost | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 14 | -46.00 |
| 3 | 7 net 7 free | shield | P4 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 4 | -68.85 |

Highlights:
- t156 star bot 3 (seat 0)
- t339 star bot 3 (seat 0)
- t389 star bot 7 (seat 3)
- t408 star bot 7 (seat 3)
- t431 star bot 7 (seat 3)
- t494 star bot 3 (seat 0)
- t500 star bot 7 (seat 3)
- t550 star bot 3 (seat 0)
- t747 died bot 3 (seat 0) lives left 2
- t747 kill bot 5 (seat 1) → bot 3 (seat 0)
- t973 died bot 3 (seat 0) lives left 1
- t973 kill bot 1 (seat 2) → bot 3 (seat 0)
- t1088 died bot 7 (seat 3) lives left 2
- t1088 kill bot 1 (seat 2) → bot 7 (seat 3)
- t1115 died bot 5 (seat 1) lives left 2
- t1115 kill bot 3 (seat 0) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
