# Round 6920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.948e-04. entropy 0.0038.

Partition: 6 1 4 5 / 7 0 2 3

PPO: 0:-0.048 1:0.054 2:0.063 3:0.034 4:0.014 5:-0.150 6:-0.410 7:-0.492

Reward terms, mean per network seat: dense +7.50, taken_out -34.13, place -12.50, idle -2.62, star_denied -2.53, total -44.29, idle windows 5.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 747889714  ended tick 1200

6/shield P1 27 (k1 s9 L3 d0) | 1/boost P4 7 (k1 s0 L2 d1) | 4/shield P2 17 (k1 s5 L2 d1) | 5/shield P3 15 (k1 s5 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 27 | 1 | 9 | 3 | 0 | 0 | 1 | True | 3 | 66.00 |
| 1 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 14 | -85.80 |
| 2 | 4 net 4 free | shield | P2 | 17 | 1 | 5 | 2 | 1 | 0 | 2 | True | 7 | -37.83 |
| 3 | 5 net 5 free | shield | P3 | 15 | 1 | 5 | 1 | 2 | 0 | 1 | True | 3 | -98.76 |

Highlights:
- t205 star bot 5 (seat 3)
- t254 star bot 5 (seat 3)
- t292 star bot 6 (seat 0)
- t403 star bot 6 (seat 0)
- t429 died bot 4 (seat 2) lives left 2
- t429 kill bot 5 (seat 3) → bot 4 (seat 2)
- t446 died bot 5 (seat 3) lives left 2
- t446 kill bot 6 (seat 0) → bot 5 (seat 3)
- t450 star bot 6 (seat 0)
- t502 star bot 6 (seat 0)
- t547 star bot 5 (seat 3)
- t550 star bot 5 (seat 3)
- t931 died bot 5 (seat 3) lives left 1
- t931 kill bot 1 (seat 1) → bot 5 (seat 3)
- t1012 died bot 1 (seat 1) lives left 2
- t1012 kill bot 4 (seat 2) → bot 1 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 564083929  ended tick 1200

7/shield P1 26 (k4 s4 L3 d0) | 0/shield P2 10 (k0 s4 L1 d2) | 2/pierce P3 4 (k0 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 26 | 4 | 4 | 3 | 0 | 0 | 3 | True | 2 | 67.50 |
| 1 | 0 net 0 locked | shield | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 2 | True | 1 | -65.09 |
| 2 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 6 | -99.72 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 6 | -100.61 |

Highlights:
- t249 star bot 0 (seat 1)
- t250 star bot 0 (seat 1)
- t358 died bot 3 (seat 3) lives left 2
- t358 kill bot 7 (seat 0) → bot 3 (seat 3)
- t414 died bot 2 (seat 2) lives left 2
- t414 kill bot 7 (seat 0) → bot 2 (seat 2)
- t537 died bot 0 (seat 1) lives left 2
- t537 kill bot 7 (seat 0) → bot 0 (seat 1)
- t655 star bot 0 (seat 1)
- t750 star bot 0 (seat 1)
- t784 died bot 0 (seat 1) lives left 1
- t784 kill bot 7 (seat 0) → bot 0 (seat 1)
- t830 star bot 7 (seat 0)
- t945 star bot 7 (seat 0)
- t950 star bot 7 (seat 0)
- t1013 star bot 7 (seat 0)
