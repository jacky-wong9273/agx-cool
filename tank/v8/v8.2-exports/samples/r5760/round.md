# Round 5760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.436e-04. entropy 0.0048.

Partition: 4 2 5 1 / 0 6 7 3

PPO: 0:-0.104 1:0.046 2:-0.090 3:-0.119 4:-0.388 5:-0.300 6:0.902 7:-0.156

Reward terms, mean per network seat: dense +5.38, taken_out -11.86, place -12.50, idle -3.88, star_denied -1.97, total -24.83, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 943577967  ended tick 1200

4/shield P1 13 (k1 s2 L3 d0) | 2/pierce P3 8 (k0 s3 L1 d2) | 5/shield P2 12 (k2 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 11 | 49.75 |
| 1 | 2 net 2 locked | pierce | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 3 | True | 11 | -65.57 |
| 2 | 5 net 5 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 4 | 2.25 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 5 | -107.17 |

Highlights:
- t265 star bot 2 (seat 1)
- t319 star bot 2 (seat 1)
- t350 star bot 2 (seat 1)
- t444 died bot 1 (seat 3) lives left 2
- t444 kill bot 5 (seat 2) → bot 1 (seat 3)
- t1004 died bot 2 (seat 1) lives left 2
- t1004 kill bot 4 (seat 0) → bot 2 (seat 1)
- t1086 star bot 4 (seat 0)
- t1100 star bot 4 (seat 0)
- t1129 died bot 2 (seat 1) lives left 1
- t1129 kill bot 5 (seat 2) → bot 2 (seat 1)

## Match 2  seed 269836290  ended tick 1200

0/shield P1 20 (k0 s7 L3 d0) | 6/shield P4 8 (k0 s1 L3 d0) | 7/shield P3 9 (k1 s1 L2 d1) | 3/cloak P2 18 (k0 s7 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 4 | 59.25 |
| 1 | 6 net 6 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 9 | -67.25 |
| 2 | 7 net 7 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 1 | 3 | True | 13 | -52.95 |
| 3 | 3 net 3 locked | cloak | P2 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 5 | -16.93 |

Highlights:
- t198 star bot 7 (seat 2)
- t457 star bot 0 (seat 0)
- t585 star bot 3 (seat 3)
- t603 star bot 3 (seat 3)
- t722 star bot 6 (seat 1)
- t733 star bot 0 (seat 0)
- t742 star bot 3 (seat 3)
- t753 star bot 3 (seat 3)
- t866 died bot 3 (seat 3) lives left 2
- t866 kill bot 7 (seat 2) → bot 3 (seat 3)
- t1132 died bot 7 (seat 2) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
