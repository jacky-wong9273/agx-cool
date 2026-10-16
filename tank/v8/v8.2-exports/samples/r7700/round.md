# Round 7700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.125e-04. entropy 0.0031.

Partition: 7 1 3 2 / 5 0 6 4

PPO: 0:-0.059 1:-0.030 2:0.025 3:-0.007 4:-0.163 5:-0.435 6:-0.046 7:-0.054

Reward terms, mean per network seat: dense +5.50, taken_out -17.58, place -12.50, idle -2.94, star_denied -1.78, total -29.30, idle windows 5.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 466893702  ended tick 1200

7/shield P1 14 (k0 s4 L3 d0) | 1/boost P3 9 (k1 s0 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2) | 2/pierce P2 12 (k2 s1 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 3 | 56.25 |
| 1 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 10 | -44.25 |
| 2 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 2 | -109.46 |
| 3 | 2 net 2 locked | pierce | P2 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 9 | -12.76 |

Highlights:
- t169 star bot 7 (seat 0)
- t496 died bot 3 (seat 2) lives left 2
- t496 kill bot 2 (seat 3) → bot 3 (seat 2)
- t549 star bot 7 (seat 0)
- t550 star bot 7 (seat 0)
- t1037 died bot 2 (seat 3) lives left 2
- t1037 kill bot 1 (seat 1) → bot 2 (seat 3)
- t1144 star bot 2 (seat 3)
- t1154 died bot 3 (seat 2) lives left 1
- t1154 kill bot 2 (seat 3) → bot 3 (seat 2)
- t1171 star bot 7 (seat 0)

## Match 2  seed 1051358217  ended tick 1200

5/shield P2 12 (k2 s0 L3 d0) | 0/shield P1 33 (k1 s13 L2 d1) | 6/shield P4 4 (k0 s1 L1 d2) | 4/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 5 | -1.00 |
| 1 | 0 net 0 locked | shield | P1 | 33 | 1 | 13 | 2 | 1 | 0 | 3 | True | 3 | 66.63 |
| 2 | 6 net 6 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 3 | -139.35 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -50.50 |

Highlights:
- t296 star bot 0 (seat 1)
- t341 died bot 6 (seat 2) lives left 2
- t341 kill bot 0 (seat 1) → bot 6 (seat 2)
- t346 star bot 0 (seat 1)
- t350 star bot 0 (seat 1)
- t450 star bot 0 (seat 1)
- t541 star bot 0 (seat 1)
- t552 star bot 0 (seat 1)
- t567 star bot 0 (seat 1)
- t623 star bot 0 (seat 1)
- t770 died bot 6 (seat 2) lives left 1
- t770 kill bot 5 (seat 0) → bot 6 (seat 2)
- t1097 died bot 0 (seat 1) lives left 2
- t1097 kill bot 5 (seat 0) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
