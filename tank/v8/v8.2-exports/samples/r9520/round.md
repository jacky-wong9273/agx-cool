# Round 9520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.051e-04. entropy 0.0014.

Partition: 1 0 6 2 / 4 7 3 5

PPO: 0:0.148 1:0.007 2:-0.020 3:0.021 4:0.033 5:-0.311 6:-0.122 7:-0.060

Reward terms, mean per network seat: dense +5.81, taken_out -10.02, place -12.50, idle -6.19, star_denied -2.16, total -25.05, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 891283689  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 0/shield P1 32 (k0 s13 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -47.58 |
| 1 | 0 net 0 locked | shield | P1 | 32 | 0 | 13 | 3 | 0 | 0 | 1 | True | 3 | 73.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 11 | -42.08 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -49.58 |

Highlights:
- t193 star bot 0 (seat 1)
- t338 star bot 0 (seat 1)
- t392 star bot 0 (seat 1)
- t434 star bot 0 (seat 1)
- t674 star bot 0 (seat 1)
- t701 star bot 0 (seat 1)
- t750 star bot 0 (seat 1)
- t772 star bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 102792199  ended tick 1200

4/shield P4 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s1 L2 d1) | 3/cloak P2 13 (k1 s4 L1 d2) | 5/shield P1 22 (k2 s5 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -74.00 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 10 | -58.25 |
| 2 | 3 net 3 locked | cloak | P2 | 13 | 1 | 4 | 1 | 2 | 0 | 1 | True | 3 | -64.63 |
| 3 | 5 net 5 free | shield | P1 | 22 | 2 | 5 | 3 | 0 | 0 | 2 | True | 3 | 62.25 |

Highlights:
- t334 star bot 3 (seat 2)
- t370 star bot 3 (seat 2)
- t423 star bot 3 (seat 2)
- t423 star bot 5 (seat 3)
- t582 died bot 3 (seat 2) lives left 2
- t582 kill bot 5 (seat 3) → bot 3 (seat 2)
- t729 died bot 3 (seat 2) lives left 1
- t729 kill bot 5 (seat 3) → bot 3 (seat 2)
- t888 star bot 5 (seat 3)
- t900 star bot 5 (seat 3)
- t950 star bot 5 (seat 3)
- t956 star bot 7 (seat 1)
- t1067 died bot 7 (seat 1) lives left 2
- t1067 kill bot 3 (seat 2) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)
