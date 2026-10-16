# Round 7980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.876e-04. entropy 0.0028.

Partition: 1 7 2 0 / 4 6 5 3

PPO: 0:-0.017 1:0.028 2:0.009 3:-0.048 4:-0.396 5:-0.350 6:-0.332 7:1.990

Reward terms, mean per network seat: dense +4.88, taken_out -20.77, place -12.50, idle -4.00, star_denied -1.50, total -33.89, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 327561906  ended tick 1200

1/boost P4 6 (k0 s0 L3 d0) | 7/shield P2 10 (k0 s5 L0 d3) | 2/pierce P1 18 (k4 s0 L3 d0) | 0/shield P3 9 (k1 s2 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -71.25 |
| 1 | 7 net 7 free | shield | P2 | 10 | 0 | 5 | 0 | 3 | 0 | 0 | False | 2 | -104.71 |
| 2 | 2 net 2 locked | pierce | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 2 | True | 13 | 53.25 |
| 3 | 0 net 0 locked | shield | P3 | 9 | 1 | 2 | 1 | 2 | 0 | 0 | False | 2 | -77.19 |

Highlights:
- t141 star bot 0 (seat 3)
- t258 star bot 7 (seat 1)
- t270 star bot 7 (seat 1)
- t303 star bot 0 (seat 3)
- t341 died bot 7 (seat 1) lives left 2
- t341 kill bot 0 (seat 3) → bot 7 (seat 1)
- t458 star bot 7 (seat 1)
- t547 star bot 7 (seat 1)
- t558 star bot 7 (seat 1)
- t569 died bot 7 (seat 1) lives left 1
- t569 kill bot 2 (seat 2) → bot 7 (seat 1)
- t594 died bot 0 (seat 3) lives left 2
- t594 kill bot 2 (seat 2) → bot 0 (seat 3)
- t821 died bot 7 (seat 1) lives left 0
- t821 kill bot 2 (seat 2) → bot 7 (seat 1)
- t1177 died bot 0 (seat 3) lives left 1
- t1177 kill bot 2 (seat 2) → bot 0 (seat 3)

## Match 2  seed 449394128  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0) | 5/shield P1 22 (k0 s8 L3 d0) | 3/cloak P3 6 (k0 s1 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | -8.25 |
| 1 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -64.75 |
| 2 | 5 net 5 free | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 3 | True | 5 | 63.25 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 3 | -61.48 |

Highlights:
- t200 star bot 5 (seat 2)
- t284 star bot 5 (seat 2)
- t305 star bot 5 (seat 2)
- t341 star bot 5 (seat 2)
- t437 star bot 5 (seat 2)
- t544 star bot 5 (seat 2)
- t557 star bot 5 (seat 2)
- t660 star bot 5 (seat 2)
- t969 died bot 3 (seat 3) lives left 2
- t969 kill bot 4 (seat 0) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
