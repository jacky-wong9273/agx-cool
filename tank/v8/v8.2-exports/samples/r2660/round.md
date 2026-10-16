# Round 2660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.519e-04. entropy 0.0076.

Partition: 6 0 7 2 / 1 3 5 4

PPO: 0:-0.100 1:-0.166 2:-0.032 3:0.030 4:-0.052 5:0.616 6:-0.296 7:0.367

Reward terms, mean per network seat: dense +3.88, taken_out -18.83, place -12.50, idle -3.69, star_denied -1.50, total -32.64, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 32578567  ended tick 1200

6/shield P1 12 (k0 s3 L3 d0) | 0/shield P2 10 (k0 s3 L2 d1) | 7/shield P4 9 (k1 s0 L3 d0) | 2/pierce P3 10 (k0 s3 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 11 | 48.50 |
| 1 | 0 net 0 locked | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 9 | -54.44 |
| 2 | 7 net 7 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -67.25 |
| 3 | 2 net 2 locked | pierce | P3 | 10 | 0 | 3 | 2 | 1 | 1 | 1 | True | 3 | -48.75 |

Highlights:
- t139 star bot 0 (seat 1)
- t706 died bot 0 (seat 1) lives left 2
- t706 kill bot 7 (seat 2) → bot 0 (seat 1)
- t777 died bot 2 (seat 3) lives left 2 (own_bomb)
- t806 star bot 6 (seat 0)
- t877 star bot 0 (seat 1)
- t960 star bot 0 (seat 1)
- t1015 star bot 2 (seat 3)
- t1050 star bot 2 (seat 3)
- t1146 star bot 6 (seat 0)
- t1150 star bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 874959999  ended tick 1200

1/boost P3 11 (k1 s1 L3 d0) | 3/cloak P1 16 (k0 s6 L2 d1) | 5/boost P4 2 (k0 s0 L1 d2) | 4/shield P2 12 (k2 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 12 | -43.50 |
| 1 | 3 net 3 locked | cloak | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 1 | 18.96 |
| 2 | 5 net 5 free | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 3 | -115.42 |
| 3 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 5 | 0.75 |

Highlights:
- t118 star bot 3 (seat 1)
- t213 star bot 3 (seat 1)
- t424 star bot 1 (seat 0)
- t446 died bot 5 (seat 2) lives left 2
- t446 kill bot 4 (seat 3) → bot 5 (seat 2)
- t484 died bot 3 (seat 1) lives left 2
- t484 kill bot 1 (seat 0) → bot 3 (seat 1)
- t848 star bot 3 (seat 1)
- t850 star bot 3 (seat 1)
- t1119 died bot 5 (seat 2) lives left 1
- t1119 kill bot 4 (seat 3) → bot 5 (seat 2)
- t1122 star bot 3 (seat 1)
- t1136 star bot 3 (seat 1)
