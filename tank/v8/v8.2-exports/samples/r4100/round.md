# Round 4100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.756e-04. entropy 0.0063.

Partition: 1 7 5 3 / 0 6 4 2

PPO: 0:-0.086 1:-0.001 2:0.019 3:0.015 4:-0.060 5:-0.006 6:-0.106 7:-0.147

Reward terms, mean per network seat: dense +4.12, taken_out -16.25, place -12.50, idle -4.56, star_denied -1.50, total -30.68, idle windows 9.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 441842876  ended tick 1200

1/boost P1 26 (k0 s10 L3 d0) | 7/shield P2 9 (k1 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 26 | 0 | 10 | 3 | 0 | 0 | 3 | True | 5 | 67.50 |
| 1 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 22 | -10.50 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -48.50 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 6 | -83.82 |

Highlights:
- t308 star bot 1 (seat 0)
- t365 star bot 1 (seat 0)
- t499 star bot 1 (seat 0)
- t500 star bot 1 (seat 0)
- t550 star bot 1 (seat 0)
- t609 star bot 1 (seat 0)
- t918 star bot 1 (seat 0)
- t950 star bot 1 (seat 0)
- t1001 died bot 3 (seat 3) lives left 2
- t1001 kill bot 7 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 517002968  ended tick 1200

0/shield P2 12 (k0 s5 L1 d2) | 6/cloak P1 12 (k2 s0 L3 d0) | 4/shield P3 8 (k0 s1 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 12 | 0 | 5 | 1 | 2 | 1 | 3 | True | 3 | -76.83 |
| 1 | 6 net 6 free | cloak | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 6 | 51.50 |
| 2 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 15 | -46.75 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 5 | -98.08 |

Highlights:
- t180 star bot 0 (seat 0)
- t269 star bot 0 (seat 0)
- t317 died bot 0 (seat 0) lives left 2
- t317 kill bot 6 (seat 1) → bot 0 (seat 0)
- t429 star bot 4 (seat 2)
- t458 star bot 0 (seat 0)
- t472 star bot 0 (seat 0)
- t572 died bot 0 (seat 0) lives left 1 (own_bomb)
- t712 star bot 0 (seat 0)
- t726 died bot 2 (seat 3) lives left 2
- t726 kill bot 6 (seat 1) → bot 2 (seat 3)
