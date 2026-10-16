# Round 9300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.108e-04. entropy 0.0016.

Partition: 6 0 4 2 / 7 3 1 5

PPO: 0:0.063 1:0.049 2:-0.004 3:-0.145 4:0.073 5:0.738 6:-0.059 7:0.030

Reward terms, mean per network seat: dense +7.69, taken_out -23.32, place -12.50, idle -4.00, star_denied -2.44, total -34.57, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 125736779  ended tick 1200

6/shield P2 17 (k1 s5 L2 d1) | 0/shield P1 33 (k1 s13 L2 d1) | 4/shield P3 7 (k1 s0 L2 d1) | 2/pierce P4 7 (k1 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 17 | 1 | 5 | 2 | 1 | 0 | 2 | True | 2 | -9.09 |
| 1 | 0 net 0 locked | shield | P1 | 33 | 1 | 13 | 2 | 1 | 0 | 2 | True | 3 | 60.13 |
| 2 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 17 | -73.46 |
| 3 | 2 net 2 locked | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 17 | -102.51 |

Highlights:
- t184 star bot 6 (seat 0)
- t198 star bot 0 (seat 1)
- t219 star bot 0 (seat 1)
- t459 died bot 2 (seat 3) lives left 2
- t459 kill bot 0 (seat 1) → bot 2 (seat 3)
- t497 star bot 0 (seat 1)
- t500 star bot 0 (seat 1)
- t603 star bot 0 (seat 1)
- t631 star bot 0 (seat 1)
- t641 star bot 0 (seat 1)
- t1008 died bot 6 (seat 0) lives left 2
- t1008 kill bot 4 (seat 2) → bot 6 (seat 0)
- t1032 died bot 0 (seat 1) lives left 2
- t1032 kill bot 2 (seat 3) → bot 0 (seat 1)
- t1061 died bot 4 (seat 2) lives left 2
- t1061 kill bot 6 (seat 0) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 951734452  ended tick 1200

7/shield P3 7 (k1 s0 L2 d1) | 3/cloak P1 18 (k0 s8 L1 d2) | 1/boost P2 15 (k3 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 5 | -87.21 |
| 1 | 3 net 3 locked | cloak | P1 | 18 | 0 | 8 | 1 | 2 | 0 | 0 | False | 5 | 41.25 |
| 2 | 1 net 1 locked | boost | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 13 | 0.50 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 2 | -106.20 |

Highlights:
- t354 died bot 7 (seat 0) lives left 2
- t354 kill bot 1 (seat 2) → bot 7 (seat 0)
- t470 died bot 5 (seat 3) lives left 2
- t470 kill bot 7 (seat 0) → bot 5 (seat 3)
- t577 star bot 3 (seat 1)
- t600 star bot 3 (seat 1)
- t650 star bot 3 (seat 1)
- t705 star bot 3 (seat 1)
- t727 star bot 3 (seat 1)
- t990 died bot 3 (seat 1) lives left 2
- t990 kill bot 1 (seat 2) → bot 3 (seat 1)
- t1071 star bot 3 (seat 1)
- t1080 star bot 3 (seat 1)
- t1090 star bot 3 (seat 1)
- t1177 died bot 3 (seat 1) lives left 1
- t1177 kill bot 1 (seat 2) → bot 3 (seat 1)
