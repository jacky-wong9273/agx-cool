# Round 7580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.239e-04. entropy 0.0032.

Partition: 0 7 6 2 / 3 5 1 4

PPO: 0:0.030 1:-0.092 2:0.006 3:0.007 4:0.779 5:-0.009 6:0.080 7:0.325

Reward terms, mean per network seat: dense +3.31, taken_out -17.18, place -12.50, idle -4.81, star_denied -1.03, total -32.21, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1024836685  ended tick 1200

0/shield P4 6 (k0 s0 L3 d0) | 7/shield P3 9 (k1 s1 L2 d1) | 6/shield P1 19 (k1 s6 L2 d1) | 2/pierce P2 13 (k1 s3 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -71.50 |
| 1 | 7 net 7 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 8 | -68.09 |
| 2 | 6 net 6 free | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 3 | 28.14 |
| 3 | 2 net 2 locked | pierce | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 1 | True | 3 | -24.54 |

Highlights:
- t185 star bot 2 (seat 3)
- t254 star bot 2 (seat 3)
- t383 star bot 2 (seat 3)
- t708 died bot 6 (seat 2) lives left 2
- t708 kill bot 7 (seat 1) → bot 6 (seat 2)
- t807 died bot 2 (seat 3) lives left 2
- t807 kill bot 6 (seat 2) → bot 2 (seat 3)
- t837 star bot 6 (seat 2)
- t854 died bot 7 (seat 1) lives left 2
- t854 kill bot 2 (seat 3) → bot 7 (seat 1)
- t958 star bot 6 (seat 2)
- t967 star bot 7 (seat 1)
- t1050 star bot 6 (seat 2)
- t1100 star bot 6 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 295907988  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 5/shield P2 8 (k0 s1 L3 d0) | 1/boost P1 9 (k1 s0 L3 d0) | 4/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 4 | -83.70 |
| 1 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 17 | -6.50 |
| 2 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | 45.75 |
| 3 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 12 | -77.23 |

Highlights:
- t380 star bot 5 (seat 1)
- t705 died bot 4 (seat 3) lives left 2
- t705 kill bot 1 (seat 2) → bot 4 (seat 3)
- t954 died bot 3 (seat 0) lives left 2
- t954 kill bot 4 (seat 3) → bot 3 (seat 0)
