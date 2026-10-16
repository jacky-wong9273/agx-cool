# Round 8640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.405e-04. entropy 0.0022.

Partition: 0 2 5 4 / 6 7 1 3

PPO: 0:-0.002 1:-0.040 2:0.019 3:0.008 4:1.373 5:-0.016 6:-0.236 7:0.053

Reward terms, mean per network seat: dense +2.19, taken_out -17.46, place -12.50, idle -4.50, star_denied -0.38, total -32.65, idle windows 9.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 834539077  ended tick 1200

0/shield P2 15 (k1 s4 L2 d1) | 2/pierce P1 18 (k4 s0 L3 d0) | 5/shield P3 4 (k0 s0 L2 d1) | 4/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 4 | 1.65 |
| 1 | 2 net 2 locked | pierce | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 3 | True | 15 | 53.50 |
| 2 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 3 | -59.13 |
| 3 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 13 | -144.93 |

Highlights:
- t324 star bot 0 (seat 0)
- t412 died bot 4 (seat 3) lives left 2
- t412 kill bot 2 (seat 1) → bot 4 (seat 3)
- t573 star bot 0 (seat 0)
- t824 died bot 4 (seat 3) lives left 1
- t824 kill bot 2 (seat 1) → bot 4 (seat 3)
- t826 star bot 0 (seat 0)
- t885 star bot 0 (seat 0)
- t1025 died bot 5 (seat 2) lives left 2
- t1025 kill bot 0 (seat 0) → bot 5 (seat 2)
- t1136 died bot 0 (seat 0) lives left 2
- t1136 kill bot 2 (seat 1) → bot 0 (seat 0)
- t1160 died bot 4 (seat 3) lives left 0
- t1160 kill bot 2 (seat 1) → bot 4 (seat 3)

## Match 2  seed 719876309  ended tick 1200

6/shield P1 9 (k1 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P2 9 (k1 s0 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 12 | 22.00 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 1 | -41.00 |
| 2 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | 18.00 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 4 | -111.28 |

Highlights:
- t494 died bot 3 (seat 3) lives left 2
- t494 kill bot 1 (seat 2) → bot 3 (seat 3)
- t1131 died bot 3 (seat 3) lives left 1
- t1131 kill bot 6 (seat 0) → bot 3 (seat 3)
