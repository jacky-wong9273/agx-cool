# Round 8180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.716e-04. entropy 0.0026.

Partition: 4 2 3 5 / 1 0 6 7

PPO: 0:-0.036 1:-0.096 2:0.036 3:-0.108 4:-0.076 5:-0.236 6:-0.097 7:0.029

Reward terms, mean per network seat: dense +1.56, taken_out -5.14, place -12.50, idle -5.19, star_denied -0.56, total -21.83, idle windows 10.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 863098310  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P2 9 (k1 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 5/shield P1 10 (k0 s2 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -53.00 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | -4.50 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -86.77 |
| 3 | 5 net 5 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 3 | 52.50 |

Highlights:
- t309 star bot 5 (seat 3)
- t933 died bot 3 (seat 2) lives left 2
- t933 kill bot 2 (seat 1) → bot 3 (seat 2)
- t991 star bot 5 (seat 3)

## Match 2  seed 134729958  ended tick 1200

1/boost P4 2 (k0 s0 L1 d2) | 0/shield P1 17 (k1 s4 L3 d0) | 6/shield P2 9 (k1 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 19 | -93.85 |
| 1 | 0 net 0 locked | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 2 | 59.00 |
| 2 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -2.50 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -45.50 |

Highlights:
- t151 star bot 0 (seat 1)
- t171 star bot 0 (seat 1)
- t200 star bot 0 (seat 1)
- t390 star bot 0 (seat 1)
- t990 died bot 1 (seat 0) lives left 2
- t990 kill bot 6 (seat 2) → bot 1 (seat 0)
- t1165 died bot 1 (seat 0) lives left 1
- t1165 kill bot 0 (seat 1) → bot 1 (seat 0)
