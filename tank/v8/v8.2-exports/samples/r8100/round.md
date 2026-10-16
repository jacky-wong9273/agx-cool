# Round 8100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.778e-04. entropy 0.0027.

Partition: 3 4 1 2 / 7 6 5 0

PPO: 0:-0.095 1:0.006 2:0.004 3:0.007 4:-0.304 5:-0.299 6:0.366 7:0.532

Reward terms, mean per network seat: dense +3.50, taken_out -6.13, place -12.50, idle -8.00, star_denied -1.31, total -24.45, idle windows 16.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 806309653  ended tick 1200

3/cloak P1 6 (k0 s0 L3 d0) | 4/shield P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -24.00 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |

Highlights: none recorded.

## Match 2  seed 881701459  ended tick 1200

7/shield P4 9 (k1 s0 L3 d0) | 6/shield P3 10 (k0 s3 L2 d1) | 5/shield P1 20 (k0 s8 L2 d1) | 0/shield P2 15 (k1 s3 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 19 | -71.00 |
| 1 | 6 net 6 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 8 | -79.98 |
| 2 | 5 net 5 free | shield | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 3 | True | 2 | 49.66 |
| 3 | 0 net 0 locked | shield | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 1 | True | 4 | 3.25 |

Highlights:
- t403 star bot 6 (seat 1)
- t412 star bot 0 (seat 3)
- t455 star bot 6 (seat 1)
- t560 star bot 0 (seat 3)
- t570 star bot 0 (seat 3)
- t595 died bot 6 (seat 1) lives left 2
- t595 kill bot 7 (seat 0) → bot 6 (seat 1)
- t689 star bot 5 (seat 2)
- t700 star bot 5 (seat 2)
- t844 star bot 5 (seat 2)
- t1056 died bot 5 (seat 2) lives left 2
- t1056 kill bot 0 (seat 3) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)
