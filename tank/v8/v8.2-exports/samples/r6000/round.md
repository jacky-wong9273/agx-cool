# Round 6000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.110e-04. entropy 0.0046.

Partition: 4 0 5 1 / 3 6 2 7

PPO: 0:0.020 1:-0.030 2:0.039 3:0.039 4:0.042 5:0.594 6:0.023 7:0.049

Reward terms, mean per network seat: dense +5.25, taken_out -23.31, place -12.50, idle -3.38, star_denied -1.78, total -35.72, idle windows 6.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 755234482  ended tick 1200

4/shield P2 10 (k2 s0 L2 d1) | 0/shield P1 26 (k0 s11 L2 d1) | 5/shield P3 8 (k0 s2 L2 d1) | 1/boost P4 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 2 | True | 8 | -46.98 |
| 1 | 0 net 0 locked | shield | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 2 | True | 3 | 30.11 |
| 2 | 5 net 5 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 4 | -72.12 |
| 3 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -102.44 |

Highlights:
- t90 star bot 0 (seat 1)
- t163 star bot 5 (seat 2)
- t254 star bot 0 (seat 1)
- t304 star bot 0 (seat 1)
- t353 died bot 4 (seat 0) lives left 2 (own_bomb)
- t354 star bot 0 (seat 1)
- t418 star bot 0 (seat 1)
- t450 star bot 0 (seat 1)
- t503 star bot 5 (seat 2)
- t561 died bot 0 (seat 1) lives left 2
- t561 kill bot 4 (seat 0) → bot 0 (seat 1)
- t700 died bot 1 (seat 3) lives left 2
- t700 kill bot 4 (seat 0) → bot 1 (seat 3)
- t764 died bot 5 (seat 2) lives left 2
- t764 kill bot 1 (seat 3) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 20199295  ended tick 1200

3/cloak P3 8 (k0 s2 L2 d1) | 6/shield P1 15 (k1 s3 L3 d0) | 2/pierce P2 11 (k1 s1 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 4 | -66.45 |
| 1 | 6 net 6 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 5 | 55.25 |
| 2 | 2 net 2 locked | pierce | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 7 | 0.25 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -83.37 |

Highlights:
- t459 star bot 3 (seat 0)
- t529 star bot 3 (seat 0)
- t789 star bot 6 (seat 1)
- t800 star bot 6 (seat 1)
- t811 star bot 6 (seat 1)
- t852 died bot 3 (seat 0) lives left 2
- t852 kill bot 6 (seat 1) → bot 3 (seat 0)
- t923 star bot 2 (seat 2)
- t993 died bot 7 (seat 3) lives left 2
- t993 kill bot 2 (seat 2) → bot 7 (seat 3)
