# Round 8680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.381e-04. entropy 0.0022.

Partition: 1 2 0 4 / 7 3 5 6

PPO: 0:-0.081 1:0.055 2:0.061 3:0.038 4:0.040 5:0.159 6:0.048 7:-0.195

Reward terms, mean per network seat: dense +6.50, taken_out -11.13, place -12.50, idle -6.12, star_denied -2.34, total -25.60, idle windows 12.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 364223403  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 0/shield P1 24 (k0 s9 L3 d0) | 4/shield P2 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -63.00 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -63.00 |
| 2 | 0 net 0 locked | shield | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 2 | True | 0 | 67.25 |
| 3 | 4 net 4 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 21 | -10.75 |

Highlights:
- t100 star bot 4 (seat 3)
- t589 star bot 0 (seat 2)
- t613 star bot 0 (seat 2)
- t691 star bot 0 (seat 2)
- t713 star bot 0 (seat 2)
- t888 star bot 0 (seat 2)
- t1016 star bot 0 (seat 2)
- t1072 star bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 6631515  ended tick 1200

7/shield P3 12 (k2 s0 L3 d0) | 3/cloak P1 24 (k0 s10 L2 d1) | 5/shield P2 15 (k1 s5 L1 d2) | 6/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 14 | -45.75 |
| 1 | 3 net 3 locked | cloak | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 3 | True | 7 | 37.61 |
| 2 | 5 net 5 free | shield | P2 | 15 | 1 | 5 | 1 | 2 | 0 | 3 | True | 9 | -59.90 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 6 | -67.25 |

Highlights:
- t458 died bot 5 (seat 2) lives left 2
- t458 kill bot 7 (seat 0) → bot 5 (seat 2)
- t482 star bot 3 (seat 1)
- t506 star bot 3 (seat 1)
- t651 star bot 3 (seat 1)
- t703 star bot 3 (seat 1)
- t704 star bot 5 (seat 2)
- t737 star bot 3 (seat 1)
- t750 star bot 3 (seat 1)
- t803 star bot 5 (seat 2)
- t839 died bot 3 (seat 1) lives left 2
- t839 kill bot 5 (seat 2) → bot 3 (seat 1)
- t915 died bot 5 (seat 2) lives left 1
- t915 kill bot 7 (seat 0) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)
