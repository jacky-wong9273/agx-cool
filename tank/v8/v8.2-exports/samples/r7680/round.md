# Round 7680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.143e-04. entropy 0.0031.

Partition: 4 0 7 6 / 5 1 3 2

PPO: 0:-0.012 1:0.034 2:0.098 3:-0.027 4:0.006 5:-0.102 6:-0.049 7:-0.056

Reward terms, mean per network seat: dense +3.19, taken_out -14.88, place -12.50, idle -3.94, star_denied -1.03, total -29.16, idle windows 7.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1017378269  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 0/shield P1 17 (k1 s4 L3 d0) | 7/shield P2 12 (k0 s3 L3 d0) | 6/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -91.08 |
| 1 | 0 net 0 locked | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 4 | 58.25 |
| 2 | 7 net 7 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 7 | 1.50 |
| 3 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 7 | -83.33 |

Highlights:
- t184 star bot 7 (seat 2)
- t200 star bot 7 (seat 2)
- t268 star bot 0 (seat 1)
- t354 star bot 0 (seat 1)
- t540 died bot 6 (seat 3) lives left 2
- t540 kill bot 0 (seat 1) → bot 6 (seat 3)
- t690 star bot 7 (seat 2)
- t906 star bot 0 (seat 1)
- t948 died bot 4 (seat 0) lives left 2
- t948 kill bot 6 (seat 3) → bot 4 (seat 0)
- t1092 star bot 0 (seat 1)

## Match 2  seed 886423523  ended tick 1200

5/shield P2 9 (k1 s1 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 3/cloak P1 13 (k1 s3 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 8 | -28.43 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -55.50 |
| 2 | 3 net 3 locked | cloak | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 1 | True | 1 | 22.27 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 12 | -57.00 |

Highlights:
- t418 star bot 5 (seat 0)
- t681 died bot 3 (seat 2) lives left 2
- t681 kill bot 5 (seat 0) → bot 3 (seat 2)
- t768 star bot 3 (seat 2)
- t781 star bot 3 (seat 2)
- t819 died bot 5 (seat 0) lives left 2
- t819 kill bot 3 (seat 2) → bot 5 (seat 0)
- t820 star bot 3 (seat 2)
