# Round 7100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.742e-04. entropy 0.0036.

Partition: 7 3 0 5 / 2 1 4 6

PPO: 0:-0.013 1:-0.030 2:-0.083 3:0.002 4:0.115 5:-0.000 6:0.023 7:0.443

Reward terms, mean per network seat: dense +7.19, taken_out -23.37, place -12.50, idle -3.25, star_denied -2.25, total -34.18, idle windows 6.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 551579967  ended tick 1200

7/shield P3 10 (k0 s4 L1 d2) | 3/cloak P4 9 (k1 s0 L3 d0) | 0/shield P1 16 (k2 s3 L2 d1) | 5/shield P2 14 (k2 s3 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 10 | 0 | 4 | 1 | 2 | 0 | 3 | True | 1 | -89.55 |
| 1 | 3 net 3 locked | cloak | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | -68.00 |
| 2 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 3 | True | 3 | 46.53 |
| 3 | 5 net 5 free | shield | P2 | 14 | 2 | 3 | 1 | 2 | 0 | 3 | True | 2 | -59.13 |

Highlights:
- t129 star bot 5 (seat 3)
- t385 star bot 7 (seat 0)
- t400 star bot 7 (seat 0)
- t452 died bot 7 (seat 0) lives left 2
- t452 kill bot 3 (seat 1) → bot 7 (seat 0)
- t468 star bot 0 (seat 2)
- t586 died bot 5 (seat 3) lives left 2
- t586 kill bot 0 (seat 2) → bot 5 (seat 3)
- t690 star bot 7 (seat 0)
- t713 star bot 7 (seat 0)
- t730 star bot 0 (seat 2)
- t731 star bot 5 (seat 3)
- t796 died bot 5 (seat 3) lives left 1
- t796 kill bot 0 (seat 2) → bot 5 (seat 3)
- t1069 died bot 7 (seat 0) lives left 1
- t1069 kill bot 5 (seat 3) → bot 7 (seat 0)
- t1077 died bot 0 (seat 2) lives left 2
- t1077 kill bot 5 (seat 3) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 481078940  ended tick 1200

2/pierce P3 6 (k0 s1 L2 d1) | 1/boost P2 9 (k1 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 6/shield P1 33 (k1 s13 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 6 | -77.59 |
| 1 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 14 | -8.00 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 7 | -67.50 |
| 3 | 6 net 6 free | shield | P1 | 33 | 1 | 13 | 2 | 1 | 0 | 3 | True | 2 | 49.79 |

Highlights:
- t145 star bot 6 (seat 3)
- t158 star bot 6 (seat 3)
- t264 star bot 6 (seat 3)
- t351 star bot 6 (seat 3)
- t400 star bot 6 (seat 3)
- t515 star bot 6 (seat 3)
- t568 star bot 6 (seat 3)
- t651 star bot 6 (seat 3)
- t720 died bot 2 (seat 0) lives left 2
- t720 kill bot 6 (seat 3) → bot 2 (seat 0)
- t833 died bot 6 (seat 3) lives left 2
- t833 kill bot 1 (seat 1) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
