# Round 8460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.517e-04. entropy 0.0024.

Partition: 7 4 2 0 / 3 1 6 5

PPO: 0:0.077 1:-0.034 2:0.058 3:-0.048 4:0.193 5:0.757 6:0.011 7:-0.069

Reward terms, mean per network seat: dense +7.12, taken_out -19.63, place -12.50, idle -4.31, star_denied -2.34, total -31.66, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 273093005  ended tick 1200

7/shield P2 12 (k0 s4 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 2/pierce P3 9 (k1 s0 L3 d0) | 0/shield P1 19 (k1 s5 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 5 | -11.88 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 22 | -98.39 |
| 2 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 20 | -49.75 |
| 3 | 0 net 0 locked | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 2 | True | 3 | 60.00 |

Highlights:
- t296 star bot 7 (seat 0)
- t307 star bot 7 (seat 0)
- t514 star bot 0 (seat 3)
- t523 star bot 0 (seat 3)
- t801 star bot 0 (seat 3)
- t850 star bot 0 (seat 3)
- t900 star bot 0 (seat 3)
- t902 died bot 4 (seat 1) lives left 2
- t902 kill bot 2 (seat 2) → bot 4 (seat 1)
- t962 star bot 7 (seat 0)
- t1025 died bot 7 (seat 0) lives left 2
- t1025 kill bot 0 (seat 3) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 302148883  ended tick 1200

3/cloak P2 23 (k1 s8 L2 d1) | 1/boost P3 7 (k1 s0 L2 d1) | 6/shield P1 26 (k2 s7 L3 d0) | 5/shield P4 4 (k0 s1 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 3 | -10.96 |
| 1 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 11 | -92.90 |
| 2 | 6 net 6 free | shield | P1 | 26 | 2 | 7 | 3 | 0 | 0 | 3 | True | 0 | 67.75 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 5 | -117.18 |

Highlights:
- t232 star bot 6 (seat 2)
- t250 star bot 6 (seat 2)
- t290 star bot 5 (seat 3)
- t301 died bot 1 (seat 1) lives left 2
- t301 kill bot 6 (seat 2) → bot 1 (seat 1)
- t443 star bot 3 (seat 0)
- t453 star bot 3 (seat 0)
- t486 star bot 6 (seat 2)
- t518 star bot 3 (seat 0)
- t615 star bot 3 (seat 0)
- t726 died bot 5 (seat 3) lives left 2
- t726 kill bot 1 (seat 1) → bot 5 (seat 3)
- t861 died bot 3 (seat 0) lives left 2
- t861 kill bot 6 (seat 2) → bot 3 (seat 0)
- t971 died bot 5 (seat 3) lives left 1
- t971 kill bot 3 (seat 0) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)
