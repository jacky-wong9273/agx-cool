# Round 1560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.471e-04. entropy 0.0086.

Partition: 6 2 4 3 / 7 5 0 1

PPO: 0:-0.096 1:-0.168 2:-0.080 3:-0.038 4:0.951 5:-0.000 6:-0.340 7:-0.033

Reward terms, mean per network seat: dense +1.56, taken_out -26.61, place -12.50, idle -5.38, star_denied -0.12, total -43.05, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1014953735  ended tick 1200

6/shield P1 12 (k2 s0 L3 d0) | 2/pierce P2 12 (k2 s0 L3 d0) | 4/shield P3 2 (k0 s0 L1 d2) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 15 | 22.50 |
| 1 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 16 | 23.00 |
| 2 | 4 net 4 free | shield | P3 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 21 | -131.08 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | False | 3 | -73.16 |

Highlights:
- t453 died bot 4 (seat 2) lives left 2
- t453 kill bot 2 (seat 1) → bot 4 (seat 2)
- t834 died bot 4 (seat 2) lives left 1
- t834 kill bot 2 (seat 1) → bot 4 (seat 2)
- t1004 died bot 3 (seat 3) lives left 2
- t1004 kill bot 6 (seat 0) → bot 3 (seat 3)
- t1173 died bot 3 (seat 3) lives left 1
- t1173 kill bot 6 (seat 0) → bot 3 (seat 3)

## Match 2  seed 261844458  ended tick 1200

7/cloak P3 4 (k0 s0 L2 d1) | 5/shield P1 16 (k2 s2 L3 d0) | 0/shield P4 0 (k0 s0 L0 d3) | 1/boost P2 12 (k2 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -66.55 |
| 1 | 5 net 5 free | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 1 | True | 5 | 56.50 |
| 2 | 0 net 0 locked | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 2 | -174.58 |
| 3 | 1 net 1 locked | boost | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 12 | -1.00 |

Highlights:
- t109 died bot 0 (seat 2) lives left 2
- t109 kill bot 1 (seat 3) → bot 0 (seat 2)
- t189 died bot 0 (seat 2) lives left 1
- t189 kill bot 1 (seat 3) → bot 0 (seat 2)
- t983 died bot 7 (seat 0) lives left 2
- t983 kill bot 5 (seat 1) → bot 7 (seat 0)
- t1040 died bot 0 (seat 2) lives left 0
- t1040 kill bot 5 (seat 1) → bot 0 (seat 2)
- t1084 star bot 5 (seat 1)
- t1193 star bot 5 (seat 1)
