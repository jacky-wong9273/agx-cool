# Round 6280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.739e-04. entropy 0.0043.

Partition: 3 1 7 5 / 2 6 4 0

PPO: 0:0.095 1:-0.003 2:-0.047 3:-0.080 4:-0.039 5:0.043 6:0.026 7:-0.080

Reward terms, mean per network seat: dense +3.75, taken_out -11.37, place -12.50, idle -5.25, star_denied -1.41, total -26.78, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 935742932  ended tick 1200

3/cloak P1 15 (k1 s3 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 7/shield P3 10 (k0 s3 L2 d1) | 5/shield P2 12 (k0 s3 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 1 | True | 7 | 53.00 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -73.25 |
| 2 | 7 net 7 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 10 | -52.80 |
| 3 | 5 net 5 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 16 | -4.50 |

Highlights:
- t367 star bot 7 (seat 2)
- t390 star bot 7 (seat 2)
- t425 star bot 7 (seat 2)
- t894 star bot 5 (seat 3)
- t987 star bot 5 (seat 3)
- t1020 star bot 5 (seat 3)
- t1063 star bot 3 (seat 0)
- t1076 died bot 7 (seat 2) lives left 2
- t1076 kill bot 3 (seat 0) → bot 7 (seat 2)
- t1076 star bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 652617896  ended tick 1200

2/pierce P2 9 (k1 s0 L3 d0) | 6/shield P1 21 (k1 s6 L3 d0) | 4/shield P3 4 (k0 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 3 | 0.00 |
| 1 | 6 net 6 free | shield | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 1 | True | 3 | 62.50 |
| 2 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -97.42 |
| 3 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 11 | -101.75 |

Highlights:
- t413 died bot 0 (seat 3) lives left 2
- t413 kill bot 2 (seat 0) → bot 0 (seat 3)
- t560 died bot 4 (seat 2) lives left 2
- t560 kill bot 6 (seat 1) → bot 4 (seat 2)
- t766 star bot 6 (seat 1)
- t960 star bot 6 (seat 1)
- t1006 star bot 6 (seat 1)
- t1050 star bot 6 (seat 1)
- t1141 star bot 6 (seat 1)
- t1153 star bot 6 (seat 1)
