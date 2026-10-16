# Round 7880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.962e-04. entropy 0.0029.

Partition: 4 3 0 1 / 2 7 5 6

PPO: 0:-0.006 1:-0.053 2:-0.030 3:-0.021 4:-0.074 5:0.089 6:-0.105 7:0.025

Reward terms, mean per network seat: dense +6.19, taken_out -31.83, place -12.50, idle -2.12, star_denied -1.88, total -42.15, idle windows 4.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 303576064  ended tick 1200

4/shield P3 7 (k1 s0 L2 d1) | 3/cloak P4 5 (k1 s0 L1 d2) | 0/shield P1 20 (k0 s7 L3 d0) | 1/boost P2 14 (k2 s2 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 6 | -52.06 |
| 1 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 2 | -100.33 |
| 2 | 0 net 0 locked | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 0 | 63.00 |
| 3 | 1 net 1 locked | boost | P2 | 14 | 2 | 2 | 2 | 1 | 0 | 2 | True | 7 | -40.23 |

Highlights:
- t82 star bot 1 (seat 3)
- t108 star bot 0 (seat 2)
- t284 star bot 0 (seat 2)
- t384 died bot 1 (seat 3) lives left 2
- t384 kill bot 3 (seat 1) → bot 1 (seat 3)
- t542 star bot 1 (seat 3)
- t564 star bot 0 (seat 2)
- t704 star bot 0 (seat 2)
- t730 died bot 3 (seat 1) lives left 2
- t730 kill bot 4 (seat 0) → bot 3 (seat 1)
- t750 star bot 0 (seat 2)
- t804 star bot 0 (seat 2)
- t1113 died bot 4 (seat 0) lives left 2
- t1113 kill bot 1 (seat 3) → bot 4 (seat 0)
- t1138 died bot 3 (seat 1) lives left 1
- t1138 kill bot 1 (seat 3) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 435210673  ended tick 1200

2/pierce P4 5 (k1 s0 L1 d2) | 7/shield P3 6 (k0 s1 L2 d1) | 5/shield P1 26 (k4 s5 L2 d1) | 6/shield P2 14 (k0 s5 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 11 | -132.41 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 1 | -83.23 |
| 2 | 5 net 5 free | shield | P1 | 26 | 4 | 5 | 2 | 1 | 0 | 3 | True | 2 | 48.81 |
| 3 | 6 net 6 free | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 1 | True | 5 | -40.71 |

Highlights:
- t142 star bot 5 (seat 2)
- t168 died bot 2 (seat 0) lives left 2
- t168 kill bot 5 (seat 2) → bot 2 (seat 0)
- t267 star bot 6 (seat 3)
- t304 star bot 5 (seat 2)
- t350 star bot 6 (seat 3)
- t354 died bot 6 (seat 3) lives left 2
- t354 kill bot 5 (seat 2) → bot 6 (seat 3)
- t463 star bot 5 (seat 2)
- t486 died bot 7 (seat 1) lives left 2
- t486 kill bot 5 (seat 2) → bot 7 (seat 1)
- t629 star bot 7 (seat 1)
- t666 star bot 6 (seat 3)
- t958 died bot 5 (seat 2) lives left 2
- t958 kill bot 2 (seat 0) → bot 5 (seat 2)
- t1003 died bot 2 (seat 0) lives left 1
- t1003 kill bot 5 (seat 2) → bot 2 (seat 0)
- t1049 star bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
