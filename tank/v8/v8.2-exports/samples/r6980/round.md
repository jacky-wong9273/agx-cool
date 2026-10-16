# Round 6980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.878e-04. entropy 0.0037.

Partition: 3 4 2 7 / 0 1 6 5

PPO: 0:-0.006 1:-0.047 2:-0.084 3:0.055 4:-0.020 5:0.124 6:-0.262 7:-0.033

Reward terms, mean per network seat: dense +5.12, taken_out -21.46, place -12.50, idle -4.38, star_denied -1.78, total -34.99, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 591716260  ended tick 1200

3/cloak P3 4 (k0 s0 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 2/pierce P2 11 (k1 s3 L1 d2) | 7/shield P1 12 (k2 s0 L3 d0)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -97.77 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 14 | -80.14 |
| 2 | 2 net 2 locked | pierce | P2 | 11 | 1 | 3 | 1 | 2 | 0 | 0 | False | 3 | -25.37 |
| 3 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 5 | 52.25 |

Highlights:
- t129 star bot 2 (seat 2)
- t200 star bot 2 (seat 2)
- t255 star bot 2 (seat 2)
- t557 died bot 3 (seat 0) lives left 2
- t557 kill bot 2 (seat 2) → bot 3 (seat 0)
- t786 died bot 2 (seat 2) lives left 2
- t786 kill bot 7 (seat 3) → bot 2 (seat 2)
- t931 died bot 4 (seat 1) lives left 2 (own_bomb)
- t1189 died bot 2 (seat 2) lives left 1
- t1189 kill bot 7 (seat 3) → bot 2 (seat 2)

## Match 2  seed 32889047  ended tick 1200

0/shield P2 16 (k0 s8 L0 d3) | 1/boost P4 6 (k0 s0 L3 d0) | 6/shield P1 28 (k2 s8 L3 d0) | 5/shield P3 9 (k1 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 16 | 0 | 8 | 0 | 3 | 0 | 0 | False | 2 | -74.92 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -77.00 |
| 2 | 6 net 6 free | shield | P1 | 28 | 2 | 8 | 3 | 0 | 0 | 1 | True | 6 | 66.00 |
| 3 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 4 | -43.00 |

Highlights:
- t301 star bot 0 (seat 0)
- t437 died bot 0 (seat 0) lives left 2
- t437 kill bot 6 (seat 2) → bot 0 (seat 0)
- t443 star bot 6 (seat 2)
- t455 star bot 6 (seat 2)
- t500 star bot 6 (seat 2)
- t582 star bot 0 (seat 0)
- t609 star bot 6 (seat 2)
- t643 star bot 6 (seat 2)
- t670 star bot 0 (seat 0)
- t714 died bot 0 (seat 0) lives left 1
- t714 kill bot 5 (seat 3) → bot 0 (seat 0)
- t1096 died bot 0 (seat 0) lives left 0
- t1096 kill bot 6 (seat 2) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)
