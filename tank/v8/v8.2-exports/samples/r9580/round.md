# Round 9580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.039e-04. entropy 0.0014.

Partition: 4 5 3 6 / 0 2 1 7

PPO: 0:0.060 1:0.027 2:0.051 3:-0.086 4:0.050 5:-0.032 6:0.797 7:0.159

Reward terms, mean per network seat: dense +3.00, taken_out -15.20, place -12.50, idle -4.88, star_denied -0.94, total -30.52, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 408480004  ended tick 1200

4/shield P3 9 (k1 s0 L3 d0) | 5/shield P2 9 (k1 s2 L1 d2) | 3/cloak P1 16 (k2 s2 L3 d0) | 6/shield P4 6 (k0 s2 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 22 | -50.00 |
| 1 | 5 net 5 free | shield | P2 | 9 | 1 | 2 | 1 | 2 | 0 | 3 | True | 2 | -40.38 |
| 2 | 3 net 3 locked | cloak | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 2 | True | 6 | 55.50 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 16 | -112.81 |

Highlights:
- t557 died bot 5 (seat 1) lives left 2
- t557 kill bot 3 (seat 2) → bot 5 (seat 1)
- t687 died bot 6 (seat 3) lives left 2
- t687 kill bot 5 (seat 1) → bot 6 (seat 3)
- t770 star bot 5 (seat 1)
- t834 star bot 6 (seat 3)
- t866 star bot 6 (seat 3)
- t948 star bot 3 (seat 2)
- t950 star bot 3 (seat 2)
- t954 star bot 5 (seat 1)
- t1066 died bot 6 (seat 3) lives left 1
- t1066 kill bot 4 (seat 0) → bot 6 (seat 3)
- t1153 died bot 5 (seat 1) lives left 1
- t1153 kill bot 3 (seat 2) → bot 5 (seat 1)

## Match 2  seed 483596126  ended tick 1200

0/shield P3 8 (k0 s1 L3 d0) | 2/pierce P1 10 (k0 s3 L2 d1) | 1/boost P2 9 (k1 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 0 | -39.75 |
| 1 | 2 net 2 locked | pierce | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 12 | 13.32 |
| 2 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -7.50 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 2 | -62.50 |

Highlights:
- t200 star bot 2 (seat 1)
- t273 star bot 0 (seat 0)
- t355 star bot 2 (seat 1)
- t657 died bot 2 (seat 1) lives left 2
- t657 kill bot 1 (seat 2) → bot 2 (seat 1)
- t745 star bot 2 (seat 1)
