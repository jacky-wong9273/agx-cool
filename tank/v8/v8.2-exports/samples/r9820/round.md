# Round 9820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.007e-04. entropy 0.0012.

Partition: 7 4 1 0 / 5 6 3 2

PPO: 0:0.093 1:-0.053 2:-0.015 3:0.093 4:-0.006 5:-0.053 6:0.062 7:-0.022

Reward terms, mean per network seat: dense +7.44, taken_out -26.58, place -12.50, idle -4.69, star_denied -2.53, total -38.86, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 378321737  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2) | 1/boost P3 6 (k0 s0 L3 d0) | 0/shield P1 40 (k2 s14 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -31.00 |
| 1 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 16 | -133.39 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -34.00 |
| 3 | 0 net 0 locked | shield | P1 | 40 | 2 | 14 | 3 | 0 | 0 | 1 | True | 1 | 82.50 |

Highlights:
- t152 star bot 0 (seat 3)
- t282 star bot 0 (seat 3)
- t527 star bot 0 (seat 3)
- t590 died bot 4 (seat 1) lives left 2
- t590 kill bot 0 (seat 3) → bot 4 (seat 1)
- t729 star bot 0 (seat 3)
- t807 star bot 0 (seat 3)
- t818 star bot 0 (seat 3)
- t851 star bot 0 (seat 3)
- t900 star bot 0 (seat 3)
- t913 died bot 4 (seat 1) lives left 1
- t913 kill bot 0 (seat 3) → bot 4 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 339313006  ended tick 1200

5/shield P2 20 (k2 s5 L2 d1) | 6/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 21 (k1 s8 L1 d2) | 2/pierce P3 9 (k1 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 20 | 2 | 5 | 2 | 1 | 0 | 2 | True | 3 | -30.25 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 1 | -107.01 |
| 2 | 3 net 3 locked | cloak | P1 | 21 | 1 | 8 | 1 | 2 | 0 | 3 | True | 1 | -7.48 |
| 3 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 18 | -50.25 |

Highlights:
- t186 star bot 5 (seat 0)
- t245 star bot 5 (seat 0)
- t255 star bot 5 (seat 0)
- t361 died bot 3 (seat 2) lives left 2
- t361 kill bot 5 (seat 0) → bot 3 (seat 2)
- t450 died bot 6 (seat 1) lives left 2
- t450 kill bot 3 (seat 2) → bot 6 (seat 1)
- t468 died bot 5 (seat 0) lives left 2
- t468 kill bot 2 (seat 3) → bot 5 (seat 0)
- t554 star bot 3 (seat 2)
- t653 star bot 5 (seat 0)
- t687 star bot 5 (seat 0)
- t769 star bot 3 (seat 2)
- t799 died bot 3 (seat 2) lives left 1
- t799 kill bot 5 (seat 0) → bot 3 (seat 2)
- t949 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
