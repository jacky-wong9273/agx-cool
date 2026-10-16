# Round 5500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.797e-04. entropy 0.0051.

Partition: 5 2 7 1 / 0 6 3 4

PPO: 0:-0.005 1:0.010 2:0.032 3:0.010 4:0.461 5:0.027 6:-0.007 7:0.547

Reward terms, mean per network seat: dense +3.00, taken_out -13.90, place -12.50, idle -4.62, star_denied -1.03, total -29.06, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 356111989  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 4 (k0 s0 L2 d1) | 7/shield P4 2 (k0 s0 L1 d2) | 1/boost P1 14 (k2 s1 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -7.25 |
| 1 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 13 | -87.95 |
| 2 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 15 | -107.60 |
| 3 | 1 net 1 locked | boost | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 5 | 54.50 |

Highlights:
- t200 star bot 1 (seat 3)
- t504 died bot 2 (seat 1) lives left 2 (own_bomb)
- t767 died bot 7 (seat 2) lives left 2
- t767 kill bot 1 (seat 3) → bot 7 (seat 2)
- t1127 died bot 7 (seat 2) lives left 1
- t1127 kill bot 1 (seat 3) → bot 7 (seat 2)

## Match 2  seed 652577587  ended tick 1200

0/shield P1 19 (k1 s6 L2 d1) | 6/shield P4 8 (k0 s1 L3 d0) | 3/cloak P2 10 (k0 s2 L3 d0) | 4/shield P3 9 (k1 s1 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 3 | True | 4 | 28.87 |
| 1 | 6 net 6 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 6 | -63.75 |
| 2 | 3 net 3 locked | cloak | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 10 | -3.00 |
| 3 | 4 net 4 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 8 | -46.30 |

Highlights:
- t250 star bot 4 (seat 3)
- t267 star bot 0 (seat 0)
- t349 star bot 0 (seat 0)
- t350 star bot 0 (seat 0)
- t403 star bot 6 (seat 1)
- t458 star bot 0 (seat 0)
- t504 star bot 0 (seat 0)
- t552 star bot 0 (seat 0)
- t725 died bot 0 (seat 0) lives left 2
- t725 kill bot 4 (seat 3) → bot 0 (seat 0)
- t1162 died bot 4 (seat 3) lives left 2
- t1162 kill bot 0 (seat 0) → bot 4 (seat 3)
- later star pickups omitted (kept the first 8)
