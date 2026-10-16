# Round 6100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.976e-04. entropy 0.0045.

Partition: 4 6 5 3 / 7 2 0 1

PPO: 0:-0.022 1:-0.019 2:-0.040 3:-0.125 4:0.015 5:0.019 6:-0.044 7:-0.047

Reward terms, mean per network seat: dense +2.19, taken_out -11.77, place -12.50, idle -4.25, star_denied -0.84, total -27.18, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 808075703  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 14 (k0 s4 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 8 | -2.50 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -44.50 |
| 2 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -76.20 |
| 3 | 3 net 3 locked | cloak | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 3 | 56.50 |

Highlights:
- t655 star bot 3 (seat 3)
- t718 star bot 3 (seat 3)
- t1060 star bot 3 (seat 3)
- t1132 died bot 5 (seat 2) lives left 2
- t1132 kill bot 4 (seat 0) → bot 5 (seat 2)
- t1194 star bot 3 (seat 3)

## Match 2  seed 726816243  ended tick 1200

7/shield P1 12 (k2 s0 L3 d0) | 2/pierce P3 6 (k0 s2 L1 d2) | 0/shield P2 12 (k0 s3 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 13 | 48.25 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 4 | -89.93 |
| 2 | 0 net 0 locked | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 12 | -1.50 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 8 | -107.57 |

Highlights:
- t347 star bot 2 (seat 1)
- t350 star bot 2 (seat 1)
- t500 died bot 1 (seat 3) lives left 2 (own_bomb)
- t630 died bot 2 (seat 1) lives left 2
- t630 kill bot 7 (seat 0) → bot 2 (seat 1)
- t829 star bot 0 (seat 2)
- t1000 star bot 0 (seat 2)
- t1051 died bot 2 (seat 1) lives left 1
- t1051 kill bot 7 (seat 0) → bot 2 (seat 1)
- t1158 star bot 0 (seat 2)
