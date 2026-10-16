# Round 9080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.187e-04. entropy 0.0018.

Partition: 4 2 6 0 / 5 3 1 7

PPO: 0:-0.038 1:0.062 2:0.145 3:0.009 4:-0.034 5:-0.041 6:-0.070 7:-0.382

Reward terms, mean per network seat: dense +6.12, taken_out -22.40, place -12.50, idle -5.00, star_denied -1.78, total -35.56, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1073409434  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 2/pierce P2 10 (k2 s0 L2 d1) | 6/shield P3 7 (k1 s0 L2 d1) | 0/shield P1 37 (k1 s15 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -82.29 |
| 1 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 13 | -51.34 |
| 2 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 5 | -48.44 |
| 3 | 0 net 0 locked | shield | P1 | 37 | 1 | 15 | 2 | 1 | 0 | 1 | True | 2 | 46.27 |

Highlights:
- t153 star bot 0 (seat 3)
- t217 star bot 0 (seat 3)
- t280 star bot 0 (seat 3)
- t292 died bot 2 (seat 1) lives left 2
- t292 kill bot 6 (seat 2) → bot 2 (seat 1)
- t441 star bot 0 (seat 3)
- t479 star bot 0 (seat 3)
- t500 star bot 0 (seat 3)
- t550 star bot 0 (seat 3)
- t617 star bot 0 (seat 3)
- t687 died bot 0 (seat 3) lives left 2
- t687 kill bot 2 (seat 1) → bot 0 (seat 3)
- t1128 died bot 4 (seat 0) lives left 2
- t1128 kill bot 0 (seat 3) → bot 4 (seat 0)
- t1166 died bot 6 (seat 2) lives left 2
- t1166 kill bot 2 (seat 1) → bot 6 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 738698675  ended tick 1200

5/shield P3 10 (k2 s0 L2 d1) | 3/cloak P2 11 (k1 s3 L1 d2) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P1 12 (k2 s1 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 18 | -66.76 |
| 1 | 3 net 3 locked | cloak | P2 | 11 | 1 | 3 | 1 | 2 | 0 | 3 | True | 4 | -48.65 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -75.11 |
| 3 | 7 net 7 free | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 4 | 41.87 |

Highlights:
- t625 died bot 3 (seat 1) lives left 2
- t625 kill bot 7 (seat 3) → bot 3 (seat 1)
- t808 star bot 3 (seat 1)
- t860 star bot 3 (seat 1)
- t861 star bot 7 (seat 3)
- t900 star bot 3 (seat 1)
- t925 died bot 5 (seat 0) lives left 2
- t925 kill bot 3 (seat 1) → bot 5 (seat 0)
- t1002 died bot 3 (seat 1) lives left 1
- t1002 kill bot 7 (seat 3) → bot 3 (seat 1)
- t1062 died bot 7 (seat 3) lives left 2
- t1062 kill bot 5 (seat 0) → bot 7 (seat 3)
- t1133 died bot 1 (seat 2) lives left 2
- t1133 kill bot 5 (seat 0) → bot 1 (seat 2)
