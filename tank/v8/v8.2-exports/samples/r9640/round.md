# Round 9640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.029e-04. entropy 0.0013.

Partition: 7 3 1 5 / 0 2 4 6

PPO: 0:0.092 1:-0.079 2:-0.198 3:-0.081 4:0.021 5:-0.016 6:0.039 7:-0.044

Reward terms, mean per network seat: dense +4.44, taken_out -23.51, place -12.50, idle -5.06, star_denied -1.44, total -38.07, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 661845023  ended tick 1200

7/shield P3 9 (k1 s1 L2 d1) | 3/cloak P2 14 (k0 s4 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 5/shield P1 17 (k1 s5 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 1 | -61.37 |
| 1 | 3 net 3 locked | cloak | P2 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 9 | 1.50 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -73.00 |
| 3 | 5 net 5 free | shield | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 1 | True | 1 | 14.61 |

Highlights:
- t252 star bot 5 (seat 3)
- t357 died bot 5 (seat 3) lives left 2
- t357 kill bot 7 (seat 0) → bot 5 (seat 3)
- t457 star bot 5 (seat 3)
- t481 star bot 5 (seat 3)
- t517 star bot 7 (seat 0)
- t528 star bot 5 (seat 3)
- t761 star bot 5 (seat 3)
- t919 died bot 7 (seat 0) lives left 2
- t919 kill bot 5 (seat 3) → bot 7 (seat 0)
- t1049 star bot 3 (seat 1)
- t1050 star bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 779478447  ended tick 1200

0/shield P3 6 (k0 s3 L0 d3) | 2/pierce P2 12 (k2 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 6/shield P1 15 (k1 s3 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 6 | 0 | 3 | 0 | 3 | 0 | 0 | False | 4 | -163.59 |
| 1 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 17 | -4.50 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -72.50 |
| 3 | 6 net 6 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 7 | 54.25 |

Highlights:
- t171 died bot 0 (seat 0) lives left 2
- t171 kill bot 6 (seat 3) → bot 0 (seat 0)
- t414 died bot 0 (seat 0) lives left 1
- t414 kill bot 2 (seat 1) → bot 0 (seat 0)
- t558 star bot 6 (seat 3)
- t622 star bot 0 (seat 0)
- t633 star bot 0 (seat 0)
- t668 star bot 0 (seat 0)
- t688 died bot 0 (seat 0) lives left 0
- t688 kill bot 2 (seat 1) → bot 0 (seat 0)
- t705 star bot 6 (seat 3)
- t1000 star bot 6 (seat 3)
