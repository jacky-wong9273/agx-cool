# Round 6780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.113e-04. entropy 0.0039.

Partition: 3 7 5 4 / 2 1 0 6

PPO: 0:-0.103 1:-0.010 2:-0.136 3:-0.093 4:-0.066 5:0.001 6:-0.213 7:0.120

Reward terms, mean per network seat: dense +5.56, taken_out -14.31, place -12.50, idle -4.06, star_denied -2.16, total -27.46, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 414348778  ended tick 1200

3/cloak P1 16 (k0 s5 L3 d0) | 7/shield P3 12 (k0 s4 L2 d1) | 5/shield P2 14 (k0 s4 L3 d0) | 4/shield P4 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 4 | 55.00 |
| 1 | 7 net 7 free | shield | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 1 | -67.17 |
| 2 | 5 net 5 free | shield | P2 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 7 | 1.75 |
| 3 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 15 | -69.25 |

Highlights:
- t118 star bot 7 (seat 1)
- t241 star bot 7 (seat 1)
- t553 star bot 3 (seat 0)
- t602 star bot 3 (seat 0)
- t667 star bot 3 (seat 0)
- t752 died bot 7 (seat 1) lives left 2
- t752 kill bot 4 (seat 3) → bot 7 (seat 1)
- t761 star bot 3 (seat 0)
- t763 star bot 5 (seat 2)
- t857 star bot 7 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 821697622  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 1/boost P4 7 (k1 s0 L2 d1) | 0/shield P2 10 (k0 s3 L2 d1) | 6/shield P1 18 (k0 s7 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | -46.50 |
| 1 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 21 | -108.20 |
| 2 | 0 net 0 locked | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 1 | -19.91 |
| 3 | 6 net 6 free | shield | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 3 | 34.59 |

Highlights:
- t254 star bot 6 (seat 3)
- t296 star bot 6 (seat 3)
- t300 star bot 6 (seat 3)
- t364 star bot 6 (seat 3)
- t406 star bot 6 (seat 3)
- t455 star bot 6 (seat 3)
- t610 died bot 1 (seat 1) lives left 2 (own_bomb)
- t848 died bot 6 (seat 3) lives left 2
- t848 kill bot 2 (seat 0) → bot 6 (seat 3)
- t910 died bot 0 (seat 2) lives left 2
- t910 kill bot 1 (seat 1) → bot 0 (seat 2)
- t1024 star bot 0 (seat 2)
- t1111 star bot 0 (seat 2)
- later star pickups omitted (kept the first 8)
