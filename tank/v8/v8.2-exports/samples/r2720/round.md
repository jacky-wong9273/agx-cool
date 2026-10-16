# Round 2720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.455e-04. entropy 0.0076.

Partition: 0 4 6 5 / 3 1 2 7

PPO: 0:-0.017 1:-0.007 2:-0.109 3:-0.000 4:-0.328 5:0.761 6:0.048 7:0.060

Reward terms, mean per network seat: dense +5.81, taken_out -24.05, place -12.50, idle -4.31, star_denied -2.06, total -37.11, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 696513711  ended tick 1200

0/shield P4 9 (k1 s1 L2 d1) | 4/shield P2 12 (k2 s0 L3 d0) | 6/shield P1 18 (k0 s6 L3 d0) | 5/boost P3 10 (k0 s4 L1 d2)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 8 | -87.63 |
| 1 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 15 | -5.25 |
| 2 | 6 net 6 free | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 1 | True | 2 | 58.75 |
| 3 | 5 net 5 free | boost | P3 | 10 | 0 | 4 | 1 | 2 | 0 | 3 | True | 6 | -112.65 |

Highlights:
- t199 star bot 6 (seat 2)
- t200 star bot 6 (seat 2)
- t249 died bot 5 (seat 3) lives left 2
- t249 kill bot 0 (seat 0) → bot 5 (seat 3)
- t354 star bot 0 (seat 0)
- t363 star bot 5 (seat 3)
- t364 star bot 6 (seat 2)
- t450 star bot 5 (seat 3)
- t500 star bot 5 (seat 3)
- t615 star bot 6 (seat 2)
- t824 died bot 5 (seat 3) lives left 1
- t824 kill bot 4 (seat 1) → bot 5 (seat 3)
- t876 died bot 0 (seat 0) lives left 2
- t876 kill bot 4 (seat 1) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 854751600  ended tick 1200

3/cloak P1 28 (k2 s9 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 2/pierce P2 11 (k1 s1 L3 d0) | 7/shield P3 8 (k0 s1 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 28 | 2 | 9 | 2 | 1 | 0 | 1 | True | 1 | 35.57 |
| 1 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 17 | -135.19 |
| 2 | 2 net 2 locked | pierce | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 13 | -5.00 |
| 3 | 7 net 7 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 7 | -45.50 |

Highlights:
- t101 star bot 3 (seat 0)
- t263 star bot 3 (seat 0)
- t304 star bot 3 (seat 0)
- t358 star bot 3 (seat 0)
- t405 star bot 3 (seat 0)
- t519 died bot 1 (seat 1) lives left 2
- t519 kill bot 3 (seat 0) → bot 1 (seat 1)
- t578 star bot 7 (seat 3)
- t644 died bot 3 (seat 0) lives left 2
- t644 kill bot 2 (seat 2) → bot 3 (seat 0)
- t842 star bot 3 (seat 0)
- t923 star bot 3 (seat 0)
- t926 died bot 1 (seat 1) lives left 1
- t926 kill bot 3 (seat 0) → bot 1 (seat 1)
- later star pickups omitted (kept the first 8)
