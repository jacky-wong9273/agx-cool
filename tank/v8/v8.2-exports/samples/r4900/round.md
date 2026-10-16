# Round 4900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.642e-04. entropy 0.0056.

Partition: 7 4 5 2 / 1 3 0 6

PPO: 0:-0.093 1:-0.102 2:0.003 3:0.060 4:-0.075 5:-0.015 6:0.081 7:-0.075

Reward terms, mean per network seat: dense +1.94, taken_out -11.58, place -12.50, idle -4.75, star_denied -0.75, total -27.64, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1040816402  ended tick 1200

7/shield P1 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -8.67 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 15 | -83.63 |
| 2 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -1.67 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -0.17 |

Highlights:
- t1025 died bot 4 (seat 1) lives left 2 (own_bomb)

## Match 2  seed 937541134  ended tick 1200

1/boost P2 12 (k0 s4 L2 d1) | 3/cloak P1 20 (k2 s4 L3 d0) | 0/shield P3 7 (k1 s0 L2 d1) | 6/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 11 | -20.65 |
| 1 | 3 net 3 locked | cloak | P1 | 20 | 2 | 4 | 3 | 0 | 0 | 1 | True | 1 | 61.50 |
| 2 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 1 | -74.40 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -93.46 |

Highlights:
- t695 died bot 0 (seat 2) lives left 2
- t695 kill bot 3 (seat 1) → bot 0 (seat 2)
- t711 star bot 1 (seat 0)
- t746 star bot 1 (seat 0)
- t750 star bot 1 (seat 0)
- t870 died bot 6 (seat 3) lives left 2
- t870 kill bot 0 (seat 2) → bot 6 (seat 3)
- t935 died bot 1 (seat 0) lives left 2
- t935 kill bot 3 (seat 1) → bot 1 (seat 0)
- t962 star bot 3 (seat 1)
- t1000 star bot 3 (seat 1)
- t1121 star bot 3 (seat 1)
- t1149 star bot 1 (seat 0)
- t1150 star bot 3 (seat 1)
