# Round 1500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.510e-04. entropy 0.0087.

Partition: 4 0 7 6 / 3 1 2 5

PPO: 0:-0.094 1:-0.072 2:-0.004 3:-0.040 4:-0.027 5:0.022 6:0.515 7:-0.106

Reward terms, mean per network seat: dense +4.44, taken_out -24.15, place -12.50, idle -5.62, star_denied -1.41, total -39.24, idle windows 11.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 479438736  ended tick 1200

4/shield P2 10 (k2 s0 L2 d1) | 0/shield P3 9 (k1 s0 L3 d0) | 7/shield P1 22 (k0 s9 L2 d1) | 6/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 15 | -16.75 |
| 1 | 0 net 0 locked | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 14 | -46.75 |
| 2 | 7 net 7 free | shield | P1 | 22 | 0 | 9 | 2 | 1 | 0 | 2 | True | 6 | 44.98 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 20 | -94.33 |

Highlights:
- t240 star bot 7 (seat 2)
- t255 star bot 7 (seat 2)
- t419 star bot 7 (seat 2)
- t474 star bot 7 (seat 2)
- t500 star bot 7 (seat 2)
- t553 star bot 7 (seat 2)
- t600 star bot 7 (seat 2)
- t921 star bot 7 (seat 2)
- t944 died bot 6 (seat 3) lives left 2
- t944 kill bot 4 (seat 0) → bot 6 (seat 3)
- t976 died bot 7 (seat 2) lives left 2
- t976 kill bot 4 (seat 0) → bot 7 (seat 2)
- t1067 died bot 4 (seat 0) lives left 2
- t1067 kill bot 0 (seat 1) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 890004501  ended tick 1200

3/cloak P2 13 (k1 s2 L3 d0) | 1/boost P4 5 (k1 s0 L1 d2) | 2/pierce P3 6 (k0 s1 L2 d1) | 5/shield P1 16 (k2 s3 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 18 | -4.00 |
| 1 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 4 | -145.98 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 8 | -84.13 |
| 3 | 5 net 5 free | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 2 | True | 5 | 33.03 |

Highlights:
- t94 star bot 5 (seat 3)
- t126 star bot 2 (seat 2)
- t282 star bot 5 (seat 3)
- t296 star bot 3 (seat 0)
- t308 star bot 3 (seat 0)
- t312 died bot 1 (seat 1) lives left 2
- t312 kill bot 3 (seat 0) → bot 1 (seat 1)
- t546 died bot 2 (seat 2) lives left 2
- t546 kill bot 5 (seat 3) → bot 2 (seat 2)
- t578 died bot 1 (seat 1) lives left 1
- t578 kill bot 5 (seat 3) → bot 1 (seat 1)
- t892 died bot 5 (seat 3) lives left 2
- t892 kill bot 1 (seat 1) → bot 5 (seat 3)
- t1117 star bot 5 (seat 3)
