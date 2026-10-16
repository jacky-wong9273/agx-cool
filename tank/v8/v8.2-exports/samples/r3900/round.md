# Round 3900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.025e-04. entropy 0.0065.

Partition: 1 7 3 0 / 6 5 4 2

PPO: 0:-0.004 1:-0.041 2:-0.048 3:-0.038 4:0.064 5:-0.368 6:-0.037 7:-0.519

Reward terms, mean per network seat: dense +2.25, taken_out -3.32, place -12.50, idle -5.88, star_denied -0.94, total -20.38, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 418773755  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 7/shield P1 15 (k1 s3 L3 d0) | 3/cloak P2 12 (k0 s3 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 14 | -75.33 |
| 1 | 7 net 7 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 13 | 51.25 |
| 2 | 3 net 3 locked | cloak | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 2 | 3.75 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -48.00 |

Highlights:
- t415 star bot 3 (seat 2)
- t454 star bot 3 (seat 2)
- t772 star bot 3 (seat 2)
- t1063 star bot 7 (seat 1)
- t1089 star bot 7 (seat 1)
- t1104 star bot 7 (seat 1)
- t1142 died bot 1 (seat 0) lives left 2
- t1142 kill bot 7 (seat 1) → bot 1 (seat 0)

## Match 2  seed 707681951  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 5/shield P1 17 (k1 s4 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -27.50 |
| 1 | 5 net 5 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 5 | 57.50 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 16 | -92.20 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -32.50 |

Highlights:
- t209 star bot 5 (seat 1)
- t926 died bot 4 (seat 2) lives left 2
- t926 kill bot 5 (seat 1) → bot 4 (seat 2)
- t958 star bot 5 (seat 1)
- t1073 star bot 5 (seat 1)
- t1087 star bot 5 (seat 1)
