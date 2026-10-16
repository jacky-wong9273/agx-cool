# Round 2280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.895e-04. entropy 0.0079.

Partition: 2 7 0 6 / 4 5 1 3

PPO: 0:-0.067 1:-0.095 2:0.000 3:-0.043 4:-0.076 5:0.279 6:-0.011 7:0.384

Reward terms, mean per network seat: dense +2.19, taken_out -34.05, place -12.50, idle -4.62, star_denied -0.94, total -49.93, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1037929531  ended tick 1200

2/pierce P1 9 (k1 s0 L3 d0) | 7/shield P2 8 (k2 s0 L1 d2) | 0/shield P3 4 (k0 s0 L2 d1) | 6/pierce P4 2 (k0 s0 L1 d2)

m1 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | 43.00 |
| 1 | 7 net 7 free | shield | P2 | 8 | 2 | 0 | 1 | 2 | 2 | 1 | True | 8 | -85.23 |
| 2 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 8 | -71.85 |
| 3 | 6 net 6 free | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 18 | -162.91 |

Highlights:
- t141 died bot 6 (seat 3) lives left 2
- t141 kill bot 2 (seat 0) → bot 6 (seat 3)
- t173 died bot 7 (seat 1) lives left 2 (own_bomb)
- t423 died bot 6 (seat 3) lives left 1
- t423 kill bot 7 (seat 1) → bot 6 (seat 3)
- t633 died bot 7 (seat 1) lives left 1 (own_bomb)
- t835 died bot 0 (seat 2) lives left 2
- t835 kill bot 7 (seat 1) → bot 0 (seat 2)

## Match 2  seed 606023716  ended tick 1200

4/shield P1 17 (k1 s4 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1) | 1/boost P2 13 (k1 s3 L2 d1) | 3/cloak P3 8 (k0 s3 L1 d2)

m2 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 3 | 57.00 |
| 1 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 10 | -69.29 |
| 2 | 1 net 1 locked | boost | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 2 | -17.71 |
| 3 | 3 net 3 locked | cloak | P3 | 8 | 0 | 3 | 1 | 2 | 2 | 2 | True | 5 | -92.40 |

Highlights:
- t253 star bot 1 (seat 2)
- t336 star bot 3 (seat 3)
- t434 died bot 3 (seat 3) lives left 2 (own_bomb)
- t445 star bot 4 (seat 0)
- t550 star bot 3 (seat 3)
- t591 star bot 3 (seat 3)
- t606 star bot 1 (seat 2)
- t729 star bot 4 (seat 0)
- t905 died bot 1 (seat 2) lives left 2
- t905 kill bot 4 (seat 0) → bot 1 (seat 2)
- t938 star bot 4 (seat 0)
- t1099 died bot 3 (seat 3) lives left 1 (own_bomb)
- t1197 died bot 5 (seat 1) lives left 2
- t1197 kill bot 1 (seat 2) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
