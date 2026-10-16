# Round 9900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.002e-04. entropy 0.0011.

Partition: 4 3 1 0 / 2 5 7 6

PPO: 0:-0.031 1:0.071 2:0.030 3:0.060 4:-0.082 5:0.291 6:0.100 7:0.057

Reward terms, mean per network seat: dense +5.88, taken_out -42.69, place -12.50, idle -4.25, star_denied -1.59, total -55.16, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 585500018  ended tick 1200

4/shield P2 7 (k1 s0 L2 d1) | 3/cloak P4 3 (k1 s0 L0 d3) | 1/boost P3 6 (k0 s0 L3 d0) | 0/shield P1 31 (k3 s9 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -38.49 |
| 1 | 3 net 3 locked | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 3 | -156.19 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -52.75 |
| 3 | 0 net 0 locked | shield | P1 | 31 | 3 | 9 | 2 | 1 | 0 | 2 | True | 1 | 34.06 |

Highlights:
- t251 star bot 0 (seat 3)
- t318 star bot 0 (seat 3)
- t346 star bot 0 (seat 3)
- t388 died bot 3 (seat 1) lives left 2
- t388 kill bot 0 (seat 3) → bot 3 (seat 1)
- t415 star bot 0 (seat 3)
- t453 star bot 0 (seat 3)
- t479 died bot 0 (seat 3) lives left 2
- t479 kill bot 3 (seat 1) → bot 0 (seat 3)
- t600 star bot 0 (seat 3)
- t649 died bot 3 (seat 1) lives left 1
- t649 kill bot 4 (seat 0) → bot 3 (seat 1)
- t658 star bot 0 (seat 3)
- t662 died bot 4 (seat 0) lives left 2
- t662 kill bot 0 (seat 3) → bot 4 (seat 0)
- t703 star bot 0 (seat 3)
- t1043 died bot 3 (seat 1) lives left 0
- t1043 kill bot 0 (seat 3) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 107470513  ended tick 1200

2/pierce P4 7 (k1 s0 L2 d1) | 5/shield P3 12 (k0 s4 L2 d1) | 7/shield P2 12 (k2 s2 L1 d2) | 6/shield P1 14 (k2 s2 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 17 | -107.19 |
| 1 | 5 net 5 free | shield | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 7 | -66.49 |
| 2 | 7 net 7 free | shield | P2 | 12 | 2 | 2 | 1 | 2 | 0 | 3 | True | 2 | -67.75 |
| 3 | 6 net 6 free | shield | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 3 | True | 10 | 13.49 |

Highlights:
- t238 star bot 7 (seat 2)
- t534 died bot 7 (seat 2) lives left 2
- t534 kill bot 6 (seat 3) → bot 7 (seat 2)
- t542 died bot 6 (seat 3) lives left 2
- t542 kill bot 7 (seat 2) → bot 6 (seat 3)
- t567 died bot 2 (seat 0) lives left 2
- t567 kill bot 7 (seat 2) → bot 2 (seat 0)
- t681 died bot 7 (seat 2) lives left 1
- t681 kill bot 6 (seat 3) → bot 7 (seat 2)
- t813 died bot 5 (seat 1) lives left 2
- t813 kill bot 2 (seat 0) → bot 5 (seat 1)
- t900 star bot 5 (seat 1)
- t987 star bot 6 (seat 3)
- t1007 star bot 6 (seat 3)
- t1038 star bot 7 (seat 2)
- t1060 star bot 5 (seat 1)
- t1197 star bot 5 (seat 1)
- t1200 star bot 5 (seat 1)
