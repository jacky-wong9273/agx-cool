# Round 4560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.121e-04. entropy 0.0059.

Partition: 2 0 3 4 / 1 5 7 6

PPO: 0:0.034 1:0.020 2:0.052 3:0.071 4:-0.076 5:0.006 6:-0.046 7:-0.039

Reward terms, mean per network seat: dense +3.25, taken_out -15.39, place -12.50, idle -5.69, star_denied -1.22, total -31.55, idle windows 11.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 405772890  ended tick 1200

2/pierce P3 4 (k0 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 33 (k1 s13 L2 d1) | 4/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 18 | -63.75 |
| 1 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 13 | -107.63 |
| 2 | 3 net 3 locked | cloak | P1 | 33 | 1 | 13 | 2 | 1 | 0 | 3 | True | 3 | 46.99 |
| 3 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 2 | True | 13 | -36.62 |

Highlights:
- t240 star bot 3 (seat 2)
- t267 star bot 3 (seat 2)
- t302 died bot 0 (seat 1) lives left 2
- t302 kill bot 3 (seat 2) → bot 0 (seat 1)
- t482 star bot 3 (seat 2)
- t500 star bot 3 (seat 2)
- t579 star bot 3 (seat 2)
- t602 star bot 3 (seat 2)
- t650 star bot 3 (seat 2)
- t702 star bot 3 (seat 2)
- t742 died bot 4 (seat 3) lives left 2 (own_bomb)
- t782 died bot 3 (seat 2) lives left 2
- t782 kill bot 4 (seat 3) → bot 3 (seat 2)
- t1200 died bot 2 (seat 0) lives left 2
- t1200 kill bot 4 (seat 3) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 450376326  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1) | 7/shield P1 9 (k1 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -27.50 |
| 1 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -84.85 |
| 2 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 8 | 48.00 |
| 3 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -27.00 |

Highlights:
- t971 died bot 5 (seat 1) lives left 2
- t971 kill bot 7 (seat 2) → bot 5 (seat 1)
