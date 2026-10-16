# Round 8000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.860e-04. entropy 0.0028.

Partition: 6 3 7 5 / 1 0 2 4

PPO: 0:-0.015 1:-0.133 2:0.148 3:-0.061 4:-0.184 5:0.049 6:0.056 7:-0.067

Reward terms, mean per network seat: dense +3.38, taken_out -12.86, place -12.50, idle -6.19, star_denied -1.12, total -29.30, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 628497671  ended tick 1200

6/shield P2 15 (k1 s4 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1) | 7/shield P1 16 (k2 s2 L3 d0) | 5/shield P3 10 (k0 s3 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 8 | -38.38 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -103.67 |
| 2 | 7 net 7 free | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 3 | True | 5 | 55.75 |
| 3 | 5 net 5 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 4 | -65.35 |

Highlights:
- t154 star bot 7 (seat 2)
- t203 star bot 6 (seat 0)
- t226 star bot 5 (seat 3)
- t398 died bot 6 (seat 0) lives left 2
- t398 kill bot 7 (seat 2) → bot 6 (seat 0)
- t498 star bot 6 (seat 0)
- t500 star bot 6 (seat 0)
- t544 star bot 7 (seat 2)
- t613 star bot 6 (seat 0)
- t670 died bot 3 (seat 1) lives left 2
- t670 kill bot 6 (seat 0) → bot 3 (seat 1)
- t835 died bot 5 (seat 3) lives left 2
- t835 kill bot 7 (seat 2) → bot 5 (seat 3)
- t1000 star bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 193136424  ended tick 1200

1/boost P1 8 (k0 s1 L3 d0) | 0/shield P2 8 (k0 s1 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 4/shield P3 8 (k0 s1 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 22 | -6.17 |
| 1 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 6 | 0.83 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -72.25 |
| 3 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 20 | -5.17 |

Highlights:
- t166 star bot 1 (seat 0)
- t167 star bot 4 (seat 3)
- t180 star bot 0 (seat 1)
