# Round 9420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.075e-04. entropy 0.0015.

Partition: 6 5 2 0 / 3 4 1 7

PPO: 0:0.018 1:-0.047 2:-0.013 3:-0.043 4:-0.080 5:0.143 6:0.001 7:-0.257

Reward terms, mean per network seat: dense +4.69, taken_out -15.30, place -12.50, idle -4.19, star_denied -1.41, total -28.70, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 35486283  ended tick 1200

6/shield P2 13 (k1 s3 L2 d1) | 5/shield P4 12 (k0 s4 L2 d1) | 2/pierce P3 12 (k2 s0 L3 d0) | 0/shield P1 13 (k1 s4 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 1 | True | 2 | -21.73 |
| 1 | 5 net 5 free | shield | P4 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 4 | -66.94 |
| 2 | 2 net 2 locked | pierce | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 20 | -46.75 |
| 3 | 0 net 0 locked | shield | P1 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 0 | 1.19 |

Highlights:
- t156 died bot 0 (seat 3) lives left 2
- t156 kill bot 2 (seat 2) → bot 0 (seat 3)
- t173 star bot 6 (seat 0)
- t408 star bot 0 (seat 3)
- t452 star bot 0 (seat 3)
- t540 star bot 5 (seat 1)
- t552 star bot 5 (seat 1)
- t705 star bot 6 (seat 0)
- t732 star bot 5 (seat 1)
- t750 star bot 5 (seat 1)
- t856 died bot 6 (seat 0) lives left 2
- t856 kill bot 0 (seat 3) → bot 6 (seat 0)
- t1090 died bot 5 (seat 1) lives left 2
- t1090 kill bot 2 (seat 2) → bot 5 (seat 1)
- t1118 died bot 0 (seat 3) lives left 1
- t1118 kill bot 6 (seat 0) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 582586167  ended tick 1200

3/cloak P1 13 (k1 s3 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P2 11 (k1 s1 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 1 | 28.27 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -53.00 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -73.91 |
| 3 | 7 net 7 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 2 | 3.25 |

Highlights:
- t152 star bot 3 (seat 0)
- t264 star bot 7 (seat 3)
- t305 star bot 3 (seat 0)
- t793 died bot 3 (seat 0) lives left 2
- t793 kill bot 7 (seat 3) → bot 3 (seat 0)
- t920 star bot 3 (seat 0)
- t1158 died bot 1 (seat 2) lives left 2
- t1158 kill bot 3 (seat 0) → bot 1 (seat 2)
