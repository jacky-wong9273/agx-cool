# Round 9500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.055e-04. entropy 0.0015.

Partition: 0 1 7 5 / 4 3 6 2

PPO: 0:-0.004 1:0.001 2:0.016 3:0.005 4:0.022 5:1.143 6:-0.118 7:-0.004

Reward terms, mean per network seat: dense +6.69, taken_out -10.76, place -12.50, idle -5.06, star_denied -2.34, total -23.98, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 735920504  ended tick 1200

0/shield P1 29 (k1 s11 L2 d1) | 1/boost P4 11 (k1 s1 L3 d0) | 7/shield P2 13 (k1 s2 L3 d0) | 5/shield P3 12 (k0 s5 L1 d2)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 29 | 1 | 11 | 2 | 1 | 0 | 2 | True | 1 | 41.15 |
| 1 | 1 net 1 locked | boost | P4 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 17 | -68.00 |
| 2 | 7 net 7 free | shield | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 4 | -0.25 |
| 3 | 5 net 5 free | shield | P3 | 12 | 0 | 5 | 1 | 2 | 0 | 3 | True | 1 | -90.63 |

Highlights:
- t244 died bot 5 (seat 3) lives left 2
- t244 kill bot 0 (seat 0) → bot 5 (seat 3)
- t260 star bot 0 (seat 0)
- t359 star bot 0 (seat 0)
- t400 star bot 0 (seat 0)
- t420 star bot 1 (seat 1)
- t453 star bot 0 (seat 0)
- t507 star bot 5 (seat 3)
- t573 star bot 5 (seat 3)
- t640 star bot 0 (seat 0)
- t775 died bot 0 (seat 0) lives left 2
- t775 kill bot 1 (seat 1) → bot 0 (seat 0)
- t1116 died bot 5 (seat 3) lives left 1
- t1116 kill bot 7 (seat 2) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 709364844  ended tick 1200

4/shield P2 6 (k0 s0 L3 d0) | 3/cloak P1 21 (k1 s6 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -33.50 |
| 1 | 3 net 3 locked | cloak | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 1 | True | 5 | 61.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -29.00 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 14 | -73.09 |

Highlights:
- t446 star bot 3 (seat 1)
- t450 star bot 3 (seat 1)
- t542 star bot 3 (seat 1)
- t617 star bot 3 (seat 1)
- t1035 star bot 3 (seat 1)
- t1054 star bot 3 (seat 1)
- t1167 died bot 2 (seat 3) lives left 2
- t1167 kill bot 3 (seat 1) → bot 2 (seat 3)
