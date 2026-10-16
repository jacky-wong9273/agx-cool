# Round 5600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.657e-04. entropy 0.0050.

Partition: 5 1 4 3 / 7 6 2 0

PPO: 0:-0.020 1:-0.090 2:-0.015 3:-0.081 4:0.004 5:0.041 6:-0.026 7:-0.101

Reward terms, mean per network seat: dense +5.88, taken_out -2.48, place -12.50, idle -4.31, star_denied -2.34, total -15.76, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 621538849  ended tick 1200

5/shield P3 9 (k1 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 4/shield P2 10 (k0 s2 L3 d0) | 3/cloak P1 26 (k0 s11 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 12 | -46.75 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -71.75 |
| 2 | 4 net 4 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 2 | -1.25 |
| 3 | 3 net 3 locked | cloak | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 3 | True | 3 | 53.87 |

Highlights:
- t304 star bot 3 (seat 3)
- t379 star bot 3 (seat 3)
- t431 star bot 3 (seat 3)
- t450 star bot 3 (seat 3)
- t500 star bot 3 (seat 3)
- t534 star bot 3 (seat 3)
- t752 star bot 3 (seat 3)
- t762 star bot 4 (seat 2)
- t1025 died bot 3 (seat 3) lives left 2
- t1025 kill bot 5 (seat 0) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 308143486  ended tick 1200

7/shield P3 6 (k0 s0 L3 d0) | 6/shield P2 12 (k0 s3 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 0/shield P1 24 (k0 s9 L3 d0)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -51.00 |
| 1 | 6 net 6 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 4 | 1.75 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 17 | -78.24 |
| 3 | 0 net 0 locked | shield | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 3 | True | 0 | 67.25 |

Highlights:
- t595 star bot 0 (seat 3)
- t726 star bot 0 (seat 3)
- t753 star bot 0 (seat 3)
- t799 star bot 0 (seat 3)
- t856 star bot 0 (seat 3)
- t896 star bot 0 (seat 3)
- t939 star bot 0 (seat 3)
- t1041 star bot 0 (seat 3)
- t1143 died bot 2 (seat 2) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
