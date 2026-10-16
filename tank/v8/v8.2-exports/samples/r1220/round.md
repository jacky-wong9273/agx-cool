# Round 1220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.674e-04. entropy 0.0089.

Partition: 4 6 3 0 / 7 1 5 2

PPO: 0:-0.072 1:-0.127 2:0.030 3:-0.131 4:0.057 5:-0.208 6:-0.009 7:-0.212

Reward terms, mean per network seat: dense +1.12, taken_out -12.32, place -12.50, idle -6.19, star_denied -0.28, total -30.17, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1072496872  ended tick 1200

4/shield P2 6 (k0 s0 L3 d0) | 6/shield P1 10 (k2 s0 L2 d1) | 3/cloak P4 5 (k1 s0 L1 d2) | 0/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |
| 1 | 6 net 6 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 10 | 28.29 |
| 2 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 7 | -110.01 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -25.00 |

Highlights:
- t748 died bot 3 (seat 2) lives left 2
- t748 kill bot 6 (seat 1) → bot 3 (seat 2)
- t934 died bot 6 (seat 1) lives left 2
- t934 kill bot 3 (seat 2) → bot 6 (seat 1)
- t1007 died bot 3 (seat 2) lives left 1
- t1007 kill bot 6 (seat 1) → bot 3 (seat 2)

## Match 2  seed 974534847  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 5/boost P3 6 (k0 s0 L3 d0) | 2/pierce P1 12 (k0 s3 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | -7.25 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 5 | -97.11 |
| 2 | 5 net 5 free | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -51.75 |
| 3 | 2 net 2 locked | pierce | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 3 | 53.50 |

Highlights:
- t453 star bot 2 (seat 3)
- t512 star bot 2 (seat 3)
- t567 star bot 2 (seat 3)
- t731 died bot 1 (seat 1) lives left 2
- t731 kill bot 7 (seat 0) → bot 1 (seat 1)
