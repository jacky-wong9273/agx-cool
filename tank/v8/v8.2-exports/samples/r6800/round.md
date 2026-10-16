# Round 6800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.089e-04. entropy 0.0039.

Partition: 2 5 1 4 / 3 7 0 6

PPO: 0:-0.031 1:-0.091 2:-0.072 3:0.233 4:-0.075 5:-0.061 6:-0.033 7:-0.057

Reward terms, mean per network seat: dense +4.50, taken_out -23.42, place -12.50, idle -5.00, star_denied -1.41, total -37.83, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 847871376  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 5/shield P1 8 (k0 s1 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |
| 1 | 5 net 5 free | shield | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 12 | 46.00 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -45.08 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -41.58 |

Highlights:
- t455 star bot 5 (seat 1)

## Match 2  seed 582146205  ended tick 1200

3/cloak P3 8 (k0 s3 L1 d2) | 7/shield P2 17 (k3 s2 L2 d1) | 0/shield P4 8 (k0 s3 L1 d2) | 6/shield P1 25 (k3 s6 L2 d1)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 2 | True | 1 | -117.66 |
| 1 | 7 net 7 free | shield | P2 | 17 | 3 | 2 | 2 | 1 | 0 | 3 | True | 2 | -25.32 |
| 2 | 0 net 0 locked | shield | P4 | 8 | 0 | 3 | 1 | 2 | 0 | 2 | True | 2 | -110.62 |
| 3 | 6 net 6 free | shield | P1 | 25 | 3 | 6 | 2 | 1 | 0 | 1 | True | 2 | 37.21 |

Highlights:
- t237 died bot 0 (seat 2) lives left 2
- t237 kill bot 6 (seat 3) → bot 0 (seat 2)
- t284 star bot 6 (seat 3)
- t297 died bot 3 (seat 0) lives left 2
- t297 kill bot 7 (seat 1) → bot 3 (seat 0)
- t325 star bot 6 (seat 3)
- t335 star bot 7 (seat 1)
- t378 star bot 7 (seat 1)
- t697 died bot 7 (seat 1) lives left 2
- t697 kill bot 6 (seat 3) → bot 7 (seat 1)
- t758 star bot 0 (seat 2)
- t797 died bot 6 (seat 3) lives left 2
- t797 kill bot 7 (seat 1) → bot 6 (seat 3)
- t804 star bot 0 (seat 2)
- t914 died bot 3 (seat 0) lives left 1
- t914 kill bot 7 (seat 1) → bot 3 (seat 0)
- t945 star bot 6 (seat 3)
- t957 star bot 6 (seat 3)
- t1045 died bot 0 (seat 2) lives left 1
- t1045 kill bot 6 (seat 3) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)
